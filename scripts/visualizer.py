import cv2
import json
import argparse
import os

# Define the skeletal connections for a 21-point hand model
HAND_CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),         # Thumb
    (0, 5), (5, 6), (6, 7), (7, 8),         # Index finger
    (5, 9), (9, 10), (10, 11), (11, 12),    # Middle finger
    (9, 13), (13, 14), (14, 15), (15, 16),  # Ring finger
    (13, 17), (17, 18), (18, 19), (19, 20), # Pinky finger
    (0, 17)                                 # Palm closing
]

def visualize_landmarks(image_path, json_path, output_path):
    if not os.path.exists(image_path):
        print(f"[ERROR] Image not found: {image_path}")
        return
    if not os.path.exists(json_path):
        print(f"[ERROR] JSON not found: {json_path}")
        return

    img = cv2.imread(image_path)
    
    with open(json_path, 'r') as f:
        data = json.load(f)
        
    for hand in data.get('hands', []):
        label = hand.get('label', 'Unknown')
        bbox = hand.get('bbox', [])
        
        # Draw bounding box
        if len(bbox) == 4:
            x_min, y_min, w, h = [int(v) for v in bbox]
            cv2.rectangle(img, (x_min, y_min), (x_min + w, y_min + h), (0, 255, 0), 2)
            cv2.putText(img, label, (x_min, y_min - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
            
        landmarks = hand.get('landmarks', [])
        points = {}
        for lm in landmarks:
            idx = lm['id']
            x = int(lm['x'])
            y = int(lm['y'])
            v = lm['visibility']
            points[idx] = (x, y)
            
            # Draw point (Red if invisible/estimated, Blue if visible)
            color = (255, 0, 0) if v == 1 else (0, 0, 255)
            cv2.circle(img, (x, y), 5, color, -1)
            # Add point ID text
            cv2.putText(img, str(idx), (x + 5, y + 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

        # Draw skeleton lines
        for connection in HAND_CONNECTIONS:
            pt1, pt2 = connection
            if pt1 in points and pt2 in points:
                cv2.line(img, points[pt1], points[pt2], (0, 255, 255), 2)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    cv2.imwrite(output_path, img)
    print(f"[SUCCESS] Visualization saved to {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Visualize hand landmarks on an image.")
    parser.add_argument("--image", required=True, help="Path to input image")
    parser.add_argument("--annotation", required=True, help="Path to JSON annotation file")
    parser.add_argument("--output", required=True, help="Path to save output visualization")
    
    args = parser.parse_args()
    visualize_landmarks(args.image, args.annotation, args.output)
