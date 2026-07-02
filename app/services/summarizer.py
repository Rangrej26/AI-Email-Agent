from app.prompt import SUMMARY_PROMPT
from app.services.llm import llm

class Summarizer:
    def summarizer(self,subject:str,body:str):
        prompt=SUMMARY_PROMPT.format(
            subject=subject,
            body=body
        )
        
        response=llm.invoke(prompt)
        return response.content.strip()
    
