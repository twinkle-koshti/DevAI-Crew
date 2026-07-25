# Orchestrates CrewAI agents & tasks
import os
import re
from crewai import Task, Crew, Process

from .venv_manager import ensure_virtual_env
from .installer import auto_install_packages
from .runner import execute_code_safely
from .coder import get_coder_agent
from .debugger import get_debugger_agent
from .dependency_resolver import get_resolver_agent
from .parser import extract_python_code
from .validator import validate_syntax
from .memory import load_memory, save_error_fix

def sanitize_filename(prompt: str) -> str:
    """Converts user query into a clean snake_case filename."""
    clean = re.sub(r'[^a-zA-Z0-9\s]', '', prompt)
    clean = clean.lower().replace(" ", "_")
    short_name = "_".join(clean.split("_")[:4]) # Max 4 words for readability
    return f"{short_name}.py" if short_name else "generated_code.py"

def run_devai_workflow(user_prompt: str) -> tuple[str, str]:
    """Runs the agent workflow and returns a tuple of (final_code, run_output)."""
    ensure_virtual_env()

    # Create 'generated' folder if it doesn't exist
    os.makedirs("generated", exist_ok=True)
    filename = sanitize_filename(user_prompt)
    script_file_path = os.path.join("generated", filename)

    # 1. Agents Initialize
    coder = get_coder_agent()
    resolver = get_resolver_agent()
    debugger = get_debugger_agent()

    # 2. Phase 1: Code Generation Task
    gen_task = Task(
        description=f"Create a production Python script for: {user_prompt}. Include sample execution logs or demo prints at the bottom.",
        expected_output="Pure python code block inside markdown format.",
        agent=coder
    )
    crew_gen = Crew(agents=[coder], tasks=[gen_task], process=Process.sequential)
    raw_code = str(crew_gen.kickoff())
    clean_code = extract_python_code(raw_code)

    # 3. Phase 2: Dynamic Dependency Resolution Task
    dep_task = Task(
        description=f"Identify third-party packages needed for this code:\n\n{clean_code}",
        expected_output="Comma-separated pip package names, or 'None'.",
        agent=resolver
    )
    crew_dep = Crew(agents=[resolver], tasks=[dep_task], process=Process.sequential)
    dependencies = str(crew_dep.kickoff())
    auto_install_packages(dependencies)

    # 4. Phase 3: Self-Healing Loop (Execution and Active Debugging)
    with open(script_file_path, "w") as f:
        f.write(clean_code)

    final_output_log = ""

    for iteration in range(3): # Max 3 healing loops for high speed
        # Local syntax checking
        is_valid, syntax_msg = validate_syntax(clean_code)
        if not is_valid:
            print(f"⚠️ Syntax Error found! Initiating auto-debug loop {iteration+1}...")
            clean_code = self_heal(clean_code, syntax_msg, debugger, script_file_path)
            final_output_log = f"Syntax Error: {syntax_msg}"
            continue

        # Real runtime code execution
        returncode, stdout, stderr = execute_code_safely(script_file_path)
        
        if returncode == 0:
            print("🎉 Code executed perfectly with zero exceptions!")
            final_output_log = stdout if stdout else "Success: Code executed smoothly but gave no print outputs."
            return clean_code, final_output_log
        else:
            print(f"❌ Runtime Exception encountered! Auto-healing step {iteration+1} triggered...")
            error_msg = stderr.splitlines()[-1] if stderr.splitlines() else "Unknown Runtime Error"
            save_error_fix(error_msg, clean_code) 
            clean_code = self_heal(clean_code, stderr, debugger, script_file_path)
            final_output_log = stderr

    return clean_code, final_output_log

def self_heal(bad_code: str, error_log: str, debugger_agent, file_path: str) -> str:
    debug_task = Task(
        description=f"Fix this code:\n\n{bad_code}\n\nIt failed with error:\n{error_log}",
        expected_output="Absolute corrected python code block inside standard markdown format.",
        agent=debugger_agent
    )
    crew_debug = Crew(agents=[debugger_agent], tasks=[debug_task], process=Process.sequential)
    fixed_raw = str(crew_debug.kickoff())
    fixed_clean = extract_python_code(fixed_raw)
    with open(file_path, "w") as f:
        f.write(fixed_clean)
    return fixed_clean
