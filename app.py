import streamlit as st
from recommender import load_data, create_matrix, compute_similarity, recommend

st.title("🛍️ Product Recommendation System")

# Load data
ratings, movies = load_data()
matrix = create_matrix(ratings)
similarity = compute_similarity(matrix)

user_id = st.number_input("Enter User ID", min_value=1, step=1)

if st.button("Get Recommendations"):
    try:
        recs = recommend(user_id, matrix, similarity, movies)

        st.subheader("Recommended Products:")
        for r in recs:
            st.write("👉", r)

    except:
        st.error("Invalid User ID")