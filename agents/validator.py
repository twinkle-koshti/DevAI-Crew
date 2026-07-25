# Verifies code syntax before running
import ast

def validate_syntax(code: str) -> tuple[bool, str]:
    """Validates Python syntax locally using Abstract Syntax Trees without running it"""
    try:
        ast.parse(code)
        return True, "Valid Syntax"
    except SyntaxError as e:
        return False, f"SyntaxError on line {e.lineno}: {e.msg}"
