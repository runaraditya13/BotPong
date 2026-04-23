# 🤖 BotPong - Tempongin AI Assistant

BotPong adalah *chatbot* Customer Service cerdas yang dirancang khusus untuk restoran **Tempongin**. Dibangun menggunakan **Python** dan otak AI dari **Google Gemini**, bot ini tidak hanya bisa mengobrol luwes dengan pelanggan, tapi juga memiliki logika bisnis restoran.

## ✨ Fitur Utama
- **Conversational AI:** Mampu melayani pelanggan dengan bahasa yang ramah, santai, dan interaktif menggunakan model Gemini Flash/Pro.
- **Smart Time Gatekeeper:** Mampu mendeteksi otomatis jam operasional restoran (10.00-19.00) dan jam khusus *delivery* (12.00-17.00). Bot akan menolak pesanan dengan sopan jika di luar jam tersebut.
- **Order Extraction:** AI secara otomatis mendeteksi pesanan menu dan alamat pelanggan, lalu merangkumnya menjadi format konfirmasi (`DEAL_ORDER`).
- **Database Ready:** Struktur kode sudah disiapkan untuk integrasi pencatatan otomatis ke Google Sheets.

## 🛠️ Teknologi yang Digunakan
- **Bahasa:** Python 3.x
- **AI Engine:** Google Generative AI (Gemini API)
- **Database (Simulasi/Draft):** Google Sheets API

## 📂 Struktur Proyek
```text
📦 BOT-TEMPONGIN
 ┣ 📜 botPong.py      # Script utama (Main Loop Chatbot)
 ┣ 📜 config.py       # Konfigurasi sistem dan variabel env
 ┣ 📜 database.py     # Logika koneksi ke database / Google Sheets
 ┣ 📜 processor.py    # Logika pemrosesan AI dan Prompting
 ┣ 📜 requirements.txt # Daftar library Python yang dibutuhkan
 ┗ 📜 .env            # (TIDAK DI-UPLOAD) File rahasia API Key
