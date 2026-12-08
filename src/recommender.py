import csv
import math
from collections import defaultdict
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_movies(path=None):
    path = Path(path) if path else DATA_DIR / "movies.csv"
    movies = {}
    with path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            movie_id = int(row["movie_id"])
            movies[movie_id] = {
                "movie_id": movie_id,
                "title": row["title"],
                "genres": row["genres"].split("|") if row["genres"] else [],
                "poster_url": row.get("poster_url", ""),
            }
    return movies


def load_ratings(path=None):
    path = Path(path) if path else DATA_DIR / "ratings.csv"
    ratings = []
    with path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            ratings.append({
                "user_id": int(row["user_id"]),
                "movie_id": int(row["movie_id"]),
                "rating": float(row["rating"]),
            })
    return ratings


def _cosine(vec_a, vec_b):
    keys = set(vec_a) | set(vec_b)
    dot = sum(vec_a.get(k, 0) * vec_b.get(k, 0) for k in keys)
    norm_a = math.sqrt(sum(v * v for v in vec_a.values()))
    norm_b = math.sqrt(sum(v * v for v in vec_b.values()))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


def _score_ten_from_similarity(similarity):
    # Convert similarity (0-1) to a 1-10 score.
    return round(max(1.0, min(10.0, similarity * 10)), 1)


def _score_ten_from_rating(rating):
    # Convert rating (1-5) to a 1-10 score.
    return round(max(1.0, min(10.0, (rating / 5) * 10)), 1)


def movie_genre_vector(movie):
    return {genre: 1.0 for genre in movie["genres"]}


def recommend_content_based(movie_id, movies, top_n=5, min_score=6.0):
    if movie_id not in movies:
        raise ValueError(f"Movie ID {movie_id} not found")
    target = movies[movie_id]
    target_vec = movie_genre_vector(target)
    scored = []
    for other_id, other in movies.items():
        if other_id == movie_id:
            continue
        similarity = _cosine(target_vec, movie_genre_vector(other))
        score = _score_ten_from_similarity(similarity)
        if score < min_score:
            continue
        scored.append({
            "movie_id": other_id,
            "title": other["title"],
            "genres": other["genres"],
            "poster_url": other.get("poster_url", ""),
            "score": score,
            "reason": "Similar genres"
        })
    scored.sort(key=lambda x: (-x["score"], x["title"]))
    return scored[:top_n]


def build_user_ratings(ratings):
    user_ratings = defaultdict(dict)
    for r in ratings:
        user_ratings[r["user_id"]][r["movie_id"]] = r["rating"]
    return user_ratings


def recommend_collaborative(user_id, movies, ratings, top_n=5):
    user_ratings = build_user_ratings(ratings)
    if user_id not in user_ratings:
        # Cold start fallback: most popular/highest average rated movies
        avg_scores = defaultdict(list)
        for r in ratings:
            avg_scores[r["movie_id"]].append(r["rating"])
        ranked = sorted(avg_scores.items(), key=lambda x: (-sum(x[1]) / len(x[1]), -len(x[1])))
        return [{
            "movie_id": mid,
            "title": movies[mid]["title"],
            "genres": movies[mid]["genres"],
            "poster_url": movies[mid].get("poster_url", ""),
            "score": _score_ten_from_rating(sum(vals) / len(vals)),
            "reason": "Popular (cold-start fallback)"
        } for mid, vals in ranked[:top_n] if mid in movies]

    target = user_ratings[user_id]
    similarities = []
    for other_user, other_ratings in user_ratings.items():
        if other_user == user_id:
            continue
        sim = _cosine(target, other_ratings)
        if sim > 0:
            similarities.append((other_user, sim, other_ratings))

    similarities.sort(key=lambda x: -x[1])

    scores = defaultdict(float)
    weights = defaultdict(float)
    for _, sim, other_ratings in similarities:
        for movie_id, rating in other_ratings.items():
            if movie_id in target:
                continue
            scores[movie_id] += sim * rating
            weights[movie_id] += sim

    ranked = []
    for movie_id, total in scores.items():
        if weights[movie_id] == 0:
            continue
        predicted = total / weights[movie_id]
        ranked.append({
            "movie_id": movie_id,
            "title": movies[movie_id]["title"],
            "genres": movies[movie_id]["genres"],
            "poster_url": movies[movie_id].get("poster_url", ""),
            "score": _score_ten_from_rating(predicted),
            "reason": "Similar users liked this"
        })

    ranked.sort(key=lambda x: (-x["score"], x["title"]))
    if not ranked:
        return recommend_collaborative(-1, movies, ratings, top_n=top_n)
    return ranked[:top_n]


def get_all_users(ratings):
    return sorted({r["user_id"] for r in ratings})
