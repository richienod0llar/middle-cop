# Stage 3' Re-review B — roadmap items RR-28 to RR-49 (letter items 21–37, S1–S7)

**Re-reviewer:** independent verification reviewer B (Claude model; did not write the paper or the round-1 reviews; same model family as the round-1 panel, so correlated-error caveats in the decision package apply here too).
**Scope:** RR-28 … RR-49, plus the optional parts S1–S7 (S3 = RR-1 optional alternative, S4 = RR-14 optional row, S5 = RR-19 optional cost term are covered only as optional parts; their required parents RR-1/RR-14/RR-19 belong to re-reviewer A).
**Method:** three strictly ordered phases. Phase 1 was written from `editorial_decision_package.md`, `author_letter.md` (Appendix B) and the five round-1 reports only, before opening `paper/main.tex` or `response_to_reviewers.md`. Phase 2A used the revised and original manuscripts, code and results, without the response letter. Phase 2B opened the response letter last.

---

## PHASE 1 — Resolution criteria (written before opening the revised manuscript or the response letter)

Each item lists what a re-reviewer must be able to check to call it RESOLVED. "PARTIAL" = some but not all checks met; "DISAGREEMENT-JUSTIFIED" = the author declines a check with a reasoned argument that a reviewer could accept.

**RR-28 (letter 21, Prop 8 / band of inaction; R1-W1).**
(a) §7/Limitations no longer calls Prop 8(b) a "necessary condition" for *optimal* switching, unless a proof that the optimal policy is a hysteresis band with u* ≥ c(1−ρ)/(4a) is given. (b) Part (b) is stated as a property of switch-and-hold deviations, and value-iteration (or DP) evidence that it bounds the optimal threshold is reported (table/figure of u* vs the bound for several c, ρ). (c) An explicit caveat that (a) is informative only for small β (or (a) removed/replaced). (d) Tie case fixed ("<" or "there exists an optimal policy"). (e) Text explains what Experiment E checks relative to (a) and (b) (average-cost symmetric thresholds, not discounted/switch-and-hold).

**RR-29 (letter 22, role polarisation; DA-9, R2-W6, EIC-W6).**
(a) "Ever harsher/ever softer" and "polarisation" removed or replaced by "role drift"/"non-identified division of labour" in abstract, §4.8, §6.1, Prediction 4 — or a genuine polarising mechanism is modelled. (b) Bounded stationary distribution reported (DA found ≈ uniform). (c) Bateson schismogenesis, Jacobson & Christensen IBCT polarisation, response-threshold differentiation cited. (d) Discriminating signature stated (Var d_t linear in t, random direction, uncorrelated with conflict vs accelerating directional escalation tracking conflict). (e) Prediction 4 restated accordingly.

**RR-30 (letter 23, multi-agent ABM; EIC-W1, DA-11(a), R1-W11).**
(a) ABM with ≥2 *adaptive* caregivers plus the friend, with bounded stances, trust and a developing target, is described (ODD) and reported. (b) Results on whether the crowd threshold survives (e.g., loss vs number of adaptive compensators, aware vs as-if-alone) and whether polarisation/drift survives (split variance over time under bounds, saturation, trust). (c) Analytic Experiments A–I compressed into one verification table (formula vs simulated, max deviation) plus ≤1 figure, labelled as code verification. (d) The §7 sentence that crowding/polarisation are tested "only in the analytic experiments" is updated. Optional S6: population/network model; verification variant with estimated parameters or non-Gaussian residuals.

**RR-31 (letter 24, outcomes; EIC-W11, R1-W4(ii), DA-16, R1-W7).**
(a) A primary outcome declared in §5.1 before results. (b) Paragraph explaining that loss is endogenous (need c* depends on q) and not a welfare measure by itself. (c) A non-goalpost-moving measure reported: loss against a common reference need path, or pre-fixed composite. (d) Non-saturating competence outcome reported (time to q = 0.6 or area under q_t). (e) Loss presented partly as a manipulation check.

**RR-32 (letter 25, trust and warmth — CRITICAL; DA-2, R2-W1, EIC-W3, R1-W12).**
(a) Variant: trust rises with need-contingent responsiveness. (b) Variant: trust falls with coldness/unmet support need and/or only warmth-reducing or unexplained changes are penalised. (c) Variant: stress impairs competence growth or support has a direct developmental effect. (d) R1's functional-form variants (quadratic, threshold, reversal-only, decay). (e) 2-D winner map over predictability penalty × responsiveness gain, showing which policy (family) wins in each region. (f) Tables 2–3 rerun under the revised spec(s). (g) Abstract, §6.1, §8 wording matches what the variants show (no unconditional "mostly firm"/"hold one role" advice unless supported across variants). Checkable in code: each variant implemented as described, results JSON contains them, numbers in text match.

**RR-33 (letter 26, sensitivity; EIC-W3, DA-2, DA-15, R1-W6).**
(a) Phase diagram of winner over p × observation noise × stern-day probability; tipping p* presented as the result. (b) Global SA (LHS + Sobol or PRCC) over all ABM parameters, with indices reported. (c) Observation-noise sweep, e.g. 0.15–0.6. (d) ABM band justified relative to noise (e.g., ≥2 SD) or derived. (e) Disclosure of whether p = 0.05 was fixed before trust results were seen.

**RR-34 (letter 27, fair benchmark; EIC-W2, DA-4, R1-W4(i)(iii), R3-W2, EIC-W13).**
(a) Rule family (gain scaling, band, warmth floor, trust divisor, initial m̂) tuned with the same search budget as the fixed stance, selected on one set of replications and evaluated on fresh replications — or an approximate optimal adaptive policy (DP). In code: comparable number of candidate evaluations × reps × periods, same run length for search and evaluation, independent evaluation seeds, common random numbers across policies. (b) Search horizon = evaluation horizon (600), or near-ties reported. (c) Loss–competence Pareto fronts for both families. (d) A-priori vs a-priori comparison (bad cop vs rule) in §5.2. (e) Boundary optimum (c_f = 1.2) addressed (range widened or commented); tuned settings not at grid edges. (f) Wording ("these parameter choices"/"implemented heuristics") matches results; statements of which family wins match the results files.

