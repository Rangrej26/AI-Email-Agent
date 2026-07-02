
"""
Main entry point of the AI Email Agent.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.email import router as email_router


app = FastAPI(
    title="AI Email Reply Generator",
    description="Generate AI-powered email replies using NLP and LLM",
    version="1.0.0"
)
#Allow frontens requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
#Register API routes
app.include_router(email_router)

@app.get("/")
def home():
    return{
        "message": "Welcome to AI Email Reply Generator",
        "status": "Running Successfully"
    }