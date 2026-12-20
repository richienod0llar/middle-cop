"""Phase A (deterministic part): for every cited reference with a DOI, fetch the
Crossref record and compare year, first-author surname and title."""
import json, re, sys, time, urllib.request, urllib.parse, unicodedata, difflib
refs = json.load(open(sys.argv[1]))
tex = open(sys.argv[2]).read()
cited = set()
for m in re.finditer(r'\\cite(?:t|p|alp|alt|author|year)?\*?(?:\[[^\]]*\])*\{([^}]*)\}', tex):
    cited.update(k.strip() for k in m.group(1).split(','))
def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9 ]', ' ', s)
rows = []
for k in sorted(cited):
    raw = refs[k]['raw']
    m = re.search(r'https?://(?:dx\.)?doi\.org/(10\.[^\s]+)', raw, re.I)
    if not m:
        rows.append({'key': k, 'status': 'NO_DOI'}); continue
    doi = m.group(1).rstrip('.')
    url = 'https://api.crossref.org/works/' + urllib.parse.quote(doi)
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'ref-check/1.0 (mailto:none)'})
        d = json.load(urllib.request.urlopen(req, timeout=20))['message']
    except Exception as e:
        rows.append({'key': k, 'doi': doi, 'status': 'DOI_FETCH_FAIL', 'err': str(e)[:80]}); continue
    title = (d.get('title') or [''])[0]
    yr = None
    for f in ('published-print', 'published-online', 'issued', 'created'):
        if d.get(f, {}).get('date-parts'):
            yr = d[f]['date-parts'][0][0]; break
    fam = (d.get('author') or [{}])[0].get('family', '')
    ref_year = int(refs[k]['year'])
    ref_title_part = raw.split(').', 1)[1] if ').' in raw else raw
    sim = difflib.SequenceMatcher(None, norm(title)[:80], norm(ref_title_part)[:len(norm(title)[:80])+5]).ratio()
    issues = []
    if yr and abs(yr - ref_year) > 1: issues.append(f'year {ref_year} vs crossref {yr}')
    if fam and norm(fam).split()[0] not in norm(raw[:120]): issues.append(f'first author crossref "{fam}"')
    if sim < 0.6: issues.append(f'title sim {sim:.2f}: crossref "{title[:70]}"')
    rows.append({'key': k, 'doi': doi, 'status': 'OK' if not issues else 'CHECK', 'issues': issues,
                 'crossref_title': title[:120], 'crossref_year': yr})
    time.sleep(0.15)
json.dump(rows, open(sys.argv[3], 'w'), indent=1)
from collections import Counter
print(Counter(r['status'] for r in rows))
for r in rows:
    if r['status'] in ('CHECK', 'DOI_FETCH_FAIL'):
        print(r['key'], r.get('doi'), r.get('issues') or r.get('err'))
print('NO_DOI:', ' '.join(r['key'] for r in rows if r['status'] == 'NO_DOI'))
