# fewshot.py
import numpy as np
import os
import time
from sklearn.preprocessing import normalize
from sklearn.metrics.pairwise import cosine_similarity

class FewShotManager:
    def __init__(self, data_dir="data/custom_gestures", min_samples=3):
        self.data_dir = data_dir
        os.makedirs(self.data_dir, exist_ok=True)
        self.min_samples = min_samples
        self.prototypes = {}  # gesture_name -> centroid vector

    def save_sample(self, gesture_name, landmarks):
        # landmarks: list of 21 (x,y) pixel tuples
        fname = f"{gesture_name}_{int(time.time()*1000)}.npy"
        np.save(os.path.join(self.data_dir, fname), np.array(landmarks))
        print("Saved sample:", fname)

    def build_prototypes(self):
        # simple centroid per gesture
        files = os.listdir(self.data_dir)
        groups = {}
        for f in files:
            if f.endswith(".npy"):
                key = f.split("_")[0]
                arr = np.load(os.path.join(self.data_dir, f)).reshape(-1)
                groups.setdefault(key, []).append(arr)
        for k,v in groups.items():
            if len(v) >= self.min_samples:
                centroid = np.mean(np.stack(v), axis=0)
                centroid = normalize(centroid.reshape(1,-1))[0]
                self.prototypes[k] = centroid
                print("Prototype built:", k)

    def infer(self, landmarks, topk=1):
        vec = np.array(landmarks).reshape(-1)
        vec = normalize(vec.reshape(1,-1))[0]
        if not self.prototypes:
            return None, 0.0
        names = list(self.prototypes.keys())
        mats = np.stack([self.prototypes[n] for n in names])
        sims = cosine_similarity(vec.reshape(1,-1), mats)[0]
        idx = sims.argmax()
        return names[idx], float(sims[idx])
