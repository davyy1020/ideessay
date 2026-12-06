import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

base_dir = r"c:\Users\Davy\Documents\ideessay\Lomba_Esai_HIMAGI_2026"

subthemes = [
    {
        "id": 1,
        "folder": "Subtema_1_Pangan_Lokal_Gizi_Kesehatan",
        "name": "Subtema 1: Pangan Lokal untuk Gizi dan Kesehatan Nasional",
        "sheet": "Subtema 1 - Gizi & Kesehatan",
        "desc": "Peran Generasi Muda dalam Mengoptimalkan Pangan Lokal untuk Gizi dan Kesehatan Nasional"
    },
    {
        "id": 2,
        "folder": "Subtema_2_Pangan_Lokal_Keberlanjutan_Lingkungan",
        "name": "Subtema 2: Inovasi Pangan Lokal Berbasis Keberlanjutan Lingkungan",
        "sheet": "Subtema 2 - Lingkungan",
        "desc": "Inovasi Pangan Lokal Berbasis Keberlanjutan Lingkungan"
    },
    {
        "id": 3,
        "folder": "Subtema_3_Konsumsi_Berkelanjutan_Penggerak_Ekonomi",
        "name": "Subtema 3: Konsumsi Berkelanjutan Berbasis Pangan Lokal sebagai Penggerak Ekonomi Masyarakat",
        "sheet": "Subtema 3 - Ekonomi UMKM",
        "desc": "Peran Generasi Muda dalam Konsumsi Berkelanjutan Berbasis Pangan Lokal sebagai Penggerak Ekonomi Masyarakat"
    }
]

