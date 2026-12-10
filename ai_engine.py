
import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types
from openai import OpenAI

# Load environment variables
load_dotenv()


def generate_content(prompt, provider, temperature):
    """
    Generate AI content using Gemini or OpenAI.
    Includes retry handling for temporary Gemini 503 errors.
    """

    if provider == "Gemini":

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError(
                "Gemini API key is missing. Check your .env file."
            )

        client = None

        try:
            client = genai.Client(api_key=api_key)

            model = os.getenv(
                "GEMINI_MODEL",
                "gemini-3.5-flash-lite"
            )

            response = None

            # Retry Gemini requests up to 4 times
            for attempt in range(4):

                try:
                    response = client.models.generate_content(
                        model=model,
                        contents=prompt,
                        config=types.GenerateContentConfig(
                            temperature=temperature,
                            max_output_tokens=4096
                        )
                    )

                    break

                except Exception as error:

                    error_message = str(error)

                    # Handle temporary server errors
                    if "503" in error_message or "UNAVAILABLE" in error_message:

                        if attempt < 3:
                            wait_time = 2 ** (attempt + 1)

                            print(
                                f"Gemini server busy. "
                                f"Retrying in {wait_time} seconds..."
                            )

                            time.sleep(wait_time)

                        else:
                            raise RuntimeError(
                                "Gemini is temporarily unavailable "
                                "after multiple attempts. Please try again later."
                            ) from error

                    else:
                        raise

            if response is None or not response.text:
                raise ValueError(
                    "Gemini returned an empty response."
                )

            return response.text

        except Exception as error:

            raise RuntimeError(
                f"Gemini generation failed: {error}"
            ) from error

        finally:

            if client is not None:
                client.close()

    elif provider == "OpenAI":

        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise ValueError(
                "OpenAI API key is missing. Check your .env file."
            )

        client = OpenAI(api_key=api_key)

        try:

            model = os.getenv(
                "OPENAI_MODEL",
                "gpt-4.1-mini"
            )

            response = client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a helpful AI writing assistant."
                        )
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=temperature,
                max_completion_tokens=4096
            )

            result = response.choices[0].message.content

            if not result:
                raise ValueError(
                    "OpenAI returned an empty response."
                )

            return result

        except Exception as error:

            raise RuntimeError(
                f"OpenAI generation failed: {error}"
            ) from error

        finally:
            client.close()

    else:

        raise ValueError(
            "Invalid AI provider. Choose Gemini or OpenAI."
        )

