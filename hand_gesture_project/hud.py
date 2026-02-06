# hud.py
import cv2

class HUD:
    def __init__(self):
        self.font = cv2.FONT_HERSHEY_SIMPLEX

    def draw(self, frame, pts=None, gesture_label=None, fps=None, night_mode=False):
        h,w,_ = frame.shape
        if fps is not None:
            cv2.putText(frame, f"FPS: {fps}", (10,30), self.font, 0.7, (0,255,0), 2)
        if gesture_label:
            cv2.putText(frame, f"Gesture: {gesture_label}", (10,60), self.font, 0.7, (0,255,255), 2)
        if night_mode:
            cv2.putText(frame, "Night Mode: ON", (10,90), self.font, 0.6, (200,200,0), 2)

        # fingertip marker
        if pts and len(pts) > 8:
            ix,iy = pts[8]
            cv2.circle(frame, (ix,iy), 10, (0,255,0), 2)
            # small target ring
            cv2.circle(frame, (ix,iy), 20, (0,255,0), 1)

        return frame
