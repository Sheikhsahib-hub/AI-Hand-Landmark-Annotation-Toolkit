# Edge Case Documentation: Handling Difficult Scenarios

In real-world data, hands are rarely perfectly posed in bright lighting. This document explains how annotators should handle difficult, ambiguous, or distorted imagery.

## 1. Hidden or Missing Fingers (Occlusion)
**Scenario:** A hand is holding an object (like a mug or a phone), and several joints or fingertips are hidden behind the object.
**Action:** 
- Annotators MUST rely on spatial reasoning to estimate the location of the hidden joints. 
- Ensure the structural proportions of the hand remain anatomically possible.
- If a point is 100% outside the image frame (e.g., cut off by the camera), estimate its location outside the frame if the tool allows negative/out-of-bounds coordinates. If not, follow project-specific truncation guidelines (usually mapping to the edge of the bounding box).

## 2. Partial Hands & Truncation
**Scenario:** Only the thumb and index finger are visible on the edge of the image; the rest of the hand is out of frame.
**Action:**
- Annotate the visible points accurately.
- Estimate the hidden points just outside the boundary of the image.
- *Warning:* If less than 30% of the hand is visible (e.g., only one fingertip), do not annotate the hand unless specifically requested by the machine learning engineers.

## 3. Reflections and Mirrors
**Scenario:** A person's hand is reflected in a mirror or a shiny table.
**Action:**
- **Do not** annotate the reflection unless explicitly instructed by the project manager. 
- Only annotate the physical, actual hand.

## 4. Gloves and Hand Coverings
**Scenario:** The subject is wearing winter gloves, latex medical gloves, or partial fingerless gloves.
**Action:**
- **Latex/Tight Gloves:** Annotate normally. The joints are usually still visible.
- **Thick/Winter Gloves:** Estimate the joint locations beneath the fabric. Look for creases and folds in the material to guide your estimation.
- **Mittens:** Do not annotate individual fingers, as there is no spatial reference for them. Flag the image as an un-annotatable edge case.

## 5. Motion Blur
**Scenario:** The hand is moving quickly, creating a blurred trail across the image.
**Action:**
- Identify the central, most dense point of the blur for each joint.
- Place the landmark in the geometric center of the motion blur, not at the leading or trailing edge.

## 6. Extreme Shadows and Low Lighting
**Scenario:** The hand is in deep shadow, making it impossible to distinguish individual fingers.
**Action:**
- Attempt to adjust monitor brightness/contrast.
- Use the overall silhouette of the hand to estimate joint locations.
- If the image is completely pitch black with no distinguishable features, flag the image and skip it.

## 7. Strange Camera Angles (Foreshortening)
**Scenario:** The camera is pointing directly down the arm, making the wrist look massive and the fingers look tiny (or vice versa).
**Action:**
- Rely on anatomical knowledge. The sequence of joints (MCP -> PIP -> DIP -> Tip) remains the same, but the distance between them might be compressed. 
- Ensure points are placed strictly on the visible contours.

## 8. Cropped Hands (Selfies)
**Scenario:** In a selfie, the hand holding the camera is heavily cropped, showing only a distorted thumb.
**Action:**
- Annotate what is visible. The thumb points are often distorted by the wide-angle lens. Follow the actual pixels, not what a "normal" thumb looks like.
