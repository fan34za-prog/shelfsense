
import cv2
from yolo_detection import YOLODetector


# Initialize YOLO
detector = YOLODetector()

# Connect to DroidCam
cap = cv2.VideoCapture(2)

if not cap.isOpened():
    print("ERROR: Camera not found!")
    exit()

print("Camera connected!")
print("AI Vision System is running!")
print("Press Q to exit.")

while True:

    ret, frame = cap.read()

    if not ret:
        print("Failed to receive frame!")
        break

    # Send camera frame to YOLO
    detected_frame = detector.detect(frame)

    # Display AI detection
    cv2.imshow("AI Vision System", detected_frame)

    # Exit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

print("System stopped.")
