from PIL import Image
from io import BytesIO
import torch
from torchvision import transforms

transform = transforms.Compose(
    [
        transforms.Resize(256),
        transforms.CenterCrop(224),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ]
)

def preprocess_image(image_bytes: bytes):
    image = Image.open(BytesIO(image_bytes)).convert("RGB")
    return transform(image).unsqueeze(0)


def predict_with_model(model, device, image_bytes: bytes, class_names):
    img_tensor = preprocess_image(image_bytes).to(device)

    with torch.no_grad():
        outputs = model(img_tensor)
        probs = torch.nn.functional.softmax(outputs[0], dim=0)

    predicted_idx = torch.argmax(probs).item()
    confidence = round(float(probs[predicted_idx].item() * 100), 2)

    return class_names[predicted_idx], confidence