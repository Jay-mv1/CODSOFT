import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import streamlit as st

# Set up page configuration
st.set_page_config(page_title="AI Movie Recommender", page_icon="🎬", layout="centered")

st.title("🎬Content-Based Movie Recommender")
st.write("Select a movie you like, and our vector-space engine will calculate the closest structural matches based on genres!")

st.markdown(
    """
    <style>
    div[data-baseweb="select"], 
    div[data-baseweb="select"] * {
        cursor: pointer !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)
# 1. CREATE MOCK DATASET
# In production, this would be a large CSV file.
@st.cache_data
def load_data():
    movies_data = {
        "Movie Title": [
            "The Dark Knight", "Inception", "Interstellar", "The Matrix", 
            "Spirited Away", "Your Name", "Toy Story", "Finding Nemo",
            "The Hangover", "Superbad", "Step Brothers", "Anchorman",
            "The Conjuring", "Hereditary", "A Quiet Place", "It",
            "The Notebook", "La La Land", "Pride & Prejudice", "About Time"
        ],
        "Action":   [1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        "Sci-Fi":   [0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        "Drama":    [1, 1, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 1, 1, 1],
        "Animation":[0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        "Fantasy":  [0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        "Comedy":   [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1],
        "Horror":   [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0],
        "Romance":  [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1]
    }
    return pd.DataFrame(movies_data)

df = load_data()

# 2. SEPARATE EXTRACTION MATRICES
# Extract just the numerical genre columns (the vectors)
genre_features = df.drop(columns=["Movie Title"])

# Compute the Cosine Similarity Matrix (compares every movie vector to every other movie vector)
cosine_sim = cosine_similarity(genre_features)

# Convert matrix to a readable DataFrame indexed by movie titles
sim_df = pd.DataFrame(cosine_sim, index=df["Movie Title"], columns=df["Movie Title"])


# 3. RECOMMENDATION ENGINE FUNCTION
def get_recommendations(target_movie, num_recommendations=4):
    # Pull the similarity scores for the chosen movie
    movie_scores = sim_df[target_movie]
    
    # Sort scores in descending order and skip the first one (since a movie is 100% similar to itself)
    recommendations = movie_scores.sort_values(ascending=False).iloc[1:num_recommendations+1]
    
    return recommendations


# 4. INTERACTIVE UI RENDER
# Dropdown menu for selecting a movie
selected_movie = st.selectbox("Choose a movie you've watched:", df["Movie Title"].tolist())

if selected_movie:
    st.write(f"### Because you liked **{selected_movie}**, we recommend:")
    
    # Run engine
    results = get_recommendations(selected_movie)
    
    st.write("")
    # Display the recommendations cleanly inside UI layout cards
    cols = st.columns(4)
    for i, (movie, score) in enumerate(results.items()):
        with cols[i]:
            st.markdown(
                f"""
                <div style="background-color: #262730; padding: 15px; border-radius: 10px; border: 1px solid #4A90E2; text-align: center; min-height: 120px; display: flex; flex-direction: column; justify-content: center; align-items: center;">
                    <span style="font-size: 24px;">🎬</span>
                    <strong style="color: #ffffff; font-size: 14px; display: block; margin-top: 5px;">{movie}</strong>
                    <span style="color: #4A90E2; font-size: 12px; font-weight: bold; margin-top: 3px;">Match: {int(score * 100)}%</span>
                </div>
                """, 
                unsafe_allow_html=True
            )

st.write("---")
st.write("### 🧠 How the Math Works")
st.write("Each movie is represented as a high-dimensional vector of genres (1s and 0s). The engine computes the angle between these vectors using **Cosine Similarity**:")
st.latex(r"Text\ Similarity = \cos(\theta) = \frac{A \cdot B}{\|A\| \|B\|}")
st.write("A score of **100% (1.0)** means identical genre profiles, while **0%** means completely orthogonal vectors with zero shared traits.")