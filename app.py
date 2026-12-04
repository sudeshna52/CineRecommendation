
import streamlit as st
import pandas as pd
import pickle
import requests
from pathlib import Path

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="CineMatch | Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent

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
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #34394d;
    min-height: 125px;
    text-align: center;
    margin-top: 10px;
}

.movie-title {
    color: white;
    font-size: 15px;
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

@st.cache_resource
def load_data():

    with open(BASE_DIR / "movie_data.pkl", "rb") as f:
        movies = pickle.load(f)

    with open(BASE_DIR / "movie_recommendations.pkl", "rb") as f:
        recommendations = pickle.load(f)

    return movies, recommendations


try:
    movies, recommendations = load_data()

except Exception as e:
    st.error(f"Unable to load project files: {e}")
    st.stop()

if not {"id", "title"}.issubset(movies.columns):
    st.error("Movie data must contain id and title columns.")
    st.stop()

if len(movies) != len(recommendations):
    st.error("Movie data and recommendation file do not match.")
    st.stop()

# --------------------------------
# WIKIPEDIA POSTER LOOKUP
# --------------------------------

@st.cache_data(ttl=86400, show_spinner=False)
def get_movie_poster(title):

    api_url = "https://en.wikipedia.org/w/api.php"

    headers = {
        "User-Agent": "CineMatchMovieRecommender/1.0"
    }

    try:
        # Search for the movie's Wikipedia page
        search_response = requests.get(
            api_url,
            params={
                "action": "query",
                "list": "search",
                "srsearch": f'"{title}" film',
                "srlimit": 5,
                "format": "json"
            },
            headers=headers,
            timeout=8
        )

        search_response.raise_for_status()

        results = search_response.json()["query"]["search"]

        if not results:
            return None

        # Check the search results for a page thumbnail
        for result in results:

            page_id = result["pageid"]

            image_response = requests.get(
                api_url,
                params={
                    "action": "query",
                    "pageids": page_id,
                    "prop": "pageimages",
                    "piprop": "thumbnail",
                    "pithumbsize": 500,
                    "format": "json"
                },
                headers=headers,
                timeout=8
            )

            image_response.raise_for_status()

            pages = image_response.json()["query"]["pages"]

            page = pages.get(str(page_id), {})

            thumbnail = page.get("thumbnail", {}).get("source")

            if thumbnail:
                return thumbnail

    except (requests.RequestException, ValueError, KeyError):
        return None

    return None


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

            output.append({
                "title": movies.iloc[index]["title"],
                "score": score
            })

    return output


# --------------------------------
# HEADER
# --------------------------------

st.markdown(
    "<h1>🎬 CineMatch</h1>",
    unsafe_allow_html=True
)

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

default_index = (
    movie_list.index("Avatar")
    if "Avatar" in movie_list
    else 0
)

selected_movie = st.selectbox(
    "Choose a movie:",
    movie_list,
    index=default_index
)

# --------------------------------
# RECOMMENDATIONS WITH POSTERS
# --------------------------------

if st.button("✨ Recommend Movies", use_container_width=True):

    results = recommend(selected_movie)

    if results:

        st.success(f"Movies similar to {selected_movie}")

        st.markdown("### 🎯 Your Top 5 Recommendations")

        columns = st.columns(5)

        for rank, (column, movie) in enumerate(
            zip(columns, results), start=1
        ):

            with column:

                poster_url = get_movie_poster(movie["title"])

                if poster_url:
                    st.image(
                        poster_url,
                        caption=movie["title"],
                        width="stretch"
                    )
                else:
                    st.markdown(
                        """
                        <div style="
                            height:230px;
                            background:#252a3a;
                            border-radius:10px;
                            display:flex;
                            align-items:center;
                            justify-content:center;
                            color:#aaaaaa;
                            font-size:45px;">
                            🎬
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    st.caption("Poster unavailable")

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
# ABOUT SECTION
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
