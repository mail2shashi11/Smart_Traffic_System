import cv2
from ultralytics import YOLO

# Load the standard YOLOv8 model (automatically downloads the small version)
model = YOLO('yolov8n.pt') 

# Dictionary to map YOLO classes to vehicle types
# YOLOv8 classes: 2: car, 3: motorcycle, 5: bus, 7: truck
vehicle_classes = [2, 3, 5, 7]

def process_lane_video(video_path):
    cap = cv2.VideoCapture(video_path)
    vehicle_count = 0
    ambulance_detected = False

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        
        # Run YOLOv8 detection on the frame
        results = model(frame)
        
        # Parse through the detections
        for result in results:
            for box in result.boxes:
                class_id = int(box.cls[0])
                
                # Check if the detected object is a vehicle
                if class_id in vehicle_classes:
                    vehicle_count += 1
                    
                    # Draw a bounding box around the vehicle
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                    cv2.putText(frame, f'Vehicle', (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        # Show the video feed (For testing purposes)
        cv2.imshow("Lane 1 Feed", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
            
    cap.release()
    cv2.destroyAllWindows()
    return vehicle_count, ambulance_detected

# Test the function by replacing this with a path to a sample traffic video on your PC
process_lane_video(r"C:\Users\Shash\Downloads\vid1.mp4")