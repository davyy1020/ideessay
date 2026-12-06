import fitz
import re
import os
import pandas as pd

PDF_PATH = r"c:\Users\Davy\Documents\ideessay\KRENOVA_2026_Semarang\Hasil_Seleksi_Administrasi_KRENOVA_2026.pdf"
doc = fitz.open(PDF_PATH)

records = []

# Helper to parse text lines
def parse_category_pages(page_indices, category_name, has_instansi=True):
    full_text = ""
    for idx in page_indices:
        full_text += "\n" + doc[idx].get_text()
    
    # Split by number headers (e.g., "\n1\n", "\n2\n", etc.)
    # Clean up page headers/footers
    lines = [l.strip() for l in full_text.splitlines() if l.strip()]
    
    # Filter out common header lines
    ignore_lines = {
        "DAFTAR PESERTA LOLOS SELEKSI ADMINISTRASI", "LOMBA KRENOVA TAHUN 2026",
        "SMA", "Perguruan Tinggi/Mahasiswa", "Umum", "No.", "Judul", "Asal Sekolah",
        "Asal Universitas", "Ketua Tim"
    }
    
    filtered = []
    for l in lines:
        if l in ignore_lines:
            continue
        filtered.append(l)
    
    # Now find items numbered 1, 2, 3...
    items = []
    current_num = None
    current_lines = []
    
    for l in filtered:
        if re.match(r"^\d+$", l) and (current_num is None or int(l) == current_num + 1):
            if current_num is not None:
                items.append((current_num, current_lines))
            current_num = int(l)
            current_lines = []
        else:
            if current_num is not None:
                current_lines.append(l)
    if current_num is not None:
        items.append((current_num, current_lines))
        
    for num, block in items:
        if not block:
            continue
        if has_instansi:
            # Usually: last line is Ketua Tim, second to last is Instansi, rest is Judul
            if len(block) >= 3:
                ketua = block[-1]
                instansi = block[-2]
                judul = " ".join(block[:-2])
            elif len(block) == 2:
                ketua = block[-1]
                instansi = ""
                judul = block[0]
            else:
                ketua = ""
                instansi = ""
                judul = block[0]
        else:
            # Umum: last line is Ketua Tim, rest is Judul
            if len(block) >= 2:
                ketua = block[-1]
                instansi = "Masyarakat Umum"
                judul = " ".join(block[:-1])
            else:
                ketua = ""
                instansi = "Masyarakat Umum"
                judul = block[0]
                
        records.append({
            "No": len(records) + 1,
            "No Kategori": num,
            "Kategori": category_name,
            "Judul Inovasi": judul,
            "Asal Sekolah / Kampus / Instansi": instansi,
            "Nama Ketua / Inovator": ketua
        })

# Pages are 0-indexed:
# Page 2-5 -> index 1 to 4 (SMA)
parse_category_pages(range(1, 5), "Pelajar (SMA/SMK)", has_instansi=True)
# Page 6-9 -> index 5 to 9 (Mahasiswa)
parse_category_pages(range(5, 9), "Mahasiswa (Perguruan Tinggi)", has_instansi=True)
# Page 10-12 -> index 9 to 12 (Umum)
parse_category_pages(range(9, 12), "Masyarakat Umum", has_instansi=False)

df = pd.DataFrame(records)
print(f"Total berhasil diekstrak: {len(df)} inovasi")
print(df["Kategori"].value_counts())

out_dir = r"c:\Users\Davy\Documents\ideessay\KRENOVA_2026_Semarang"
xlsx_path = os.path.join(out_dir, "Rekap_87_Inovasi_Lolos_KRENOVA_2026.xlsx")
csv_path = os.path.join(out_dir, "Rekap_87_Inovasi_Lolos_KRENOVA_2026.csv")

with pd.ExcelWriter(xlsx_path, engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="Semua Inovasi", index=False)
    for cat, group in df.groupby("Kategori"):
        sheet_name = cat[:31].replace('/', '-').replace('\\', '-')
        group.to_excel(writer, sheet_name=sheet_name, index=False)

df.to_csv(csv_path, index=False, encoding="utf-8-sig")

print(f"Disimpan ke:\n  - {xlsx_path}\n  - {csv_path}")
