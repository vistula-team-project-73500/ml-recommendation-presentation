import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from recommender import load_movies, load_ratings, recommend_collaborative, recommend_content_based


class RecommendationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.movies = load_movies()
        cls.ratings = load_ratings()

    def test_content_based_returns_results(self):
        results = recommend_content_based(1, self.movies, top_n=5)
        self.assertTrue(0 < len(results) <= 5)
        self.assertTrue(all("score" in r for r in results))
        self.assertTrue(all(1 <= r["score"] <= 10 for r in results))

    def test_content_based_excludes_same_movie(self):
        results = recommend_content_based(1, self.movies, top_n=10)
        ids = [r["movie_id"] for r in results]
        self.assertNotIn(1, ids)

    def test_collaborative_returns_results(self):
        results = recommend_collaborative(1, self.movies, self.ratings, top_n=5)
        self.assertTrue(len(results) > 0)
        self.assertTrue(all("title" in r for r in results))

    def test_cold_start_user_gets_fallback(self):
        results = recommend_collaborative(999, self.movies, self.ratings, top_n=3)
        self.assertEqual(len(results), 3)
        self.assertTrue(any("cold-start" in r["reason"].lower() for r in results))

    def test_unknown_movie_raises(self):
        with self.assertRaises(ValueError):
            recommend_content_based(9999, self.movies)


if __name__ == "__main__":
    unittest.main()
