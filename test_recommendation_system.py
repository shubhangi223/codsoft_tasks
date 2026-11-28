"""Basic tests for the movie recommendation system."""

import unittest
from recommendation_system import recommend_movies, similarity


class RecommendationTests(unittest.TestCase):
    def test_similarity_for_identical_genres(self):
        self.assertEqual(similarity({"action"}, {"action"}), 1.0)

    def test_similarity_for_no_overlap(self):
        self.assertEqual(similarity({"romance"}, {"action"}), 0)

    def test_returns_requested_number_at_most(self):
        results = recommend_movies(["action"], limit=2)
        self.assertLessEqual(len(results), 2)

    def test_recommendations_have_positive_scores(self):
        results = recommend_movies(["animation"])
        self.assertTrue(all(score > 0 for score, title in results))

    def test_unknown_genre_returns_no_results(self):
        self.assertEqual(recommend_movies(["unknown-genre"]), [])


if __name__ == "__main__":
    unittest.main()
