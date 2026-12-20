"""Write paper/references.tex with only the cited, verified entries."""
import json, re, sys
from collections import defaultdict
tex = open(sys.argv[1]).read()
refs = json.load(open(sys.argv[2]))
cited = set()
for m in re.finditer(r'\\cite(?:t|p|alp|alt|author|year)?\*?(?:\[[^\]]*\])*\{([^}]*)\}', tex):
    cited.update(k.strip() for k in m.group(1).split(','))
missing = sorted(k for k in cited if k not in refs)
if missing:
    print('MISSING KEYS:', missing); sys.exit(1)
keys = sorted(cited, key=lambda k: (refs[k]['raw'].lower()))
# disambiguate identical label+year with a/b
groups = defaultdict(list)
for k in keys:
    groups[(refs[k]['label'], refs[k]['year'])].append(k)
yearlab = {}
for (lab, yr), ks in groups.items():
    for i, k in enumerate(ks):
        yearlab[k] = yr + ('abcdefgh'[i] if len(ks) > 1 else '')
out = ['\\begin{thebibliography}{%d}' % len(keys), '\\setlength{\\itemsep}{2pt}\\small']
for k in keys:
    r = refs[k]
    text = r['text']
    if yearlab[k] != r['year']:
        text = text.replace('(%s)' % r['year'], '(%s)' % yearlab[k], 1)
    out.append('\\bibitem[%s(%s)]{%s}\n%s\n' % (r['label'], yearlab[k], k, text))
out.append('\\end{thebibliography}')
open(sys.argv[3], 'w').write('\n'.join(out))
print(len(keys), 'references written')
