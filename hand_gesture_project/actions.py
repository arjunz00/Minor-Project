import pyautogui
import time


class ActionController:
    def __init__(self, smooth_move=True, move_duration=0.01):
        """
        OS-level actions using PyAutoGUI.
        - smooth_move: adds slight motion smoothing for natural feel
        - move_duration: movement duration for smoothing (0.00–0.02 recommended)
        """

        self.smooth_move = smooth_move
        self.move_duration = move_duration
        self.dragging = False  # track drag state

        # Get screen resolution
        self.screen_w, self.screen_h = pyautogui.size()

        # Fail-safe disabled for uninterrupted operation
        pyautogui.FAILSAFE = False

    # --------------------------------
    # Cursor Movement
    # --------------------------------
    def move_cursor(self, x, y):
        """Move cursor to a screen coordinate with optional smoothing."""
        if self.smooth_move:
            pyautogui.moveTo(x, y, duration=self.move_duration)
        else:
            pyautogui.moveTo(x, y)

    # --------------------------------
    # Left Click
    # --------------------------------
    def left_click(self):
        print("🖱️ Left Click")
        pyautogui.click()

    # --------------------------------
    # Right Click
    # --------------------------------
    def right_click(self):
        print("🖱️ Right Click")
        pyautogui.rightClick()

    # --------------------------------
    # Dragging
    # --------------------------------
    def start_drag(self, x, y):
        if not self.dragging:
            print("🔽 Drag Start")
            pyautogui.mouseDown(x, y)
            self.dragging = True

    def stop_drag(self):
        if self.dragging:
            print("🔼 Drag Stop")
            pyautogui.mouseUp()
            self.dragging = False

    # --------------------------------
    # Scrolling
    # --------------------------------
    def scroll_up(self, amount=5):
        """Scroll upward (positive amount)."""
        pyautogui.scroll(amount)

    def scroll_down(self, amount=5):
        """Scroll downward (negative amount)."""
        pyautogui.scroll(-amount)

    # --------------------------------
    # Utility Functions
    # --------------------------------
    def screen_bounds(self, x, y):
        """Clip coordinates to screen boundaries."""
        x = max(0, min(self.screen_w - 1, x))
        y = max(0, min(self.screen_h - 1, y))
        return x, y
