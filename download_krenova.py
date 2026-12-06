import os
import ssl
import json
import urllib.request
import pandas as pd

TARGET_DIR = r"c:\Users\Davy\Documents\ideessay\KRENOVA_2026_Semarang"
os.makedirs(TARGET_DIR, exist_ok=True)

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

# 1. Unduh dokumen PDF resmi KRENOVA 2026
drive_files = {
    "Buku_Panduan_KRENOVA_2026.pdf": "1aw2-qpI2oBLV10ZVGcoaHl9-qpmi2YKg",
    "Hasil_Seleksi_Administrasi_KRENOVA_2026.pdf": "1veiZQjBxFUKRRxDUypMi5VGCWnUKMrDE",
    "Pengumuman_Finalis_KRENOVA_2026.pdf": "1ytnG6alSB7CutGm96V1PvYcWxaWiJ0e0"
}

print("=== Mengunduh Dokumen Resmi KRENOVA 2026 ===")
for filename, fid in drive_files.items():
    dest_path = os.path.join(TARGET_DIR, filename)
    url = f"https://drive.google.com/uc?export=download&id={fid}"
    print(f"Downloading {filename}...")
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, context=ctx, timeout=60) as resp:
            content = resp.read()
            with open(dest_path, 'wb') as f:
                f.write(content)
            print(f"  -> Berhasil ({len(content)} bytes)")
    except Exception as e:
        print(f"  -> Gagal: {e}")

# 2. Mengambil data peserta KRENOVA 2026 dari Google Sheets API resmi
print("\n=== Mengambil Rekap Ide Inovasi KRENOVA 2026 ===")
API_KEY = 'AIzaSyBIzlR4Y-n7t3mAiBhh8yWsxx4fMDNKvhA'
sid = '1x5vB3VSnkbWpADCoDRly1htcpuN7wde5IzL8u5gS2B0'
sheet_url = f"https://sheets.googleapis.com/v4/spreadsheets/{sid}/values/'Form%20Responses%201'!A:Z?key={API_KEY}"

try:
    req = urllib.request.Request(sheet_url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
        res = json.loads(resp.read().decode('utf-8'))
        rows = res.get('values', [])
        
    if rows:
        header = rows[0]
        records = []
        for i, row in enumerate(rows[1:], 1):
            record = {
                "No": i,
                "Waktu Submit": row[0] if len(row) > 0 else "",
                "Nama Ketua / Individu": row[2] if len(row) > 2 else "",
                "Anggota 1": row[3] if len(row) > 3 else "",
                "Anggota 2": row[4] if len(row) > 4 else "",
                "Anggota 3": row[5] if len(row) > 5 else "",
                "Anggota 4": row[6] if len(row) > 6 else "",
                "Alamat": row[7] if len(row) > 7 else "",
                "Asal Sekolah": row[8] if len(row) > 8 else "",
                "Judul Temuan Inovasi": row[9] if len(row) > 9 else "",
                "Link Booklet": row[10] if len(row) > 10 else "",
                "Link Video Inovasi": row[17] if len(row) > 17 else ""
            }
            records.append(record)
        
        df = pd.DataFrame(records)
        xlsx_path = os.path.join(TARGET_DIR, "Rekap_Ide_Inovasi_KRENOVA_2026.xlsx")
        csv_path = os.path.join(TARGET_DIR, "Rekap_Ide_Inovasi_KRENOVA_2026.csv")
        df.to_excel(xlsx_path, index=False, engine='openpyxl')
        df.to_csv(csv_path, index=False, encoding='utf-8-sig')
        print(f"  -> {len(records)} ide inovasi tersimpan di:")
        print(f"     * {os.path.basename(xlsx_path)}")
        print(f"     * {os.path.basename(csv_path)}")
except Exception as e:
    print(f"  -> Gagal memproses sheet: {e}")

print("\nSELESAI!")
