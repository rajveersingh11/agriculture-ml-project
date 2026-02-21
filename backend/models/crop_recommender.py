import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import joblib
import os

class CropRecommender:
    def __init__(self):
        self.model = None
        self.scaler = StandardScaler()
        self.crops = []
        
    def train(self, data_path):
        """Train the crop recommendation model"""
        # Load data
        df = pd.read_csv(data_path)
        
        # Features: N, P, K, temperature, humidity, ph, rainfall
        X = df[['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']]
        y = df['label']  # Crop names
        
        self.crops = y.unique().tolist()
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train model
        self.model = RandomForestClassifier(
            n_estimators=100,
            max_depth=20,
            random_state=42,
            n_jobs=-1
        )
        self.model.fit(X_train_scaled, y_train)
        
        # Evaluate
        train_score = self.model.score(X_train_scaled, y_train)
        test_score = self.model.score(X_test_scaled, y_test)
        
        print(f"Train Accuracy: {train_score:.2%}")
        print(f"Test Accuracy: {test_score:.2%}")
        
        # Create saved directory if it doesn't exist
        os.makedirs('models/saved', exist_ok=True)
        
        # Save model
        joblib.dump(self.model, 'models/saved/crop_model.pkl')
        joblib.dump(self.scaler, 'models/saved/crop_scaler.pkl')
        joblib.dump(self.crops, 'models/saved/crop_labels.pkl')
        
        print("✅ Models saved successfully!")
        
    def predict(self, soil_data):
        """
        Predict best crops for given soil conditions
        
        Args:
            soil_data: dict with keys N, P, K, temperature, humidity, ph, rainfall
            
        Returns:
            list of top 3 crops with probabilities
        """
        features = np.array([[
            soil_data['N'],
            soil_data['P'],
            soil_data['K'],
            soil_data['temperature'],
            soil_data['humidity'],
            soil_data['ph'],
            soil_data['rainfall']
        ]])
        
        features_scaled = self.scaler.transform(features)
        
        # Get probabilities for all crops
        probabilities = self.model.predict_proba(features_scaled)[0]
        
        # Get top 3 crops
        top_indices = np.argsort(probabilities)[-3:][::-1]
        
        recommendations = []
        for idx in top_indices:
            recommendations.append({
                'crop': self.crops[idx],
                'confidence': float(probabilities[idx]),
                'suitability': self._get_suitability_score(probabilities[idx])
            })
        
        return recommendations
    
    def _get_suitability_score(self, probability):
        """Convert probability to suitability rating"""
        if probability > 0.8:
            return "Highly Suitable"
        elif probability > 0.6:
            return "Suitable"
        elif probability > 0.4:
            return "Moderately Suitable"
        else:
            return "Not Recommended"
    
    def load_model(self):
        """Load pre-trained model"""
        self.model = joblib.load('models/saved/crop_model.pkl')
        self.scaler = joblib.load('models/saved/crop_scaler.pkl')
        self.crops = joblib.load('models/saved/crop_labels.pkl')
        print("✅ Model loaded successfully!")
