import numpy as np
import scipy.io.wavfile as wavfile 
from scipy.signal import wiener

fs , noisy_signal = wavfile.read("noisy_audio.wav")

noisy_signal = noisy_signal / np.max(np.abs(noisy_signal))

filtered = wiener(noisy_signal , noise=1e-1)

filtered = (filtered *32767).astype(np.int16)

wavfile.write("filtred" , fs,filtered)