"""
GhostCorp deployment configuration.
"""

APPLICATION_NAME = "ghostcorp"
DEPLOYMENT_ENVIRONMENT = "production"

ARTIFACT_DIRECTORY = "build"
ARTIFACT_NAME = "ghostcorp.zip"

DEPLOYMENT_REGION = "ap-south-1"
DEPLOYMENT_STATUS = "enabled"

# Deployment service configuration.
DEPLOYMENT_SERVICE = "ghostcorp-deploy"
DEPLOYMENT_TIMEOUT = 300