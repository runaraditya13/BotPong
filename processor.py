import google.generativeai as genai
import os
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv
from config import SYSTEM_INSTRUCTION
from google.api_core.exceptions import ResourceExhausted

basedir = os.path.abspath(os.path.dirname(__file__))
env_path = os.path.join(basedir, '.env')
load_dotenv(env_path)

GEMINI_KEY = os.getenv('GOOGLE_API_KEY')
genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel("models/gemini-2.5-flash") 

user_history = {}

def cek_jam_operasional():
    utc_now = datetime.now(timezone.utc)
    sekarang = utc_now + timedelta(hours=7)
    hari = sekarang.weekday()
    jam = sekarang.hour

    print(f"[DEBUG] Jam Server (WIB): {sekarang.strftime('%H:%M')}")

    if hari == 6: 
        return False, "LIBUR", "Waduh, Tempongin libur tiap Minggu kak. Besok lagi ya! 😊"
    if not (10 <= jam < 19): 
        return False, "TUTUP", "Halo! Tempongin tutup (Buka 10-19). Chat lagi besok ya! 🌙"
    if not (12 <= jam < 17): 
        return False, "NO_DELIVERY", "Resto buka, tapi DELIVERY baru mulai jam 12.00 - 17.00 ya kak. ⏰"

    return True, "BUKA", ""

def format_history(user_id):
    """Mengubah list history menjadi teks percakapan"""
    if user_id not in user_history:
        return ""
    
    recent_chats = user_history[user_id][-10:] 
    return "\n".join(recent_chats)

def hapus_ingatan(user_id):
    user_id = str(user_id)
    if user_id in user_history:
        del user_history[user_id]
        print(f"Memori user {user_id} telah dibersihkan.")

def generate_ai_response(user_id, pesan_user):
    user_id = str(user_id)
    is_open, status_text, sapaan_status = cek_jam_operasional()
    if user_id not in user_history:
        user_history[user_id] = []
        kunci_order = ['pesan', 'beli', 'order', 'antar']
        if not is_open and any(x in pesan_user.lower() for x in kunci_order):
            return sapaan_status

    riwayat_chat = format_history(user_id)
    
    final_prompt = f"""
{SYSTEM_INSTRUCTION}

[STATUS SAAT INI: {status_text}]
KONTEKS TAMBAHAN:
- Jika user memisahkan chat (misal chat 1: menu, chat 2: alamat), GABUNGKAN informasinya dari riwayat chat di bawah.
- Jika data sudah lengkap (Menu + Alamat), HITUNG TOTAL lalu konfirmasi.
- Jika user bilang "oke/siap" setelah konfirmasi total, KELUARKAN JSON.

RIWAYAT CHAT SEBELUMNYA:
{riwayat_chat}

CHAT BARU USER:
User: {pesan_user}
Bot:
"""

    try:
        response = model.generate_content(final_prompt)
        teks_balasan = response.text.strip()
        
        user_history[user_id].append(f"User: {pesan_user}")
        user_history[user_id].append(f"Bot: {teks_balasan}")
        
        return teks_balasan

    except ResourceExhausted:
        print("Kuota Gemini Habis.")
        return "Waduh, antrean chat penuh (Server Busy). Coba 1 menit lagi ya kak! 🙏, atau kalo Urgent silahkan chat: 08xxxxxx"
    except Exception as e:
        print(f"Error Gemini: {e}")
        return "Maaf, BotPong lagi error dikit. Coba ketik ulang ya."