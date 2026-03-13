movie = {
    "name": "asdasd",
    "director": "asdasdn",
    "year": 2010,
    "genres": ("horror", "action"),
    "actors": ["dicaprio", "josep"]
}

print(len(movie))

director = movie.get("director")
print(director)

del movie["year"]

movie.clear()

print(movie)