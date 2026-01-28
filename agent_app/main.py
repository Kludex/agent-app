from .agent import agent
from fastapi import FastAPI
import logfire

app = FastAPI()

logfire.configure()
logfire.instrument_pydantic_ai()
logfire.instrument_fastapi(app)


@app.post("/chat")
async def chat(message: str):
    result = await agent.run(message)
    return {"message": result.output}
