# Anya Word-ös adatkezelési tájékoztatójából (elfogadott változat) a weboldal törzse
import re, sys, html as H
src = open(sys.argv[1], encoding='utf8').read()
blocks = [m.group(0) for m in re.finditer(r'<(p|table|ol|ul)\b.*?</\1>', src, re.S)]

def text(b): return H.unescape(re.sub(r'<[^>]+>', '', b)).replace('\xa0', ' ').strip()
def sentence(t):
    t = t.rstrip(':').strip().lower()
    t = t[0].upper() + t[1:]
    for a, b in [('gdpr', 'GDPR'), ('Bizonsági', 'Biztonsági')]:
        t = t.replace(a, b)
    return t
def clean(b):
    b = re.sub(r'\s(class|style|id)="[^"]*"', '', b)
    b = b.replace('href="http://www.naih.hu/"', 'href="https://www.naih.hu/"')
    b = re.sub(r'<a href="(http[^"]+)">', r'<a href="\1" target="_blank" rel="noopener">', b)
    b = b.replace('<u>', '').replace('</u>', '')
    return b
def only_wrapped(b):
    inner = re.sub(r'^<p>|</p>$', '', b.strip())
    return re.fullmatch(r'(?:<(?:em|strong|u)>)+[^<]+(?:</(?:em|strong|u)>)+', inner) is not None

H2_MIXED = {'Értelmező rendelkezések', 'Az adatkezelő'}
out, lst = [], []
def flush():
    global lst
    if lst: out.append('<ul>' + ''.join(f'<li>{i}</li>' for i in lst) + '</ul>'); lst = []

for b in blocks:
    t = text(b)
    if not t: continue
    if t == 'Adatkezelési tájékoztató' or t.startswith('Hatályos:'): continue
    if b.startswith('<table'):
        flush()
        rows = re.findall(r'<tr\b.*?</tr>', b, re.S)
        groups, extra = [], []
        for r in rows:
            cells = [clean(re.sub(r'^<t[dh][^>]*>|</t[dh]>$', '', c.strip())) for c in re.findall(r'<t[dh]\b.*?</t[dh]>', r, re.S)]
            cells = [re.sub(r'^<p>(.*)</p>$', r'\1', c.strip(), flags=re.S) for c in cells]
            lab, val = (text(cells[0]) if cells else ''), (cells[1] if len(cells) > 1 else '')
            if text(val) == 'Adatfeldolgozó' or (not lab and not text(val)):
                if text(val) == 'Adatfeldolgozó': groups.append([])
                continue
            if not lab:
                extra.append((len(groups), val)); continue
            if not text(val): continue
            groups[-1].append((lab.rstrip(':'), val))
        for gi, g in enumerate(groups, 1):
            name = dict(g).get('Neve', '')
            out.append(f'<h3>{name}</h3><dl>' + ''.join(f'<dt>{l}</dt><dd>{v}</dd>' for l, v in g if l != 'Neve') + '</dl>')
            for k, v in extra:
                if k == gi: out.append(f'<p>{v}</p>')
        continue
    if b.startswith(('<ol', '<ul')):
        flush(); out.append(clean(b)); continue
    if re.match(r'^[-•]\s', t):
        inner = clean(re.sub(r'^<p>|</p>$', '', b.strip()))
        inner = re.sub(r'^\s*[-•]\s*', '', inner)
        # „• a … • b …” egy bekezdésben
        for part in re.split(r'\s•\s', inner): lst.append(part.strip())
        continue
    flush()
    if only_wrapped(b) and ('<strong>' in b or '<u>' in b):
        if t.upper() == t or t in H2_MIXED:
            out.append(f'<h2>{sentence(t) if t.upper() == t else t}</h2>'); continue
        if not t.endswith(':') and len(t) < 80:
            out.append(f'<h3>{t}</h3>'); continue
    out.append(clean(b))
flush()
body = '\n'.join(out)
open(sys.argv[2], 'w', encoding='utf8').write(body + '\n')
print(len(out), 'blocks')
