# Stage 4.5 — Final integrity gate: data, proofs, failure modes, originality

Auditor: independent (did not write the paper). Date: 2026-12-20.
Scope: `paper/main.tex` (+ `numbers.tex`, `references.tex`), `pipeline/sim/{mc_sim,mc_abm,make_numbers,make_verif_fig}.py`, `pipeline/sim/results/*.json`, `README.md`, `requirements.txt`. Nothing in the paper, code or results was modified. All scratch work is in `/private/tmp/claude-501/s/758964896056/scratchpad/final45/`.

## Summary of verdicts

| Item | Verdict |
|---|---|
| Mode 3 — reproduction | **CLEAR**: all 22 result JSONs and `numbers.tex` are byte-identical when rebuilt from a fresh venv made by following the README |
| Phase C — every number | **No MISMATCH.** All 200 macros used are defined and match the JSON. Four comparison or description sentences need rewording (C1–C4 below) |
| Proofs (Props 1–10) | 1, 2, 3, 5, 7, 8, 9, 10 **CORRECT**. 4 and 6 **CORRECT_WITH_GAPS** (fixes below) |
| Mode 1 — implementation bugs | **CLEAR** (one wording inaccuracy about common random numbers, which changes no quoted number) |
| Mode 5 — bug reframed as insight | **CLEAR** (main conclusions survive the perturbations. One summary statistic depends on the sample; see M5) |
| Mode 6 — methods described vs run | **SUSPECTED (minor)**: ODD §7 describes a global analysis that is not the one reported; the crowding cells are not all paired as the text says |
| Mode 7 — frame-lock | **CLEAR** (with one advisory about sampling uncertainty in the global shares) |
| Phase D — originality | **No verbatim or near-verbatim overlap found** (52 of 97 paragraphs searched, including all 31 new or changed ones) |

---

## 1. Reproduction (Mode 3)

I copied the four scripts, `README.md` and `requirements.txt` into a fresh folder (`final45/repo/pipeline/sim`, `final45/repo/paper`) and followed the README exactly, changing only the paths:

```
python3.12 -m venv .venv && .venv/bin/pip install -r ../../requirements.txt   # resolved to the pinned versions
.venv/bin/python mc_sim.py          # 1 min 40 s
.venv/bin/python mc_abm.py          # 2 min 00 s
.venv/bin/python make_verif_fig.py  # "ok"
.venv/bin/python make_numbers.py ../../paper/numbers.tex   # "4324 macros written"
cp figures/verification.pdf figures/abm_*.pdf ../../paper/figures/ && tectonic main.tex   # builds, exit 0
```

- **Results:** all 22 JSON files (A–J, H2 and the 12 `abm_*` files) are byte-identical (`cmp`) to `pipeline/sim/results/`.
- **numbers.tex:** byte-identical. SHA-256 `b16c2c0b…62db3229` for both files.
- **Figures:** `verification.pdf`, `abm_fronts.pdf`, `abm_map.pdf` and `abm_multi.pdf` are identical to `paper/figures/` and `pipeline/sim/figures/` once the PDF CreationDate is stripped.
- **PDF build:** Tectonic builds `main.pdf` with no undefined references or citations, at the same byte size as the stored `main.pdf` (370,437 bytes). Every `\cite` key resolves to a `\bibitem`, and every `\bibitem` is cited.
- **README:** the instructions work as written. The runtimes it quotes (~1.5 min and ~2 min) are accurate.
- **Note for the authors, not a defect:** the Declarations say the code "is available at" `https://github.com/richienod0llar/middle-cop`. That is true only once the repository is public.

**Verdict: CLEAR.**

---

## 2. Phase C — every number

### 2.1 Macros
- `main.tex` uses 200 macros from `numbers.tex`. All are defined, and no capitalised command is undefined (the only flag, `\Delta`, is standard LaTeX).
- I traced every macro value back to the JSON: main-model paired differences and CIs, tuned settings, maps, variants, fine grid, re-tuned global analysis, crowd test, multi-agent runs, pattern, trust decomposition, and the analytic checks A–J.
- **No MISMATCH.**

