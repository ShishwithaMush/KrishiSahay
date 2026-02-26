from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Query(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "KrishiSahay Backend Running"}


@app.post("/ask")
def ask(query: Query):
    question = query.question.lower()

    if "yellow" in question:
        response = "Yellow leaves may indicate nutrient deficiency or fungal infection."
    elif "water" in question:
        response = "Ensure proper irrigation and avoid overwatering."
    elif "pest" in question:
        response = "Check for insect infestation and consider organic pesticide treatment."
    else:
        response = "Please provide more details about your crop issue."

    return {
        "question_received": query.question,
        "answer": response
    }