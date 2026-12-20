# Middle-cop model: complementary stance-taking among caregivers

Code for the paper *Will the Real Cop Please Stand Up? A Formal and Agent-Based
Theory of the Middle Cop*.

A "middle cop" is a helper who reads what a target needs, subtracts what the
other people around the target already supply, and supplies the remainder: firm
next to a warm caregiver, warm next to a stern one. The package contains

- `code/mc_sim.py`: numerical checks of the paper's analytic propositions
  (noisy diagnosis, too many helpers, crowd threshold, quantisation, band of
  inaction, learning, role drift);
- `code/mc_abm.py`: the agent-based model. A younger sibling (the target, with
  stress, competence and trust), an elder sibling with a fixed or moody style,
  and a friend who follows either a fixed stance or a middle-cop rule. Both
  policy families are tuned with equal budgets and compared on fresh, paired
  replications under four trust models and two growth models, with maps, a
  global sensitivity analysis (both families re-tuned in every draw) and a
  multi-agent scenario with a parent, the elder sibling and the friend;
- `code/make_verif_fig.py` and `code/make_numbers.py`: the verification figure
  and the file of numbers quoted in the paper;
- `code/results/` and `code/figures/`: the stored outputs used in the paper;
- `docs/ODD.md`: the ODD description of the agent-based model.

## Running

Python 3.12 with the pinned versions in `code/requirements.txt`:

```bash
cd code
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python mc_sim.py          # proposition checks, about 1.5 minutes
.venv/bin/python mc_abm.py          # agent-based model, about 3.5 minutes
.venv/bin/python make_verif_fig.py
.venv/bin/python make_numbers.py numbers.tex
```

Outputs go to `code/results/` (JSON) and `code/figures/` (PDF). Every
experiment has its own fixed seed (`SEED = 20261220` in `mc_sim.py`,
`SEED = 20261221` in `mc_abm.py`, plus a fixed offset per experiment), so the
stored results reproduce exactly with the pinned package versions. The model is
vectorised with NumPy over replications; there is no GUI.

Some stored outputs are not used in the paper and are kept for the record:
experiment G in `mc_sim.py` (an earlier sibling model) and `abm_global.json`
(an earlier sensitivity analysis without re-tuning).

## License

MIT (see `LICENSE`).
