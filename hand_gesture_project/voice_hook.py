# voice_hook.py
import threading

def start_voice_thread(callback):
    # callback receives recognized text
    def _runner():
        import speech_recognition as sr
        r = sr.Recognizer()
        mic = sr.Microphone()
        with mic as source:
            r.adjust_for_ambient_noise(source)
        while True:
            with mic as source:
                audio = r.listen(source)
            try:
                text = r.recognize_google(audio)  # online; for offline use pocketsphinx
                callback(text.lower())
            except Exception as e:
                continue
    th = threading.Thread(target=_runner, daemon=True)
    th.start()
    return th
