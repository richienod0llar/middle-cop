# Stage 2.5, round 2: integrity re-verification

**Paper checked:** `paper/main.tex` (14:46), with `numbers.tex` and `references.tex`. Line numbers below refer to this file.
**Code checked:** `pipeline/sim/mc_sim.py` and `make_numbers.py`. Diffed against `mc_sim_v1_pre_integrity.py` and `main_v1_pre_integrity.tex`.
**Verifier:** an independent agent that did not write the paper or the round-1 reports. Nothing in `paper/` or `pipeline/sim/` was changed. Scratch work is in `/private/tmp/claude-501/s/758964896056/scratchpad/repro2/`.

---

## 0. Summary

| Status | Count |
|---|---|
| RESOLVED | 77 |
| PARTIALLY RESOLVED | 8 |
| UNRESOLVED | 9. Seven are minor or pedantic; the PSCI citation was optional; the random-switcher magnitude issue no longer affects any conclusion. |
| New issues introduced by the revision | 7 (all minor) |
| Issues that existed before but were missed in round 1 | 1 |

**Reproducibility: PASS.**
- The code was copied to a fresh folder and run there.
- All 9 result JSONs are byte-identical to the archived ones.
- The regenerated `numbers.tex` (287 macros) is byte-identical to `paper/numbers.tex`.
- The figures differ only in the embedded `/CreationDate`.
- Every macro used in `main.tex` (162 of them) is defined.
- A scratch copy compiled with tectonic, with no undefined citations or references.
- **One exception:** the run took **91 s** (wall time 1:31), but the paper says "under one minute" (line 488).

**Failure-mode verdicts after revision**

| Mode | Verdict |
|---|---|
| 1: implementation bugs | **CLEAR** |
| 3: hallucinated results | **CLEAR** |
| 5: bug reframed as insight | **CLEAR** |
| 6: methodology fabrication | **SUSPECTED (minor)**: runtime claim; code comments contradict the paper's disclosure |
| 7: frame-lock | **CLEAR**, with small wording residuals |

---

## 1. Resolution check: every non-clean round-1 finding

R = RESOLVED, P = PARTIALLY RESOLVED, U = UNRESOLVED.

### Phase A (references without DOI)
| ID | Finding | Status | Where |
|---|---|---|---|
| A1 | besbes2014 wrong URL | R | references.tex:61 (now the `91ba72…` hash, which round 1 confirmed) |
| (notes) | kinneavy/benedikt short form; friedman1953 pages; hersey1969 volume | unchanged (non-blocking) | references.tex:51, 159, 198, 234 |

### Phase B (citation context)
| ID | Finding | Status | Where / remark |
|---|---|---|---|
| B8 | berkien2012 "predicted" | R | 92 ("was associated with … effects were small") |
| B9 | schofield2016 outcomes misdescribed | R | 92 (physical health buffered; BMI amplified) |
| B10/E34 | pinquart2017 "the" dimension | R | 66 ("Harsh and psychological control"). New nit: "nothing here recommends **it**" should now be "them" |
| B17 | brodt2000 model | R | 100 |
| B20 | kassin contrast → false confessions | R | 100, 438 (maximisation plus minimisation) |
| B23 | Mengzi quotations misattributed (MAJOR) | R | 108 now cites `legge1895`, with Van Norden as a modern translation; references.tex:261 |
| B25 | Zhongyong *he* gloss | R | 108 |
| B27 | Bergstrom best response, income effects | R | 56, 188 |
| B28 | one-for-one crowding out | R | 116 |
| B34 | hazan2007 "logarithmic rate" | R | 328 |
| B41 | "when one person supplies both" | R | 343 |
| B52 | "this journal"; Epstein for ODD | R | 361 |
| B53/E36 | fletcher1999 for two authoritative parents | R | 417 (now only simons2007, and only for the trust condition) |

