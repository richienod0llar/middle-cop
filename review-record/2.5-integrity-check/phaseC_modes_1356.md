# Phase C + Modes 1, 3, 5, 6: data-and-code integrity audit

**Paper:** `paper/main.tex` ("Will the Real Cop Please Stand Up? A Formal Theory of the Middle Cop")
**Code:** `pipeline/sim/mc_sim.py` (single seed `SEED = 20261220`, one shared `np.random.default_rng` stream, experiments run in order A→I)
**Auditor scratch:** `/private/tmp/claude-501/s/758964896056/scratchpad/repro/` (fresh copy and run), `/private/tmp/claude-501/s/758964896056/scratchpad/perturb/perturb.py` (+ `perturb_results.json`, `perturb.log`)
**Original code, results and paper were not modified.**

## Verdicts

| Mode | Verdict | One-line reason |
|---|---|---|
| 3: hallucinated results | **SUSPECTED (minor)** | The code reproduces every stored JSON byte for byte. But 4 numbers in the text (Exp C 0.525, Exp F 24.16, Exp I 35.1 and 0.42) do not appear in the output the code produces. They look like stale values from an earlier run, not invented ones: each is within sampling error of theory. |
| 1: implementation bugs | **SUSPECTED (minor)** | Experiments A–F, H and I implement their propositions correctly. The ABM has one small bug and one small bias (described below). Neither flips a sign, but the bug creates a spurious dependence of the fixed policies on the trust penalty, and the paper reports that dependence. |
| 5: bug reframed as insight | **SUSPECTED** (one of the four findings) | Polarisation, the crowd threshold and the naive middle cop's trust collapse survive perturbation. "A consistent bad cop does best on loss when trust matters" is an artefact of the arbitrary initial trust (0.5): the bad cop's trust can never change, so its challenge is permanently scaled to 0.384, which happens to be near-optimal. With initial trust 1.0 the finding reverses. |
| 6: methodology fabrication | **SUSPECTED (minor)** | No invented procedure. But period counts and some parameters are undisclosed. "Parameters set from theory" overstates how the wise middle cop was built. "Reproduces every number" is false (see Mode 3). One ODD detail is missing. |

---

## 1. Reproduction (Mode 3)

- `mc_sim.py` was copied to `/private/tmp/claude-501/s/758964896056/scratchpad/repro/` and run with `pipeline/sim/.venv/bin/python`. It finished with exit code 0.
- **All 9 result JSONs are byte-identical** to `pipeline/sim/results/*.json` (checked with `cmp`).
- **Figures:** all 7 PDFs in `paper/figures/` are identical to `pipeline/sim/figures/`. They differ from the fresh run only in 3–4 bytes, which is the embedded `/CreationDate`.
- **Runtime:** 44.6 s wall time for a full run (Apple M5 Pro). This supports the claim "under one minute on a laptop".
- **Text vs output:** 4 numbers stated in the text are not produced by this code with this seed (rows C-4, F-1, I-1 and I-4 below). The code file and the JSONs have the same timestamp (14:06) and the paper is later (14:19). The likeliest explanation is that these sentences were written from an earlier run before a code change that shifted the shared RNG stream, and were never updated. All four values are within sampling error of their theoretical values, so this is a stale-number problem, not fabrication. The paper's claim that the code "reproduces every number in this paper" is therefore false as written.

## 2. Phase C: every number

Legend: **MATCH**; **MISMATCH**; **NOT_TRACEABLE** (no output contains it, or it cannot be checked from the artefacts). "Sim" values come from the reproduced JSON. "Analytic" values I recomputed by hand or numerically.

### Abstract and Section 3 worked example

