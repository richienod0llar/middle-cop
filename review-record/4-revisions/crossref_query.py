import json, sys, urllib.request, urllib.parse, time
qs = [l.strip() for l in open(sys.argv[1]) if l.strip()]
for q in qs:
    url = 'https://api.crossref.org/works?rows=2&query.bibliographic=' + urllib.parse.quote(q)
    try:
        d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'ref-check/1.0'}), timeout=25))
        for m in d['message']['items'][:1]:
            au = '; '.join((a.get('family','')+', '+a.get('given','')) for a in m.get('author', [])[:6])
            print(f"Q: {q}\n   -> {m.get('title',[''])[0]} | {au} | {(m.get('container-title') or [''])[0]} | {m.get('volume')}({m.get('issue')}) {m.get('page')} | {m.get('issued',{}).get('date-parts')} | {m.get('DOI')} | type={m.get('type')}")
    except Exception as e:
        print('Q:', q, 'ERR', e)
    time.sleep(0.2)
