import math
import struct
import wave

SampleRate = 44100
DurationSec = 0.5
FrequencyHz = 440.0
Amplitude = 0.3

num_samples = int(SampleRate*DurationSec)

with wave.open("beep.wav", "w") as wav_file:
    wav_file.setnchannels(1)
    wav_file.setsampwidth(2)
    wav_file.setframerate(SampleRate)

    for i in range(num_samples):
        t = i/SampleRate
        sample = Amplitude*math.sin(2.0*math.pi*FrequencyHz*t)
        pcm_value = int(sample*32767)
        wav_file.writeframes(struct.pack("<h", pcm_value))

print("Generated beep.wav")