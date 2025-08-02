import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("models/text-bison-001")

def ai_writer(text):
    prompt = f"Rewrite the following chapter in a modern creative tone:\n\n{text}"
    response = model.generate_content(prompt)
    return response.text