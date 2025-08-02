import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-pro")

def ai_reviewer(text):
    prompt = f"Refine and improve the clarity, grammar, and flow of this chapter:\n\n{text}"
    response = model.generate_content(prompt)
    return response.text