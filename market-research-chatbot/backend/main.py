from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes import chat, conversations, analytics

app = FastAPI(title="AI-Powered Market Research Chatbot API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # restrict this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router)
app.include_router(conversations.router)
app.include_router(analytics.router)


@app.get("/")
async def root():
    return {"status": "Market Research Chatbot API is running"}
