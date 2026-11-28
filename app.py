
import streamlit as st
import pickle
import pandas as pd
import requests

# Load movie data
movie_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movie_dict)
print(movies.head())
print(movies.columns)

# Load similarity data
similarity = pickle.load(open('similarity.pkl', 'rb'))


def fetch_poster(movie_id):

    url = f"https://api.themoviedb.org/3/movie/{movie_id}"

    params = {
        "api_key": "be651b9d7770f52503760e6d2f683ee7",
        "language": "en-US"
    }

    response = requests.get(url, params=params, timeout=10)

    print("Movie ID:", movie_id)
    print("Status:", response.status_code)

    if response.status_code != 200:
        print("API Error:", response.text)
        return None

    data = response.json()

    print("Poster Path:", data.get('poster_path'))

    poster_path = data.get('poster_path')

    if poster_path:
        return f"https://image.tmdb.org/t/p/w500{poster_path}"

    return None


# Recommendation function
def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_movies_posters = []

    for i in movies_list:

        movie_index = i[0]

        # Get movie title
        recommended_movies.append(
            movies.iloc[movie_index].title
        )

        # Get actual TMDB movie ID
        movie_id = movies.iloc[movie_index].movie_id

        # Fetch poster
        recommended_movies_posters.append(
            fetch_poster(movie_id)
        )

    return recommended_movies, recommended_movies_posters


# Streamlit application
st.title("Movie Recommendation System")

selected_movie_name = st.selectbox(
    "Select a movie:",
    movies['title'].values
)

if st.button("Recommend"):

    names, posters = recommend(selected_movie_name)

    st.subheader("Recommended Movies")

    # Display recommendations
    cols = st.columns(5)

    for col, name, poster in zip(cols, names, posters):

        with col:

            st.header(name)

            if poster:
                st.image(poster)
            else:
                st.write("Poster not available")

import requests

movie_id = 550

url = f"https://api.themoviedb.org/3/movie/{movie_id}"

params = {
    "api_key": "be651b9d7770f52503760e6d2f683ee7",
    "language": "en-US"
}

response = requests.get(url, params=params)

print("Status Code:", response.status_code)
print("Response:", response.json())

# Test recommended movie IDs

test_movies = [
    "Aliens vs Predator: Requiem",
    "Aliens",
    "Falcon Rising",
    "Independence Day",
    "Titan A.E."
]

for movie in test_movies:

    movie_id = movies[movies['title'] == movie]['movie_id'].values[0]

    print("\nMovie:", movie)
    print("Movie ID:", movie_id)

    poster = fetch_poster(movie_id)

    print("Poster URL:", poster)