| # | Location | Paper | Source value | Status |
|---|---|---|---|---|
| Ab-1 | Abstract | ten propositions | Props 1–10 counted | MATCH |
| Ab-2 | Abstract | crowd threshold n < 2+τ²/σ² | algebra re-derived; Exp H crossings | MATCH |
| S-1 | §3 sibling | m ≈ (0.11, 0.58) | 0.85·(0,0.7)+0.15·(0.7,−0.1) = (0.105, 0.580) | MATCH |
| S-2 | §3 | tr Σ_r ≈ 0.14 | 0.15·0.85·(0.7²+0.8²) = 0.1441 | MATCH |
| S-3 | §3 | good cop (0.8,0) loss ≈ 0.96 | 0.1441 + 0.695² + 0.58² = 0.963 | MATCH |
| S-4 | §3 | bad cop (0,0.8) ≈ 0.20 | 0.1441 + 0.105² + 0.22² = 0.2035 | MATCH |
| S-5 | §3 | middle cop removes remaining 0.14 | 0.144 | MATCH |

### Section 4 (analytic experiments)

| # | Location | Paper | Source value | Status |
|---|---|---|---|---|
| G-1 | §4 intro | "200 replications of 2,000 periods per condition unless stated otherwise" | A, B, H, I: 200×2000 ✓. E: **1,500 periods**, 40 reps. C sweep: **600 periods** (100 burn-in), 60 reps. C fixes: **200 periods** (50 burn-in), 60 reps, medians. The reps are stated in App. B; the periods and burn-ins are never stated. | NOT_TRACEABLE for E and C (undisclosed; Mode 6) |
| A-1 | Exp A | γ from −1 to 2 | `linspace(-1,2,13)` | MATCH |
| A-2 | Exp A | best fixed matches 2[(1−γ)²σ²+σ_η²] within 0.03 at every γ | max abs dev 0.0245 (γ=−1) | MATCH |
| A-3 | Exp A | random switcher worse than best fixed by 0.84 at every γ | 0.831–0.843 (analytic 0.52+0.32 = 0.84) | MATCH |
| B-1 | Exp B | calibrated loss matches σ²τ²/(σ²+τ²) "to three decimals for every noise level" | τ/σ=1.5: 0.6947 vs 0.6923 (diff 0.0024; inside the 95% CI). Others agree to ≤0.001. | **MISMATCH** (overstated precision) |
| B-2 | Exp B | naive overtakes fixed at τ=σ | τ=σ: 0.9935 vs 1.0025; τ=1.25σ: 1.566 vs 0.999 (analytic equality at τ=σ) | MATCH |
| C-1 | Exp C | full correction, 2 agents ±1 forever | traj n2 = 1, −1, 1, −1… | MATCH |
| C-2 | Exp C | 3 agents 1, −2, 4, −8 | 1, −2, 4, −8, 16 | MATCH |
| C-3 | Exp C | theory 0.526 at κ=1.9 | 0.1/0.19 = 0.5263 | MATCH |
| C-4 | Exp C | simulated **0.525** at κ=1.9 | n=1: 0.5165, n=2: 0.5233, n=3: 0.5233, n=4: 0.5264; none is 0.525 (mean 0.522) | **MISMATCH** |
| C-5 | Exp C | sharing or turn-taking restores single-agent loss ≈0.10 for n=1–4 | medians 0.0974–0.1033 | MATCH |
| H-1 | Exp H | matches formula "to two or three decimals" | τ²≥1: ≤0.014 abs. τ²=0.25, n≥4: 5.494 vs 5.48, 9.765 vs 9.80, 30.53 vs 30.44 (relative <0.8%) | **MISMATCH** (minor; true in relative but not absolute terms) |
| H-2 | Exp H | crossings exactly at n=3, 4, 6 for τ²/σ²=1, 2, 4 | analytic loss = σ² at those n; sim 1.0034, 0.9945, 0.9986 vs baseline ≈1.00 | MATCH |
| D-1 | Prop 6 | D₂=(1−2/π)σ²≈0.363, D₃≈0.190, D₄≈0.117 | 0.36338; Max (1960): 0.19017, 0.11748 | MATCH |
| D-2 | §4 | two modes remove ≈64%, three remove 81% | 2/π = 63.7%; 1−0.19017 = 81.0% | MATCH |
| D-3 | §4 | 400,000 Gaussian draws | `standard_normal(400_000)` | MATCH |
| D-4 | §4 | Lloyd: 1.002, 0.364, 0.190, **0.118** | 1.00157, 0.36358, 0.19026, **0.117481** | **MISMATCH** (D₄ rounds to 0.117; trivial) |
| E-1 | Exp E | optimal threshold 0 without switching cost | u* = 0.0 for ρ = 0.5 and 0.9 | MATCH |
| E-2 | Exp E | ρ=0.5: u* = 0.1, 0.4, 0.9 for c = 0.5, 2, 5 | 0.1, 0.4, 0.9 | MATCH |
| E-3 | Exp E | always above the Prop 7 lower bound | ρ=0.5: 0.1>0.0625, 0.4>0.25, 0.9>0.625. ρ=0.9: 0.1>0.0125, 0.3>0.05, 0.5>0.125 | MATCH |
| F-1 | Exp F | **24.16** observed at T=10,000 | 24.344 (CI 22.82–25.87) | **MISMATCH** |
| F-2 | Exp F | 24.24 predicted | 8/3 + 2(1+H₉₉₉₉) = 24.242. This needs m~U(−2,2)², Σ_r=I and x₁=0, none of which the paper states. | MATCH (parameters undisclosed) |
| F-3 | Exp F | within simulation error at every horizon | predictions lie inside all 5 CIs | MATCH |
| I-1 | Exp I | split variance **35.1** at t=2,000 | **30.57** at t=1999 (sampling SE ≈ 3.2) | **MISMATCH** |
| I-2 | Exp I | 32.4 predicted | 2·0.3²·0.3²·1999 = 32.38 | MATCH |
| I-3 | Exp I | unmet need stays ≈0.019 | 0.0174–0.0196 (theory 0.0193) | MATCH |
| I-4 | Exp I | λ=0.02: split variance settles at **0.42** | 0.395 (t=100), 0.436 (500), 0.461 (1000), **0.371 (1999)**. 0.42 equals none of these; their mean is 0.416. | NOT_TRACEABLE |
| I-5 | Exp I | 0.41 predicted | 0.0162/(1−0.98²) = 0.409 | MATCH |

