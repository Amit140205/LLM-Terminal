from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()
apikey = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key = apikey)

text = "Amit is a good boy"

response = client.embeddings.create(
    input = text,
    model = "text-embedding-3-small"
)

print("vector embeddings",response.data[0].embedding)