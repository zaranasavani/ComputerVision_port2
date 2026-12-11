# Assignment 1 — Task 1: Initial Inspection and Hypotheses

## Purpose and scope

This section records the initial inspection of the five customer-provided examples. It describes the visible scenes, compares the expected and predicted classes, and proposes hypotheses for the forensic experiments in Task 2. These five examples are a small case study, not a representative accuracy evaluation.

The predictions were generated with the provided ResNet-18 checkpoint. The inference scripts resize images to 256 pixels, take a 224-pixel center crop, and apply ImageNet normalization. The saved predictions and confidence scores are in [`predictions.csv`](../gradcam_results/original_images/predictions.csv).

## Visual inspection and predictions

| Customer example | Expected class | Model prediction | Visible scene |
|---|---|---|---|
| [Cape May Warbler](../images/Cape_May_Warbler_0048_162915.jpg) · [Grad-CAM](../gradcam_results/original_images/Cape_May_Warbler_0048_162915_gradcam.png) | Landbird | Landbird (100.00%) | The bird is perched among branches and vegetation. |
| [Common Tern](../images/Common_Tern_0067_149540.jpg) · [Grad-CAM](../gradcam_results/original_images/Common_Tern_0067_149540_gradcam.png) | Waterbird | Waterbird (100.00%) | The bird is above a post, with water filling the surrounding scene. |
| [Slaty-backed Gull](../images/Slaty_Backed_Gull_0079_796020.jpg) · [Grad-CAM](../gradcam_results/original_images/Slaty_Backed_Gull_0079_796020_gradcam.png) | Waterbird | **Landbird (95.64%)** | The bird is flying; the background is blurred land or vegetation rather than visible water. |
| [Sooty Albatross](../images/Sooty_Albatross_0036_796387.jpg) · [Grad-CAM](../gradcam_results/original_images/Sooty_Albatross_0036_796387_gradcam.png) | Waterbird | **Landbird (95.37%)** | The bird is on a nest or rocky ground, with no visible water. |
| [White Pelican](../images/White_Pelican_0076_96427.jpg) · [Grad-CAM](../gradcam_results/original_images/White_Pelican_0076_96427_gradcam.png) | Waterbird | Waterbird (100.00%) | The bird is floating on water. |

Expected classes follow the bird categories used in the experiment. The confidence values are the model's softmax scores as saved by the inference script; they should not be interpreted as calibrated probabilities.

## Initial observations

- The model predicts **3 of the 5** examples correctly. This is only a descriptive count for these customer cases, not a reliable estimate of real-world accuracy.
- Both errors are waterbirds classified as landbirds. In both images, the bird is shown in a land-based scene rather than on water.
- The three correct examples have scenes that appear consistent with the usual class context: the landbird is among vegetation, and two waterbirds are shown with water.
- The two errors have high reported confidence. A confident score therefore does not prevent the model from making these context-associated mistakes.

The pairing between the errors and land-based scenes is a useful clue, but this inspection alone cannot establish what visual evidence caused either prediction.

## Initial hypotheses

### H1 — The model may rely on background or habitat context

The model may have learned that water is a useful cue for the waterbird class and land or vegetation is a useful cue for the landbird class, rather than relying consistently on the bird itself. This could explain why waterbirds shown on land are classified as landbirds in two customer examples.

**Testable prediction:** If the bird is held constant while its background is changed, the model's class scores or prediction may change with the background.

### H2 — The internal evaluation may not represent the customer's image conditions

If the internal training and evaluation data contain similar correlations between bird class and background, a random or otherwise similar evaluation split could preserve those correlations and produce high accuracy. The customer's examples may include waterbirds in settings that are less represented in that evaluation data.

**Evidence still needed:** The training and evaluation data, their class/background distributions, and split procedure have not been examined here. This is a plausible explanation for the reported internal accuracy, not a verified finding.

### H3 — Other visual differences may also contribute

The customer examples differ in pose, scale, and scene composition. Those factors, or characteristics of particular species, may affect the predictions along with the background. The five examples are insufficient to isolate these explanations.

## Handoff to Task 2

Task 2 should test whether the model's output changes when background context is controlled, and use visualizations to inspect where the model's class-specific evidence appears. The results should be interpreted alongside the limitations above: a small number of examples and a visualization alone cannot prove that the model uses a particular cue.
