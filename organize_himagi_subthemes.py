import os
import shutil
import pandas as pd

BASE_DIR = r"c:\Users\Davy\Documents\ideessay"
HIMAGI_DIR = os.path.join(BASE_DIR, "Lomba_Esai_HIMAGI_2026")

subtheme_folders = {
    "Subtema_1_Pangan_Lokal_Gizi_Kesehatan": {
        "title": "Subtema 1: Peran Generasi Muda dalam Mengoptimalkan Pangan Lokal untuk Gizi dan Kesehatan Nasional",
        "path": os.path.join(HIMAGI_DIR, "Subtema_1_Pangan_Lokal_Gizi_Kesehatan"),
        "files": [
            {
                "src": os.path.join(BASE_DIR, "Referensi_Pangan_Fungsional_Gizi", "Snack_Bar_Sagu_Tempe_BerasHitam_Undip.pdf"),
                "dest_name": "Riset_Snack_Bar_Sagu_Tempe_BerasHitam_Jurnal_Gizi_Undip.pdf",
                "judul": "Snack bar berbahan pati sagu, tempe, dan beras hitam sebagai pangan fungsional berindeks glikemik rendah",
                "fokus": "Kudapan fungsional antioksidan tinggi serat untuk pencegahan diabetes dan obesitas remaja",
                "penerbit": "Jurnal Gizi Indonesia (Undip)"
            },
            {
                "src": os.path.join(BASE_DIR, "Referensi_Pangan_Fungsional_Gizi", "Beras_Analog_Multigrain_Tinggi_Protein_IPB.pdf"),
                "dest_name": "Riset_Beras_Analog_Multigrain_Tinggi_Protein_IPB.pdf",
                "judul": "Karakteristik Fisikokimia dan Sensori Beras Analog Multigrain Berprotein Tinggi",
                "fokus": "Beras cerdas multigrain fortifikasi protein nabati untuk kecukupan gizi makro",
                "penerbit": "Jurnal Teknologi dan Industri Pangan (IPB)"
            },
            {
                "src": os.path.join(BASE_DIR, "Referensi_Pangan_Fungsional_Gizi", "Snack_Bar_BerasMerah_KacangHijau_Diabetes.pdf"),
                "dest_name": "Riset_Snack_Bar_BerasMerah_KacangHijau_Diabetes.pdf",
                "judul": "Penilaian Organoleptik dan Estimasi Kandungan Gizi Snack Bar Beras Merah dan Kacang Hijau",
                "fokus": "Snack bar kaya serat larut dan mineral untuk kontrol glikemik",
                "penerbit": "Repositori Riset Gizi Terapan"
            },
            {
                "src": os.path.join(BASE_DIR, "Lingkungan & Kesehatan", "[385] [Pelajar] - Davani Santoso - FORMULASI DAN STUDI IN SILICO BANPORE-PRO MP-ASI INSTAN BERB.pdf"),
                "dest_name": "Proposal_BANPORE-PRO_MP-ASI_Kolagen_Bandeng_dan_Bayam.pdf",
                "judul": "FORMULASI DAN STUDI IN SILICO BANPORE-PRO: MP-ASI INSTAN BERBASIS KOLAGEN LIMBAH SISIK IKAN BANDENG DAN TEPUNG BAYAM",
                "fokus": "MP-ASI pencegah stunting & anemia defisiensi besi balita dengan bioinformatika in silico",
                "penerbit": "Koleksi Proposal RISE Award"
            },
            {
                "src": os.path.join(BASE_DIR, "Lingkungan & Kesehatan", "[116] [Mahasiswa] - NAUFAL NABIH - SEMAR-CHITO INOVASI FORTIFIKASI PANGAN BERBASIS KITOSAN LIMB.pdf"),
                "dest_name": "Proposal_SEMAR-CHITO_Inovasi_Fortifikasi_Pangan_Cegah_Stunting.pdf",
                "judul": "SEMAR-CHITO: INOVASI FORTIFIKASI PANGAN BERBASIS KITOSAN LIMBAH PESISIR",
                "fokus": "Mikroenkapsulasi kitosan lokal untuk pengayaan nutrisi dan pengawetan pangan alami",
                "penerbit": "Koleksi Proposal RISE Award"
            }
        ]
    },
    "Subtema_2_Pangan_Lokal_Keberlanjutan_Lingkungan": {
        "title": "Subtema 2: Inovasi Pangan Lokal Berbasis Keberlanjutan Lingkungan",
        "path": os.path.join(HIMAGI_DIR, "Subtema_2_Pangan_Lokal_Keberlanjutan_Lingkungan"),
        "files": [
            {
                "src": os.path.join(BASE_DIR, "Lingkungan & Kesehatan", "[155] [Pelajar] - Danda Akhirul Ramadhani - Produksi Resveratrol pada Fermentasi Tempe dan Efektifitasny.pdf"),
                "dest_name": "Riset_Produksi_Resveratrol_Fermentasi_Tempe_Pencegah_CKD.pdf",
                "judul": "Produksi Resveratrol pada Fermentasi Tempe dan Efektifitasnya dalam Menurunkan Potensi Chronic Kidney Disease",
                "fokus": "Bioproses fermentasi kapang tempe hemat energi untuk biosintesis antioksidan protektif ginjal",
                "penerbit": "Koleksi Proposal RISE Award"
            },
            {
                "src": os.path.join(BASE_DIR, "Lingkungan & Kesehatan", "[92] [Mahasiswa] - Mikhial Royani Dewi Hendrarini - OPTIMALISASI EKSTRAKSI RAMBUT JAGUNG (Zea mays L.) DAN BUNGA.pdf"),
                "dest_name": "Riset_Wedang_Sutra_Tawang_Rambut_Jagung_dan_Bunga_Telang.pdf",
                "judul": "OPTIMALISASI EKSTRAKSI RAMBUT JAGUNG DAN BUNGA TELANG SEBAGAI MINUMAN FUNGSIONAL ZERO-WASTE",
                "fokus": "Upcycling limbah rambut jagung menjadi minuman fungsional antioksidan diuretik",
                "penerbit": "Koleksi Proposal RISE Award"
            },
            {
                "src": os.path.join(BASE_DIR, "Koleksi_Naskah_Esai_dan_LKTI_Nasional", "[LKTI-16] BIOPESTISIDA KULIT NANAS (ANANAS COMOSUS) SEBAGAI TEKNOLOGI PENGE.pdf"),
                "dest_name": "Naskah_LKTI_Biopestisida_Kulit_Nanas_Pertanian_Organik.pdf",
                "judul": "BIOPESTISIDA KULIT NANAS SEBAGAI TEKNOLOGI PENGENDALI HAMA RAMAH LINGKUNGAN",
                "fokus": "Pemanfaatan by-product nanas untuk menjaga keamanan pangan dan kelestarian tanah pertanian",
                "penerbit": "Jurnal LKTI Nasional (ITTelkom)"
            },
            {
                "src": os.path.join(BASE_DIR, "Koleksi_Naskah_Esai_dan_LKTI_Nasional", "[LKTI-08] NOWFOOD (NO WASTING FOOD) INOVASI APLIKASI DONASI DAN SUPERMARKET.pdf"),
                "dest_name": "Naskah_LKTI_NOWFOOD_Aplikasi_Penyelamat_Food_Waste.pdf",
                "judul": "NOWFOOD: INOVASI APLIKASI DONASI DAN SUPERMARKET ONLINE PENYELAMAT FOOD WASTE",
                "fokus": "Pengurangan limbah makanan sisa guna mendukung ketahanan pangan sirkular",
                "penerbit": "Jurnal LKTI Nasional (ITTelkom)"
            }
        ]
    },
    "Subtema_3_Konsumsi_Berkelanjutan_Penggerak_Ekonomi": {
        "title": "Subtema 3: Peran Generasi Muda dalam Konsumsi Berkelanjutan Berbasis Pangan Lokal sebagai Penggerak Ekonomi Masyarakat",
        "path": os.path.join(HIMAGI_DIR, "Subtema_3_Konsumsi_Berkelanjutan_Penggerak_Ekonomi"),
        "files": [
            {
                "src": os.path.join(BASE_DIR, "Referensi_Pangan_Fungsional_Gizi", "Beras_Analog_Sorgum_Jagung_Kedelai_LowGI_IPB.pdf"),
                "dest_name": "Riset_Beras_Analog_Sorgum_Kedelai_LowGI_Jurnal_IPB.pdf",
                "judul": "Beras Analog sebagai Pangan Fungsional dengan Indeks Glikemik Rendah",
                "fokus": "Diversifikasi pangan pokok non-beras swasembada sorgum lokal penggerak ekonomi petani",
                "penerbit": "Jurnal Gizi dan Pangan (IPB)"
            },
            {
                "src": os.path.join(BASE_DIR, "Koleksi_Naskah_Esai_dan_LKTI_Nasional", "[LKTI-19] PENGEMBANGAN BOLONA (BOLU BETON NANGKA) SEBAGAI INOVASI OLAHAN BO.pdf"),
                "dest_name": "Naskah_LKTI_BOLONA_Bolu_Tepung_Beton_Nangka_Ekonomi_Kreatif.pdf",
                "judul": "PENGEMBANGAN BOLONA (BOLU BETON NANGKA) SEBAGAI INOVASI OLAHAN BOLU BERBASIS DIVERSIFIKASI PANGAN",
                "fokus": "Substitusi impor gandum dengan tepung biji nangka lokal untuk UMKM kuliner",
                "penerbit": "Jurnal LKTI Nasional (ITTelkom)"
            },
            {
                "src": os.path.join(BASE_DIR, "Lingkungan & Kesehatan", "[422] [Mahasiswa] - ALDILLA SEPTIA KUSUMAWARDHANI - PEMANFAATAN PARE DALAM PRODUK PAKIES (PARE COOKIES) SEBAGAI.pdf"),
                "dest_name": "Proposal_PAKIES_Cookies_Pare_Pencegah_Diabetes_UMKM.pdf",
                "judul": "PEMANFAATAN PARE DALAM PRODUK PAKIES (PARE COOKIES) SEBAGAI UPAYA PENCEGAHAN DIABETES",
                "fokus": "Komersialisasi produk pangan fungsional komoditas pare untuk pemberdayaan ekonomi lokal",
                "penerbit": "Koleksi Proposal RISE Award"
            },
            {
                "src": os.path.join(BASE_DIR, "Koleksi_Naskah_Esai_dan_LKTI_Nasional", "[LKTI-04] PESONA TAWANGMANGU INOVASI DIGITALISASI BERBASIS APLIKASI MOBILE.pdf"),
                "dest_name": "Naskah_LKTI_Pesona_Tawangmangu_Ekonomi_Lokal_Wisdom.pdf",
                "judul": "PESONA TAWANGMANGU : INOVASI DIGITALISASI PEMBERDAYAAN PRODUK PANGAN & EKONOMI LOKAL",
                "fokus": "Ekosistem digital promosi pangan lokal nusantara sebagai motor penggerak ekonomi warga",
                "penerbit": "Jurnal LKTI Nasional (ITTelkom)"
            }
        ]
    }
}

