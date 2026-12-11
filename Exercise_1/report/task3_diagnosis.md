# Assignment 1 - Task 3: Diagnosis and Verification

## Final diagnosis

The model is sensitive to image context. Changing the background changed the prediction for some of the same bird cutouts. However, the evidence does not show that the model uses only the background: Grad-CAM also highlights parts of the birds, and several predictions stayed the same across different backgrounds.

The best-supported diagnosis is that the model can use both bird appearance and surrounding context. This context sensitivity is one reason it may fail on unusual bird-and-background combinations, but the current experiments do not establish that it is the only cause of the customer errors.

## Evidence from the experiments

| Evidence | Result | What it tells us |
|---|---|---|
| Original customer images | The model classified 3 of 5 correctly. It predicted the Slaty-backed Gull and Sooty Albatross as landbirds, with scores of 95.64% and 95.37%. | The two errors are confident mistakes on waterbirds pictured without a typical water setting. |
| Grad-CAM on the original errors | The heatmaps highlight parts of the birds: the gull's body and wing, and the albatross's head and bill. | The bird itself contributes to the predictions. Grad-CAM is only a visual clue; it cannot prove what caused an answer. |
| Bird-only images | The model also classified 3 of 5 bird-only images correctly. The Slaty-backed Gull and Sooty Albatross species were again predicted as landbirds. | The errors can also occur on bird cutouts with black backgrounds. These are different photographs from the customer examples, so this is not a controlled test of removing the background from the same image. |
| Background swaps | With the same cutout, the Slaty-backed Gull changed from landbird on black (95.60% landbird) to waterbird on the water background (91.62% waterbird). The Sooty Albatross changed from landbird on black (82.87% landbird) to waterbird on water (91.32% waterbird). | Changing the background can change the model's output, supporting the idea that context influences predictions. |
| Other swapped backgrounds | The gull was predicted as a waterbird on one land background but as a landbird on the other. The Sooty Albatross stayed a landbird on both land backgrounds and the sky background. | The result is not a simple rule where every land scene means landbird and every water scene means waterbird. The specific image and its details matter. |

The background-swap experiment produced 18 correct predictions among 25 created image versions. This is a description of these five cutouts under five conditions, not a measure of general model accuracy.

## Status of the initial hypotheses

### H1 - The model may rely on background or habitat context

**Partly supported.** When the bird cutout stayed fixed, changing its background changed the output for the Slaty-backed Gull and Sooty Albatross. Both were predicted as waterbirds on the water background after being predicted as landbirds on black. This shows that the background can influence the model.

The evidence does not show that background is the only cue. Some predictions stayed the same, and Grad-CAM highlighted parts of the birds. The experiment also used a small number of synthetic composites.

### H2 - The internal evaluation may not represent the customer's image conditions

**Plausible, but not verified by these experiments.** The background-swap results show that context can influence the model, which is consistent with the idea that familiar bird-and-habitat combinations could help the model score well during internal evaluation. But the training and evaluation images, their background distributions, and the split method were not examined here. Therefore, we cannot claim that this is why the reported internal accuracy was high.

### H3 - Other visual differences may also contribute

**Still possible; not isolated by the experiments.** Grad-CAM highlights bird regions, and the images differ in pose, size, and appearance. The experiments did not independently control those factors, so their effects remain uncertain.

## Why internal evaluation could be high

One possible explanation is that the internal evaluation images had similar patterns to the training images. For example, if waterbirds were usually photographed near water and landbirds usually photographed on land in both sets, the model could use those patterns and still achieve high scores. Customer examples with less typical backgrounds could then be harder.

The background-swap experiment supports the key part of this explanation: changing the surroundings can change the prediction. However, this project did not test the original internal evaluation set, so it cannot confirm that the training and evaluation data had those correlations. This explanation should be presented as a likely possibility, not as a proven fact.

To verify it, evaluate the original held-out data separately for four groups:

1. Landbirds on land
2. Landbirds on water
3. Waterbirds on land
4. Waterbirds on water

If accuracy is much lower for waterbirds on land or landbirds on water, that would provide direct evidence that the internal evaluation hides failures on uncommon bird-and-background combinations.

## Limitations

- The experiments use only five bird cutouts and a few example backgrounds.
- The bird-only cutouts are separate photographs from the customer examples, so their predictions cannot be compared as a same-image background-removal test.
- The cutout mask uses a brightness threshold and may remove dark bird details or leave edge artifacts.
- The replacement backgrounds were resized to fit the cutouts and may contain their own distinctive objects or visual cues.
- Grad-CAM highlights areas related to a prediction, but does not prove causation.
- The internal training and evaluation data were not available for checking the proposed dataset-distribution explanation.

## Conclusion

The experiments support a **context-sensitive model**, not a proven background-only model. Background changes caused clear prediction changes for two waterbird cutouts, while Grad-CAM also highlighted bird features. The model's errors are therefore consistent with it using a mixture of bird appearance and scene context. The exact cause of the high internal evaluation score remains unverified until the original evaluation data are checked by bird class and background type.

## Simple presentation summary

> The model correctly classified 3 of the 5 customer examples and confidently misclassified two waterbirds shown without typical water backgrounds. Grad-CAM highlighted parts of those birds, so the model was not responding only to empty background. In our controlled background swaps, changing the background changed the predictions for two bird cutouts, and both were classified as waterbirds on the water background. This supports the idea that context affects the model, but it does not prove that context is the only cause. Similar background patterns in the original training and evaluation data could explain the high internal scores, but we would need to check that data to confirm it.

## Related results

- Task 1 initial inspection: [`task1_initial_inspection.md`](./task1_initial_inspection.md)
- Task 2 methods and results: [`../Task 2 report.md`](../Task%202%20report.md)
- Original-image predictions and heatmaps: [`../gradcam_results/original_images/`](../gradcam_results/original_images/)
- Background-swap predictions and composites: [`../background_swap_results/`](../background_swap_results/)
