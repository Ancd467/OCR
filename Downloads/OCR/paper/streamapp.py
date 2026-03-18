import streamlit as st
# from models.PyTesseractapp import OCRProcessor
from models.ocr_processor import OCRProcessor
import base64
import io
from PIL import Image
import os
import json

# Configuration
RESULT_FOLDER = 'static/results'
CSV_FILE_PATH = "C:/Users/Yuval/Downloads/OCR/paper/Product.csv"  # Ensure this is correct

# Initialize OCRProcessor
ocr_processor = OCRProcessor(csv_file_path=CSV_FILE_PATH, result_folder=RESULT_FOLDER)

# Streamlit App
st.title("OCR Processor App")

# Sidebar
st.sidebar.title("Options")
st.sidebar.markdown("Upload an image and process it for OCR")

import streamlit as st

# Function to set webcam frame size using custom CSS
# def set_frame_size(frame_type):
#     if frame_type == 'Rectangle':
#         st.markdown(
#             """
#             <style>
#             .stCameraInput .stVideo {
#                 width: 800px;
#                 height: 400px;
#             }
#             </style>
#             """, unsafe_allow_html=True)
#     elif frame_type == 'Square':
#         st.markdown(
#             """
#             <style>
#             .stCameraInput .stVideo {
#                 width: 500px;
#                 height: 500px;
#             }
#             </style>
#             """, unsafe_allow_html=True)
#     elif frame_type == 'Circle':
#         st.markdown(
#             """
#             <style>
#             .stCameraInput .stVideo {
#                 width: 500px;
#                 height: 500px;
#                 border-radius: 50%;
#                 object-fit: cover;
#             }
#             </style>
#             """, unsafe_allow_html=True)

# Create two columns: one for buttons and one for webcam
# col1, col2 = st.columns([1, 3])

# with col1:
#     # Display buttons to switch between frame sizes
#     frame_type = st.radio("Choose Frame Size", ['Rectangle', 'Square', 'Circle'], index=0)
#     if frame_type:
#         set_frame_size(frame_type)

# with col2:
#     # Display the webcam input
#     image = st.camera_input("Take a picture")

#     if image:
#         st.image(image)


# Upload Image
uploaded_file = st.file_uploader("Upload an image file", type=["jpg", "jpeg", "png"])
# uploaded_file = st.camera_input("Take a picture")
# uploaded_file = image
if uploaded_file:
    # Decode and process the uploaded image
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    # Process image using OCRProcessor
    if st.button("Process Image"):
        with st.spinner("Processing..."):
            ocr_result, processed_img_filename, match_counts = ocr_processor.process_image(image)

            if ocr_result == "Failed to load CSV":
                st.error("CSV file loading failed")
            else:
                # Display results
                st.success("OCR Processing Completed!")
                st.subheader("OCR Result:")
                st.text(ocr_result)

                # Display processed image
                processed_img_path = os.path.join(RESULT_FOLDER, processed_img_filename)
                if os.path.exists(processed_img_path):
                    st.image(processed_img_path, caption="Processed Image", use_column_width=True)

                # Display match counts
                st.subheader("Match Counts:")
                st.json(match_counts)
else:
    st.info("Please upload an image file to get started.")
    print("Please upload an image file to get started.")

# Streamlit doesn't require `app.run` as it runs automatically when the script is executed.
