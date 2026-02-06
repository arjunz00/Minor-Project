import cv2
import numpy as np


class Preprocessor:
    def __init__(self, night_mode=False, gamma=1.8, clahe_clip=2.0, clahe_grid=(8, 8)):
        """
        Preprocessing pipeline:
         - night_mode: enable brightness + low-light enhancement
         - gamma: default 1.8 (brightens dark frames)
         - clahe_clip: contrast limit
         - clahe_grid: grid size for CLAHE
        """

        self.night_mode = night_mode
        self.gamma = gamma

        # CLAHE (Contrast Limited Adaptive Histogram Equalization)
        self.clahe = cv2.createCLAHE(
            clipLimit=clahe_clip,
            tileGridSize=clahe_grid
        )

        # Pre-calculate gamma lookup table for speed
        inv_gamma = 1.0 / gamma
        self.gamma_table = np.array([
            ((i / 255.0) ** inv_gamma) * 255
            for i in range(256)
        ]).astype("uint8")

    def apply_gamma(self, frame):
        """Fast gamma correction using precomputed lookup table."""
        return cv2.LUT(frame, self.gamma_table)

    def apply_clahe(self, frame):
        """Apply CLAHE on the luminance channel."""
        lab = cv2.cvtColor(frame, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)

        cl = self.clahe.apply(l)
        limg = cv2.merge((cl, a, b))
        enhanced = cv2.cvtColor(limg, cv2.COLOR_LAB2BGR)
        return enhanced

    def denoise(self, frame):
        """Fast noise reduction (lightweight for real-time)."""
        return cv2.fastNlMeansDenoisingColored(frame, None, 5, 5, 7, 21)

    def process(self, frame):
        """
        Applies preprocessing pipeline:
         - If night mode ON → enhance visibility
         - Otherwise return original frame
        """

        if not self.night_mode:
            return frame

        # 1. Gamma correction (brightness enhancement)
        frame = self.apply_gamma(frame)

        # 2. CLAHE (contrast improvement)
        frame = self.apply_clahe(frame)

        # 3. Noise reduction (optional but improves night vision)
        frame = self.denoise(frame)

        return frame

    def toggle_night_mode(self):
        """Turn night mode ON/OFF."""
        self.night_mode = not self.night_mode
        state = "ON" if self.night_mode else "OFF"
        print(f"🌙 Night Mode toggled → {state}")


# Test module independently
if __name__ == "__main__":
    import time

    from capture import VideoCapture

    vc = VideoCapture()
    pre = Preprocessor(night_mode=True)

    while True:
        bgr, rgb, ok = vc.get_frame()
        if not ok:
            break

        enhanced = pre.process(bgr)

        cv2.imshow("Night Vision Test (Press N to toggle, ESC to quit)", enhanced)

        key = cv2.waitKey(1) & 0xFF
        if key == 27:  # ESC
            break
        if key == ord('n'):
            pre.toggle_night_mode()

    vc.release()
    cv2.destroyAllWindows()
