import streamlit as st
from PIL import Image
from model import generate_caption

st.set_page_config(page_title="AI Image Caption Generator")

st.title("AI Image Caption Generator")

uploaded_file = st.file_uploader("Upload an image", type=["jpg","png","jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image")

    if st.button("Generate Caption"):
        caption = generate_caption(image)
        st.success(caption)
