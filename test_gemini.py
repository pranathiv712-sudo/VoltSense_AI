
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL")

if not api_key:
    print("ERROR: API key not found")
else:
    print("API key found!")
    print("Testing model:", model)

    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model=model,
            contents="Reply with exactly: Gemini connection successful!"
        )

        print("SUCCESS!")
        print(response.text)

    except Exception as e:
        print("GEMINI ERROR:")
        print(e)