### Section 5 (ABM) and Table 2

| # | Location | Paper | Source value | Status |
|---|---|---|---|---|
| G-D1 | §5 design | needs s* = 0.4+z, c* = 0.3+0.9q; elder 0.9/0.1, stern 15% at 0.2/0.9; noise sd 0.15; penalty 0.05; balanced 0.55; 600 periods; 200 reps | identical in code (code also adds ±0.1 noise on stern days) | MATCH |
| T-1…T-40 | Table 2, all 40 cells | e.g. good 1.426/0.358 \| 1.425/0.358 … balanced wise 0.032/0.817 \| 0.087/0.818 | every cell equals the JSON value rounded to 3 decimals (checked all) | MATCH (40/40) |
| T-cap | Table 2 caption | CI half-widths < 0.025 (loss), < 0.005 (competence) | max 0.0229 (additive bad cop), 0.0041 (trust, wise middle cop) | MATCH |
| F1-a | Finding 1 | middle cop 0.136 vs best fixed 0.591, a cut of "more than three quarters" | 1 − 0.136/0.591 = 77% | MATCH (but see Mode 5: depends on arbitrary fixed magnitudes) |
| F1-b | Finding 1 | matched input 0.548 | 0.5483 | MATCH |
| F1-c | Finding 1 | random switcher worse than bad cop on both measures | 0.839 > 0.656; 0.689 < 0.777 | MATCH |
| F2-a | Finding 2 | bad cop 0.656 vs good cop 1.426 | 0.6559, 1.4260 | MATCH |
| F2-b | Finding 2 | "the bad cop is **by far the best fixed role**" | additive blend 0.591 < bad cop 0.656. Finding 1 itself calls 0.591 "the best fixed role". | **MISMATCH** (claim contradicts the table) |
| F3-a | Finding 3 | balanced elder + blend competence 0.808 > warm elder + best middle cop | 0.8083 vs 0.8052 (CIs do not overlap; difference 0.003) | MATCH |
| F3-b | Finding 3 | trust: 0.221 vs 0.420; balanced middle cop 0.087 vs 0.221 | 0.2208, 0.4199, 0.0872 | MATCH |
| F3-c | Finding 3 | "because there is less to fix and therefore fewer changes of stance" | switch rate is not stored for controls. My rerun: balanced wise 0.072 vs warm wise 0.323. | NOT_TRACEABLE in stored output (supported by audit rerun) |
| F4 | Finding 4 | naive trust 0.08, competence 0.390; wise trust 0.31, competence 0.598; bad cop loss 0.264 | 0.0803, 0.3898, 0.3103, 0.5976, 0.2638 | MATCH |
| F5-a | Finding 5 | penalty 0–0.2, band 0.1–0.8 | grids in code | MATCH |
| F5-b | Finding 5 | p=0: 0.805 vs bad cop 0.582 | 0.805, 0.582 | MATCH |
| F5-c | Finding 5 | p ≥ 0.1: bad cop matches or beats middle cops on both measures | p=0.1: loss 0.267 vs 0.358/0.471, competence 0.562 vs 0.375/0.476; p=0.2 likewise | MATCH |
| F5-d | Finding 5 | p=0.05, band 0.5 gives competence 0.741 | 0.741 | MATCH |
| F5-e | Finding 5 | band 0.8 stops switching | switch rate 0.000. The policy then stays at its initial stance (0.4,0.4), i.e. exactly the blend (competence 0.582). | MATCH |

