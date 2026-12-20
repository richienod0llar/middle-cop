"""Convert the verified reference database (paper/refs/refs_all.json, APA strings)
into BibTeX for the JASSS class, keeping only the keys cited in a .tex file.

Usage: python3 refs_to_bib.py main.tex ../../paper/refs/refs_all.json references.bib
"""
import json
import re
import sys

tex = open(sys.argv[1]).read()
refs = json.load(open(sys.argv[2]))
cited = []
for m in re.finditer(r'\\cite(?:t|p|alp|alt|author|year)?\*?(?:\[[^\]]*\])*\{([^}]*)\}', tex):
    for k in m.group(1).split(','):
        k = k.strip()
        if k not in cited:
            cited.append(k)
missing = [k for k in cited if k not in refs]
if missing:
    sys.exit(f'missing keys: {missing}')

CHARMAP = {'–': '--', '—': '---', '’': "'", '‘': '`', '“': '``', '”': "''", '…': '\\ldots{}',
           'é': "{\\'e}", 'è': '{\\`e}', 'ë': '{\\"e}', 'á': "{\\'a}", 'à': '{\\`a}', 'ä': '{\\"a}',
           'ö': '{\\"o}', 'ó': "{\\'o}", 'ü': '{\\"u}', 'ú': "{\\'u}", 'í': "{\\'i}", 'ñ': '{\\~n}',
           'ç': '{\\c{c}}', 'ş': '{\\c{s}}', 'Å': '{\\AA}', 'å': '{\\aa}', 'Ö': '{\\"O}', 'Ü': '{\\"U}',
           'É': "{\\'E}", 'ø': '{\\o}', 'Ø': '{\\O}', 'ß': '{\\ss}', 'ı': '{\\i}', 'ã': '{\\~a}',
           'ô': '{\\^o}', 'î': '{\\^i}', 'â': '{\\^a}', 'ê': '{\\^e}', 'č': '{\\v{c}}', 'š': '{\\v{s}}',
           'ž': '{\\v{z}}', 'ř': '{\\v{r}}', 'ł': '{\\l}', 'ő': '{\\H{o}}', 'ű': '{\\H{u}}'}


def tx(s):
    s = s.replace('&', '\\&').replace('%', '\\%').replace('#', '\\#')
    for a, b in CHARMAP.items():
        s = s.replace(a, b)
    s = re.sub(r'\*([^*]+)\*', r'\\emph{\1}', s)
    s = re.sub(r'"([^"]*)"', r"``\1''", s)
    return s.strip()


def split_authors(a):
    a = a.strip()
    if re.fullmatch(r'[A-Z][a-z]+\.?', a):         # Aristotle, Mengzi, Machiavelli
        return ['{' + a.rstrip('.') + '}'], ''
    role = ''
    m = re.search(r'\s*\((Eds?|Trans)\.\)\.?\s*$', a)
    if m:
        role = m.group(1)
        a = a[:m.start()]
    a = a.replace(', &', ',').replace(' & ', ', ')
    parts = re.split(r'(?<=\.),\s+', a)               # "Surname, I. I., Surname2, J."
    names = []
    for p in parts:
        p = p.strip().rstrip(',')
        if not p:
            continue
        if ',' in p:
            sur, ini = p.split(',', 1)
            names.append(f'{sur.strip()}, {ini.strip()}')
        else:
            names.append(p)
    return names, role


def parse_eds(e):
    """APA editor list 'T. Parsons & R. F. Bales' -> 'Parsons, T. and Bales, R. F.'"""
    out = []
    for p in re.split(r',?\s+&\s+|,\s+', e.strip()):
        p = p.strip()
        m = re.fullmatch(r'((?:[A-Z][a-z]?\.\s*(?:-\s*)?)+)\s*(.+)', p)
        out.append(f'{m.group(2)}, {m.group(1).strip()}' if m else '{' + p + '}')
    return ' and '.join(out)


