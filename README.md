# Will the Real Cop Please Stand Up?
### A Formal and Agent-Based Theory of the Middle Cop

Rudraksha Samdhani (2026) · paper, code and full research record

**[Read the paper (PDF)](paper/main.pdf)**

---

## What this is about

Everyone knows the *good cop* (warmth) and the *bad cop* (structure and
demands). This paper studies a third role, the **middle cop**: a helper who
reads what a person needs, subtracts what the people around them already
supply, and supplies the remainder. Next to a warm older sibling, the middle cop
is firm; on the days that sibling is stern, the middle cop is warm.

The paper:

- proves **ten propositions** in a support–challenge model. Most restate known
  results from economics, control theory and learning theory. One appears to
  be new: helpers who each act as if they were the only one make things worse
  once there are more than $2 + \tau^2/\sigma^2$ of them (reading noise over
  situational variability), unless they account for each other;
- tests the rule in an **agent-based model** of a younger sibling, an elder
  sibling, a parent and a friend, against the best fixed "good cop" or "bad
  cop" stance, with equal tuning budgets, several trust and growth models and
  a global sensitivity analysis.

**Main finding:** neither wins in general. The middle cop does better when it
reads the situation accurately, when changing stance costs little trust, and
when what is missing keeps changing; a consistent stance does better otherwise.

## Repository layout

```
paper/                  the paper
  main.tex, main.pdf      source and compiled PDF (this folder is the submission)
  numbers.tex             every simulation number in the paper, generated (do not edit)
  references.tex          reference list, generated from refs/
  refs/                   verified reference database and the script that builds references.tex
  figures/                the four figures used in the paper
code/                   simulations
  mc_sim.py               numerical checks of the propositions
  mc_abm.py               agent-based model, tuning, maps, sensitivity analyses
  make_verif_fig.py       verification figure
  make_numbers.py         writes paper/numbers.tex from results/
  results/, figures/      stored outputs
  archive/                earlier versions kept for transparency (not used for results)
review-record/          how the paper was made, stage by stage
  1-research/             literature searches, source verification, model blueprint
  2-writing/              paper configuration, reference provenance
  2.5-integrity-check/    first integrity audit and fixes
  3-peer-review/          five simulated reviews and the editorial decision
  3b-re-review/           verification review of the first revision
  4-revisions/            responses to reviewers, revision scripts, earlier drafts
  4.5-final-integrity-check/  final audit (three rounds to pass)
submission/             JASSS submission kit (see submission/SUBMISSION.md)
  jasss/                  paper in the JASSS template, anonymised and full PDFs, figures, build script
  comses/                 CoMSES Net model package and ODD
essay/                  the original two-page essay the project started from
PROCESS_RECORD.md       one-page summary of the process and its limits
requirements.txt        pinned Python package versions
```

## Reproducing everything

Requirements: Python 3.12 and a LaTeX engine (built with
[Tectonic](https://tectonic-typesetting.github.io/)).

```bash
cd code
python3.12 -m venv .venv
.venv/bin/pip install -r ../requirements.txt

.venv/bin/python mc_sim.py              # proposition checks   (~1.5 min)
.venv/bin/python mc_abm.py              # agent-based model    (~3.5 min)
.venv/bin/python make_verif_fig.py
.venv/bin/python make_numbers.py ../paper/numbers.tex
cp figures/verification.pdf figures/abm_fronts.pdf figures/abm_map.pdf figures/abm_multi.pdf ../paper/figures/

cd ../paper
python3 refs/emit_refs.py main.tex refs/refs_all.json references.tex
tectonic main.tex
```

All experiments use fixed seeds, so the results and `numbers.tex` reproduce
byte for byte with the versions in `requirements.txt`.

Some outputs are not used in the paper and are kept only for the record:
experiment G in `mc_sim.py` (the earlier sibling model), `abm_global.json`
(an earlier sensitivity analysis without re-tuning) and the corresponding
figures in `code/figures/`.

## About the process

The project used AI tools (Claude) for the literature search, proofs, code,
drafting, a simulated five-reviewer peer review and repeated integrity checks;
every stage is documented in `review-record/`. No human reviewer has yet read
the paper. See [PROCESS_RECORD.md](PROCESS_RECORD.md) for a summary, including
where the AI overstated results and how that was caught.

## Citation

Samdhani, R. (2026). *Will the Real Cop Please Stand Up? A Formal and
Agent-Based Theory of the Middle Cop*. Manuscript.

Model: Samdhani, R. (2026, December 21). *A Formal and Agent-Based Theory of the
Middle Cop* (Version 1.0.0). CoMSES Computational Model Library.
https://www.comses.net/codebases/dbdd5c80-cd56-4d42-b7cd-c5a96c9ff8c3/releases/1.0.0/

## License

- **Code** (`code/`, and the scripts in `paper/refs/` and `review-record/`): [MIT](LICENSE).
- **Everything else** (the paper, figures, results data, review record, essay): [CC BY 4.0](LICENSE-CC-BY-4.0). You may share and adapt it with credit to the author.

Short quotations from published works in these files belong to their rights holders and are not covered by either license.
