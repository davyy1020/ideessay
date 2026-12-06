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

# Scan JNC issues
jnc_archive = 'https://ejournal3.undip.ac.id/index.php/jnc/issue/archive'
html = get_html(jnc_archive)
issue_urls = list(dict.fromkeys(re.findall(r'href="(https://ejournal3\.undip\.ac\.id/index\.php/jnc/issue/view/\d+)"', html)))
print(f"JNC Issues found: {len(issue_urls)}")

# Scan articles from recent 3 issues
articles = []
for issue_url in issue_urls[:4]:
    i_html = get_html(issue_url)
    # find article links
    # typically href="https://ejournal3.undip.ac.id/index.php/jnc/article/view/..."
    matches = re.findall(r'<div class="title">\s*<a[^>]*href="([^"]+)"[^>]*>([^<]+)</a>', i_html)
    if not matches:
        matches = re.findall(r'<a[^>]*href="(https://ejournal3\.undip\.ac\.id/index\.php/jnc/article/view/\d+)"[^>]*>([^<]+)</a>', i_html)
    for m in matches:
        url, title = m[0], m[1].strip()
        if 'PDF' not in title and len(title) > 10:
            articles.append({'title': title, 'url': url})

print(f"Total articles extracted: {len(articles)}")
for a in articles[:15]:
    print("-", a['title'])

# Save to scratch
with open(r'c:\Users\Davy\Documents\ideessay\found_jnc_articles.json', 'w', encoding='utf-8') as f:
    json.dump(articles, f, indent=2)
