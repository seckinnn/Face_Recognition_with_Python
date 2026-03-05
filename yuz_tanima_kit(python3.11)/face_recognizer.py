import face_recognition
import os
import cv2


class FaceRecognizer:

    def __init__(self, dataset_path="dataset"):
        self.known_encodings = []
        self.known_names = []

        self.load_dataset(dataset_path)

    def load_dataset(self, path):

        for file in os.listdir(path):

            image_path = os.path.join(path, file)

            image = face_recognition.load_image_file(image_path) # istediğiniz resmin pathini koyabilirsiniz. örnek olarak 2 fotoğraf ekledim.

            encodings = face_recognition.face_encodings(image)

            if len(encodings) > 0:
                self.known_encodings.append(encodings[0])
                name = os.path.splitext(file)[0]
                self.known_names.append(name)

    def recognize(self, frame):

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        locations = face_recognition.face_locations(rgb)

        encodings = face_recognition.face_encodings(rgb, locations)

        names = []

        for encoding in encodings:

            matches = face_recognition.compare_faces(
                self.known_encodings,
                encoding
            )

            name = "Bilinmiyor"

            if True in matches:
                index = matches.index(True)
                name = self.known_names[index]

            names.append(name)

        return locations, names