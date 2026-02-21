import React, { useState } from 'react';
import './App.css';

function App() {
  const [soilData, setSoilData] = useState({
    N: 40,
    P: 30,
    K: 35,
    ph: 6.5,
    organic_matter: 2.5
  });
  
  const [location, setLocation] = useState({
    lat: 28.6139,
    lng: 77.2090
  });
  
  const [area, setArea] = useState(2.5);
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);

  const analyzeForm = async (e) => {
    e.preventDefault();
    setLoading(true);
    
    try {
      const response = await fetch('http://localhost:5000/api/analyze', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
          location,
          soil_data: soilData,
          area_hectares: area
        })
      });
      
      const data = await response.json();
      
      if (data.success) {
        setResults(data.analysis);
      } else {
        alert('Analysis failed: ' + data.error);
      }
    } catch (error) {
      console.error('Error:', error);
      alert('Analysis failed. Please check if backend is running on http://localhost:5000');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <header>
        <h1>🌾 Smart Farming Assistant</h1>
        <p>AI-powered crop and fertilizer recommendations</p>
      </header>

      <div className="container">
        <div className="input-section">
          <h2>Farm Details</h2>
          <form onSubmit={analyzeForm}>
            <div className="form-group">
              <label>Location (Latitude)</label>
              <input
                type="number"
                step="0.0001"
                value={location.lat}
                onChange={(e) => setLocation({...location, lat: parseFloat(e.target.value)})}
                required
              />
            </div>
            
            <div className="form-group">
              <label>Location (Longitude)</label>
              <input
                type="number"
                step="0.0001"
                value={location.lng}
                onChange={(e) => setLocation({...location, lng: parseFloat(e.target.value)})}
                required
              />
            </div>

            <div className="form-group">
              <label>Farm Area (hectares)</label>
              <input
                type="number"
                step="0.1"
                value={area}
                onChange={(e) => setArea(parseFloat(e.target.value))}
                required
              />
            </div>

            <h3>Soil Test Results</h3>
            
            <div className="form-row">
              <div className="form-group">
                <label>Nitrogen (N) kg/ha</label>
                <input
                  type="number"
                  value={soilData.N}
                  onChange={(e) => setSoilData({...soilData, N: parseFloat(e.target.value)})}
                  required
                />
              </div>
              
              <div className="form-group">
                <label>Phosphorus (P) kg/ha</label>
                <input
                  type="number"
                  value={soilData.P}
                  onChange={(e) => setSoilData({...soilData, P: parseFloat(e.target.value)})}
                  required
                />
              </div>
              
              <div className="form-group">
                <label>Potassium (K) kg/ha</label>
                <input
                  type="number"
                  value={soilData.K}
                  onChange={(e) => setSoilData({...soilData, K: parseFloat(e.target.value)})}
                  required
                />
              </div>
            </div>

            <div className="form-row">
              <div className="form-group">
                <label>pH Level</label>
                <input
                  type="number"
                  step="0.1"
                  value={soilData.ph}
                  onChange={(e) => setSoilData({...soilData, ph: parseFloat(e.target.value)})}
                  required
                />
              </div>
              
              <div className="form-group">
                <label>Organic Matter %</label>
                <input
                  type="number"
                  step="0.1"
                  value={soilData.organic_matter}
                  onChange={(e) => setSoilData({...soilData, organic_matter: parseFloat(e.target.value)})}
                  required
                />
              </div>
            </div>

            <button type="submit" disabled={loading}>
              {loading ? '🔄 Analyzing...' : '🚀 Get Recommendations'}
            </button>
          </form>
        </div>

        {results && (
          <div className="results-section">
            <h2>📊 Analysis Results</h2>
            
            {/* Soil Health */}
            <div className="card">
              <h3>🌱 Soil Health Score</h3>
              <div className="score-badge" style={{backgroundColor: results.soil_health.color}}>
                {results.soil_health.score}/100 - {results.soil_health.rating}
              </div>
              {results.soil_health.issues.length > 0 && (
                <div className="issues">
                  <h4>⚠️ Issues Detected:</h4>
                  <ul>
                    {results.soil_health.issues.map((issue, i) => (
                      <li key={i}>{issue}</li>
                    ))}
                  </ul>
                </div>
              )}
              {results.soil_health.recommendations.length > 0 && (
                <div className="recommendations">
                  <h4>💡 Recommendations:</h4>
                  <ul>
                    {results.soil_health.recommendations.map((rec, i) => (
                      <li key={i}>{rec}</li>
                    ))}
                  </ul>
                </div>
              )}
            </div>

            {/* Weather Info */}
            <div className="card">
              <h3>🌤️ Current Weather</h3>
              <div className="weather-info">
                <p><strong>Temperature:</strong> {results.weather.temperature}°C</p>
                <p><strong>Humidity:</strong> {results.weather.humidity}%</p>
                <p><strong>Conditions:</strong> {results.weather.description}</p>
              </div>
            </div>

            {/* Crop Recommendations */}
            <div className="card">
              <h3>🌾 Recommended Crops</h3>
              {results.crop_recommendations.map((crop, i) => (
                <div key={i} className="crop-item">
                  <h4>{i + 1}. {crop.crop.toUpperCase()}</h4>
                  <div className="progress-bar">
                    <div 
                      className="progress-fill" 
                      style={{width: `${crop.confidence * 100}%`}}
                    ></div>
                  </div>
                  <p>Confidence: {(crop.confidence * 100).toFixed(1)}%</p>
                  <p className="suitability">Suitability: {crop.suitability}</p>
                </div>
              ))}
            </div>

            {/* Fertilizer Plan */}
            <div className="card">
              <h3>🧪 Fertilizer Plan for {results.fertilizer_plan.crop}</h3>
              <div className="fertilizer-details">
                <h4>Required Fertilizers:</h4>
                <ul>
                  <li><strong>Urea:</strong> {results.fertilizer_plan.fertilizers.urea_kg} kg</li>
                  <li><strong>DAP:</strong> {results.fertilizer_plan.fertilizers.dap_kg} kg</li>
                  <li><strong>MOP:</strong> {results.fertilizer_plan.fertilizers.mop_kg} kg</li>
                </ul>
                <p className="cost"><strong>💰 Estimated Cost:</strong> ${results.fertilizer_plan.total_cost_estimate}</p>
                <p className="schedule"><strong>📅 Application Schedule:</strong></p>
                <p>{results.fertilizer_plan.application_schedule}</p>
                
                {results.fertilizer_plan.warnings.length > 0 && (
                  <div className="warnings">
                    {results.fertilizer_plan.warnings.map((w, i) => (
                      <p key={i}>{w}</p>
                    ))}
                  </div>
                )}
              </div>
            </div>

            {/* Water Management */}
            <div className="card">
              <h3>💧 Water Management (Next 7 Days)</h3>
              <div className="water-stats">
                <div className="stat">
                  <span className="label">Total Water Needed:</span>
                  <span className="value">{results.water_management.total_water_needed_liters.toLocaleString()} L</span>
                </div>
                <div className="stat">
                  <span className="label">Expected Rainfall:</span>
                  <span className="value">{results.water_management.expected_rainfall_liters.toLocaleString()} L</span>
                </div>
                <div className="stat">
                  <span className="label">Irrigation Required:</span>
                  <span className="value highlight">{results.water_management.irrigation_needed_liters.toLocaleString()} L</span>
                </div>
                <div className="stat">
                  <span className="label">Daily Irrigation:</span>
                  <span className="value">{results.water_management.daily_irrigation_liters.toLocaleString()} L/day</span>
                </div>
              </div>
              <div className="advice">
                {results.water_management.recommendation}
              </div>
            </div>
          </div>
        )}
      </div>

      <footer>
        <p>Built with ❤️ for farmers | Powered by AI & Machine Learning</p>
      </footer>
    </div>
  );
}

export default App;
