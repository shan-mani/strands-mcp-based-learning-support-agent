import re

def clean_response(text: str) -> str:
    """Remove thinking tags, LaTeX formatting, markdown formatting, and clean up model response."""
    # Remove thinking tags
    cleaned = re.sub(r'<thinking>.*?</thinking>', '', text, flags=re.DOTALL)
    
    # Remove LaTeX inline math: \( ... \)
    cleaned = re.sub(r'\\\(([^)]+)\\\)', r'\1', cleaned)
    
    # Remove LaTeX display math: \[ ... \]
    cleaned = re.sub(r'\\\[([^\]]+)\\\]', r'\1', cleaned)
    
    # Remove LaTeX commands like \div, \times, etc. and replace with symbols
    cleaned = cleaned.replace(r'\div', '÷')
    cleaned = cleaned.replace(r'\times', '×')
    cleaned = cleaned.replace(r'\cdot', '·')
    
    # Remove any remaining backslashes before common characters
    cleaned = re.sub(r'\\([a-zA-Z]+)', r'\1', cleaned)
    
    # Remove markdown bold formatting: **text** or __text__
    cleaned = re.sub(r'\*\*([^*]+)\*\*', r'\1', cleaned)
    cleaned = re.sub(r'__([^_]+)__', r'\1', cleaned)
    
    # Remove markdown italic formatting: *text* or _text_ (but be careful with underscores in words)
    cleaned = re.sub(r'\*([^*]+)\*', r'\1', cleaned)
    cleaned = re.sub(r'(?<!\w)_([^_]+)_(?!\w)', r'\1', cleaned)
    
    return cleaned.strip()
