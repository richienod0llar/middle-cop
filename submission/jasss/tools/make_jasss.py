"""Build the JASSS version of the paper from the canonical source.

    python3 tools/make_jasss.py ../../paper/main.tex main.tex

Mechanical conversion only: the text of the paper is not changed, except
for the edits JASSS formatting needs (section structure, named cross-
references instead of section numbers, no \\paragraph, asterisked lists,
BibTeX bibliography, PNG figures, an anonymised review copy).
"""
import re
import sys

src = open(sys.argv[1]).read()
body = src.split('\\begin{document}', 1)[1].split('\\end{document}', 1)[0]

# ---------------------------------------------------------------- abstract
abstract = body.split('\\begin{abstract}', 1)[1].split('\\end{abstract}', 1)[0]
abstract = abstract.split('\\medskip\\noindent\\textbf{Keywords:}')[0]
abstract = abstract.replace('\\noindent', '').strip()
assert '\\cite' not in abstract, 'JASSS abstracts must not contain citations'
main = body.split('\\end{abstract}', 1)[1]

# ---------------------------------------------------------------- sections
RENAME = {
    '\\section{The model}': '\\section{The Model}',
    '\\section{Results I: analytic propositions}': '\\section{Analytic Results}',
    '\\section{Results II: agent-based model}': '\\section{Agent-Based Model}',
    '\\section{Discussion}': '\\section{Discussion and Conclusion}',
    '\\section{Limitations}': '\\subsection{Limitations}',
    '\\section{Conclusion}': '\\subsection{Conclusion}',
    '\\section{Proofs}': '\\section{Appendix A: Proofs}',
    '\\section{ODD description of the agent-based model}':
        '\\section{Appendix B: ODD Description of the Agent-Based Model}',
    '\\section{Neighbouring constructs and further robustness results}':
        '\\section{Appendix C: Neighbouring Constructs and Further Robustness Results}',
}
for a, b in RENAME.items():
    assert a in main, a
    main = main.replace(a, b)

# ------------------------------------------- named cross-references
# The JASSS class prints no section numbers, so \ref to a section is empty.
NAMES = {
    'sec:background': 'Background section',
    'sec:model': 'Model section',
    'sec:results1': 'Analytic Results section',
    'sec:results2': 'Agent-Based Model section',
    'sec:predictions': 'subsection on testable predictions',
    'sec:ethics': 'subsection on ethics',
    'sec:limitations': 'subsection on limitations',
    'sec:discussion': 'Discussion section',
}


def name_ref(m):
    key = m.group(1)
    if key == 'app:proofs':
        return 'Appendix A'
    if key == 'app:odd':
        return 'Appendix B'
    if key == 'app:extra':
        return 'Appendix C'
    before = main_text[max(0, m.start() - 3):m.start()]
    start = (m.start() == 0 or before.endswith('\n') or re.search(r'[.!?]\s$', before)
             or before.endswith('& ') or before.endswith('\n\n'))
    return ('The ' if start else 'the ') + NAMES[key]


main_text = main
main = re.sub(r'(?:Section|Appendix)~\\ref\{((?:sec|app):[a-z0-9]+)\}', name_ref, main_text)
left = re.findall(r'\\ref\{(?:sec|app):[^}]*\}', main)
assert not left, left

# ---------------------------------------------------------- \paragraph
pre_decl, rest = main.split('\\section*{Declarations}', 1)
decl, app = rest.split('\\appendix', 1)
proofs, odd = app.split('\\section{Appendix B:', 1)
odd = '\\section{Appendix B:' + odd


def para_to(cmd):
    def f(m):
        title = m.group(1).strip()
        title = re.sub(r'^\d+\.\s*', '', title) if cmd == 'subsection' else title
        return f'\\{cmd}{{{title.rstrip(".")}}}'
    return f


pre_decl = re.sub(r'\\paragraph\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}', para_to('subsubsection'), pre_decl)
odd = re.sub(r'\\paragraph\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}', para_to('subsection'), odd)
decl = re.sub(r'\\paragraph\{([^{}]*)\}', r'\\textbf{\1}', decl)
proofs = re.sub(r'\\paragraph\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}', r'\\textbf{Proof of \1}', proofs)
assert '\\paragraph' not in pre_decl + decl + proofs + odd

# ---------------------------------------------------------- lists
# Proposition 6 has a lettered list; JASSS lists cannot take enumitem labels,
# so its items become run-in (a), (b), ... inside the proposition.
def lettered(m):
    items = [i.strip() for i in re.split(r'\\item\s', m.group(1)) if i.strip()]
    return '\n'.join(f'\\textup{{({chr(97 + j)})}}~{it}' + ('\\par' if j < len(items) - 1 else '')
                     for j, it in enumerate(items))


