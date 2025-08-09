from openai import OpenAI
from dotenv import load_dotenv
import os
import json
import requests

load_dotenv()
apikey = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=apikey)

def get_weather(city : str):
    print("tool called : get_weather,",city)
    
    # todo : do an actual api call
    url = f"https://wttr.in/{city}?format=%C+%t"
    res = requests.get(url)

    if res.status_code == 200 : 
        return f"the weather in {city} is {res.text}"

    return "something went wrong"

def run_command(command):
    result = os.system(command=command)
    return result

available_tools = {
    "get_weather" : {
        "fn" : get_weather,
        "description" : "takes the city name as an input and returns the current weather for the city"
    },
    "run_command" : {
        "fn" : run_command,
        "description" : "takes a command as input to execute on system and returns output"
    }
}

system_prompt = """
you are a helpful AI assistant who is specialized in resolving user query
you work on start, plan, action, observe mode
for the given user query and available tool, plan the step by step exceution, based on the planning select the relevant tool from the available tool, and based on the tool selection, you perform an action to call the tool
wait for the observation and based on the observation from the tool call resolve the user query

rules : 
- follow the output json format
- always perform one step at a time and wait for next input
- carefully analyse the user query

output json format : 
{{
    "step" : "string",
    "content" : "string",
    "function" : "the name of the function if the step is action",
    "input" : "the input parameter for the fuction"
}}

available tools : 
- get_weather : takes city name as an input and returns the current weather of the city
- run_command : takes a command as input to execute on system and returns output

example : 
user query : what is the weather of new york?
output : {{"step" : "plan", "content" : "the user is interested in weather data of new york"}}
output : {{"step" : "plan", "content" : "from the available tool i should call get_weather"}}
output : {{"step" : "action", "function" : "get_weather","input" : "new york"}}
output : {{"step" : "observe", "output" : "12 degree cel"}}
output : {{"step" : "output", "content" : "the weather for new york seems to be 12 degrees"}}
"""
# automate
messages = [{"role" : "system", "content" : system_prompt},]


while True : 
    query = input("> ")
    messages.append({"role" : "user", "content" : query})

    while True : 
        res = client.chat.completions.create(
        model="gpt-4o-mini",
        response_format={"type" : "json_object"},
        messages=messages
        )

        parsed_output = json.loads(res.choices[0].message.content)
        messages.append({"role" : "assistant", "content" : json.dumps(parsed_output)})

        if parsed_output.get("step") == "plan":
            print(f"plan : {parsed_output.get('content')}")
            continue

        if parsed_output.get("step") == "action" : 
            print("performing action")
            toolName = parsed_output.get("function")
            toolInput = parsed_output.get("input")
            if available_tools.get(toolName) != False:
                output = available_tools.get(toolName).get("fn")(toolInput)
                messages.append({"role" : "assistant", "content" : json.dumps({"step" : "observe", "output" : output})})
                continue

        if parsed_output.get("step") == "output" : 
            print(f"output : {parsed_output.get('content')}")
            break
    

# res = client.chat.completions.create(
#     model="gpt-4o-mini",
#     response_format={"type" : "json_object"},
#     messages=[
#         {"role" : "system", "content" : system_prompt},
#         {"role" : "user", "content":"what is the weather of kolkata?"},

#         # manual
#         {"role" : "assistant", "content" : json.dumps({"step" : "plan", "content" : "the user is interested in weather data of kolkata"})},

#         {"role" : "assistant", "content" : json.dumps({"step": "plan", "content": "from the available tool I should call get_weather"})},

#         {"role" : "assistant", "content" : json.dumps({"step": "action", "function": "get_weather", "input": "kolkata"})},

#         {"role" : "assistant", "content" : json.dumps({"step": "observe", "output": "28 degree Celsius, clear sky"})}
        
#         ]
# )

# print(res.choices[0].message.content)


