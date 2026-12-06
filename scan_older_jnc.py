import urllib.request
import re
import os
import json

hdr = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def get_html(url):
    try:
        req = urllib.request.Request(url, headers=hdr)
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.read().decode('utf-8', errors='ignore')
    except Exception as e:
        return ""

# Scan remaining JNC issues (issues 16 to 25)
jnc_archive = 'https://ejournal3.undip.ac.id/index.php/jnc/issue/archive'
html = get_html(jnc_archive)
issue_urls = list(dict.fromkeys(re.findall(r'href="(https://ejournal3\.undip\.ac\.id/index\.php/jnc/issue/view/\d+)"', html)))

more_articles = []
keywords = [
    'tepung', 'cookies', 'snack bar', 'bar', 'biskuit', 'flakes', 'substitusi', 
    'kelor', 'bekatul', 'sorgum', 'mocaf', 'porang', 'ganyong', 'koro', 'ubi', 
    'ampas', 'cangkang', 'kulit', 'edible', 'limbah', 'ikan', 'tempe', 'tahu',
    'fungsional', 'anemia', 'stunting', 'serat', 'antioksidan', 'sinbiotik',
    'organoleptik', 'daya terima', 'formulasi', 'ekonomi', 'umkm', 'pangan lokal',
    'beras analog', 'jelly', 'permen', 'kerupuk', 'nugget', 'mie'
]

for issue_url in issue_urls[16:]:
    i_html = get_html(issue_url)
    matches = re.findall(r'<div class="title">\s*<a[^>]*href="([^"]+)"[^>]*>([^<]+)</a>', i_html)
    if not matches:
        matches = re.findall(r'<a[^>]*href="(https://ejournal3\.undip\.ac\.id/index\.php/jnc/article/view/\d+)"[^>]*>([^<]+)</a>', i_html)
    for url, title in matches:
        title_clean = " ".join(title.strip().split())
        if 'PDF' in title_clean or len(title_clean) < 15:
            continue
        lower_title = title_clean.lower()
        if any(k in lower_title for k in keywords):
            more_articles.append({'title': title_clean, 'url': url})

print(f"Additional matched JNC articles from older issues: {len(more_articles)}")
for x in more_articles[:10]:
    print("-", x['title'])

with open(r'c:\Users\Davy\Documents\ideessay\candidates_more_jnc.json', 'w', encoding='utf-8') as f:
    json.dump(more_articles, f, indent=2)
