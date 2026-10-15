AI Email Agent

An AI-powered Email Agent built using Python, FastAPI, Streamlit, LangChain, and Groq LLM. This application leverages Generative AI to assist users in generating professional, context-aware email responses with an intuitive web interface.

Features
Generate AI-powered email replies
Email summarization
Email sentiment analysis
Email classification
Fast response generation using Groq LLM
Interactive Streamlit interface
REST API powered by FastAPI
Tech Stack
Python
FastAPI
Streamlit
LangChain
Groq API
Uvicorn
Getting Started
1. Clone the repository
git clone https://github.com/Rangrej26/AI-Email-Agent.git
cd AI-Email-Agent
2. Create a virtual environment
python -m venv .venv
3. Activate the virtual environment

Windows (PowerShell)

.venv\Scripts\Activate.ps1

Windows (Git Bash)

source .venv/Scripts/activate
4. Install the required dependencies
pip install -r requirements.txt
5. Configure environment variables

Create a .env file in the project root and add your Groq API key.

GROQ_API_KEY=your_groq_api_key

Note: Never commit the .env file or your API key to GitHub.

6. Run the FastAPI server
uvicorn app.main:app --reload

The API will be available at:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

7. Launch the Streamlit application

Open a new terminal, activate the virtual environment, and run:

streamlit run streamlit_app.py
Dependencies

All required Python packages are listed in requirements.txt.

Install them using:

pip install -r requirements.txt
Future Improvements
Gmail Integration
User Authentication
Email History
File Attachments
Multi-language Support
Custom Email Templates
