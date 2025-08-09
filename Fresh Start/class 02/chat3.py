from openai import OpenAI
from dotenv import load_dotenv
import os
import json

load_dotenv()
apikey = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=apikey)

system_prompt = """
you are an AI assistant who is expert in breaking down complex problems and then resolve the user query.

for the given user input, analyse the input and break down the problem step by step. atleast think 5-6 steps on how to solve the problem before solving it down

the steps are you get a user input, you analyse, you think, you again think for several times and then returns an output with explaination and then finally validate the output as well before giving the final results

follow the steps in sequence that is "analyse","think","output","validate","result"

rules:
1. follow the strict JSON output as per the output schema
2. always perform one step at a time and wait for the next input
3. carefully analyse the user query

output format : 
{{ step: string, conteny : "string" }}

example:
input : what is 2+2;
output : {{ step : "analyse", content : "alright! user is interested in maths query and he/she is asking a basic arithmetic opeartion" }}
output : {{ step : "think", content : "to perform the addition i must go from left to right and add all the operands" }}
output : {{ step : "output", content : "4" }}
output : {{ step : "validate", content : "seems like 4 is currect ans for 2+2" }}
output : {{ step : "result", content : "2+2 = 4 and that is calculated by adding all numbers" }}
"""

# automate
messages = [{"role" : "system","content" : system_prompt}]

query = input("> ")
messages.append({"role" : "user", "content" : query})

while True : 
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        response_format={"type" : "json_object"},
        messages=messages
    )

    parsed_response = json.loads(response.choices[0].message.content)
    messages.append({"role" : "assistant", "content" : json.dumps(parsed_response)})

    if parsed_response.get("step") == "result" : 
        print(f"final output result : {parsed_response.get('content')}")
        break

    print(f"result : {parsed_response.get('content')}")




# response = client.chat.completions.create(
#     model = "gpt-4o-mini",
#     response_format={"type" : "json_object"},
#     messages = [
#         {"role" : "system", "content" : system_prompt},
#         {"role" : "user", "content" : "what is 2*3+6"},

#         {"role" : "assistant", "content" : json.dumps({"step": "analyse", "content": "user is asking for a mathematical expression that involves both multiplication and addition."})}

#         # we are actually hard code the responses of every step
#         # time to automate
#     ]
# )

# print(response.choices[0].message.content)