from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import joblib
import os
import numpy as np

app = Flask(__name__)
CORS(app)

# Load the saved model and vectorizer
MODEL_PATH = 'model/spam_model.pkl'
VECTORIZER_PATH = 'model/vectorizer.pkl'
INFO_PATH = 'model/model_info.txt'

model = None
vectorizer = None
model_accuracy = "N/A"
model_name = "N/A"

def load_resources():
    global model, vectorizer, model_accuracy, model_name
    try:
        if os.path.exists(MODEL_PATH) and os.path.exists(VECTORIZER_PATH):
            model = joblib.load(MODEL_PATH)
            vectorizer = joblib.load(VECTORIZER_PATH)
            print("Model and Vectorizer loaded successfully.")
            
            if os.path.exists(INFO_PATH):
                with open(INFO_PATH, 'r') as f:
                    lines = f.readlines()
                    for line in lines:
                        if "Model:" in line:
                            model_name = line.split(":")[1].strip()
                        if "Accuracy:" in line:
                            model_accuracy = line.split(":")[1].strip()
        else:
            print("Model files not found. Please run train_model.py first.")
    except Exception as e:
        print(f"Error loading resources: {e}")

# Initial load
load_resources()

@app.route('/')
def index():
    return render_template('index.html', accuracy=model_accuracy, model_type=model_name)

@app.route('/predict', methods=['POST'])
def predict():
    if model is None or vectorizer is None:
        return jsonify({'error': 'Model not loaded. Contact administrator.'}), 500
    
    try:
        data = request.get_json()
        email_content = data.get('email', '')
        
        if not email_content:
            return jsonify({'error': 'No email content provided.'}), 400
        
        # Vectorize the input
        vectorized_input = vectorizer.transform([email_content])
        
        # Predict
        prediction_code = model.predict(vectorized_input)[0]
        prediction = "Spam" if prediction_code == 1 else "Not Spam"
        
        # Get confidence (if model supports probability)
        confidence = 100.0
        if hasattr(model, "predict_proba"):
            probs = model.predict_proba(vectorized_input)[0]
            confidence = float(np.max(probs)) * 100
        elif hasattr(model, "decision_function"):
            # LinearSVC doesn't have predict_proba by default
            # We can use decision_function to estimate "confidence"
            score = model.decision_function(vectorized_input)[0]
            # Simple sigmoid approximation for confidence
            confidence = (1 / (1 + np.exp(-abs(score)))) * 100
            
        return jsonify({
            'prediction': prediction,
            'confidence': f"{confidence:.2f}%"
        })
        
    except Exception as e:
        return jsonify({'error': f"Prediction failed: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
