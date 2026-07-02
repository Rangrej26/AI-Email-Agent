from app.prompt import SENTIMENT_PROMPT
from app.services.llm import llm

class SentimentAnalyzer:
    def analyze(self,subject:str,body:str):
        prompt=SENTIMENT_PROMPT.format(
            subject=subject,
            body=body
        )

        response=llm.invoke(prompt)
        return response.content
    
