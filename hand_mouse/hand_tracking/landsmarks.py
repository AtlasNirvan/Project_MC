def get_landmark(hand_landmarks, index, w, h):
    lm = hand_landmarks.landmark[index]
    return int(lm.x * w), int(lm.y * h)