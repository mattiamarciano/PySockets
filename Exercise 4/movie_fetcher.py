import os

import requests
from dotenv import load_dotenv

from movie import Movie


load_dotenv()


class MovieFetcher:
    BASE_URL: str
    APIKEY: str

    def __init__(self) -> None:
        self.BASE_URL = "https://www.omdbapi.com/"
        self.APIKEY = os.getenv("APIKEY", "")
        if not self.APIKEY:
            raise ValueError("APIKEY not found in .env file")

    def fetch_by_title(self, title: str) -> Movie | None:
        try:
            response = requests.get(
                self.BASE_URL,
                params={"apikey": self.APIKEY, "t": title, "type": "movie"},
                timeout=10,
            )

            data = response.json()
        except requests.exceptions.RequestException as e:
            print(f"Request failed")
            return None

        if data.get("Response") != "True":
            print(f"No movie found: {data.get('Error', 'unknown error')}")
            return None

        rating = data["imdbRating"]
        return Movie(
            title=data["Title"],
            year=int(data["Year"][:4]),
            director=data["Director"],
            genre=data["Genre"],
            actors=data["Actors"],
            plot=data["Plot"],
            rating=None if rating == "N/A" else float(rating),
        )
