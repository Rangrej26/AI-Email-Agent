"""
Email Draft Generator
"""
from app.prompt import DRAFT_PROMPT
from app.services.llm import llm

class EmailDrafter:
    """
    Generates a professional email reply.
    """
    def generate(#this function take a input and gice a ouput
            self,
            subject:str,
            body:str,
            category:str,
            priority:str,
            tone:str,
    )->str:
        prompt=DRAFT_PROMPT.format(
            subject=subject,
            body=body,
            category=category,
            priority=priority,
            tone=tone,

        )
        response=llm.invoke(prompt)
        return response.content
    