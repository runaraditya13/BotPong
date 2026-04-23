from database import simpan_ke_sheet

print("Sedang mencoba menulis ke Google Sheet...")

sukses = simpan_ke_sheet(
    tele_id="12345TEST", 
    nama="Tes Manual Admin", 
    orderan="Nasi Tempong Ayam", 
    total="19.000", 
    alamat="Jalan Percobaan No. 1"
)

if sukses:
    print("BERHASIL! Cek Google Sheet kamu sekarang.")
else:
    print("GAGAL! Ada masalah di file database.py atau izin akses.")