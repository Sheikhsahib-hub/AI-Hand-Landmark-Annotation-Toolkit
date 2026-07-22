import json
import os
import argparse

def validate_json(json_path):
    errors = []
    try:
        with open(json_path, 'r') as f:
            data = json.load(f)
    except Exception as e:
        return [f"Failed to parse JSON: {str(e)}"]
        
    filename = data.get('image_filename')
    if not filename:
        errors.append("Missing 'image_filename'.")
        
    hands = data.get('hands', [])
    for idx, hand in enumerate(hands):
        label = hand.get('label')
        if label not in ['Left', 'Right']:
            errors.append(f"Hand {idx}: Invalid or missing label. Must be 'Left' or 'Right'.")
            
        bbox = hand.get('bbox')
        if not bbox or len(bbox) != 4:
            errors.append(f"Hand {idx}: Invalid bounding box. Must have 4 values [x, y, w, h].")
            
        landmarks = hand.get('landmarks', [])
        if len(landmarks) != 21:
            errors.append(f"Hand {idx}: Must contain exactly 21 landmarks. Found {len(landmarks)}.")
            
        point_ids = set()
        for lm in landmarks:
            lm_id = lm.get('id')
            if lm_id is None or lm_id < 0 or lm_id > 20:
                errors.append(f"Hand {idx}: Invalid landmark ID '{lm_id}'. Must be 0-20.")
            point_ids.add(lm_id)
            
            if 'x' not in lm or 'y' not in lm:
                errors.append(f"Hand {idx}, Point {lm_id}: Missing x or y coordinates.")
            
            vis = lm.get('visibility')
            if vis not in [0, 1]:
                errors.append(f"Hand {idx}, Point {lm_id}: Visibility must be 0 or 1.")
                
        if len(point_ids) != 21 and len(landmarks) == 21:
             errors.append(f"Hand {idx}: Duplicate landmark IDs found.")

    return errors

def main(directory):
    total_files = 0
    files_with_errors = 0
    
    for filename in os.listdir(directory):
        if filename.endswith(".json"):
            total_files += 1
            path = os.path.join(directory, filename)
            errors = validate_json(path)
            
            if errors:
                files_with_errors += 1
                print(f"[FAIL] {filename}")
                for err in errors:
                    print(f"  -> {err}")
            else:
                print(f"[PASS] {filename}")
                
    print("-" * 30)
    print(f"Total files checked: {total_files}")
    print(f"Files with errors: {files_with_errors}")
    
    if files_with_errors > 0:
        exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Validate JSON annotation schemas.")
    parser.add_argument("--dir", required=True, help="Directory containing JSON files to validate")
    
    args = parser.parse_args()
    main(args.dir)
