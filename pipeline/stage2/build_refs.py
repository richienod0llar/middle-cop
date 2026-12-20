"""Convert the verified APA lines from Stage 1 into natbib \\bibitem entries.
Writes refs_all.json (key -> {label, text}). Only verified sources go in."""
import json, re, sys, unicodedata
from pathlib import Path

src = Path(sys.argv[1]).read_text().splitlines()
extra = Path(sys.argv[2]).read_text().splitlines()
out = Path(sys.argv[3])

lines = []
for l in src + extra:
    l = l.strip()
    l = re.sub(r'^\*\*APA 7:\*\*\s*', '', l)
    if not l or l.startswith(('**', 'Annotation', 'This is', '5.', '6.')):
        continue
    if not re.match(r"^([A-ZÅÉÖØÜ]|van |de )", l):
        continue
    if not re.search(r'\(([12]\d{3})[a-z]?(, [^)]*)?\)\.', l):
        continue
    lines.append(l)

def ascii_(s):
    return unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()

def tex(s):
    urls = []
    def stash(m):
        urls.append(m.group(0)); return f'@@URL{len(urls)-1}@@'
    s = re.sub(r'https?://\S+?(?=[\s)]*$|\s)', stash, s)
    s = s.replace('&', r'\&').replace('%', r'\%').replace('#', r'\#').replace('_', r'\_')
    s = re.sub(r'\*([^*]+)\*', r'\\emph{\1}', s)
    for i, u in enumerate(urls):
        s = s.replace(f'@@URL{i}@@', r'\url{' + u.rstrip('.') + '}')
    return s

entries = {}
for l in lines:
    m = re.match(r'^(.*?)\s*\(([12]\d{3})[a-z]?(?:, [^)]*)?\)\.\s*(.*)$', l)
    if not m:
        continue
    authors, year, rest = m.groups()
    # surnames: tokens before ", X." patterns
    if authors.startswith('Aristotle'):
        surn = ['Aristotle']
    elif authors.startswith('Mengzi'):
        surn = ['Mengzi']
    elif authors.startswith('Machiavelli'):
        surn = ['Machiavelli']
    else:
        a = re.sub(r'\s*\(Eds?\.\)\.?', '', authors)
        a = re.sub(r'\s*\(Trans\.\)\.?', '', a)
        parts = re.split(r',\s*(?:&\s*)?(?=[^,]*?,\s*[A-Z]\.)|,\s*&\s*|\s+&\s+', a)
        surn = []
        for p in re.split(r'\.,\s*(?:&\s*)?', a):
            p = p.strip().lstrip('& ').strip()
            if not p:
                continue
            s = p.split(',')[0].strip()
            if s and not re.fullmatch(r'([A-Z]\.\s?-?)+', s):
                surn.append(s)
    if not surn:
        continue
    if len(surn) == 1:
        label = surn[0]
    elif len(surn) == 2:
        label = f'{surn[0]} and {surn[1]}'
    else:
        label = f'{surn[0]} et~al.'
    base = re.sub(r'[^a-z]', '', ascii_(surn[0]).lower()) + year
    key = base
    text = tex(l)
    # de-duplicate identical sources (same first 60 chars)
    dup = [k for k, v in entries.items() if v['raw'][:60] == l[:60]]
    if dup:
        continue
    if key in entries:
        second = re.sub(r'[^a-z]', '', ascii_(surn[1] if len(surn) > 1 else 'x').lower())[:3]
        key = base + second
        if entries.get(base, {}).get('suffixed') is None and len(entries[base]['surn']) > 0:
            pass
    entries[key] = {'label': label.replace('&', r'\&'), 'year': year, 'text': text, 'raw': l, 'surn': surn}

# persistent corrections found by the integrity checks
FIX = {'besbes2014': (r'https://proceedings\.neurips\.cc/\S+?(?=[}\s]|$)',
                      'https://proceedings.neurips.cc/paper_files/paper/2014/hash/91ba7292e5388b90b58d0b839a7f19ec-Abstract.html')}
# strip a verification note that was left in one APA line
if 'kassin2010' in entries:
    for f in ('raw', 'text'):
        t = entries['kassin2010'][f]
        cut = t.find(' Crossref lists')
        if cut > 0:
            entries['kassin2010'][f] = t[:cut]
for k, (pat, url) in FIX.items():
    if k in entries:
        entries[k]['raw'] = re.sub(pat, url, entries[k]['raw'])
        entries[k]['text'] = re.sub(pat, url, entries[k]['text'])
json.dump(entries, open(out, 'w'), indent=1, ensure_ascii=False)
print(len(entries), 'entries')
for k, v in sorted(entries.items()):
    print(f"{k:28s} {v['label']} ({v['year']})")
