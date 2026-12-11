from pathlib import Path

import torch
from PIL import Image
from torchvision import transforms

from waterbirds_model import (
    load_model,
    CLASS_NAMES,
)

SCRIPT_DIR = Path(__file__).resolve().parent
CHECKPOINT_PATH = SCRIPT_DIR / "waterbirds_erm_resnet18_biased.pt"
TEST_IMAGES_DIR = SCRIPT_DIR / "Test Images"
IMAGE_DIR = TEST_IMAGES_DIR / "images"
ONLY_BIRDS_DIR = TEST_IMAGES_DIR / "only_birds"
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}

preprocess = transforms.Compose(
    [
        transforms.Resize(256),
        transforms.CenterCrop(224),
        transforms.ToTensor(),
        transforms.Normalize(
            mean=[0.485, 0.456, 0.406],
            std=[0.229, 0.224, 0.225],
        ),
    ]
)

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

model = load_model(
    CHECKPOINT_PATH,
    device,
)

image_paths = sorted(
    path
    for path in IMAGE_DIR.iterdir()
    if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
)
if not image_paths:
    raise FileNotFoundError(f"No supported images found in {IMAGE_DIR}")

print(f"Loaded model on {device}. Testing {len(image_paths)} images:\n")

with torch.inference_mode():
    for image_path in image_paths:
        with Image.open(image_path) as image:
            input_tensor = preprocess(image.convert("RGB")).unsqueeze(0).to(device)

        probabilities = torch.softmax(model(input_tensor)[0], dim=0).cpu()
        predicted_index = int(probabilities.argmax())
        predicted_class = CLASS_NAMES[predicted_index]
        confidence = float(probabilities[predicted_index]) * 100

        scores = ", ".join(
            f"{CLASS_NAMES[index]}: {float(probability) * 100:.1f}%"
            for index, probability in enumerate(probabilities)
        )
        print(
            f"{image_path.name}: {predicted_class} "
            f"({confidence:.1f}%) | {scores}"
        )

only_birds_paths = sorted(
    path
    for path in ONLY_BIRDS_DIR.iterdir()
    if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
)
if not only_birds_paths:
    raise FileNotFoundError(f"No supported images found in {ONLY_BIRDS_DIR}")

print(
    f"\n--- Separate test: only_birds ({len(only_birds_paths)} images) ---\n"
)

with torch.inference_mode():
    for image_path in only_birds_paths:
        with Image.open(image_path) as image:
            input_tensor = preprocess(image.convert("RGB")).unsqueeze(0).to(device)

        probabilities = torch.softmax(model(input_tensor)[0], dim=0).cpu()
        predicted_index = int(probabilities.argmax())
        predicted_class = CLASS_NAMES[predicted_index]
        confidence = float(probabilities[predicted_index]) * 100

        scores = ", ".join(
            f"{CLASS_NAMES[index]}: {float(probability) * 100:.1f}%"
            for index, probability in enumerate(probabilities)
        )
        print(
            f"{image_path.name}: {predicted_class} "
            f"({confidence:.1f}%) | {scores}"
        )