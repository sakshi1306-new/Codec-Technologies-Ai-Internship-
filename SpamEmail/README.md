# Spam Email Classifier

A production-ready spam email classification web application built with Python Flask and Scikit-learn.

## Features
- **Machine Learning**: Uses TF-IDF Vectorization and compares Naive Bayes vs LinearSVC to select the best performer.
- **Modern UI**: Premium Glassmorphism design with sleek animations and responsive layout.
- **REST API**: Flask-based API for real-time predictions.
- **Confidence Scoring**: Provides a confidence percentage for each prediction.

## Tech Stack
- **Frontend**: HTML5, CSS3 (Vanilla), JavaScript (Vanilla)
- **Backend**: Python Flask, Flask-CORS
- **ML**: Scikit-Learn, Pandas, NumPy, Joblib

## Installation

1. **Clone the repository** (if applicable) or navigate to the project folder.
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### 1. Train the Model
The app requires a trained model to function. Run the training script first:
```bash
python model/train_model.py
```
This will generate `spam_model.pkl` and `vectorizer.pkl` in the `model/` directory.

### 2. Run the Server
Start the Flask application:
```bash
python app.py
```
The application will be available at `http://localhost:5000`.

## API Endpoint

### POST `/predict`
Accepts a JSON object with the email content.

**Request:**
```json
{
  "email": "Your email content here..."
}
```

**Example curl request:**
```bash
curl -X POST http://localhost:5000/predict \
     -H "Content-Type: application/json" \
     -d '{"email": "Congratulations! You won a $1000 prize. Click here to claim."}'
```

**Response:**
```json
{
  "prediction": "Spam",
  "confidence": "95.50%"
}
```

## Folder Structure
- `app.py`: Main Flask application.
- `model/`: Contains training script and saved model artifacts.
- `static/`: CSS and Frontend JS.
- `templates/`: HTML templates.
- `requirements.txt`: Python dependencies.

## UI Screenshots
*(Placeholder for screenshots)*

---
Developed by Antigravity AI
