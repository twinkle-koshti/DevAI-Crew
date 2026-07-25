# Runs generated python code via subprocess
import subprocess
import sys

def execute_code_safely(script_path: str) -> tuple[int, str, str]:
    """Runs the generated python script safely inside a subprocess shell with a timeout handler."""
    print(f"🏃 Executing and testing code file: '{script_path}'...")
    try:
        # Executes the script and captures output logs
        result = subprocess.run(
            [sys.executable, script_path], 
            capture_output=True, 
            text=True, 
            timeout=15  # Prevents infinite loops in generated code
        )
        return result.returncode, result.stdout, result.stderr
        
    except subprocess.TimeoutExpired:
        return -1, "", "Execution Timeout: The code took too long to respond (Possible Infinite Loop detected)."
    except Exception as e:
        return -1, "", f"Execution Framework Error: {str(e)}"