### 2.2 Analytic and hard-coded values checked
- **Sibling example (§3):** m = 0.85(0,0.7) + 0.15(0.7,−0.1) = (0.105, 0.58). tr Σ_r = 0.1275(0.49 + 0.64) = 0.144. Good cop loss 0.963, bad cop loss 0.204. All match the text.
- **Prop. 7:** D₂ = (1 − 2/π) = 0.3634; Max (1960) values D₃ ≈ 0.1902, D₄ ≈ 0.1175; 2/π ≈ 64%. Lloyd gives 0.364, 0.191 and 0.118, within sampling error.
- **Prop. 6 thresholds** (τ²/σ² = 2): 4, 3, 2.5 and 2 for ρ = 0, .25, .5, 1. Matches `HTwoThr*`.
- **Prop. 9 reference value:** 24.24 = 2(1 + H₉₉₉₉) + E‖m − x₁‖², with m ~ U(−2,2)², so the last term is 8/3. Matches.
- **Prop. 10:** 2k²τ²t with k = τ = 0.3 and t = 1999 gives 32.4. The anchored value 2k²τ²/[1 − (1 − 0.02)²] = 0.41. Matches.
- **Prop. 8 settings:** β ∈ {.95, .99}, ρ ∈ {0, .5, .9}, c ∈ {.5, 2, 5}, a = 1, giving 18 settings. The optimal threshold is ≥ bound (b) in all 18 (with tolerance of one grid step). At ρ = 0 it equals the bound within the grid; at ρ = .9, c = 5 it is 0.53 against 0.125.
- **§5 Design and Appendix B vs code:**
  - Grids: 13×13 fixed over [0,1.5]²; rule grid 4×5×4×2 = 160; reduced grids 9×9 and 96.
  - Replications: 40 tuning and 200 evaluation replications of 600 periods.
  - Preset policies: bad cop (0, 0.8); corrected rule (1, 0.1, 0.2, effective); random switcher between (0.8,0) and (0,0.8).
  - Elder: base stances (0.9,0.1) and (0.55,0.55); stern (0.2,0.9) with probability 0.15; elder noise 0.1.
  - Reading and need: reading noise 0.15; need 0.4 + z and 0.3 + 0.9q.
  - Dynamics: growth 0.02·e^{−(C−c*)²/0.08}(1−q)f_s f_z − 0.004q, with f_s using 0.5; stress 0.85/0.15/0.3 with setback probability 0.05.
  - Trust: parameter sets (.03, 0, 0, .05, 0) and (.03, .03, .03, .05, 0); cold term e^{−s_f/0.1}.
  - Signed variant: strain 0.9/0.1, clipped at 0.9; stress term 0.1.
  - Initial values: z = .5, q = .2, trust .5, rule start (0.4,0.4), mean estimate (0,0.5), variance estimate 0.1. Multi-agent defaults (0.25,0.35) and (0.55,0.05), stances in [0,1.2]², friend starts at (0.3,0.3).
  - Run sizes: crowding 200×600, drift 400×3000. Fine grid 61×61 with step 0.025 and 20 tuning replications. Re-tuned global analysis: 11 parameters, 100 draws, 12 tuning and 60 evaluation replications, noise up to 0.6, over-support cost up to 2. Crowd test τ ∈ {0.15, 0.4}.
  - Contingent-trust formula and composite outcome (auc − 0.5·stress): both match.
  - **All match the code**, except ODD §7 (C4 below).

### 2.3 Comparison sentences
I checked every one against the values and 95% CIs. All of the following are correct:
- abstract;
- Findings 1–3 and 5–8, including that the composite outcome is ahead under every model, with all six CIs positive;
- "for the best rule, competence lower with moody than steady and with lopsided than balanced", where all four level CIs are separated;
- the map statements at penalties 0, 0.05 and 0.2;
- the global shares and median;
- that the six SRRCs quoted are the six largest in absolute value;
- the variant penalty forms, all significant;
- "nearly erased" (+0.002 [0.001, 0.002]);
- the voice sequence;
- the crowd test (monotone in both directions at both noise levels, including the unquoted n = 3 cells: 0.362 alone, 0.702 aware);
- multi-agent oscillation;
- drift shares;
- Prediction 3.

Items that need a fix:

