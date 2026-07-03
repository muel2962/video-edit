#tool/noise_canceller.py
import os
import numpy as np
from moviepy.editor import VideoFileClip, AudioFileClip
import noisereduce as nr
from scipy.io import wavfile

def process_noise_reduction(input_path, output_path):
    clip = VideoFileClip(input_path)
    audio_path = input_path + '.wav'
    clip.audio.write_audiofile(audio_path, fps=44100)
    rate, data = wavfile.read(audio_path)
    if len(data.shape) > 1:
        reduced_data = np.zeros_like(data)
        for i in range(data.shape[1]):
            reduced_data[:, i] = nr.reduce_noise(y=data[:, i], sr=rate)
    else:
        reduced_data = nr.reduce_noise(y=data, sr=rate)
    clean_audio_path = input_path + '_clean.wav'
    wavfile.write(clean_audio_path, rate, reduced_data)
    clean_audio = AudioFileClip(clean_audio_path)
    final_clip = clip.set_audio(clean_audio)
    final_clip.write_videofile(output_path, codec='libx264', audio_codec='aac')
    clip.close()
    clean_audio.close()
    final_clip.close()
    if os.path.exists(audio_path):
        os.remove(audio_path)
    if os.path.exists(clean_audio_path):
        os.remove(clean_audio_path)