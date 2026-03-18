import os
from PIL import Image, ImageEnhance, ImageFilter, ImageDraw
import numpy as np
import pandas as pd
from rapidfuzz import fuzz, process
import time
import pytesseract

# # Set the tesseract_cmd to the location of Tesseract executable
# pytesseract.pytesseract.tesseract_cmd = "C:/Program Files/Tesseract-OCR/tesseract.exe"

# class OCRProcessor:
#     def __init__(self, csv_file_path, result_folder):
#         self.csv_file_path = csv_file_path
#         self.result_folder = result_folder

#         # Ensure the result folder exists
#         os.makedirs(self.result_folder, exist_ok=True)

#     def normalize_text(self, text):
#         """Normalize text for OCR and CSV matching."""
#         return "".join(char for char in text.upper() if char.isalnum() or char.isspace()).strip()

#     def preprocess_image(self, image):
#         """Preprocess the image to enhance text for OCR."""
#         # Resize image to increase text resolution
#         img = image.resize((int(image.width * 1.5), int(image.height * 1.5)), Image.LANCZOS)

#         # Convert to grayscale
#         gray_img = img.convert('L')

#         # Apply adaptive thresholding for better text contrast
#         threshold_img = gray_img.point(lambda p: p > 150 and 255)

#         # Enhance contrast and brightness
#         contrast_img = ImageEnhance.Contrast(threshold_img).enhance(2.0)
#         brightness_img = ImageEnhance.Brightness(contrast_img).enhance(1.2)

#         # Sharpen image
#         sharpened_img = brightness_img.filter(ImageFilter.UnsharpMask(radius=2, percent=150))

#         # Apply median filter to denoise
#         denoised_img = sharpened_img.filter(ImageFilter.MedianFilter(size=3))

#         return denoised_img

#     def crop_text_regions(self, image):
#         """Detect text boxes, crop regions with text and return the cropped images."""
#         boxes = pytesseract.image_to_boxes(image)
#         cropped_images = []
#         img_width, img_height = image.size

#         for box in boxes.splitlines():
#             b = box.split()
#             x, y, w, h = int(b[1]), int(b[2]), int(b[3]), int(b[4])
#             cropped_img = image.crop((x, img_height - h, w, img_height - y))
#             cropped_images.append(cropped_img)

#         return cropped_images

#     from PIL import ImageDraw

# def draw_boxes_around_text(self, image):
#     """Detect text boxes and draw them around the detected text."""
#     # Use Tesseract to get bounding boxes
#     boxes = pytesseract.image_to_boxes(image)
#     draw = ImageDraw.Draw(image)
    
#     for box in boxes.splitlines():
#         b = box.split()
#         x, y, w, h = int(b[1]), int(b[2]), int(b[3]), int(b[4])
        
#         # Draw a rectangle by drawing lines for all four sides (for custom width)
#         draw.line([(x, image.height - y), (x, image.height - h)], fill="red", width=2)  # Left line
#         draw.line([(x, image.height - y), (w, image.height - y)], fill="red", width=2)  # Top line
#         draw.line([(w, image.height - y), (w, image.height - h)], fill="red", width=2)  # Right line
#         draw.line([(x, image.height - h), (w, image.height - h)], fill="red", width=2)  # Bottom line
    
#     return image



#     def process_image(self, image):
#         """Process the image and perform OCR using pytesseract with enhanced accuracy."""
#         # Preprocess the image
#         denoised_img = self.preprocess_image(image.copy())

#         # Draw bounding boxes around detected text
#         img_with_boxes = self.draw_boxes_around_text(denoised_img.copy())

#         # Crop regions containing text
#         cropped_images = self.crop_text_regions(denoised_img)

#         # Perform OCR on each cropped region and aggregate results
#         aggregated_text = ""
#         for cropped_img in cropped_images:
#             try:
#                 text_from_cropped_img = pytesseract.image_to_string(cropped_img, config='--oem 3 --psm 6')
#                 aggregated_text += " " + text_from_cropped_img.strip()
#             except Exception as e:
#                 print(f"Error in OCR on cropped region: {e}")

#         # Normalize and split OCR result
#         normalized_text = self.normalize_text(aggregated_text)
#         ocr_words = normalized_text.split()

#         # Load and match CSV data
#         try:
#             csv_data = pd.read_csv(self.csv_file_path)
#             csv_products = [self.normalize_text(product) for product in csv_data['Product'].tolist()]
#         except Exception as e:
#             print(f"Error loading CSV file: {e}")
#             return "Failed to load CSV", None, {}

