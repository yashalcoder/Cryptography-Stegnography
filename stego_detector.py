import streamlit as st
from PIL import Image
import numpy as np

def detect_lsb_noise(image):
    """Check LSB noise level to detect hidden data."""
    arr = np.array(image)
    
    if len(arr.shape) == 3:  # RGB image
        lsb = arr & 1
        uniformity = np.mean(lsb)
    else:  # Grayscale
        lsb = arr & 1
        uniformity = np.mean(lsb)
    
    # If uniformity is around 0.5 → likely random/encrypted bits hidden
    return uniformity

st.title("Stego Image Detector")

uploaded_file = st.file_uploader("Upload Image", type=["png", "jpg", "bmp"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)
    
    st.write("Analyzing image for hidden data...")
    noise_level = detect_lsb_noise(image)
    
    st.write(f"LSB Noise Level: {noise_level:.3f}")
    
    if 0.45 <= noise_level <= 0.55:
        st.warning("⚠️ Suspicious: Image may contain hidden data!")
    else:
        st.success("✅ No obvious hidden data detected.")
