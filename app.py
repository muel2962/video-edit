#app.py
import os
from flask import Flask, request, render_template, send_from_directory, redirect, url_for
from werkzeug.utils import secure_filename
from tool.stabilizer import process_stabilize
from tool.object_tracker import process_tracking
from tool.noise_canceller import process_noise_reduction
from tool.watermark import process_watermark
from tool.gif_creator import process_gif

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/stabilize', methods=['GET', 'POST'])
def stabilize():
    if request.method == 'POST':
        file = request.files['file']
        if file and file.filename != '':
            filename = secure_filename(file.filename)
            input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            temp_path = os.path.join(app.config['UPLOAD_FOLDER'], 'temp_' + filename)
            output_path = os.path.join(app.config['UPLOAD_FOLDER'], 'stabilized_' + filename)
            file.save(input_path)
            level = request.form.get('smoothing', 'medium')
            crop = request.form.get('crop', 'false')
            process_stabilize(input_path, output_path, temp_path, level, crop)
            return redirect(url_for('download_file', filename='stabilized_' + filename))
    return render_template('stabilize.html')

@app.route('/track', methods=['GET', 'POST'])
def track():
    if request.method == 'POST':
        file = request.files['file']
        if file and file.filename != '':
            filename = secure_filename(file.filename)
            input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            output_path = os.path.join(app.config['UPLOAD_FOLDER'], 'tracked_' + filename)
            file.save(input_path)
            process_tracking(input_path, output_path)
            return redirect(url_for('download_file', filename='tracked_' + filename))
    return render_template('track.html')

@app.route('/noise', methods=['GET', 'POST'])
def noise():
    if request.method == 'POST':
        file = request.files['file']
        if file and file.filename != '':
            filename = secure_filename(file.filename)
            input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            output_path = os.path.join(app.config['UPLOAD_FOLDER'], 'denoised_' + filename)
            file.save(input_path)
            process_noise_reduction(input_path, output_path)
            return redirect(url_for('download_file', filename='denoised_' + filename))
    return render_template('noise.html')

@app.route('/watermark', methods=['GET', 'POST'])
def watermark():
    if request.method == 'POST':
        file = request.files['file']
        text = request.form.get('text', 'Watermark')
        if file and file.filename != '':
            filename = secure_filename(file.filename)
            input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            output_path = os.path.join(app.config['UPLOAD_FOLDER'], 'watermarked_' + filename)
            file.save(input_path)
            process_watermark(input_path, output_path, text)
            return redirect(url_for('download_file', filename='watermarked_' + filename))
    return render_template('watermark.html')

@app.route('/gif', methods=['GET', 'POST'])
def gif():
    if request.method == 'POST':
        file = request.files['file']
        if file and file.filename != '':
            filename = secure_filename(file.filename)
            base_name, _ = os.path.splitext(filename)
            input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            output_path = os.path.join(app.config['UPLOAD_FOLDER'], base_name + '.gif')
            file.save(input_path)
            process_gif(input_path, output_path)
            return redirect(url_for('download_file', filename=base_name + '.gif'))
    return render_template('gif.html')

@app.route('/downloads/<filename>')
def download_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename, as_attachment=True)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)