import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

def get_openai_response(question):

    try:
        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            return "Error: OpenAI API key not found."

        client = OpenAI(api_key=api_key)

        response = client.responses.create(
            model="gpt-6.3-astra",
            input=question,
            store=False
        )

        return response.output_text

    except Exception as e:
        return f"OpenAI Error: {str(e)}"