# Movie Recommendation System

A full-stack AI project implementing Content-Based and Collaborative Filtering for movie recommendations.

## Features

- **Content-Based Filtering**: Recommends movies similar to a selected movie using TF-IDF and Cosine Similarity on movie genres.
- **Collaborative Filtering**: Recommends movies based on user similarity using User-Item Matrix and Cosine Similarity.
- **Modern UI**: Dark-themed, responsive, and interactive frontend.

## Project Structure

```
MovieRecommendation/
│
├── backend/
│   ├── app.py                 # Flask API
│   ├── recommender.py         # Recommendation Logic
│   ├── data_preprocessing.py  # Data Loading & Processing
│   └── data/
│       ├── movies.csv         # Synthetic Movie Data
│       └── ratings.csv        # Synthetic Rating Data
│
├── frontend/
│   ├── index.html             # Main UI
│   ├── style.css              # Styles
│   └── script.js              # Frontend Logic
│
├── requirements.txt           # Python Dependencies
└── README.md                  # Project Documentation
```

## Setup Instructions

### Prerequisites
- Python 3.8+
- pip

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Backend
Navigate to the `backend` directory and start the Flask server:
```bash
cd backend
python app.py
```
The server will start at `http://127.0.0.1:5000`.

### 3. Run the Frontend
Simply open `frontend/index.html` in your web browser.

## Usage
1. **Content-Based**: Select a movie from the dropdown to see similar movies.
2. **Collaborative**: Enter a User ID (e.g., 1, 2, 3...) to see personalized recommendations based on similar users.
