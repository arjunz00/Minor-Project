# gestures_enhanced.py
import time, math

class EnhancedGestureDetector:
    def __init__(self,
                 pinch_th=38, right_th=40,
                 stability_frames=3, click_cooldown=0.35,
                 drag_hold_time=0.45, double_click_interval=0.5,
                 palm_open_angle_th=160, scroll_sens=8):
        self.pinch_th = pinch_th
        self.right_th = right_th
        self.stability_frames = stability_frames
        self.left_count = 0
        self.right_count = 0
        self.click_cooldown = click_cooldown
        self.last_left = 0
        self.last_right = 0
        self.drag_hold_time = drag_hold_time
        self.drag_start_ts = None
        self.dragging = False
        self.double_click_interval = double_click_interval
        self.last_click_ts = 0
        self.prev_scroll_y = None
        self.scroll_mom = 0
        self.mom_decay = 0.82
        self.palm_open_angle_th = palm_open_angle_th
        self.scroll_sens = scroll_sens

    def dist(self,a,b): return math.hypot(a[0]-b[0], a[1]-b[1])

    def angle(self, a,b,c):
        # angle at b between a-b-c
        A = (a[0]-b[0], a[1]-b[1])
        C = (c[0]-b[0], c[1]-b[1])
        dot = A[0]*C[0] + A[1]*C[1]
        na = math.hypot(A[0],A[1]); nc = math.hypot(C[0],C[1])
        if na*nc == 0: return 180
        val = max(-1,min(1,dot/(na*nc)))
        return math.degrees(math.acos(val))

    def detect_palm_open(self, lms):
        # use angle between index_mcp-thumb_mcp-ring_mcp approx
        # landmarks: 5(index mcp), 2(thumb mcp), 13(ring mcp)
        ang = self.angle(lms[5], lms[2], lms[13])
        return ang > self.palm_open_angle_th

    def detect_left_click(self, lms):
        t, idx = lms[4], lms[8]
        d = self.dist(t, idx)
        if d < self.pinch_th:
            self.left_count += 1
        else:
            self.left_count = 0
            self.drag_start_ts = None

        if self.left_count >= self.stability_frames and (time.time() - self.last_left) > self.click_cooldown:
            self.last_left = time.time()
            # check for double click
            if (time.time() - self.last_click_ts) < self.double_click_interval:
                self.last_click_ts = 0
                return "double_click"
            else:
                self.last_click_ts = time.time()
                return "left_click"
        return None

    def detect_drag(self, lms):
        # drag starts when pinch held > drag_hold_time
        t, idx = lms[4], lms[8]
        d = self.dist(t, idx)
        if d < self.pinch_th:
            if self.drag_start_ts is None:
                self.drag_start_ts = time.time()
            elif (time.time() - self.drag_start_ts) > self.drag_hold_time and not self.dragging:
                self.dragging = True
                return "start_drag"
        else:
            if self.dragging:
                self.dragging = False
                return "stop_drag"
            self.drag_start_ts = None
        return None

    def detect_right_click(self, lms):
        idx, mid = lms[8], lms[12]
        d = self.dist(idx, mid)
        if d < self.right_th:
            self.right_count += 1
        else:
            self.right_count = 0
        if self.right_count >= self.stability_frames and (time.time() - self.last_right) > self.click_cooldown:
            self.last_right = time.time()
            return True
        return False

    def detect_scroll(self, lms):
        iy = lms[8][1]; my = lms[12][1]
        avg = (iy + my) / 2
        if self.prev_scroll_y is None:
            self.prev_scroll_y = avg
            return 0
        dy = self.prev_scroll_y - avg
        self.prev_scroll_y = avg
        if abs(dy) < self.scroll_sens:
            self.scroll_mom *= self.mom_decay
            if abs(self.scroll_mom) < 1:
                return 0
            return int(self.scroll_mom)
        self.scroll_mom = dy * 0.6
        return int(self.scroll_mom)
