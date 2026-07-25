import time
from utils.llm_client import client

for model_name in ["gemini-flash-latest", "gemini-2.0-flash"]:

    print(f"\nTesting: {model_name}")

    start = time.time()

    response = client.models.generate_content(
        model=model_name,
        contents="Say hello."
    )

    print(response.text)
    print(f"Time: {time.time() - start:.2f} seconds")