pre_decl = re.sub(r'\\begin\{enumerate\}\[label=\(\\alph\*\)\](.*?)\\end\{enumerate\}', lettered,
                  pre_decl, flags=re.S)
for env in ('enumerate', 'itemize'):
    pre_decl = pre_decl.replace(f'\\begin{{{env}}}', f'\\begin{{{env}*}}').replace(
        f'\\end{{{env}}}', f'\\end{{{env}*}}')
assert '[label=' not in pre_decl

# ------------------------------------------------- anonymised review copy
REPO = '\\url{https://github.com/richienod0llar/middle-cop}'
assert REPO in decl
decl = decl.replace(REPO, '\\ifreview{[CoMSES Net reviewer link to be added]}{' + REPO + '}')
CREDIT = 'Rudraksha Samdhani: conceptualisation'
assert CREDIT in decl
decl = decl.replace(CREDIT, '\\ifreview{The author}{Rudraksha Samdhani}: conceptualisation')
decl = decl.replace('\\section*{Declarations}', '')
for part in (pre_decl, proofs, odd):
    assert 'Samdhani' not in part and 'richienod0llar' not in part

# ---------------------------------------------------------- figures
def png(t):
    for f in ('abm_fronts', 'abm_map', 'abm_multi', 'verification'):
        t = t.replace(f'figures/{f}.pdf', f'figures/{f}.png')
    return t.replace('\\footnotesize', '\\scriptsize')


pre_decl, proofs, odd = png(pre_decl), png(proofs), png(odd)

# ---------------------------------------------------------- tables
# The class redefines \footnotesize as \normalsize; keep table notes small.

# ---------------------------------------------------------- assemble
odd = odd.replace('\\input{references.tex}', '').rstrip()
pre_decl = pre_decl.replace('\\maketitle', '').strip()
pre_decl = re.sub(r'^% =+\n', '', pre_decl)

out = r"""% JASSS version of "Will the Real Cop Please Stand Up?"
% Generated from paper/main.tex by submission/jasss/tools/make_jasss.py; edit the source, not this file.
% Compile: pdflatex main; bibtex main; pdflatex main; pdflatex main
\documentclass{JASSS}

% Editorial fields (to be set in case of publication)
%\doinum{10.18564/jasss.xxxx}
%\volume{xx}
%\issue{x}
%\article{x}
%\pubyear{20xx}
%\received{dd-mmm-yyyy}
%\accepted{dd-mmm-yyyy}
%\published{dd-mmm-yyyy}

\title{Will the Real Cop Please Stand Up? A Formal and Agent-Based Theory of the Middle Cop}

% true = anonymised copy for review (hides author, affiliation, e-mail, repository link)
\reviewcopy{true}

\author[1]{Rudraksha Samdhani}
\affil[1]{Ludwig-Maximilians-Universit\"at M\"unchen (LMU Munich), Germany}
\email{rudraksha.samdhani@campus.lmu.de}

% Local builds with XeTeX (tectonic): keep Source Sans Pro, which the class loads in TU
% encoding under XeTeX before switching to T1. No effect under pdfLaTeX.
\usepackage{iftex}
\ifXeTeX\usepackage[TU]{fontenc}\fi

\usepackage{natbib}
\setcitestyle{authoryear,round,aysep={}}

\usepackage{amssymb,amsthm}
\usepackage{makecell}
\usepackage{threeparttable}
\usepackage{url}
\usepackage[hidelinks,hypertexnames=false]{hyperref}
\input{numbers.tex}

\makeatletter
\newcommand{\ifreview}[2]{\ifthenelse{\equal{\@reviewcopy}{true}}{#1}{#2}}
\makeatother

\newtheorem{proposition}{Proposition}
\newtheorem{corollary}{Corollary}
\theoremstyle{definition}
\newtheorem{definition}{Definition}

\setlength{\emergencystretch}{1.5em}

\newcommand{\E}{\mathbb{E}}
\newcommand{\R}{\mathbb{R}}
\newcommand{\tr}{\operatorname{tr}}
\newcommand{\Cov}{\operatorname{Cov}}
\newcommand{\Var}{\operatorname{Var}}

\begin{document}
\maketitle

\begin{abstract}
""" + abstract + r"""
\end{abstract}

\begin{keywords}
{Agent-Based Modelling, Trust, Coordination, Division of Labor, Analytical Model, Sensitivity Analysis}
\end{keywords}

\parano{}

""" + pre_decl + r"""

\section*{Declarations}
""" + decl.strip() + r"""

\endparano

""" + proofs.strip() + '\n\n' + odd + r"""

\bibliographystyle{jasss}
\bibliography{references}

\end{document}
"""
open(sys.argv[2], 'w').write(out)
print('written', sys.argv[2])
