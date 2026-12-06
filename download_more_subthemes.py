import urllib.request
import re
import os
import json
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

hdr = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def get_html(url):
    try:
        req = urllib.request.Request(url, headers=hdr)
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.read().decode('utf-8', errors='ignore')
    except Exception as e:
        return ""

def resolve_pdf(article_url):
    html = get_html(article_url)
    m = re.findall(r'href="(https://[^"]+/article/download/[^"]+)"', html)
    if m:
        return m[0]
    m_view = re.findall(r'href="(https://[^"]+/article/view/[0-9]+/[0-9]+)"', html)
    if m_view:
        return m_view[0].replace('/view/', '/download/')
    # Check alternate format in OJS 3:
    m_galley = re.findall(r'<a[^>]+class="[^"]*obj_galley_link[^"]*pdf[^"]*"[^>]+href="([^"]+)"', html)
    if m_galley:
        g_url = m_galley[0]
        if '/view/' in g_url:
            return g_url.replace('/view/', '/download/')
        return g_url
    return None

base_dir = r"c:\Users\Davy\Documents\ideessay\Lomba_Esai_HIMAGI_2026"

# Candidate articles to fetch
targets = [
    # Subtheme 1: Gizi & Kesehatan Nasional
    {
        "subtheme": "Subtema_1_Pangan_Lokal_Gizi_Kesehatan",
        "sub_id": 1,
        "filename": "MieKering_KacangHijau_Kelor_GiziKurang.pdf",
        "article_url": "https://ejournal3.undip.ac.id/index.php/jnc/article/view/41062",
        "title": "ANALISIS KANDUNGAN GIZI DAN ORGANOLEPTIK MIE KERING SUBSTITUSI TEPUNG KACANG HIJAU DAN TEPUNG DAUN KELOR UNTUK REMAJA GIZI KURANG",
        "author_inst": "Journal of Nutrition College (JNC) UNDIP",
        "pangan_fokus": "Kacang Hijau & Daun Kelor",
        "relevansi": "Mie fungsional tinggi protein, Fe, dan antioksidan untuk intervensi anemia dan gizi kurang pada remaja.",
        "ide_judul_esai": "MIE KERING HI-KELOR: OPTIMALISASI KACANG HIJAU DAN KELOR SEBAGAI PANGAN FUNGSIONAL PENCEGAH ANEMIA REMAJA"
    },
    {
        "subtheme": "Subtema_1_Pangan_Lokal_Gizi_Kesehatan",
        "sub_id": 1,
        "filename": "Cookies_BerasMerah_KoroPedang_Diabetes.pdf",
        "article_url": "https://ejournal3.undip.ac.id/index.php/jnc/article/view/39148",
        "title": "INDEKS GLIKEMIK COOKIES SUBSITUSI TEPUNG BERAS MERAH DAN TEPUNG KACANG KORO PEDANG MAKANAN FUNGSIONAL UNTUK PENDERITA DIABETES",
        "author_inst": "Journal of Nutrition College (JNC) UNDIP",
        "pangan_fokus": "Beras Merah & Kacang Koro Pedang",
        "relevansi": "Snack fungsional dengan indeks glikemik rendah dan tinggi serat untuk mengontrol gula darah penderita DMT2.",
        "ide_judul_esai": "KOPEDANG COOKIES: INOVASI KACANG KORO PEDANG DAN BERAS MERAH SEBAGAI PANGAN FUNGSIONAL RAMAH DIABETES"
    },
    {
        "subtheme": "Subtema_1_Pangan_Lokal_Gizi_Kesehatan",
        "sub_id": 1,
        "filename": "FormulaEnteral_Sorgum_Kedelai_Diabetes.pdf",
        "article_url": "https://ejournal3.undip.ac.id/index.php/jnc/article/view/38094",
        "title": "ANALISIS KANDUNGAN GIZI DAN VISKOSITAS FORMULA ENTERAL BERBASIS TEPUNG SORGUM DAN TEPUNG KEDELAI UNTUK DIABETES MELLITUS",
        "author_inst": "Journal of Nutrition College (JNC) UNDIP",
        "pangan_fokus": "Tepung Sorgum & Kedelai Lokal",
        "relevansi": "Pangan cair medis enteral berbasis pangan lokal nusantara untuk pasien rawat inap dan diabetes.",
        "ide_judul_esai": "FORMULASI ENTERAL SORGUM-KEDELAI: REVOLUSI PANGAN CAIR MEDIS BERBASIS KOMODITAS LOKAL UNTUK PASIEN METABOLIK"
    },
    {
        "subtheme": "Subtema_1_Pangan_Lokal_Gizi_Kesehatan",
        "sub_id": 1,
        "filename": "MPASI_Hidrolisat_IkanKuniran_Stunting.pdf",
        "article_url": "https://ejournal3.undip.ac.id/index.php/jnc/article/view/40395",
        "title": "PROFIL ASAM AMINO MAKANAN PENDAMPING ASI (MP-ASI) PROTEIN HIDROLISAT IKAN KUNIRAN",
        "author_inst": "Journal of Nutrition College (JNC) UNDIP",
        "pangan_fokus": "Ikan Kuniran (Hasil Laut Lokal)",
        "relevansi": "Pemanfaatan asam amino esensial bioaktif hidrolisat ikan lokal sebagai MP-ASI pencegah stunting 1000 HPK.",
        "ide_judul_esai": "BIO-PROTEIN NIKUN: HIDROLISAT IKAN KUNIRAN SEBAGAI MP-ASI KAYA ASAM AMINO ESENSIAL PENCEGAH STUNTING"
    },
    {
        "subtheme": "Subtema_1_Pangan_Lokal_Gizi_Kesehatan",
        "sub_id": 1,
        "filename": "FoodBar_TinggiSerat_GlukosaDarah_Diabetes.pdf",
        "article_url": "https://ejournal3.undip.ac.id/index.php/jnc/article/view/35408",
        "title": "PENGARUH PEMBERIAN FOOD BAR TINGGI SERAT TERHADAP KADAR GLUKOSA DARAH PASIEN DIABETES MELITUS TIPE 2",
        "author_inst": "Journal of Nutrition College (JNC) UNDIP",
        "pangan_fokus": "Food Bar Serat & Pangan Lokal",
        "relevansi": "Snack bar kaya serat larut air dan pati resisten lokal untuk menurunkan resistensi insulin.",
        "ide_judul_esai": "NUTRIGLUCO-BAR: INOVASI FOOD BAR TINGGI SERAT PANGAN LOKAL DALAM PENGENDALIAN GLIKEMIK DIABETISI"
    },
    {
        "subtheme": "Subtema_1_Pangan_Lokal_Gizi_Kesehatan",
        "sub_id": 1,
        "filename": "Kefir_SusuKambing_MaduRandu_Sinbiotik.pdf",
        "article_url": "https://ejournal3.undip.ac.id/index.php/jnc/article/view/34506",
        "title": "OPTIMALISASI KUALITAS ORGANOLEPTIK DAN AKTIVITAS ANTIOKSIDAN KEFIR SUSU KAMBING DENGAN PENAMBAHAN MADU LOKAL BUNGA RANDU",
        "author_inst": "Journal of Nutrition College (JNC) UNDIP",
        "pangan_fokus": "Susu Kambing & Madu Randu Lokal",
        "relevansi": "Minuman fermentasi sinbiotik (probiotik + prebiotik) yang meningkatkan mikrobiota usus dan imunitas tubuh.",
        "ide_judul_esai": "KEFIR-RANDU SINBIOTIK: PANGAN FUNGSIONAL BERBASIS SUSU KAMBING DAN MADU RANDU UNTUK KESEHATAN CERNA"
    },
    {
        "subtheme": "Subtema_1_Pangan_Lokal_Gizi_Kesehatan",
        "sub_id": 1,
        "filename": "Minuman_Kelor_Kurma_Antioksidan.pdf",
        "article_url": "https://ejournal3.undip.ac.id/index.php/jnc/article/view/35340",
        "title": "KADAR ANTIOKSIDAN DAN UJI KESUKAAN TERHADAP MINUMAN KOMBINASI DAUN KELOR DAN BUAH KURMA UNTUK MENINGKATKAN PERFORMA ATLET",
        "author_inst": "Journal of Nutrition College (JNC) UNDIP",
        "pangan_fokus": "Daun Kelor & Kurma",
        "relevansi": "Minuman fungsional kaya flavonoid dan polifenol untuk menangkal radikal bebas dan mempercepat pemulihan energi.",
        "ide_judul_esai": "MORINGA-SPORT DRINK: FORMULASI DAUN KELOR DAN BUAH KURMA SEBAGAI MINUMAN FUNGSIONAL ENERGI ALAMI"
    },
    {
        "subtheme": "Subtema_1_Pangan_Lokal_Gizi_Kesehatan",
        "sub_id": 1,
        "filename": "Cookies_Kalenyong_KacangMerah_Lele_Ganyong.pdf",
        "article_url": "https://ejournal3.undip.ac.id/index.php/jnc/article/view/47343",
        "title": "DAYA TERIMA COOKIES KALENYONG (TEPUNG KACANG MERAH, TEPUNG IKAN LELE DAN TEPUNG GANYONG) SEBAGAI SELINGAN TINGGI FE UNTUK REMAJA PUTRI ANEMIA",
        "author_inst": "Journal of Nutrition College (JNC) UNDIP",
        "pangan_fokus": "Kacang Merah, Ikan Lele & Umbi Ganyong",
        "relevansi": "Sinergi protein hewani lele, nabati kacang merah, dan karbohidrat ganyong lokal untuk intervensi anemia remaja.",
        "ide_judul_esai": "KALENYONG COOKIES: SINERGI KACANG MERAH, IKAN LELE, DAN GANYONG SEBAGAI SOLUSI ANEMIA REMAJA PUTRI"
    },
    
    # Subtheme 2: Keberlanjutan Lingkungan
    {
        "subtheme": "Subtema_2_Pangan_Lokal_Keberlanjutan_Lingkungan",
        "sub_id": 2,
        "filename": "NanoLipid_MinyakBekatul_MinumanSariBuah.pdf",
        "article_url": "https://ejournal3.undip.ac.id/index.php/jnc/article/view/41713",
        "title": "APLIKASI NANO-SIZE LIPID CARRIER (NLC) MINYAK BEKATUL (RBO) PADA MINUMAN SARI BUAH APEL DAN JERUK KOMERSIAL",
        "author_inst": "Journal of Nutrition College (JNC) UNDIP",
        "pangan_fokus": "Minyak Bekatul (Rice Bran Oil) & Nanoteknologi",
        "relevansi": "Upcycling limbah bekatul padi menggunakan enkapsulasi nano-lipid carrier ramah lingkungan untuk fortifikasi vitamin dan gamma oryzanol.",
        "ide_judul_esai": "NANO-RICE BRAN CARRIER: VALORISASI LIMBAH BEKATUL PADI SEBAGAI NANO-FORTIFIKAN PANGAN RAMAH LINGKUNGAN"
    },
    {
        "subtheme": "Subtema_2_Pangan_Lokal_Keberlanjutan_Lingkungan",
        "sub_id": 2,
        "filename": "UbiJalar_Alternatif_PanganDarurat_Bencana.pdf",
        "article_url": "https://ejournal3.undip.ac.id/index.php/jnc/article/view/42005",
        "title": "VARIASI UBI JALAR SEBAGAI ALTERNATIF PANGAN DARURAT: LITERATURE REVIEW",
        "author_inst": "Journal of Nutrition College (JNC) UNDIP",
        "pangan_fokus": "Ubi Jalar Ungu & Kuning Lokal",
        "relevansi": "Pangan tahan iklim (climate-resilient crop) dengan emisi karbon rendah sebagai ransum pangan darurat berkelanjutan.",
        "ide_judul_esai": "SWEET RESILIENCE: EKSPLORASI UBI JALAR LOKAL SEBAGAI PANGAN DARURAT BERKELANJUTAN DAN TAHAN IKLIM"
    },

    # Subtheme 3: Penggerak Ekonomi Masyarakat & UMKM
    {
        "subtheme": "Subtema_3_Konsumsi_Berkelanjutan_Penggerak_Ekonomi",
        "sub_id": 3,
        "filename": "Tepung_UbiJalarMadu_Maltodekstrin_UMKM.pdf",
        "article_url": "https://ejournal3.undip.ac.id/index.php/jnc/article/view/33348",
        "title": "RENDEMEN, SWELLING POWER, KADAR AIR, TOTAL PADATAN TERLARUT, DAN WARNA TEPUNG UBI JALAR MADU DENGAN VARIASI SUBSTITUSI FILLER MALTODEKSTRIN",
        "author_inst": "Journal of Nutrition College (JNC) UNDIP",
        "pangan_fokus": "Tepung Ubi Jalar Madu & Hilirisasi UMKM",
        "relevansi": "Teknologi pengolahan tepung umbi lokal bernilai jual tinggi untuk menggantikan terigu impor di tingkat UMKM pedesaan.",
        "ide_judul_esai": "HILIRISASI TEPUNG UBI MADU: STRATEGI SUBSTITUSI TERIGU IMPOR SEBAGAI PENGGERAK EKONOMI AGROINDUSTRI UMKM"
    },
    {
        "subtheme": "Subtema_3_Konsumsi_Berkelanjutan_Penggerak_Ekonomi",
        "sub_id": 3,
        "filename": "Cilok_Substitusi_KacangKedelai_UMKM.pdf",
        "article_url": "https://ejournal3.undip.ac.id/index.php/jnc/article/view/37505",
        "title": "PENGARUH PENAMBAHAN TEPUNG KACANG KEDELAI TERHADAP KADAR PROTEIN DAN MUTU ORGANOLEPTIK CILOK",
        "author_inst": "Journal of Nutrition College (JNC) UNDIP",
        "pangan_fokus": "Jajanan Lokal Cilok & Kedelai Lokal",
        "relevansi": "Peningkatan gizi jajanan kaki lima / street food melalui substitusi nabati lokal untuk meningkatkan omzet dan nilai jual pedagang UMKM.",
        "ide_judul_esai": "REVOLUSI JAJANAN STREET FOOD: FORTIFIKASI KEDELAI PADA CILOK UNTUK PENINGKATAN GIZI DAN OMZET UMKM KULINER"
    }
]

