import csv
from datetime import datetime
from pathlib import Path

import torch
from PIL import Image, ImageOps
from torchvision import transforms

from waterbirds_model import CLASS_NAMES, load_model


SCRIPT_DIR = Path(__file__).resolve().parent
CHECKPOINT_PATH = SCRIPT_DIR / "waterbirds_erm_resnet18_biased.pt"
TEST_IMAGES_DIR = SCRIPT_DIR / "Test Images"
BIRD_DIR = TEST_IMAGES_DIR / "only_birds"
BACKGROUND_DIR = TEST_IMAGES_DIR / "only_bg"
RESULTS_DIR = SCRIPT_DIR / "background_swap_results"
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}
TRUE_CLASS_BY_SPECIES = {
    "Cape_May_Warbler": "landbird",
    "Common_Tern": "waterbird",
    "Slaty_Backed_Gull": "waterbird",
    "Sooty_Albatross": "waterbird",
    "White_Pelican": "waterbird",
}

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

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = load_model(CHECKPOINT_PATH, device)

bird_paths = sorted(
    path
    for path in BIRD_DIR.iterdir()
    if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
)
background_paths = sorted(
    path
    for path in BACKGROUND_DIR.iterdir()
    if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
)
if not bird_paths:
    raise FileNotFoundError(f"No supported bird cutouts found in {BIRD_DIR}")
if not background_paths:
    raise FileNotFoundError(f"No supported backgrounds found in {BACKGROUND_DIR}")

run_name = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
run_dir = RESULTS_DIR / run_name
composites_dir = run_dir / "composites"
composites_dir.mkdir(parents=True, exist_ok=False)

results_path = run_dir / "predictions.csv"
with results_path.open("w", newline="", encoding="utf-8") as results_file:
    writer = csv.DictWriter(
        results_file,
        fieldnames=[
            "bird_image",
            "background",
            "true_class",
            "predicted_class",
            "confidence_percent",
            "landbird_percent",
            "waterbird_percent",
            "correct",
            "composite_image",
        ],
    )
    writer.writeheader()

    with torch.inference_mode():
        for bird_path in bird_paths:
            species = bird_path.stem.rsplit("_", 1)[0]
            true_class = TRUE_CLASS_BY_SPECIES.get(species)
            if true_class is None:
                raise ValueError(f"No ground-truth class configured for {bird_path.name}")

            with Image.open(bird_path) as source:
                bird = source.convert("RGB")

            variants = [("original_black", bird.copy())]
            for background_path in background_paths:
                with Image.open(background_path) as source:
                    background = ImageOps.fit(
                        source.convert("RGB"),
                        bird.size,
                        method=Image.Resampling.LANCZOS,
                    )

                mask = bird.convert("L").point(
                    lambda value: 255 if value > 12 else 0
                )
                composite = background.copy()
                composite.paste(bird, (0, 0), mask)
                variants.append((background_path.stem, composite))

            for background_name, composite in variants:
                composite_name = (
                    f"{bird_path.stem}__{background_name}.png"
                )
                composite_path = composites_dir / composite_name
                composite.save(composite_path)

                input_tensor = (
                    preprocess(composite).unsqueeze(0).to(device)
                )
                probabilities = torch.softmax(
                    model(input_tensor)[0],
                    dim=0,
                ).cpu()
                predicted_index = int(probabilities.argmax())
                predicted_class = CLASS_NAMES[predicted_index]
                confidence = float(probabilities[predicted_index]) * 100
                landbird_percent = float(probabilities[0]) * 100
                waterbird_percent = float(probabilities[1]) * 100

                writer.writerow(
                    {
                        "bird_image": bird_path.name,
                        "background": background_name,
                        "true_class": true_class,
                        "predicted_class": predicted_class,
                        "confidence_percent": f"{confidence:.2f}",
                        "landbird_percent": f"{landbird_percent:.2f}",
                        "waterbird_percent": f"{waterbird_percent:.2f}",
                        "correct": predicted_class == true_class,
                        "composite_image": f"composites/{composite_name}",
                    }
                )
                print(
                    f"{bird_path.name} on {background_name}: "
                    f"{predicted_class} ({confidence:.1f}%)"
                )

print(f"\nPredictions saved to {results_path}")
print(f"Composite images saved to {composites_dir}")
