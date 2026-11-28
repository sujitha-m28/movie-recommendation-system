\# 🎬 Movie Recommendation System



A content-based Movie Recommendation System built using Python and Streamlit. It recommends movies based on similarity between movie features and provides movie details using the TMDB API.



\## 🚀 Features



\- Recommend similar movies based on user selection.

\- Content-based filtering.

\- Interactive Streamlit web interface.

\- Movie posters and details using TMDB API.

\- Movie similarity calculation using a precomputed similarity matrix.



\## 🛠️ Technologies Used



\- Python

\- Pandas

\- NumPy

\- Streamlit

\- Scikit-learn

\- TMDB API

\- Pickle



\## 📂 Project Structure



```text

movies-recommender-system/

│

├── app.py

├── main.py

├── test\_api.py

├── movie\_dict.pkl

├── similarity.pkl

├── requirements.txt

└── README.md

```



\## ⚙️ Installation and Setup



1\. Clone the repository:





2\. Navigate to the project folder:



```bash

cd movies-recommender-system

```



3\. Install dependencies:



```bash

pip install -r requirements.txt

```



4\. Run the Streamlit application:



```bash

streamlit run app.py

```



\## 🔑 API Configuration



This project uses the TMDB API to retrieve movie information and posters.



Configure your TMDB API key securely using environment variables or Streamlit secrets. Never upload your API key to GitHub.



\## 👩‍💻 Author



Sujitha





