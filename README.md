# AI Hand Landmark Annotation Toolkit

![License](https://img.shields.io/badge/License-MIT-blue.svg)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Computer Vision](https://img.shields.io/badge/Computer_Vision-Hand_Pose-green)
![Data Annotation](https://img.shields.io/badge/Data_Annotation-Quality_Assurance-orange)

## 📌 Project Introduction
The **AI Hand Landmark Annotation Toolkit** is a comprehensive set of guidelines, quality assurance protocols, and validation scripts designed for Computer Vision Data Annotation Specialist roles. This repository demonstrates practical, industry-level knowledge of 2D hand landmark annotation, spatial reasoning, and training data quality control.

## 🎯 Why This Project Exists
High-quality computer vision models (like MediaPipe or OpenPose) depend heavily on the accuracy and consistency of their training data. This project showcases my ability to:
- Establish strict annotation guidelines for hand pose estimation.
- Document and handle edge cases (e.g., occlusion, motion blur, gloves).
- Design a Quality Assurance (QA) pipeline to validate bounding boxes and 21-point landmarks.
- Write Python scripts to validate, convert, and visualize datasets before model training.

## ✨ Features
- **Comprehensive Annotation Guidelines**: Rules for 21-point hand landmarks.
- **Edge Case Documentation**: Handling challenging scenarios like reflections or missing limbs.
- **QA Checklist**: A robust verification checklist for reviewers.
- **Data Utility Scripts**: JSON/CSV conversions and data validation using Python.
- **Visualizer**: A script to visually verify landmarks on sample images.

## 📁 Folder Structure
```text
AI-Hand-Landmark-Annotation/
│
├── dataset/
│   └── sample_images/       # Sample images for testing
├── annotations/
│   ├── json/                # Raw JSON annotations
│   └── csv/                 # Consolidated CSV dataset
├── documentation/           
│   ├── annotation_guidelines.md
│   ├── edge_cases.md
│   ├── qa_checklist.md
│   └── dataset_structure.md
├── scripts/                 
│   ├── visualizer.py        # Visualize landmarks on images
│   ├── validator.py         # Validate JSON schema and rules
│   ├── converter.py         # JSON to CSV (and vice versa)
│   └── generate_dummy_data.py # Create synthetic test data
├── examples/
│   └── output_visualizations/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   └── PULL_REQUEST_TEMPLATE.md
├── CONTRIBUTING.md
├── LICENSE
├── requirements.txt
└── README.md
```

## 🛠️ Technologies
- **Python**: Scripting for validation and visualization.
- **OpenCV**: Image processing and bounding box/landmark drawing.
- **JSON / CSV**: Standard data annotation formats.
- **Markdown / GitHub**: Documentation and version control.

## 🚀 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/AI-Hand-Landmark-Annotation.git
   cd AI-Hand-Landmark-Annotation
   ```
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

### 1. Generate Dummy Data (For Testing)
If you do not have sample data, you can generate synthetic images and annotations:
```bash
python scripts/generate_dummy_data.py
```

### 2. Validate JSON Annotations
Check if your JSON files have all 21 points and valid coordinates:
```bash
python scripts/validator.py --dir annotations/json/
```

### 3. Convert JSON to CSV
Consolidate individual JSON files into a single CSV for data analysis:
```bash
python scripts/converter.py --input_dir annotations/json/ --output_csv annotations/csv/hand_landmarks_dataset.csv --mode json2csv
```

### 4. Visualize Annotations
Generate an image with drawn landmarks and skeletal connections:
```bash
python scripts/visualizer.py --image dataset/sample_images/sample_hand_001.jpg --annotation annotations/json/sample_hand_001.json --output examples/output_visualizations/result.jpg
```

## 📸 Screenshots
*(Add placeholders here once real images are pushed)*
- [Sample Annotation Output](examples/output_visualizations/result.jpg)

## 🔮 Future Improvements
- Implement a lightweight web-based labeling tool.
- Add support for 3D coordinate (X, Y, Z) validation.
- Automate QA checks using GitHub Actions.

## 🧠 Learning Outcomes
Building this toolkit reinforced the importance of unambiguous documentation, strict schema validation, and spatial awareness in the AI data annotation lifecycle.

## 💼 Resume Impact
*(ATS-friendly bullet points you can copy directly into your resume)*
- **Computer Vision Data Annotation:** Authored comprehensive annotation guidelines for 21-point hand pose estimation, defining strict rules for occlusion, truncation, and edge cases.
- **Dataset Quality Assurance:** Designed and implemented a robust QA pipeline for spatial data, achieving highly consistent ground truth annotations.
- **Python Data Validation:** Developed Python scripts (OpenCV, JSON, CSV) to automate the validation of structural integrity and coordinate boundaries across large datasets.
- **Technical Documentation:** Maintained a GitHub open-source repository with Markdown documentation, PR templates, and workflow diagrams to train and guide annotation teams.

## 🌐 LinkedIn Description
**AI Hand Landmark Annotation Toolkit | Computer Vision Data Annotation**
Just wrapped up a comprehensive portfolio project focused on the foundational layer of AI: High-Quality Training Data. 🚀
I built a complete toolkit for hand pose estimation datasets, featuring:
✅ 21-point hand landmark annotation guidelines.
✅ Edge-case documentation for challenging spatial reasoning tasks (occlusions, blurs).
✅ Python scripts for dataset validation and visualization using OpenCV.
✅ QA checklists for high-accuracy ground truth generation.
Check out the repository to see how I tackle dataset quality control from the ground up!

## 🏷️ Repository Topics
`image-annotation` `computer-vision` `hand-pose-estimation` `data-annotation` `quality-assurance` `dataset-validation` `machine-learning-dataset` `ground-truth` `spatial-reasoning` `ai-training-data`
