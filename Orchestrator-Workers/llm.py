
import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")


def ask_gemini(prompt):

    if not API_KEY:
        raise ValueError("GEMINI_API_KEY is missing from .env file")

    for attempt in range(5):

        try:
            client = genai.Client(
                api_key=API_KEY
            )

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            if not response.text:
                raise ValueError("Gemini returned an empty response")

            return response.text

        except Exception as e:

            if attempt == 4:
                raise RuntimeError(
                    f"Gemini request failed after 5 attempts: {e}"
                )

            wait_time = 2 ** (attempt + 1)

            print(
                f"\nRequest failed. Retrying in {wait_time} seconds..."
            )

            time.sleep(wait_time)
