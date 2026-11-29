"""
API routes.
"""

def get_status():
    return {"service": "GhostCorp API", "status": "online"}

def get_version():
    return {"version": "1.0.0"}