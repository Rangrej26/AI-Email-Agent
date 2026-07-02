"""
Email Classification Service
"""
import json

from app.prompt import CLASSIFICATION_PROMPT
from app.models.schemas import Classification
from app.services.llm import llm

class EmailClassifier:
    """
    Classifies an email using the LLM.
    """
    def classify(self,subject:str,body:str)->Classification:
        
     prompt= CLASSIFICATION_PROMPT.format(
            subject=subject,
            body=body,
        )
     response=llm.invoke(prompt)#send prompt to ai
     data=json.loads(response.content)
     return Classification(**data)
