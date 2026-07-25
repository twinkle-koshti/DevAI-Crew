# Handles virtual environment sandboxing
import os
import sys
import subprocess

def ensure_virtual_env():
    """Checks if the script is running inside a virtual environment to prevent bloating main system packages."""
    is_venv = hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix)
    
    if not is_venv:
        print("⚠️ Warning: Not running inside a virtual environment (venv)!")
        print("💡 Tip: It is highly recommended to activate a venv before running DevAI-Crew.")
        return False
    return True
