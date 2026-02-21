"""
Train ML models for crop recommendation

Before running:
1. Download the dataset from Kaggle:
   https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset
2. Place Crop_recommendation.csv in data/raw/ folder
"""

from models.crop_recommender import CropRecommender
import os

def main():
    # Check if data file exists
    data_path = 'data/raw/crop_recommendation.csv'
    
    if not os.path.exists(data_path):
        print("❌ Dataset not found!")
        print(f"Please download the dataset and place it at: {data_path}")
        print("\nDownload from: https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset")
        return
    
    print("🚀 Starting model training...")
    print("="*50)
    
    # Train crop recommendation model
    crop_model = CropRecommender()
    crop_model.train(data_path)
    
    print("="*50)
    print("✅ All models trained and saved successfully!")
    print("\nYou can now run the application with: python app.py")

if __name__ == "__main__":
    main()
