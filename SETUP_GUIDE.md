# Setup Guide - Smart Farming Assistant

## Prerequisites

- Python 3.9 or higher
- Node.js 16 or higher
- npm or yarn
- Git (optional)

## Step-by-Step Setup

### 1. Download and Extract

Extract the zip file to your desired location:
```bash
unzip agri-ml-project.zip
cd agri-ml-project
```

### 2. Backend Setup

#### 2.1 Navigate to Backend
```bash
cd backend
```

#### 2.2 Create Virtual Environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 2.3 Install Dependencies
```bash
pip install -r requirements.txt
```

#### 2.4 Get OpenWeather API Key (FREE)
1. Go to https://openweathermap.org/api
2. Sign up for a free account
3. Generate an API key
4. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
5. Edit `.env` and add your API key:
   ```
   OPENWEATHER_API_KEY=your_actual_api_key_here
   ```

#### 2.5 Download Training Dataset
1. Go to https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset
2. Download `Crop_recommendation.csv`
3. Place it in `backend/data/raw/` folder
4. Rename it to `crop_recommendation.csv` if needed

#### 2.6 Train ML Models
```bash
python train_models.py
```

You should see output like:
```
Train Accuracy: 99.32%
Test Accuracy: 99.09%
✅ Models saved successfully!
```

#### 2.7 Test Backend
```bash
python app.py
```

Backend should now be running on `http://localhost:5000`

In a new terminal, test the API:
```bash
python test_api.py
```

### 3. Frontend Setup

#### 3.1 Navigate to Frontend
```bash
cd ../frontend  # From backend directory
# OR
cd frontend     # From project root
```

#### 3.2 Install Dependencies
```bash
npm install
```

This will install React and all required packages.

#### 3.3 Start Development Server
```bash
npm start
```

Frontend should automatically open in your browser at `http://localhost:3000`

### 4. Using the Application

1. **Enter Location**: Add your farm's latitude and longitude
   - You can use Google Maps to find coordinates
   - Example: Delhi, India = 28.6139, 77.2090

2. **Farm Area**: Enter your farm size in hectares

3. **Soil Test Results**:
   - N, P, K values (from soil testing lab)
   - pH level (6.0-7.5 is optimal)
   - Organic matter percentage

4. **Click "Get Recommendations"**

5. **Review Results**:
   - Soil health score and issues
   - Top 3 recommended crops
   - Fertilizer requirements (Urea, DAP, MOP)
   - 7-day irrigation plan

## Docker Deployment (Alternative)

If you prefer Docker:

```bash
# From project root
docker-compose up --build
```

Access:
- Frontend: http://localhost:3000
- Backend API: http://localhost:5000

## Troubleshooting

### Backend Issues

**Problem**: "ModuleNotFoundError: No module named 'flask'"
**Solution**: Make sure you activated the virtual environment and ran `pip install -r requirements.txt`

**Problem**: "Dataset not found"
**Solution**: Download the Kaggle dataset and place it in `backend/data/raw/crop_recommendation.csv`

**Problem**: Weather API not working
**Solution**: Check your `.env` file has a valid OpenWeather API key

### Frontend Issues

**Problem**: "Error: Could not connect to backend"
**Solution**: Make sure backend is running on port 5000

**Problem**: npm install fails
**Solution**: Delete `node_modules` and `package-lock.json`, then run `npm install` again

**Problem**: Page doesn't load
**Solution**: Check console for errors. Make sure you're accessing http://localhost:3000

## Sample Data for Testing

If you don't have real soil test data, try these:

**Good Soil for Rice:**
- N: 80, P: 40, K: 40
- pH: 6.5, Organic Matter: 3.0
- Location: 28.6139, 77.2090

**Good Soil for Wheat:**
- N: 120, P: 60, K: 40
- pH: 7.0, Organic Matter: 2.5
- Location: 30.7333, 76.7794

## Next Steps

1. **Add More Crops**: Edit `fertilizer_recommender.py` to add local crops
2. **Update Prices**: Modify fertilizer prices in `fertilizer_recommender.py`
3. **Database**: Set up PostgreSQL to store historical data
4. **Mobile App**: Use React Native to create mobile version
5. **Multilingual**: Add support for local languages

## Support

For issues:
1. Check the troubleshooting section above
2. Review logs in terminal/console
3. Ensure all prerequisites are installed
4. Check that ports 3000 and 5000 are not in use

## File Structure

```
agri-ml-project/
├── backend/
│   ├── models/
│   │   ├── crop_recommender.py
│   │   ├── fertilizer_recommender.py
│   │   └── saved/              # Trained models stored here
│   ├── services/
│   │   └── weather_service.py
│   ├── data/
│   │   ├── raw/               # Place training data here
│   │   └── processed/
│   ├── app.py                 # Main Flask application
│   ├── train_models.py        # Script to train ML models
│   ├── test_api.py           # API testing script
│   ├── requirements.txt       # Python dependencies
│   └── .env                   # Environment variables (create this)
├── frontend/
│   ├── src/
│   │   ├── App.js            # Main React component
│   │   ├── App.css           # Styles
│   │   └── index.js
│   ├── public/
│   │   └── index.html
│   └── package.json          # Node dependencies
├── docker-compose.yml        # Docker configuration
├── README.md                 # Project documentation
└── SETUP_GUIDE.md           # This file
```

Happy farming! 🌾
