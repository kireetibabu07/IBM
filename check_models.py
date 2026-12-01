"""List the Gemini models your API key can use for text generation.

Usage:
    export GOOGLE_API_KEY="your-key"      # PowerShell: $env:GOOGLE_API_KEY="your-key"
    python check_models.py
"""
import os
import sys

from google import genai

api_key = os.environ.get("GOOGLE_API_KEY")
if not api_key:
    sys.exit("GOOGLE_API_KEY is not set. Set it as an environment variable first (never hardcode it).")

try:
    client = genai.Client(api_key=api_key)
    print("--- Models available for your API key ---")
    for model in client.models.list():
        if "generateContent" in (model.supported_actions or []):
            print(model.name)
    print("-----------------------------------------")
except Exception as e:
    sys.exit(f"An error occurred: {e}\nCheck that your API key is valid.")
