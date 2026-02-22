import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.metrics import mean_squared_error
from math import sqrt
import numpy as np

class ContentBasedRecommender:
    def __init__(self, movies_df):
        self.movies_df = movies_df
        self.tfidf_matrix = None
        self.cosine_sim = None
        self.indices = None
        self._prepare_model()

    def _prepare_model(self):
        # TF-IDF Vectorizer
        tfidf = TfidfVectorizer(stop_words='english')
        self.tfidf_matrix = tfidf.fit_transform(self.movies_df['genres'])
        
        # Compute Cosine Similarity matrix
        self.cosine_sim = cosine_similarity(self.tfidf_matrix, self.tfidf_matrix)
        
        # Construct a reverse map of indices and movie titles
        self.indices = pd.Series(self.movies_df.index, index=self.movies_df['title']).drop_duplicates()

    def recommend(self, title, num_recommendations=5):
        if title not in self.indices:
            return []

        idx = self.indices[title]
        
        # Get pairwise similarity scores
        sim_scores = list(enumerate(self.cosine_sim[idx]))
        
        # Sort movies based on similarity scores
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        
        # Get scores of the most similar movies
        sim_scores = sim_scores[1:num_recommendations+1]
        
        movie_indices = [i[0] for i in sim_scores]
        
        return self.movies_df['title'].iloc[movie_indices].tolist()

class CollaborativeRecommender:
    def __init__(self, user_item_matrix):
        self.user_item_matrix = user_item_matrix
        self.user_similarity = None
        self._prepare_model()

    def _prepare_model(self):
        # Compute User Similarity
        self.user_similarity = cosine_similarity(self.user_item_matrix)

    def recommend(self, user_id, num_recommendations=5):
        # Adjust user_id to 0-indexed index if necessary, assuming user_id matches index for simplicity or use mapping
        # Here assuming user_id 1 maps to index 0, etc. if index is sorted
        
        try:
            user_idx = self.user_item_matrix.index.get_loc(user_id)
        except KeyError:
            return []

        # Get similarity scores for this user
        sim_scores = list(enumerate(self.user_similarity[user_idx]))
        
        # Sort based on similarity
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        
        # Get similar users (excluding self)
        sim_users_indices = [i[0] for i in sim_scores[1:6]] # Top 5 similar users
        
        # Aggregate ratings from similar users
        similar_users_ratings = self.user_item_matrix.iloc[sim_users_indices]
        
        # Calculate mean rating for each movie by similar users
        mean_ratings = similar_users_ratings.mean(axis=0)
        
        # Propagate movies that the target user hasn't watched yet (rating is 0)
        user_ratings = self.user_item_matrix.iloc[user_idx]
        unseen_movies = user_ratings[user_ratings == 0].index
        
        # Recommend movies with highest predicted rating
        recommendations = mean_ratings.loc[unseen_movies].sort_values(ascending=False).head(num_recommendations)
        
        # Map movieIds back to titles (need movies_df for this, but simplistic approach here returns IDs)
        # We will handle title mapping in the API layer or pass movies df here.
        # Let's return Movie IDs for now
        return recommendations.index.tolist()

    def evaluate_rmse(self, test_data_matrix):
        # Simplified RMSE on training data for demonstration (usually split train/test)
        # Predicting all ratings
        user_prediction = self.user_similarity.dot(self.user_item_matrix) / np.array([np.abs(self.user_similarity).sum(axis=1)]).T
        
        # Flatten to compare
        prediction_flatten = user_prediction[self.user_item_matrix.nonzero()].flatten()
        actual_flatten = self.user_item_matrix.values[self.user_item_matrix.nonzero()].flatten()
        
        mse = mean_squared_error(prediction_flatten, actual_flatten)
        return sqrt(mse)
