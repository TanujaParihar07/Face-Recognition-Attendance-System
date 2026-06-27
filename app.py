from flask import Flask, render_template, Response, send_file
from camera import generate_frames
import csv
import os
import numpy as np
from datetime import datetime

app = Flask(__name__)


# ==========================
# Home Page
# ==========================
@app.route("/")
def home():

    # Registered Faces
    registered_faces = 0

    if os.path.exists("model/labels.npy"):
        labels = np.load(
            "model/labels.npy",
            allow_pickle=True
        ).item()

        registered_faces = len(labels)

    # Today's Attendance
    attendance_today = 0
    today = datetime.now().strftime("%d-%m-%Y")

    if os.path.exists("attendance.csv"):

        with open("attendance.csv", "r", newline="") as file:

            reader = csv.reader(file)

            next(reader, None)

            for row in reader:

                if len(row) >= 2 and row[1] == today:

                    attendance_today += 1

    return render_template(
        "index.html",
        registered_faces=registered_faces,
        attendance_today=attendance_today
    )


# ==========================
# Live Camera Feed
# ==========================
@app.route("/video")
def video():

    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


# ==========================
# Attendance History
# ==========================
@app.route("/attendance")
def attendance():

    records = []

    if os.path.exists("attendance.csv"):

        with open("attendance.csv", "r", newline="") as file:

            reader = csv.reader(file)

            next(reader, None)

            for row in reader:

                records.append(row)

    return render_template(
        "attendance.html",
        records=records
    )


# ==========================
# Download Attendance CSV
# ==========================
@app.route("/download")
def download():

    return send_file(
        "attendance.csv",
        as_attachment=True,
        download_name="attendance.csv"
    )


# ==========================
# Run Application
# ==========================
if __name__ == "__main__":

    app.run(
        debug=True
    )