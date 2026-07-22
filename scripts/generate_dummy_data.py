import cv2
import numpy as np
import json
import os

def create_dummy_hand_image(output_path):
    # Create a dark gray background image
    img = np.ones((1080, 1920, 3), dtype=np.uint8) * 50
    
    # Draw a stylized hand silhouette just to make the image non-empty
    cv2.circle(img, (960, 540), 200, (100, 100, 100), -1) # Palm
    cv2.line(img, (960, 340), (960, 150), (100, 100, 100), 60) # Middle finger
    cv2.line(img, (820, 380), (750, 200), (100, 100, 100), 50) # Index finger
    cv2.line(img, (1100, 380), (1170, 250), (100, 100, 100), 50) # Ring finger
    cv2.line(img, (1200, 500), (1350, 450), (100, 100, 100), 40) # Pinky finger
    cv2.line(img, (760, 580), (600, 600), (100, 100, 100), 55) # Thumb
    cv2.line(img, (960, 740), (960, 1080), (100, 100, 100), 120) # Wrist/Arm
    
    cv2.imwrite(output_path, img)
    print(f"[INFO] Created dummy image: {output_path}")

def create_dummy_annotation(output_path, image_filename):
    # Standard 21 points for the dummy hand drawn above
    landmarks = [
        {"id": 0, "x": 960, "y": 740, "visibility": 1},   # Wrist
        {"id": 1, "x": 800, "y": 620, "visibility": 1},   # Thumb CMC
        {"id": 2, "x": 700, "y": 610, "visibility": 1},   # Thumb MCP
        {"id": 3, "x": 640, "y": 605, "visibility": 1},   # Thumb IP
        {"id": 4, "x": 600, "y": 600, "visibility": 1},   # Thumb Tip
        {"id": 5, "x": 820, "y": 380, "visibility": 1},   # Index MCP
        {"id": 6, "x": 790, "y": 310, "visibility": 1},   # Index PIP
        {"id": 7, "x": 770, "y": 250, "visibility": 1},   # Index DIP
        {"id": 8, "x": 750, "y": 200, "visibility": 1},   # Index Tip
        {"id": 9, "x": 960, "y": 340, "visibility": 1},   # Middle MCP
        {"id": 10, "x": 960, "y": 270, "visibility": 1},  # Middle PIP
        {"id": 11, "x": 960, "y": 210, "visibility": 1},  # Middle DIP
        {"id": 12, "x": 960, "y": 150, "visibility": 1},  # Middle Tip
        {"id": 13, "x": 1100, "y": 380, "visibility": 1}, # Ring MCP
        {"id": 14, "x": 1130, "y": 330, "visibility": 1}, # Ring PIP
        {"id": 15, "x": 1150, "y": 290, "visibility": 1}, # Ring DIP
        {"id": 16, "x": 1170, "y": 250, "visibility": 1}, # Ring Tip
        {"id": 17, "x": 1200, "y": 500, "visibility": 1}, # Pinky MCP
        {"id": 18, "x": 1260, "y": 480, "visibility": 1}, # Pinky PIP
        {"id": 19, "x": 1310, "y": 460, "visibility": 1}, # Pinky DIP
        {"id": 20, "x": 1350, "y": 450, "visibility": 1}  # Pinky Tip
    ]
    
    data = {
        "image_filename": image_filename,
        "image_width": 1920,
        "image_height": 1080,
        "hands": [
            {
                "hand_id": 1,
                "label": "Right",
                "bbox": [550, 100, 850, 980],
                "landmarks": landmarks
            }
        ]
    }
    
    with open(output_path, 'w') as f:
        json.dump(data, f, indent=4)
    print(f"[INFO] Created dummy annotation: {output_path}")

if __name__ == "__main__":
    # Define paths
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    image_dir = os.path.join(base_dir, 'dataset', 'sample_images')
    json_dir = os.path.join(base_dir, 'annotations', 'json')
    
    os.makedirs(image_dir, exist_ok=True)
    os.makedirs(json_dir, exist_ok=True)
    
    image_filename = "sample_hand_001.jpg"
    json_filename = "sample_hand_001.json"
    
    create_dummy_hand_image(os.path.join(image_dir, image_filename))
    create_dummy_annotation(os.path.join(json_dir, json_filename), image_filename)
    print("[SUCCESS] Dummy data generation complete. You can now test the visualizer and validator scripts.")
