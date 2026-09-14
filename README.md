# Weather Dashboard

A modern, responsive weather dashboard that fetches real-time weather data from a public weather API and displays current conditions, forecasts, and weather analytics.

## 🌤️ Overview

Weather Dashboard is a full-featured web application that provides users with real-time weather information, multi-day forecasts, and weather alerts. Built with HTML, CSS, and JavaScript, it integrates with OpenWeatherMap API for accurate and up-to-date weather data.

## ✨ Features

### Current Weather
- Real-time weather conditions
- Temperature display
- Humidity levels
- Wind speed and direction
- Visibility metrics
- UV index
- Feels-like temperature
- Atmospheric pressure

### Forecasts
- 5-day weather forecast
- Hourly forecast data
- Precipitation probability
- Wind predictions
- Temperature trends

### User Interface
- **Responsive Design** - Works on desktop, tablet, and mobile
- **Dark/Light Mode** - Theme toggle for comfortable viewing
- **Weather Icons** - Visual representation of weather conditions
- **Location-based** - Automatic location detection
- **Search Functionality** - Find weather for any city
- **Geolocation Support** - Browser geolocation API integration
- **Favorites** - Save favorite locations
- **History** - Recent searches

### Additional Features
- Temperature unit toggle (Celsius/Fahrenheit)
- Air quality index (AQI)
- Sunrise and sunset times
- Weather alerts
- Maps integration
- Weather comparisons
- Historical data
- Notifications

## 📋 Requirements

- Modern web browser (Chrome, Firefox, Safari, Edge)
- Internet connection
- OpenWeatherMap API key (free tier available)
- No server installation needed for basic usage

### Optional (for advanced features)
- Python 3.8+ (for backend)
- Flask or Django
- Node.js + Express

## 🚀 Installation

### Quick Start (Frontend Only)

1. **Clone Repository**
```bash
git clone https://github.com/basimbinmalikofficial-sys/cskh_device_info.git
cd cskh_device_info/weather-dashboard
```

2. **Get API Key**
   - Visit [OpenWeatherMap](https://openweathermap.org/api)
   - Sign up for free account
   - Generate API key
   - Copy your API key

3. **Configure API Key**
   - Open `script.js`
   - Replace `YOUR_API_KEY` with your actual API key:
```javascript
const API_KEY = "your_actual_api_key_here";
```

4. **Open in Browser**
   - Simply open `index.html` in your web browser
   - Or use live server:
```bash
python -m http.server 8000
# Visit http://localhost:8000
```

### With Backend (Python)

1. **Install Dependencies**
```bash
pip install -r requirements.txt
```

2. **Configure Environment**
```bash
cp .env.example .env
# Edit .env and add your API_KEY
```

3. **Run Server**
```bash
python app.py
```

4. **Access Dashboard**
   - Open browser to `http://localhost:5000`

## 💻 Usage

### Basic Usage
1. Open the weather dashboard
2. Allow location access (optional)
3. Enter a city name in search bar
4. View current weather and forecast

### Temperature Unit Toggle
- Click °C/°F button to switch between Celsius and Fahrenheit

### Search for City
```
Example searches:
- London
- New York
- Tokyo
- Sydney
- Dubai
```

### View Different Metrics
- **Current**: Click on main weather card
- **Forecast**: Scroll down for 5-day forecast
- **Details**: View additional metrics like humidity, wind speed
- **Maps**: Click map icon to view location

## 🔧 Configuration

### API Configuration
Edit `config.js`:

```javascript
const CONFIG = {
  API_KEY: "your_api_key",
  API_BASE_URL: "https://api.openweathermap.org/data/2.5",
  UNITS: "metric",  // metric or imperial
  LANGUAGE: "en",
  CACHE_DURATION: 600000 // 10 minutes
};
```

### Color Themes
Edit `styles/themes.css`:

```css
:root {
  --primary-color: #3498db;
  --secondary-color: #2c3e50;
  --success-color: #27ae60;
  --warning-color: #f39c12;
  --danger-color: #e74c3c;
  --background: #ecf0f1;
  --text-color: #2c3e50;
}
```

## 📁 Project Structure

```
weather-dashboard/
├── index.html              # Main HTML file
├── style.css              # Main styles
├── script.js              # Main JavaScript logic
├── config.js              # Configuration file
├── css/
│   ├── responsive.css     # Mobile responsive styles
│   ├── dark-mode.css      # Dark theme styles
│   └── animations.css     # Animation effects
├── js/
│   ├── weather-api.js     # API integration
│   ├── weather-ui.js      # UI updates
│   ├── geolocation.js     # Location services
│   ├── storage.js         # Local storage management
│   └── utils.js           # Utility functions
├── images/
│   ├── weather-icons/     # Weather condition icons
│   └── backgrounds/       # Theme backgrounds
├── app.py                 # Backend (optional)
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## 🎨 User Interface

### Main Dashboard
```
┌─────────────────────────────────────┐
│  Weather Dashboard                  │
├─────────────────────────────────────┤
│  Search: [City Name        ] 🔍     │
│  📍 Current Location Info           │
├─────────────────────────────────────┤
│  Current Weather                    │
│  ☀️ 25°C | Humidity: 60%           │
│  Wind: 15 km/h | Pressure: 1013mb  │
├─────────────────────────────────────┤
│  5-Day Forecast                     │
│  Mon: 26° | Tue: 24° | Wed: 22°   │
│  Thu: 23° | Fri: 25°              │
└─────────────────────────────────────┘
```

## 🌐 API Endpoints

### OpenWeatherMap API

```
Current Weather:
GET https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}

