import json
import csv
import os
import argparse

def json_to_csv(input_dir, output_csv):
    """Converts a directory of JSON annotations into a single CSV file."""
    headers = [
        "image_filename", "image_width", "image_height", 
        "hand_id", "label", "bbox_x", "bbox_y", "bbox_w", "bbox_h"
    ]
    
    # Add headers for 21 points (x, y, visibility)
    for i in range(21):
        headers.extend([f"pt{i}_x", f"pt{i}_y", f"pt{i}_v"])
        
    os.makedirs(os.path.dirname(output_csv), exist_ok=True)
    
    with open(output_csv, 'w', newline='') as f_out:
        writer = csv.writer(f_out)
        writer.writerow(headers)
        
        for filename in os.listdir(input_dir):
            if not filename.endswith('.json'):
                continue
                
            path = os.path.join(input_dir, filename)
            try:
                with open(path, 'r') as f_in:
                    data = json.load(f_in)
                    
                img_name = data.get("image_filename", "")
                img_w = data.get("image_width", 0)
                img_h = data.get("image_height", 0)
                
                for hand in data.get("hands", []):
                    h_id = hand.get("hand_id", "")
                    label = hand.get("label", "")
                    bbox = hand.get("bbox", [0,0,0,0])
                    
                    row = [
                        img_name, img_w, img_h, h_id, label,
                        bbox[0], bbox[1], bbox[2], bbox[3]
                    ]
                    
                    # Ensure points are ordered by id
                    landmarks = sorted(hand.get("landmarks", []), key=lambda x: x["id"])
                    
                    for lm in landmarks:
                        row.extend([lm.get("x", 0), lm.get("y", 0), lm.get("visibility", 0)])
                        
                    writer.writerow(row)
            except Exception as e:
                print(f"[ERROR] Failed to process {filename}: {str(e)}")
                
    print(f"[SUCCESS] Converted JSONs to CSV at {output_csv}")

def main():
    parser = argparse.ArgumentParser(description="Convert between JSON and CSV annotation formats.")
    parser.add_argument("--input_dir", required=True, help="Input directory containing JSON files")
    parser.add_argument("--output_csv", required=True, help="Output path for the CSV file")
    parser.add_argument("--mode", choices=["json2csv"], default="json2csv", help="Conversion mode")
    
    args = parser.parse_args()
    
    if args.mode == "json2csv":
        json_to_csv(args.input_dir, args.output_csv)

if __name__ == "__main__":
    main()
