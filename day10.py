import os                                 # blank 1: module for getenv
from dotenv import load_dotenv                  # blank 2: function that reads .env

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")              # blank 3: name of the key in .env
model = os.getenv("MODEL_NAME")

if api_key is None:                          # blank 4: what does getenv return if missing?
    print("❌ API key not found! Check your .env file")
else:
    print(f"✅ Key loaded: {api_key[:4]}****")   # show only the first 4 characters
    print(f"✅ Model: {model}")