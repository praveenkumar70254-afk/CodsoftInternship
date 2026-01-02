# Simple Content-Based Recommend

# Step 1: Movie dataset
movies = [
    {"title": "Bahubali", "genre": "Action"},
    {"title": "RRR", "genre": "Action"},
    {"title": "Avengers", "genre": "Action"},
    {"title": "Titanic", "genre": "Romance"},
    {"title": "Notebook", "genre": "Romance"},
    {"title": "Interstellar", "genre": "Sci-Fi"},
    {"title": "Inception", "genre": "Sci-Fi"},
    {"title": "3 Idiots", "genre": "Comedy"},
    {"title": "PK", "genre": "Comedy"}
]

# Step 2: Get user preference
user_genre = input("Enter your favorite genre (Action/Romance/Sci-Fi/Comedy): ")

# Step 3: Recommendation logic
recommended_movies = []

for movie in movies:
    if movie["genre"].lower() == user_genre.lower():
        recommended_movies.append(movie["title"])

# Step 4: Output
if recommended_movies:
    print("\nRecommended Movies for you:")
    for m in recommended_movies:
        print("-", m)
else:
    print("\nSorry, no movies found for this genre.")