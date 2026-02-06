# smoothing_kalman.py
import numpy as np
import math
from collections import deque

class KalmanSmoother:
    def __init__(self, processNoise=1e-2, measurementNoise=1e-1, window=5, dead_zone=2, max_jump=120):
        # simple 2D constant velocity Kalman filter
        self.dt = 1/30.0
        self.A = np.array([[1,0,self.dt,0],
                           [0,1,0,self.dt],
                           [0,0,1,0],
                           [0,0,0,1]], dtype=float)
        self.H = np.array([[1,0,0,0],
                           [0,1,0,0]], dtype=float)
        self.Q = np.eye(4) * processNoise
        self.R = np.eye(2) * measurementNoise
        self.P = np.eye(4)
        self.x = None  # state vector
        self.dead_zone = dead_zone
        self.max_jump = max_jump
        self.history = deque(maxlen=window)

    def init_state(self, x, y):
        self.x = np.array([x, y, 0.0, 0.0], dtype=float)

    def predict(self):
        self.x = self.A.dot(self.x)
        self.P = self.A.dot(self.P).dot(self.A.T) + self.Q

    def update(self, meas):
        z = np.array([meas[0], meas[1]])
        S = self.H.dot(self.P).dot(self.H.T) + self.R
        K = self.P.dot(self.H.T).dot(np.linalg.inv(S))
        y = z - self.H.dot(self.x)
        self.x = self.x + K.dot(y)
        self.P = (np.eye(4) - K.dot(self.H)).dot(self.P)

    def step(self, x, y):
        if self.x is None:
            self.init_state(x, y)
            for _ in range(self.history.maxlen):
                self.history.append((x,y))
            return int(x), int(y)

        # jump protection
        lastx, lasty = self.history[-1]
        if math.hypot(x - lastx, y - lasty) > self.max_jump:
            x, y = lastx, lasty

        # dead zone
        if math.hypot(x - lastx, y - lasty) < self.dead_zone:
            x, y = lastx, lasty

        # Kalman predict+update
        self.predict()
        self.update((x,y))
        px, py = self.x[0], self.x[1]

        # history smoothing
        self.history.append((px, py))
        sx = sum([p[0] for p in self.history]) / len(self.history)
        sy = sum([p[1] for p in self.history]) / len(self.history)
        return int(sx), int(sy)

    def reset(self):
        self.x = None
        self.P = np.eye(4)
        self.history.clear()
