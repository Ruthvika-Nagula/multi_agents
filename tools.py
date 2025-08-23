import requests
import re
import random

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
    
    def lowercase(self, text):
        """Converts a string to lowercase."""
        return text.lower()
    
    def palindrome(self, text):
        """Checks if a string is a palindrome."""
        cleaned_text = ''.join(e for e in text if e.isalnum()).lower()
        return cleaned_text == cleaned_text[::-1]

    def count_vowels(self, text):
        """Counts the number of vowels in a string."""
        vowels = 'aeiouAEIOU'
        return sum(1 for char in text if char in vowels)

    
    
class PalindromeTool:
    def is_palindrome(self, word):
        """Checks if a string is a palindrome."""
        word = str(word).lower().replace(" ", "")
        return word == word[::-1]
    


class JokeTool:
    def get_joke(self):
        """Returns a random joke."""
        jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "I'm reading a book on anti-gravity. It's impossible to put down!",
            "Did you hear about the restaurant on the moon? Great food, no atmosphere."
            "Why did the scarecrow win an award? Because he was outstanding in his field!",
            "Why don't skeletons fight each other? They don't have the guts."
            "I'm on a seafood diet. I see food and I eat it!",
            "Why did the bicycle fall over? Because it was two-tired!"
            "What do you call fake spaghetti? An impasta!"
            "Why did the math book look sad? Because it had too many problems."
            "What do you call cheese that isn't yours? Nacho cheese!"
            "What do you call a fish wearing a bowtie? Sofishticated!",
            "Nature’s embrace is where the soul feels most alive."
            "Why did the golfer bring two pairs of pants? In case he got a hole in one!"
            "Why don't programmers like nature? It has too many bugs."
            "Why do cows have hooves instead of feet? Because they lactose."
            "Why did the tomato turn red? Because it saw the salad dressing!"
            "Why did the coffee file a police report? It got mugged."
            "Why did the cookie go to the hospital? Because he felt crummy."
            "Why was the math lecture so long? The professor kept going off on a tangent."
        ]
        return random.choice(jokes)
    



class UnitConversionTool:
    def convert_celsius_to_fahrenheit(self, celsius):
        return (celsius * 9/5) + 32

    def convert_km_to_miles(self, km):
        return km * 0.621371

    def convert_kg_to_g(self, kg):
        return kg * 1000

    def convert_g_to_kg(self, g):
        return g / 1000

