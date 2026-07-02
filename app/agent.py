"""


Main Email Agent
"""
from app.services.classifier import EmailClassifier
from app.services.drafter import EmailDrafter
from app.models.schemas import EmailResponse
from app.services.sentiment import SentimentAnalyzer
from app.services.summarizer import Summarizer

class EmailAgent:
    def __init__(self):
        self.classifier=EmailClassifier()
        self.drafter=EmailDrafter()
        self.sentiment = SentimentAnalyzer()

        self.summarizer = Summarizer()
    def process_email(#receive data from streamlit
            self,
            subject:str,
            body:str,
            tone:str,
    ):
        classification=self.classifier.classify(
            subject,
            body,
        )
        
        sentiment=self.sentiment.analyze(subject,body)
   
        summary=self.summarizer.summarizer(subject,body)


        draft=self.drafter.generate(
            subject=subject,
            body=body,
            category=classification.category,
            priority=classification.priority,
            tone=tone,
        )

        return {
            "category": classification.category,
            "priority": classification.priority,
            "sentiment":sentiment,
            "summary":summary,
            "draft": draft,
        }