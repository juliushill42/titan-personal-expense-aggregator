from fastapi import FastAPI
from agent import Agent33
app = FastAPI(title="Personal-Expense-Aggregator")
agent = Agent33()

@app.post("/execute")
async def execute(payload: dict):
    return agent.execute(payload)
