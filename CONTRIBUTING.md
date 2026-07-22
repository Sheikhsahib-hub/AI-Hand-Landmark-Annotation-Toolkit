# Contributing to the AI Hand Landmark Annotation Toolkit

First off, thank you for considering contributing to this toolkit! High-quality datasets are the backbone of modern AI, and your contributions help establish better standards for the community.

## 1. Where do I start?

If you are a Computer Vision Engineer, Data Annotation Specialist, or Researcher:
- **Found a bug?** Use the Bug Report issue template.
- **Have an edge case to add?** Use the Feature Request issue template to suggest a new section in `edge_cases.md`.
- **Want to improve a Python script?** Feel free to fork the repository and submit a Pull Request.

## 2. Pull Request Process

1. **Fork the repo** and create your branch from `main`.
2. **Write clean code** or clear documentation.
3. If you've modified the Python scripts, ensure you run the validator against the sample dataset to verify nothing broke:
   ```bash
   python scripts/validator.py --dir annotations/json/
   ```
4. **Update documentation** if you are changing how a script works or adding a new annotation rule.
5. **Issue a Pull Request** using the provided `.github/PULL_REQUEST_TEMPLATE.md`.

## 3. Annotation Rule Changes

Changing the `annotation_guidelines.md` or `edge_cases.md` is a significant change, as it impacts how ground truth data is generated. 
If you propose a rule change (e.g., how to handle a specific type of occlusion):
- Provide visual examples (images).
- Explain *why* this improves model training.
- Get at least one approval from a maintainer.

## 4. Code of Conduct

Be respectful. This project is meant to be beginner-friendly and educational for people entering the AI data annotation space. Constructive feedback is welcome; gatekeeping is not.
