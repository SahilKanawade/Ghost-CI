"""
GhostCorp internal application.
"""

APP_NAME = "GhostCorp"
APP_VERSION = "1.0.0"

def health():
    return {
        "status": "online",
        "application": APP_NAME,
        "version": APP_VERSION
    }

if __name__ == "__main__":
    print(health())