### Phase E (claims)
| ID | Finding | Status | Where / remark |
|---|---|---|---|
| E2 | polarisation novelty | R | 61, 116, 343, 474 (control precedents credited: simpsonporco2013, weitenberg2019, tegling2019) |
| E3 | perceptive vs reactive novelty | R | 41, 61, 328 ("textbook results … the contribution here is the interpretation") |
| E4 | "three combine known results into new ones" | R | 41, 61 |
| E5 | "reproduces every analytic prediction" | R | 41, 474 (which propositions the ABM tests is now stated) |
| E6 | "worse than any fixed role" (UNSUPPORTED) | R | 41, 209, 409 ("worse than the best fixed role … though better than the good cop") |
| E8 | balanced caregivers beat compensation unconditionally | R | 41, 417 (made conditional on trust; additive numbers reported) |
| E9 | "consistent bad cop does better" | R | 41, 413 (now "a consistent, mostly firm stance", backed by the best-fixed oracle and the trust₀ sweep) |
| E19 | Prop 1 for any convex loss | R | 355 |
| E21 | Exp B "three decimals" | R | 226 (`\BMaxDev` = 0.003) |
| E22 | Exp C 0.525 | R | 250 (macros 0.509–0.540 vs 0.526) |
| E24 | Lloyd D₄ 0.118 | R | 291 (macros; "within 0.002 of the tabulated values" is true: largest deviation 0.0009) |
| E26 | Exp F 24.16 | R | 328 (`\FObs` 24.60, CI 23.3–25.9, prediction 24.24 inside) |
| E27 | Exp I 35.1 / 0.42 | R | 343 (32.2 vs 32.4; anchored 0.41–0.44 for t ≥ 500 vs 0.41) |
| E33 | "reproduces every number" | **P** | 488. All numbers now reproduce, but "in under one minute" is false: 91 s, because of the new grid searches. Fix: "in about two minutes". |
| E37 | literature and simulation agree | R | 430 ("trust condition of our simulation") |
| E39 | no study of deliberate complementing | R | 476 ("for the target's benefit") |

### Phase C (numbers), Mode 1, Mode 5, Mode 6
| ID | Finding | Status | Where / remark |
|---|---|---|---|
| B-1 | Exp B precision | R | 226 |
| C-4 | Exp C 0.525 | R | 250 |
| H-1 | Exp H "two or three decimals" | R | 274 (`\HMaxRel` = 0.6% relative; checked: the largest relative error is 0.6%) |
| D-4 | D₄ rounding | R | 291 |
| F-1 | 24.16 | R | 328 |
| F-2 | Exp F parameters undisclosed | R | 328, 574 |
| I-1 | 35.1 | R | 343 |
| I-4 | "settles at 0.42" | R | 343 (range given) |
| F2-b | "bad cop by far the best fixed role" | R | 411 |
| F3-c | "fewer changes of stance" not traceable | **P** | 417. The final trust (0.65 vs 0.30) is given as indirect evidence, but the controls still do not store `switch_rate` (mc_sim.py:440–447). Fix: add `switch_rate` to the controls dict and quote it. |
| G-1 | periods and burn-ins undisclosed | R | 304, 574 |
| Dec-2 | "every number" | **P** | Same as E33 (runtime). |
| M1-1 | fixed policies' first-period "switch" bug | R | mc_sim.py:338–343 (x_prev = own stance); ODD 543 |
| M1-2 | s2_hat used the updated mean | R | mc_sim.py:381–383; ODD 541 describes it |
| M1-3 | random switcher's jump is larger than the middle cop's (trust condition) | U | Low priority: the paper no longer claims the middle cop beats it under trust. |
| M1-4 | naive rule clipped at 0 (cannot soften) | R (disclosed) | ODD 541 |
| M5-c | bad cop's trust-scaling artefact presented as consistency | R | 413 says so explicitly. Code adds a hindsight-optimised best-fixed stance (mc_sim.py:404–414) and a trust₀ sweep over 0.3/0.5/0.8/1.0 (450–458). See §4. |
| M5-F1 | "three quarters" vs arbitrary fixed stances | R | 409 (now vs the best fixed stance, 0.136 vs 0.247, "roughly half"; 0.55 checked) |
| M5-a | polarisation with bounded stances | **P** | 343 adds the bounded caveat. But the new claim "many runs end with the two caregivers near opposite extremes" is not backed by any reported output (see N3). The abstract (41) still says "drift into opposite roles" with no bound caveat. |
| M5-d | naive rule gives ≈0 warmth on warm days, so trust cannot rebuild | U | Not mentioned. Optional: one clause in Finding 3. |
| M6-1 | periods | R | 304, 574 |
| M6-2 | undisclosed parameters | **P** | 574 now lists A, B, C, D, E, F, H and I. The Exp F dynamic-regret run (mc_sim.py:304–313) is still computed but never reported. Fix: delete it or mention it in App. B. |
| M6-3 | "parameters set from theory" | **P** | The paper is fixed (369, 541, 474: "set a priori and illustrative … revised once during development"). But the code comments at **mc_sim.py:320–324** still say "fixed BEFORE looking at outcomes" and "set from theory, not tuned on outcomes", which contradicts the paper's own disclosure. Fix before releasing the repository. |
| M6-4 | "all fixed before outcomes were examined" | R | removed; honest disclosure at 474, 541 |
| M6-5 | single shared seed | R | mc_sim.py:587–591 (one seed per experiment); 574 |
| M6-6 | ODD omissions (stern-day noise, initial stance, σ̂²) | R | 539, 543, 541 |