# Hand-written entries for five references whose APA form the parser does not handle,
# transcribed from the verified records in refs_all.json.
MANUAL = {
 "maccoby1983": """@incollection{maccoby1983,
  author = {Maccoby, E. E. and Martin, J. A.},
  year = {1983},
  title = {{Socialization in the context of the family: Parent--child interaction}},
  editor = {Hetherington, E. M.},
  booktitle = {Handbook of Child Psychology: Vol. 4. Socialization, Personality, and Social Development (P. H. Mussen, Series Ed.)},
  edition = {4th},
  pages = {1--101},
  publisher = {Wiley},
}""",
 "urmson1973": """@article{urmson1973,
  author = {Urmson, J. O.},
  year = {1973},
  title = {{Aristotle's doctrine of the mean}},
  journal = {American Philosophical Quarterly},
  volume = {10},
  number = {3},
  pages = {223--230},
  note = {Reprinted in A. O. Rorty (Ed.), Essays on Aristotle's Ethics (pp. 157--170), University of California Press, 1980},
}""",
 "kinneavy2002": """@incollection{kinneavy2002,
  author = {Kinneavy, J. L.},
  year = {2002},
  title = {{Kairos in classical and modern rhetorical theory}},
  editor = {Sipiora, P. and Baumlin, J. S.},
  booktitle = {Rhetoric and Kairos: Essays in History, Theory, and Praxis},
  pages = {58--76},
  publisher = {State University of New York Press},
}""",
 "benedikt2002": """@incollection{benedikt2002,
  author = {Benedikt, A. F.},
  year = {2002},
  title = {{On doing the right thing at the right time: Toward an ethics of kairos}},
  editor = {Sipiora, P. and Baumlin, J. S.},
  booktitle = {Rhetoric and Kairos: Essays in History, Theory, and Praxis},
  pages = {226--235},
  publisher = {State University of New York Press},
}""",
 "bateson1935": """@article{bateson1935,
  author = {Bateson, G.},
  year = {1935},
  title = {{Culture contact and schismogenesis}},
  journal = {Man},
  volume = {35},
  pages = {Article 199},
  doi = {10.2307/2789408},
}""",
}

