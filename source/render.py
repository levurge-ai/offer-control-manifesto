import subprocess, sys, re, pymupdf, pathlib
S = pathlib.Path(sys.argv[1]); src = S/'oc-mnf-1.html'; out = S/'oc-mnf-1.pdf'; tmp = S/'oc-mnf-1.render.html'
CH = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
heads = {'s1':'The Offer Control™ Standard','s2':'The Offer Wars','s3':'Why Offers Need a System','s4':'Foundational Principles of Offer','s5':'Economic Ripples at Scale','s6':'The Offer System.','s7':'Proof of Sale.','s8':'The Builders’ Oath.','s9':'Joining.'}
def render(html):
    tmp.write_text(html, encoding='utf-8')
    subprocess.run([CH,'--headless=new','--disable-gpu','--no-pdf-header-footer','--virtual-time-budget=8000',f'--print-to-pdf={out}',tmp.as_uri()],check=True,capture_output=True)
html = src.read_text(encoding='utf-8')
for rnd in range(2):
    render(html)
    d = pymupdf.open(out); pages = {}
    for k, t in heads.items():
        for i in range(2, len(d)):   # skip title + contents
            blocks = d[i].get_text('dict')['blocks']
            hit = any(t in ''.join(s['text'] for l in b.get('lines',[]) for s in l['spans']) and b['lines'][0]['spans'][0]['size'] > 15 for b in blocks if b.get('lines'))
            if hit: pages[k] = i+1; break
    d.close()
    html = re.sub(r'<span class="p" data-for="(s\d)">[^<]*</span>', lambda m: f'<span class="p" data-for="{m.group(1)}">{pages.get(m.group(1),"?")}</span>', html)
print(pages)
render(html)
d = pymupdf.open(out); print('pages', len(d), d[0].rect)
fonts = sorted({f[3] for p in d for f in p.get_fonts()}); print(fonts)
for i in range(len(d)): d[i].get_pixmap(dpi=60).save(str(S/f'o{i+1}.png'))
