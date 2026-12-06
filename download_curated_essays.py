import os
import re
import ssl
import urllib.request
from bs4 import BeautifulSoup
import pandas as pd

OUT_DIR = r"c:\Users\Davy\Documents\ideessay\Koleksi_Naskah_Esai_dan_LKTI_Nasional"
os.makedirs(OUT_DIR, exist_ok=True)

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def sanitize_filename(text, max_len=70):
    cleaned = re.sub(r'[\\/*?:"<>|\r\n\t]', ' ', str(text))
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    if len(cleaned) > max_len:
        cleaned = cleaned[:max_len].rstrip(' .-_')
    return cleaned if cleaned else "Untitled"

def download_file(url, filepath):
    if os.path.exists(filepath) and os.path.getsize(filepath) > 0:
        return True, "Already exists"
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, context=ctx, timeout=45) as resp:
            content = resp.read()
            with open(filepath, 'wb') as f:
                f.write(content)
            return True, f"Success ({len(content)} bytes)"
    except Exception as e:
        return False, str(e)

print("=" * 60)
print("DOWNLOADER KUMPULAN NASKAH LENGKAP ESAI & LKTI NASIONAL (PDF)")
print("=" * 60)

records = []

# 1. Catat buku kumpulan esai nasional
stpn_book = os.path.join(OUT_DIR, "Buku_15_Esai_Terbaik_Lomba_Esai_Nasional_STPN.pdf")
if os.path.exists(stpn_book):
    records.append({
        "No": len(records) + 1,
        "Kategori": "Buku Kumpulan Esai Pemenang Nasional",
        "Judul Naskah": "Generasi Muda Reforma Agraria Indonesia (15 Esai Terbaik Lomba Esai Nasional STPN)",
        "Penyelenggara / Penerbit": "Sekolah Tinggi Pertanahan Nasional (STPN)",
        "Tahun": 2022,
        "Nama File": os.path.basename(stpn_book),
        "Ukuran": f"{os.path.getsize(stpn_book) / 1024 / 1024:.2f} MB",
        "Link Sumber": "http://repository.stpn.ac.id/470/1/Generasi-Muda-Reforma-Agraria_reduce.pdf"
    })

upgris_book = os.path.join(OUT_DIR, "Buku_Kumpulan_Esai_Nasional_2024_UPGRIS.pdf")
if os.path.exists(upgris_book):
    records.append({
        "No": len(records) + 1,
        "Kategori": "Buku Kumpulan Esai Pemenang Nasional",
        "Judul Naskah": "Buku Kumpulan Esai Nasional 2024 (10 Nominator Terbaik FIP UPGRIS)",
        "Penyelenggara / Penerbit": "Fakultas Ilmu Pendidikan Universitas PGRI Semarang",
        "Tahun": 2024,
        "Nama File": os.path.basename(upgris_book),
        "Ukuran": f"{os.path.getsize(upgris_book) / 1024 / 1024:.2f} MB",
        "Link Sumber": "https://fip.upgris.ac.id/wp-content/uploads/2024/07/KUMPULAN-ESAI-NASIONAL.pdf"
    })

# 2. Ambil artikel LKTI Nasional dari OJS ITTelkom
print("\nMenelusuri naskah LKTI Nasional di OJS ITTelkom...")
issue_url = "https://journal.ittelkom-sby.ac.id/lkti/issue/current"
req = urllib.request.Request(issue_url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req, context=ctx, timeout=30) as r:
    html = r.read().decode('utf-8', errors='ignore')

soup = BeautifulSoup(html, 'html.parser')
articles = []

for h3 in soup.find_all(['h3', 'div'], class_='title'):
    a = h3.find('a')
    if a and 'article/view' in a.get('href', ''):
        t = a.get_text(strip=True)
        if not any(skip in t.upper() for skip in ['COVER', 'PENGANTAR', 'DAFTAR ISI', 'SUSUNAN']):
            articles.append((t, a['href']))

print(f"Total naskah ilmiah LKTI ditemukan: {len(articles)}")

for idx, (title, view_url) in enumerate(articles, 1):
    try:
        # Step 1: Ambil link galley dari halaman artikel
        a_req = urllib.request.Request(view_url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(a_req, context=ctx, timeout=30) as a_r:
            a_html = a_r.read().decode('utf-8', errors='ignore')
        a_soup = BeautifulSoup(a_html, 'html.parser')
        
        galley_tag = a_soup.find('a', class_='obj_galley_link')
        if not galley_tag or not galley_tag.get('href'):
            continue
        galley_url = galley_tag['href']
        
        # Step 2: Ambil direct download URL dari halaman galley
        g_req = urllib.request.Request(galley_url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(g_req, context=ctx, timeout=30) as g_r:
            g_html = g_r.read().decode('utf-8', errors='ignore')
        g_soup = BeautifulSoup(g_html, 'html.parser')
        
        dl_candidates = [a['href'] for a in g_soup.find_all('a', href=True) if '/article/download/' in a['href']]
        if not dl_candidates:
            continue
        pdf_download_url = dl_candidates[0]
        
        # Step 3: Unduh berkas PDF naskah lengkap
        clean_t = sanitize_filename(title, max_len=65)
        fname = f"[LKTI-{idx:02d}] {clean_t}.pdf"
        target_path = os.path.join(OUT_DIR, fname)
        
        print(f"Unduh [{idx}/{len(articles)}]: {clean_t}...")
        ok, msg = download_file(pdf_download_url, target_path)
        if ok:
            records.append({
                "No": len(records) + 1,
                "Kategori": "Naskah Lengkap LKTI Nasional (Full Paper)",
                "Judul Naskah": title,
                "Penyelenggara / Penerbit": "LPPM ITTelkom Surabaya (LKTI Loyalism)",
                "Tahun": 2022,
                "Nama File": fname,
                "Ukuran": f"{os.path.getsize(target_path) / 1024:.1f} KB",
                "Link Sumber": pdf_download_url
            })
            print(f"  -> Berhasil ({msg})")
        else:
            print(f"  -> Gagal: {msg}")
    except Exception as e:
        print(f"  -> Error {title}: {e}")

df = pd.DataFrame(records)
xlsx_path = os.path.join(OUT_DIR, "Katalog_Koleksi_Naskah_Esai_dan_LKTI.xlsx")
csv_path = os.path.join(OUT_DIR, "Katalog_Koleksi_Naskah_Esai_dan_LKTI.csv")

df.to_excel(xlsx_path, index=False, engine='openpyxl')
df.to_csv(csv_path, index=False, encoding='utf-8-sig')

print("\n" + "=" * 60)
print(f"SELESAI! {len(records)} berkas naskah lengkap berhasil diunduh dan direkap.")
print(f"Folder: {OUT_DIR}")
print("=" * 60)
