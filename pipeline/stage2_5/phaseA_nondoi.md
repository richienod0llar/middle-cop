# Phase A — Reference integrity check (non-DOI references)

Checker: independent agent (did not write the paper). Date: 2026-12-20.
Source checked: `paper/references.tex`, 29 keys that have no DOI.
Rule: anything not confirmed counts as a fail (UNVERIFIED). ISBN check digits were computed locally for every ISBN given, and all were valid.

## Summary

| Verdict | Count |
|---|---|
| VERIFIED | 28 |
| MINOR_ERROR | 1 (besbes2014: wrong URL) |
| UNVERIFIED | 0 |
| NOT_FOUND | 0 |

Plus 4 notes that do not block (style or completeness, not errors): kinneavy2002 and benedikt2002 use a short cross-reference form; friedman1953 has no page range; hersey1969's volume number was not seen printed in a primary scan.

## Table

| Key | Verdict | Evidence URL(s) | Correction / note |
|---|---|---|---|
| ames2001 | VERIFIED | https://openlibrary.org/isbn/9780824824600 (Paperback, UH Press 2001); https://openlibrary.org/isbn/9780824824785 (Hardcover) | None. Both ISBNs match the stated pbk/hbk formats; full subtitle matches. |
| aristotle2009 | VERIFIED | https://openlibrary.org/books/OL23059262M (by-statement: "translated by David Ross; revised with an introduction and notes by Lesley Brown", OUP 2009, ISBN 9780199213610) | None. |
| arthur1994 | VERIFIED | https://www.jstor.org/stable/2117868 (AER 84(2), May 1994, pp. 406–411, via citation of the stable page); https://ocw.tudelft.nl/wp-content/uploads/ElFarolArtur1994.pdf | None. |
| ashby1956 | VERIFIED | https://en.wikipedia.org/wiki/An_Introduction_to_Cybernetics ; https://resolve.cambridge.org/core/journals/journal-of-mental-science/article/an-introduction-to-cybernetics-by-w-ross-ashby-chapman-and-hall-ltd-london-1956/30D89F11DCB0E7A59F3AA5FFD0D47E31 | None. (A simultaneous Wiley NY issue exists; Chapman & Hall London is correct.) |
| axelrod1984 | VERIFIED | https://jmvidal.cse.sc.edu/lib/axelrod:84.html (Basic Books 1984, ISBN 0465021212); https://edisciplinas.usp.br/mod/resource/view.php?id=5226351 (scan of the 1984 copyright page) | None required. Note: the copyright page gives 0-465-02121-2 as the **paper** ISBN (cloth = 0-465-02122-0). Add "pbk." only if the format matters. |
| bales1955 | VERIFIED | https://link.springer.com/chapter/10.1007/0-387-36921-X_15 (reference list gives exactly pp. 259–306, Free Press); https://www.routledge.com/Family-Socialization-and-Interaction-Process/Bales-Parsons/p/book/9780415436519 (Ch. V) | None. (Some catalogues date the volume [1956]; 1955 is the standard citation.) |
| belbin1981 | VERIFIED | https://openlibrary.org/search.json?q=management+teams+why+they+succeed+or+fail&author=belbin (London: Heinemann, 1981, ISBN 0434901261; US co-issue Wiley/Halsted) | None. |
| benedikt2002 | VERIFIED | https://www.sunypress.edu/isbn/9780791452332 (Ch. 14 by Amélie Frost Benedikt); https://muse.jhu.edu/book/4489 (pp. 226–235) | None on content. Style note: the short form "In Sipiora & Baumlin (Eds.), pp. 226–235" relies on the separate `sipiora2002bau` entry. Full APA 7 form: "In P. Sipiora & J. S. Baumlin (Eds.), *Rhetoric and kairos: Essays in history, theory, and praxis* (pp. 226–235). State University of New York Press." |
| besbes2014 | **MINOR_ERROR** | https://proceedings.neurips.cc/paper_files/paper/2014/hash/91ba7292e5388b90b58d0b839a7f19ec-Abstract.html (HTTP 200; authors and title match); https://proceedings.neurips.cc/paper_files/paper/2014/file/91ba7292e5388b90b58d0b839a7f19ec-Metadata.json (page_first 199, page_last 207); listing at https://proceedings.neurips.cc/paper/2014 | **The URL is wrong.** `.../hash/903ce9225fca3e988c2af215d4e544d3-Abstract.html` returns HTTP 404 (checked twice, both URL forms). Replace it with `https://proceedings.neurips.cc/paper_files/paper/2014/hash/91ba7292e5388b90b58d0b839a7f19ec-Abstract.html`. Authors, title, NIPS 27 and pp. 199–207 are all correct. |
| bondy2008 | VERIFIED | https://ascd.org/el/articles/the-teacher-as-warm-demander (Educational Leadership vol. 66 no. 1, Sept 2008, Bondy & Ross) | None. The ASCD page does not show page numbers; 54–58 comes from ASCD's own reference lists and secondary citations. |
| brainard1967 | VERIFIED | https://en.wikipedia.org/wiki/Multiplier_uncertainty (AER 57(2):411–425, JSTOR 1821642); https://catalogo.biblio.unc.edu.ar/Record/economicas.20278/Details | None. |
| epstein2008 | VERIFIED | https://www.jasss.org/11/4/12.html | None. |
| fletcher1966 | VERIFIED | https://openlibrary.org/books/OL21089239M/Situation_ethics ; https://en.wikipedia.org/wiki/Joseph_Fletcher | None (Philadelphia: Westminster Press, 1966). |
| friedman1953 | VERIFIED | https://www.press.uchicago.edu/ucp/books/book/chicago/E/bo25773835.html ; https://econbiz.de/Record/the-effects-of-a-full-employment-policy-on-economic-stability-a-formal-analysis-friedman-milton/10003554138 | No error. Completeness note: no page range is given. The essay starts at p. 117; sources disagree on the end page (117–132 vs 117–156), so check the end page against a copy before adding it. The essay first appeared in 1951 (in French); if the paper cites it as the source of an idea, it could add "(Original work published 1951)". |
| hackman1986 | VERIFIED | https://scholar.harvard.edu/rhackman/publications/leading-groups-organizations ; https://oreilly.com/library/view/designing-effective-work/9780470623893/11_chap03.html (Ch. 3, Hackman & Walton) | None. Several bibliographies give pp. 72–119. |
| hernandezleal2017 | VERIFIED | https://arxiv.org/abs/1707.09183 | None (4 authors and title match; v1 28 Jul 2017). |
| hersey1969 | VERIFIED | https://assets.td.org/m/59759d86d1ed4390/original/LIFE-CYCLE-THEORY-OF-LEADERSHIP.pdf (TD-hosted scan: "Training and Development Journal, May 1969", first page 26, 9 pages, which fits 26–34); https://assets.td.org/m/3c4a8a86ceb29f7/original/LETTERS-TO-THE-EDITOR-November-1969.pdf | None. Note: May 1969, p. 26 and the 9-page length were confirmed from the primary scan. "Vol. 23, no. 5" is the standard citation and fits a monthly journal (May = no. 5), but I did not see the volume number printed in a primary source. |
| james1961 | VERIFIED | https://mathworld.wolfram.com/James-SteinEstimator.html (cites projecteuclid euclid.bsmsp/1200512173); https://ordb.biotech.ttu.edu/odordb/Data/78346 (vol. 1, pp. 361–379, UC Press 1961); https://www.doi.org/10.1007/978-1-4612-0919-5_30 (reprint) | None. |
| kinneavy2002 | VERIFIED | https://www.sunypress.edu/isbn/9780791452332 (Ch. 3 by James L. Kinneavy); https://muse.jhu.edu/book/4489 (pp. 58–76) | None on content. Same short-form style note as benedikt2002. |
| leary1957 | VERIFIED | https://archive.org/details/interpersonaldia00learrich ; https://libcat.library.tamu.edu/Record/in00000357246/Description (New York: Ronald Press, 1957) | None. |
| maccoby1983 | VERIFIED | https://mpipsyl.disco.mpg.de/Record/MPIPL_cat.PL0011084 ; https://agris.fao.org/search/en/records/65dde6b74c5aef494fd6d65f (Wiley, 1983) | None. Most citations give pp. 1–101 (one catalogue says 1–102). Mussen as series editor and Hetherington as volume editor is the standard attribution. |
| mengzi2008 | VERIFIED | https://openlibrary.org/books/OL19906562M/Mengzi (Hackett 2008, trans. Bryan W. Van Norden; ISBNs 9780872209138 / 9780872209145) | None. |
| railsback2019 | VERIFIED | https://press.princeton.edu/isbn/9780691190822 ; https://libcat.library.tamu.edu/Record/in00004058170/Versions | None. |
| schwartz2010 | VERIFIED | https://openlibrary.org/books/OL24423419M/Practical_wisdom ; https://www.publishersweekly.com/9781594487835 | None. |
| vygotsky1978 | VERIFIED | https://www.jstor.org/stable/j.ctvjf9vz4 ; https://lib.ecu.edu/catalog-preview/catalog/5896657 | None. |
| wang2020 | VERIFIED | https://proceedings.mlr.press/v119/wang20f.html (PMLR 119:9876–9886) | None. |
| wang2021 | VERIFIED | https://iclr.cc/virtual/2021/poster/2717 (links to openreview.net/forum?id=TTUVg6vkNjK); https://arxiv.org/abs/2010.01523 | None. (The OpenReview page sits behind a bot check, so the ID was confirmed through the ICLR page that links to it.) |
| wiener1948 | VERIFIED | https://search.worldcat.org/title/14673572 ; https://en.wikipedia.org/wiki/Cybernetics:_Or_Control_and_Communication_in_the_Animal_and_the_Machine | None (all three 1948 imprints are correct). |
| zinkevich2003 | VERIFIED | https://aaai.org/?p=70848 (AAAI page for the ICML 2003 paper, links to the cited cdn.aaai.org PDF); https://mlanthology.org/icml/2003/zinkevich2003icml-online ; https://bibtex.github.io/ICML-2003-Zinkevich.html (pp. 928–936, AAAI Press) | None. The cited PDF URL resolves (a 232 KB PDF). One secondary source gives 928–935; the bibliographic databases give 928–936. |
