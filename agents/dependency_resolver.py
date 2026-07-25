# AI parses code to find required pip libraries
from crewai import Agent, LLM  # 🛠️ Fix: Native LLM wrapper use karein
import os

def get_resolver_agent():
    # Model ke aage groq/ lagayein
    resolver_llm = LLM(
        model="groq/llama-3.1-8b-instant",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0.0
    )

    return Agent(
        role="Dependency Architecture Resolver",
        goal="Analyze Python code to extract import names and convert them into standard pip install requirements.",
        backstory="You scan scripts for external libraries. You map imports like 'import pandas' to 'pandas' and output a clean comma-separated list of packages.",
        verbose=True,
        llm=resolver_llm
    )