### Proofs
| ID | Finding | Status | Where / remark |
|---|---|---|---|
| P1 | X non-empty | U (pedantic) | 185 |
| P2 | corollary needs v ≠ 0 | R | 195, 509 |
| P3 | "loss zero" assumes an unconstrained stance | U | 201, 511. Fix: "A middle cop who observes r_t and whose stance is unconstrained has loss zero." |
| P4 | Σ_r+T invertible; "all policies" = measurable functions of y | R | 220, 515 |
| P5 | (d) needs Q = qI, 0<κ<2, independent noise | R | 245, 517 |
| P6 | needs E r = 0 | R | 261, 519 |
| P7a | symmetry of the 2-level Gaussian quantiser only cited to Max | **P** | 521 now gives g(c) and a numerical grid check. That is honest but is not a proof. Fix: cite Kieffer (1983), *IEEE Trans. Inf. Theory* 29(1), 42–47, doi:10.1109/TIT.1983.1056622 (verified on Crossref): the locally optimal quantiser is unique for log-concave densities, so the symmetric Lloyd–Max fixed point is the optimum. |
| P7b | 64% holds only in 1-D | R | 291 (the d-dimensional statement (2/π)λ_max is correct for a Gaussian residual) |
| P8 | band of inaction: proof weaker than the statement; "<"; objective unstated | R | 299–300, 523–525. New proof checked line by line in §3.2. Two small new gaps (N2). |
| P9 | (b) Gaussian / independent innovations | R | 324, 527 |
| P9-abs | abstract "converges to best fixed role" | R | 41 |
| P10a | (c) needs 0<λ<2 | R | 339 |
| P10b | shortfall needs 2k+λ ∈ (0,2) and can be negative | U (minor) | 339. Fix: "(when 0<2k+λ<2; negative if a₁+a₂ > θ)". |
| P10c | correlated misreadings scale drift by (1−ρ_ε) | U (optional) | — |
| Rob-1 | constrained convex loss | R | 355 |
| Rob-2 | "any positive-definite weighting reduces … by a change of variables": X transforms too | U | 164. Fix: add "(the feasible set transforms with it)". |
| Rob-3 | "saturation turns divergence into oscillation between the bounds" stated as fact | U | 355. Fix: "in our simulations, saturation …" or "we conjecture". |

