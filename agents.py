import re
from tools import CalculatorTool, WeatherTool, StringTool  # Import StringTool from tools.py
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

# StringAgent from your original PDF requirements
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
            text_to_uppercase = query.lower().split("uppercase ")[-1].strip()
            return self.tool.uppercase(text_to_uppercase)

        return None

# Master Agent (Coordinator)
class MasterAgent:
  def __init__(self, weather_api_key):
    self.agents = [
      CalculatorAgent(),
      WeatherAgent(weather_api_key),
      StringAgent()
    ]
    
  def perform_task(self, request):
    for agent in self.agents:
      result = agent.perform_task(request)
      if result is not None:
        return result
    return "No agent could handle this request."