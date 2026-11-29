"""
Authentication module.
"""

from src.config.settings import JWT_ALGORITHM

def authentication_status():
    return {
        "enabled": True,
        "algorithm": JWT_ALGORITHM
    }