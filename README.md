# 🌾 Smart Farming Assistant - ML Agriculture Application

AI-powered application to help farmers analyze soil health, weather conditions, and get crop & fertilizer recommendations.

## Features

- 🌱 **Crop Recommendations** - ML-based suggestions for best crops to grow
- 💧 **Water Management** - Irrigation requirements based on weather forecast
- 🧪 **Fertilizer Calculator** - Precise NPK recommendations
- 🌡️ **Weather Integration** - Real-time weather data and forecasts
- 📊 **Soil Health Analysis** - Complete soil health scoring

## Tech Stack

**Backend:**
- Python 3.9+
- Flask (REST API)
- scikit-learn (Machine Learning)
- OpenWeatherMap API

**Frontend:**
- React.js
- Modern CSS

**Database:**
- PostgreSQL (optional for Day 1-3)

## Quick Start

### Prerequisites
```bash
- Python 3.9+
- Node.js 16+
- pip
- npm
```

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create `.env` file:
```bash
OPENWEATHER_API_KEY=your_api_key_here
```

5. Download training data:
- Download [Crop Recommendation Dataset](https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset)
- Place `Crop_recommendation.csv` in `data/raw/crop_recommendation.csv`

6. Train ML models:
```bash
python train_models.py
```

7. Run the backend:
```bash
python app.py
```

Backend will run on `http://localhost:5000`

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start development server:
```bash
npm start
```

Frontend will run on `http://localhost:3000`

## Docker Deployment

```bash
docker-compose up --build
```

Access the app at `http://localhost:3000`

## API Endpoints

### Complete Analysis
```
POST /api/analyze
```

### Crop Recommendations
```
POST /api/crops/recommend
```

### Fertilizer Calculator
```
POST /api/fertilizer/calculate
```

### Weather Data
```
GET /api/weather/current?lat=28.6139&lon=77.2090
```

### Water Requirements
```
POST /api/water/calculate
```

## Project Structure

```
agri-ml-project/
├── backend/
│   ├── models/
│   │   ├── crop_recommender.py
│   │   ├── fertilizer_recommender.py
│   │   └── saved/
│   ├── services/
│   │   └── weather_service.py
│   ├── data/
│   │   ├── raw/
│   │   └── processed/
│   ├── app.py
│   ├── train_models.py
│   ├── test_api.py
│   ├── requirements.txt
│   └── .env
├── frontend/
│   ├── src/
│   │   ├── App.js
│   │   ├── App.css
│   │   └── index.js
│   ├── public/
│   │   └── index.html
│   └── package.json
├── docker-compose.yml
├── README.md
└── SETUP_GUIDE.md
```

## Usage

1. Enter your farm's location (latitude/longitude)
2. Input soil test results (N, P, K, pH, organic matter)
3. Specify farm area in hectares
4. Click "Get Recommendations"
5. Review crop suggestions, fertilizer plan, and water management advice

## Sample Input

```json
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
```

## Development Roadmap

### Phase 1 (Days 1-3) ✅
- ML models for crop & fertilizer recommendations
- Weather integration
- Basic web interface
- REST API

### Phase 2 (Future)
- [ ] Mobile app (React Native)
- [ ] User authentication
- [ ] Historical data tracking
- [ ] Image-based soil analysis
- [ ] Multilingual support
- [ ] Offline mode
- [ ] SMS notifications
- [ ] Market price integration

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License

## Support

For issues and questions, please open an issue on GitHub.

## Acknowledgments

- OpenWeatherMap for weather data
- Kaggle for training datasets
- Agricultural research papers for crop requirements data

---

Built with ❤️ for farmers
