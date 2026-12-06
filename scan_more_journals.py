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

def scan_jnc_issues():
    jnc_archive = 'https://ejournal3.undip.ac.id/index.php/jnc/issue/archive'
    html = get_html(jnc_archive)
    issue_urls = list(dict.fromkeys(re.findall(r'href="(https://ejournal3\.undip\.ac\.id/index\.php/jnc/issue/view/\d+)"', html)))
    print(f"JNC total issues: {len(issue_urls)}")
    
    keywords = [
        'tepung', 'cookies', 'snack bar', 'bar', 'biskuit', 'flakes', 'substitusi', 
        'kelor', 'bekatul', 'sorgum', 'mocaf', 'porang', 'ganyong', 'koro', 'ubi', 
        'ampas', 'cangkang', 'kulit', 'edible', 'limbah', 'ikan', 'tempe', 'tahu',
        'fungsional', 'anemia', 'stunting', 'serat', 'antioksidan', 'sinbiotik',
        'organoleptik', 'daya terima', 'formulasi', 'ekonomi', 'umkm', 'pangan lokal'
    ]
    
    selected_articles = []
    # check issues from 2 to 15 (recent 3-4 years)
    for issue_url in issue_urls[:16]:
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
                selected_articles.append({'title': title_clean, 'url': url})

    return selected_articles

# Also scan Jurnal Aplikasi Teknologi Pangan (JATP UNDIP - Sinta 2, highly focused on food processing & sustainable food)
def scan_jatp_issues():
    jatp_archive = 'https://ejournal.undip.ac.id/index.php/jatp/issue/archive'
    html = get_html(jatp_archive)
    issue_urls = list(dict.fromkeys(re.findall(r'href="(https://ejournal\.undip\.ac\.id/index\.php/jatp/issue/view/\d+)"', html)))
    print(f"JATP total issues: {len(issue_urls)}")
    
    keywords = [
        'tepung', 'karakteristik', 'fungsional', 'antioksidan', 'edible', 'serat',
        'biodegradable', 'kulit', 'ampas', 'limbah', 'fermentasi', 'pangan lokal',
        'ubi', 'singkong', 'sorgum', 'mocaf', 'bekatul', 'kelor', 'ekstrak'
    ]
    
    selected = []
    for issue_url in issue_urls[:8]:
        i_html = get_html(issue_url)
        matches = re.findall(r'<div class="title">\s*<a[^>]*href="([^"]+)"[^>]*>([^<]+)</a>', i_html)
        if not matches:
            matches = re.findall(r'<a[^>]*href="(https://ejournal\.undip\.ac\.id/index\.php/jatp/article/view/\d+)"[^>]*>([^<]+)</a>', i_html)
        for url, title in matches:
            title_clean = " ".join(title.strip().split())
            if 'PDF' in title_clean or len(title_clean) < 15:
                continue
            lower_title = title_clean.lower()
            if any(k in lower_title for k in keywords):
                selected.append({'title': title_clean, 'url': url})
    return selected

found_jnc = scan_jnc_issues()
print(f"Matched JNC articles: {len(found_jnc)}")

found_jatp = scan_jatp_issues()
print(f"Matched JATP articles: {len(found_jatp)}")

all_found = found_jnc + found_jatp
with open(r'c:\Users\Davy\Documents\ideessay\candidates_journals.json', 'w', encoding='utf-8') as f:
    json.dump(all_found, f, indent=2)

print("Saved all candidates. Sample:")
for item in all_found[:10]:
    print("-", item['title'])
