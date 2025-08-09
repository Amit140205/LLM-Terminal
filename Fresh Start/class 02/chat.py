from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
apikey = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=apikey)

response = client.chat.completions.create(
    model = "gpt-4o-mini",
    messages = [
        {"role" : "user","content":"hey there"} #zero shot prompting
    ]
)

print(response.choices[0].message.content)