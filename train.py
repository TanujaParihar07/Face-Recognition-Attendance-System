import cv2
import os
import numpy as np

DATASET = "dataset"
MODEL_DIR = "model"

os.makedirs(MODEL_DIR, exist_ok=True)

recognizer = cv2.face.LBPHFaceRecognizer_create()

face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

faces = []
labels = []

label_map = {}
current_id = 0


def get_images_and_labels(path):

    global current_id

    for person_name in os.listdir(path):

        person_folder = os.path.join(path, person_name)

        if not os.path.isdir(person_folder):
            continue

        label = current_id
        label_map[label] = person_name
        current_id += 1

        for image_name in os.listdir(person_folder):

            image_path = os.path.join(person_folder, image_name)

            image = cv2.imread(image_path)

            if image is None:
                continue

            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

            detected_faces = face_detector.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5
            )

            for (x, y, w, h) in detected_faces:

                face = gray[y:y+h, x:x+w]

                faces.append(face)

                labels.append(label)


# Collect Faces
get_images_and_labels(DATASET)

print(f"Total Faces Collected : {len(faces)}")

if len(faces) == 0:
    print("❌ No faces found in dataset.")
    exit()

# Train Model
recognizer.train(
    faces,
    np.array(labels)
)

# Save Model
recognizer.save(
    os.path.join(
        MODEL_DIR,
        "trainer.yml"
    )
)

# Save Labels
np.save(
    os.path.join(
        MODEL_DIR,
        "labels.npy"
    ),
    label_map
)

print("✅ Model Trained Successfully!")
print("📁 trainer.yml saved inside model folder.")