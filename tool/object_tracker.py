#tool/object_tracker.py
import os
import cv2
from moviepy.editor import VideoFileClip

def process_tracking(input_path, output_path):
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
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
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        out.write(frame)
    cap.release()
    out.release()
    try:
        original_clip = VideoFileClip(input_path)
        tracked_clip = VideoFileClip(temp_output)
        final_clip = tracked_clip.set_audio(original_clip.audio)
        final_clip.write_videofile(output_path, codec='libx264', audio_codec='aac')
        original_clip.close()
        tracked_clip.close()
        final_clip.close()
    except:
        if os.path.exists(temp_output):
            os.rename(temp_output, output_path)
    if os.path.exists(temp_output):
        os.remove(temp_output)