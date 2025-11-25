from ai_model.load_model import get_model
from ai_model.predict import predict_with_model
from dto.response.predict_response import PredictResponse

model, class_names, device = get_model()


def predict_image_service(image_bytes: bytes) -> PredictResponse:
    prediction, confidence = predict_with_model(model, device, image_bytes, class_names)
    return PredictResponse(prediction=prediction, confidence=confidence)