import re
from tools import CalculatorTool, WeatherTool, StringTool, UnitConversionTool, JokeTool, PalindromeTool  # Import StringTool from tools.py
# Make sure to import StringTool as well


class CalculatorAgent:
    def __init__(self):
        self.tool = CalculatorTool()
        
    def perform_task(self, request):
        # Check for division pattern like "10/2"
        match = re.search(r'(\d+)\s*/\s*(\d+)', request)
        if match:
            num1 = int(match.group(1))
            num2 = int(match.group(2))
            return str(self.tool.divide(num1, num2))

        # Original logic for other operations
        lower_request = request.lower()
        numbers = re.findall(r'\d+', lower_request)
        
        if len(numbers) < 2:
            return None

        num1, num2 = int(numbers[0]), int(numbers[1])

        if any(word in lower_request for word in ["add", "plus", "+"]):
            return str(self.tool.add(num1, num2))
        elif any(word in lower_request for word in ["multiply", "*", "times"]):
            return str(self.tool.multiply(num1, num2))
        elif any(word in lower_request for word in ["subtract", "minus", "-"]):
            return str(self.tool.subtract(num1, num2))
        elif any(word in lower_request for word in ["divide"]):
            return str(self.tool.divide(num1, num2))
        
        return None
class WeatherAgent:
  def __init__(self, api_key):
    self.tool = WeatherTool(api_key)
    
  def perform_task(self, request):
    if "weather" in request.lower():
      city_match = re.search(r'weather in ([\w\s]+)', request, re.IGNORECASE)
      if city_match:
        city = city_match.group(1).strip()
        return self.tool.get_weather(city)
      else:
        return "Please specify a city for the weather."
    return None


class StringAgent:
    def __init__(self):
        self.tool = StringTool()
    def perform_task(self, query):
        if "reverse" in query.lower():
            # Find a word enclosed in single or double quotes
            match = re.search(r'["\'](.*?)["\']', query)
            if match:
                text_to_reverse = match.group(1)
                return self.tool.reverse(text_to_reverse)
            
            # If no quotes are found, get the last word in the query
            words = query.split()
            if len(words) > 1:
                text_to_reverse = words[-1]
                return self.tool.reverse(text_to_reverse)
                
        elif "uppercase" in query.lower():
            # Extract text in quotes after 'uppercase'
            match = re.search(r'uppercase(?:\s+of)?\s+["\'](.*?)["\']', query, re.IGNORECASE)
            if match:
                text_to_uppercase = match.group(1)
                return self.tool.uppercase(text_to_uppercase)
            # If no quotes, get the last word after 'uppercase'
            match = re.search(r'uppercase(?:\s+of)?\s+(\w+)', query, re.IGNORECASE)
            if match:
                text_to_uppercase = match.group(1)
                return self.tool.uppercase(text_to_uppercase)
        
        elif "lowercase" in query.lower():
            text_to_lowercase = query.lower().split("lowercase ")[-1].strip()
            return self.tool.lowercase(text_to_lowercase)
        
        elif "count vowels" in query.lower():
            words = query.lower().split()
            # Assuming the word to count is the last one in the query
            if len(words) > 2:
                text_to_count = words[-1]
                vowel_count = self.tool.count_vowels(text_to_count)
                return str(vowel_count)
            else:
                return "Please provide a word to count vowels."
        return None

    

# Master Agent (Coordinator)
class MasterAgent:
  def __init__(self, weather_api_key):
    self.agents = [
      CalculatorAgent(),
      WeatherAgent(weather_api_key),
      StringAgent(),
      PalindromeAgent(),
      JokeAgent(),
      UnitConversionAgent()

    ]
    
  def perform_task(self, request):
    for agent in self.agents:
      result = agent.perform_task(request)
      if result is not None:
        return result
    return "No agent could handle this request."


class JokeAgent:
    def __init__(self):
        self.tool = JokeTool()
    
    def perform_task(self, request):
        if "joke" in request.lower():
            return self.tool.get_joke()
        return None
    



class PalindromeAgent:
    def __init__(self):
        self.tool = PalindromeTool()

    def perform_task(self, request):
        req = request.lower()
        # Look for patterns like "madam is palindrome", "is madam a palindrome", "palindrome madam"
        match = re.search(r"(?:is\s+)?([a-zA-Z0-9]+)\s+(?:a\s+)?palindrome", req)
        if not match:
            # Try "palindrome check madam"
            match = re.search(r"palindrome\s+check\s+([a-zA-Z0-9]+)", req)
        if match:
            word_to_check = match.group(1)
            if not word_to_check:
                return "Please provide a word to check."
            is_it = self.tool.is_palindrome(word_to_check)
            if is_it:
                return f"Yes, '{word_to_check}' is a palindrome."
            else:
                return f"No, '{word_to_check}' is not a palindrome."
        return None

class UnitConversionAgent:
    def __init__(self):
        self.tool = UnitConversionTool()

    def perform_task(self, request):
        lower_request = request.lower()

        # Celsius to Fahrenheit (support "100 degree celsius in fahrenheit" and similar)
        match = re.search(r'(\d+)\s*(degree\s*)?celsius\s*(in|to)\s*fahrenheit', lower_request)
        if match:
            value = int(match.group(1))
            result = self.tool.convert_celsius_to_fahrenheit(value)
            return f"{value} Celsius is {result:.2f} Fahrenheit."

        # km to miles
        match = re.search(r'(\d+)\s*km\s*(in|to)\s*miles', lower_request)
        if match:
            value = int(match.group(1))
            result = self.tool.convert_km_to_miles(value)
            return f"{value} km is {result:.2f} miles."

        # kg to g
        match = re.search(r'(\d+)\s*kg\s*(in|to)\s*g', lower_request)
        if match:
            value = int(match.group(1))
            result = value * 1000
            return f"{value} kg is {result} g."

        # g to kg
        match = re.search(r'(\d+)\s*g\s*(in|to)\s*kg', lower_request)
        if match:
            value = int(match.group(1))
            result = value / 1000
            return f"{value} g is {result:.3f} kg."

        return None

