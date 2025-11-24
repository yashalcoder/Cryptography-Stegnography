import streamlit as st
from PIL import Image
from crypto.aes import encrypt, decrypt
from stego import image_stego

st.set_page_config(page_title="Hybrid Stego-Crypto Tool", layout="centered")
st.title("🔐 Hybrid Steganography + Cryptography Tool")

menu = ["Encrypt & Hide", "Extract & Decrypt"]
choice = st.sidebar.selectbox("Select Module", menu)

if choice == "Encrypt & Hide":
    st.header("Step 1: Enter text to encrypt & hide")
    message = st.text_area("Enter Text")
    password = st.text_input("Enter Password", type="password")
    cover_file = st.file_uploader("Select Cover Image", type=["png"])

    if st.button("Encrypt & Hide"):
        if message and password and cover_file:
            cover_img = Image.open(cover_file)
            encrypted_data = encrypt(message, password)
            output_path = "stego_image.png"
            image_stego.hide_data_in_image(cover_img, encrypted_data, output_path)
            st.success(f"✅ Data hidden successfully! Saved as {output_path}")
            st.image(output_path, caption="Stego Image", use_container_width=True)
        else:
            st.warning("Please fill all fields and select a cover image.")

elif choice == "Extract & Decrypt":
    st.header("Step 2: Extract & Decrypt")
    stego_file = st.file_uploader("Select Stego Image", type=["png"])
    password = st.text_input("Enter Password", type="password", key="extract_pw")

    if st.button("Extract & Decrypt"):
        if stego_file and password:
            try:
                stego_img = Image.open(stego_file)
                # Extract data (length is automatically read from image)
                extracted_bytes = image_stego.extract_data_from_image(stego_img)
                plaintext = decrypt(extracted_bytes, password)
                st.success("✅ Extraction & Decryption Done!")
                st.write("Decrypted Text:")
                st.text(plaintext.decode('utf-8'))
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.error("Make sure you selected the correct stego image and entered the correct password.")
        else:
            st.warning("Please select stego image and enter password.")