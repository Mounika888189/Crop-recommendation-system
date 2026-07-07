from fastapi import APIRouter
from app.schemas.predict import CropInput
from app.services.model_service import predict_crop

router = APIRouter(prefix="/api", tags=["Prediction"])


@router.post("/predict")
def predict(data: CropInput):
    crop = predict_crop(data)

    return {
        "recommended_crop": crop
    }