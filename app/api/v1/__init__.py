from fastapi import APIRouter
from app.api.v1.routes.gitlab import router as gitlab_router
from app.api.v1.routes.health import router as health_router

router = APIRouter(prefix="/v1", tags=["version 1"])

router.include_router(gitlab_router)
router.include_router(health_router)