### Other inconsistencies, novelty, originality
| ID | Finding | Status | Where |
|---|---|---|---|
| O1 | Finding 1 vs 2 (blend vs bad cop) | R | 411 |
| O2 | 0.808 vs 0.805 "higher" | R | 417 ("similar competence") |
| O3 | Finding 5 omitted the loss comparison | R | 415 |
| O4 | Cheng "329 samples" | R | 78 ("329 effect sizes (N = 58,946)") |
| O5 | "factor of n" condition; "noise protects" clause | R | 274 |
| N-6 | Prop 6: credit Radner | R | 116, 274 |
| N-9 | Prop 9 textbook | R | 328 |
| N-10 | Prop 10 control precedent | R | 116, 343 |
| N-opt | Meisel et al. 2025 PSCI (optional) | U (optional) | — |
| D-1 | Martin et al. near-verbatim | R | 92 (reworded) |
| D-2 | Fletcher et al. close paraphrase | R | 92 (reworded; still accurate) |

### Mode 7
| ID | Finding | Status | Where |
|---|---|---|---|
| 7-1 | Definition immunises the thesis | R | 168–172 (the rule is now a falsifiable hypothesis, kept apart from the optimal policy), 419 |
| 7-2a | hindsight claim | R | 41 |
| 7-2b | polarisation claim needs λ = 0 and unbounded stances | **P** | 41 adds "without a personal default"; the bound caveat appears only in the body (343) |
| 7-2c | "worth exactly the variance" | R | 482 ("With perfect observation") |
| 7-2d | novelty | R | 41, 61, 474 |
| 7-3 | selective ABM emphasis; wise rule "from theory" | R | 409–419, 369 |
| 7-4 | competing explanations | R | 452–454 |
| 7-5 | closing line | R | 482 |

**Tally:** 77 R, 8 P (E33, Dec-2, F3-c, M5-a, M6-2, M6-3, P7a, 7-2b), 9 U (M1-3, M5-d, P1, P3, P10b, P10c, Rob-2, Rob-3, N-opt).

---

## 2. Reproducibility

Procedure:
1. `mc_sim.py` and `make_numbers.py` were copied to `scratchpad/repro2/`.
2. `mc_sim.py` was run with the project venv. It exited with code 0 in 91 s (90.6 s user time).
3. `make_numbers.py repro2/numbers.tex` was run.

Results:
- `cmp` against `paper/numbers.tex`: **identical** (287 macros).
- All 9 `results/*.json`: identical to `pipeline/sim/results/`.
- Figures: they differ only in `/CreationDate`. `paper/figures` equals `pipeline/sim/figures`.
- Macros: all 162 macro names used in `main.tex` are defined. A tectonic compile of a scratch copy completed with no undefined control sequences, citations or references.

**Is each sentence's comparison correct, given the macro values?** All checked; every one is correct except where noted.

