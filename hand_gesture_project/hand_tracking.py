import cv2
import mediapipe as mp


class HandTracker:
    def __init__(self, max_hands=1, detection_conf=0.6, tracking_conf=0.6):
        """
        Initializes Mediapipe Hands:
        - max_hands: detect only 1 hand for MVP (better FPS & stability)
        - detection_conf: confidence threshold
        - tracking_conf: landmark tracking confidence
        """

        self.max_hands = max_hands

        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=self.max_hands,
            min_detection_confidence=detection_conf,
            min_tracking_confidence=tracking_conf
        )

        self.mp_draw = mp.solutions.drawing_utils
        self.landmarks = None

    def process(self, rgb_frame):
        """
        Process an RGB frame through Mediapipe.
        Returns:
            - True if hand detected
            - 21 landmark coordinates in pixel format (list)
        """

        result = self.hands.process(rgb_frame)

        if result.multi_hand_landmarks:
            hand_landmarks = result.multi_hand_landmarks[0]
            self.landmarks = hand_landmarks
            return True, hand_landmarks
        else:
            self.landmarks = None
            return False, None

    def get_landmark_positions(self, frame, hand_landmarks):
        """
        Converts 21 landmark normalized coords to pixel coords.
        Returns: list of (x, y) pixel coordinate tuples
        """

        h, w, _ = frame.shape
        landmark_points = []

        for lm in hand_landmarks.landmark:
            cx, cy = int(lm.x * w), int(lm.y * h)
            landmark_points.append((cx, cy))

        return landmark_points

    def draw_landmarks(self, frame, hand_landmarks):
        """Draws the 21 points & skeleton for debugging."""
        self.mp_draw.draw_landmarks(
            frame,
            hand_landmarks,
            self.mp_hands.HAND_CONNECTIONS
        )
        return frame


# Standalone test
if __name__ == "__main__":
    from capture import VideoCapture

    vc = VideoCapture()
    tracker = HandTracker()

    while True:
        bgr, rgb, ok = vc.get_frame()
        if not ok:
            print("Frame error.")
            break

        detected, hand_lms = tracker.process(rgb)

        if detected:
            pts = tracker.get_landmark_positions(bgr, hand_lms)
            # Draw hand landmarks (for test/demo)
            tracker.draw_landmarks(bgr, hand_lms)

            # Mark index finger tip (landmark 8)
            ix, iy = pts[8]
            cv2.circle(bgr, (ix, iy), 8, (0, 255, 0), -1)

        cv2.putText(bgr, "Press ESC to quit", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                    (255, 255, 255), 2)

        cv2.imshow("Hand Tracking Test", bgr)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    vc.release()
    cv2.destroyAllWindows()
