# Hand Landmark Annotation Guidelines

This document provides strict, standardized rules for annotating 2D hand landmarks. Consistent annotations are critical for training robust Computer Vision models.

## 1. Overview
Each hand must be annotated with exactly **21 landmarks**. The coordinates should accurately represent the underlying skeletal joints of the hand.

## 2. The 21-Point Skeleton
The points are numbered 0 through 20:

- **0**: Wrist (Carpometacarpal joint location)
- **1-4**: Thumb (CMC, MCP, IP, Tip)
- **5-8**: Index Finger (MCP, PIP, DIP, Tip)
- **9-12**: Middle Finger (MCP, PIP, DIP, Tip)
- **13-16**: Ring Finger (MCP, PIP, DIP, Tip)
- **17-20**: Pinky Finger (MCP, PIP, DIP, Tip)

## 3. Left Hand vs. Right Hand Rules
- **Identification:** You must assign a class label indicating whether the annotated hand is a `Left Hand` or `Right Hand`.
- **Mirrored View:** Pay attention to whether the image is mirrored (e.g., a selfie camera). Base the label on the anatomical hand (thumb position relative to the palm), not the screen position.

## 4. Key Landmark Rules

### Wrist Landmark (Point 0)
- Place the point exactly at the base of the palm, where it pivots on the forearm.
- Do not place it high up on the arm or too far up into the palm.

### Finger Joints (MCP, PIP, DIP)
- Place the point exactly at the **center of rotation** for that joint.
- Use the knuckles (when viewing the back of the hand) or the skin folds (when viewing the palm) as visual guides, but always aim for the skeletal center.

### Fingertips (Tip)
- Place the point exactly at the outermost boundary of the finger tissue.
- **Do not** include fingernails if they extend past the flesh. The point should be at the tip of the actual finger pad.

## 5. Handling Tricky Scenarios

### Occlusion (Hidden Landmarks)
- **Rule:** If a joint or fingertip is blocked by another finger or object, **estimate** its position using spatial reasoning.
- **Visibility Flag:** Set the visibility flag for occluded points to `0` (Invisible/Estimated) instead of `1` (Visible) in the JSON if the tool supports it. For our standard schema, always place the point where the joint *should* be.

### Motion Blur
- Place the point at the **center of the blur** for that specific joint. Do not trace the entire motion trail.

### Gloves
- Annotate as if the glove is the skin. Attempt to identify the joints based on the folds of the glove.
- If the glove is too loose and the actual finger location is ambiguous, flag the image for review.

### Low Light / High Exposure
- Adjust the brightness/contrast of your screen if possible.
- If structural details are completely lost (blackout or whiteout), estimate the points based on the overall silhouette of the hand.

### Multiple Hands
- Annotate **all** fully or partially visible hands in the frame.
- Do not mix points from two different hands into a single 21-point skeleton.
- Create a separate JSON object (bounding box + 21 points) for each hand.

## 6. Incorrect vs. Correct Examples

### ❌ Incorrect
- Point 0 placed on the forearm watch.
- Fingertip points placed on long acrylic nails.
- Skipping occluded fingers (e.g., only annotating 15 points because the thumb is hidden).

### ✅ Correct
- Point 0 placed at the wrist crease.
- Fingertip points placed at the edge of the skin.
- All 21 points annotated, with occluded joints estimated accurately.
