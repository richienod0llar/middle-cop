"""Build the CoMSES Net upload package (run from the repository root):

    python3 submission/comses/build_comses.py

Writes submission/comses/middle-cop-comses.zip with the layout CoMSES asks for:
code/ (scripts, stored results and figures), docs/ (ODD description), README, LICENSE.
The ODD text is taken from Appendix B of paper/main.tex, with the generated
numbers filled in, so it always matches the paper.
"""
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'submission/comses/middle-cop-comses.zip'
HERE = ROOT / 'submission/comses'

# ------------------------------------------------------------ ODD from Appendix B
tex = (ROOT / 'paper/main.tex').read_text()
odd = tex.split('\\section{ODD description of the agent-based model}', 1)[1]
odd = odd.split('\\input{references.tex}', 1)[0]
odd = odd.split('\\section{Neighbouring constructs', 1)[0]
macros = dict(re.findall(r'\\newcommand\{\\(\w+)\}\{([^}]*)\}', (ROOT / 'paper/numbers.tex').read_text()))
odd = re.sub(r'\\label\{[^}]*\}', '', odd)
odd = re.sub(r'^%.*\n', '', odd, flags=re.M)
odd = re.sub(r'\\(\w+)\{\}', lambda m: macros.get(m.group(1), m.group(0)), odd)
odd = re.sub(r'\\(\w+)(?![\w{])', lambda m: macros.get(m.group(1), '\\' + m.group(1)), odd)
odd = re.sub(r'\\paragraph\{([^}]*)\}\s*', lambda m: '\n## ' + m.group(1).rstrip('.') + '\n\n', odd)
odd = re.sub(r'\\emph\{([^}]*)\}', r'*\1*', odd)
odd = re.sub(r'Section~\\ref\{sec:results1\}', 'the "Analytic results" section of the paper', odd)
odd = re.sub(r'Section~\\ref\{sec:results2\}', 'the "Agent-based model" section of the paper', odd)
# numbered environments in source order, and author-year labels from the reference list
order, count, current = {}, {}, None
for m in re.finditer(r'\\begin\{(proposition|definition|table)\}|\\label\{([^}]*)\}', tex):
    if m.group(1):
        count[m.group(1)] = count.get(m.group(1), 0) + 1
        current = m.group(1)
    elif current:
        order[m.group(2)] = (str(count[current]), current)
        current = None
odd = re.sub(r'(Propositions?|Definition|Table)~\\ref\{([^}]*)\}',
             lambda m: f'{m.group(1)} {order[m.group(2)][0]} of the paper', odd)
cites = {k: a.replace('~', ' ').replace('(', ' ').rstrip(')')
         for a, k in re.findall(r'\\bibitem\[([^\]]*)\]\{([^}]*)\}', (ROOT / 'paper/references.tex').read_text())}
odd = re.sub(r'\\cite[pt]?\{([^}]*)\}',
             lambda m: '(' + '; '.join(cites[k.strip()] for k in m.group(1).split(',')) + ')', odd)
odd = odd.replace('~', ' ')
assert '\\ref{' not in odd, re.findall(r'.{40}\\ref\{.{20}', odd)
ODD = ('# ODD description of the middle-cop agent-based model\n\n'
       'Overview, Design concepts and Details protocol (Grimm et al. 2006, 2010, 2020). '
       'Mathematics is written in LaTeX notation. Taken from Appendix B of the paper.\n'
       + odd.strip() + '\n')

files = {
    'README.md': (HERE / 'README_comses.md').read_text(),
    'LICENSE': (ROOT / 'LICENSE').read_text(),
    'docs/ODD.md': ODD,
    'code/requirements.txt': (ROOT / 'requirements.txt').read_text(),
}
for name in ('mc_sim.py', 'mc_abm.py', 'make_numbers.py', 'make_verif_fig.py'):
    files['code/' + name] = (ROOT / 'code' / name).read_text()
for sub in ('results', 'figures'):
    for p in sorted((ROOT / 'code' / sub).iterdir()):
        if p.is_file():
            files[f'code/{sub}/{p.name}'] = p.read_bytes()

OUT.unlink(missing_ok=True)
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
    for name, data in files.items():
        z.writestr('middle-cop/' + name, data)
(HERE / 'ODD.md').write_text(ODD)     # readable copy next to the zip
print(OUT, len(files), 'files')
