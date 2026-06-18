import streamlit as st
import tensorflow as tf
from PIL import Image
import numpy as np

st.set_page_config(page_title="klasifikasi sampah")
st.title("Aplikasi Klasifikasi Sampah")
st.write("Unggah foto sampah, lalu Ai akan menebak jenisnya")

@st.cache_resource
def load_model():
    return tf.keras.models.load_model('model_klasifikasi_sampah_terbaik.h5')

model = load_model()

Class_names = ['Cardboard', 'Food Organics', 'Glass', 'Metal', 'Miscellaneous Trash', 'Paper', 'Plastic', 'Textile Trash', 'Vegetation']

uploaded_file = st.file_uploader("Masukan foto sampah anda", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="gambar yang di unggah", use_container_width=True)
    
    
    img_resized = image.resize((150,150))
    img_array = tf.expand_dims(img_resized, 0)
    predictions = model.predict(img_array)
        
    predicted_index= np.argmax(predictions[0])
    predicted_class= Class_names[predicted_index]
    confidence = np.max(predictions[0]) * 100

    st.success(f"**hasil Tebakan :** {predicted_class}")
    st.info(f"**Confidence :** {confidence:.2f}%")