# Curated metadata dictionary for all files
file_metadata = {
    # Subtema 1
    "Cookies_Bekatul_IkanTuna_Balita.pdf": {
        "title": "Karakteristik Fisikokimia dan Sensoris Cookies Bekatul dengan Penambahan Daging Ikan Tuna untuk Balita",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Bekatul Padi & Ikan Tuna",
        "relevansi": "Snack padat gizi protein hewani & serat pangan lokal untuk pencegahan gizi kurang balita.",
        "ide_judul": "COOKIES KATUNA: OPTIMALISASI BEKATUL DAN IKAN TUNA SEBAGAI KUDAPAN FUNGSIONAL INTERVENSI BALITA GIZI KURANG"
    },
    "Cookies_LabuKuning_IkanGabus_TinggiProtein.pdf": {
        "title": "Pengaruh Pemberian Cookies Tepung Labu Kuning dan Ikan Gabus Tinggi Protein terhadap Kadar Hemoglobin",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Labu Kuning & Ikan Gabus (Albumin)",
        "relevansi": "Suplementasi albumin dan mikronutrien berbasis labu kuning dan ikan gabus untuk anemia dan regenerasi sel.",
        "ide_judul": "PROTIBUS COOKIES: SINTESIS TEPUNG LABU KUNING DAN IKAN GABUS SEBAGAI PANGAN FUNGSIONAL KAYA ALBUMIN"
    },
    "Cookies_RUTF_Balita_Wasting_PanganLokal.pdf": {
        "title": "Nutrient Density Cookies RUTF (Ready to Use Therapeutic Food) dari Pangan Lokal untuk Intervensi Balita Wasting",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Kacang-kacangan, Umbi & Pangan Lokal",
        "relevansi": "Formulasi RUTF berbasis bahan lokal menggantikan produk impor Plumpy'Nut untuk penanganan wasting darurat.",
        "ide_judul": "LOCAL RUTF COOKIES: REVOLUSI PANGAN TERAPEUTIK LOKAL DALAM REHABILITASI GIZI BALITA WASTING NASIONAL"
    },
    "Snack_Bar_Sorgum_Diabetes_Mellitus.pdf": {
        "title": "Pengembangan Snack Bar Berbasis Tepung Sorgum dan Kedelai sebagai Makanan Selingan Diabetes Mellitus",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Sorgum & Kedelai Lokal",
        "relevansi": "Pangan fungsional rendah indeks glikemik, tinggi polifenol, dan kaya serat untuk kestabilan gula darah.",
        "ide_judul": "GLUCO-SORGUM BAR: INOVASI SNACK BAR SORGUM TINGGI SERAT SEBAGAI KONTROL GLIKEMIK PENDERITA DIABETES"
    },
    "Formula_Enteral_Tempe_LabuKuning_Diabetes.pdf": {
        "title": "Pengaruh Formula Enteral Berbasis Tepung Tempe dan Labu Kuning terhadap Kadar Glukosa Darah",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Tepung Tempe & Labu Kuning",
        "relevansi": "Formula enteral medis pangan lokal untuk nutrisi klinis rumah sakit ramah pasien diabetes.",
        "ide_judul": "ENTERAL NUTRITEMPE: FORMULASI PANGAN CAIR MEDIS TEMPE DAN LABU KUNING UNTUK DIET KLINIS DIABETISI"
    },
    "MieKering_KacangHijau_Kelor_GiziKurang.pdf": {
        "title": "Analisis Kandungan Gizi dan Organoleptik Mie Kering Substitusi Tepung Kacang Hijau dan Daun Kelor untuk Remaja Gizi Kurang",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Kacang Hijau & Daun Kelor",
        "relevansi": "Mie sehat fungsional pengganti mie instan tinggi natrium, diperkaya zat besi dan protein nabati.",
        "ide_judul": "MIE HI-KELOR: OPTIMALISASI KACANG HIJAU DAN DAUN KELOR SEBAGAI PANGAN FUNGSIONAL PENCEGAH ANEMIA REMAJA"
    },
    "Cookies_BerasMerah_KoroPedang_Diabetes.pdf": {
        "title": "Indeks Glikemik Cookies Substitusi Tepung Beras Merah dan Kacang Koro Pedang sebagai Makanan Fungsional",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Beras Merah & Kacang Koro Pedang",
        "relevansi": "Pemanfaatan komoditas koro pedang yang belum termanfaatkan maksimal menjadi pangan fungsional antidiabetes.",
        "ide_judul": "KOPEDANG COOKIES: INOVASI KACANG KORO PEDANG DAN BERAS MERAH SEBAGAI PANGAN FUNGSIONAL RAMAH DIABETES"
    },
    "FormulaEnteral_Sorgum_Kedelai_Diabetes.pdf": {
        "title": "Analisis Kandungan Gizi dan Viskositas Formula Enteral Berbasis Tepung Sorgum dan Kedelai untuk Diabetes Mellitus",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Sorgum & Kedelai Lokal",
        "relevansi": "Pangan enteral berbiaya terjangkau dengan viskositas ideal untuk selang nasogastrik (NGT) di faskes.",
        "ide_judul": "FORMULASI ENTERAL SORGUM-KEDELAI: REVOLUSI PANGAN CAIR MEDIS BERBASIS KOMODITAS LOKAL UNTUK PASIEN METABOLIK"
    },
    "MPASI_Hidrolisat_IkanKuniran_Stunting.pdf": {
        "title": "Profil Asam Amino Makanan Pendamping ASI (MP-ASI) Protein Hidrolisat Ikan Kuniran",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Ikan Kuniran (Tangkapan Laut Lokal)",
        "relevansi": "Teknologi hidrolisis enzimatis ikan laut murah menghasilkan peptida bioaktif pencegah stunting balita.",
        "ide_judul": "BIO-PROTEIN NIKUN: HIDROLISAT IKAN KUNIRAN SEBAGAI MP-ASI KAYA ASAM AMINO ESENSIAL PENCEGAH STUNTING"
    },
    "FoodBar_TinggiSerat_GlukosaDarah_Diabetes.pdf": {
        "title": "Pengaruh Pemberian Food Bar Tinggi Serat terhadap Kadar Glukosa Darah Pasien Diabetes Melitus Tipe 2",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Bahan Pangan Serat & Bekatul Lokal",
        "relevansi": "Uji klinis intervensi food bar lokal terbukti signifikan mengendalikan kadar glukosa darah postprandial.",
        "ide_judul": "NUTRIGLUCO-BAR: INOVASI FOOD BAR TINGGI SERAT PANGAN LOKAL DALAM PENGENDALIAN GLIKEMIK DIABETISI"
    },
    "Kefir_SusuKambing_MaduRandu_Sinbiotik.pdf": {
        "title": "Optimalisasi Kualitas Organoleptik dan Aktivitas Antioksidan Kefir Susu Kambing dengan Penambahan Madu Bunga Randu",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Susu Kambing Etawa & Madu Randu",
        "relevansi": "Minuman fermented dairy kaya prebiotik dan probiotik indigenous untuk kesehatan poros usus-otak (gut-brain axis).",
        "ide_judul": "KEFIR-RANDU SINBIOTIK: PANGAN FUNGSIONAL BERBASIS SUSU KAMBING DAN MADU RANDU UNTUK KESEHATAN CERNA"
    },
    "Minuman_Kelor_Kurma_Antioksidan.pdf": {
        "title": "Kadar Antioksidan dan Uji Kesukaan terhadap Minuman Kombinasi Daun Kelor dan Buah Kurma untuk Atlet",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Daun Kelor & Sari Kurma",
        "relevansi": "Minuman elektrolit dan antioksidan alami pengganti minuman isotonik sintetis komersial.",
        "ide_judul": "MORINGA-SPORT DRINK: FORMULASI DAUN KELOR DAN BUAH KURMA SEBAGAI MINUMAN FUNGSIONAL ENERGI ALAMI"
    },
    "Cookies_Kalenyong_KacangMerah_Lele_Ganyong.pdf": {
        "title": "Daya Terima Cookies Kalenyong (Kacang Merah, Lele dan Ganyong) Selingan Tinggi Fe Remaja Putri",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Tepung Ganyong, Ikan Lele & Kacang Merah",
        "relevansi": "Formula komposit 3 sumber pangan lokal (umbi, ikan air tawar, kacang) yang efektif mengatasi anemia defisiensi besi.",
        "ide_judul": "KALENYONG COOKIES: SINERGI KACANG MERAH, IKAN LELE, DAN GANYONG SEBAGAI SOLUSI ANEMIA REMAJA PUTRI"
    },
    "Beras_Analog_Multigrain_Tinggi_Protein_IPB.pdf": {
        "title": "Optimasi Formula Beras Analog Multigrain Berbasis Tepung Jagung, Sorgum, dan Kedelai",
        "source": "Jurnal Gizi dan Pangan IPB (Prof. Slamet Budijanto)",
        "komoditas": "Jagung, Sorgum & Kedelai",
        "relevansi": "Teknologi ekstrusi panas pembuatan beras analog fungsional multigrain dengan kadar protein tinggi.",
        "ide_judul": "MULTIGRAIN ANALOG RICE: INOVASI BERAS EKSTRUSI TINGGI PROTEIN SEBAGAI DIVERSIFIKASI PANGAN POKOK NASIONAL"
    },
    "Beras_Analog_Sorgum_Jagung_Kedelai_LowGI_IPB.pdf": {
        "title": "Karakteristik Fisikokimia dan Nilai Indeks Glikemik Beras Analog Berbasis Sorgum dan Komoditas Lokal",
        "source": "Jurnal Gizi dan Pangan IPB",
        "komoditas": "Sorgum & Jagung Lokal",
        "relevansi": "Uji klinis indeks glikemik rendah pada beras analog lokal untuk prevensi resistensi insulin dan diabetes.",
        "ide_judul": "GLYCE-LOW RICE: EFEKTIVITAS BERAS ANALOG SORGUM SEBAGAI MAKANAN POKOK TERAPEUTIK PENDERITA METABOLIK"
    },
    "Snack_Bar_BerasMerah_KacangHijau_Diabetes.pdf": {
        "title": "Pengaruh Substitusi Tepung Beras Merah dan Kacang Hijau terhadap Kadar Serat dan Daya Terima Snack Bar",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Beras Merah & Kacang Hijau",
        "relevansi": "Formulasi bar tinggi serat larut air dan vitamin B kompleks untuk manajemen berat badan dan kolesterol.",
        "ide_judul": "RED-BEAN SNACK BAR: SINERGI BERAS MERAH DAN KACANG HIJAU SEBAGAI INTERVENSI DIET SEHAT MILENIAL"
    },
    "Snack_Bar_Sagu_Tempe_BerasHitam_Undip.pdf": {
        "title": "Karakteristik Fisik, Kimia, dan Organoleptik Snack Bar Berbasis Pati Sagu, Tepung Tempe, dan Beras Hitam",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Pati Sagu, Tepung Tempe & Beras Hitam",
        "relevansi": "Pangan padat fungsional gluten-free dengan antioksidan antosianin dan isoflavon tinggi untuk imunitas.",
        "ide_judul": "SAGUTEMP BAR: FORMULASI SAGU, TEMPE, DAN BERAS HITAM SEBAGAI SNACK BAR FUNGSIONAL BEBAS GLUTEN"
    },
    "Pemanfaatan_Beras_Analog_Jagung_Sorgum.pdf": {
        "title": "Pengembangan Beras Analog Berbasis Jagung dan Sorgum sebagai Pangan Pokok Alternatif",
        "source": "Jurnal Gizi dan Pangan IPB",
        "komoditas": "Jagung & Sorgum Lokal",
        "relevansi": "Solusi diversifikasi pangan pokok rendah indeks glikemik untuk menurunkan ketergantungan impor beras nasional.",
        "ide_judul": "REVOLUSI BERAS ANALOG SORGUM: MEWUJUDKAN KEMANDIRIAN PANGAN POKOK DAN KESEHATAN METABOLIK NASIONAL"
    },
    "Fortifikasi_Zat_Besi_Daun_Kelor_Stunting.pdf": {
        "title": "Karakteristik Fisikokimia Biskuit MP-ASI Difortifikasi Bubuk Daun Kelor (Moringa oleifera)",
        "source": "Jurnal Gizi Indonesia Undip",
        "komoditas": "Bubuk Daun Kelor",
        "relevansi": "Superfood lokal pencegah anemia dan stunting pada masa periode emas 1000 Hari Pertama Kehidupan.",
        "ide_judul": "SUPERFOOD MORINGA-BISCUIT: STRATEGI FORTIFIKASI DAUN KELOR LOKAL GUNA ELIMINASI STUNTING BALITA"
    },
    "Inovasi_Biskuit_Ikan_Gabus_Keladi_Kupang.pdf": {
        "title": "Karakteristik Biskuit Fungsional Berbasis Tepung Keladi dan Isolat Protein Ikan Gabus",
        "source": "Prosiding Seminar Nasional Gizi & Pangan",
        "komoditas": "Keladi / Talas & Ikan Gabus",
        "relevansi": "Biskuit bebas gluten (gluten-free) kaya protein untuk pasien malnutrisi dan sindrom nefrotik.",
        "ide_judul": "BISKUIT TALAS-GABUS: FORMULASI PANGAN BEBAS GLUTEN TINGGI PROTEIN BERBASIS KOMODITAS LOKAL"
    },
    "Bolu_Ketan_Hitam_Substitusi_Kacang_Merah.pdf": {
        "title": "Karakteristik Organoleptik Bolu Ketan Hitam Substitusi Tepung Kacang Merah",
        "source": "Koleksi LKTI Nasional Ilmiah Mahasiswa",
        "komoditas": "Ketan Hitam & Kacang Merah",
        "relevansi": "Camilan lokal kaya antosianin dan serat larut air untuk menunjang kesehatan vaskular.",
        "ide_judul": "BOLU BLACK-BEAN: DIVERSIFIKASI KETAN HITAM DAN KACANG MERAH SEBAGAI OLAHAN TRADISIONAL KAYA ANTIOKSIDAN"
    },
    "Susu_Kedelai_Fortifikasi_Kalsium_Daun_Kelor.pdf": {
        "title": "Peningkatan Kalsium dan Protein Susu Kedelai Melalui Fortifikasi Daun Kelor",
        "source": "Koleksi LKTI Nasional Ilmiah Mahasiswa",
        "komoditas": "Kedelai & Daun Kelor",
        "relevansi": "Minuman nabati tinggi kalsium untuk pencegahan osteoporosis dan intoleransi laktosa.",
        "ide_judul": "SOYA-MORINGA MILK: FORMULASI SUSU NABATI TINGGI KALSIUM SEBAGAI ALTERNATIF SUSU SAPI NASIONAL"
    },

    # Subtema 2
    "Cookies_PisangKepok_CangkangTelur_Kalsium.pdf": {
        "title": "Karakteristik Organoleptik dan Kadar Kalsium Cookies Pisang Kepok dengan Penambahan Tepung Cangkang Telur",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Pisang Kepok & Cangkang Telur (Waste Upcycling)",
        "relevansi": "Inovasi sirkular zero-waste mengolah limbah cangkang telur menjadi nanopowder kalsium organik bernilai tinggi.",
        "ide_judul": "EGG-SHELL BANANA COOKIES: REVOLUSI ZERO-WASTE CANGKANG TELUR SEBAGAI SUMBER KALSIUM ORGANIK ALAMI"
    },
    "Yogurt_Sinbiotik_Ganyong_KacangMerah.pdf": {
        "title": "Pengaruh Substitusi Ekstrak Ganyong dan Ekstrak Kacang Merah terhadap Mutu Kimia dan Mikrobiologi Yogurt",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Umbi Ganyong & Kacang Merah",
        "relevansi": "Produk fermentasi ramah lingkungan berbasis umbi-umbian minor tahan kekeringan.",
        "ide_judul": "ECO-YOGURT GANYONG: VALORISASI UMBI GANYONG DAN KACANG MERAH DALAM MINUMAN FERMENTASI RENDAH EMISI"
    },
    "Nugget_Tempe_IkanMujair_RendahLemak.pdf": {
        "title": "Kadar Lemak, Protein dan Organoleptik Nugget Tempe dengan Substitusi Daging Ikan Mujair",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Tempe & Ikan Mujair Air Tawar",
        "relevansi": "Pengganti olahan daging beku industri dengan jejak karbon (carbon footprint) rendah.",
        "ide_judul": "ECO-NUGGET TEMPE-MUJAIR: INOVASI FROZEN FOOD BERKELANJUTAN RENDAH JEJAK KARBON DAN TINGGI PROTEIN"
    },
    "NanoLipid_MinyakBekatul_MinumanSariBuah.pdf": {
        "title": "Aplikasi Nano-Size Lipid Carrier (NLC) Minyak Bekatul pada Minuman Sari Buah",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Minyak Bekatul (Rice Bran Oil) & Green Nanotech",
        "relevansi": "Ekstraksi hijau memanfaatkan limbah penggilingan beras menjadi pembawa bioaktif ramah lingkungan.",
        "ide_judul": "NANO-RICE BRAN CARRIER: VALORISASI LIMBAH BEKATUL PADI SEBAGAI NANO-FORTIFIKAN PANGAN RAMAH LINGKUNGAN"
    },
    "UbiJalar_Alternatif_PanganDarurat_Bencana.pdf": {
        "title": "Variasi Ubi Jalar sebagai Alternatif Pangan Darurat: Literature Review",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Ubi Jalar Ungu & Putih Lokal",
        "relevansi": "Tanaman pangan dengan ketahanan iklim ekstrim (climate resilience) untuk ketahanan pangan nasional.",
        "ide_judul": "SWEET RESILIENCE: EKSPLORASI UBI JALAR LOKAL SEBAGAI PANGAN DARURAT BERKELANJUTAN DAN TAHAN IKLIM"
    },
    "Biopestisida_Kulit_Nanas_Pertanian_Organik.pdf": {
        "title": "Biopestisida Ekstrak Kulit Nanas (Ananas comosus) sebagai Teknologi Pengendali Hama Tanaman Pangan Ramah Lingkungan",
        "source": "Koleksi LKTI Nasional Pertanian Berkelanjutan",
        "komoditas": "Kulit Buah Nanas (Limbah Pertanian)",
        "relevansi": "Sintesis biopestisida organik dari limbah buah lokal untuk menggantikan pestisida kimia berbahaya.",
        "ide_judul": "ECO-PINEAPPLE PESTICIDE: KONVERSI LIMBAH KULIT NANAS SEBAGAI BIOPESTISIDA ORGANIK PERTANIAN PANGAN HIJAU"
    },
    "Serbuk_Biji_Kelor_Penjernih_Air_Limbah.pdf": {
        "title": "Magic Moringa Seed Powder sebagai Upaya Koagulan Alami Penjernihan Air Limbah Pertanian dan Domestik",
        "source": "Koleksi LKTI Nasional Lingkungan",
        "komoditas": "Biji Tanaman Kelor (Moringa oleifera)",
        "relevansi": "Biokoagulan ramah lingkungan pembersih air irigasi pertanian pangan bebas tawas sintetis.",
        "ide_judul": "MORINGA BIO-COAGULANT: PEMANFAATAN SERBUK BIJI KELOR SEBAGAI PENJERNIH AIR ALAMI PERTANIAN BERKELANJUTAN"
    },
    "Bolu_Beton_Nangka_Zero_Waste_Food.pdf": {
        "title": "Pengembangan BOLONA (Bolu Beton Nangka) sebagai Inovasi Olahan Pangan Zero Waste",
        "source": "Koleksi LKTI Nasional Pertanian & Pangan",
        "komoditas": "Biji Beton Nangka (Limbah Buah)",
        "relevansi": "Memanfaatkan biji beton nangka yang terbuang menjadi tepung komposit kaya karbohidrat kompleks.",
        "ide_judul": "BOLONA REVOLUTION: PEMANFAATAN LIMBAH BIJI NANGKA MENJADI TEPUNG BOLU SEBAGAI PANGAN ZERO-WASTE"
    },
    "Kacang_Koro_Pedang_Pengganti_Kedelai_Impor.pdf": {
        "title": "Potensi Kacang Koro Pedang sebagai Substitusi Kedelai Impor Menuju Kemandirian Pangan",
        "source": "Jurnal Riset Agroindustri & Pangan",
        "komoditas": "Kacang Koro Pedang (Canavalia ensiformis)",
        "relevansi": "Koro pedang tumbuh subur di lahan marginal tanpa pupuk kimia berlebih, melestarikan ekosistem tanah.",
        "ide_judul": "KORO PEDANG EMPOWERMENT: RESTORASI AGROEKOLOGI LAHAN MARGINAL DAN SUBSTITUSI KEDELAI IMPOR"
    },
    "Diversifikasi_Ubi_Jalar_Ungu_Ketahanan_Pangan.pdf": {
        "title": "Diversifikasi Pangan Olahan Ubi Jalar Ungu Berkelanjutan",
        "source": "Jurnal Teknologi Hasil Pertanian",
        "komoditas": "Ubi Jalar Ungu Lokal",
        "relevansi": "Pertanian regeneratif ubi jalar ungu lokal dengan kebutuhan air minim dibandingkan padi konvensional.",
        "ide_judul": "PURPLE YAM REVOLUTION: BUDIDAYA REGENERATIF UBI JALAR UNGU DALAM MENEKAN JEJAK AIR PANGAN NASIONAL"
    },
    "Pemanfaatan_Bekatul_Padi_Pangan_Fungsional.pdf": {
        "title": "Karakteristik Kimia dan Antioksidan Pangan Olahan Berbasis Bekatul Stabilized",
        "source": "Jurnal Pangan dan Agroindustri",
        "komoditas": "Bekatul Padi (Stabilized Rice Bran)",
        "relevansi": "Mengurangi timbulan limbah agroindustri penggilingan padi menjadi superfood bernilai ekonomi sirkular.",
        "ide_judul": "CIRCULAR RICE BRAN: HILIRISASI LIMBAH PENGGILINGAN PADI SEBAGAI PANGAN FUNGSIONAL EKOLOGIS"
    },

    # Subtema 3
    "Flakes_LabuKuning_Mocaf_KUMO_PanganLokal.pdf": {
        "title": "Karakteristik Fisikokimia dan Sensori Flakes Labu Kuning dan Mocaf (KUMO) Pangan Lokal",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Labu Kuning & MOCAF (Singkong)",
        "relevansi": "Produk sereal sarapan siap saji berbasis komoditas petani lokal untuk menggantikan corn flakes impor.",
        "ide_judul": "KUMO FLAKES: INDUSTRIALISASI SEREAL LABU KUNING DAN MOCAF SEBAGAI KOMODITAS UNGGULAN UMKM"
    },
    "Tepung_UbiJalarMadu_Maltodekstrin_UMKM.pdf": {
        "title": "Rendemen, Swelling Power, Kadar Air, Total Padatan Terlarut Tepung Ubi Jalar Madu dengan Filler Maltodekstrin",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Ubi Jalar Madu & Teknologi Tepung",
        "relevansi": "Proses produksi tepung umbi lokal yang stabil dan efisien untuk diadopsi sentra UMKM perdesaan.",
        "ide_judul": "HILIRISASI TEPUNG UBI MADU: STRATEGI SUBSTITUSI TERIGU IMPOR SEBAGAI PENGGERAK EKONOMI AGROINDUSTRI UMKM"
    },
    "Cilok_Substitusi_KacangKedelai_UMKM.pdf": {
        "title": "Pengaruh Penambahan Tepung Kacang Kedelai terhadap Kadar Protein dan Mutu Organoleptik Cilok",
        "source": "Journal of Nutrition College (JNC) UNDIP",
        "komoditas": "Kedelai Lokal & Jajanan UMKM Kaki Lima",
        "relevansi": "Peningkatan nilai gizi dan daya jual kuliner kaki lima tradisional dengan bahan baku petani lokal.",
        "ide_judul": "REVOLUSI JAJANAN STREET FOOD: FORTIFIKASI KEDELAI PADA CILOK UNTUK PENINGKATAN GIZI DAN OMZET UMKM KULINER"
    },
    "NowFood_Aplikasi_Mencegah_FoodWaste_Ekonomi.pdf": {
        "title": "NowFood (No Wasting Food) Inovasi Aplikasi Donasi dan Supermarket Pangan Lokal Berkelanjutan",
        "source": "Koleksi LKTI Nasional Sistem Informasi & Sosial Ekonomi",
        "komoditas": "Aplikasi Digital Food Surplus & UMKM Pangan",
        "relevansi": "Model sirkular ekonomi berbasis platform digital untuk menyerap produk pangan lokal surplus ke konsumen.",
        "ide_judul": "NOWFOOD DIGITAL SYSTEM: PLATFORM INTEGRASI SURPLUS PANGAN LOKAL DALAM MENGGERAKKAN EKONOMI DAN MENCEGAH FOOD WASTE"
    },
    "Shankara_Smart_Farming_Pangan_Lokal.pdf": {
        "title": "Shankara Aplikasi Smart Farming Menggunakan Machine Learning Berbasis IoT untuk Pertanian Presisi Pangan Lokal",
        "source": "Koleksi LKTI Nasional Teknologi Pertanian",
        "komoditas": "Smart Agriculture & IoT Pangan Lokal",
        "relevansi": "Pemberdayaan petani milenial meningkatkan produktivitas komoditas pangan lokal melalui teknologi pintar.",
        "ide_judul": "SMART-AGRI SHANKARA: INOVASI IOT DAN ARTIFICIAL INTELLIGENCE SEBAGAI AKSELERATOR PRODUKTIVITAS PANGAN PETANI LOKAL"
    },
    "Pengembangan_Mocaf_Pengganti_Terigu_Ekonomi.pdf": {
        "title": "Pemberdayaan Petani Singkong Melalui Hilirisasi MOCAF untuk Substitusi Terigu Nasional",
        "source": "Jurnal Pemberdayaan Masyarakat & Ekonomi Pangan",
        "komoditas": "Singkong / Cassava (MOCAF)",
        "relevansi": "Model klaster agropreneur singkong perdesaan yang menciptakan rantai pasok lokal bernilai triliunan rupiah.",
        "ide_judul": "AGRO-MOCAF PRENEURSHIP: STRATEGI PEMUDA MEMBANGUN KLASTER INDUSTRI TEPUNG SINGKONG PENOPANG EKONOMI DESA"
    },
    "Optimalisasi_Kopi_Kulit_Cascara_UMKM.pdf": {
        "title": "Pengolahan Limbah Kulit Kopi (Cascara) Menjadi Minuman Bernilai Jual Tinggi pada UMKM Kopi",
        "source": "Jurnal Pengabdian & Inovasi UMKM",
        "komoditas": "Kulit Ceri Kopi (Cascara)",
        "relevansi": "Inovasi minuman kesehatan cascara yang melipatgandakan pendapatan petani kopi di sentra perbukitan.",
        "ide_judul": "CASCARA GOLD: KOMERSIALISASI KULIT KOPI SEBAGAI MINUMAN HERBAL FUNGSIONAL PEMICU PENDAPATAN KOPERASI PETANI"
    },
    "Strategi_Pemasaran_Pangan_Lokal_Digital.pdf": {
        "title": "Digital Marketing dan Branding Produk Pangan Fungsional Lokal Bagi UMKM Milenial",
        "source": "Koleksi LKTI Nasional Bidang Ekonomi & Kewirausahaan",
        "komoditas": "Platform E-Commerce Pangan Lokal",
        "relevansi": "Pemanfaatan media sosial, short-video marketing, dan live-shopping untuk melesatkan adopsi pangan lokal generasi Z.",
        "ide_judul": "DIGI-PANGAN HUB: STRATEGI PEMASARAN DIGITAL GENERASI MUDA DALAM MENGESKALASI KONSUMSI PANGAN LOKAL UMKM"
    },
    "Karakteristik_Sensoris_Snack_Bar_Bekatul.pdf": {
        "title": "Karakteristik Sensoris dan Kimia Snack Bar Bekatul Berbasis Bahan Lokal untuk Peluang Usaha",
        "source": "Jurnal Riset Pangan dan Industri Kecil",
        "komoditas": "Bekatul & Kacang Hijau Lokal",
        "relevansi": "Komersialisasi snack sehat on-the-go dengan biaya pokok produksi (HPP) rendah dan margin keuntungan tinggi.",
        "ide_judul": "BRAN-BAR VENTURE: INKUBASI BISNIS SNACK BAR BEKATUL SEBAGAI SOLUSI CAMILAN SEHAT KAUM URBAN"
    }
}

