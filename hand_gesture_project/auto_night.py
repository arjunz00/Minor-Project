# auto_night.py
import cv2
import numpy as np

class AutoNight:
    def __init__(self, threshold=50, smoothing=5):
        self.threshold = threshold
        self.smoothing = smoothing
        self.history = []

    def update(self, frame):
        """Returns True if night mode should be ON."""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        mean = float(np.mean(gray))
        self.history.append(mean)

        if len(self.history) > self.smoothing:
            self.history.pop(0)

        avg = sum(self.history) / len(self.history)
        return avg < self.threshold
