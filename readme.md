# Waste Classification AI

Aplikasi web berbasis Machine Learning untuk mengklasifikasikan jenis sampah ke dalam 9 kategori berbeda. Proyek ini dibangun menggunakan arsitektur **MobileNetV2** (Transfer Learning) dengan TensorFlow/Keras untuk pemrosesan model, dan **Streamlit** untuk antarmuka pengguna interaktif.

## Deskripsi Proyek
Tujuan utama dari proyek ini adalah memanfaatkan *Deep Learning* untuk mengenali dan memilah sampah berdasarkan gambar. Model telah dilatih menggunakan dataset gambar sampah dan mampu mengenali kelas-kelas berikut:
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
- **TensorFlow / Keras** (Pembuatan dan pelatihan model)
- **Streamlit** (Pengembangan antarmuka web)
- **Pillow / NumPy** (Pemrosesan gambar)
- **Matplotlib / Seaborn** (Visualisasi data dan evaluasi)

## Struktur Direktori
```text
├── app.py                      # Skrip utama untuk menjalankan web Streamlit
├── klasifikasiSampah.ipynb     # Jupyter Notebook berisi proses training dan evaluasi model
├── model_sampah.h5             # Model Deep Learning yang telah dilatih
├── requirements.txt            # Daftar dependensi library Python
├── README.md                   # Dokumentasi proyek
└── .gitignore                  # Konfigurasi file yang diabaikan oleh Git