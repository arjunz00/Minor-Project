import cv2
import time


class VideoCapture:
    def __init__(self, source=0, width=640, height=480, retries=3):
        """
        Initializes video capture.
        - source = 0 → default webcam
        - source = "http://ip:port/video" for smartphone IP camera
        - width, height = frame size for best performance
        - retries = retry attempts for unstable IP camera streams
        """

        self.source = source
        self.width = width
        self.height = height
        self.retries = retries

        self.cap = None
        self._init_camera()
        
        # For FPS calculation
        self.prev_time = time.time()
        self.fps = 0

        print(f"📷 VideoCapture initialized → Source: {source}")

    def _init_camera(self):
        """Internal function to initialize or retry camera connection."""
        attempts = 0

        while attempts < self.retries:
            self.cap = cv2.VideoCapture(self.source, cv2.CAP_DSHOW)

            # Set resolution
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
            self.cap.set(cv2.CAP_PROP_FPS, 30)

            if self.cap.isOpened():
                return

            attempts += 1
            print(f"⚠️ Camera connection failed. Retrying {attempts}/{self.retries}...")
            time.sleep(1)

        raise Exception(f"❌ Error: Unable to open video source after retries: {self.source}")

    def calculate_fps(self):
        """Calculates real-time FPS for performance monitoring."""
        current_time = time.time()
        self.fps = 1 / (current_time - self.prev_time)
        self.prev_time = current_time
        return round(self.fps, 1)

    def get_frame(self):
        """
        Returns:
        - bgr_frame (for display with OpenCV)
        - rgb_frame (for Mediapipe processing)
        - success flag (True/False)
        """
        success, frame = self.cap.read()

        if not success:
            return None, None, False

        # Flip horizontally (mirror)
        frame = cv2.flip(frame, 1)

        # Convert for mediapipe
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Update FPS
        self.calculate_fps()

        return frame, rgb_frame, True

    def release(self):
        """Releases the camera safely."""
        try:
            if self.cap and self.cap.isOpened():
                self.cap.release()
        except:
            pass
        
        print("📷 Camera released successfully.")

    @staticmethod
    def test_camera():
        """Standalone test function to verify capture works."""
        vc = VideoCapture()

        while True:
            bgr, rgb, ok = vc.get_frame()
            if not ok:
                print("❌ Frame capture failed.")
                break

            # Display FPS on screen
            cv2.putText(bgr, f"FPS: {vc.fps}", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

            cv2.imshow("Camera Test - Press ESC to quit", bgr)

            # Exit on ESC
            if cv2.waitKey(1) & 0xFF == 27:
                break

        vc.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    VideoCapture.test_camera()
