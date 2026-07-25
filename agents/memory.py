import json
import os

MEMORY_FILE = "memory.json"

def load_memory() -> dict:
    """Safely loads memory.json and handles empty or corrupt file scenarios."""
    if os.path.exists(MEMORY_FILE):
        try:
            # Check if file size is greater than 0 bytes
            if os.path.getsize(MEMORY_FILE) > 0:
                with open(MEMORY_FILE, "r") as f:
                    return json.load(f)
        except json.JSONDecodeError:
            print("⚠️ memory.json was empty or corrupt. Re-initializing template.")
            return {}
    return {}

def save_error_fix(error_signature: str, fixed_code: str):
    """Saves structural error signatures locally for continuous iteration learning."""
    memory = load_memory()
    # Clean the error signature string
    clean_signature = str(error_signature).strip()
    memory[clean_signature] = fixed_code
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=4)
