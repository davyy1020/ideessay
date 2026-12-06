import os
import re
import ssl
import json
import urllib.request
from bs4 import BeautifulSoup
import pandas as pd

OUT_DIR = r"c:\Users\Davy\Documents\ideessay\Koleksi_Naskah_Esai_dan_LKTI_Nasional"
os.makedirs(OUT_DIR, exist_ok=True)

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def sanitize_filename(text, max_len=75):
    cleaned = re.sub(r'[\\/*?:"<>|\r\n\t]', ' ', str(text))
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    if len(cleaned) > max_len:
        cleaned = cleaned[:max_len].rstrip(' .-_')
    return cleaned if cleaned else "Untitled"

def download_file(url, filepath):
    if os.path.exists(filepath) and os.path.getsize(filepath) > 0:
        print(f"  [Sudah Ada] {os.path.basename(filepath)}")
        return True
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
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
print("PENGUNDUHAN KUMPULAN NASKAH LENGKAP ESAI & LKTI NASIONAL (PDF)")
print("=" * 60)

records = []

# 1. Unduh Buku Kumpulan Esai Pemenang Tingkat Nasional
buku_esai = [
    {
        "judul": "Buku Kumpulan Esai Nasional 2024 (10 Nominator Terbaik FIP UPGRIS)",
        "penyelenggara": "Fakultas Ilmu Pendidikan Universitas PGRI Semarang",
        "tahun": 2024,
        "kategori": "Buku Kumpulan Esai Nasional",
        "url": "https://fip.upgris.ac.id/wp-content/uploads/2024/07/KUMPULAN-ESAI-NASIONAL.pdf",
        "filename": "Buku_Kumpulan_Esai_Nasional_2024_UPGRIS.pdf"
    },
    {
        "judul": "Generasi Muda Reforma Agraria Indonesia (15 Esai Terbaik Lomba Esai Nasional STPN)",
        "penyelenggara": "Sekolah Tinggi Pertanahan Nasional (STPN)",
        "tahun": 2022,
        "kategori": "Buku Kumpulan Esai Nasional",
        "url": "http://repository.stpn.ac.id/470/1/Generasi-Muda-Reforma-Agraria_reduce.pdf",
        "filename": "Buku_15_Esai_Terbaik_Lomba_Esai_Nasional_STPN.pdf"
    }
]

print("\n1. Mengunduh Buku Kompilasi Esai Nasional...")
for item in buku_esai:
    target_path = os.path.join(OUT_DIR, item["filename"])
    if download_file(item["url"], target_path):
        records.append({
            "No": len(records) + 1,
            "Judul Naskah": item["judul"],
            "Kategori": item["kategori"],
            "Penyelenggara / Penerbit": item["penyelenggara"],
            "Tahun": item["tahun"],
            "Nama File PDF": item["filename"],
            "Ukuran Berkas": f"{os.path.getsize(target_path) / 1024 / 1024:.2f} MB",
            "Sumber URL": item["url"]
        })

# 2. Ambil dan Unduh Seluruh Naskah Full Text LKTI Nasional dari Jurnal LKTI ITTelkom
print("\n2. Mengambil Seluruh Naskah Full-Text Lomba Karya Tulis Ilmiah (LKTI) Nasional...")
lkti_index_url = "https://journal.ittelkom-sby.ac.id/lkti/issue/archive"

try:
    req = urllib.request.Request(lkti_index_url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, context=ctx, timeout=30) as r:
        html = r.read().decode('utf-8', errors='ignore')
    soup = BeautifulSoup(html, 'html.parser')
    issue_links = [a['href'] for a in soup.select('a.cover') if 'issue/view' in a.get('href', '')]
    if not issue_links:
        # Fallback to current issue
        issue_links = ["https://journal.ittelkom-sby.ac.id/lkti/issue/current"]
except Exception as e:
    print(f"  Gagal membaca arsip edisi: {e}")
    issue_links = ["https://journal.ittelkom-sby.ac.id/lkti/issue/current"]

article_urls = []
for issue_url in issue_links:
    try:
        req = urllib.request.Request(issue_url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, context=ctx, timeout=30) as r:
            i_html = r.read().decode('utf-8', errors='ignore')
        i_soup = BeautifulSoup(i_html, 'html.parser')
        for title_h in i_soup.select('h3.title, div.title'):
            a_tag = title_h.find('a')
            if a_tag and 'article/view' in a_tag.get('href', ''):
                title_text = a_tag.get_text(strip=True)
                article_url = a_tag['href']
                if not any(skip in title_text.upper() for skip in ['COVER', 'PENGANTAR', 'DAFTAR ISI', 'SUSUNAN']):
                    article_urls.append((title_text, article_url))
    except Exception as e:
        print(f"  Err fetch issue {issue_url}: {e}")

print(f"  Ditemukan {len(article_urls)} naskah karya tulis ilmiah di repositori LKTI.")

for idx, (title, art_url) in enumerate(article_urls, 1):
    # Dapatkan link direct download PDF
    try:
        req = urllib.request.Request(art_url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, context=ctx, timeout=30) as r:
            art_html = r.read().decode('utf-8', errors='ignore')
        art_soup = BeautifulSoup(art_html, 'html.parser')
        pdf_link = None
        for a in art_soup.find_all('a', href=True):
            if '/article/download/' in a['href'] or '/article/view/' in a['href'] and '/pdf' in a.get('class', []):
                pdf_link = a['href']
                break
        if not pdf_link:
            # Pola umum OJS: replace /view/ with /download/
            pdf_link = re.sub(r'/article/view/(\d+)(/\d+)?', r'/article/download/\1\2', art_url)
            
        clean_title = sanitize_filename(title, max_len=70)
        filename = f"[LKTI-{idx:02d}] {clean_title}.pdf"
        target_path = os.path.join(OUT_DIR, filename)
        
        print(f"Mengunduh [{idx}/{len(article_urls)}]: {clean_title}...")
        if download_file(pdf_link, target_path):
            records.append({
                "No": len(records) + 1,
                "Judul Naskah": title,
                "Kategori": "Naskah Lengkap LKTI Nasional",
                "Penyelenggara / Penerbit": "LPPM ITTelkom Surabaya (LKTI Loyalism)",
                "Tahun": 2022,
                "Nama File PDF": filename,
                "Ukuran Berkas": f"{os.path.getsize(target_path) / 1024:.1f} KB",
                "Sumber URL": pdf_link
            })
    except Exception as e:
        print(f"  Gagal memproses {title}: {e}")

# Buat Rekap Excel dan CSV
df_summary = pd.DataFrame(records)
xlsx_out = os.path.join(OUT_DIR, "Daftar_Koleksi_Naskah_Esai_dan_LKTI.xlsx")
csv_out = os.path.join(OUT_DIR, "Daftar_Koleksi_Naskah_Esai_dan_LKTI.csv")
df_summary.to_excel(xlsx_out, index=False, engine='openpyxl')
df_summary.to_csv(csv_out, index=False, encoding='utf-8-sig')

print("\n" + "=" * 60)
print(f"SELESAI! Total {len(records)} naskah lengkap PDF berhasil diunduh.")
print(f"Rekap Excel disimpan di: {os.path.basename(xlsx_out)}")
print(f"Folder: {OUT_DIR}")
print("=" * 60)