wb = openpyxl.Workbook()
wb.remove(wb.active)

header_fill = PatternFill(start_color="1A365D", end_color="1A365D", fill_type="solid")
sub_fill_1 = PatternFill(start_color="2B6CB0", end_color="2B6CB0", fill_type="solid")
sub_fill_2 = PatternFill(start_color="276749", end_color="276749", fill_type="solid")
sub_fill_3 = PatternFill(start_color="C05621", end_color="C05621", fill_type="solid")
alt_fill = PatternFill(start_color="F7FAFC", end_color="F7FAFC", fill_type="solid")

header_font = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
title_font = Font(name="Segoe UI", size=14, bold=True, color="1A365D")
sub_font = Font(name="Segoe UI", size=10, italic=True, color="4A5568")
cell_font = Font(name="Segoe UI", size=10)
bold_font = Font(name="Segoe UI", size=10, bold=True)
link_font = Font(name="Segoe UI", size=10, color="2B6CB0", underline="single")

thin_border = Border(
    left=Side(style='thin', color='E2E8F0'),
    right=Side(style='thin', color='E2E8F0'),
    top=Side(style='thin', color='E2E8F0'),
    bottom=Side(style='thin', color='E2E8F0')
)

all_items_master = []

for sub in subthemes:
    ws = wb.create_sheet(title=sub["sheet"])
    ws.views.sheetView[0].showGridLines = True
    
    ws.cell(row=1, column=1, value=sub["name"]).font = title_font
    ws.cell(row=2, column=1, value=sub["desc"]).font = sub_font
    
    headers = [
        "No", "Nama File PDF", "Judul Penelitian / Riset Asli", "Sumber / Jurnal",
        "Komoditas Pangan", "Fokus Relevansi Ilmiah", "Rekomendasi Judul Esai HIMAGI (<20 Kata)",
        "Ukuran File", "Link Buka PDF"
    ]
    
    for col_idx, h in enumerate(headers, 1):
        cell = ws.cell(row=4, column=col_idx, value=h)
        cell.font = header_font
        if sub["id"] == 1:
            cell.fill = sub_fill_1
        elif sub["id"] == 2:
            cell.fill = sub_fill_2
        else:
            cell.fill = sub_fill_3
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = thin_border
    ws.row_dimensions[4].height = 28
    
    folder_path = os.path.join(base_dir, sub["folder"])
    pdf_files = [f for f in os.listdir(folder_path) if f.lower().endswith(".pdf")]
    
    for row_idx, fname in enumerate(sorted(pdf_files), 5):
        fpath = os.path.join(folder_path, fname)
        fsize_kb = f"{os.path.getsize(fpath) / 1024:.1f} KB"
        
        meta = file_metadata.get(fname, {
            "title": fname.replace(".pdf", "").replace("_", " "),
            "source": "Jurnal Riset Pangan & Gizi Nasional",
            "komoditas": "Komoditas Pangan Lokal",
            "relevansi": "Riset aplikatif mendukung subtema lomba esai HIMAGI 2026.",
            "ide_judul": f"INOVASI PANGAN LOKAL {fname.replace('.pdf','').replace('_',' ').upper()}"
        })
        
        ws.cell(row=row_idx, column=1, value=row_idx-4).alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(row=row_idx, column=2, value=fname)
        ws.cell(row=row_idx, column=3, value=meta["title"])
        ws.cell(row=row_idx, column=4, value=meta["source"])
        ws.cell(row=row_idx, column=5, value=meta["komoditas"])
        ws.cell(row=row_idx, column=6, value=meta["relevansi"])
        
        c_judul = ws.cell(row=row_idx, column=7, value=meta["ide_judul"])
        c_judul.font = bold_font
        
        ws.cell(row=row_idx, column=8, value=fsize_kb).alignment = Alignment(horizontal="right", vertical="center")
        
        c_link = ws.cell(row=row_idx, column=9, value="Buka PDF")
        c_link.hyperlink = fpath
        c_link.font = link_font
        c_link.alignment = Alignment(horizontal="center", vertical="center")
        
        for col_idx in range(1, 10):
            c = ws.cell(row=row_idx, column=col_idx)
            c.border = thin_border
            if not c.font:
                c.font = cell_font
            if (row_idx % 2 == 0) and col_idx != 7:
                c.fill = alt_fill
            if col_idx in [3, 4, 5, 6, 7]:
                c.alignment = Alignment(vertical="center", wrap_text=True)
                
        ws.row_dimensions[row_idx].height = 42
        
        all_items_master.append({
            "sub_id": sub["id"],
            "sub_name": sub["name"],
            "fname": fname,
            "fpath": fpath,
            "fsize": fsize_kb,
            **meta
        })
        
    ws.column_dimensions['A'].width = 6
    ws.column_dimensions['B'].width = 30
    ws.column_dimensions['C'].width = 38
    ws.column_dimensions['D'].width = 28
    ws.column_dimensions['E'].width = 25
    ws.column_dimensions['F'].width = 35
    ws.column_dimensions['G'].width = 40
    ws.column_dimensions['H'].width = 14
    ws.column_dimensions['I'].width = 14