**RR-35 (letter 28; R3-W13).** "Wise" no longer names the parameterised rule anywhere in text, tables, figures, macros visible to reader.

**RR-36 (letter 29; EIC-W14, DA-14).** (a) CRN across policies (verifiable in code). (b) Paired differences with CIs for main rule-vs-fixed contrasts. (c) CIs in Table 3 (sensitivity). (d) Non-significant contrasts (e.g., 0.220 vs 0.249; 0.259 vs 0.249) no longer stated as differences.

**RR-37 (letter 30, Finding 1; R1-W7, DA-15, DA-16).** (a) Statement that naive and corrected rules do not differ in the additive condition, so Prop 4's correction is not tested there. (b) Finding 1 leads with competence or stress, not loss. (c) Decomposition of the rule's trust-condition loss into support overshoot (warmth floor) and challenge components reported.

**RR-38 (letter 30, Finding 2; R1-W4(ii), R1-W5).** (a) Mechanism sentence corrected (need rises to meet bad cop's challenge; growth term symmetric), backed by a reported trace (C − c* over time). (b) Best fixed stance reported for ≥2 elder profiles (warm, balanced, stern), shown to track the mean residual.

**RR-39 (letter 30, Finding 3; EIC-W12, R1-W12, EIC-W2).** (a) Trust-loss decomposition: noise jitter vs stern-day transitions (noise-free reading, or penalty only on stern-day transitions), shares reported. (b) "On both measures" qualified/removed; competence ranking's dependence on trust form and band stated.

**RR-40 (letter 31, Finding 5; R1-W3, DA-3, EIC-W9).** (a) Friend's fixed stance optimised next to the balanced elder with the same procedure; reported in Table 2. (b) 2×2 elder mean (lopsided/balanced) × variability (moody/steady) reported, with the driving factor identified. (c) ODD flags that the balanced elder has no stern days. (d) Finding 5 and the Simons & Conger link rewritten to match.

**RR-41 (letter 32, conclusion; EIC-W4, R3-W1, DA-18, DA-2).** (a) §8 no longer identifies the middle cop with "the judgement"/"real cop is the judgement". (b) Trust result stated as a limit of the rule. (c) Any judgement-above-rule claim labelled explicitly normative/meta-level. (d) §6.1 cost clause aligned with the definition (or band added to definition). (e) Fragile-relationship advice removed or supported by RR-32 results.

**RR-42 (letter 33, §6.2; R3-W5, R2-W5, EIC-W10, R3-W15).** Six elements: (1) model's trust penalty is rule-blind; naive trust (0.08) < random (0.23) noted (or updated equivalents); (2) situationism reply presented as conceptual, not a model result; (3) reframed as reasons-responsiveness + anchored disposition, Prop 10 and trust result as partial concession to Kupperman; (4) agent-side (Sheldon, Donahue) vs perceiver-side (Cialdini, Davis) evidence separated; (5) "variable only across situations with different meanings" qualified for noise; (6) rule-governed switching turned into explicit testable hypothesis linked to transparency. No sentence attributes the rule-less-switching claim to the model.

**RR-43 (letter 34a; R2-W14).** §6.4 family advice marked conditional on predictions being confirmed.

**RR-44 (letter 34b; R2-W13, R3-W12).** Culture moderation labelled hypothesis; Confucian claim hedged ("on one influential reading"); role-ethics debate acknowledged; a concrete measurable moderator named.

**RR-45 (S1, optional; R3-W10).** If taken: Regan's adaptability / Bacharach team reasoning linked to Prop 6; Murphy's compliance condition to §6.5; Lipsey & Lancaster/non-ideal theory to "second-best". Not taking it is acceptable.

**RR-46 (letter 35; R2-W8, DA-12, DA alt #3).** (a) Stress buffering, target-driven compensation, child evocative effects added as rivals, each matched to a discriminating study/test. (b) Cross-axis signature stated (firmer next to warm caregiver; tracks residual not harshness). (c) Quantitative preregisterable forms (Prediction 4: Var d_t linear in t, uncorrelated with outcomes; Prediction 3: lag-1 negative autocorrelation vanishing under turn-taking). (d) Outcome-based design (triadic task, confederate co-actor, policy × transparency, target outcomes) or justified vignette. Optional S7: joystick moment-to-moment measurement.

**RR-47 (S2, optional; DA alts).** If taken: communication between co-actors, contrast effects, selection in Martin et al., rupture-and-repair discussed.

**RR-48 (letter 36; EIC-W5, R1-W10, DA-11(c)).** (a) DOI resolving to a public archive containing code, ABM, sensitivity scripts, README, seeds, pinned environment (`requirements.txt` with versions). (b) Pre-revision rule and its results archived. (c) DOI cited in Declarations. (d) Running the archive reproduces `numbers.tex`. A DOI cannot be minted by a reviewer; if not yet deposited, the item is at best PARTIAL (local archive prepared, with honest statement).

**RR-49 (letter 37; EIC-W5, DA-11(b), DA-3).** (a) Every ODD 2020 element present (Purpose & patterns; entities, state variables, scales; process overview & scheduling; design concepts: basic principles, emergence, adaptation, objectives, learning, prediction, sensing, interaction, stochasticity, collectives, observation; initialisation; input data; submodels), "none" where not applicable. (b) ≥1 independent empirical pattern (e.g., Martin et al. 2010 interaction; Berkien et al. 2012 effect size), not the paper's own proposition or built-in controls. (c) Balanced elder's lack of stern days documented as a design choice. (d) ODD matches revised code (multi-agent extension, variants).

**S3 (RR-1 optional alternative), S4 (RR-14 optional row), S5 (RR-19 optional cost term), S6 (RR-30 optional), S7 (RR-46 optional).** Optional: record whether taken; if taken, check the stated acceptance check; not taking any is acceptable.

---
## PHASE 2A — Evidence and verdicts (revised manuscript, original, code, results; response letter not yet opened)

Line numbers refer to `paper/main.tex` (revised, 557 lines) unless marked "orig" (`pipeline/stage4/main_v2_pre_revision.tex`). Macros were resolved against `paper/numbers.tex` with a scratch expander (`/private/tmp/claude-501/s/758964896056/scratchpad/rr2/main_exp.tex`).

### 2A.0 Reproduction

- Copied `mc_abm.py`, `mc_sim.py`, `make_numbers.py` and `results/` to `/private/tmp/claude-501/s/758964896056/scratchpad/rr2/sim/` and ran with the project venv.
- `mc_abm.py`: 51 s. **All eight `abm_*.json` files are byte-identical** to the stored `pipeline/sim/results/abm_*.json`.
- `mc_sim.py`: 97 s. All analytic result files byte-identical.
- `make_numbers.py` on the regenerated results: **`numbers.tex` identical to `paper/numbers.tex`** (2,496 macros; 169 used in `main.tex`).
- Spot-checked every ABM number quoted in §5 Findings 1–9, Tables 5–6, Fig. 2 description, the global SA paragraph and App. B against the JSON: all match (e.g., +0.019 [0.019, 0.020]; map 11/20 cells; −0.021/+0.021 at p = 0.05; 57 % / SRRC +0.46, −0.38, −0.35; trust 0.22/0.22/0.76; 0.79 vs 0.24 oscillation; shares 20 %/22 % and 8 %/51 %; pattern 0.420/0.086). Prop 8 value-iteration numbers (`J_band_dp.json`) match §4 (18/18; 0.525 ≈ 0.53 vs 0.125).

### 2A.1 Fair-benchmark audit (RR-34) — in code (`mc_abm.py`)

| Check | Finding | Location |
|---|---|---|
| Comparable budgets | 169 fixed stances (13×13 over [0,1.5]²) vs 160 rule configurations (4 gain × 5 band × 4 floor × 2 aim). Maps: 81 vs 96. | `FIX_GRID`, `RULE_GRID` l. 211–217 |
| Same run length | Tuning and evaluation both use `P["T"]` = 600. | `tune` l. 242–255; `evaluate` l. 258 |
| Same tuning reps / CRN in tuning | Both families tuned in one `simulate` call on the same 40 replications of one noise draw. | `tune` l. 248–249 |
| Fresh evaluation | Evaluation seed = tuning seed + 10,000, 200 replications; no seed collisions found with other experiments' tuning seeds. | `run_condition` l. 289 |
| CRN in evaluation | All policies indexed by the same replication noise (`U["rep"]`), so paired differences are valid. | `make_noise`, `units_from` |
| Selection criterion | Both families selected on the primary outcome (competence AUC). | `tune(criterion="auc")` |
| Tuned settings at grid edges | Fixed optima all interior (max c_f = 1.0 of 1.5). Rule: band 0 and floor 0 are natural lower bounds (benign). **Floor = 0.9 sits on the artificial upper edge in 4/20 main-design cells** (challenge-only growth, warm/moody and balanced elders under one-sided and responsive trust). My extended-grid probe (floor to 1.5, band to 0.8; 336 configs) moves those optima to floor 1.2 and raises the rule's competence edge slightly (+0.011 → +0.014) while doubling its loss; the main-model optimum is unchanged. | `abm_main.json` `_tuned`; probe `floor` |
| Initial m̂ / trust divisor | Not tuned (trust divisor replaced by a binary "effective aim" with floor 0.5 on trust); acceptable simplification, not disclosed in ODD (divisor floor). | l. 129–135 |
| Multi-agent scenario | **No CRN across cells** (each cell its own seed); comparisons there are unpaired. | `exp_multi` l. 511–516 |

Conclusion: the fair-benchmark claim holds for the single-helper scenario. Statements of which family wins in the text match `abm_main.json`, `abm_maps.json`, `abm_variants.json` (verified cell by cell), with the exceptions listed under NEW issues N1 and N3.

### 2A.2 Probes of modelling choices (scratch: `/private/tmp/claude-501/s/758964896056/scratchpad/rr2/sim/probes.py`, `probe_abm.py`, `probe_gsa.py`; logs `probe_*.log`, JSON in `results_probe/`)

All probes re-tune both families with the paper's own procedure (`run_condition`: 40×600 tuning, 200 fresh evaluation reps, CRN) unless stated; values are paired competence differences, best rule − best fixed, warm/moody elder, main model.

| Probe | Result | Does the main conclusion survive? |
|---|---|---|
| **Responsiveness definition.** Main model credits trust for any reduction of the day's gap relative to "no friend" (`resp = (gap_wo−gap)/(gap_wo+0.05)`, l. 185), so a helpful *fixed* stance also earns it (tuned fixed ends at trust 0.98 vs rule 0.63). I tried (i) credit only on high-need (stern) days, DA-2's literal proposal, and (ii) credit only for the improvement produced by *changing* stance (pure contingency; fixed stances earn 0). | Level (paper): η_r 0.03/0.06/0.12 → +0.019/+0.050/+0.055. High-need days only: **−0.018**/−0.008/+0.004. Change-contingent only: +0.001/+0.020/+0.048. With η_c = 0: stern −0.016, change +0.004. | **Only conditionally.** The sign at the main setting η_r = 0.03 depends on how "responsiveness" is defined; it flips under DA-2's own form. Consistent with the paper's "trust balance" framing (Finding 4), but the "main model" is a favourable point and its responsiveness term is helpfulness, not need-contingency. |
| **Over-support (smothering) cost** `over` (paper: 0.5; variants 0 and 1). | over 0/0.5/1/2/4 → +0.036/+0.020/+0.013/**−0.004/−0.053**. Next to the balanced/moody elder: over 2 → +0.107, over 4 → +0.136. | Within the paper's range [0, 1] yes; reverses next to the warm elder for over ≥ 2 (outside the SA range, unanchored either way). |
| **Warmth-floor / band range** extended (floor to 1.5, band to 0.8). | Main model unchanged (+0.0196; optimum floor 0, band 0). Earlier model: floor moves to the new edge 1.2, competence edge +0.014, loss +1.41. | Yes. |
| **Reading-noise sweep** to 0.6 (RR-33 asked for 0.15–0.6; paper's map stops at 0.3). | τ 0.15/0.3/0.45/0.6 → +0.019/**−0.003/−0.017/−0.030** (all CIs exclude 0). | **No beyond τ ≈ 0.3**: the fixed stance wins at twice the baseline noise and above. The paper's "shrinks with noise … to +0.000" stops exactly at the sign change. |
| **Fixed-grid resolution**: 61×61 fixed grid (3,721 stances, 23× the rule budget). | +0.019 → **+0.011** [0.011, 0.012]; one-sided/full still −0.021. | Yes, but ~40 % of the headline margin is grid resolution of the fixed family. |
| **Tuning-seed stability** (4 seeds). | +0.019 to +0.020, same optima. | Yes. |
| **Re-tuned global SA** (60 LHS draws over the paper's 11 ranges; both families re-tuned per draw with reduced grids, 12 tuning / 60 evaluation reps). | Rule wins in 67 % of draws (held-fixed policies on the same draws: 62 %); **median +0.015, mean +0.0003**. | The rule wins in most of the box, but the expected advantage over the box is ≈ 0 because the losses are large where they occur. |

**Overall:** the revised, *qualified* conclusion — the winner depends on whether trust rewards responsiveness more than it punishes change, and the rule's advantage is modest — survives my probes. The *headline* form ("under the main model the best rule beats the best fixed stance"; "reverses the earlier version's headline", l. 442) is not robust: it reverses under DA-2's need-contingent responsiveness at the same η_r, under reading noise ≥ 0.3, and under a smothering cost ≥ 2, and the main setting η_r = 0.03 sits next to the tipping point (map: −0.003 at η_r = 0.015, p = 0.05) — the mirror image of the round-1 complaint that p = 0.05 sat at the tipping point.

### 2A.3 Item verdicts

**RR-28 Band of inaction — RESOLVED.** Prop 8 (l. 270–276): (a) reads "there is an optimal policy that does not switch when |r_t| < c(1−β)/(4a)" (tie fixed); "Part (a) … is weak when the future is weighted heavily" (β caveat); "part (b) is a property of switch-and-hold strategies only"; value iteration over 18 settings (β ∈ {0.95, 0.99}, ρ ∈ {0, 0.5, 0.9}, c ∈ {0.5, 2, 5}) shows the optimal threshold ≥ bound (b) in 18/18 (Table 4; `mc_sim.py` `exp_J`; `J_band_dp.json` verified). §7 (l. 482) now says "(b) concerns switch-and-hold strategies; our evidence that it bounds the optimal threshold is numerical" (orig l. 474 "necessary conditions" removed). Proof App. A updated. Minor: "the simulation of Experiment E" (l. 276) refers to a label that no longer exists anywhere else in the revised paper.

**RR-29 Role polarisation — PARTIALLY RESOLVED (minor residual).** Done: renamed "Role drift" (Prop 10, l. 288–292); "nothing pushes the caregivers toward the extremes"; bounded long-run split reported (Finding 7: 20 % of shares beyond 90 % vs 20 % under uniformity; JSON confirms histogram ≈ flat); Bateson schismogenesis cited and the signature stated (√t growth, random direction, unrelated to conflict vs accelerating, conflict-tracking escalation); Prediction 4 restated (l. 471); abstract says "roles drift apart". Missing: the IBCT polarisation process (Jacobson & Christensen) is not cited; the response-threshold models are cited in §2.3 (l. 82) but the requested contrast (noise-driven drift vs threshold reinforcement) is not stated; §6.2 still speaks of "the polarisation result" (l. 448).

**RR-30 Multi-agent simulation — PARTIALLY RESOLVED.** Done: a parent and elder sibling as bounded incremental correctors with optional defaults, plus the friend with trust and a developing target (§5 Design l. 344; `simulate_multi`); analytic experiments compressed to Table 4 + Fig. 1 labelled "code verification" (l. 294–320); the orig §7 sentence "tested only in the analytic experiments" removed. Residual: (i) what survives is Prop 5's over-correction (k = 1, n = 3: oscillation 0.79, loss 2.985; aware 0.24, 0.018), not Prop 6's noise-driven crowd threshold, which is never tested in the ABM although Finding 7's heading says "crowding … survive"; (ii) "awareness, not the number of helpers, is what matters" is inferred from 0.737 (only the friend adapts, caregivers fixed) vs 0.753 (three aware adapters) — a comparison that changes who adapts, not just awareness; (iii) no CRN across multi-agent cells; (iv) when only the caregivers adapt (n_adapt = 2) the friend is frozen at (0.3, 0.3) with trust frozen at 0.5 — undocumented; the multi-agent friend's "responsive trust" uses a different responsiveness formula (l. 490 of code) from the single-helper model, contrary to ODD step 3's "the same". Optional S6 not taken.

**RR-31 Outcomes — PARTIALLY RESOLVED (minor residual).** Done: primary outcome declared before results (competence AUC, l. 342); endogeneity of need stated (l. 334); non-saturating competence outcome = AUC (time-to-0.6 is computed in code but not reported). Missing: no loss against a common reference need path or pre-fixed composite; loss is not explicitly presented as a manipulation check; "mean stress, which does not move with the need" (l. 342) is inaccurate — stress accrues from unmet support and overshooting challenge measured against the same policy-dependent need (code l. 165).

**RR-32 Trust and warmth (CRITICAL) — PARTIALLY RESOLVED (residual MAJOR, no longer CRITICAL).** Done: (a) responsiveness term η_r; (b) coldness term η_c and an "unexplained changes only" penalty; (c) stress slows growth, unmet support slows growth, over-support slows growth (`dev="full"`); (d) quadratic, threshold, reversal-only and decay variants (Finding 5); (e) 2-D map penalty × responsiveness with both families re-tuned per cell (Fig. 2, verified); (f) Tables rerun (Tables 5–6); (g) "mostly firm" and fragile-relationship advice gone; abstract scoped to "Under the main model … It reverses when changes of stance cost more trust than responsiveness earns." The round-1 CRITICAL concern — that a one-sided trust model drove the headline — is substantively answered: the paper now shows the winner is set by the trust balance. Residual: the "responsiveness" term rewards daily helpfulness, which fixed stances also earn, rather than need-contingent responsiveness (DA-2's proposal); under DA-2's form the sign flips at the main η_r (probe above). The main setting η_r = 0.03 is unanchored and adjacent to the tipping point. See N1, N2.

**RR-33 Sensitivity — PARTIALLY RESOLVED.** Done: penalty × responsiveness map and noise × stern-frequency map (2-D, not the requested 3-D p × noise × stern); tipping region shown (Finding 4); global SA over 11 parameters with SRRCs (R² = 0.57); band discussed (tuned band 0, gain 0.5 smooths noise; preset 0.1 < noise SD) (l. 409); timing of p = 0.05 disclosed (l. 409). Residual: noise sweep stops at 0.3 (requested to ~0.6) — my probe shows the fixed stance wins at τ = 0.3–0.6; global SA holds the main-model tuned policies fixed (so it measures robustness of two fixed policies, not of the family comparison) and uses SRRC rather than Sobol/PRCC; the over-support SA range [0, 1] stops before the reversal at ~2.

**RR-34 Fair benchmark — RESOLVED.** See 2A.1. Also: search horizon = evaluation horizon (600); loss–competence clouds for both families (Fig. 4, Finding 9); a-priori vs a-priori comparison in Finding 1 (corrected − bad cop: +0.022 main, −0.028 earlier model); feasible range widened to 1.5 with interior fixed optima; wording ("best rule", "tuned", "under the main model"). Minor residuals: the floor edge in challenge-only cells (benign); the headline margin is sensitive to fixed-grid resolution (+0.011 on a 61×61 grid); Finding 2's "joint product" sentence (N3).

**RR-35 Rename "wise" — RESOLVED.** No occurrence of "wise" in the revised text, tables or figure scripts; "corrected rule (preset)" and "best rule (tuned)".

**RR-36 Statistics — RESOLVED.** CRN verified in code; paired differences with 95 % CIs in Tables 5–6, Fig. 2 (stars) and the text; the old near-ties (0.220 vs 0.249; 0.259 vs 0.249) are gone with the old table. Minor: Table 6 gives CIs for competence only; variant CIs are in the JSON but not the text; multi-agent comparisons are unpaired (see RR-30).

**RR-37 Finding 1 — PARTIALLY RESOLVED (minor).** (a) "Without trust dynamics the plain, corrected and tuned rules perform similarly (0.683, 0.670 and 0.687)" (l. 397) ✓ (though the stated reason, "the loss being matched is … close to the quantity being optimised", is odd when the outcome is competence). (b) Finding 1 leads with competence and stress ✓. (c) Decomposition of the rule's trust-condition loss into support overshoot (warmth floor) vs challenge — **not reported**. The tuned main-model rule has floor 0, which arguably moots DA-15 for the tuned rule; the preset corrected rule (floor 0.2) still appears in Table 5 with loss 0.313.

**RR-38 Finding 2 — RESOLVED.** The incorrect mechanism ("because more challenge speeds growth even when it overshoots", orig l. 411) was removed with the old Finding 2. Best fixed stances are reported for four elders (Finding 3, l. 401: (0.12, 0.75), (0.00, 0.88), (0.38, 0.25), (0.25, 0.25)); verified in `abm_main.json`. Minor: "track the mean residual" is shown qualitatively only.

**RR-39 Finding 3 — RESOLVED.** Decomposition reported (Finding 5, l. 418: corrected-rule trust 0.22 with noise, 0.22 without, 0.76 without stern days; verified in `abm_trustdecomp.json`); "on both measures" no longer appears; the band question is subsumed in the tuned family. Minor: EIC-W12's conjecture concerned the *plain* (naive) rule; for it the JSON shows trust 0.083 → 0.093 without noise and **0.014 without stern days**, i.e. neither source explains its trust loss — not reported.

**RR-40 Finding 5 — RESOLVED.** Fixed stance optimised next to every elder (Table 5); full 2×2 mean × variability (Table 5, Fig. elders); ODD step 3 states p_stern = 0 for steady elders; Finding 3 says the old claim "was in part a comparison of moody with steady elders"; Simons & Conger no longer cited as matching (only as observational evidence, l. 486). Minor: "both moodiness and imbalance lower competence" (l. 401) holds for the tuned rule but not for the tuned fixed stance (warm/steady 0.715 > balanced/steady 0.678).

**RR-41 Conclusion — RESOLVED.** §8 (l. 492): "a rule with known limits, not a name for good judgement"; §6.1 (l. 442): "These are limits of the rule. Whether practical judgement sits above the rule … is a separate normative claim that the model does not test." §6.1's cost clause ("changing role only when the gap is worth the cost") now matches Definition 1's admissible band (l. 189). Fragile-relationship advice removed.

**RR-42 §6.2 — PARTIALLY RESOLVED (minor).** Present: conceptual, not model, status of the situationism reply; mixed view "responsiveness to the right reason, anchored by a stable default"; own- vs others'-inconsistency evidence separated (Sheldon, Donahue vs Cialdini; Davis in §6.5); within-situation variation from misreading; explained switching as a hypothesis; naive 0.08 < random 0.23 noted (Finding 5). Missing: the hypothesis is not linked to transparency; rule-blindness is attributed only to "the one-sided trust model" (l. 448), although the main model's change penalty is equally rule-blind. (Kupperman was removed from §2.5, so the "partial concession" element is moot.)

**RR-43 Implications — RESOLVED (by removal).** Orig §6.4 "Implications" (orig l. 440–443) deleted; no family advice remains in §6. Minor: "be a warm bad cop or a firm good cop, not a pure one" (l. 292) is still unconditioned everyday advice.

**RR-44 Culture — PARTIALLY RESOLVED (minor).** Hypothesis label ✓, "on one influential reading" ✓, named moderator (individualism–collectivism of the family's context) ✓ (l. 458). The role-ethics debate is not acknowledged.

**RR-45 (optional, S1) — NOT TAKEN.** Acceptable.

**RR-46 Rivals, predictions, study — PARTIALLY RESOLVED.** Done: rivals (stress buffering, target seeking, child effects, consistency, strategic co-actors, contrast, selection) (l. 462); cross-axis signature as Prediction 1, with which rival predicts what; signature shown in the model (mean challenge 1.093 vs 0.595, verified); outcome-based three-person lab task measuring target performance, stress and trust; joystick (optional S7) mentioned. Residual: "Each rival is addressed by a design below" is not substantiated for child effects, selection, consistency-as-value, strategic co-actors or contrast; quantitative forms are partial (Prediction 4: √t; Prediction 3 gives model sign-change rates, not a preregisterable statistic such as lag-1 autocorrelation vanishing under turn-taking); the requested transparency manipulation is absent; Prediction 2 ("next to a steady caregiver it is near zero") is contradicted by the model (N1).

**RR-47 (optional, S2) — PARTLY TAKEN.** Contrast and selection added to §6.5; communication between co-actors and rupture-and-repair not discussed. Acceptable.

**RR-48 Code — UNRESOLVED.** Declarations (l. 498) still read "available from the author and will be deposited … before publication". No DOI; no README, `requirements.txt`/lock file or deposit folder exists in the project (searched). The pre-revision rule *without* floors is not archived: `mc_sim_v1_pre_integrity.py` already contains the floor (l. 373: `max(target[0], 0.2)`), so §7's "the earlier simulation is archived with the code" covers only the post-revision version. Requires author action (public deposit), which a re-reviewer cannot perform.

**RR-49 ODD — RESOLVED (minor residuals).** App. B (l. 538–553) has all ODD 2020 headings including the full design-concept list with "none" where applicable, Initialisation, Input data ("None") and a Submodels section (thin; equations sit in Process overview). Independent pattern: Martin et al. (2010), reproduced (Finding 8). Balanced/steady design documented (p_stern = 0 for steady). Residuals: multi-agent submodel mismatches (N4); the trust-divisor floor (max(trust, 0.5)) is undocumented; the Martin pattern is close to guaranteed by the saturating support term min(S/s*, 1) and is qualitative (conceded at l. 480).

**Optional parts.** S3 (philosophy-section alternative to RR-1): not taken (author retitled) — acceptable. S4 (classical row): taken, Yanzi row in Table 1. S5 (helper cost term): partly (strain cost only in the signed variant). S6: not taken. S7: taken (joystick mentioned).

### 2A.4 NEW issues introduced by the revision

| ID | Severity | Issue | Evidence | Fix |
|---|---|---|---|---|
| N1 | **MAJOR** | The claim that the rule's gain "nearly vanishes next to a steady caregiver" is contradicted by the paper's own 2×2. | Abstract (l. 39); Finding 3 heading and text (l. 401: "the value of adapting tracks the co-actor's variability"); Prediction 2 (l. 468: "next to a steady caregiver it is near zero"); Conclusion (l. 492: "nearly ties next to a steady co-actor"); response letter. Table 5 itself shows balanced/steady **+0.051** [0.051, 0.052], larger than the headline +0.019 and close to balanced/moody +0.057; Finding 3 omits it. Additive model, warm/steady: +0.068. The near-tie holds only for the warm/steady elder under trust dynamics (+0.003, −0.007). The residual's variance includes the *target's* own need dynamics (stress setbacks, growth), not just the co-actor's moods. | Restate as "nearly vanishes next to a steady, *lopsided* caregiver"; explain the balanced/steady result through need variability (Prop 3's tr Σ_r includes Σ_θ); revise Prediction 2. |
| N2 | **MAJOR** | The revised headline rests on unanchored choices that sit near a tipping point, and its "responsiveness" is helpfulness, not contingency. | η_r = 0.03 at p = 0.05: at η_r = 0.015 the rule loses (−0.003, `abm_maps.json`). The responsiveness credit (code l. 185) is earned by fixed stances too (fixed trust 0.98). Probes: DA-2's need-contingent form gives −0.018 at η_r = 0.03; noise ≥ 0.3 gives −0.003 to −0.030; smothering cost ≥ 2 gives −0.004 to −0.053; re-tuned global SA has mean advantage ≈ 0 (67 % wins). Discussion (l. 442) frames the revision as reversing "the earlier version's headline". | Rename the term (e.g., "helpfulness") or add a need-contingent variant to Table 6 and Fig. 2; extend the noise sweep to 0.6; report the global SA mean as well as the win share, relate it to the pre-stated falsification criterion (l. 196), and replace "reverses the headline" with "the winner depends on the trust balance; under our main setting the rule wins by a small margin". |
| N3 | MINOR | Finding 2 overstates what tuning explains. | l. 399: "the earlier finding … was therefore a joint product of an untuned rule and a trust model in which only predictability matters". Table 6 row 2: under the earlier model, tuning *alone* flips competence (+0.011), while on loss the tuned rule still loses heavily (+0.642), with its floor on the grid edge (0.9). The original Finding 3 claimed "both measures". Abstract "as in the earlier one-sided trust model": with the earlier (challenge-only) growth model, one-sided trust does *not* reverse the tuned result. | Say that tuning removes the competence deficit under the earlier model but not the loss deficit; tie the reversal to "one-sided trust *with* support-sensitive growth, next to warm elders" (balanced elders still +0.042/+0.047). |
| N4 | MINOR | Multi-agent scenario: the test, inference and documentation are weaker than stated. | Finding 7 heading "crowding … survive" tests Prop 5, not Prop 6; "awareness, not the number of helpers" non sequitur; no CRN (contribution 3 says "compared on the same random numbers"); friend frozen with trust 0.5 when n_adapt = 2; friend's responsiveness formula differs from the single-helper model (ODD says the same). | Test Prop 6 (static proportional rule on noisy readings, n = 1…4, as-if-alone vs aware) or relabel; correct the inference; use CRN; document. |
| N5 | MINOR | The global SA holds the tuned policies fixed and uses SRRC; it does not test the family comparison. | l. 409; `exp_global`. | Re-tune per draw (feasible: my 60-draw re-tuned run took < 1 min) or state the limitation plainly. |
| N6 | MINOR | Leftovers and accuracy slips. | Dangling "Experiment E" (l. 276); "the polarisation result" (l. 448); "stress, which does not move with the need" (l. 342); "both moodiness and imbalance lower competence" (l. 401; false for the fixed family); response letter says 84 % oscillation, paper and JSON say 79 %. | Edit. |
| N7 | MINOR | "Fixed before the revised runs" (primary outcome, l. 342; falsification criterion, l. 196) cannot be verified, and the criterion builds in the condition favourable to the rule ("a trust model in which responsiveness can build trust"). | — | Give a dated record (e.g., a commit or protocol file), or soften to "chosen before"; discuss the criterion against the 57 % SA result. |
| N8 | MINOR | The +0.019 magnitude partly reflects the fixed grid's 0.125 step. | 61×61 fixed grid: +0.011. | Report the fine-grid figure or note the resolution. |

---

## PHASE 2B — Claim matching against `pipeline/stage4/response_to_reviewers.md`

| Letter item [RR] | Author's claim (abridged) | My verdict | Accurate? |
|---|---|---|---|
| DA-2/R2-W1 block [RR-32/33] | Three trust models, two growth models, maps, global SA; "advantage nearly vanishes next to a steady elder"; earlier negative finding "reproduced only for the preset policies under the earlier model and for one-sided trust with the new growth model". | PARTIAL | **Overstated**: "nearly vanishes next to a steady elder" is false for the balanced/steady elder (+0.051) (N1). "Reproduced only for …" holds for competence; on loss the tuned rule still loses under the earlier model (+0.642) (N3). The "responsiveness" term is not need-contingent (N2). |
| DA-1 block (multi-agent part) [RR-30] | "three as-if-alone helpers … oscillate (unmet challenge changes sign in 84% of periods)". | — | **Inaccurate number**: 79 % in paper and JSON. |
| 21 [RR-28] | Option 2; VI 18/18; tie fixed; "relation to Experiment E explained". | RESOLVED | Accurate (the "Experiment E" label is now dangling). |
| 22 [RR-29] | Renamed; bounded split uniform; Bateson; signature; Prediction 4; couple-therapy source not cited (unverifiable). | PARTIAL | Accurate. The IBCT omission is declared; the reason (could not verify a standard 1996 book) is weak but stated. Response-threshold contrast not mentioned. |
| 23 [RR-30] | Multi-agent model; "crowding and drift tested there"; formula checks in one table and one figure. | PARTIAL | **Mildly overstated**: crowding is tested as Prop 5 over-correction; Prop 6's crowd threshold is not tested in the ABM. |
| 24 [RR-31] | Primary outcome; policy-dependence of need; "stress as a measure that does not move with the need". | PARTIAL | **Partly inaccurate**: stress is computed against the policy-dependent need. The missing reference-path/composite measure is not acknowledged. |
| 25 [RR-32] | See DA-2 block. | PARTIAL | See above. |
| 26 [RR-33] | Maps, global SA, band, p timing. | PARTIAL | Accurate as far as it goes. It does not say that the 3-D phase diagram, the 0.6 noise level and Sobol/PRCC were not done, or that the SA does not re-tune. |
| 27 [RR-34] | Comparable budgets, same reps and length, fresh evaluation, CRN; "ranges widened and checked so tuned settings do not sit at grid edges". | RESOLVED | Mostly accurate. **Overstated on edges**: the floor sits at the 0.9 upper edge in 4/20 main-design cells. The main model is unaffected. |
| 28 [RR-35] | Renamed. | RESOLVED | Accurate. |
| 29 [RR-36] | CRN; paired CIs; claims softened. | RESOLVED | Accurate for the single-helper scenario. Not true for the multi-agent cells. |
| 30 [RR-37–39] | Rules compared without trust; competence leads; trust losses decomposed; "on both measures" qualified; Finding 2 explanation removed. | 37 PARTIAL; 38, 39 RESOLVED | **Silent omission**: the loss decomposition into support overshoot vs challenge (RR-37c) was neither done nor declined. The decomposition claim covers the corrected rule only (the plain rule's trust loss is not explained by either source). |
| 31 [RR-40] | Optimised next to every elder; 2×2; ODD explicit; claim reported as partly moody-vs-steady. | RESOLVED | Accurate. |
| 32 [RR-41] | Rule kept; limit; normative claim separated; advice removed. | RESOLVED | Accurate. |
| 33 [RR-42] | Conceptual; mixed view; own vs perceived separated; misreading; hypothesis. | PARTIAL | Accurate. The transparency link is missing, and the letter does not claim it. |
| 34 [RR-43/44] | Family advice removed; culture hypothesis with moderator; Confucian hedged. | 43 RESOLVED; 44 PARTIAL | Accurate. The role-ethics debate is not claimed. |
| 35 [RR-46] | Rivals; unique prediction shown in model; "numerical forms for crowding and drift"; lab task. | PARTIAL | **Mildly overstated**: the "numerical forms" are model rates and a √t law, not preregisterable statistics. The paper's "each rival is addressed by a design" is not substantiated for several rivals. |
| 36 [RR-48] | Ready for deposit; archived earlier simulation (`mc_sim_v1_pre_integrity.py`); DOI pending author action. | UNRESOLVED | Honest that the DOI is pending. **Overstated** "ready for deposit": there is no README and no pinned environment file. `mc_sim_v1_pre_integrity.py` already contains the warmth floor, so the pre-revision rule is not archived. |
| 37 [RR-49] | Full ODD; Martin pattern reproduced. | RESOLVED | Accurate. The multi-agent ODD/code mismatches are not mentioned. |
| S1 [RR-45] | Not added. | N/A | Accurate. |
| S2 [RR-47] | "Added: co-actors' awareness as a remedy, contrast, selection". | Partly taken | **Mislabelled**: DA's alternative #2 was *communication* between co-actors; awareness is alternative #1 (already RR-25). Communication is not discussed. |
| S3–S7 | S3 declined; S4 done; S5 partly; S6 not done; S7 added. | — | Accurate. |
| Q7–8 answers | "Ranges widened, same run length …". | — | Accurate except the edge caveat above. |

---

## Summary table

| Item | Phase-2A verdict | Letter claim accurate? | Residual action |
|---|---|---|---|
| RR-28 (21) | RESOLVED | Yes | Remove or define the "Experiment E" label (l. 276). |
| RR-29 (22) | PARTIALLY RESOLVED | Yes | Cite the IBCT polarisation process; state the drift vs threshold-reinforcement contrast; fix "polarisation result" (l. 448). |
| RR-30 (23) | PARTIALLY RESOLVED | Mildly overstated; 84 % vs 79 % wrong | Test Prop 6's threshold in the ABM or relabel Finding 7; fix the "awareness" inference; use CRN; document the frozen friend and its trust formula. |
| RR-31 (24) | PARTIALLY RESOLVED | Partly inaccurate (stress) | Add a reference-path or composite measure, or decline with reasons; correct the stress sentence; report t60 or call loss a manipulation check. |
| RR-32 (25) | PARTIALLY RESOLVED (residual MAJOR) | Overstated (steady elder; earlier result) | Add a need-contingent responsiveness variant or rename the term; scope the headline (N1, N2). |
| RR-33 (26) | PARTIALLY RESOLVED | Accurate but incomplete | Extend the noise sweep to 0.6 (the fixed stance wins from 0.3); re-tune in the global SA or state that it does not; widen the over-support range or justify it. |
| RR-34 (27) | RESOLVED | Mostly; edge claim overstated | Note the floor edge in challenge-only cells and the grid-resolution sensitivity; fix Finding 2 wording (N3). |
| RR-35 (28) | RESOLVED | Yes | None. |
| RR-36 (29) | RESOLVED | Yes (single-helper) | Add CIs for stress/loss in Table 6 and CRN in the multi-agent cells. |
| RR-37 (30) | PARTIALLY RESOLVED | Silent on 37(c) | Report the loss decomposition, or state that the tuned floor of 0 makes it moot. |
| RR-38 (30) | RESOLVED | Yes | Optional: show the best fixed stances against the mean residual. |
| RR-39 (30) | RESOLVED | Yes (corrected rule only) | Report the plain-rule decomposition. |
| RR-40 (31) | RESOLVED | Yes | Fix "both moodiness and imbalance lower competence". |
| RR-41 (32) | RESOLVED | Yes | None. |
| RR-42 (33) | PARTIALLY RESOLVED | Yes | Link the explained-switching hypothesis to transparency; note that the main model's penalty is also rule-blind. |
| RR-43 (34) | RESOLVED | Yes | Optional: hedge "be a warm bad cop …" (l. 292). |
| RR-44 (34) | PARTIALLY RESOLVED | Yes | Acknowledge the role-ethics debate in one clause. |
| RR-45 (S1) | Optional, not taken | Yes | None. |
| RR-46 (35) | PARTIALLY RESOLVED | Mildly overstated | Match each rival to a design; give preregisterable statistics; revise Prediction 2 (N1). |
| RR-47 (S2) | Optional, partly taken | Mislabelled | Optional: discuss communication between co-actors. |
| RR-48 (36) | UNRESOLVED | Partly overstated ("ready"; pre-revision rule) | Public deposit with DOI, README and pinned environment; archive the pre-floor rule (author action). |
| RR-49 (37) | RESOLVED | Yes | Align the ODD with the multi-agent code and document the trust-divisor floor. |
| S3–S7 | Optional (S4, S7 done; S5 partly; S3, S6 not) | Yes | None required. |

**Counts (20 required items):** RESOLVED 10 (RR-28, 34, 35, 36, 38, 39, 40, 41, 43, 49); PARTIALLY RESOLVED 9 (RR-29, 30, 31, 32, 33, 37, 42, 44, 46); UNRESOLVED 1 (RR-48); DISAGREEMENT-JUSTIFIED 0. Optional: RR-45 not taken; RR-47 partly taken.

**Reproduction:** `mc_abm.py` (51 s) and `mc_sim.py` (97 s) rerun in scratch reproduce every stored result file byte-for-byte, and the regenerated `numbers.tex` is identical to `paper/numbers.tex`.

**Bottom line for the editor (items RR-28–RR-49):** The three CRITICAL simulation concerns have been substantively engaged. The benchmark is now fair in code, and the trust-form dependence is mapped rather than hidden. The revision has, however, moved the headline to the opposite pole on settings that are equally unanchored. Two MAJOR new issues (N1, N2) should be fixed before acceptance, and the code deposit (RR-48) remains outstanding. None of this calls for rejection.
