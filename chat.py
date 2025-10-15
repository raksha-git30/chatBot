from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Model for incoming questions
class Question(BaseModel):
    question: str

# Simple rule-based responses
responses = {
    "hello": "Hi! I am SustainBot. How can I help you today?",
    "hi": "Hi! I am SustainBot. How can I help you today?",
    "bye": "Goodbye! Have a sustainable day!",
    "thanks": "You're welcome!"
}

# Example LCA data
lca_data = {
    "product x": "Product X has 50kg CO2 emission per unit.",
    "product y": "Product Y has 70kg CO2 emission per unit."
}

# Chatbot endpoint
@app.post("/ask")
def ask_question(q: Question):
    question = q.question.lower()
    if question in responses:
        return {"answer": responses[question]}
    elif question in lca_data:
        return {"answer": lca_data[question]}
    else:
        return {"answer": "Sorry, I don't understand that. Can you rephrase?"}

# Root endpoint
@app.get("/")
def home():
    return {"message": "Hello from FastAPI!"}
