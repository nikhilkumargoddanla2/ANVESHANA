from groq import Groq
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def research_agent(query):
    prompt = f"""
You are an autonomous research agent.
Analyze the topic deeply and extract:
- Key concepts
- Current trends
- Technical insights
"""
    return _call_llm(prompt + query)

def comparison_agent(query):
    prompt = """
Provide a structured comparison.
Include advantages, disadvantages, and use-cases.
"""
    return _call_llm(prompt + query)

def verdict_agent(query):
    prompt = """
Provide a concise expert verdict and recommendations.
"""
    return _call_llm(prompt + query)

def _call_llm(content):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are a professional research analyst."},
            {"role": "user", "content": content},
        ],
        temperature=0.3,
        max_tokens=600,
    )
    return response.choices[0].message.content
