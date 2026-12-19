class Movie:
    title: str
    year: int
    director: str
    genre: str
    actors: str
    plot: str
    rating: float | None

    def __init__(self, title: str, year: int, director: str, genre: str, actors: str, plot: str, rating: float | None) -> None:
        self.title = title
        self.year = year
        self.director = director
        self.genre = genre
        self.actors = actors
        self.plot = plot
        self.rating = rating

    def __str__(self) -> str:
        rating = "N/A" if self.rating is None else f"{self.rating}/10"
        return (
            f"Title:    {self.title}\n"
            f"Year:     {self.year}\n"
            f"Director: {self.director}\n"
            f"Genre:    {self.genre}\n"
            f"Actors:   {self.actors}\n"
            f"Rating:   {rating}\n"
            f"Plot:     {self.plot}"
        )
