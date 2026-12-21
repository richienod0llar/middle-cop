# Process Record: how this paper was made

**Paper:** *Will the Real Cop Please Stand Up? A Formal and Agent-Based Theory of the Middle Cop* — Rudraksha Samdhani (Dec 2026).

## Who did what
- **Author (human):** proposed the idea and the sibling example; chose venue (JASSS), scope, title, the "conditions" framing after re-review, and every checkpoint decision; created the repository.
- **AI (Claude):** literature search and verification, proofs, simulation code, drafting, simulated peer review, and integrity checks — each by separate, independent agent runs. No human reviewer took part.

## Stages
1. **Research** — 6 parallel searches, ~180 sources checked for existence; novelty check found the residual rule is old (public goods, functional leadership).
2. **Writing** — 10 propositions, simulation, ~8k-word draft.
3. **Integrity check (2.5)** — caught stale numbers and an artefact (the "consistent bad cop wins" result came from frozen trust); fixed.
4. **Review** — 5 reviewers, unanimous Major Revision; 3 critical issues (crowd threshold assumption, one-sided trust, warmth ignored).
5. **Revision 1** — simulation rebuilt with fair tuning; headline flipped to "rule wins".
6. **Re-review** — found that headline fragile too; author chose to reframe around conditions ("neither wins in general").
7. **Revision 2** — contingent trust, noise to 0.6, fine grid, re-tuned global analysis, direct crowd test.
8. **Final integrity (4.5)** — 3 rounds to PASS: 174 references verified, every citation and number checked, proofs re-derived, reproduction byte-identical.
9. **JASSS formatting** — converted to the JASSS template; main text cut from ~11,400 to ~8,000 words at the author's request by deleting text and moving material to appendices (no proposition or number changed); the cut was checked against the audited version by a separate agent.

## Honest self-assessment
- The AI twice overstated results (first "fixed stance wins", then "rule wins"); independent checks caught both. Treat single-run AI conclusions with caution.
- All reviewers were the same model family, so their agreement is weaker evidence than independent human review.
- Several model choices (trust form, over-support cost) remain assumptions; the paper exposes rather than resolves them.
- Not yet done: DOI for the code release; human peer review.

Full records: `review-record/`.
