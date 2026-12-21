"""Copy the built site to the deploy folder with clean addresses.

site/aviation.html stays a file (Vercel serves it at /aviation with cleanUrls),
but every link, canonical, sitemap entry and script reference points at /aviation,
so visitors and search engines never hit a redirect. Usage: python3 clean_urls.py SRC DST
"""
import os, re, shutil, sys

src, dst = sys.argv[1], sys.argv[2]
pages = []
for root, _, files in os.walk(src):
    for f in files:
        if f.endswith('.html') and f not in ('404.html',):
            pages.append(os.path.relpath(os.path.join(root, f), src)[:-5].replace(os.sep, '/'))
pages.sort(key=len, reverse=True)
names = '|'.join(re.escape(p) for p in pages)
# absolute addresses first, then relative ones (optionally ../ from a language folder) in href, JSON-LD, JS strings and the sitemap
ABS = re.compile(r'https://carbonheading\.com/(' + names + r')\.html')
REL = re.compile(r'(?<![\w/.-])(?:\.\./)?(' + names + r')\.html(?=[#?"\'`<\s)]|$)')

def clean(name):
    if name == 'index': return '/'
    if name.endswith('/index'): return '/' + name[:-6]
    return '/' + name

def fix(text):
    text = ABS.sub(lambda m: 'https://carbonheading.com' + ('' if m[1] == 'index' else clean(m[1])), text)
    return REL.sub(lambda m: clean(m[1]), text)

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
