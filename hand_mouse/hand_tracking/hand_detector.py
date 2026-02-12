import mediapipe as mp
import cv2
import math

class HandDetector:
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(max_num_hands=1)
        self.drawer = mp.solutions.drawing_utils

    def detect(self, frame):
        imgRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(imgRGB)
        return results

    def draw(self, frame, hand_landmarks):
        self.drawer.draw_landmarks(
            frame,
            hand_landmarks,
            self.mp_hands.HAND_CONNECTIONS
        )

    def distance(self, lm1, lm2):
        return math.hypot(lm1.x - lm2.x, lm1.y - lm2.y)