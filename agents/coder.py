# Writes application & test code
from crewai import Agent, LLM  # 🛠️ Fix: Native LLM wrapper use karein
import os

def get_coder_agent():
    # Model ke aage groq/ lagayein
    coder_llm = LLM(
        model="groq/llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0.2
    )

    return Agent(
        role="Expert Python Developer",
        goal="Write exceptionally clean, robust, and modular Python code with test cases.",
        backstory="You are a principal software engineer. You write complete, production-ready Python scripts. You always output raw code inside markdown blocks without talking.",
        verbose=True,
        llm=coder_llm
    )