print("=" * 60)
print("PENGELOMPOKAN BERKAS PDF SESUAI SUBTEMA LOMBA ESAI HIMAGI 2026")
print("=" * 60)

all_records = []

for sub_key, sub_info in subtheme_folders.items():
    folder_path = sub_info["path"]
    os.makedirs(folder_path, exist_ok=True)
    print(f"\n[SUBTEMA] Memproses {sub_info['title']}...")
    
    sub_records = []
    for f in sub_info["files"]:
        if os.path.exists(f["src"]):
            dest_file = os.path.join(folder_path, f["dest_name"])
            shutil.copy2(f["src"], dest_file)
            size_kb = os.path.getsize(dest_file) / 1024
            print(f"  -> [Tersalin] {f['dest_name']} ({size_kb:.1f} KB)")
            
            rec = {
                "Subtema": sub_info["title"].split(":")[0].strip(),
                "Nama Subtema Lengkap": sub_info["title"],
                "Judul Naskah / Riset": f["judul"],
                "Fokus & Nilai Gizi Inovasi": f["fokus"],
                "Penerbit / Sumber Dokumen": f["penerbit"],
                "Nama File PDF": f["dest_name"],
                "Ukuran File": f"{size_kb:.1f} KB"
            }
            sub_records.append(rec)
            all_records.append(rec)
        else:
            print(f"  -> [Peringatan: File sumber tidak ditemukan] {f['src']}")
            
    # Simpan katalog di dalam masing-masing subtema
    df_sub = pd.DataFrame(sub_records)
    sub_xlsx = os.path.join(folder_path, f"Katalog_{sub_key}.xlsx")
    sub_csv = os.path.join(folder_path, f"Katalog_{sub_key}.csv")
    df_sub.to_excel(sub_xlsx, index=False, engine='openpyxl')
    df_sub.to_csv(sub_csv, index=False, encoding='utf-8-sig')

