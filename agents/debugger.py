# Analyzes error logs & fixes code
from crewai import Agent, LLM  # 🛠️ Fix: Native LLM wrapper use karein
import os

def get_debugger_agent():
    # Model ke aage groq/ lagayein
    debugger_llm = LLM(
        model="groq/llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0.0
    )

    return Agent(
        role="Self-Healing Debugging Expert",
        goal="Analyze runtime exception logs, correlate with code, and provide working fixes.",
        backstory="You are a legendary debugging engineer. You look at Python error traces, find the exact root cause, and output the absolute corrected version of the code.",
        verbose=True,
        llm=debugger_llm
    )

