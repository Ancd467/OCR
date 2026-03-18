import os
from PIL import Image, ImageEnhance, ImageFilter
import numpy as np
import pandas as pd
from rapidfuzz import fuzz, process
import time
import easyocr


class OCRProcessor:
    def __init__(self, csv_file_path, result_folder):
        self.csv_file_path = csv_file_path
        self.result_folder = result_folder
        self.reader = easyocr.Reader(['en'])

        # Ensure the result folder exists
        os.makedirs(self.result_folder, exist_ok=True)

    def normalize_text(self, text):
        """Normalize text for OCR and CSV matching."""
        return "".join(char for char in text.upper() if char.isalnum() or char.isspace()).strip()

    def process_image(self, image):
        """Process the image and perform OCR."""
        img = image.resize((800, 600), Image.LANCZOS)
        gray_img = img.convert('L')
        contrast_img = ImageEnhance.Contrast(gray_img).enhance(10.0)
        denoised_img = contrast_img.filter(ImageFilter.MedianFilter(size=3))

        # Try OCR on multiple rotations
        rotations = [0, 90, 180, 270]
        best_text = ""
        for angle in rotations:
            img_rotated = img.rotate(angle, expand=True)
            denoised_img_np_rotated = np.array(img_rotated)
            try:
                result = self.reader.readtext(denoised_img_np_rotated)
                text_from_image = " ".join([res[1] for res in result])
                if len(text_from_image) > len(best_text):
                    best_text = text_from_image
            except Exception as e:
                print(f"Error in OCR at {angle}°: {e}")

        # Normalize OCR result
        normalized_text = self.normalize_text(best_text)
        ocr_words = normalized_text.split()

        # Load CSV data
        try:
            csv_data = pd.read_csv(self.csv_file_path)
            csv_products = [self.normalize_text(product) for product in csv_data['Product'].tolist()]
        except Exception as e:
            print(f"Error loading CSV file: {e}")
            return "Failed to load CSV", None, {}

        # Match products from OCR with CSV products
        match_counts = {}
        for word in ocr_words:
            best_match, score, _ = process.extractOne(word, csv_products, scorer=fuzz.ratio)
            if score >= 85:  # High confidence
                match_counts[best_match] = match_counts.get(best_match, 0) + 1

        # Save processed image
        timestamp = int(time.time())
        processed_img_filename = f'processed_image_{timestamp}.jpg'
        processed_img_path = os.path.join(self.result_folder, processed_img_filename)
        denoised_img.save(processed_img_path)

        return best_text if best_text else "No text found", processed_img_filename, match_counts
