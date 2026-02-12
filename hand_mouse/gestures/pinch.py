import time

class PinchGesture:
    def __init__(self, threshold=0.045):
        self.threshold = threshold
        self.is_pinching = False

    def update(self, distance):
        # dedos juntos → marcar pinch
        if distance < self.threshold:
            self.is_pinching = True
            return None

        # al separar → CLICK
        if self.is_pinching and distance >= self.threshold:
            self.is_pinching = False
            return "click"

        return None
