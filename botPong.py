import os
import json
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters
from processor import generate_ai_response, hapus_ingatan
from database import simpan_ke_sheet
import google.generativeai as genai

basedir = os.path.abspath(os.path.dirname(__file__))
env_path = os.path.join(basedir, '.env')
load_dotenv(env_path)

TELE_TOKEN = os.getenv('TELEGRAM_TOKEN')

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    nomor_user = str(update.message.from_user.id) 
    nama_user = update.message.from_user.full_name
    teks_user = update.message.text

    print(f"{nama_user}: {teks_user}")

    balasan = generate_ai_response(nomor_user, teks_user)
    
    if '"status": "ORDER_FINAL"' in balasan:
        try:
            start_idx = balasan.find('{')
            end_idx = balasan.rfind('}') + 1
            json_str = balasan[start_idx:end_idx]
            data_order = json.loads(json_str)
            
            raw_pesanan = data_order.get('pesanan', '')
            
            if isinstance(raw_pesanan, str):
                items = raw_pesanan.split(',')
                list_rapi = []
                for i, item in enumerate(items, 1):
                    bersih = item.strip() 
                    if bersih:
                        list_rapi.append(f"{i}. {bersih}")
                
                pesanan_final = "\n".join(list_rapi)
            else:
                pesanan_final = raw_pesanan

            catatan_kirim = data_order.get('catatan', '-')
            no_telepon = data_order.get('telepon', '-')

            sukses = simpan_ke_sheet(
                nomor_user, 
                nama_user, 
                pesanan_final,  
                data_order.get('total'), 
                data_order.get('alamat'),
                catatan_kirim, no_telepon
            )
            if sukses:
                balasan_clean = balasan[:start_idx].strip()
                balasan = f"{balasan_clean}\n\n Pesanan Berhasil Dicatat!\nMohon ditunggu ya kak."

                hapus_ingatan(nomor_user)
                print("Auto reset memori {nama_user} berhasil.")
            else:
                balasan += "\n\n(Gagal simpan ke database, mohon screenshot chat ini ke admin: 08xxxxxx)"

        except Exception as e:
            print(f"Gagal memproses JSON: {e}")

    print(f"Bot: {balasan}")
    await update.message.reply_text(balasan)

if __name__ == '__main__':
    if not TELE_TOKEN:
        print("ERROR: TELEGRAM_TOKEN tidak ditemukan di .env!")
    else:
        print("BotPong Aktif...")
        application = ApplicationBuilder().token(TELE_TOKEN).build()
        application.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
        application.run_polling()