<<<<<<< HEAD
# 🌤️ Weather App

A lightweight and efficient command-line application that fetches real-time weather data for any city using the **OpenWeatherMap API**. Perfect for learning API integration and Python CLI development.

---

## ✨ Features

- 🌡️ Get current temperature (converted to Celsius)
- 📊 View atmospheric pressure and humidity
- ☁️ See weather conditions with detailed descriptions
- ❌ Comprehensive error handling (invalid cities, network issues)
- 🎨 Clean and colorful terminal output
- 🔒 Secure API key management ready

---

## 🛠️ Technologies Used

- **Python 3.7+** - Core programming language
- **Requests library** - HTTP requests to OpenWeatherMap API
- **JSON** - Data parsing and handling
- **OpenWeatherMap API** - Weather data source

---

## 📦 Installation

### Prerequisites
- Python 3.7 or higher installed
- `pip` package manager

### Steps

1. **Clone the repository**:
```bash
git clone git@github.com:erfan1745-ai-dev/weather-app.git
cd weather-app
Install dependencies:

bash
pip install requests
Get an API Key:

Visit OpenWeatherMap API

Sign up for a free account

Get your API key from the dashboard

Add your API key:
Open weather.py and replace YOUR_REAL_API_KEY_HERE with your actual API key:

python
API_KEY = "your_actual_api_key_here"
🚀 Usage
Basic Usage
bash
python weather.py
Example
text
Enter city name: London

========================================
🌡️  Temperature: 15.2°C
📊  Atmospheric Pressure: 1012 hPa
💧  Humidity: 72%
☁️  Conditions: Light Rain
========================================
Test Cities
City	Expected Result
Tehran	✅ Shows weather data
London	✅ Shows weather data
Tokyo	✅ Shows weather data
InvalidCity	❌ "City Not Found!"
📁 Project Structure
text
weather-app/
├── weather.py          # Main application code
├── README.md           # Project documentation
├── LICENSE             # MIT License
└── .gitignore          # Git ignore rules
🔧 Error Handling
The application handles various errors gracefully:

Error Type	Message
Invalid City	"❌ City Not Found!"
No Internet	"❌ No internet connection!"
API Issues	"❌ Error: [details]"
JSON Decode	"❌ Unexpected error"
💡 Future Improvements
Add 5-day weather forecast

Support for Fahrenheit and Kelvin units

Save search history

Graphical user interface (GUI)

Weather alerts and notifications

Multi-language support (Persian/English)

Export results to CSV/JSON

🐛 Troubleshooting
Problem: ModuleNotFoundError: No module named 'requests'
Solution:

bash
pip install requests
Problem: API key not working
Solution:

Verify your API key is active

Check if you have the correct key type

Ensure no extra spaces in the key

Problem: ConnectionError
Solution:

Check your internet connection

Verify the API endpoint is accessible

🤝 Contributing
Contributions are welcome! Here's how you can help:

Fork the repository

Create a feature branch:

bash
git checkout -b feature/amazing-feature
Commit your changes:

bash
git commit -m 'Add amazing feature'
Push to the branch:

bash
git push origin feature/amazing-feature
Open a Pull Request

📜 License
This project is licensed under the MIT License - see the LICENSE file for details.

🙏 Acknowledgments
OpenWeatherMap for providing the free weather API

Python community for excellent libraries and tools

All contributors and users of this project

📞 Contact & Support
Author: Erfan.Sadeghi

GitHub: erfan1745-ai-dev

Project Link: github.com/erfan1745-ai-dev/weather-app

⭐ Show Your Support
If you found this project helpful, please give it a ⭐ on GitHub!
=======
# weather-app
A simple CLI weather application using OpenWeatherMap API
>>>>>>> f2a1db0e9840db5ed743e8475beeed4186008eb9
