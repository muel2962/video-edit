#tool/gif_creator.py
from moviepy.editor import VideoFileClip

def process_gif(input_path, output_path, fps=10):
    clip = VideoFileClip(input_path)
    clip.write_gif(output_path, fps=fps)
    clip.close()