Forecast (5-day):
GET https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}

By Coordinates:
GET https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}

Air Quality:
GET https://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={API_KEY}
```

## 📊 Weather Data Format

```json
{
  "city": "London",
  "country": "GB",
  "temperature": 15,
  "feels_like": 14,
  "humidity": 72,
  "pressure": 1013,
  "weather": "Rainy",
  "description": "Light rain",
  "wind_speed": 12,
  "wind_direction": 230,
  "visibility": 10000,
  "uv_index": 2,
  "sunrise": "2024-01-15T07:30:00",
  "sunset": "2024-01-15T16:45:00"
}
```

## 🔐 Security Notes

- **API Key Protection**: Never commit API key to public repositories
- **Use .env File**: Store sensitive data in environment variables
- **HTTPS Only**: Always use secure connections
- **Rate Limiting**: Implement request throttling
- **Data Privacy**: Don't store user location permanently

## ⚙️ Advanced Features

### Implement Caching
```javascript
const cache = new Map();
function getCachedWeather(city) {
  if (cache.has(city)) {
    return cache.get(city);
  }
  // Fetch from API
}
```

### Add Notifications
```javascript
function showNotification(message, type) {
  const notification = document.createElement('div');
  notification.className = `notification ${type}`;
  notification.textContent = message;
  document.body.appendChild(notification);
}
```

### Weather Alerts
```javascript
function checkWeatherAlerts(weatherData) {
  if (weatherData.temperature < 0) {
    showNotification('⚠️ Freezing temperature!', 'warning');
  }
}
```

## 🐛 Troubleshooting

### API Key Not Working
- Verify API key is correct
- Check if API key is activated
- Ensure request quota not exceeded
- Check network connectivity

### Location Not Detected
- Enable location permissions in browser
- Check browser privacy settings
- Ensure HTTPS connection (required for geolocation)
- Try manual city search

### Weather Data Not Updating
- Check internet connection
- Verify API response
- Check browser console for errors
- Clear browser cache
- Try different city

### Mobile Issues
- Update browser to latest version
- Check responsive CSS is loaded
- Verify viewport meta tag
- Test on different devices

## 📱 Responsive Breakpoints

```css
/* Mobile (< 480px) */
@media (max-width: 480px) { }

/* Tablet (480px - 768px) */
@media (min-width: 480px) and (max-width: 768px) { }

/* Desktop (> 768px) */
@media (min-width: 768px) { }

/* Large Desktop (> 1024px) */
@media (min-width: 1024px) { }
```

## 🚀 Performance Optimization

- Lazy load images
- Minify CSS and JavaScript
- Use CDN for assets
- Implement service workers
- Cache API responses
- Compress images

## 🔄 Browser Support

- ✅ Chrome 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+
- ✅ Mobile browsers (iOS Safari, Chrome Mobile)

## 📊 Data Refresh

- **Auto-refresh**: Every 10 minutes
- **Manual refresh**: Click refresh button
- **Manual override**: Edit refresh interval in config

```javascript
const REFRESH_INTERVAL = 10 * 60 * 1000; // 10 minutes
setInterval(updateWeather, REFRESH_INTERVAL);
```

## 🔗 Third-party Services

- **Weather Data**: OpenWeatherMap API
- **Maps**: Leaflet.js or Google Maps
- **Icons**: Weather Icons Font
- **UI Framework**: Bootstrap (optional)

## 📝 License

MIT License - See LICENSE file for details

## 🤝 Contributing

Contributions are welcome! 

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📞 Support

- **Issues**: Report on [GitHub Issues](https://github.com/basimbinmalikofficial-sys/cskh_device_info/issues)
- **Email**: Contact via GitHub profile
- **Documentation**: Check Wiki and Guides

## 📚 Resources

- [OpenWeatherMap Documentation](https://openweathermap.org/api)
- [MDN Web Docs - Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)
- [CSS Grid Guide](https://css-tricks.com/snippets/css/complete-guide-grid/)
- [Responsive Design Guide](https://web.dev/responsive-web-design-basics/)

## 🎓 Learning Outcomes

By using this project, you'll learn:
- ✅ REST API integration
- ✅ Asynchronous JavaScript (Promises, async/await)
- ✅ DOM manipulation
- ✅ CSS flexbox and grid
- ✅ Responsive web design
- ✅ Local storage usage
- ✅ Geolocation API
- ✅ Error handling

## 🚨 Limitations

- Free tier: 60 calls/minute, 1,000,000 calls/month
- Some features require paid API tier
- Forecast limited to 5 days (free tier)
- Historical data not available in free tier

## 🔮 Future Enhancements

- [ ] Multi-language support
- [ ] Weather comparison tool
- [ ] Historical weather data
- [ ] Advanced charts and graphs
- [ ] Weather alerts and notifications
- [ ] Integration with calendar
- [ ] Social sharing features
- [ ] PWA support
- [ ] Offline mode
- [ ] AI-powered suggestions

## 📈 Statistics

- **Lines of Code**: 1000+
- **CSS Styles**: 500+
- **JavaScript Functions**: 50+
- **API Calls**: Optimized with caching
- **Load Time**: < 2 seconds

---

**Version**: 1.0.0  
**Last Updated**: September 2024  
**Status**: Active Development  
**Maintained By**: CSKH Team  
**License**: MIT  
**Weather Data Source**: OpenWeatherMap API
