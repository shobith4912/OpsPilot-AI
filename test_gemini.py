import os
from dotenv import load_dotenv
from google import genai

print("Step 1")

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

print("API Key Found:", api_key is not None)

client = genai.Client(api_key=api_key)

print("Step 2")

response = client.models.generate_content(
    model="gemini-flash-latest",
    contents="Reply with exactly: Hello OpsPilot"
)

print("Step 3")

print(response.text)