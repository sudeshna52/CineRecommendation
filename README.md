# 🎬 CineRecommendation – Content-Based Movie Recommendation System

A content-based movie recommendation system that recommends the top 5 movies based on content similarity using the TMDB 5000 Movie Dataset.

## 📌 Project Overview

CineRecommendation analyzes movie overviews, genres, keywords, and cast information to identify movies with similar content. It uses Natural Language Processing (NLP), CountVectorizer, and Cosine Similarity to generate personalized movie recommendations.

## 🎯 Objectives

- Build a content-based movie recommendation system.
- Extract meaningful information from movie metadata.
- Convert textual data into numerical feature vectors.
- Calculate similarity between movies.
- Recommend the top 5 similar movies based on a selected title.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Libraries:** Pandas, NumPy, Scikit-learn
- **NLP Technique:** CountVectorizer
- **Similarity Measure:** Cosine Similarity
- **Development Environment:** Google Colab, Jupyter Notebook
- **Deployment (Optional):** Streamlit

## 📂 Dataset

**TMDB 5000 Movie Dataset**

The project uses two datasets:
- `tmdb_5000_movies.csv`
- `tmdb_5000_credits.csv`

The datasets contain movie information such as titles, overviews, genres, keywords, and cast details.

## ⚙️ Project Workflow

1. **Data Loading:** Load and merge the movie and credits datasets using movie IDs.
2. **Data Preprocessing:** Extract genres, keywords, and cast information from JSON-formatted columns.
3. **Feature Engineering:** Combine movie overview, genres, keywords, and top cast members into a single `tags` column.
4. **Text Cleaning:** Convert text to lowercase and remove punctuation and unnecessary characters.
5. **Vectorization:** Apply CountVectorizer to convert text into numerical feature vectors.
6. **Similarity Calculation:** Calculate cosine similarity between all movie vectors.
7. **Recommendation:** Retrieve the five most similar movies for a selected movie title.

## 🧠 Recommendation Method

**CountVectorizer:** Converts movie text descriptions into numerical feature vectors based on word frequency.

**Cosine Similarity:** Measures similarity between movie feature vectors. Higher similarity scores indicate greater content similarity.

## 💻 How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/sudeshna52/CineRecommendation.git
cd CineRecommendation
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Jupyter Notebook

Open `movieCredits.ipynb` in Jupyter Notebook or Google Colab and execute the cells.

### 4. Run the Optional Streamlit Application

```bash
streamlit run app.py
```

## 📊 Sample Recommendation

**Input Movie:** Avatar

**Top 5 Recommendations:**

| Rank | Recommended Movie | Similarity Score |
|---|---|---:|
| 1 | Aliens | 0.473 |
| 2 | Alien | 0.440 |
| 3 | Moonraker | 0.435 |
| 4 | Alien³ | 0.406 |
| 5 | Mission to Mars | 0.397 |

*Similarity scores are based on the generated movie feature vectors.*

## 📁 Project Structure

```text
CineRecommendation/
│
├── movieCredits.ipynb
├── app.py
├── movie_data.pkl
├── movie_similarity.pkl
├── movie_vectorizer.pkl
├── requirements.txt
└── README.md
```

## 🚀 Future Enhancements

- Integrate movie poster images.
- Develop an interactive recommendation interface.
- Explore TF-IDF vectorization.
- Improve recommendations using additional movie features.
- Incorporate collaborative filtering.

## 👩‍💻 Author

**Sudeshna Chakraborty**

GitHub: https://github.com/sudeshna52

---

⭐ If you find this project interesting, feel free to explore the repository!

**Dataset Credit:** TMDB 5000 Movie Dataset, available on Kaggle.
