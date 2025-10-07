import os
from flask import Flask, render_template, request, send_file, jsonify
from werkzeug.utils import secure_filename
import tempfile
import shutil
from datetime import datetime
from pdf2image import convert_from_path
import subprocess
from PIL import Image

app = Flask(__name__)

# Configuration
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['OUTPUT_FOLDER'] = 'output'
app.config['TEMP_FOLDER'] = 'temp'
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB limit
app.config['ALLOWED_EXTENSIONS'] = {'pdf'}

# Default video parameters
DEFAULT_PAGE_DURATION = 5  # seconds per page
DEFAULT_VIDEO_BITRATE = '5000k'
DEFAULT_RESOLUTION = '1920x1080'

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def convert_pdf_to_video(pdf_path, output_filename, page_duration=DEFAULT_PAGE_DURATION):
    """Convert PDF to Full HD video"""
    temp_dir = tempfile.mkdtemp(dir=app.config['TEMP_FOLDER'])

    try:
        # Convert PDF pages to images
        images = convert_from_path(pdf_path, dpi=150)

        # Resize images to Full HD and save
        image_paths = []
        for i, image in enumerate(images):
            # Create Full HD image with white background
            full_hd = Image.new('RGB', (1920, 1080), 'white')

            # Resize image to fit within 1920x1080 maintaining aspect ratio
            image.thumbnail((1920, 1080), Image.LANCZOS)

            # Center image on Full HD canvas
            x = (1920 - image.width) // 2
            y = (1080 - image.height) // 2
            full_hd.paste(image, (x, y))

            # Save image
            image_path = os.path.join(temp_dir, f'page_{i:04d}.png')
            full_hd.save(image_path)
            image_paths.append(image_path)

        # Create video using FFmpeg
        output_path = os.path.join(app.config['OUTPUT_FOLDER'], output_filename)
        pattern_path = os.path.join(temp_dir, 'page_%04d.png')

        # FFmpeg command
        cmd = [
            'ffmpeg',
            '-framerate', f'1/{page_duration}',
            '-i', pattern_path,
            '-c:v', 'libx264',
            '-pix_fmt', 'yuv420p',
            '-b:v', DEFAULT_VIDEO_BITRATE,
            '-y',
            output_path
        ]

        subprocess.run(cmd, check=True, capture_output=True)

        return output_path

    finally:
        # Clean up temporary files
        shutil.rmtree(temp_dir, ignore_errors=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400

    file = request.files['file']

    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400

    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. Only PDF files are allowed'}), 400

    try:
        # Save uploaded file
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        base_name = os.path.splitext(filename)[0]

        upload_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(upload_path)

        # Get optional parameters
        page_duration = int(request.form.get('duration', DEFAULT_PAGE_DURATION))

        # Convert PDF to video
        output_filename = f"{base_name}_{timestamp}.mp4"
        output_path = convert_pdf_to_video(upload_path, output_filename, page_duration)

        # Clean up uploaded PDF
        os.remove(upload_path)

        return jsonify({
            'success': True,
            'filename': output_filename,
            'download_url': f'/download/{output_filename}'
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/download/<filename>')
def download_file(filename):
    file_path = os.path.join(app.config['OUTPUT_FOLDER'], filename)
    if os.path.exists(file_path):
        return send_file(file_path, as_attachment=True)
    return jsonify({'error': 'File not found'}), 404

if __name__ == '__main__':
    # Ensure required folders exist
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)
    os.makedirs(app.config['TEMP_FOLDER'], exist_ok=True)

    app.run(debug=True, host='0.0.0.0', port=5000)
