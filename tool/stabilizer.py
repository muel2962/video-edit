#tool/stabilizer.py
import os
from vidstab import VidStab
from moviepy.editor import VideoFileClip

def process_stabilize(input_path, output_path, temp_path, level, crop):
    if level == 'low':
        window_size = 15
    elif level == 'high':
        window_size = 60
    else:
        window_size = 30
    border_type = 'replicate' if crop == 'true' else 'black'
    stabilizer = VidStab()
    stabilizer.stabilize(input_path=input_path, output_path=temp_path, smoothing_window=window_size, border_type=border_type)
    original_clip = VideoFileClip(input_path)
    stabilized_clip = VideoFileClip(temp_path)
    final_clip = stabilized_clip.set_audio(original_clip.audio)
    final_clip.write_videofile(output_path, codec='libx264', audio_codec='aac')
    original_clip.close()
    stabilized_clip.close()
    final_clip.close()
    if os.path.exists(temp_path):
        os.remove(temp_path)