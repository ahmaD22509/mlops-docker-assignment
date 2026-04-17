"""
Flask API for Iris ML Model Prediction
Endpoints:
  - GET /: Health check
  - POST /predict: Make predictions on iris features
"""

import pickle
import json
from flask import Flask, request, jsonify
import numpy as np

app = Flask(__name__)

# Load the trained model
try:
    with open('model.pkl', 'rb') as f:
        model = pickle.load(f)
    print("Model loaded successfully!")
except FileNotFoundError:
    print("Error: model.pkl not found. Please run train.py first.")
    model = None

# Iris class names
iris_classes = {
    0: "setosa",
    1: "versicolor",
    2: "virginica"
}


@app.route('/', methods=['GET'])
def home():
    """Health check endpoint"""
    return jsonify({"message": "Iris ML API is running"}), 200


@app.route('/predict', methods=['POST'])
def predict():
    """
    Predict Iris species based on features
    
    Expected JSON:
    {
        "sepal_length": 5.1,
        "sepal_width": 3.5,
        "petal_length": 1.4,
        "petal_width": 0.2
    }
    
    Returns:
    {
        "prediction": "setosa",
        "confidence": 0.95
    }
    """
    
    if model is None:
        return jsonify({"error": "Model not loaded"}), 500
    
    try:
        # Get JSON data
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
        if not data or not all(field in data for field in required_fields):
            return jsonify({
                "error": "Missing required fields",
                "required_fields": required_fields
            }), 400
        
        # Extract features
        try:
            features = np.array([[
                float(data['sepal_length']),
                float(data['sepal_width']),
                float(data['petal_length']),
                float(data['petal_width'])
            ]])
        except (ValueError, TypeError):
            return jsonify({
                "error": "Invalid input values. All fields must be numeric."
            }), 400
        
        # Validate feature ranges (typical iris ranges)
        if np.any(features < 0) or np.any(features > 10):
            return jsonify({
                "error": "Feature values out of expected range (0-10)"
            }), 400
        
        # Make prediction
        prediction_idx = model.predict(features)[0]
        prediction_proba = model.predict_proba(features)[0]
        confidence = float(np.max(prediction_proba))
        
        # Get prediction name
        prediction_name = iris_classes[prediction_idx]
        
        return jsonify({
            "prediction": prediction_name,
            "confidence": round(confidence, 4),
            "probabilities": {
                "setosa": round(float(prediction_proba[0]), 4),
                "versicolor": round(float(prediction_proba[1]), 4),
                "virginica": round(float(prediction_proba[2]), 4)
            }
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({"error": "Endpoint not found"}), 404


@app.errorhandler(405)
def method_not_allowed(error):
    """Handle 405 errors"""
    return jsonify({"error": "Method not allowed"}), 405


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