| Line | Statement | Values | OK? |
|---|---|---|---|
| 209 | within `\AMaxDev`; random worse than the best fixed by 0.83–0.84, better than the good cop | 0.02; 0.83/0.84; random < good at all 13 γ | ✓ |
| 226 | within 0.003; naive overtakes fixed at τ = σ | 0.003; at τ = σ, 1.0025 vs 1.0013 | ✓ |
| 250 | κ = 1.9: 0.509–0.540 vs 0.526; fixes 0.098–0.102 | as stated | ✓ |
| 274 | 0.6% relative; crossings at n = 3, 4, 6 | loss 1.005, 1.004, 0.999 at those n | ✓ |
| 291 | D_K 1.001/0.364/0.191/0.118, within 0.002 of Max | largest deviation 0.0009 | ✓ |
| 304 | ρ = 0.5: 0.1/0.4/0.9; zero without cost; always above bound (b) | ρ = 0.9 also above (0.1 > 0.0125, 0.3 > 0.05, 0.5 > 0.125) | ✓ |
| 328 | 24.60 (23.3–25.9) vs 24.24; within error at every horizon | prediction inside the CI at all 5 T | ✓ |
| 343 | 32.2 vs 32.4; gap 0.020 "small"; anchored 0.41–0.44 vs 0.41 | as stated | ✓ |
| Tab 2 | half-widths ≤ 0.023 / 0.004 | the macro takes the max over the main runs only; controls max 0.0065 / 0.0016, so the caption is still true | ✓ |
| Tab 2 | bold cells | the best of each block on both measures | ✓ |
| 409 | wise 0.136 "roughly half" of best fixed 0.247; highest competence 0.805 vs 0.642; matched 0.547 "barely better" than blend 0.588; random 0.842 worse than best fixed, better than good | ratio 0.55 | ✓ (but see N5 on the competence comparator) |
| 411 | best fixed (0.0, 0.5); bad 0.649 vs good 1.426; blend 0.588 < bad | ✓ | ✓ |
| 413 | naive trust 0.08, competence 0.392; wise 0.30 / 0.593; best fixed better on both (0.249 / 0.670); bad loss 0.259; at every trust₀ the best fixed beats both rules on both measures; trust₀ = 0.3: best fixed (0.1, 1.2), trust 0.88, competence 0.755 | all 4 trust₀ values checked; CIs do not overlap | ✓ |
| 415 | p = 0: naive beats best fixed (0.208 < 0.245; 0.770 > 0.672); wise has the highest competence, 0.804 (also checked against good, blend and random at p = 0); p = 0.02: wise competence 0.750 > 0.671 at a higher loss (0.342); from 0.05 up, best fixed wins on both; band 0.5 gives competence 0.736 > 0.670 and loss 0.577; band 0.8 stops switching (switch rate 0.000) | ✓ | ✓ |
| 417 | balanced blend under trust 0.220 / 0.808 beats warm elder + naive, wise or best fixed; additive wise 0.136 < 0.238, competence 0.805 vs 0.808 "similar"; balanced wise 0.088 < 0.220, trust 0.65 | ✓ | ✓ |
| 488 | "under one minute" | 91 s | **✗** (N1) |

---

## 3. New text check

### 3.1 New citations (all metadata verified on Crossref or arXiv)
| Key | Exists / metadata | Supports the citing sentence? |
|---|---|---|
| radner1962 | ✓ *Ann. Math. Stat.* 33(3), 857–881, doi:10.1214/aoms/1177704455 | ✓ (116, 274). The person-by-person optimality condition at a symmetric linear rule gives σ² = k(nσ²+τ²), i.e. k_c. So "Part (a) is an instance of team decision theory" is accurate. |
| weitenberg2019 | ✓ *IEEE TAC* 64(10), 3967–3982, doi:10.1109/TAC.2018.2884650 | ✓ (116, 343). The arXiv abstract describes a decentralised **leaky** integral controller and the trade-off between performance and robustness, and between disturbance rejection and convergence, which supports "leaky integration at the price of a steady-state error". |
| tegling2019 | ✓ *Syst. Control Lett.* 130, 23–31, doi:10.1016/j.sysconle.2019.06.005 | ✓ (general support). Measurement noise degrades distributed integral control unless the integral states are aligned. That supports "drifts under noise" in spirit; it is not a two-controller split result. |
| simpsonporco2013 | ✓ *Automatica* 49(9), 2603–2611, doi:10.1016/j.automatica.2013.05.018 | ✓ for "droop" and power sharing. It does not itself analyse integral drift; that support comes from the co-cited papers. Acceptable as a group citation. |
| legge1895 | ✓ *The Chinese Classics, Vol. 2: The Works of Mencius*, 2nd ed. rev., Clarendon Press, 1895 | ✓. The quoted words are Legge's (round 1 matched them on Wikisource). Low-risk caveat: Wikisource may carry the 1861 text, so check the 2nd-edition wording against a scan. |