- **C1 (Finding 4, "the rule wins up to a noise level of 0.30").** At τ = 0.30 the rule wins in two of three cells. In the cell with the main stern frequency (p = 0.15) it is a tie: +0.0004 [−0.0009, +0.0018]. Re-running that cell with full grids and 40 tuning replications gave −0.0025 [−0.0035, −0.0015]. *Fix:* "the rule wins in every cell up to noise 0.15 and in two of three at 0.30 (a tie at the main frequency of stern days); the fixed stance wins in every cell from 0.45". The abstract's "wins when readings are accurate" is unaffected.
- **C2 (Finding 1, "lowers stress by \MRespFullWMDiffStress").** This prints "lowers stress by −0.060", a double negative. *Fix:* "changes stress by −0.060" or "lowers stress by 0.060". Finding 2's parenthetical "(−0.118)" is fine.
- **C3 (§4 after Prop. 6, "…the threshold would fall to two or fewer whatever the noise; the agent-based test in Section 5 shows this").** The claim needs a condition, and the ABM does not show it as stated (see the Prop. 6 gap (ii) below). Using the stored crowd-test random numbers I reproduced the n = 1, 2, 3 cells exactly and added an n = 0 cell. Competence was 0.460 with no helper and 0.484 with two as-if-alone helpers, so two as-if-alone helpers still beat no helper; three did not (0.362). At τ = 0.4 the figures are 0.460, 0.516 and 0.406. *Fix:* "…and with a mean residual that is large relative to its variability (‖m‖² ≥ tr Σ_r/3), at most two such helpers beat no helper, whatever the noise; in the agent-based test two still did and three did not". Alternatively, drop "shows this".
- **C4 (ODD §7, "Global sensitivity: \GSN{} Latin-hypercube draws … reading noise [0.02,0.3] … over-support cost [0,1]").** This describes `exp_global`: 150 draws, with the tuned policies held fixed and not re-tuned. Its results are not reported anywhere. The main text and ODD §6 report the re-tuned analysis (100 draws, noise up to 0.6, over-support cost up to 2). A reader sees two different sets of ranges for "the" global analysis. *Fix:* delete that sentence or label it "an earlier analysis with the main tuned policies held fixed (results archived, not reported)".

---

## 3. Proofs (Appendix A vs Propositions 1–10)

- **Prop. 1 — CORRECT.** Strict convexity plus the projection theorem.
- **Prop. 2 — CORRECT.** The identity is exact, and ⟨r,v⟩ ≤ 0 with v ≠ 0 gives an increase of at least ‖v‖².
- **Prop. 3 — CORRECT.** The bias–variance decomposition holds; the trace identity uses Cov(θ−b) correctly.
- **Prop. 4 — CORRECT_WITH_GAPS.** These parts are correct:
  - the loss expression with bias;
  - the gradient, K* = Σ(Σ+T)⁻¹, and the loss tr[Σ(Σ+T)⁻¹T], which equals tr[(Σ⁻¹+T⁻¹)⁻¹];
  - the improvement tr[Σ(Σ+T)⁻¹Σ] ≥ 0;
  - K = I gives tr T;
  - the 1-D interval (0, 2k*);
  - Gaussian optimality.

  The gaps:
  - (i) **Estimated mean, "at most tr Cov(m̂)":** the extra loss is tr[(I−K)·E(m−m̂)(m−m̂)ᵀ·(I−K)ᵀ]. This equals the Cov(m̂) form only for an **unbiased** m̂; otherwise use the MSE matrix. It is ≤ tr Cov(m̂) only when I−K is a contraction. The proof's condition "0 ⪯ K ⪯ I" presumes a symmetric K, but K* = Σ(Σ+T)⁻¹ is not symmetric when Σ_r and T do not commute.

    *Numerical check:* over random 2-D Σ, T and Cov(m̂), the ratio tr[(I−K*)C(I−K*)ᵀ]/tr C reached 82. When C ∝ Σ+T (m̂ a mean of past readings) the maximum was 0.994, so the natural case is safe.

    *Fix:* "if the helper estimates m without bias and independently of the current reading, its loss rises by tr[(I−K)Cov(m̂)(I−K)ᵀ], which is at most tr Cov(m̂) in one dimension, when Σ_r and T commute, or when m̂ averages past readings".
  - (ii) **Bias:** the statement concerns a helper unaware of β (one who knew β would subtract it). "Lowers the optimal gain" is exact in 1-D. In general the minimiser is K_β = Σ(Σ+T+ββᵀ)⁻¹. *Fix:* add "(for a helper unaware of its bias; the optimal gain becomes Σ_r(Σ_r+T+ββᵀ)⁻¹)".
