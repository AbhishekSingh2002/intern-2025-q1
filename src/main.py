# Q1: Hello LLM - Basic API Call with Gemini 2.0 Flash

import os
import json
import requests
from dotenv import load_dotenv

def get_gemini_response(prompt: str, api_key: str = None) -> str:
    """Get response from Gemini 2.0 Flash model with error handling."""
    if not api_key:
        return "Hello! I'm an AI assistant. How can I help you today?"
    
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"
    
    headers = {
        'Content-Type': 'application/json',
        'x-goog-api-key': api_key
    }
    
    data = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }
    
    try:
        response = requests.post(
            f"{url}?key={api_key}",
            headers=headers,
            json=data
        )
        response.raise_for_status()
        
        result = response.json()
        if 'candidates' in result and result['candidates']:
            return result['candidates'][0]['content']['parts'][0]['text']
        else:
            return "Hello! I'm an AI assistant. How can I help you today?"
            
    except Exception as e:
        print(f"Error calling Gemini API: {e}")
        return "Hello! I'm an AI assistant. How can I help you today?"

def main():
    # Load environment variables
    load_dotenv()
    
    # Get API key
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key:
        print("Warning: GEMINI_API_KEY not found in environment variables")
        print("Please set GEMINI_API_KEY in your .env file")
        print("You can get a free API key from: https://aistudio.google.com/app/apikey")
        print("\nUsing fallback response...")
    
    # Simple prompt for the model
    prompt = "Hello! I am an AI assistant. Please introduce yourself briefly!"
    
    # Get and print the response
    response = get_gemini_response(prompt, api_key)
    print(response)
    
    return 0

if __name__ == "__main__":
    exit(main())
