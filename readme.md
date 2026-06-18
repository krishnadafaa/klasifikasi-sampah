# Waste Classification AI

Aplikasi web berbasis Machine Learning untuk mengklasifikasikan jenis sampah ke dalam 9 kategori berbeda. Proyek ini dibangun menggunakan arsitektur **MobileNetV2** (Transfer Learning) dengan TensorFlow/Keras untuk pemodelan, dan **Streamlit** untuk antarmuka pengguna interaktif.

## Deskripsi Proyek
Tujuan utama dari proyek ini adalah memanfaatkan *Deep Learning* untuk mengenali dan memilah sampah berdasarkan gambar. Model telah dilatih menggunakan dataset *RealWaste* dan mampu memprediksi kelas-kelas berikut:
- Cardboard
- Food Organics
- Glass
- Metal
- Miscellaneous Trash
- Paper
- Plastic
- Textile Trash
- Vegetation

## Teknologi yang Digunakan
- **Python 3.10**
- **TensorFlow / Keras** (Arsitektur Model & Pelatihan)
- **Streamlit** (Pengembangan Antarmuka Web)
- **Pillow & NumPy** (Pemrosesan Gambar)
- **Matplotlib & Seaborn** (Visualisasi Evaluasi Model)

## Struktur Repositori
Berikut adalah file utama yang disertakan dalam repositori ini:

```text
├── app.py                           # Skrip utama untuk menjalankan web Streamlit
├── klasifikasiSampah.ipynb          # Notebook berisi proses EDA, preprocessing, dan training
├── model_klasifikasi_sampah.h5      # Model Deep Learning yang telah dilatih dan siap pakai
├── .gitignore                       # Konfigurasi file yang tidak diunggah ke repositori
└── readme.md                        # Dokumentasi proyek