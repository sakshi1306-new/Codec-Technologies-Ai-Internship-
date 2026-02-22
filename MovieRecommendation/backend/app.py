from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import pandas as pd
import os
import requests
from data_preprocessing import load_data, preprocess_data
from recommender import ContentBasedRecommender, CollaborativeRecommender

# Configuration
FRONTEND_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../frontend')
TMDB_API_KEY = os.environ.get('TMDB_API_KEY') or '15d2ea6d0dc1d476efbca3eba2b9bbfb' # Using a demo key or placeholder
POSTER_CACHE = {}

app = Flask(__name__, static_folder=FRONTEND_FOLDER, static_url_path='')
CORS(app)  # Enable CORS for frontend communication

def fetch_movie_poster(title):
    """Fetches movie poster URL from TMDB API."""
    if title in POSTER_CACHE:
        return POSTER_CACHE[title]
    
    try:
        url = f"https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&query={title}"
        response = requests.get(url)
        data = response.json()
        
        if data['results']:
            poster_path = data['results'][0].get('poster_path')
            if poster_path:
                full_url = f"https://image.tmdb.org/t/p/w500{poster_path}"
                POSTER_CACHE[title] = full_url
                return full_url
    except Exception as e:
        print(f"Error fetching poster for {title}: {e}")
    
    return None

# Load and Preprocess Data
try:
    movies, ratings = load_data()
    movies, user_item_matrix = preprocess_data(movies, ratings)

    # Initialize Recommenders
    content_recommender = ContentBasedRecommender(movies)
    collaborative_recommender = CollaborativeRecommender(user_item_matrix)
    print("Recommender systems initialized successfully.")
except Exception as e:
    print(f"Error initializing recommenders: {e}")
    movies = pd.DataFrame() # Fallback
    user_item_matrix = pd.DataFrame()

@app.route('/')
def serve_frontend():
    """Serves the frontend index.html."""
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    """Serves static files (CSS, JS) from the frontend folder."""
    if os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    return jsonify({'error': 'File not found'}), 404

@app.route('/movies', methods=['GET'])
def get_movies():
    """Returns a list of all movies for the dropdown."""
    if movies.empty:
        return jsonify([])
    movie_list = movies[['title']].to_dict(orient='records')
    return jsonify(movie_list)

@app.route('/recommend/content', methods=['GET'])
def recommend_content():
    title = request.args.get('title')
    if not title:
        return jsonify({'error': 'Title parameter is required'}), 400
    
    try:
        recommendations = content_recommender.recommend(title)
        
        # Get full movie details
        recommended_movies = movies[movies['title'].isin(recommendations)]
        response_data = recommended_movies[['title', 'genres', 'language']].to_dict(orient='records')
        
        # Add dynamic posters
        for movie in response_data:
            poster = fetch_movie_poster(movie['title'])
            if poster:
                movie['poster_url'] = poster
            # Else keep existing or it will be undefined, handled by frontend fallback
        
        return jsonify({'recommendations': response_data})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/recommend/collaborative', methods=['GET'])
def recommend_collaborative():
    try:
        user_id = int(request.args.get('user_id'))
    except (ValueError, TypeError):
        return jsonify({'error': 'Valid User ID is required'}), 400
    
    try:
        recommended_movie_ids = collaborative_recommender.recommend(user_id)
        
        # Get full movie details
        if not movies.empty:
            recommended_movies = movies[movies['movieId'].isin(recommended_movie_ids)]
            response_data = recommended_movies[['title', 'genres', 'language']].to_dict(orient='records')
            
            # Add dynamic posters
            for movie in response_data:
                poster = fetch_movie_poster(movie['title'])
                if poster:
                    movie['poster_url'] = poster
        else:
            response_data = []
        
        return jsonify({'recommendations': response_data})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.errorhandler(404)
def not_found(e):
    return jsonify({'error': 'Resource not found'}), 404

if __name__ == '__main__':
    print(f"Serving frontend from: {FRONTEND_FOLDER}")
    app.run(debug=True, port=5000)
