from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from llm import get_llm_response, clear_history, get_history
from actions import search_web, compare_products

app = FastAPI(title="NexaAI - Smarter Alexa")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="."), name="static")

class ChatRequest(BaseModel):
    message: str
    mode: str = "chat"  # "chat" or "voice"

class ChatResponse(BaseModel):
    reply: str
    action: str = "none"  # "search", "compare", "automate", "chat"
    data: dict = {}

@app.get("/")
def root():
    return FileResponse("index.html")

@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    user_msg = req.message.strip()
    if not user_msg:
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    # detect intent
    msg_lower = user_msg.lower()

    if any(w in msg_lower for w in ["compare", "vs", "better", "difference between", "which is"]):
        action = "compare"
        reply, data = await compare_products(user_msg)
    elif any(w in msg_lower for w in ["search", "find", "latest", "news", "current", "today"]):
        action = "search"
        reply, data = await search_web(user_msg)
    elif any(w in msg_lower for w in ["turn on", "turn off", "set", "dim", "lock", "unlock", "play music"]):
        action = "automate"
        reply = get_llm_response(user_msg, mode="home_automation")
        data = {}
    else:
        action = "chat"
        reply = get_llm_response(user_msg)
        data = {}

    return ChatResponse(reply=reply, action=action, data=data)

@app.post("/clear")
def clear_chat():
    clear_history()
    return {"status": "Conversation cleared"}

@app.get("/history")
def chat_history():
    return {"history": get_history()}
