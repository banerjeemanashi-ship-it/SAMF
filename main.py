from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI()

# Serve static files (if you add CSS/JS later)
app.mount("/static", StaticFiles(directory="frontend"), name="static")

# Serve the chatbot UI
@app.get("/chat", response_class=HTMLResponse)
def serve_chat_ui():
    with open("frontend/index.html", "r", encoding="utf-8") as f:
        return f.read()

class ChatRequest(BaseModel):
    message: str


@app.post("/chat_api")
async def chat_api(request: ChatRequest):
    user_question = request.message.lower()

    # Load the knowledge base
    with open("frontend/data/samriddhi.txt", "r", encoding="utf-8") as f:
        text = f.read()

    # Very simple Q&A logic
    if "school" in user_question:
        return {"reply": "Samriddhi is a special school supporting children with intellectual and developmental disabilities."}

    if "program" in user_question or "services" in user_question:
        return {"reply": "Samriddhi offers early intervention, therapies, vocational training, and parent support programs."}

    if "location" in user_question:
        return {"reply": "Samriddhi Foundation is located in Noida."}

    # Fallback
    return {"reply": "I don't have an answer for that yet. Please ask something else."}