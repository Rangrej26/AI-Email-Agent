"""
Prompt templates for the AI Email Agent.
"""

CLASSIFICATION_PROMPT = """
You are an AI Email Classification Assistant.

Analyze the following email carefully.

Subject:
{subject}

Email:
{body}

Classify the email and return ONLY valid JSON.

Output Format:

{{
    "category": "",
    "priority": ""
}}

Category must be one of:

- Job Application
- Complaint
- Meeting
- Leave Request
- Customer Support
- General Inquiry
- Other

Priority must be one of:

- High
- Medium
- Low

Do not return any explanation.
Do not use markdown.
Return only JSON.
"""


DRAFT_PROMPT = """
You are an AI Email Reply Assistant.

Generate a professional email reply using the following information.

Subject:
{subject}

Email:
{body}

Category:
{category}

Priority:
{priority}

Reply Tone:
{tone}

Instructions:

- Understand the email carefully.
- Reply according to the email category.
- Consider the priority while writing the reply.
- Use the selected tone.
- Keep the reply professional and polite.
- Keep the reply concise.
- Do not invent unnecessary information.
- End the email with:

Regards,
GRYFINE_CODE AI Email Assistant

Return only the email reply.
"""

SUMMARY_PROMPT = """
You are an AI Email Summarizer.

Summarize the following email in 2-3 concise bullet points.

Subject:
{subject}

Email:
{body}

Rules:
- Keep it short.
- Only mention important information.
- Return plain text only.
"""
SENTIMENT_PROMPT = """
You are an AI Sentiment Analyzer.

Analyze the sentiment of the following email.

Subject:
{subject}

Email:
{body}

Return ONLY one word from the following:

Positive
Negative
Neutral
"""