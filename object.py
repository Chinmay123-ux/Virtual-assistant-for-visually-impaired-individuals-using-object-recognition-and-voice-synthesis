import cv2
import pyttsx3
import time
import threading
from ultralytics import YOLO

# Initialize speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 150)

# Threaded function to speak asynchronously
def speak_async(message):
    threading.Thread(target=lambda: (engine.say(message), engine.runAndWait())).start()

# Load YOLO model
model = YOLO("yolov8n.pt")

# Open camera
camera = cv2.VideoCapture(0)
camera.set(3, 1280)
camera.set(4, 720)

# Track when each object was last spoken
spoken_objects = {}
SPEAK_INTERVAL = 5  # seconds

while True:
    ret, frame = camera.read()
    if not ret:
        print("Failed to grab frame. Exiting...")
        break

    results = model(frame)

    for result in results[0].boxes.data:
        x1, y1, x2, y2, conf, class_id = result[:6].tolist()
        label_name = model.names[int(class_id)]
        label = f"{label_name} {conf:.2f}"

        # Draw bounding box
        cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 2)
        cv2.putText(frame, label, (int(x1), int(y1) - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        # Estimate distance
        box_height = y2 - y1
        distance = round((5000 / box_height), 2)

        # Speak periodically
        now = time.time()
        if (label_name not in spoken_objects) or (now - spoken_objects[label_name] > SPEAK_INTERVAL):
            message = f"{label_name} detected. Distance approximately {distance} centimeters."
            print(message)
            speak_async(message)
            spoken_objects[label_name] = now

    cv2.imshow("Object Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()
