import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

def load_data():
    ratings = pd.read_csv("data/ratings.csv")
    movies = pd.read_csv("data/movies.csv")
    return ratings, movies

def create_matrix(ratings):
    user_item_matrix = ratings.pivot_table(
        index='userId',
        columns='movieId',
        values='rating'
    ).fillna(0)
    return user_item_matrix

def compute_similarity(matrix):
    similarity = cosine_similarity(matrix)
    return similarity

def recommend(user_id, matrix, similarity, movies, top_n=5):
    user_index = user_id - 1  # index starts from 0

    similar_users = list(enumerate(similarity[user_index]))
    similar_users = sorted(similar_users, key=lambda x: x[1], reverse=True)[1:6]

    recommended_movies = set()

    for sim_user in similar_users:
        sim_user_id = sim_user[0] + 1
        user_movies = matrix.loc[sim_user_id]

        top_movies = user_movies.sort_values(ascending=False).head(5).index.tolist()
        recommended_movies.update(top_movies)

    recommended_movies = list(recommended_movies)[:top_n]

    movie_names = movies[movies['movieId'].isin(recommended_movies)]['title'].tolist()

    return movie_names