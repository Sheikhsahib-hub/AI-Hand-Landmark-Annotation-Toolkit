# Quality Assurance (QA) Checklist

Quality Assurance is the final line of defense before data is fed into a machine learning model. This checklist must be followed by all QA Reviewers when evaluating submitted annotations.

## 1. Completeness Checks
- [ ] **Are there exactly 21 landmarks per hand?**
  - No hand should have 20 or 22 points. The JSON validator script should enforce this.
- [ ] **Are all hands in the image annotated?**
  - Look in the background for secondary subjects or crowds.
- [ ] **Are reflections ignored?**
  - Ensure no points are placed on mirrored hands.

## 2. Labeling Accuracy
- [ ] **Is the Left/Right classification correct?**
  - Check the anatomical thumb position. (Thumb on the left side of a palm-up hand = Right hand).
- [ ] **Are there duplicate annotations?**
  - Ensure two annotators didn't accidentally annotate the same hand twice resulting in two overlapping bounding boxes.

## 3. Spatial & Coordinate Accuracy
- [ ] **Is Point 0 (Wrist) placed correctly?**
  - Must be at the pivot point, not high on the forearm.
- [ ] **Are the Fingertips accurate?**
  - Must not include long fingernails or acrylics. Must end at the skin/flesh boundary.
- [ ] **Are the joint distances logical?**
  - Check for "spaghetti fingers" (e.g., the PIP joint is placed outside the finger contour, creating a zig-zag skeleton).

## 4. Edge Case Handling
- [ ] **Are occluded points estimated correctly?**
  - Hidden joints must logically connect to visible joints. They should not float randomly in space.
- [ ] **Is motion blur handled properly?**
  - Points must be centered in the blur, not tracing the blur trail.

## 5. Confidence Verification
- [ ] **Low Confidence Annotations:** 
  - If the annotator flagged an image for review (e.g., extreme darkness, heavy occlusion), verify if the image should be kept in the dataset or discarded.

---

## 🛠 QA Script Workflow
Before doing manual visual inspection, always run the automated QA scripts:
1. `python scripts/validator.py --dir annotations/json/`
2. Address any structural JSON errors reported by the script.
3. Proceed to visual review using the visualizer tool:
   `python scripts/visualizer.py --image <img_path> --annotation <json_path>`