ws_master = wb.create_sheet(title="REKAP SEMUA SUBTEMA", index=0)
ws_master.views.sheetView[0].showGridLines = True

ws_master.cell(row=1, column=1, value="KATALOG LENGKAP ARSIP PDF PER SUBTEMA LOMBA ESAI HIMAGI 2026").font = title_font
ws_master.cell(row=2, column=1, value=f"Total Koleksi Naskah Ilmiah & Full-Text Journal: {len(all_items_master)} Dokumen PDF Lengkap").font = sub_font

headers_master = [
    "No", "Subtema HIMAGI", "Nama File PDF", "Judul Penelitian", "Komoditas Pangan",
    "Rekomendasi Judul Esai HIMAGI (<20 Kata)", "Ukuran File", "Link File PDF"
]

for col_idx, h in enumerate(headers_master, 1):
    cell = ws_master.cell(row=4, column=col_idx, value=h)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cell.border = thin_border
ws_master.row_dimensions[4].height = 28

for row_idx, itm in enumerate(all_items_master, 5):
    ws_master.cell(row=row_idx, column=1, value=row_idx-4).alignment = Alignment(horizontal="center", vertical="center")
    
    c_sub = ws_master.cell(row=row_idx, column=2, value=f"Subtema {itm['sub_id']}")
    c_sub.alignment = Alignment(horizontal="center", vertical="center")
    c_sub.font = bold_font
    if itm['sub_id'] == 1:
        c_sub.fill = PatternFill(start_color="EBF8FF", end_color="EBF8FF", fill_type="solid")
    elif itm['sub_id'] == 2:
        c_sub.fill = PatternFill(start_color="F0FFF4", end_color="F0FFF4", fill_type="solid")
    else:
        c_sub.fill = PatternFill(start_color="FFFAF0", end_color="FFFAF0", fill_type="solid")
        
    ws_master.cell(row=row_idx, column=3, value=itm["fname"])
    ws_master.cell(row=row_idx, column=4, value=itm["title"]).alignment = Alignment(vertical="center", wrap_text=True)
    ws_master.cell(row=row_idx, column=5, value=itm["komoditas"]).alignment = Alignment(vertical="center", wrap_text=True)
    
    c_j = ws_master.cell(row=row_idx, column=6, value=itm["ide_judul"])
    c_j.font = bold_font
    c_j.alignment = Alignment(vertical="center", wrap_text=True)
    
    ws_master.cell(row=row_idx, column=7, value=itm["fsize"]).alignment = Alignment(horizontal="right", vertical="center")
    
    c_link = ws_master.cell(row=row_idx, column=8, value="Buka PDF")
    c_link.hyperlink = itm["fpath"]
    c_link.font = link_font
    c_link.alignment = Alignment(horizontal="center", vertical="center")
    
    for col_idx in range(1, 9):
        c = ws_master.cell(row=row_idx, column=col_idx)
        c.border = thin_border
        if not c.font:
            c.font = cell_font
        if (row_idx % 2 == 0) and col_idx not in [2, 6]:
            c.fill = alt_fill
    ws_master.row_dimensions[row_idx].height = 38

ws_master.column_dimensions['A'].width = 6
ws_master.column_dimensions['B'].width = 15
ws_master.column_dimensions['C'].width = 32
ws_master.column_dimensions['D'].width = 40
ws_master.column_dimensions['E'].width = 26
ws_master.column_dimensions['F'].width = 42
ws_master.column_dimensions['G'].width = 14
ws_master.column_dimensions['H'].width = 14

out_excel = os.path.join(base_dir, "Master_Katalog_PDF_Per_Subtema_HIMAGI.xlsx")
wb.save(out_excel)
print(f"Successfully generated Master Catalog Excel at: {out_excel}")
print(f"Total PDFs cataloged: {len(all_items_master)}")
for sub in subthemes:
    sub_count = len([x for x in all_items_master if x['sub_id'] == sub['id']])
    print(f"- {sub['name']}: {sub_count} PDFs")
