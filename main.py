# CLI Interface
from dotenv import load_dotenv
load_dotenv()
from agents.executor import run_devai_workflow

def main():
    print("=========================================")
    print("🤖 Welcome to DevAI-Crew (CLI Mode)      ")
    print("=========================================")
    prompt = input("\nEnter your coding requirement: ")
    if prompt.strip():
        print("\n⏳ Processing workflow (Generating, Resolving, Self-Healing)...")
        final_code = run_devai_workflow(prompt)
        print("\n✨ Process Finished! Check 'generated_output.py' file for code.")

if __name__ == "__main__":
    main()