- **Prop. 5 — CORRECT.** The recursion, the stability conditions (spectral radius; 0 < Σk < 2), damped oscillation for 1 < κ < 2, the n = 1/2/3 cases, the variance q/[1−(1−κ)²] minimised at κ = 1, and turn-taking are all correct.
- **Prop. 6 — CORRECT_WITH_GAPS.** The statement and proof of (a)–(d) are correct:
  - the loss formula, including correlation;
  - k_c and its loss;
  - the threshold algebra, including the ρ-form, which is decreasing in ρ from 2 + τ²/σ² down to 2. So the abstract's "only when n < 2 + τ²/σ²" holds for every ρ ≥ 0;
  - the best-response first-order condition with symmetric solution k_c;
  - **simultaneous** best-response iteration with slope −(n−1)σ²/(σ²+τ²), which converges iff n < 2 + τ²/σ². I also checked asymmetric starting gains: the eigenvalues are −(n−1)a and a, so the condition is the same;
  - (d), where the derivative [nu − 2n(n−1)]/u³ is negative for τ²/σ² < 2n − 3.

  The gaps are in the accompanying text:
  - (i) **"helpers who *learn* it by replying to each other *in turns* over-correct beyond the same threshold"** (§4) is wrong for replies made in turns. The helpers share one strictly convex quadratic objective, so sequential (Gauss–Seidel) best replies are coordinate descent and converge for every n. *Numerical check:* τ²/σ² = 1 and n up to 10; sequential error ~1e−16, simultaneous replies diverge for n ≥ 4. Only simultaneous replies to the others' last gains diverge. *Fix:* replace "in turns" with "simultaneously, each replying to the others' last gains", and add "replying one at a time converges", which supports the take-turns remedy. Discussion §6.1 ("helpers who find it by replying to each other over-correct when there are many of them") should also say "simultaneously".
  - (ii) **Mean duplication** (see C3). Bias (n−1)m and the loss term (n−1)²‖m‖² are correct. But against the no-helper loss ‖m‖² + σ², two helpers always win, because V₂ < σ² for any τ > 0. Three fail once 3‖m‖² ≥ σ² − V₃. So "two or fewer whatever the noise" needs the condition on ‖m‖² given in C3.
- **Prop. 7 — CORRECT.** The quantiser equivalence holds. The two-level distortion formula is right: 1 − φ(c)²/[Φ(c)(1−Φ(c))], which equals 1 − 2/π at c = 0. The Kieffer (1983) argument is valid: the Gaussian is strictly log-concave, so the Lloyd fixed point is unique, and uniqueness plus symmetry forces threshold 0. A global optimum exists and is a Lloyd fixed point. Optional alternative: minimise the closed form in c directly.
- **Prop. 8 — CORRECT.**
  - (a): |V(+a) − V(−a)| ≤ c by imitation, which needs action-independent residuals (stated). Q(−a) − Q(+a) ≤ 4ar + βc, so a switch is strictly better only if 4ar > c(1−β). Ties go to not switching, so the "there is an optimal policy" wording is right.
  - (b): E[r_{t+s} | r] = ρˢr, and the gain over h periods is 4ar(1−ρʰ)/(1−ρ), strictly below 4a|r|/(1−ρ) for finite h. The strict "unless |r| > …" is justified. It is properly framed as a switch-and-hold property, and the Limitations section states that optimality evidence is numerical.
- **Prop. 9 — CORRECT.** Regret = ‖m−x₁‖² + tr Σ(1 + H_{T−1}), against a hindsight optimum of (T−1) tr Σ. The MMSE lower bound gives (1−ρ²)σ² for a stationary Gaussian AR(1).
- **Prop. 10 — CORRECT.** The e-recursion with coefficient (1 − 2k − λ), stability condition 0 < 2k + λ < 2 and mean λ(θ − a₁ − a₂)/(2k + λ) are right. The d-recursion is a random walk with variance 2k²τ²t, and the AR(1) stationary variance is 2k²τ²/[1 − (1−λ)²]. "Shortfall" is signed.