print("=== STARTING DIRECT PDF DOWNLOAD PROCESS ===")
downloaded_count = 0

for item in targets:
    sub_dir = os.path.join(base_dir, item['subtheme'])
    dest_path = os.path.join(sub_dir, item['filename'])
    
    if os.path.exists(dest_path) and os.path.getsize(dest_path) > 10000:
        print(f"[ALREADY EXISTS] {item['filename']} ({os.path.getsize(dest_path)} bytes)")
        item['pdf_path'] = dest_path
        downloaded_count += 1
        continue
        
    print(f"Resolving: {item['title'][:50]}...")
    dl_url = resolve_pdf(item['article_url'])
    if not dl_url:
        print(f"[FAILED TO RESOLVE] {item['article_url']}")
        continue
        
    try:
        req = urllib.request.Request(dl_url, headers=hdr)
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = resp.read()
            if b'%PDF' in data[:1024]:
                with open(dest_path, 'wb') as f:
                    f.write(data)
                print(f"[DOWNLOADED OK] {item['filename']} ({len(data)} bytes)")
                item['pdf_path'] = dest_path
                downloaded_count += 1
            else:
                print(f"[NOT VALID PDF] {item['filename']} ({len(data)} bytes)")
    except Exception as e:
        print(f"[DOWNLOAD ERROR] {item['filename']} -> {e}")

print(f"\nTotal targets processed: {len(targets)}, successfully acquired: {downloaded_count}")

# Save detailed json report
with open(r"c:\Users\Davy\Documents\ideessay\targets_downloaded.json", "w", encoding="utf-8") as f:
    json.dump(targets, f, indent=2)
