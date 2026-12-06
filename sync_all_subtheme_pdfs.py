import shutil
import os

base_himagi = r"c:\Users\Davy\Documents\ideessay\Lomba_Esai_HIMAGI_2026"
ref_dir = r"c:\Users\Davy\Documents\ideessay\Referensi_Pangan_Fungsional_Gizi"
lkti_dir = r"c:\Users\Davy\Documents\ideessay\Koleksi_Naskah_Esai_dan_LKTI_Nasional"

copies = [
    # Ref pangan fungsional to Subtema 1
    (os.path.join(ref_dir, "Beras_Analog_Multigrain_Tinggi_Protein_IPB.pdf"),
     os.path.join(base_himagi, "Subtema_1_Pangan_Lokal_Gizi_Kesehatan", "Beras_Analog_Multigrain_Tinggi_Protein_IPB.pdf")),
    (os.path.join(ref_dir, "Beras_Analog_Sorgum_Jagung_Kedelai_LowGI_IPB.pdf"),
     os.path.join(base_himagi, "Subtema_1_Pangan_Lokal_Gizi_Kesehatan", "Beras_Analog_Sorgum_Jagung_Kedelai_LowGI_IPB.pdf")),
    (os.path.join(ref_dir, "Snack_Bar_BerasMerah_KacangHijau_Diabetes.pdf"),
     os.path.join(base_himagi, "Subtema_1_Pangan_Lokal_Gizi_Kesehatan", "Snack_Bar_BerasMerah_KacangHijau_Diabetes.pdf")),
    (os.path.join(ref_dir, "Snack_Bar_Sagu_Tempe_BerasHitam_Undip.pdf"),
     os.path.join(base_himagi, "Subtema_1_Pangan_Lokal_Gizi_Kesehatan", "Snack_Bar_Sagu_Tempe_BerasHitam_Undip.pdf")),
     
    # LKTI to Subtema 2 (Keberlanjutan Lingkungan)
    (os.path.join(lkti_dir, "[LKTI-16] BIOPESTISIDA KULIT NANAS (ANANAS COMOSUS) SEBAGAI TEKNOLOGI PENGE.pdf"),
     os.path.join(base_himagi, "Subtema_2_Pangan_Lokal_Keberlanjutan_Lingkungan", "Biopestisida_Kulit_Nanas_Pertanian_Organik.pdf")),
    (os.path.join(lkti_dir, "[LKTI-21] MAGIC MORINGA SEED POWDER SEBAGAI UPAYA PENJERNIHAN AIR LIMBAH SU.pdf"),
     os.path.join(base_himagi, "Subtema_2_Pangan_Lokal_Keberlanjutan_Lingkungan", "Serbuk_Biji_Kelor_Penjernih_Air_Limbah.pdf")),
     
    # LKTI to Subtema 3 (Konsumsi Berkelanjutan & Ekonomi UMKM)
    (os.path.join(lkti_dir, "[LKTI-08] NOWFOOD (NO WASTING FOOD) INOVASI APLIKASI DONASI DAN SUPERMARKET.pdf"),
     os.path.join(base_himagi, "Subtema_3_Konsumsi_Berkelanjutan_Penggerak_Ekonomi", "NowFood_Aplikasi_Mencegah_FoodWaste_Ekonomi.pdf")),
    (os.path.join(lkti_dir, "[LKTI-07] SHANKARA APLIKASI SMART FARMING MENGGUNAKAN MACHINE LEARNING BERB.pdf"),
     os.path.join(base_himagi, "Subtema_3_Konsumsi_Berkelanjutan_Penggerak_Ekonomi", "Shankara_Smart_Farming_Pangan_Lokal.pdf"))
]

for src, dst in copies:
    if os.path.exists(src):
        shutil.copy2(src, dst)
        print(f"Copied: {os.path.basename(dst)}")
    else:
        print(f"Source not found: {src}")

print("Sync completed!")
