import cv2
import argparse
import threading
import time

# Import project modules
from capture_threaded import ThreadedVideoCapture
from preprocess import Preprocessor
from hand_tracking import HandTracker
from smoothing_kalman import KalmanSmoother
from gestures_enhanced import EnhancedGestureDetector
from actions import ActionController
from hud import HUD
from auto_night import AutoNight
from fewshot import FewShotManager
from settings import Settings
from voice_hook import start_voice_thread


# Voice callback builder
def voice_callback(pre):
    def callback(text):
        text = text.lower()
        print("[VOICE]", text)

        if "night" in text or "toggle night" in text:
            pre.toggle_night_mode()

        if "scroll faster" in text:
            print("[VOICE] Scroll sensitivity increased")
        # Add more commands here

    return callback


# Run settings UI in a thread
def open_settings_ui(settings):
    t = threading.Thread(target=settings.open_ui, daemon=True)
    t.start()


# -------------------------------
# MAIN APPLICATION
# -------------------------------
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=str, default="0")
    args = parser.parse_args()

    # Determine video source (webcam or IP cam)
    source = int(args.source) if args.source.isdigit() else args.source

    print("\n🚀 Starting Virtual Mouse Pro (Modular Version)\n")

    # Load settings
    settings = Settings()

    # Initialize all components
    cam = ThreadedVideoCapture(source=source)
    pre = Preprocessor(night_mode=False)
    tracker = HandTracker(max_hands=1)
    smoother = KalmanSmoother()
    gesture = EnhancedGestureDetector(
        pinch_th=settings.data["pinch_threshold"],
        right_th=settings.data.get("right_threshold", 40),
        scroll_sens=settings.data["scroll_sensitivity"]
    )
    actions = ActionController(smooth_move=True, move_duration=0.01)
    hud = HUD()
    auto_night = AutoNight(threshold=settings.data["night_threshold"])
    fewshot = FewShotManager()

    # Voice thread
    voice_thread = None
    voice_enabled = False

    auto_night_enabled = True
    fewshot_capture = False
    fewshot_label = None

    print("Hotkeys:")
    print(" ESC = Quit")
    print(" N = Toggle night mode")
    print(" A = Toggle auto-night mode")
    print(" S = Settings window")
    print(" T = Capture few-shot sample")
    print(" B = Build few-shot prototypes")
    print(" V = Toggle voice commands")
    print()

    while True:
        # ------------------------------------
        # FRAME CAPTURE
        # ------------------------------------
        bgr, rgb, ok = cam.read()
        if not ok:
            time.sleep(0.01)
            continue

        # ------------------------------------
        # AUTO NIGHT MODE
        # ------------------------------------
        if auto_night_enabled:
            if auto_night.update(bgr):
                pre.night_mode = True
            else:
                pre.night_mode = False

        # ------------------------------------
        # PREPROCESS FRAME
        # ------------------------------------
        frame_proc = pre.process(bgr.copy())

        # ------------------------------------
        # HAND TRACKING
        # ------------------------------------
        detected, lms_raw = tracker.process(rgb)
        landmarks = None
        gesture_label = None

        if detected:
            landmarks = tracker.get_landmark_positions(bgr, lms_raw)
            tracker.draw_landmarks(bgr, lms_raw)

            # ------------------------------------
            # CURSOR MOVEMENT WITH KALMAN
            # ------------------------------------
            ix, iy = landmarks[8]
            sx, sy = smoother.step(ix, iy)

            scr_x = int((sx / bgr.shape[1]) * actions.screen_w)
            scr_y = int((sy / bgr.shape[0]) * actions.screen_h)
            scr_x, scr_y = actions.screen_bounds(scr_x, scr_y)

            # Palm-stop gesture
            if gesture.detect_palm_open(landmarks):
                gesture_label = "PALM_STOP"
            else:
                actions.move_cursor(scr_x, scr_y)

            # ------------------------------------
            # CLICK + DOUBLE CLICK
            # ------------------------------------
            res = gesture.detect_left_click(landmarks)
            if res == "left_click":
                actions.left_click()
                gesture_label = "LEFT_CLICK"

            elif res == "double_click":
                actions.left_click()
                time.sleep(0.05)
                actions.left_click()
                gesture_label = "DOUBLE_CLICK"

            # ------------------------------------
            # RIGHT CLICK
            # ------------------------------------
            if gesture.detect_right_click(landmarks):
                actions.right_click()
                gesture_label = "RIGHT_CLICK"

            # ------------------------------------
            # DRAG (HOLD PINCH)
            # ------------------------------------
            drag = gesture.detect_drag(landmarks)
            if drag == "start_drag":
                actions.start_drag(scr_x, scr_y)
                gesture_label = "DRAG_START"

            elif drag == "stop_drag":
                actions.stop_drag()
                gesture_label = "DRAG_STOP"

            # ------------------------------------
            # SCROLL
            # ------------------------------------
            scroll = gesture.detect_scroll(landmarks)
            if scroll != 0:
                if scroll > 0:
                    actions.scroll_up(scroll)
                    gesture_label = f"SCROLL_UP {scroll}"
                else:
                    actions.scroll_down(abs(scroll))
                    gesture_label = f"SCROLL_DOWN {scroll}"

            # ------------------------------------
            # FEW-SHOT SAMPLE CAPTURE
            # ------------------------------------
            if fewshot_capture:
                fewshot.save_sample(fewshot_label, landmarks)
                fewshot_capture = False
                print("📸 Saved sample for:", fewshot_label)

        # ------------------------------------
        # HUD DRAW
        # ------------------------------------
        frame = hud.draw(bgr, landmarks, gesture_label, cam.fps, pre.night_mode)

        cv2.imshow("Virtual Mouse Pro", frame)

        # ------------------------------------
        # KEYBOARD CONTROLS
        # ------------------------------------
        key = cv2.waitKey(1) & 0xFF

        if key == 27:  # ESC
            break

        elif key == ord('n'):
            pre.toggle_night_mode()
            print("Night mode:", pre.night_mode)

        elif key == ord('a'):
            auto_night_enabled = not auto_night_enabled
            print("Auto-night:", auto_night_enabled)

        elif key == ord('s'):
            open_settings_ui(settings)

        elif key == ord('t'):
            fewshot_label = input("Enter custom gesture label: ")
            fewshot_capture = True

        elif key == ord('b'):
            fewshot.build_prototypes()
            print("Prototypes:", list(fewshot.prototypes.keys()))

        elif key == ord('v'):
            if not voice_enabled:
                voice_thread = start_voice_thread(voice_callback(pre))
                voice_enabled = True
                print("Voice commands enabled")
            else:
                print("Voice thread already running (daemon mode).")

    # Cleanup
    cam.stop()
    cv2.destroyAllWindows()
    print("🛑 Shutdown complete.")


if __name__ == "__main__":
    main()
