"""Copy the built site to the deploy folder with clean addresses.

site/aviation.html stays a file (Vercel serves it at /aviation with cleanUrls),
but every link, canonical, sitemap entry and script reference points at /aviation,
so visitors and search engines never hit a redirect. Usage: python3 clean_urls.py SRC DST
"""
import os, re, shutil, sys

src, dst = sys.argv[1], sys.argv[2]
pages = sorted(f[:-5] for f in os.listdir(src) if f.endswith('.html') and f != '404.html')
names = '|'.join(re.escape(p) for p in pages)
# absolute addresses first, then relative ones in href, JSON-LD, JS strings and the sitemap
ABS = re.compile(r'https://carbonheading\.com/(' + names + r')\.html')
REL = re.compile(r'(?<![\w/.-])(' + names + r')\.html(?=[#?"\'`<\s)]|$)')

def fix(text):
    text = ABS.sub(lambda m: 'https://carbonheading.com/' + ('' if m[1] == 'index' else m[1]), text)
    return REL.sub(lambda m: '/' if m[1] == 'index' else '/' + m[1], text)

if os.path.exists(dst):
    shutil.rmtree(dst)
shutil.copytree(src, dst)
for root, _, files in os.walk(dst):
    for f in files:
        if f.endswith(('.html', '.js', '.xml', '.txt')):
            path = os.path.join(root, f)
            with open(path, encoding='utf-8') as fh:
                t = fh.read()
            t2 = fix(t)
            if t2 != t:
                with open(path, 'w', encoding='utf-8') as fh:
                    fh.write(t2)
print(f'clean addresses for {len(pages)} pages written to {dst}')
