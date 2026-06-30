import os
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Initialize the NEW Google GenAI client
client = genai.Client(api_key=api_key)

def ask_gemini(prompt):
    try:
        # Use the updated 'models.generate_content' method
        response = client.models.generate_content(
            model='gemini-1.5-flash', 
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"Error connecting to Gemini: {e}"

# Simple test if you run this file directly
if __name__ == "__main__":
    print(ask_gemini("Hello! Are you working?"))