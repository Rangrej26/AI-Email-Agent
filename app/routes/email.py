"""
Email API Routes
"""
from fastapi import APIRouter
from pydantic import BaseModel
from app.models.schemas import EmailRequest 
from app.agent import EmailAgent
router=APIRouter()
agent=EmailAgent()


@router.post("/generate")
def generate_email(request: EmailRequest):
    result=agent.process_email(
        subject=request.subject,
        body=request.body,
        tone=request.tone,
    )
    return result