### Appendix B (ODD) and Declarations

| # | Location | Paper | Source value | Status |
|---|---|---|---|---|
| O-1 | ODD process | Δq, z update, setback 0.05, trust update, sensing, initial state (0.5, 0.2, 0.5, (0.4,0.4)) | identical | MATCH |
| O-2 | ODD | stern days "0.2 and 0.9" | code adds N(0, 0.1²) noise on stern days too | MATCH in means; noise omitted (Mode 6, minor) |
| O-3 | ODD | wise middle cop: k = σ̂²/(σ̂²+0.15²), EW weight 0.05, u=0.1, floor 0.2, max(trust, 0.5) | identical. σ̂² update details are not described (see Mode 1). | MATCH |
| O-4 | ODD | 2×6×200 main runs; sensitivity 80 reps; band grid | identical | MATCH |
| O-5 | ODD | p=0: 0.805 (0.582); p=0.1: 0.476 (0.562); p=0.2: 0.414 (0.542) | identical | MATCH (but the bad cop's dependence on p is a bug artefact; see Mode 1) |
| O-6 | ODD | p=0.05, bands 0.1/0.3/0.5/0.8 give 0.600/0.681/0.741/0.582 | 0.600, 0.681, 0.741, 0.582 | MATCH |
| O-7 | ODD | 200 reps (60 for C sweeps and F, 40 for E) | matches for reps; periods for E and C undisclosed | MATCH (reps) |
| Dec-1 | Declarations | under one minute on a laptop | 44.6 s | MATCH |
| Dec-2 | Declarations | "reproduces every number in this paper" | C-4, F-1, I-1 and I-4 are not reproduced | **MISMATCH** |

**Totals:** about 100 numerical claims checked, counting the 40 table cells individually.
- **MISMATCH (8):** B-1, C-4, H-1, D-4, F-1, I-1, F2-b, Dec-2. Substantive among these: C-4, F-1 and I-1 (stale numbers) and F2-b (contradicts the table). The others are precision overstatements or rounding.
- **NOT_TRACEABLE (3):** I-4, F3-c, G-1.

Out of scope (literature numbers, for the citation check): "329 samples", "r = .23", "80% credibility interval" (Cheng et al. 2014).

---

## 3. Mode 1: implementation review

**Correct, matching the paper:**
- **Exp A:** b = m_b + γ(θ−μ) + η and analytic tr Cov(r) = 2[(1−γ)²σ²+σ_η²] are both correct. The middle cop's loss is set to 0 by construction, not simulated. The caption says this, so it is acceptable.
- **Exp B:** naive loss τ², shrink k* = σ²/(σ²+τ²), and fixed loss are all correct.
- **Exp C:** the update order is: record e_t = θ_t − Σx, then x += k·e_t, then θ += w. This gives e_{t+1} = (1−nk)e_t + w_t, exactly the recursion in Prop 5. The sequential (Gauss–Seidel) mode is correct for Prop 5(e). `min(m, 1e12)` only caps divergent runs (no float overflow at T=200) and is reported only as "unstable".
- **Exp D:** Lloyd–Max is correct.
- **Exp E:** a symmetric threshold rule; the switch cost and new stance apply in the same period. The "heuristic_threshold" field is the Prop 7 lower bound c(1−ρ)/(4a) with a=1. The process starts at r=0 rather than stationarity, which is negligible over 1,500 periods.
- **Exp F:** `x += (1/(t+1))(r_t − x)` is the running mean, i.e. OGD with step 1/(2t) on ‖r−x‖². Regret is against the in-sample mean. The prediction formula is verified.
- **Exp H:** independent private noise; k_s and k_c are correct.
- **Exp I:** x ← x + k(e+ε) − λ(x−a) with a = (0,0) matches Prop 9. The anchored shortfall is λθ/(2k+λ) = 0.032, and the anchored MSE of 0.0199 matches the theory value of 0.0189 + 0.001.
- **Seeds:** one generator, consumed sequentially. No seed is reused, so there is no bias. ABM policies are not paired by common random numbers, which costs some power but introduces no bias. Every number depends on experiment order, which is fragile but not wrong.

**Issues (ABM, `run_G`):**
1. **First-period "switch" for fixed policies (minor bug, consequential for reporting).** `x_prev` is initialised to (0.4, 0.4) for every policy. The good and bad cops therefore make an L1 jump of 0.8 at t=0. That jump is counted as a switch (hence switch_rate = 1/600 = 0.0017 for good and bad cops) and is charged a trust penalty of p·0.8·0.5. The bad cop supplies zero warmth, and trust growth is proportional to warmth, so the bad cop's trust is then **frozen forever at 0.5 − 0.4p**. Consequence: the bad cop's sensitivity results (competence 0.582 → 0.578 → 0.575 → 0.562 → 0.542 for p = 0 → 0.2) vary with p only because of this artefact, and the paper reports these values (App. B, Finding 5). Fix: initialise `x_prev` to each fixed policy's own stance. With that fix, the bad cop's trust-condition loss and competence are 0.260 / 0.583 at every p.
2. **Downward bias in the wise middle cop's variance estimate (minor).** `s2_hat` uses the already-updated `m_hat`, so (obs − m_new) = 0.95·(obs − m_old) and the squared deviation is shrunk by a factor of 0.9025. τ² is then also subtracted. The gain k is therefore slightly under-calibrated (too much shrinkage). This is not described in the ODD. Its effect is small: τ=0.05 and τ=0.30 perturbations leave the ranking unchanged.
3. **Fairness of controls.** `matched_input` matches the naive middle cop's total L1 input exactly, so it is a fair control. `random` has a mean stance (0.4, 0.4) equal to the blend, so random vs blend cleanly isolates variability without diagnosis. However, its switch magnitude (L1 jump 1.6 with probability 0.5, mean 0.8 per period) is larger than the middle cop's, so in the trust condition it is penalised more heavily than a magnitude-matched random control would be. This is acceptable in the additive condition and slightly favourable to the middle cop in the trust condition.
4. **Clipping.** The friend's stances are clipped to [0, 1.2] as documented. The naive middle cop clips negative residuals to 0, so it cannot "soften" a stern elder, unlike the unconstrained Prop 1. This is consistent with the ODD but worth noting.

No bug was found in any analytic experiment. The ABM issues do not change any reported sign except via the Mode 5 artefact below.

---

## 4. Mode 5: are the "interesting" findings artefacts?

Perturbations were run with `perturb.py`. Its `run_G2` is a parameterised copy of `run_G`, verified to reproduce `run_G` exactly at default arguments for all 7 policies × 2 conditions. Each cell has 100 replications. Results are in `perturb_results.json`.

### (a) Role polarisation (Exp I / Prop 9): **survives**
| Perturbation | var(d) at T | Theory |
|---|---|---|
| Different seed (7), k=0.3, τ=0.3 | 28.2 | 32.4 (within ≈1.3 SE) |
| Seed 8, k=0.1, τ=0.5 | 10.9 | 10.0 |
| Anchored λ=0.02, seed 10 | 0.391 | 0.409 |
| **Stances clipped to [0, 1.2]** | **0.38** | (unbounded theory 32.4) |

The finding is an exact property of the linear recursion, not a coding artefact. Caveat: "grows without bound" depends on unbounded stances. With realistic bounds the split spreads roughly uniformly over the feasible range (variance ≈ 1/3 for |d| ≤ 1). Some runs end at extremes, but many do not. The paper states the general saturation caveat in §4 ("How much depends…"), but not specifically for Prop 9.

### (b) Crowd threshold (Exp H / Prop 6): **survives**
With seed 11 and Gaussian, Laplace or uniform noise of equal variance, the loss equals ≈1.00 at n = 3 (τ²=1) and n = 4 (τ²=2) in all three distributions, and exceeds it above. The result depends only on second moments, as the proof says.

### (c) "When stance changes cost trust, a consistent bad cop does best on loss" (Finding 4; abstract): **SUSPECTED artefact**
| Perturbation (trust condition) | Bad cop loss | Naive loss | Wise loss | Bad cop best on loss? |
|---|---|---|---|---|
| Baseline (seed 1 / seed 2) | 0.263 / 0.265 | 0.352 / 0.353 | 0.420 / 0.421 | yes |
| Initial trust 0.3 | 0.293 | 0.350 | 0.422 | yes |
| Initial trust 0.8 | 0.249 | 0.357 | 0.415 | yes |
| **Initial trust 1.0** | **0.479** | **0.360** | **0.411** | **no, reverses** |
| **Penalty p = 0** (stance changes free) | 0.260 | 0.209 | **0.286** | still beats the wise middle cop |
| Observation noise τ = 0.30 | 0.263 | 0.373 | **0.369** | no (wise ≈ ties, better competence 0.668) |
| Trust gain η_s = 0.1 | 0.263 | 0.325 | 0.323 | yes |

**Decisive check:** an additive (no-trust) bad cop with challenge 0.384 = 0.8 × 0.48 gives loss 0.263 and competence 0.573. That is identical to the trust-condition bad cop (0.263 / 0.573). An additive bad cop at 0.5–0.6 gets 0.247–0.248, while the default 0.8 gets 0.648.

**Interpretation:** the trust-condition bad cop gains nothing from consistency, because zero warmth means its trust never moves. It is simply a bad cop whose 0.8 challenge is permanently attenuated to 0.38 by the arbitrary initial trust, and 0.38 happens to be a near-optimal magnitude next to this elder. The paper's mechanism ("the middle cop's signature move … is exactly what a trust-sensitive relationship punishes") does explain why the middle cops' loss rises with p. But the bad cop's winning number comes from a magnitude coincidence set by trust₀ = 0.5. The result also fails at p = 0 against the wise middle cop, which contradicts the "when stance changes cost trust" framing. **Recommendation:** report a magnitude-tuned fixed bad cop in both conditions, initialise trust and stance neutrally (or sweep trust₀), and reword Finding 4 and the abstract.

**Related framing issue (Finding 1):** "more than three quarters [cut] relative to the best fixed role (0.591)" compares against the best of three arbitrary fixed stances. A fixed bad cop at challenge 0.5 achieves 0.248 in the additive condition, so the middle cop's cut would be ≈45%. The ABM never computes the Prop 3 optimum x = m. The qualitative ordering survives; the "three quarters" magnitude does not.

### (d) Naive middle cop's trust collapse (Finding 4): **survives; mechanism largely supported**
- Seed 2: trust 0.079, essentially the same as seed 1 (0.078).
- Penalty decomposition over 100 runs: 59% of the cumulative trust penalty (0.80 of 1.36) is incurred in periods where the elder's mood changes. The rest comes from noise-driven jitter.
- **No noise at all** (τ = 0, elder noise 0): trust still collapses to 0.12, almost entirely from the stern-day switches. This supports the paper's mechanism.
- It is sensitive to the penalty scale: p = 0.01 gives trust 0.29, p = 0 gives 0.81 (already disclosed through the sensitivity analysis).
- A contributing cause the paper does not mention: the naive middle cop supplies almost no warmth on warm-elder days (residual support ≈ 0), so trust has little way to rebuild.

---

## 5. Mode 6: methods described vs methods run

1. **Periods.** §4 says "200 replications of 2,000 periods … unless stated otherwise". The code uses 1,500 periods for E, 600 periods with 100 burn-in for the C sweeps, and 200 periods with 50 burn-in (reporting medians and 90th percentiles) for the C fixes. None of these is stated. App. B lists only the replication counts.
2. **Undisclosed parameters**, despite App. B: "with the parameter values given in the text and figure captions":
   - Exp C: drift variance q = 0.1.
   - Exp F: m ~ U(−2, 2)², Σ_r = I, x₁ = 0. The "24.24 predicted" cannot be checked without these. There is also a second, dynamic-regret experiment (drift sd 0.02, noise 0.3, η = 0.3) that is run but never reported.
   - Exp I: k = 0.3, τ = 0.3, θ = 1, a = (0, 0), x₀ = (0.5, 0.5).
   - Exp E: a = 1, u-grid 0–2.5 in steps of 0.1, c ∈ {0, 0.5, 2, 5}.
   - Exp A: μ = (1, 1), m_b = (1.2, 0.2), σ_η = 0.5, and the fixed good/bad stances (0.8, 0)/(0, 0.8).
3. **"Parameters set from theory rather than tuned on outcomes" (§5, ODD).** The gain formula follows Prop 4. But the band u = 0.1, the warmth floor 0.2, the max(trust, 0.5) floor and the EW weight 0.05 are not derived from any proposition. Prop 7's bound c(1−ρ)/(4a) has no counterpart c, ρ or a in the ABM. Whether these values were tuned cannot be verified; "from theory" overstates it.
4. **"All fixed before outcomes were examined."** Not verifiable from the artefacts. There is no preregistration or version history.
5. **"Fixed random seeds" (plural).** There is one seed and one sequential stream, so all numbers depend on experiment order. This is not misreported, but it is loosely described.
6. **ODD omissions:**
   - stern-day elder stances also carry ±0.1 noise;
   - fixed policies start from (0.4, 0.4), so they pay a first-period trust penalty;
   - the σ̂² estimator subtracts τ² and uses the updated mean.
7. **Data availability: "reproduces every number in this paper".** False for C-4, F-1, I-1 and I-4 (Mode 3).
8. **Consistent with the code:** §5 Design, Table 2, the ODD process equations, the replication counts (200 / 80 / 60 / 40), the 600-period runs, the sensitivity grids and the runtime claim all match.

---

## 6. Recommended fixes (for the author; nothing was changed here)

1. Update the four stale numbers to the current output, or regenerate the text from the JSON: Exp C 0.525 → n-specific values (e.g. 0.523–0.526); Exp F 24.16 → 24.34; Exp I 35.1 → 30.6; Exp I 0.42 → state the time or the average used. Also round Lloyd D₄ to 0.117. Soften "three decimals" in Exp B and "two or three decimals" in Exp H.
2. Fix Finding 2's wording: the bad cop is the best *pure* role; the blend is the best of the three fixed stances.
3. ABM: initialise `x_prev` to each fixed policy's own stance. Add a magnitude-tuned fixed stance (ideally the Prop 3 optimum). Sweep or justify trust₀. Then re-assess and reword Finding 4 and the abstract's "a consistent bad cop does better".
4. State periods, burn-ins and the missing parameters for Experiments A, C, E, F and I. Replace "set from theory" with "set a priori (illustrative)" for u, the floors and the EW weight.
5. Optionally, store switch rates for the controls so that the causal sentence in Finding 3 is traceable.
