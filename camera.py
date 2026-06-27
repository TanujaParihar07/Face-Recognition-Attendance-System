import cv2
import os
import csv
from datetime import datetime
import numpy as np

# ==========================
# Load Trained Model
# ==========================

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("model/trainer.yml")

label_map = np.load(
    "model/labels.npy",
    allow_pickle=True
).item()

# ==========================
# Face Detector
# ==========================

face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# ==========================
# Webcam
# ==========================

camera = cv2.VideoCapture(0)

# ==========================
# Attendance File
# ==========================

ATTENDANCE_FILE = "attendance.csv"

if not os.path.exists(ATTENDANCE_FILE):

    with open(
        ATTENDANCE_FILE,
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Name",
            "Date",
            "Time"
        ])

# ==========================
# Memory
# ==========================

marked_attendance = set()


def mark_attendance(name):

    if name in marked_attendance:
        return

    marked_attendance.add(name)

    now = datetime.now()

    date = now.strftime("%d-%m-%Y")

    time = now.strftime("%H:%M:%S")

    with open(
        ATTENDANCE_FILE,
        "a",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            name,
            date,
            time
        ])
 # ==========================
# Live Recognition
# ==========================

def generate_frames():

    while True:

        success, frame = camera.read()

        if not success:
            break

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        faces = face_detector.detectMultiScale(
            gray,
            scaleFactor=1.2,
            minNeighbors=5,
            minSize=(80, 80)
        )

        for (x, y, w, h) in faces:

            face = gray[y:y+h, x:x+w]

            label, confidence = recognizer.predict(face)

            name = "Unknown"

            color = (0, 0, 255)

            confidence_text = ""

            # Lower confidence value = Better match
            if confidence < 70:

                name = label_map[label]

                color = (0, 255, 0)

                confidence_percent = round(
                    100 - confidence,
                    1
                )

                confidence_text = f"{confidence_percent}%"

                mark_attendance(name)

            else:

                confidence_text = "Unknown"

            # Draw Rectangle

            cv2.rectangle(
                frame,
                (x, y),
                (x+w, y+h),
                color,
                2
            )

            # Display Name

            cv2.putText(
                frame,
                f"{name}",
                (x, y-35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                color,
                2
            )

            # Display Confidence

            cv2.putText(
                frame,
                confidence_text,
                (x, y-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                color,
                2
            )
        # Encode frame for Flask streaming
        ret, buffer = cv2.imencode(".jpg", frame)

        if not ret:
            continue

        frame = buffer.tobytes()

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n' +
            frame +
            b'\r\n'
        )


def release_camera():
    camera.release()       