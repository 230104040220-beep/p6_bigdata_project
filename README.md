# 🏙️ Real-Time Smart City Mobility Analytics
> **Large-Scale Data Visualization with Spark Streaming & Streamlit**

Proyek ini adalah sistem analitik transportasi cerdas yang memproses ribuan data perjalanan (*trip data*) secara real-time. Menggunakan arsitektur modern Big Data untuk menangani skalabilitas dan kecepatan data (Velocity).

---

## 🚀 Fitur Utama
- **Real-Time Streaming**: Memproses data JSON yang masuk secara terus-menerus menggunakan Apache Spark.
- **Window Aggregation**: Mengelompokkan data per menit untuk melihat tren lalu lintas tanpa membebani memori.
- **Data Downsampling**: Teknik visualisasi efisien untuk menampilkan data skala besar pada Dashboard Streamlit.
- **Parquet Data Lake**: Penyimpanan data yang dioptimalkan untuk performa query cepat.

---

## 🏗️ Arsitektur Sistem
Sistem ini terdiri dari tiga komponen utama yang bekerja secara sinkron:
1. **Data Generator**: Simulasi pengiriman data taksi/transportasi (JSON).
2. **Spark Streaming**: Engine pemroses yang melakukan transformasi dan menyimpan data ke Parquet.
3. **Streamlit Dashboard**: Antarmuka visual untuk monitoring metrik operasional dan strategis.



---

## 🛠️ Teknologi yang Digunakan
* **Bahasa**: Python 3.x
* **Processing**: Apache Spark (PySpark)
* **Storage**: Parquet (Columnar Storage)
* **Visualization**: Streamlit
* **Environment**: Linux/WSL (Remote Development)

---

## 🏁 Cara Menjalankan

### 1. Persiapan Folder
Pastikan struktur folder output tersedia:
```bash
mkdir -p data/input/trips data/output/trip_results data/checkpoint
