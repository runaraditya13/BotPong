from database import sheet

def reset_data():
    if sheet is None:
        print("Gagal koneksi ke database.")
        return

    print("Sedang menghapus semua data orderan (Header aman)...")
    
    try:
        jumlah_baris = len(sheet.get_all_values())
        
        if jumlah_baris > 1:
            sheet.batch_clear([f"A2:F{jumlah_baris}"])
            print("SUKSES! Sheet sudah bersih seperti baru.")
        else:
            print("Sheet sudah kosong kok, aman.")

    except Exception as e:
        print(f"Error saat reset: {e}")

if __name__ == "__main__":
    confirm = input("Yakin mau hapus semua data pesanan? (y/n): ")
    if confirm.lower() == 'y':
        reset_data()
    else:
        print("Batal.")