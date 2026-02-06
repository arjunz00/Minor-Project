import math
import time


class GestureDetector:
    def __init__(
        self,
        pinch_threshold=40,
        right_threshold=38,
        scroll_sensitivity=10,
        stability_frames=3,
        click_cooldown=0.35,
    ):
        """
        Enhanced gesture detection with:
        - stability_frames: gesture must remain true for X frames
        - click_cooldown: prevents multiple unwanted clicks
        - scroll momentum: smoother scroll detection
        """

        # Gesture thresholds
        self.pinch_threshold = pinch_threshold
        self.right_threshold = right_threshold
        self.scroll_sensitivity = scroll_sensitivity

        # Stability control
        self.stability_frames = stability_frames
        self.left_stable_count = 0
        self.right_stable_count = 0

        # Scroll memory
        self.prev_scroll_y = None
        self.scroll_momentum = 0
        self.momentum_decay = 0.8

        # Cooldowns (anti-accidental triggers)
        self.click_cooldown = click_cooldown
        self.last_left_time = 0
        self.last_right_time = 0

    # -------------------------------------
    # Utility Functions
    # -------------------------------------
    def distance(self, p1, p2):
        """Euclidean pixel distance."""
        return math.sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)

    def angle(self, p1, p2, p3):
        """Angle between three points (for advanced detection)."""
        a = self.distance(p1, p2)
        b = self.distance(p2, p3)
        c = self.distance(p3, p1)

        if a * b == 0:
            return 180

        # Cosine rule
        value = ((a*a) + (b*b) - (c*c)) / (2 * a * b)
        value = max(min(value, 1), -1)  # clamp
        return math.degrees(math.acos(value))

    # -------------------------------------
    # LEFT CLICK — Thumb & Index pinch
    # -------------------------------------
    def detect_left_click(self, landmarks):
        thumb = landmarks[4]
        index = landmarks[8]

        dist = self.distance(thumb, index)

        # Gesture stable for X frames
        if dist < self.pinch_threshold:
            self.left_stable_count += 1
        else:
            self.left_stable_count = 0

        # Need stable frames & cooldown
        if (
            self.left_stable_count >= self.stability_frames
            and time.time() - self.last_left_time > self.click_cooldown
        ):
            self.last_left_time = time.time()
            self.left_stable_count = 0
            return True

        return False

    # -------------------------------------
    # RIGHT CLICK — Index & Middle pinch
    # -------------------------------------
    def detect_right_click(self, landmarks):
        index = landmarks[8]
        middle = landmarks[12]

        dist = self.distance(index, middle)

        if dist < self.right_threshold:
            self.right_stable_count += 1
        else:
            self.right_stable_count = 0

        if (
            self.right_stable_count >= self.stability_frames
            and time.time() - self.last_right_time > self.click_cooldown
        ):
            self.last_right_time = time.time()
            self.right_stable_count = 0
            return True

        return False

    # -------------------------------------
    # SCROLL — Two finger vertical movement
    # + Momentum smoothing for smooth motion
    # -------------------------------------
    def detect_scroll(self, landmarks):
        index_y = landmarks[8][1]
        middle_y = landmarks[12][1]

        avg_y = (index_y + middle_y) // 2

        if self.prev_scroll_y is None:
            self.prev_scroll_y = avg_y
            return 0

        dy = self.prev_scroll_y - avg_y  # positive = up
        self.prev_scroll_y = avg_y

        # Ignore tiny jitters
        if abs(dy) < self.scroll_sensitivity:
            # Apply scroll momentum decay
            self.scroll_momentum *= self.momentum_decay
            if abs(self.scroll_momentum) < 1:
                return 0
            return int(self.scroll_momentum)

        # Add movement to momentum
        self.scroll_momentum = dy * 0.5  # adjust smoothness

        return int(self.scroll_momentum)
