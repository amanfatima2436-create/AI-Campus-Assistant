import os

from dotenv import load_dotenv
from google import genai

# Load .env
load_dotenv()

# Create Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Generate response
response = client.models.generate_content(
    model="models/gemini-3.5-flash",
    contents="Say hello to Aman in one sentence."
)

print(response.text)