### 3.2 Proposition 8: new proof, line by line (statement 297–301, proof 523–525)

**Part (a).**
- Setup:
  - h_t contains r_t.
  - V(x, h) = min{Q(x, h), Q(−x, h) + c}, with Q(y, h_t) = E[(r_t−y)² | h_t] + βE[V(y, h_{t+1}) | h_t].
  - Correct for x ∈ {±a}.
- Claim |V(+a, h) − V(−a, h)| ≤ c: **correct.**
  - V(−a) + c = min{Q(−a)+c, Q(+a)+2c} ≥ min{Q(−a)+c, Q(+a)} = V(+a), and symmetrically.
  - This needs the residual process to be exogenous, i.e. h_{t+1} does not depend on the action. The model satisfies this, but the paper does not state it.
- Q(−a) − Q(+a) = 4ar_t + βE[V(−a) − V(+a)] ≤ 4ar_t + βc: **correct.**
- Switching from −a to +a strictly pays only if 4ar_t > c(1−β), and symmetrically from +a.
  - So inside |r_t| ≤ c(1−β)/(4a), staying is (weakly) optimal.
  - "An optimal policy never switches" is right, read as "there is an optimal policy that never switches", with ties broken toward staying.
- Needs V finite, i.e. sup_t E r_t² < ∞. "All second moments are finite" (505) is close enough, but "uniformly bounded" would be exact.
- **Verdict: CORRECT.**

**Part (b).**
- The algebra is correct, and the bound is now "≤", which fixes round-1 issue (iii).
- **New small gap:**
  - Statement 300 and proof 525 assume only "mean-zero innovations".
  - E[r_{t+s} | r_t = r] = ρ^s·r needs E[η_{t+j} | r_t, …] = 0, i.e. martingale-difference or independent innovations.
  - The pre-revision proof said this; the revision dropped it.
  - Fix: "innovations with zero mean conditional on the past".
- The scope, "switch-and-hold for any fixed number of periods", now matches the proof, which fixes round-1 issue (i).
- 304 says correctly that (a) covers every policy and (b) only switch-and-hold strategies. Limitations (474) says "necessary conditions". Consistent.
- Minor: Experiment E is an average-cost, threshold-policy experiment. "Always above the bound in part (b)" is an empirical observation, not an implication of (b). The wording "because a switch may later need to be undone" is heuristic but acceptable.

### 3.3 Results II (Section 5) and Appendix B against the code
- Design (365–369) matches `run_G` and `exp_G`:
  - fixed stances (0.8,0), (0,0.8), (0.4,0.4);
  - best fixed by grid over {0,…,1.2}², 30 reps × 300 periods, then fresh evaluation;
  - random switcher;
  - matched input;
  - naive and wise rules with band 0.1, floor 0.2, ÷max(trust, 0.5);
  - 600 periods, 200 reps.
- ODD process (539) matches code lines 351–397, including the stern-day ε, the trust update and the switch threshold of 0.3 L1.
- σ̂² description (541) matches the fixed code.
- Initialisation (543) matches.
- Best-fixed search (545) matches, including 20 reps for the trust₀ sweep.
- Sensitivity design (547) matches:
  - penalty grid × 7 policies, 80 reps;
  - trust₀ ∈ {0.3, 0.5, 0.8, 1.0}, 100 reps, re-optimised best fixed;
  - band grid at p ∈ {0, 0.05, 0.2}, 80 reps.
- Analytic-experiment parameters (574) match the code (spot-checked A, C, E, F, I).
- Remaining mismatches:
  - (i) the code comments at 320–324 (see M6-3);
  - (ii) the controls do not store a switch rate (F3-c);
  - (iii) the Exp F dynamic run is unreported.
- Table 3 has no CI statement. The trust₀ half-widths reach 0.032 for loss. No claim depends on a difference that small: the trust₀ = 0.8 bad cop vs best fixed difference (0.250 vs 0.254) is not claimed.

