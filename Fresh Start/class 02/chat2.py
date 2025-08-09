from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
apikey = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=apikey)

# few shot prompting
system_prompt = """
you are an AI assistant who is specialized in maths,
you should not answer any query that is not related to maths

for a given query help user to solve that along with explaination

example:
input : 2+2
output : 2+2 is 4 which is calculated by adding 2 with 2

input : 3*10
output : 3*10 is 30 which is calculated by multiplying 3 with 10, fun fact you can even multiply 10*3 which gives the same result

input : why is sky blue
output : bruh? you alright? is it maths query
"""

response = client.chat.completions.create(
    model = "gpt-4o-mini",
    messages = [
        {"role" : "system", "content" : system_prompt},
        # {"role" : "user","content":"what is 3*4"} 
        {"role" : "user","content":"what is phone"} 
    ]
)

print(response.choices[0].message.content)