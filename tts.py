import sounddevice as sd
import soundfile as sf
import wave
import os
from piper.voice import PiperVoice

#this is a usage example
#text = "Hello, this is P.D.A Voice example"
# from tts import tts
# tts("hello, this is pda")


def tts(text):

    #download .onnx and .onnx.json files and then give their paths here
    voice = PiperVoice.load("/home/v/Downloads/pda.onnx")

    with wave.open("test.wav", "wb") as wav_file:
        voice.synthesize_wav(text, wav_file)

    # Extract data and sampling rate from file, also plays the file
    data, fs = sf.read('test.wav', dtype='float32')
    sd.play(data, fs)
    status = sd.wait()  # Wait until file is done playing and then remove it from your system
    os.remove('test.wav')
