# Architecture

## Components

- **Data layer**: `data/movies.csv`, `data/ratings.csv`
- **Recommendation logic**: `src/recommender.py`
  - Content-based filtering: cosine similarity over movie genre vectors
  - Collaborative filtering: user similarity from rating vectors, weighted score prediction
  - Cold-start fallback: popular/highest-rated items
- **Application layer**: `src/app.py`
  - Serves HTML demo page
  - JSON API endpoints for movies/users/recommendations
- **CLI demo**: `src/demo.py`
- **Tests**: `tests/test_recommender.py`

## Flow

1. User selects a movie or user in the UI.
2. UI calls `/api/recommend/content` or `/api/recommend/collaborative`.
3. App loads data and runs recommendation function.
4. Recommendation function computes scores and returns top-N items.
5. UI displays ranked recommendations with score and reason.
