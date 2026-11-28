"""
CodSoft AI Internship - Task 4: Movie Recommendation System
A beginner-friendly content-based recommender using movie genres.
No external libraries or internet connection are required.
"""

MOVIES = [
    {"title": "The Avengers", "genres": {"action", "adventure", "sci-fi"}},
    {"title": "Iron Man", "genres": {"action", "adventure", "sci-fi"}},
    {"title": "Finding Nemo", "genres": {"animation", "adventure", "family"}},
    {"title": "Toy Story", "genres": {"animation", "comedy", "family"}},
    {"title": "The Notebook", "genres": {"romance", "drama"}},
    {"title": "La La Land", "genres": {"romance", "drama", "music"}},
    {"title": "Interstellar", "genres": {"sci-fi", "drama", "adventure"}},
    {"title": "Joker", "genres": {"drama", "thriller"}},
    {"title": "The Dark Knight", "genres": {"action", "crime", "drama"}},
    {"title": "Home Alone", "genres": {"comedy", "family"}},
]


def similarity(user_genres, movie_genres):
    """Calculate Jaccard similarity between two genre sets."""
    if not user_genres or not movie_genres:
        return 0
    common = user_genres.intersection(movie_genres)
    all_genres = user_genres.union(movie_genres)
    return len(common) / len(all_genres)


def recommend_movies(preferred_genres, movies=MOVIES, limit=3):
    """Return movies with the greatest genre overlap."""
    preferred = {genre.strip().lower() for genre in preferred_genres if genre.strip()}
    scored_movies = []

    for movie in movies:
        score = similarity(preferred, movie["genres"])
        if score > 0:
            scored_movies.append((score, movie["title"]))

    scored_movies.sort(key=lambda item: (-item[0], item[1]))
    return scored_movies[:limit]


def main():
    print("Welcome to the Movie Recommendation System!")
    print("Available genres: action, adventure, sci-fi, animation, comedy,")
    print("family, romance, drama, music, thriller, crime")
    user_input = input("\nEnter genres you like, separated by commas: ")
    preferences = user_input.split(",")

    recommendations = recommend_movies(preferences)

    print("\nRecommended movies for you:")
    if not recommendations:
        print("No matches found. Try one of the listed genres.")
    else:
        for number, (score, title) in enumerate(recommendations, start=1):
            print(f"{number}. {title} (match score: {score:.2f})")


if __name__ == "__main__":
    main()
