import gspread
import os
from google.oauth2.service_account import Credentials
from datetime import datetime, timedelta, timezone

sheet = None 
scope = ["https://www.googleapis.com/auth/spreadsheets", "https://www.googleapis.com/auth/drive"]

def get_sheet():
    try:
        base_path = os.path.dirname(__file__)
        json_path = os.path.join(base_path, "temponginbot-6f1cd10be58f.json") 
        
        creds = Credentials.from_service_account_file(json_path, scopes=scope)
        client = gspread.authorize(creds)
        

        return client.open("Orderan Tempongin").sheet1
    except Exception as e:
        print(f"Koneksi Sheet Gagal: {e}")
        return None

sheet = get_sheet()

def simpan_ke_sheet(tele_id, nama, orderan, total, alamat, catatan, telepon):
    global sheet
    
    if sheet is None:
        sheet = get_sheet()
        
    try:
        utc_now = datetime.now(timezone.utc)
        wib_now = utc_now + timedelta(hours=7)
        waktu = wib_now.strftime('%Y-%m-%d %H:%M:%S')
        
        if sheet:
            sheet.append_row([waktu, str(tele_id), nama, orderan, total, alamat, catatan, telepon])
            print(f"Data {nama} Masuk (Telp: {telepon})")
            return True
        else:
            return False
            
    except Exception as e:
        print(f"Error Simpan: {e}")
        return False