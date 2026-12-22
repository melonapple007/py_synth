import math
import struct
import wave

SampleRate = 8000 # Nyquist limit = 4000 Hz
DurationSec = 2.0
Amplitude = 0.3

num_samples = int(SampleRate*DurationSec)
phase = 0.0

with wave.open("sweep_test.wav", "w") as wav_file:
    wav_file.setnchannels(1)
    wav_file.setsampwidth(2)
    wav_file.setframerate(SampleRate)

    for i in range(num_samples):
        progress = i/num_samples
        freq = 200.0 + (6800.0*progress) # Goes up tp 7000Hz
        phase += (2.0*math.pi*freq) / SampleRate
        sample = Amplitude*math.sin(phase)
        pcm_value = int(sample*32767)
        wav_file.writeframes(struct.pack("<h", pcm_value))

print("Generated sweep_test.wav")