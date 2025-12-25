# 🖐️ AI Hand Gesture Controller

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![OpenCV](https://img.shields.io/badge/Library-OpenCV-green)
![MediaPipe](https://img.shields.io/badge/Library-MediaPipe-orange)

Project ini adalah aplikasi **Computer Vision** sederhana namun canggih yang memungkinkan kamu mengontrol antarmuka menggunakan gerakan tangan (Hand Gestures) secara real-time melalui webcam.

Menggunakan kekuatan **Google MediaPipe** untuk pelacakan tangan yang presisi dan **OpenCV** untuk pemrosesan citra.

## 📸 Demo
*(Disini kamu harus menaruh GIF atau Screenshot saat program dijalankan agar orang langsung paham!)*
## 🚀 Fitur
Mendeteksi gesture tangan dan menerjemahkannya menjadi perintah:
* 🖐 **5 Jari Terbuka:** `Swipe Up`
* 👍 **Jempol Saja:** `Swipe Down`
* ✌️ **Telunjuk & Tengah:** `Swipe Right`
* 👆 **Telunjuk Saja:** `Swipe Left`

## 🛠️ Instalasi

1. **Clone repository ini**
   ```bash
   git clone [https://github.com/username-kamu/Touchless-Interface-Py.git](https://github.com/username-kamu/Touchless-Interface-Py.git)
   cd Touchless-Interface-Py

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan Program**
   ```bash
   python gesturecontrol.py
   ```

## 🧠 Cara Kerja
Script ini bekerja dengan langkah-langkah berikut:
1. Mengakses webcam secara otomatis.
2. Menggunakan MediaPipe Hands untuk mendeteksi 21 titik landmark pada tangan.
3. Menghitung posisi ujung jari (`TIP`) relatif terhadap pangkal jari (`MCP`).
4. Menggunakan logika `if-else` untuk menentukan gesture berdasarkan kombinasi jari yang terangkat.

## 🤝 Kontribusi
Silakan fork repository ini dan buat Pull Request jika kamu ingin menambahkan gesture baru!

---
Made with ❤️ by [Nama Kamu]