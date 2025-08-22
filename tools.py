import requests
import re

# Tools
class CalculatorTool:
  def add(self, a, b):
    return a + b
  def multiply(self, a, b):
    return a * b
  
  def subtract(self, a, b):
    return a - b
  
  def divide(self, a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b

class WeatherTool:
  def __init__(self, api_key):
    self.api_key = api_key
    
  def get_weather(self, city):
    url = f"https://api.tomorrow.io/v4/timelines?location={city}&fields=temperature,weatherCode&units=metric&timesteps=1d&apikey={self.api_key}"
    
    try:
      res = requests.get(url)
      res.raise_for_status()
      data = res.json()
    except requests.exceptions.RequestException as e:
      return f"Error fetching weather data: {e}"
    except Exception as e:
      return f"An unexpected error occurred: {e}"
    
    try:
      timelines = data.get('data', {}).get('timelines', [])
      if not timelines:
        return f"No weather data available for {city}"
      
      intervals = timelines[0].get('intervals', [])
      if not intervals:
        return f"No weather data available for {city}"
      
      values = intervals[0].get('values', {})
      temperature = values.get('temperature', "N/A")
      weathercode = values.get('weatherCode', "N/A")
      
      return f"The weather in {city} is {temperature} degree celcius and the weather code is {weathercode}"
    except Exception as e:
      return f"Error processing weather data: {e}"
    
class StringTool:
    def reverse(self, text):
        """Reverses a string."""
        return text[::-1]

    def uppercase(self, text):
        """Converts a string to uppercase."""
        return text.upper()