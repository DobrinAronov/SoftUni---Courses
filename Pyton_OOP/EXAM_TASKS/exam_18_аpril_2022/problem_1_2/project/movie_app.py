from project.movie_specification.movie import Movie
from project.user import User


class MovieApp:
    def __init__(self):
        self.movies_collection: list[Movie] = []
        self.users_collection: list[User] = []

    def register_user(self, username: str, age: int) -> str:
        user = self.find_object_by_username(username, self.users_collection)
        if user:
            raise Exception("User already exists!")

        new_user = User(username, age)
        self.users_collection.append(new_user)
        return f"{username} registered successfully."

    def upload_movie(self, username: str, movie: Movie) -> str:
        user = self.find_object_by_username(username, self.users_collection)
        if user is None:
            raise Exception("This user does not exist!")

        if movie.owner != user:
            raise Exception(f"{username} is not the owner of the movie {movie.title}!")

        if movie in self.movies_collection:
            raise Exception("Movie already added to the collection!")

        user.movies_owned.append(movie)
        self.movies_collection.append(movie)
        return f"{username} successfully added {movie.title} movie."

    def edit_movie(self, username: str, movie: Movie, **kwargs) -> str:
        if movie not in self.movies_collection:
            raise Exception(f"The movie {movie.title} is not uploaded!")

        user = self.find_object_by_username(username, self.users_collection)
        if movie.owner != user:
            raise Exception(f"{username} is not the owner of the movie {movie.title}!")

        for attribute, value in kwargs.items():
            if attribute == "title":
                movie.title = value
            elif attribute == "year":
                movie.year = int(value)
            elif attribute == "age_restriction":
                movie.age_restriction = int(value)

        return f"{username} successfully edited {movie.title} movie."

    def delete_movie(self, username: str, movie: Movie) -> str:
        if movie not in self.movies_collection:
            raise Exception(f"The movie {movie.title} is not uploaded!")

        user = self.find_object_by_username(username, self.users_collection)
        if movie.owner != user:
            raise Exception(f"{username} is not the owner of the movie {movie.title}!")

        self.movies_collection.remove(movie)
        user.movies_owned.remove(movie)
        return f"{username} successfully deleted {movie.title} movie."

    def like_movie(self, username: str, movie: Movie) -> str:
        user = self.find_object_by_username(username, self.users_collection)
        if movie.owner == user:
            raise Exception(f"{username} is the owner of the movie {movie.title}!")

        if movie in user.movies_liked:
            raise Exception(f"{username} already liked the movie {movie.title}!")

        movie.likes += 1
        user.movies_liked.append(movie)
        return f"{username} liked {movie.title} movie."

    def dislike_movie(self, username: str, movie: Movie) -> str:
        user = self.find_object_by_username(username, self.users_collection)
        if movie not in user.movies_liked:
            raise Exception(f"{username} has not liked the movie {movie.title}!")

        movie.likes -= 1
        user.movies_liked.remove(movie)
        return f"{username} disliked {movie.title} movie."

    def display_movies(self) -> str:
        if not self.movies_collection:
            return "No movies found."

        output = []
        sorted_movies = sorted(self.movies_collection, key=lambda m: (-m.year, m.title))

        for movie in sorted_movies:
            output.append(movie.details())

        return '\n'.join(output)

    def __str__(self) -> str:
        output = []
        if not self.users_collection:
            output.append("All users: No users.")
        else:
            output.append(f"All users: {', '.join(u.username for u in self.users_collection)}")

        if not self.movies_collection:
            output.append("All movies: No movies.")
        else:
            output.append(f"All movies: {', '.join(m.title for m in self.movies_collection)}")

        return '\n'.join(output)

    # Help Methods
    @staticmethod
    def find_object_by_username(given_username, collections):
        return next((o for o in collections if o.username == given_username), None)
