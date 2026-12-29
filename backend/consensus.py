from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()


def generate_consensus(question, gemini_answer, openai_answer):

    try:

        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            return "OpenAI API key missing. Cannot generate consensus."

        client = OpenAI(api_key=api_key)

        prompt = f"""
        You are the SYNAPSE AI Consensus Engine.

        A user asked:
        {question}

        Gemini's response:
        {gemini_answer}

        OpenAI's response:
        {openai_answer}

        Analyze both responses and provide:

        1. Common points between both AI responses.
        2. Important differences or disagreements.
        3. Final synthesized answer.
        4. Confidence level: High, Medium, or Low.

        Be accurate and do not invent agreement where there is disagreement.
        """

        response = client.responses.create(
            model="gpt-6.3-astra",
            input=prompt,
            store=False
        )

        return response.output_text

    except Exception as e:

        return f"Consensus generation failed: {str(e)}"