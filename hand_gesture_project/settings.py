# settings.py
import json, os
from tkinter import Tk, Label, Scale, Button, HORIZONTAL

DEFAULTS = {
    "pinch_threshold": 38,
    "right_threshold": 40,
    "scroll_sensitivity": 8,
    "smoothing_window": 5,
    "night_threshold": 50
}

class Settings:
    def __init__(self, path="settings.json"):
        self.path = path
        if os.path.exists(path):
            with open(path,"r") as f:
                self.data = json.load(f)
        else:
            self.data = DEFAULTS.copy()
            self.save()

    def save(self):
        with open(self.path,"w") as f:
            json.dump(self.data, f, indent=2)

    def open_ui(self):
        root = Tk()
        root.title("VMouse Settings")
        Label(root, text="Pinch Threshold").pack()
        s1 = Scale(root, from_=10, to=80, orient=HORIZONTAL)
        s1.set(self.data["pinch_threshold"])
        s1.pack()
        Label(root, text="Scroll Sensitivity").pack()
        s2 = Scale(root, from_=2, to=30, orient=HORIZONTAL)
        s2.set(self.data["scroll_sensitivity"])
        s2.pack()

        def apply_and_close():
            self.data["pinch_threshold"] = int(s1.get())
            self.data["scroll_sensitivity"] = int(s2.get())
            self.save()
            root.destroy()

        Button(root, text="Apply", command=apply_and_close).pack()
        root.mainloop()
