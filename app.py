
import streamlit as st
import pandas as pd
import pickle
from pathlib import Path

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="CineMatch | Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

# --------------------------------
# CUSTOM CSS
# --------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #10121b;
    color: white;
}

h1 {
    color: #ff4b4b;
    text-align: center;
    font-size: 42px;
}

.subtitle {
    text-align: center;
    color: #b8b8c8;
    font-size: 17px;
    margin-bottom: 30px;
}

.movie-card {
    background: #1c2030;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #34394d;
    min-height: 145px;
    text-align: center;
}

.movie-title {
    color: white;
    font-size: 17px;
    font-weight: bold;
    margin-bottom: 12px;
}

.similarity {
    color: #ff7373;
    font-size: 14px;
}

.footer {
    text-align: center;
    color: #888;
    margin-top: 60px;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------
# LOAD PROJECT FILES
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent

@st.cache_resource
def load_data():

    with open(BASE_DIR / "movie_data.pkl", "rb") as f:
        movies = pickle.load(f)

    with open(BASE_DIR / "movie_recommendations.pkl", "rb") as f:
        recommendations = pickle.load(f)

    return movies, recommendations


try:
    movies, recommendations = load_data()

except FileNotFoundError as e:
    st.error(f"Required project file not found: {e.filename}")
    st.stop()

except Exception as e:
    st.error(f"Error loading project files: {e}")
    st.stop()


# --------------------------------
# VALIDATE DATA
# --------------------------------

required_columns = {"id", "title"}

if not required_columns.issubset(movies.columns):
    st.error("Movie data must contain 'id' and 'title' columns.")
    st.stop()

if len(movies) != len(recommendations):
    st.error("Movie data and recommendation file do not match.")
    st.stop()


# --------------------------------
# RECOMMENDATION FUNCTION
# --------------------------------

def recommend(movie_title):

    matches = movies[
        movies["title"].str.lower() == movie_title.lower()
    ]

    if matches.empty:
        return []

    movie_index = matches.index[0]

    results = recommendations[movie_index]

    output = []

    for index, score in results[:5]:

        if 0 <= index < len(movies):

            recommended_title = movies.iloc[index]["title"]

            output.append({
                "title": recommended_title,
                "score": score
            })

    return output


# --------------------------------
# HEADER
# --------------------------------

st.markdown("<h1>🎬 CineMatch</h1>", unsafe_allow_html=True)

st.markdown(
    '<div class="subtitle">'
    'Discover your next favourite movie with intelligent recommendations.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# --------------------------------
# MOVIE SELECTION
# --------------------------------

st.subheader("🍿 Find Movies You'll Love")

movie_list = sorted(
    movies["title"].dropna().unique().tolist()
)

selected_movie = st.selectbox(
    "Choose a movie:",
    movie_list,
    index=movie_list.index("Avatar") if "Avatar" in movie_list else 0
)

# --------------------------------
# RECOMMENDATION BUTTON
# --------------------------------

if st.button("✨ Recommend Movies", use_container_width=True):

    results = recommend(selected_movie)

    if results:

        st.success(f"Movies similar to **{selected_movie}**")

        st.markdown("### 🎯 Your Top 5 Recommendations")

        columns = st.columns(5)

        for rank, (column, movie) in enumerate(
            zip(columns, results), start=1
        ):

            with column:

                st.markdown(
                    f"""
                    <div class="movie-card">
                        <div class="movie-title">
                            #{rank} {movie['title']}
                        </div>
                        <div class="similarity">
                            Similarity: {movie['score']:.3f}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    else:
        st.warning("No recommendations found.")


# --------------------------------
# PROJECT INFORMATION
# --------------------------------

st.divider()

st.subheader("ℹ️ About CineMatch")

st.write("""
CineMatch is a content-based movie recommendation system
built using the TMDB 5000 Movie Dataset.

It analyzes movie overviews, genres, keywords and cast
to identify movies with similar content.

**Technologies:** Python, Pandas, Scikit-learn,
CountVectorizer and Cosine Similarity.
""")

st.markdown(
    '<div class="footer">'
    'CineMatch | Content-Based Movie Recommendation System'
    '</div>',
    unsafe_allow_html=True
)
