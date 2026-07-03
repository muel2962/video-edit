#tool/watermark.py
import os
import cv2
from moviepy.editor import VideoFileClip

def process_watermark(input_path, output_path, text):
    cap = cv2.VideoCapture(input_path)
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    temp_output = output_path + '.temp.mp4'
    out = cv2.VideoWriter(temp_output, fourcc, fps, (width, height))
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        cv2.putText(frame, text, (width - 300, height - 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2, cv2.LINE_AA)
        out.write(frame)
    cap.release()
    out.release()
    try:
        original_clip = VideoFileClip(input_path)
        watermarked_clip = VideoFileClip(temp_output)
        final_clip = watermarked_clip.set_audio(original_clip.audio)
        final_clip.write_videofile(output_path, codec='libx264', audio_codec='aac')
        original_clip.close()
        watermarked_clip.close()
        final_clip.close()
    except:
        if os.path.exists(temp_output):
            os.rename(temp_output, output_path)
    if os.path.exists(temp_output):
        os.remove(temp_output)