import os
import ssl
import urllib.request
import pandas as pd

OUT_DIR = r"c:\Users\Davy\Documents\ideessay\Referensi_Pangan_Fungsional_Gizi"
os.makedirs(OUT_DIR, exist_ok=True)

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def download_pdf(url, filepath):
    if os.path.exists(filepath) and os.path.getsize(filepath) > 0:
        print(f"  [Sudah Ada] {os.path.basename(filepath)}")
        return True
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
        with urllib.request.urlopen(req, context=ctx, timeout=60) as resp:
            content = resp.read()
            with open(filepath, 'wb') as f:
                f.write(content)
            print(f"  [Berhasil] {os.path.basename(filepath)} ({len(content)} bytes)")
            return True
    except Exception as e:
        print(f"  [Gagal] {os.path.basename(filepath)}: {e}")
        return False

print("=" * 60)
print("PENGUNDUHAN DOKUMEN PDF RISET PANGAN FUNGSIONAL & GIZI")
print("=" * 60)

papers = [
    {
        "filename": "Beras_Analog_Sorgum_Jagung_Kedelai_LowGI_IPB.pdf",
        "url": "https://journal.ipb.ac.id/jgizipangan/article/download/11592/9056",
        "judul": "Beras Analog sebagai Pangan Fungsional dengan Indeks Glikemik Rendah",
        "institusi": "Departemen Ilmu Gizi & Teknologi Pangan IPB",
        "kategori": "Beras Analog & Indeks Glikemik"
    },
    {
        "filename": "Beras_Analog_Multigrain_Tinggi_Protein_IPB.pdf",
        "url": "https://journal.ipb.ac.id/index.php/jtip/article/download/32043/21914",
        "judul": "Karakteristik Fisikokimia dan Sensori Beras Analog Multigrain Berprotein Tinggi",
        "institusi": "Jurnal Teknologi dan Industri Pangan IPB",
        "kategori": "Beras Analog & Protein Fungsional"
    },
    {
        "filename": "Snack_Bar_Sagu_Tempe_BerasHitam_Undip.pdf",
        "url": "https://ejournal.undip.ac.id/index.php/jgi/article/download/22457/16634",
        "judul": "Snack bar berbahan pati sagu, tempe, dan beras hitam sebagai pangan fungsional berindeks glikemik rendah",
        "institusi": "Jurnal Gizi Indonesia - Universitas Diponegoro",
        "kategori": "Snack Bar & Pangan Fungsional"
    },
    {
        "filename": "Snack_Bar_BerasMerah_KacangHijau_Diabetes.pdf",
        "url": "http://repo.poltekkestasikmalaya.ac.id/6936/4/judul.pdf",
        "judul": "Penilaian Organoleptik dan Estimasi Kandungan Gizi Snack Bar Berbahan Dasar Beras Merah dan Kacang Hijau untuk Diabetes",
        "institusi": "Jurusan Gizi Poltekkes",
        "kategori": "Snack Bar & Gizi Klinis"
    }
]

records = []
for p in papers:
    fpath = os.path.join(OUT_DIR, p["filename"])
    print(f"Downloading: {p['filename']}...")
    if download_pdf(p["url"], fpath):
        records.append({
            "No": len(records) + 1,
            "Judul Riset / Inovasi": p["judul"],
            "Kategori Pangan": p["kategori"],
            "Institusi / Penerbit": p["institusi"],
            "Nama File PDF": p["filename"],
            "Ukuran File": f"{os.path.getsize(fpath) / 1024:.1f} KB",
            "Tautan Sumber": p["url"]
        })

df = pd.DataFrame(records)
xlsx_path = os.path.join(OUT_DIR, "Katalog_PDF_Pangan_Fungsional_Gizi.xlsx")
csv_path = os.path.join(OUT_DIR, "Katalog_PDF_Pangan_Fungsional_Gizi.csv")
df.to_excel(xlsx_path, index=False, engine='openpyxl')
df.to_csv(csv_path, index=False, encoding='utf-8-sig')

print("\n" + "=" * 60)
print(f"SELESAI! {len(records)} berkas PDF riset pangan fungsional berhasil diunduh.")
print(f"Katalog tersimpan di: {os.path.basename(xlsx_path)}")
print("=" * 60)
