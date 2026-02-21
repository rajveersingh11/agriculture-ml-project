import requests
from datetime import datetime

class WeatherService:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "http://api.openweathermap.org/data/2.5"
    
    def get_current_weather(self, lat, lon):
        """Get current weather for farm location"""
        url = f"{self.base_url}/weather"
        params = {
            'lat': lat,
            'lon': lon,
            'appid': self.api_key,
            'units': 'metric'
        }
        
        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            
            return {
                'temperature': data['main']['temp'],
                'humidity': data['main']['humidity'],
                'rainfall': data.get('rain', {}).get('1h', 0),
                'description': data['weather'][0]['description'],
                'wind_speed': data['wind']['speed'],
                'timestamp': datetime.now().isoformat()
            }
        except Exception as e:
            print(f"Weather API Error: {e}")
            # Return default values if API fails
            return {
                'temperature': 25,
                'humidity': 65,
                'rainfall': 0,
                'description': 'Data unavailable',
                'wind_speed': 0,
                'timestamp': datetime.now().isoformat()
            }
    
    def get_forecast(self, lat, lon, days=7):
        """Get weather forecast"""
        url = f"{self.base_url}/forecast"
        params = {
            'lat': lat,
            'lon': lon,
            'appid': self.api_key,
            'units': 'metric',
            'cnt': days * 8  # 3-hour intervals
        }
        
        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            
            forecast = []
            for item in data['list']:
                forecast.append({
                    'date': item['dt_txt'],
                    'temp': item['main']['temp'],
                    'humidity': item['main']['humidity'],
                    'rain_prob': item.get('pop', 0) * 100,
                    'rainfall': item.get('rain', {}).get('3h', 0)
                })
            
            return forecast
        except Exception as e:
            print(f"Forecast API Error: {e}")
            # Return default forecast if API fails
            return [{
                'date': datetime.now().isoformat(),
                'temp': 25,
                'humidity': 65,
                'rain_prob': 30,
                'rainfall': 0
            }]
    
    def calculate_water_requirement(self, crop, area_hectares, forecast):
        """Calculate irrigation needs based on forecast"""
        # Calculate total rainfall from forecast
        total_rainfall = sum(f['rainfall'] for f in forecast)
        avg_temp = sum(f['temp'] for f in forecast) / len(forecast) if forecast else 25
        
        # Crop water requirements (mm/day) - simplified
        crop_factors = {
            'rice': 8,
            'wheat': 4,
            'maize': 6,
            'corn': 6,
            'cotton': 5,
            'sugarcane': 7,
            'chickpea': 3,
            'kidneybeans': 4,
            'pigeonpeas': 4,
            'mothbeans': 3,
            'mungbean': 3,
            'blackgram': 4,
            'lentil': 3,
            'pomegranate': 5,
            'banana': 8,
            'mango': 5,
            'grapes': 6,
            'watermelon': 6,
            'muskmelon': 6,
            'apple': 5,
            'orange': 5,
            'papaya': 7,
            'coconut': 6,
            'jute': 6,
            'coffee': 5
        }
        
        daily_requirement = crop_factors.get(crop.lower(), 5)
        
        # Adjust for temperature (higher temp = more water needed)
        if avg_temp > 30:
            daily_requirement *= 1.2
        elif avg_temp > 35:
            daily_requirement *= 1.4
        
        # Calculate total water needed (convert to liters)
        total_needed = daily_requirement * 7 * area_hectares * 10000  # mm * days * hectares * m²/ha
        total_from_rain = total_rainfall * area_hectares * 10000
        
        irrigation_needed = max(0, total_needed - total_from_rain)
        
        return {
            'crop': crop,
            'period_days': 7,
            'total_water_needed_liters': round(total_needed, 2),
            'expected_rainfall_liters': round(total_from_rain, 2),
            'irrigation_needed_liters': round(irrigation_needed, 2),
            'daily_irrigation_liters': round(irrigation_needed / 7, 2),
            'recommendation': self._get_irrigation_advice(irrigation_needed, total_needed)
        }
    
    def _get_irrigation_advice(self, irrigation, total):
        """Generate irrigation advice"""
        ratio = irrigation / total if total > 0 else 0
        if ratio < 0.2:
            return "✅ Rainfall sufficient. Minimal irrigation needed."
        elif ratio < 0.5:
            return "⚠️ Light irrigation recommended (2-3 times/week)"
        elif ratio < 0.8:
            return "⚠️ Moderate irrigation required (daily light watering)"
        else:
            return "🚨 Heavy irrigation needed. Monitor soil moisture closely. Consider drip irrigation to optimize water use."
