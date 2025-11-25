import os
import torch
import torch.nn as nn
from torchvision import models

CLASS_NAMES = [
    "Dermatitis",
    "Fungal_infections",
    "Healthy",
    "Hypersensitivity",
    "demodicosis",
    "ringworm",
]

def get_model():
    """
    Load the ResNet50 model trained for dog skin disease classification.
    """

    model_path = os.path.join(os.path.dirname(__file__), "model.pth")

    # Create architecture
    model = models.resnet50()
    num_ftrs = model.fc.in_features
    model.fc = nn.Linear(num_ftrs, len(CLASS_NAMES))

    # Select device
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    # Load weights
    model.load_state_dict(torch.load(model_path, map_location=device))
    model = model.to(device)
    model.eval()

    return model, CLASS_NAMES, device