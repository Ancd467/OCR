from flask import Flask, render_template, request, jsonify, send_from_directory
from models.ocr_processor import OCRProcessor
import base64
import io
from PIL import Image
import os
import json

# Initialize Flask app
app = Flask(__name__, static_folder='static')

# Configuration
RESULT_FOLDER = 'static/results'
CSV_FILE_PATH = "C:/Users/Yuval/Downloads/OCR/paper/Product.csv"  # Ensure this is correct

# Initialize OCRProcessor
ocr_processor = OCRProcessor(csv_file_path=CSV_FILE_PATH, result_folder=RESULT_FOLDER)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/capture', methods=['POST'])
def capture():
    data = request.get_json()
    image_data = data.get('image')

    if not image_data:
        return jsonify({"error": "No image data provided"}), 400

    # Decode Base64 image
    image_data = image_data.split(',')[1]  # Remove metadata part of the Base64 string
    img_bytes = base64.b64decode(image_data)
    img = Image.open(io.BytesIO(img_bytes))

    # Process the image using OCRProcessor
    ocr_result, processed_img_filename, match_counts = ocr_processor.process_image(img)

    if ocr_result == "Failed to load CSV":
        return jsonify({"error": "CSV file loading failed"}), 500

    # Return result
    return jsonify({
        'result': ocr_result,
        'image_url': processed_img_filename,
        'match_counts': match_counts
    })

@app.route('/static/results/<filename>')
def serve_file(filename):
    return send_from_directory(RESULT_FOLDER, filename)

@app.route('/result')
def result():
    result = request.args.get('result', 'No result')
    image_url = request.args.get('image_url', '')
    match_counts = request.args.get('match_counts', '{}')
    match_counts = json.loads(match_counts)

    return render_template('result.html', result=result, image_url=image_url, match_counts=match_counts)

if __name__ == '__main__':
    app.run(debug=True)
