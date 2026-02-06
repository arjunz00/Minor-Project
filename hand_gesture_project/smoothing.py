from collections import deque
import math


class CursorSmoother:
    def __init__(self, window=5, dead_zone=2, max_jump=80, adaptive=True):
        """
        Parameters:
        - window: size of moving average window (recommended: 3–7)
        - dead_zone: ignore tiny movements (stops small jitter)
        - max_jump: if jump is too large, ignore (mediapipe glitch protection)
        - adaptive: dynamically adjust smoothing based on movement speed
        """

        self.window = window
        self.dead_zone = dead_zone
        self.max_jump = max_jump
        self.adaptive = adaptive

        self.x_hist = deque(maxlen=window)
        self.y_hist = deque(maxlen=window)

        self.last_x = None
        self.last_y = None

    def _distance(self, x1, y1, x2, y2):
        """Euclidean distance."""
        return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

    def smooth(self, x, y):
        """Return smoothed cursor coordinates."""

        # First reading
        if self.last_x is None:
            self.last_x, self.last_y = x, y
            self.x_hist.append(x)
            self.y_hist.append(y)
            return x, y

        # 1. Dead zone filtering (removes tiny jitter)
        if self._distance(self.last_x, self.last_y, x, y) < self.dead_zone:
            x, y = self.last_x, self.last_y

        # 2. Glitch protection (mediapipe detection failures)
        if self._distance(self.last_x, self.last_y, x, y) > self.max_jump:
            # Ignore sudden spikes
            x, y = self.last_x, self.last_y

        # Add to history
        self.x_hist.append(x)
        self.y_hist.append(y)

        # 3. Adaptive smoothing
        if self.adaptive:
            movement_speed = self._distance(self.last_x, self.last_y, x, y)
            if movement_speed > 20:          # fast motion → less smoothing
                effective_window = max(2, self.window - 2)
            else:                            # slow/stationary → more smoothing
                effective_window = self.window
        else:
            effective_window = self.window

        # Compute moving average
        avg_x = sum(list(self.x_hist)[-effective_window:]) / min(len(self.x_hist), effective_window)
        avg_y = sum(list(self.y_hist)[-effective_window:]) / min(len(self.y_hist), effective_window)

        # Update last pos
        self.last_x, self.last_y = int(avg_x), int(avg_y)

        return self.last_x, self.last_y

    def reset(self):
        """Clear history and reset state."""
        self.x_hist.clear()
        self.y_hist.clear()
        self.last_x, self.last_y = None, None