---

## 4. Failure modes

### Mode 1 — implementation bugs: **CLEAR**
I read `mc_abm.py` line by line.
- **Contingent trust term:** credit = clip(⟨x_t − x_{t−1}, r_t − r_{t−1}⟩ / (‖Δr‖² + 0.01), 0, 1), using the true residual with the elder's effective challenge. Fixed stances earn none. This matches the ODD.
- **Loss decomposition:** l_s_under + l_s_over + l_c_under + l_c_over sums exactly to the loss (using effective support, with voice).
- **Composite outcome:** `welfare = auc − 0.5·stress`, computed per replication and paired. It matches the text.
- **Fine grid:** 3,721 stances tuned on 20 replications (seed s). The rule is re-tuned on the coarse joint grid with the same seed and 40 replications, and evaluation uses a fresh seed. The tuned rule matches the main run in both trust models.
- **Re-tuned global analysis:** `preset(..., resp_form=form, **over)` correctly overrides all 11 parameters. Both families are re-tuned on reduced grids. The significance shares come from paired CIs.
- **Crowd test:** as-if-alone helpers use k = s²/(s² + τ²) on the full mean; aware helpers use k = s²/(n s² + τ²) on mean/n. The mean and variance estimates are shared (disclosed in the ODD). Random numbers are common across all cells. My independent re-implementation reproduces the stored values to 4 decimals.
- **Common random numbers (single helper):** correct. Every policy in a call indexes the same noise arrays by replication.
- **Minor findings:**
  - (a) **Multi-agent crowding** reuses `seed = SEED+2000` in every cell. But the generator is drawn from in a different order for 1, 2 and 3 adaptive agents (setback, then ε for the caregivers and/or ε for the friend), so the random streams diverge across n_adapt. Only cells with the same n_adapt share random numbers (checked: the setback streams differ). The quoted contrasts (alone vs aware within n = 3) are paired, so no reported number is affected. The §5 sentence "All crowding cells use the same random numbers" is inaccurate (see Mode 6).
  - (b) Rules start at (0.4, 0.4) and pay a change penalty at t = 0, while fixed stances start at their own stance. This slightly handicaps the rule, which is the conservative direction.
  - (c) `make_numbers.py` checks `met in ("trust","sw")` but the key is `"switch"`, so switching rates are formatted to 3 decimals. This is cosmetic and none are quoted.
  - (d) The non-re-tuned `exp_global` is still run and stored but not reported (see C4).

### Mode 3 — reproduction: **CLEAR** (section 1).

### Mode 5 — bug reframed as insight: **CLEAR**
I applied at least one perturbation to each main conclusion. Scripts are in `final45/perturb/`.

| Conclusion | Perturbation | Result |
|---|---|---|
| Main margin +0.019 (responsive, warm moody) | Three new tune and evaluation seeds | +0.0195, +0.0191, +0.0194 (all CIs > 0). The tuned fixed stance is unchanged |
| Contingent margin +0.015 | New seed | +0.0149 [0.014, 0.016] |
| Main margin | Horizon T = 1200 with the same tuned pair | +0.023 [0.023, 0.023] |
| Tipping point near penalty 0.05 | Penalty 0.07, full grids | +0.005 [0.004, 0.006]: still a narrow rule win, consistent with "near the tipping point" |
| Noise reversal | τ = 0.30, full grids | −0.0025 (tie or slight loss; see C1) |
| Crowd test (as-if-alone worse, aware better) | Re-implementation plus an n = 0 cell | Reproduced exactly; n = 2 alone still beats no helper (see C3) |
| Global shares (helpful form, paper: rule 44%, fixed 52%, median −0.003) | Three fresh LHS samples, same ranges | 52/42 (median +0.006), 48/45 (−0.000), 41/54 (−0.006) |
| Global shares (contingent, paper: 40/56) | Fresh LHS sample | 34/62 (median −0.018) |
| Global shares with τ ≤ 0.3 (old range) | Fresh sample | Rule 56%, fixed 43% (median +0.016) |

