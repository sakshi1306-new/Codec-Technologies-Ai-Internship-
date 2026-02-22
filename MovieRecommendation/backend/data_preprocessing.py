import pandas as pd
import os

def load_data():
    """Loads movies and ratings data from CSV files."""
    movies_path = os.path.join(os.path.dirname(__file__), 'data', 'movies.csv')
    ratings_path = os.path.join(os.path.dirname(__file__), 'data', 'ratings.csv')
    
    movies = pd.read_csv(movies_path)
    ratings = pd.read_csv(ratings_path)
    return movies, ratings

def preprocess_data(movies, ratings):
    """
    Preprocesses data for content-based and collaborative filtering.
    """
    # Content-Based: Clean genres (convert to string if necessary, though list is better for some models, here we use string for TF-IDF)
    movies['genres'] = movies['genres'].fillna('')
    
    # Collaborative: Create User-Item Matrix
    user_item_matrix = ratings.pivot(index='userId', columns='movieId', values='rating').fillna(0)
    
    return movies, user_item_matrix

if __name__ == "__main__":
    movies, ratings = load_data()
    movies_processed, user_item_matrix = preprocess_data(movies, ratings)
    print("Movies Head:\n", movies_processed.head())
    print("\nUser-Item Matrix Shape:", user_item_matrix.shape)
