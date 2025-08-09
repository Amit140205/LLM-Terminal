import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("")

prompt = """
**Context:** You are a helpful assistant specializing in astrophysics. Answer questions accurately and concisely based on established scientific knowledge. Do not speculate.

**User Question:** What is a black hole?
"""

response = model.generate_content(prompt)
print(response.text)