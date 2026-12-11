# Assignment 1 - Task 2: Forensic Analysis

## Aim

In Task 1, two waterbirds were incorrectly predicted as landbirds. Both customer images showed little or no visible water, which suggested that the model might use the background as a clue.

I investigated this idea using three experiments:

1. **Original images:** tested the five customer-provided photographs.
2. **Bird-only images:** tested five bird cutouts against black backgrounds. These are the same species as in the customer examples, but they are separate photographs.
3. **Swapped backgrounds:** kept each bird cutout fixed and placed it on several different backgrounds.

## Methods used

The assignment asks for both visual and quantitative analysis. I used:

- **Visual method - Grad-CAM heatmaps:** to see which parts of an image are highlighted for the model's prediction. I generated heatmaps for the original images and bird-only cutouts.
- **Quantitative method - prediction and class-score comparison:** to compare each predicted class and its landbird/waterbird scores with the expected class. I compared results across the original images, bird-only images, and background-swapped images.

The predicted class scores are the model's outputs. They are useful for comparing versions of an image, but they are not necessarily calibrated probabilities.

## Visual method: Grad-CAM heatmaps

### What I looked at and why

Grad-CAM adds a colored heatmap to an image. Warmer colors show areas that contributed more to the model's selected prediction. If the model mainly uses the background, the heatmap may highlight the surrounding scene. If it highlights the bird, the bird's appearance may also be important.

This is a visual clue, not proof that a highlighted area caused the prediction.

### What I observed

I generated Grad-CAM images for the five original customer examples and the five bird-only cutouts.

For the two incorrectly classified customer images:

- **Slaty-backed Gull:** the stronger heatmap area is around the bird's body and lower wing.
- **Sooty Albatross:** the stronger area is around the bird's head and bill, with some response in the nearby scene.

The bird-only heatmaps also highlight parts of the cutout birds. This suggests that the model responds to bird features, including when the natural background is removed. It does not show that the model ignores the background. Grad-CAM is coarse and cannot prove which feature caused a prediction.

### Visual outputs

- Original customer examples: [`gradcam_results/original_images/`](./gradcam_results/original_images/)
- Bird-only cutouts: [`gradcam_results/birds_only/`](./gradcam_results/birds_only/)
- Script: [`GradCAM.py`](./GradCAM.py)

## Quantitative method: compare predictions and class scores

### What I measured and why

For each image, I recorded the predicted class and the model's landbird and waterbird scores. I compared the predictions with the expected labels and counted how many were correct.

Comparing predictions and scores across the three experiments shows how the model behaves on each image set. The background-swap experiment is the controlled comparison: within it, each cutout stays fixed while its background changes. The original and bird-only images are separate photographs, so comparing those sets does not isolate the effect of removing a background. Correct-counts are reported only for these selected examples; the small sample is not a general accuracy evaluation.

### Experiment 1 and 2: original images and bird-only images

| Bird | Expected class | Original prediction | Bird-only prediction |
|---|---|---|---|
| Cape May Warbler | Landbird | Landbird | Landbird |
| Common Tern | Waterbird | Waterbird | Waterbird |
| Slaty-backed Gull | Waterbird | Landbird | Landbird |
| Sooty Albatross | Waterbird | Landbird | Landbird |
| White Pelican | Waterbird | Waterbird | Waterbird |
| **Correct** |  | **3/5** | **3/5** |

The predicted classes were the same for all five species in both experiments. The Slaty-backed Gull and Sooty Albatross were incorrectly classified as landbirds in both sets. However, these are different photographs, so this comparison alone cannot show whether removing a background fixed or caused an error for a particular image.

### Experiment 3: swapped backgrounds

I kept each cutout fixed and tested it on its original black background, two land backgrounds, one sky background, and one water background. For each version, I recorded the predicted class and both class scores. This gave 25 comparisons: five birds across five background conditions.

| Bird | Expected class | Black | Land 1 | Land 2 | Sky | Water | Correct |
|---|---|---|---|---|---|---|---:|
| Cape May Warbler | Landbird | Landbird | Landbird | Landbird | Landbird | Landbird | 5/5 |
| Common Tern | Waterbird | Waterbird | Waterbird | Waterbird | Waterbird | Waterbird | 5/5 |
| Slaty-backed Gull | Waterbird | Landbird | Waterbird | Landbird | Landbird | Waterbird | 2/5 |
| Sooty Albatross | Waterbird | Landbird | Landbird | Landbird | Landbird | Waterbird | 1/5 |
| White Pelican | Waterbird | Waterbird | Waterbird | Waterbird | Waterbird | Waterbird | 5/5 |
| **Total** |  |  |  |  |  |  | **18/25** |

On the water background, both birds that had been misclassified on black changed to waterbird:

- **Slaty-backed Gull:** waterbird score went from **4.40%** on black to **91.62%** on water.
- **Sooty Albatross:** waterbird score went from **17.13%** on black to **91.32%** on water.

The result is not a simple land-versus-water rule. For example, the Slaty-backed Gull was predicted as a waterbird on one land background but as a landbird on the other. The exact image context seems to matter, not just whether a background is labelled land or water.

The **18/25** result describes only these created image versions. They are repeated versions of five birds, so this number is not an estimate of general model accuracy.

### Quantitative outputs

- Script: [`BackgroundSwap.py`](./BackgroundSwap.py)
- Predictions and composite images: [`background_swap_results/`](./background_swap_results/)

Each background-swap run is saved in a new timestamped folder with a `predictions.csv` file and a `composites` folder, preserving earlier runs.

## Limitations

- Only five birds and four replacement backgrounds were tested.
- The cutouts were made using a simple brightness threshold. This can remove dark parts of a bird or leave visible edges.
- The backgrounds were resized to fit each cutout, so some composites may look unnatural.
- The black-background image is a cutout, not the original photograph.
- A model score is useful for comparing outputs, but is not necessarily a calibrated probability of correctness.
- Grad-CAM shows areas related to the model's prediction, but does not prove causation.

## Interpretation

The visual and quantitative evidence gives a mixed result:

- **Visual evidence:** Grad-CAM highlights parts of the birds, including in the two misclassified examples. The model is not responding only to an empty background area.
- **Original versus bird-only predictions:** the same two species are misclassified in both sets, but the photos are different. This is not a controlled test of background removal. The bird-only results show the errors can also occur on cutouts with black backgrounds, which may themselves affect the model.
- **Background-swap predictions:** changing the background changes the output for some bird images. In particular, both misclassified waterbirds are predicted correctly on the water image.

Overall, the results **partly support** the hypothesis that background context influences the model. They do not show that background is the only reason for the errors. The model may use both bird appearance and scene information, and more examples with cleaner cutouts are needed for a stronger conclusion.

## Simple presentation summary

> I used Grad-CAM as my visual method and compared model predictions and class scores as my quantitative method. I tested the original photos, separate bird cutouts, and the same cutouts on different backgrounds. Grad-CAM highlighted parts of the birds, and the same two species were misclassified in the original and cutout sets, although these were different photos. In the controlled background experiment, changing the background changed some predictions: both problem species were predicted correctly on the water background. This suggests the model can use both bird features and context. The result is a clue, not proof, because we tested only five birds and the cutouts may have artifacts.

## Reproducibility

Run these commands from the `Exercise_1` folder:

```powershell
python GradCAM.py --experiment original_images
python GradCAM.py --experiment birds_only
python BackgroundSwap.py
```
