from fastapi import FastAPI
from pydantic import BaseModel
from .chatbot import run_chatbot

app = FastAPI()

class Query(BaseModel):
    user_input: str

@app.post("/chat")
def chat_endpoint(query: Query):
    response = run_chatbot(query.user_input)
    return {"response": response}