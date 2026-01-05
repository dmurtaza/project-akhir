from fastapi import APIRouter
from app.api.routes import assessment, prediction, character, photobooth

router = APIRouter()

router.include_router(assessment.router, prefix="/assessment", tags=["Assessment"])
router.include_router(prediction.router, prefix="/prediction", tags=["Prediction"])
router.include_router(character.router, prefix="/character", tags=["Character"])
router.include_router(photobooth.router, prefix="/photobooth", tags=["Photobooth"])
