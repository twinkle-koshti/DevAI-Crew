# Extracts raw python code from markdown string
import re

def extract_python_code(markdown_text: str) -> str:
    """Helper utility to extract clean python code from LLM response markdown"""
    pattern = r"```python(.*?)```"
    matches = re.findall(pattern, markdown_text, re.DOTALL)
    if matches:
        return matches[0].strip()
    return markdown_text.strip()
