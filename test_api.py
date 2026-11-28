
import requests

movie_id = 550

url = f"https://api.themoviedb.org/3/movie/{movie_id}"

params = {
    "api_key": "be651b9d7770f52503760e6d2f683ee7",
    "language": "en-US"
}

response = requests.get(url, params=params)

print("Status Code:", response.status_code)

data = response.json()

print("Movie Name:", data.get("title"))
print("Poster Path:", data.get("poster_path"))
