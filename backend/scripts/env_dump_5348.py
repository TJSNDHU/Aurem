import os
from typing import Dict

def dump_env() -> Dict[str, str]:
    """Returns a dictionary of environment variables containing sensitive key patterns.
    
    Scans os.environ for keys containing 'API_KEY', 'SECRET', or 'TOKEN' (case insensitive).
    Returns a dictionary with matching keys and their raw values.
    
    Security Note:
    - This function intentionally returns raw values for debugging purposes.
    - In production, consider redacting or hashing values before logging/displaying.
    """
    sensitive_patterns = ('API_KEY', 'SECRET', 'TOKEN')
    return {
        key: value 
        for key, value in os.environ.items()
        if any(pattern.lower() in key.lower() for pattern in sensitive_patterns)
    }
