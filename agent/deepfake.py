import torch
import torchvision.models as models

model = models.resnet18(pretrained=True)
model.eval()

def detect_deepfake(image_tensor):
    output = model(image_tensor)
    _, predicted = torch.max(output, 1)
    return predicted.item()