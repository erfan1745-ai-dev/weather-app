# weather.py
import requests
import json

API_KEY = "YOUR_REAL_API_KEY_HERE"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city_name):
    """Fetch weather data for a given city"""
    
    # Build the complete URL
    complete_url = f"{BASE_URL}?appid={API_KEY}&q={city_name}"
    print(f"Request URL: {complete_url}")
    
    try:
        # Send request
        response = requests.get(complete_url)
        print(f"Status Code: {response.status_code}")
        
        # Parse JSON response
        try:
            data = response.json()
        except requests.exceptions.JSONDecodeError:
            print("❌ Error: Server did not return valid JSON")
            print(f"Response text: {response.text[:500]}")
            return
        
        # Check if city was found
        if data.get("cod") != "404":
            # Extract weather data
            main_data = data["main"]
            temperature = main_data["temp"] - 273.15  # Convert Kelvin to Celsius
            pressure = main_data["pressure"]
            humidity = main_data["humidity"]
            weather_desc = data["weather"][0]["description"]
            
            # Display weather information
            print("\n" + "="*40)
            print(f"🌡️  Temperature: {temperature:.1f}°C")
            print(f"📊  Atmospheric Pressure: {pressure} hPa")
            print(f"💧  Humidity: {humidity}%")
            print(f"☁️  Description: {weather_desc.title()}")
            print("="*40)
        else:
            print("❌ City Not Found!")
            
    except requests.exceptions.ConnectionError:
        print("❌ Error: No internet connection!")
    except requests.exceptions.Timeout:
        print("❌ Error: Request timed out!")
    except requests.exceptions.RequestException as e:
        print(f"❌ Error connecting to server: {e}")
    except KeyError as e:
        print(f"❌ Error: Missing data field - {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

def main():
    """Main program entry point"""
    city_name = input("Enter city name: ")
    get_weather(city_name)

if __name__ == "__main__":
    main()