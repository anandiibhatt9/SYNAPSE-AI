import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

def get_gemini_response(question):

    try:
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            return "Error: Gemini API key not found."

        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=question
        )

        return response.text or "No response received."

    except Exception as e:
        return f"Gemini Error: {str(e)}"