### 3.4 New Definition (168–172) and "Competing explanations" (452–454)
- **Definition:** sound. It separates the falsifiable rule from the optimal policy.
  - One overstatement at 172: "In the quadratic, additive model … the two coincide when the gain is calibrated (Props 1 and 4)".
  - Prop 4 gives optimality only among linear rules unless the residual and the noise are jointly Gaussian, and Prop 1 gives the projection when stances are constrained.
  - Fix: "coincide among linear rules (and among all rules when residual and noise are jointly Gaussian), for unconstrained stances".
- **Competing explanations:**
  - (1) "a predictable caregiver may matter to a child for reasons the loss function does not represent" is hedged but uncited.
    - Suggest Davis et al. (2017), *PNAS* 114, 10390–10395, doi:10.1073/pnas.1703444114 (unpredictable maternal signals and cognitive development).
    - Or Glynn & Baram (2019), *Front. Neuroendocrinol.* 53, 100736, doi:10.1016/j.yfrne.2019.01.002.
    - Both verified on Crossref.
  - The cialdini1995 use is fine; round 1 checked it.
  - (2) The paternalism point needs no citation.
  - (3) `hernandezleal2017` is a survey of multi-agent learning under non-stationarity. It supports "other agents adapt" in general, but not the family example "becoming softer because someone else is firm".
    - Fix: rephrase as "(the general problem of adapting alongside other adapting agents is surveyed by …)".
    - The same citation at 476 has the same weakness, which predates the revision.

---

## 4. Failure modes after revision

**Mode 1: CLEAR.**
- Both ABM issues from round 1 are fixed:
  - fixed policies now start at their own stance (mc_sim.py:338–343);
  - σ̂² now uses the pre-update mean (381–383).
- I reviewed the new code (`best_fixed_stance`, the trust₀ sweep, per-experiment seeds). I found no new bug:
  - the best-fixed stance chosen at p = 0.05 is reused across penalties, which is harmless because a fixed stance never switches;
  - `x_prev = x` aliasing is harmless because the arrays are not mutated.
- The random-switcher magnitude asymmetry (M1-3) remains, but it now cuts against a comparison the paper no longer makes.

**Mode 3: CLEAR.**
- Every simulation number in the text is a macro generated from the JSON, and a fresh rerun reproduces both the JSON and `numbers.tex` byte for byte.
- Hard-coded numbers that remain are analytic (24.24, worked example, D_K) or parameters, and were checked.

**Mode 5: CLEAR.**
- The specific concern is resolved. Line 413 now says: "The fixed stances that supply no warmth leave trust at its initial value, so their nominal challenge is scaled down by that value; the fixed bad cop's apparent success with a low loss (0.259) comes from this scaling, not from consistency as such."
- The headline is no longer "the bad cop wins". It is "a hindsight-optimised fixed stance beats the implemented rules". Two new analyses show this is robust:
  - the trust₀ sweep: the best fixed beats both rules on both measures at 0.3, 0.5, 0.8 and 1.0 (checked; CIs do not overlap);
  - the penalty sweep: at p = 0 the naive rule beats the best fixed on both measures. That locates the cause in the switching penalty, not in the trust scaling.
- The paper discloses that the oracle benchmark is "deliberately optimistic" (369) and that the wise rule's parameters are untuned (474).
- Residuals:
  - the polarisation-with-bounds claim (N3);
  - the loss-only framing of "not too firm" (N5).
  - Neither reframes a bug as an insight.

**Mode 6: SUSPECTED (minor).**
- The paper's methods now match the code in every checked respect: periods, burn-ins, parameters, seeds, ODD details, best-fixed search, sensitivity grids.
- Two description mismatches remain:
  - (a) "under one minute on a laptop" (488) is false; the run takes 91 s;
  - (b) the code that is to be released states at mc_sim.py:320–324 that the policies were "fixed BEFORE looking at outcomes" with "parameters set from theory, not tuned on outcomes". That directly contradicts the paper's honest disclosure that the wise rule was revised once after an earlier version performed poorly (474, 541).
