# Dataset Structure and Naming Conventions

To ensure smooth data processing and maintain traceability throughout the annotation lifecycle, all dataset assets must adhere to the following structures and conventions.

## 1. Directory Structure

The `dataset/` directory contains the raw and annotated data:
```text
dataset/
│
├── sample_images/       # Raw JPEG/PNG images
├── annotations/
│   ├── json/            # Individual JSON file per image
│   └── csv/             # Consolidated datasets
```

## 2. File Naming Conventions

### Images
Images must follow a strict, sequential naming pattern.
- **Format:** `prefix_batchID_imageID.extension`
- **Example:** `sample_hand_001.jpg`, `sample_hand_002.jpg`
- No spaces, no special characters (except underscores).

### JSON Annotations
The JSON annotation file **MUST** have the exact same base name as the image it corresponds to.
- **Format:** `prefix_batchID_imageID.json`
- **Example:** `sample_hand_001.json` corresponds to `sample_hand_001.jpg`.

## 3. JSON Schema Definition

Each JSON file contains a list of annotated hands for that specific image. 

```json
{
  "image_filename": "sample_hand_001.jpg",
  "image_width": 1920,
  "image_height": 1080,
  "hands": [
    {
      "hand_id": 1,
      "label": "Right",
      "bbox": [x_min, y_min, width, height],
      "landmarks": [
        {"id": 0, "x": 500, "y": 800, "visibility": 1},
        {"id": 1, "x": 480, "y": 750, "visibility": 1},
        // ... points 2 through 20 ...
      ]
    }
  ]
}
```
- **x, y:** Pixel coordinates.
- **visibility:** `1` (Visible) or `0` (Occluded/Estimated).
- **label:** `"Left"` or `"Right"`.

## 4. CSV Schema Definition

For tabular data analysis and certain machine learning pipelines, JSON files are converted into a consolidated CSV.

**Columns:**
`image_filename`, `hand_id`, `label`, `bbox_x`, `bbox_y`, `bbox_w`, `bbox_h`, `pt0_x`, `pt0_y`, `pt0_v`, ..., `pt20_x`, `pt20_y`, `pt20_v`

## 5. Workflow

1. **Upload:** Images are placed into `sample_images/`.
2. **Annotate:** Annotators use a labeling tool (e.g., CVAT, LabelStudio) to draw landmarks.
3. **Export:** Data is exported as individual JSON files into `annotations/json/`.
4. **Validate:** `python scripts/validator.py` is run to check for schema errors.
5. **Convert:** `python scripts/converter.py` is run to generate the final CSV.
