import urllib.request
import re
import json

hdr = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def get_html(url):
    try:
        req = urllib.request.Request(url, headers=hdr)
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.read().decode('utf-8', errors='ignore')
    except Exception as e:
        return ""

def get_pdf_download_url(article_url):
    html = get_html(article_url)
    # look for pdf link
    # e.g. href="https://ejournal3.undip.ac.id/index.php/jnc/article/view/41062/29881"
    # or href=".../article/download/..."
    m = re.findall(r'href="(https://[^"]+/article/download/[^"]+)"', html)
    if m:
        return m[0]
    m_view = re.findall(r'href="(https://[^"]+/article/view/[0-9]+/[0-9]+)"', html)
    if m_view:
        view_url = m_view[0]
        # in OJS, replacing /view/ with /download/ gives direct pdf
        download_url = view_url.replace('/view/', '/download/')
        return download_url
    return None

test_urls = [
    ("Mie Kering Kacang Hijau Kelor", "https://ejournal3.undip.ac.id/index.php/jnc/article/view/41062"),
    ("Cookies Beras Merah Koro Pedang", "https://ejournal3.undip.ac.id/index.php/jnc/article/view/39148"),
    ("Formula Enteral Sorgum Kedelai", "https://ejournal3.undip.ac.id/index.php/jnc/article/view/38094"),
    ("MPASI Hidrolisat Ikan Kuniran", "https://ejournal3.undip.ac.id/index.php/jnc/article/view/40395"),
    ("Food Bar Serat Diabetes", "https://ejournal3.undip.ac.id/index.php/jnc/article/view/35408"),
    ("Tepung Ubi Jalar Madu", "https://ejournal3.undip.ac.id/index.php/jnc/article/view/33348"),
    ("Kefir Madu Randu", "https://ejournal3.undip.ac.id/index.php/jnc/article/view/34506"),
    ("Cookies Kalenyong Kacang Merah Lele Ganyong", "https://ejournal3.undip.ac.id/index.php/jnc/article/view/47343"),
    ("Leunca Anti-Obesity", "https://e-journal.unair.ac.id/AMNT/article/view/58362")
]

for label, u in test_urls:
    dl = get_pdf_download_url(u)
    print(label, "->", dl)
