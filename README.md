# 👤 Face Recognition Attendance System

A Flask-based Face Recognition Attendance System developed using **Python**, **OpenCV**, and **LBPH Face Recognizer**. The system detects and recognizes faces through a webcam and automatically records attendance in a CSV file.

---

## 🚀 Features

- 🎥 Real-Time Face Detection
- 👤 Face Recognition using LBPH Algorithm
- 📝 Automatic Attendance Recording
- 📋 Attendance History Dashboard
- 📥 Download Attendance CSV
- 📅 Live Date & Time
- 💻 Responsive Web Interface
- 🔒 Offline Face Recognition

---

## 🛠️ Technologies Used

- Python
- Flask
- OpenCV
- NumPy
- HTML5
- CSS3
- JavaScript

---

## 📂 Dataset

The dataset is **not included** in this repository for privacy reasons.

To use this project:

1. Create a folder named `dataset`.
2. Inside it, create a folder with the person's name.
3. Add **10–15 clear images** of that person.
4. Train the model:

```bash
python train.py
```

5. Run the application:

```bash
python app.py
```

---

## 📁 Project Structure

```text
Face Recognition Attendance System/
│
├── app.py
├── camera.py
├── train.py
├── attendance.csv
├── requirements.txt
├── README.md
├── .gitignore
│
├── dataset/
│   └── Person_Name/
│       ├── img1.jpg
│       ├── img2.jpg
│       └── ...
│
├── model/
│   ├── trainer.yml
│   └── labels.npy
│
├── templates/
│   ├── index.html
│   └── attendance.html
│
└── static/
    └── style.css
```

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Face-Recognition-Attendance-System.git
```

Move into the project folder:

```bash
cd Face-Recognition-Attendance-System
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Train the model:

```bash
python train.py
```

Run the application:

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

---

## ✨ Future Enhancements

- Multiple User Registration
- Face Registration through Webcam
- Database Integration
- Email Notifications
- Cloud Deployment
- User Authentication

---

## 👩‍💻 Author

**Tanuja Parihar**