# Simpan Master Katalog
df_master = pd.DataFrame(all_records)
master_xlsx = os.path.join(HIMAGI_DIR, "Master_Katalog_PDF_Per_Subtema_HIMAGI.xlsx")
master_csv = os.path.join(HIMAGI_DIR, "Master_Katalog_PDF_Per_Subtema_HIMAGI.csv")

with pd.ExcelWriter(master_xlsx, engine='openpyxl') as writer:
    df_master.to_excel(writer, sheet_name="Semua Subtema", index=False)
    for sub_key in subtheme_folders.keys():
        sub_title_short = sub_key[:31]
        df_sub_filtered = df_master[df_master["Subtema"].str.contains(sub_key.split('_')[1])]
        df_sub_filtered.to_excel(writer, sheet_name=sub_title_short, index=False)

df_master.to_csv(master_csv, index=False, encoding='utf-8-sig')

# Salin juga Guide Book ke dalam folder HIMAGI agar mudah diakses
shutil.copy2(os.path.join(BASE_DIR, "GUIDE BOOK ESAI.pdf"), os.path.join(HIMAGI_DIR, "GUIDE_BOOK_ESAI_HIMAGI_2026.pdf"))

print("\n" + "=" * 60)
print("SELESAI!")
print(f"Folder Utama : {HIMAGI_DIR}")
print(f"Master Rekap : {os.path.basename(master_xlsx)}")
print("=" * 60)
