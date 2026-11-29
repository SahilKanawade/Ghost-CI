"""
GhostCorp application configuration.
"""

APP_ENV = "production"
DEBUG = False

JWT_ALGORITHM = "HS256"

# Authentication service configuration.
TOKEN_EXPIRY_MINUTES = 30
SESSION_TIMEOUT = 1800

# Production service endpoints.
AUTH_SERVICE = "https://api.ghostcorp.ctf/auth"
DEPLOYMENT_SERVICE = "https://ci.ghostcorp.ctf/deploy"