out = []
for k in cited:
    if k in MANUAL:
        out.append(MANUAL[k]); continue
    raw = refs[k]['raw']
    m = re.match(r'^(.*?)\s*\((\d{4})[a-z]?(?:, [^)]*)?\)\.\s*(.*)$', raw)
    authors, year, rest = m.group(1), m.group(2), m.group(3)
    names, role = split_authors(authors)
    doi = None; url = None
    dm = re.search(r'https?://(?:dx\.)?doi\.org/(\S+)', rest)
    if dm:
        doi = dm.group(1).rstrip('.')
        while doi.endswith(')') and doi.count(')') > doi.count('('):   # e-book DOI inside "( ... )"
            doi = doi[:-1]
    else:
        um = re.search(r'(https?://\S+?)(?=[\s)]|$)', rest)
        if um:
            url = um.group(1).rstrip('.')
    body = re.sub(r'\s*\((?:ISBN|e-book)[^)]*\)', '', rest)          # "(ISBN ...; e-book url)"
    body = re.sub(r'\s*ISBN\s.*?(?=https?://|$)', '', body)          # bare "ISBN ... (pbk.); ..."

    body = re.sub(r'\s*https?://\S+', '', body).strip()
    body = re.sub(r'\s*\((?:Original work|Reprinted)[^)]*\)\.?', '', body).strip()
    f = {}
    who = 'editor' if role == 'Eds' else 'author'
    f[who] = ' and '.join(names)
    if role == 'Trans':
        f['note'] = '(Trans.)'
    f['year'] = year
    typ = 'misc'
    jm = re.match(r'^(?P<title>.+?[.?!])\s+\*(?P<journal>[^*]+?),\s*(?P<vol>[^*]+?)\*(?:\((?P<num>[^)]+)\))?(?:,\s*(?P<pages>[^\s.]+(?:\s*vol\.\s*\d+)?))?\.?\s*$', body)
    cm = re.match(r'^(?P<title>.+?[.?!])\s+In\s+(?P<eds>.+?)\s+\((?:Eds?\.)\),\s*\*(?P<book>[^*]+)\*\s*(?:\((?P<ed>[^)]*?)(?:,\s*)?(?:pp\.\s*(?P<pages>[^)]+))?\))?\.\s*(?P<pub>.*?)\.?\s*$', body)
    pm = re.match(r'^(?P<title>.+?[.?!])\s+In\s+\*(?P<book>[^*]+)\*\s*(?:\((?P<extra>[^)]*)\))?\.\s*(?P<pub>.*?)\.?\s*$', body)
    bm = re.match(r'^\*(?P<title>[^*]+)\*\s*(?:\((?P<extra>[^)]*)\))?\.\s*(?P<pub>.*?)\.?\s*$', body)
    if jm:
        typ = 'article'
        f['title'] = jm.group('title').rstrip('.')
        f['journal'] = jm.group('journal')
        f['volume'] = jm.group('vol')
        if jm.group('num'):
            f['number'] = jm.group('num')
        if jm.group('pages'):
            f['pages'] = jm.group('pages')
    elif cm:
        typ = 'incollection'
        f['title'] = cm.group('title').rstrip('.')
        f['editor'] = parse_eds(cm.group('eds'))
        f['booktitle'] = cm.group('book')
        if cm.group('pages'):
            f['pages'] = cm.group('pages')
        if cm.group('ed') and 'pp.' not in (cm.group('ed') or '') and cm.group('ed').strip():
            f['edition'] = cm.group('ed').strip().rstrip(',')
        if cm.group('pub'):
            f['publisher'] = cm.group('pub')
    elif pm:
        typ = 'inproceedings'
        f['title'] = pm.group('title').rstrip('.')
        f['booktitle'] = pm.group('book')
        ex = pm.group('extra') or ''
        pg = re.search(r'pp\.\s*([^)]+)', ex)
        if pg:
            f['pages'] = pg.group(1)
        vol = re.search(r'Vol\.\s*(\d+)', ex)
        if vol:
            f['volume'] = vol.group(1)
        if pm.group('pub'):
            f['publisher'] = pm.group('pub')
    elif bm:
        typ = 'book'
        f['title'] = bm.group('title')
        ex = (bm.group('extra') or '').strip()
        if ex:
            if re.search(r'Trans\.|Ed\.|Rev\.', ex):
                f['note'] = (f.get('note', '') + ' ' + ex).strip()
            else:
                f['edition'] = ex
        if bm.group('pub'):
            f['publisher'] = bm.group('pub')
    else:
        f['title'] = ''
        f['howpublished'] = body
    # tidy the parenthetical extras that landed in 'edition'
    ed = f.pop('edition', None)
    if ed:
        em = re.match(r'^(\d+(?:st|nd|rd|th)) ed\.(,?\s*rev\.)?$', ed)
        vm = re.match(r'^Vol\.\s*(\d+)$', ed)
        if em:
            f['edition'] = em.group(1) + (' revised' if em.group(2) else '')
        elif vm:
            f['volume'] = vm.group(1)
        else:
            f['note'] = (ed + ' ' + f.get('note', '')).strip()
    if f.get('publisher') == 'arXiv' and f.get('note', '').startswith('arXiv:'):
        f['publisher'] = f.pop('note')                                # "arXiv. ArXiv:..." -> "arXiv:..."
    if doi:
        f['doi'] = doi
    if url:
        f['url'] = url
    lines = [f'@{typ}{{{k},']
    for key, val in f.items():
        if not val:
            continue
        if key == 'title':
            val = '{' + tx(val) + '}'                     # protect case
        elif key in ('doi', 'url'):
            pass
        else:
            val = tx(val)
        lines.append(f'  {key} = {{{val}}},')
    lines.append('}')
    out.append('\n'.join(lines))
    if typ == 'misc':
        print('MISC (check):', k, '|', body[:100])

open(sys.argv[3], 'w').write('\n\n'.join(out) + '\n')
print(len(out), 'entries written')
