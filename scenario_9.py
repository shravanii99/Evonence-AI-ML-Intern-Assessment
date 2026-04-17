#Scenario 9: Structured Response Generation
#Task: Use the Gemini API to generate a response in JSON format for the query: "List 3 benefits of Python for data science." Handle cases where the response isn’t valid JSON.

import json
from google.generativeai import GenerativeModel

def get_python_benefits():
    
    model = GenerativeModel("gemini-pro")
    
    prompt = """
    List 3 benefits of Python for data science.
    Return ONLY in valid JSON format like this:
    
    {
        "benefits": [
            "point 1",
            "point 2",
            "point 3"
        ]
    }
    """

    response = model.generate_content(prompt)
    
    try:
        result = json.loads(response.text)
        return result
    
    except json.JSONDecodeError:
        cleaned_text = response.text.strip()
        
        start = cleaned_text.find("{")
        end = cleaned_text.rfind("}") + 1
        
        if start != -1 and end != -1:
            try:
                result = json.loads(cleaned_text[start:end])
                return result
            except:
                pass
        
        return {
            "error": "Invalid JSON response from model",
            "raw_response": response.text
        }