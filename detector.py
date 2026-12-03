import os
import urllib.request
import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from scipy.spatial import distance
import config

class YorgunlukTespitEdici:
    def __init__(self):
        self._modeli_hazirla()
        base_options = python.BaseOptions(model_asset_path=config.MODEL_PATH)
        options = vision.FaceLandmarkerOptions(
            base_options=base_options,
            num_faces=1
        )
        self.detector = vision.FaceLandmarker.create_from_options(options)

    def _modeli_hazirla(self):
        if not os.path.exists(config.MODEL_PATH):
            print("Yüz modeli indiriliyor...")
            urllib.request.urlretrieve(config.MODEL_URL, config.MODEL_PATH)

    @staticmethod
    def _ear_hesapla(goz_noktalari):
        dikey_1 = distance.euclidean(goz_noktalari[1], goz_noktalari[5])
        dikey_2 = distance.euclidean(goz_noktalari[2], goz_noktalari[4])
        yatay = distance.euclidean(goz_noktalari[0], goz_noktalari[3])
        return (dikey_1 + dikey_2) / (2.0 * yatay)

    def analiz_et(self, frame):
        h, w, _ = frame.shape
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
        sonuc = self.detector.detect(mp_image)

        if not sonuc.face_landmarks:
            return None, [], []

        yuz = sonuc.face_landmarks[0]
        sol_koordinatlar = [(int(yuz[i].x * w), int(yuz[i].y * h)) for i in config.SOL_GOZ]
        sag_koordinatlar = [(int(yuz[i].x * w), int(yuz[i].y * h)) for i in config.SAG_GOZ]

        sol_ear = self._ear_hesapla(sol_koordinatlar)
        sag_ear = self._ear_hesapla(sag_koordinatlar)
        ortalama_ear = (sol_ear + sag_ear) / 2.0

        return ortalama_ear, sol_koordinatlar, sag_koordinatlar