- Also the unreported Exp F dynamic run. Each is a one-line fix.

**Mode 7: CLEAR** (with small wording residuals).
- What changed:
  - The Definition no longer makes the thesis unfalsifiable.
  - Results II states plainly: "We do not read that result as a success of the middle-cop idea in disguise; it is a boundary of the rule" (419).
  - The abstract, the Discussion's fourth limit (430) and the Conclusion (482) all carry the fragility boundary.
  - Novelty claims are scaled down, and a competing-explanations subsection exists.
- Residuals that tilt slightly toward the thesis:
  - abstract "drift into opposite roles" with no bound caveat (41);
  - "the random switcher … performs badly in every condition" (434). This predates the revision and round 1 did not flag it. It is false on competence: at p = 0 in the trust condition the random switcher's competence, 0.688, exceeds every fixed role's (best fixed 0.672), and in the additive main run 0.688 > 0.642 (best fixed).

---

## 5. Issues still open (with fixes)

**Introduced by the revision**
- **N1 (488):** the runtime claim is false (91 s). Fix: "in under two minutes on a laptop".
- **N2 (300, 525):** Prop 8(b) "mean-zero innovations" is too weak. Fix: "innovations with zero mean conditional on the past". In (a), also state that the residual process does not depend on the agent's actions and has uniformly bounded second moments.
- **N3 (343):** "many runs end with the two caregivers near opposite extremes" is not backed by any reported output.
  - A scratch check (Exp I with stances clipped to [0, 1.2], 2,000 runs; `scratchpad/repro2/clipI.py`) gave a split spread roughly uniformly: var(d) 0.39, 25% of runs with |d| > 0.8, 16% with |d| > 0.9.
  - Fix: report a bounded variant of Exp I and say "wanders roughly uniformly across the feasible range, so that about a quarter of runs end with one caregiver supplying nearly everything". Optionally add "with unbounded stances" or "drift apart" in the abstract (41).
- **N4 (66):** "nothing here recommends it" should be "them".
- **N5 (409, 411):** loss and competence disagree on the best fixed magnitude, and the paper reports only the loss view.
  - In the additive condition the loss-optimal fixed stance (0.0, 0.5) has competence 0.642, while the 0.8 bad cop has 0.775.
  - So "not too firm" holds only on loss, and the comparator for the wise rule's "highest competence" should be 0.775, not 0.642.
  - Fix: add one clause reporting this.
- **N6 (172):** "the two coincide when the gain is calibrated" needs "among linear rules / jointly Gaussian / unconstrained".
- **N7 (454):** the predictability claim is uncited (suggest Davis et al. 2017 or Glynn & Baram 2019). Rephrase the use of `hernandezleal2017` as a general survey citation.

**Existed before, missed in round 1**
- **Line 434:** "performs badly in every condition" → "has a higher loss than the best fixed stance in every condition".

**Partial or unresolved items from round 1 worth fixing**
- **F3-c:** store and quote the controls' switch rate.
- **M6-2:** drop or report the Exp F dynamic run.
- **M6-3:** update the code comments at mc_sim.py:320–324, and the docstring "(A-F)".
- **P7a:** cite Kieffer (1983) for uniqueness, hence symmetry.
- **P3:** "whose stance is unconstrained".
- **Rob-2 (164):** the feasible set transforms too.
- **Rob-3 (355):** label the saturation claim as an observation or conjecture.
- **P10b:** state the condition and sign of the shortfall.

**Outside integrity scope (for the coordinator)**
- The title in `main.tex` (31–32) is "Will the Real Cop Please Stand Up? A Formal Theory of the Middle Cop". The user had said they liked the subtitle "Notes Toward a Philosophy of the Middle Cop".
