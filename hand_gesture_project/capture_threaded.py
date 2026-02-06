# capture_threaded.py
import cv2, threading, time

class ThreadedVideoCapture:
    def __init__(self, source=0, width=640, height=480, fps=30, reconnect_delay=1.0):
        self.source = source
        self.width = width
        self.height = height
        self._fps_target = fps              # internal target FPS
        self.reconnect_delay = reconnect_delay

        self.cap = cv2.VideoCapture(self.source, cv2.CAP_DSHOW)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)  # FIXED
        self.cap.set(cv2.CAP_PROP_FPS, self._fps_target)      # FIXED

        self.running = False
        self.frame = None
        self.lock = threading.Lock()

        # fps measurement
        self.prev_time = time.time()
        self._fps_current = 0.0

        if not self.cap.isOpened():
            print("⚠ Camera failed to open. Reconnect attempts will continue...")

        self.running = True
        self.thread = threading.Thread(target=self._reader, daemon=True)
        self.thread.start()

    def _reopen(self):
        try:
            if self.cap:
                self.cap.release()
        except:
            pass

        self.cap = cv2.VideoCapture(self.source, cv2.CAP_DSHOW)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
        self.cap.set(cv2.CAP_PROP_FPS, self._fps_target)

    def _reader(self):
        while self.running:
            if not self.cap or not self.cap.isOpened():
                time.sleep(self.reconnect_delay)
                self._reopen()
                continue

            success, frame = self.cap.read()
            if not success:
                time.sleep(0.01)
                continue

            frame = cv2.flip(frame, 1)

            with self.lock:
                self.frame = frame.copy()

                # compute FPS
                now = time.time()
                dt = now - self.prev_time
                if dt > 0:
                    self._fps_current = 1.0 / dt
                self.prev_time = now

        try:
            self.cap.release()
        except:
            pass

    def read(self):
        with self.lock:
            if self.frame is None:
                return None, None, False
            bgr = self.frame.copy()

        rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
        return bgr, rgb, True

    @property
    def fps(self):
        return round(self._fps_current, 1)

    def stop(self):
        self.running = False
        self.thread.join(timeout=1)
