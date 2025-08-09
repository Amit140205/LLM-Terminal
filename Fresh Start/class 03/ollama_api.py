from fastapi import FastAPI
from ollama import Client
from fastapi import Body


app = FastAPI()
client = Client(
    host="http://localhost:11434"
)

# pull the model
client.pull("gemma3:1b")

@app.post("/chat")
#user-input
def chat(message : str = Body(...,description="chat message")):
    # run the ollama if any post requests
    res = client.chat(
        model="gemma3:1b",
        messages= [{
            "role" : "user",
            # "content" : "hey there"
            "content" : message
        }]
    )

    return res['message']['content']