
from ultralytics import YOLO
import cv2


class YOLODetector:

    def __init__(self):
        print("Loading YOLO model...")

        self.model = YOLO("yolo26n.pt")

        # General object categories that may appear
        # in supermarket images
        self.product_classes = [
            "bottle",
            "cup",
            "bowl",
            "banana",
            "apple",
            "sandwich",
            "orange",
            "broccoli",
            "carrot",
            "hot dog",
            "pizza",
            "donut",
            "cake",
            "wine glass"
        ]

        print("YOLO ready!")

    def detect(self, frame):

        results = self.model.predict(
            source=frame,
            conf=0.25,
            imgsz=640,
            verbose=False
        )

        result = results[0]
        detected_frame = result.plot()

        counts = {}

        if result.boxes is not None:

            for box in result.boxes:

                class_id = int(box.cls[0])
                class_name = result.names[class_id]

                if class_name in self.product_classes:

                    counts[class_name] = (
                        counts.get(class_name, 0) + 1
                    )

        # Display product counts
        y_position = 35

        cv2.putText(
            detected_frame,
            "PRODUCT COUNTS",
            (15, y_position),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

        for name, count in counts.items():

            y_position += 30

            cv2.putText(
                detected_frame,
                f"{name}: {count}",
                (15, y_position),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

        return detected_frame
