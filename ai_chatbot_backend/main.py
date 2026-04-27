from fastapi import FastAPI
from pydantic import BaseModel
import openai
import os

app = FastAPI(title="College AI Chatbot Backend", description="A backend service for an AI chatbot handling college queries.")

# Set OpenAI API key from environment variable
openai.api_key = os.getenv("OPENAI_API_KEY")

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat(request: ChatRequest):
    """
    Endpoint to send a message to the AI chatbot and receive a response.
    The AI is prompted to focus on college-related topics.
    """
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful AI assistant specializing in college-related queries. Answer questions about admissions, courses, campus life, financial aid, student life, academic advising, and other college topics accurately and helpfully. If the query is not related to college, politely redirect to college topics."
                },
                {"role": "user", "content": request.message}
            ],
            max_tokens=500,
            temperature=0.7
        )
        ai_response = response.choices[0].message.content
        return {"response": ai_response}
    except Exception as e:
        return {"error": str(e)}

@app.get("/")
async def root():
    return {"message": "College AI Chatbot Backend is running."}
