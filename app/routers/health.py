"""Health Check Endpoints"""

from fastapi import APIRouter, status
from datetime import datetime

router = APIRouter()

@router.get("/", status_code=status.HTTP_200_OK)
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "service": "SHE ROOM JO Backend"
    }

@router.get("/live", status_code=status.HTTP_200_OK)
async def liveness_probe():
    """Kubernetes liveness probe"""
    return {"status": "alive"}

@router.get("/ready", status_code=status.HTTP_200_OK)
async def readiness_probe():
    """Kubernetes readiness probe"""
    return {"status": "ready"}
