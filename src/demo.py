from recommender import get_all_users, load_movies, load_ratings, recommend_collaborative, recommend_content_based


def main():
    movies = load_movies()
    ratings = load_ratings()

    print("=== Content-Based Recommendation ===")
    movie_id = 1
    print(f"Because you liked: {movies[movie_id]['title']}")
    for rec in recommend_content_based(movie_id, movies, top_n=5):
        print(f"- {rec['title']} (score={rec['score']}/10, genres={','.join(rec['genres'])})")

    print("\n=== Collaborative Filtering Recommendation ===")
    user_id = 1
    print(f"Recommendations for user {user_id}:")
    for rec in recommend_collaborative(user_id, movies, ratings, top_n=5):
        print(f"- {rec['title']} (score={rec['score']}/10, reason={rec['reason']})")

    print("\n=== Cold Start Fallback ===")
    for rec in recommend_collaborative(999, movies, ratings, top_n=3):
        print(f"- {rec['title']} (score={rec['score']}/10, reason={rec['reason']})")

    print(f"\nAvailable users: {get_all_users(ratings)}")


if __name__ == "__main__":
    main()
