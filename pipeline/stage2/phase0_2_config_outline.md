# Stage 2 · Phase 0 Paper Configuration Record + Phase 2 Outline

## Paper Configuration Record
| Field | Value |
|---|---|
| Title | Will the Real Cop Please Stand Up? A Formal Theory of the Middle Cop |
| Paper type | Theoretical + computational (formal model with propositions/proofs + agent-based simulation) |
| Discipline | Computational social science / interpersonal psychology / formal ethics |
| Target venue | JASSS (Journal of Artificial Societies and Social Simulation); fallback: Cognitive Science, Topics in Cognitive Science |
| Citation style | APA 7 author–year (natbib `\citet`/`\citep`, `apalike`-style list) |
| Output | LaTeX article (.tex + .bib) → PDF via tectonic at Stage 5 |
| Language | English; **English-only abstract** (JASSS has no bilingual requirement) |
| Length | 8,000–10,000 words main text (ceiling 10,500), plus appendices (proofs, ODD) |
| Existing materials | Stage 1 handoff (RQ brief, 6 bibliographies, synthesis, P1–P10 blueprint, simulation A–I + controls) |
| Author | Rudraksha Samdhani (sole author) |
| Funding / COI | None declared (to be confirmed by author) |
| Ethics | No human participants; simulation only |
| Data/code | Code and results released (repository/DOI to be added before submission) |
| AI use | Disclosed: AI-assisted literature search, drafting and code, all verified by the author |
| Citation verification level | Strict for this paper (only sources verified in Stage 1 or Stage 2) |

## Outline (word budget ≈ 9,400)
1. **Introduction** (900) — the good-cop/bad-cop dichotomy; the third role; sibling parable; contributions (integration, relational value decomposition, three combined results, ABM boundary conditions); honest novelty statement.
2. **Background: five literatures, one decision** (1,800)
   2.1 Fit, not flexibility (CAPS, regulatory/coping flexibility, self-monitoring ≠ middle cop)
   2.2 Complementarity and role division (interpersonal circumplex — dyadic; Bales & Slater specialists; functional leadership; backup behaviour)
   2.3 Caregivers, compensation and its limits (authoritative parenting, buffering, discrepancy, harshness; contingent tutoring incl. failed replication)
   2.4 Good cop/bad cop as extraction (Hilty & Carnevale; Brodt & Tuchinsky; ethics)
   2.5 Philosophical frame (mean relative to us, phronesis; Confucian timeliness and harmony; situationism and the CAPS reply)
   2.6 Formal precedents (public-good best response; attenuation; Cournot/consensus stability; band of inaction; requisite variety; learning bounds; difference rewards)
3. **The model** (900) — stance space, need, co-actors, residual, loss; policies (good, bad, blend, random switcher, middle cop); assumptions and their justification.
4. **Results I: analytic propositions** (2,400) — P1–P3 (residual, redundancy, value = residual variance with Cov(θ,b) decomposition); P4 noisy diagnosis; P5 too many middle cops; P6 two modes ≈ 2/π; P7 band of inaction; P8 perceptive vs reactive; P9 crowd threshold; P10 polarisation. Each: statement, intuition, short proof sketch, figure/simulation check; full proofs in Appendix A.
5. **Results II: agent-based sibling scenario** (1,300) — ODD summary (full ODD in Appendix B); main comparison; controls (random switcher, matched input, both-balanced); trust/standing; band sensitivity; where the middle cop loses.
6. **Discussion** (1,500) — what the middle cop is (and is not); consistency of rule vs behaviour; ethics (benevolent vs extractive); the bad cop as structure not harshness; implications for families, mentoring, teams; testable predictions and a proposed preregistrable study.
7. **Limitations** (450)
8. **Conclusion** (250)
Back matter: data/code availability, ethics, CRediT, COI, funding, AI-use statement. Appendix A proofs; Appendix B ODD protocol; Appendix C parameter tables.

## Figures (from pipeline/sim/figures)
F1 value vs co-actor tracking (A) · F2 noisy diagnosis (B) · F3 too many middle cops (C) · F4 crowd threshold (H) · F5 polarisation (I) · F6 switching band (E) · F7 sibling ABM (G). Table 1 requisite variety (D); Table 2 ABM incl. controls.
