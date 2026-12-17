from ultralytics import YOLO
import numpy as np
import imutils
import cv2
import os
import sys
import argparse

# Import parameters
from config.parameters import WIDTH, start_status, shoplifting_status, not_shoplifting_status
from config.parameters import cls0_rect_color, cls1_rect_color, conf_color, status_color
from config.parameters import quit_key, frame_name


def main():
    # Parse command line arguments
    parser = argparse.ArgumentParser(description='Shoplifting Detection using YOLOv8')
    parser.add_argument('--input', '-i', type=str, 
                       default=os.path.join("res", "inout1.mp4"),
                       help='Input video file path')
    parser.add_argument('--output', '-o', type=str, default="",
                       help='Output video file path (optional)')
    parser.add_argument('--model', '-m', type=str,
                       default=os.path.join("configs", "shoplifting_wights.pt"),
                       help='Path to YOLOv8 model weights')
    
    args = parser.parse_args()
    
    input_path = args.input
    output_path = args.output
    model_path = args.model
    
    # Validate input file exists
    if not os.path.exists(input_path):
        print(f"Error: Input file not found: {input_path}")
        sys.exit(1)
    
    # Validate model file exists
    if not os.path.exists(model_path):
        print(f"Error: Model file not found: {model_path}")
        sys.exit(1)
    
    print(f"Loading model from: {model_path}")
    try:
        mymodel = YOLO(model_path)
        print("Model loaded successfully!")
    except Exception as e:
        print(f"Error loading model: {e}")
        sys.exit(1)
    
    print(f"Opening video: {input_path}")
    cap = cv2.VideoCapture(input_path)
    
    if not cap.isOpened():
        print(f"Error: Could not open video file: {input_path}")
        sys.exit(1)
    
    writer = None
    frame_count = 0

    while True:
        ret, frame = cap.read()

        if not ret:
            print("End of video reached.")
            break
        
        frame_count += 1
        frame = imutils.resize(frame, width=WIDTH)
        
        # Run prediction
        result = mymodel.predict(frame, verbose=False)
        cc_data = np.array(result[0].boxes.data)

        status = start_status
        
        if len(cc_data) != 0:
            xywh = np.array(result[0].boxes.xywh).astype("int32")
            xyxy = np.array(result[0].boxes.xyxy).astype("int32")
            
            for (x1, y1, _, _), (_, _, w, h), (_, _, _, _, conf, clas) in zip(xyxy, xywh, cc_data):
                if clas == 1:  # Shoplifting detected
                    cv2.rectangle(frame, (x1, y1), (x1+w, y1+h), cls1_rect_color, 2)
                    half_w = w / 2
                    x = int(half_w + x1)
                    cv2.circle(frame, (x, y1), 6, (0, 0, 255), 8)
                    
                    text = "{}%".format(np.round(conf*100, 2))
                    cv2.putText(frame, text, (x1+10, y1-10), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, conf_color, 2)
                    status = shoplifting_status
                    
                elif clas == 0 and conf > 0.8:  # Not shoplifting
                    cv2.rectangle(frame, (x1, y1), (x1+w, y1+h), cls0_rect_color, 1)
                    text = "{}%".format(np.round(conf*100, 2))
                    cv2.putText(frame, text, (x1+10, y1-10), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, conf_color, 2)
                    status = not_shoplifting_status
        
        cv2.putText(frame, status, (10, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.7, status_color, 2)
        
        # Display frame
        cv2.imshow(frame_name, frame)
        
        # Initialize video writer if output path is specified
        if output_path != "" and writer is None:
            fourcc = cv2.VideoWriter_fourcc(*"MJPG")
            fps = int(cap.get(cv2.CAP_PROP_FPS)) or 25
            writer = cv2.VideoWriter(output_path, fourcc, fps, 
                                    (frame.shape[1], frame.shape[0]), True)
            print(f"Writing output to: {output_path}")
        
        # Write frame to output video
        if writer is not None:
            writer.write(frame)
        
        # Check for quit key
        if cv2.waitKey(1) & 0xFF == ord(quit_key):
            print("User interrupted playback.")
            break
    
    # Cleanup
    cap.release()
    if writer is not None:
        writer.release()
        print(f"Output video saved to: {output_path}")
    cv2.destroyAllWindows()
    print(f"Processed {frame_count} frames.")


if __name__ == "__main__":
    main()
