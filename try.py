

from openai import OpenAI
client = OpenAI(api_key = "")

response = client.responses.create(
    model="gpt-4o-mini",
    input="describe Lional Messi in two words."
)

print(response.output_text)
