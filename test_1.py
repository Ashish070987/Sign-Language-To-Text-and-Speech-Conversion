print("START", flush=True)

import tensorflow as tf

print("TF LOADED", flush=True)
import pyttsx3

engine = pyttsx3.init()
engine.say("Hello")
engine.runAndWait()