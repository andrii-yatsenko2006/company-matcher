import re

def normalize_name(name):
    """Clean company names by removing suffixes and special characters."""
    if not isinstance(name, str): return ""
    name = name.lower()
    # Remove common business entities
    suffixes = [r'\binc\b', r'\bltd\b', r'\bcorp\b', r'\bllc\b', r'\blimited\b', r'\bcompany\b', r'\bco\b']
    for s in suffixes:
        name = re.sub(s, '', name)
    return " ".join(re.sub(r'[^\w\s]', ' ', name).split())

def normalize_address(address_str):
    """Normalize address components for comparison."""
    if not isinstance(address_str, str): return ""
    s = address_str.lower().strip()
    replacements = {
        r'\bstreet\b': 'st', r'\bavenue\b': 'ave', r'\broad\b': 'rd',
        r'\bsuite\b': 'ste', r'\bunit\b': 'u', r'\bdrive\b': 'dr'
    }
    for k, v in replacements.items():
        s = re.sub(k, v, s)
    # Remove non-alphanumeric characters for strict matching
    return re.sub(r'[^a-z0-9]', '', s)