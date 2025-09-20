# main.py
import os
import json
import re
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("❌ GEMINI_API_KEY not found. Check your .env file.")

# Configure Gemini API
genai.configure(api_key=api_key)

def process_symptoms(symptom_text):
    prompt = f"""
You are a professional medical assistant.

Analyze the following patient's symptom description:
\"\"\"{symptom_text}\"\"\"

Provide the output strictly in the following JSON format (nothing more, nothing less):

{{
  "summary": "Brief summary of the symptoms described",
  "conditions": ["Possible condition 1", "Possible condition 2", "Possible condition 3"],
  "specialist": "Recommended specialist type"
}}

Important: 
- Respond ONLY with valid JSON
- Do not include any text before or after the JSON
- Provide 2-4 possible conditions
- Suggest appropriate medical specialist
- Add disclaimer that this is not a substitute for professional medical advice
"""
    
    try:
        # Create model instance - using the correct method
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        # Generate content
        response = model.generate_content(prompt)
        
        # Get the text response
        text = response.text
        print(f"Raw response: {text}")  # Debug print
        
        return parse_response(text)

    except Exception as e:
        print(f"❌ Error from Gemini: {e}")
        return {
            "summary": f"Error occurred: {str(e)}",
            "conditions": ["Unable to analyze due to API error"],
            "specialist": "Please consult a general practitioner"
        }

def parse_response(text):
    """
    Extract JSON block from text safely, even if extra text exists before/after.
    """
    try:
        # Clean the text first
        text = text.strip()
        
        # Try to find JSON block
        json_match = re.search(r'\{.*?\}', text, re.DOTALL)
        if json_match:
            json_text = json_match.group(0)
        else:
            # If no curly braces found, assume entire text is JSON
            json_text = text
        
        # Parse JSON
        response_data = json.loads(json_text)
        
        # Validate required fields exist
        required_fields = ["summary", "conditions", "specialist"]
        for field in required_fields:
            if field not in response_data:
                response_data[field] = f"No {field} provided"
        
        return {
            "summary": response_data.get("summary", "N/A"),
            "conditions": response_data.get("conditions", []),
            "specialist": response_data.get("specialist", "N/A")
        }

    except json.JSONDecodeError as e:
        print(f"❌ JSON parsing failed: {e}")
        print(f"❌ Raw text: {text}")
        
        # Return the raw text if JSON parsing fails
        return {
            "summary": text[:200] + "..." if len(text) > 200 else text,
            "conditions": ["Could not parse structured response"],
            "specialist": "Please consult a general practitioner"
        }
    
    except Exception as e:
        print(f"❌ Unexpected error in parsing: {e}")
        return {
            "summary": "Error in processing response",
            "conditions": ["Processing error occurred"],
            "specialist": "Please consult a general practitioner"
        }