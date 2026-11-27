from contextlib import asynccontextmanager
from langchain_core.messages import HumanMessage
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import HTTPException
from app.main import build_workflow

workflow = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global workflow
    workflow = await build_workflow()
    yield

app = FastAPI(lifespan=lifespan)


class ChatRequest(BaseModel):
    question: str

@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        result = await workflow.ainvoke(
            {"messages": [HumanMessage(content=request.question)]}
        )
        return {"answer": result["messages"][-1].content}

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="The assistant could not process your request. Please try again.",
        )