Interpretation: no main conclusion depends on a bug.
- The local results under the main settings are robust.
- The re-tuned global split for the helpful form is within sampling noise: the binomial 95% half-width is about ±10 points, and fresh samples flip the order. So "neither wins in general" is the right reading, but the 52-vs-44 ordering should not be read as a fixed-stance edge.
- With contingent trust the fixed stance leads robustly (56–62%).
- Widening the noise range to 0.6 is what moves the global split, which the paper reports.

### Mode 6 — methodology described vs run: **SUSPECTED (minor)**
Everything else in §5 Design and the ODD (Appendix B) matches the code (section 2.2). Two discrepancies:
1. **ODD §7 "Global sensitivity"** describes the 150-draw analysis with policies held fixed (noise ≤ 0.3, over-support ≤ 1). It is not the reported analysis (C4).
2. **§5 Multi-agent scenario, "All crowding cells use the same random numbers"**: true only within each number of adaptive agents (Mode 1, item (a)). *Fix:* "cells with the same number of adaptive agents use the same random numbers". Alternatively, draw all streams in advance, as the crowd test does.

Neither changes a reported number.

### Mode 7 — frame-lock: **CLEAR** (advisory)
The current framing is "neither family wins in general; the rule wins with accurate reading, cheap change or rewarded responsiveness, and a varying residual; the fixed stance wins with noisy reading or costly change". It is proportionate to the evidence:
- the map: 11 vs 9 cells, and 10 vs 10 with contingent trust;
- the noise map;
- the global analysis;
- the robust local win under the main settings, which is presented as modest;
- the composite outcome, which favours the rule under every model and is stated with its reason (lower stress).

The paper no longer overclaims in either direction. The falsification paragraph's "close to what happens across broad parameter ranges" is defensible given contingent trust (56–62% fixed).

**Advisory:** for the helpful form, report that the 44/52 split is within sampling error (for example a binomial CI, or a replicate sample). The abstract currently leads with "fixed stance significantly better in 52%", which some readers will take as a fixed-stance edge that a fresh sample does not reproduce.

---

## 5. Phase D — originality

**Method:** I used web searches with distinctive quoted phrases (exact-phrase queries).

**Coverage:**
- 52 of 97 text paragraphs (54%) were searched.
- This includes all 31 paragraphs that are new or changed since `main_v3_round1.tex`, identified by difflib similarity < 0.97: the abstract; contributions; complementarity/response-threshold; situationism; costs to others; falsification criterion; Prop. 6 statement and discussion; Prop. 8 discussion; role-drift discussion; Trust; Outcomes; multi-agent design; Findings 1, 2, 3, 4, 6 and 7; Discussion §6.1 (both paragraphs); consistency; ethics; culture; rivals; predictions; proposed studies; limitations; conclusion; data availability; ODD §6.
- Nearly all of these are also new relative to `main_v2_pre_revision.tex`, with similarity mostly ≤ 0.2.
- The other 21 paragraphs searched were unchanged ones: introduction ×4, background ×9, model ×2, results I ×4, Finding 5, Discussion §6.4.

**Results:**
- No search returned a source containing the quoted phrase or a near-verbatim paraphrase.
- The hits were topically related but textually different: complementarity research, good-cop/bad-cop pages, the Confucian role-ethics debate (which the paper correctly calls "debated"), response-threshold literature, and the Seychelles-warbler "partial compensation" study.

**Limitations:** search-engine coverage is incomplete (paywalled full texts are not indexed), and paraphrase-level overlap cannot be ruled out by exact-phrase search.

**Finding:** no verbatim or near-verbatim overlap found.

---

## 6. Required and recommended changes (priority order)

1. **Prop. 6 discussion:** replace "replying to each other in turns" with "simultaneously" (also in §6.1), and note that sequential replies converge.
2. **Mean-duplication sentence (§4)** and "the agent-based test … shows this": add the ‖m‖² condition and correct the ABM claim (C3).
3. **Prop. 4:** qualify the estimated-mean bound (unbiased m̂; contraction or commuting case) and the bias statement (helper unaware of β; K_β).
4. **Finding 4:** noise-map wording at τ = 0.30 (C1).
5. **ODD §7:** remove or relabel the non-re-tuned global analysis (C4). In §5, correct the common-random-numbers sentence for the multi-agent cells.
6. **Finding 1:** "lowers stress by −0.060" (C2).
7. **Advisory:** give the sampling uncertainty of the global shares.
