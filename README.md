# Virtual-assistant-for-visually-impaired-individuals-using-object-recognition-and-voice-synthesis
🤖 Real-Time Object Detection and Distance Estimation with Voice Output
This Python script utilizes the YOLOv8 model for real-time object detection and integrates OpenCV to access the camera feed and draw bounding boxes. It also incorporates pyttsx3 for voice output, announcing the detected objects and their estimated distance from the camera. The voice alerts for each unique object are throttled to every 5 seconds to prevent excessive repetition.

🌟 Features
Real-Time Object Detection: Uses the yolov8n.pt pre-trained model for fast and accurate detection.
Bounding Boxes: Draws green bounding boxes and labels (object name and confidence score) around detected objects.
Distance Estimation: Provides a basic approximation of the object's distance (in centimeters) based on the bounding box height (requires calibration for accurate results).
Voice Alerts: Announces the detected object and its estimated distance using the pyttsx3 text-to-speech engine.
Asynchronous Speech: Uses threading to ensure voice output doesn't freeze the video stream.
Speech Throttling: Limits voice announcements for the same object to once every 5 seconds.

⚙️ Prerequisites
You need Python 3.x installed on your system.

🛠️ Installation
Clone the repository (if applicable) or save the code as object.py:

Bash
# If using a repository
git clone <repository_url>
cd <repository_folder>
Install the required Python packages:

Bash
pip install opencv-python ultralytics pyttsx3
Note: pyttsx3 may require additional system dependencies depending on your OS (e.g., libespeak-dev on Debian/Ubuntu).
Ensure the YOLOv8 model is accessible:
The script automatically attempts to download the yolov8n.pt model if it's not present.

▶️ How to Run
Execute the Python script:
Bash
python object.py
View the output:

A window titled "Object Detection" will open, displaying the live camera feed with bounding boxes.
The console will print the voice messages being spoken.
Your system's speaker will announce the detected objects and their estimated distance.
Stop the script:
Press the 'q' key while the "Object Detection" window is active.

📝 Important Notes on Distance Estimation
The distance estimation formula used in the script is a simple, uncallibrated approximation:$$\text{Distance (cm)} \approx \frac{5000}{\text{Box Height (pixels)}}$$
The constant 5000 is an arbitrary placeholder (focal length * real_height / measured_height).
For accurate distance measurements, you must:
Determine the focal length in pixels ($F$) of your specific camera setup.
Use the known real height ($H$) of the object being tracked.
Calculate the distance using the formula: $D = (F \cdot H) / h$, where $h$ is the measured box height in pixels.
