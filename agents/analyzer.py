import time

from utils.llm_client import client
from utils.prompts import ANALYSIS_PROMPT
from utils.validator import validate_json

MAX_RETRIES = 3
MODEL_NAME = "gemini-flash-latest"


def analyze_request(request: str):
    """
    Analyze a customer request using Gemini AI.

    Returns:
        AnalysisResult

    Raises:
        RuntimeError if all retry attempts fail.
    """

    print("\n========== ANALYZE REQUEST ==========")

    prompt = ANALYSIS_PROMPT + request

    print(f"Prompt Length: {len(prompt)} characters")

    last_error = None

    for attempt in range(MAX_RETRIES):

        try:

            # Measure Gemini response time
            start = time.time()

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )

            elapsed = time.time() - start

            print(f"Gemini took {elapsed:.2f} seconds")

            # Ensure Gemini returned something
            if not response.text:
                raise ValueError("Gemini returned an empty response.")

            text = response.text.strip()

            print(f"Response Length: {len(text)} characters")

            # Remove markdown if Gemini wraps JSON
            if text.startswith("```json"):
                text = text.replace("```json", "", 1)

            elif text.startswith("```"):
                text = text.replace("```", "", 1)

            if text.endswith("```"):
                text = text[:-3]

            text = text.strip()

            result = validate_json(text)

            print("JSON validation successful.")
            print("=====================================\n")

            return result

        except Exception as e:

            last_error = e

            print(
                f"[Retry {attempt + 1}/{MAX_RETRIES}] Gemini Error: {e}"
            )

            if attempt < MAX_RETRIES - 1:
                time.sleep(2)

    raise RuntimeError(
        f"Gemini failed after {MAX_RETRIES} attempts.\n"
        f"Last Error: {last_error}"
    )