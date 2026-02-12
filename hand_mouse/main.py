import cv2
from camera.camera import Camera
from hand_tracking.hand_detector import HandDetector
from mouse_control.mouse import Mouse
from gestures.pinch import PinchGesture

cam = Camera()
detector = HandDetector()
mouse = Mouse()
pinch = PinchGesture(threshold=0.045)

while True:
    success, frame = cam.read()
    if not success:
        break

    results = detector.detect(frame)

    if results.multi_hand_landmarks:
        hand = results.multi_hand_landmarks[0]
        detector.draw(frame, hand)

        index_tip = hand.landmark[8]
        thumb_tip = hand.landmark[4]

        # mover cursor SIEMPRE
        mouse.move(index_tip.x, index_tip.y)

        # detectar gesto
        dist = detector.distance(index_tip, thumb_tip)
        action = pinch.update(dist)

        if action == "click":
            mouse.click()

        # debug visual
        cv2.putText(
            frame,
            f"dist: {dist:.3f}",
            (10, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

    cv2.imshow("Hand Mouse", frame)

    if cv2.waitKey(1) == 27:
        break

cam.release()
cv2.destroyAllWindows()
