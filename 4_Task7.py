import sounddevice as sd
import json
from vosk import Model, KaldiRecognizer

model = Model(r"C:\Users\sad\.vscode\Python VScode\TASKS\Task4\vosk-model-en-in-0.5")
rec = KaldiRecognizer(model, 16000)  #1600 is Hz

def callback(indata, frames, time, status):
    if rec.AcceptWaveform(bytes(indata)):
        result = json.loads(rec.Result())
        text = result.get("text", "")
        if text:
            print(text)

with sd.RawInputStream(samplerate=16000,blocksize=8000,dtype="int16",channels=1,callback=callback):
   
    print("Speak now (Ctrl+C to stop)")
    while True:
        pass
