# check_models.py
import google.generativeai as genai

# --- IMPORTANT ---
# Paste the same API key you are using in your app.py file
GOOGLE_API_KEY = "AIzaSyDcMJ5Saa5_FMimluDMbDxfU1B8Ffs2-hc"
# ---

try:
    genai.configure(api_key=GOOGLE_API_KEY)

    print("--- Models available for your API key ---")
    for m in genai.list_models():
      if 'generateContent' in m.supported_generation_methods:
        print(m.name)
    print("-----------------------------------------")
    print("\nPlease copy the full list above and paste it in the chat.")

except Exception as e:
    print(f"An error occurred: {e}")
    print("Please double-check that you have pasted your API key correctly inside the quotation marks.")