from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import os
from dotenv import load_dotenv

from models.crop_recommender import CropRecommender
from models.fertilizer_recommender import FertilizerRecommender
from services.weather_service import WeatherService

load_dotenv()

app = Flask(__name__)
CORS(app)

# Initialize models
crop_model = CropRecommender()
fertilizer_model = FertilizerRecommender()

# Load pre-trained models if they exist
if os.path.exists('models/saved/crop_model.pkl'):
    try:
        crop_model.load_model()
        print("✅ ML models loaded successfully!")
    except Exception as e:
        print(f"⚠️ Could not load models: {e}")
        print("Please run train_models.py first")

# Initialize weather service
weather_api_key = os.getenv('OPENWEATHER_API_KEY', 'demo_key')
weather_service = WeatherService(api_key=weather_api_key)

# ============= ENDPOINTS =============

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'version': '1.0.0',
        'models_loaded': crop_model.model is not None
    })

@app.route('/api/analyze', methods=['POST'])
def analyze_farm():
    """
    Complete farm analysis
    
    Request body:
    {
        "location": {"lat": 28.6139, "lng": 77.2090},
        "soil_data": {
            "N": 40,
            "P": 30,
            "K": 35,
            "ph": 6.5,
            "organic_matter": 2.5,
            "moisture": 45
        },
        "area_hectares": 2.5
    }
    """
    try:
        data = request.json
        
        # Validate required fields
        if not data.get('location') or not data.get('soil_data'):
            return jsonify({
                'success': False,
                'error': 'Missing required fields: location and soil_data'
            }), 400
        
        # Get weather data
        weather = weather_service.get_current_weather(
            data['location']['lat'],
            data['location']['lng']
        )
        
        forecast = weather_service.get_forecast(
            data['location']['lat'],
            data['location']['lng']
        )
        
        # Prepare soil data for crop prediction
        soil_for_prediction = {
            'N': data['soil_data']['N'],
            'P': data['soil_data']['P'],
            'K': data['soil_data']['K'],
            'temperature': weather['temperature'],
            'humidity': weather['humidity'],
            'ph': data['soil_data']['ph'],
            'rainfall': weather['rainfall'] if weather['rainfall'] > 0 else 100  # Default rainfall
        }
        
        # Get crop recommendations
        crops = crop_model.predict(soil_for_prediction)
        
        # Get fertilizer recommendations for top crop
        top_crop = crops[0]['crop']
        fertilizer = fertilizer_model.recommend(
            crop=top_crop,
            current_npk={
                'N': data['soil_data']['N'],
                'P': data['soil_data']['P'],
                'K': data['soil_data']['K']
            },
            soil_ph=data['soil_data']['ph'],
            area_hectares=data.get('area_hectares', 1)
        )
        
        # Calculate water requirements
        water_plan = weather_service.calculate_water_requirement(
            crop=top_crop,
            area_hectares=data.get('area_hectares', 1),
            forecast=forecast
        )
        
        # Soil health assessment
        soil_health = assess_soil_health(data['soil_data'])
        
        return jsonify({
            'success': True,
            'analysis': {
                'soil_health': soil_health,
                'weather': weather,
                'crop_recommendations': crops,
                'fertilizer_plan': fertilizer,
                'water_management': water_plan,
                'forecast_summary': forecast[:8]  # Next 24 hours
            }
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/crops/recommend', methods=['POST'])
def recommend_crops():
    """Get crop recommendations only"""
    try:
        data = request.json
        crops = crop_model.predict(data)
        return jsonify({'success': True, 'crops': crops})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/fertilizer/calculate', methods=['POST'])
def calculate_fertilizer():
    """Calculate fertilizer requirements"""
    try:
        data = request.json
        result = fertilizer_model.recommend(
            crop=data['crop'],
            current_npk=data['current_npk'],
            soil_ph=data['soil_ph'],
            area_hectares=data.get('area_hectares', 1)
        )
        return jsonify({'success': True, 'fertilizer': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/weather/current', methods=['GET'])
def get_weather():
    """Get current weather"""
    try:
        lat = float(request.args.get('lat'))
        lon = float(request.args.get('lon'))
        weather = weather_service.get_current_weather(lat, lon)
        return jsonify({'success': True, 'weather': weather})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/water/calculate', methods=['POST'])
def calculate_water():
    """Calculate water requirements"""
    try:
        data = request.json
        forecast = weather_service.get_forecast(
            data['location']['lat'],
            data['location']['lng']
        )
        water_plan = weather_service.calculate_water_requirement(
            crop=data['crop'],
            area_hectares=data['area_hectares'],
            forecast=forecast
        )
        return jsonify({'success': True, 'water_plan': water_plan})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ============= HELPER FUNCTIONS =============

def assess_soil_health(soil_data):
    """Assess overall soil health"""
    score = 0
    issues = []
    recommendations = []
    
    # pH assessment
    ph = soil_data['ph']
    if 6.0 <= ph <= 7.5:
        score += 25
    else:
        issues.append(f"pH {ph} is not optimal (ideal: 6.0-7.5)")
        if ph < 6.0:
            recommendations.append("Add agricultural lime to increase pH")
        else:
            recommendations.append("Add sulfur or organic compost to decrease pH")
    
    # NPK assessment
    npk_optimal = {'N': (40, 80), 'P': (25, 60), 'K': (30, 70)}
    for nutrient, (low, high) in npk_optimal.items():
        value = soil_data[nutrient]
        if low <= value <= high:
            score += 25
        elif value < low:
            issues.append(f"Low {nutrient} ({value} kg/ha)")
            recommendations.append(f"Apply {nutrient}-rich fertilizer")
        else:
            issues.append(f"High {nutrient} ({value} kg/ha) - may need adjustment")
    
    # Organic matter
    om = soil_data.get('organic_matter', 0)
    if om >= 2.0:
        score += 25
    else:
        issues.append(f"Low organic matter ({om}%)")
        recommendations.append("Add compost, manure, or green manure to improve soil structure")
    
    # Overall rating
    if score >= 75:
        rating = "Excellent"
        color = "green"
    elif score >= 50:
        rating = "Good"
        color = "yellow"
    elif score >= 25:
        rating = "Fair"
        color = "orange"
    else:
        rating = "Poor"
        color = "red"
    
    return {
        'score': score,
        'rating': rating,
        'color': color,
        'issues': issues,
        'recommendations': recommendations
    }

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
