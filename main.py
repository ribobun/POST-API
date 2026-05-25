from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class QueryRequest(BaseModel):
    query: str

finance_terms = {
    "inflation": "Inflation is the increase in prices over time.",
    "compound interest": "Interest calculated on both principal and accumulated interest.",
}

@app.get("/")
def home():
    return {"message": "Finance API is running"}

@app.post("/explain-finance")
def explain_finance(req: QueryRequest):
    term = req.query.lower()
    
    return {
        "term": term,
        "definition": finance_terms.get(
            term,
            "Sorry, I don't have an explanation for that yet."
        )
    }