#         # Match OCR words with products from CSV using fuzzy matching
#         match_counts = {}
#         for word in ocr_words:
#             matches = process.extract(word, csv_products, scorer=fuzz.ratio, limit=3)
#             for match in matches:
#                 best_match, score, _ = match
#                 if score >= 90:
#                     match_counts[best_match] = match_counts.get(best_match, 0) + 1

#         # Save processed image with bounding boxes
#         timestamp = int(time.time())
#         processed_img_filename = f'processed_image_{timestamp}.jpg'
#         processed_img_path = os.path.join(self.result_folder, processed_img_filename)
#         img_with_boxes.save(processed_img_path)

        # return aggregated_text if aggregated_text else "No text found", processed_img_filename, match_counts
import os
from PIL import Image, ImageEnhance, ImageFilter, ImageDraw
import pandas as pd
from rapidfuzz import fuzz, process
import time
import pytesseract

class OCRProcessor:
    def __init__(self, csv_file_path, result_folder):
        self.csv_file_path = csv_file_path
        self.result_folder = result_folder

        # Ensure the result folder exists
        os.makedirs(self.result_folder, exist_ok=True)

    def normalize_text(self, text):
        """Normalize text for OCR and CSV matching."""
        return "".join(char for char in text.upper() if char.isalnum() or char.isspace()).strip()

    def preprocess_image(self, image):
        """Preprocess the image to enhance text for OCR."""
        img = image.resize((int(image.width * 1.5), int(image.height * 1.5)), Image.LANCZOS)
        gray_img = img.convert('L')
        threshold_img = gray_img.point(lambda p: p > 150 and 255)
        contrast_img = ImageEnhance.Contrast(threshold_img).enhance(2.0)
        brightness_img = ImageEnhance.Brightness(contrast_img).enhance(1.2)
        sharpened_img = brightness_img.filter(ImageFilter.UnsharpMask(radius=2, percent=150))
        denoised_img = sharpened_img.filter(ImageFilter.MedianFilter(size=3))
        return denoised_img

    def draw_boxes_around_text(self, image):
        """Draw bounding boxes around detected text regions."""
        try:
            boxes = pytesseract.image_to_boxes(image)
            draw = ImageDraw.Draw(image)
            for box in boxes.splitlines():
                b = box.split()
                x, y, w, h = int(b[1]), int(b[2]), int(b[3]), int(b[4])
                draw.rectangle([(x, image.height - y), (w, image.height - h)], outline="red", width=2)
        except Exception as e:
            print(f"Error in draw_boxes_around_text: {e}")
        return image

    def crop_text_regions(self, image):
        """Detect text regions and crop them."""
        try:
            boxes = pytesseract.image_to_boxes(image)
            cropped_images = []
            img_width, img_height = image.size

            for box in boxes.splitlines():
                b = box.split()
                x, y, w, h = int(b[1]), int(b[2]), int(b[3]), int(b[4])
                cropped_img = image.crop((x, img_height - h, w, img_height - y))
                cropped_images.append(cropped_img)
            return cropped_images
        except Exception as e:
            print(f"Error in crop_text_regions: {e}")
            return []

    def process_image(self, image):
        """Main processing pipeline."""
        try:
            print("Starting image processing...")
            denoised_img = self.preprocess_image(image)
            img_with_boxes = self.draw_boxes_around_text(denoised_img.copy())
            cropped_images = self.crop_text_regions(denoised_img)

            best_text = ""
            for cropped_img in cropped_images:
                try:
                    text_from_cropped_img = pytesseract.image_to_string(cropped_img, config='--oem 3 --psm 6')
                    if len(text_from_cropped_img) > len(best_text):
                        best_text = text_from_cropped_img
                except Exception as e:
                    print(f"Error in OCR on cropped region: {e}")

            print(f"OCR Result: {best_text}")

            normalized_text = self.normalize_text(best_text)
            ocr_words = normalized_text.split()

            try:
                csv_data = pd.read_csv(self.csv_file_path)
                csv_products = [self.normalize_text(product) for product in csv_data['Product'].tolist()]
            except Exception as e:
                print(f"Error loading CSV file: {e}")
                return "Failed to load CSV", None, {}

            match_counts = {}
            for word in ocr_words:
                matches = process.extract(word, csv_products, scorer=fuzz.ratio, limit=3)
                for match in matches:
                    best_match, score, _ = match
                    if score >= 90:
                        match_counts[best_match] = match_counts.get(best_match, 0) + 1

            timestamp = int(time.time())
            processed_img_filename = f'processed_image_{timestamp}.jpg'

            processed_img_path = os.path.join(self.result_folder, processed_img_filename)
            img_with_boxes.save(processed_img_path)

            return best_text if best_text else "No text found", processed_img_filename, match_counts
        except Exception as e:
            print(f"Error in process_image: {e}")
            return "Processing failed", None, {}



