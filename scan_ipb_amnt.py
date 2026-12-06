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

# Test IPB Jurnal Gizi dan Pangan
ipb_url = 'https://journal.ipb.ac.id/index.php/jgizipangan/issue/archive'
ipb_html = get_html(ipb_url)
ipb_issues = list(dict.fromkeys(re.findall(r'href="(https://journal\.ipb\.ac\.id/index\.php/jgizipangan/issue/view/\d+)"', ipb_html)))
print(f"IPB JGP issues found: {len(ipb_issues)}")

# Test Unair Amerta Nutrition
amnt_url = 'https://e-journal.unair.ac.id/AMNT/issue/archive'
amnt_html = get_html(amnt_url)
amnt_issues = list(dict.fromkeys(re.findall(r'href="(https://e-journal\.unair\.ac\.id/AMNT/issue/view/\d+)"', amnt_html)))
print(f"Amerta Nutrition issues found: {len(amnt_issues)}")

ipb_articles = []
if ipb_issues:
    for issue in ipb_issues[:5]:
        i_html = get_html(issue)
        # matches
        matches = re.findall(r'<h[34] class="title">\s*<a[^>]*href="([^"]+)"[^>]*>([^<]+)</a>', i_html)
        if not matches:
            matches = re.findall(r'<a[^>]*href="(https://journal\.ipb\.ac\.id/index\.php/jgizipangan/article/view/\d+)"[^>]*>([^<]+)</a>', i_html)
        for u, t in matches:
            t_clean = " ".join(t.strip().split())
            if len(t_clean) > 15 and 'PDF' not in t_clean:
                ipb_articles.append({'title': t_clean, 'url': u, 'source': 'IPB JGP'})

print(f"IPB articles extracted: {len(ipb_articles)}")
for a in ipb_articles[:10]:
    print("- IPB:", a['title'])

amnt_articles = []
if amnt_issues:
    for issue in amnt_issues[:5]:
        i_html = get_html(issue)
        matches = re.findall(r'<h[34] class="title">\s*<a[^>]*href="([^"]+)"[^>]*>([^<]+)</a>', i_html)
        if not matches:
            matches = re.findall(r'<a[^>]*href="(https://e-journal\.unair\.ac\.id/AMNT/article/view/\d+)"[^>]*>([^<]+)</a>', i_html)
        for u, t in matches:
            t_clean = " ".join(t.strip().split())
            if len(t_clean) > 15 and 'PDF' not in t_clean:
                amnt_articles.append({'title': t_clean, 'url': u, 'source': 'Amerta Nutrition'})

print(f"Amerta Nutrition articles extracted: {len(amnt_articles)}")
for a in amnt_articles[:10]:
    print("- Amerta:", a['title'])
