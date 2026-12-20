# Stage 2.5 audit: proofs, Phase D originality, Mode 7 frame-lock

Paper audited: `paper/main.tex`, "Will the Real Cop Please Stand Up? A Formal Theory of the Middle Cop". The auditor did not write the paper and did not change it.

How the checks were done:
- Every proposition was re-derived by hand.
- Numbers were checked in Python. The scripts are scratch files and were not kept with the project.
- The switching problem (Proposition 8) was solved by value iteration: Gaussian AR(1) residual, ρ ∈ {0, 0.5, 0.9, 0.97}, c ∈ {0.5, 2, 5}, residual SD ∈ {0.3, 1, 3}, discount factor β = 0.995, grid step 0.01σ.
- Text overlap was spot-checked with 34 web searches. These covered about 30 of the roughly 86 prose blocks (about 35%).

---

## 1. Proof verification

### Summary table

| # | Proposition | Verdict | Required fix |
|---|---|---|---|
| 1 | Complementary residual | CORRECT | (Pedantic) X must be non-empty. |
| 2 | Marginal value / corollary | CORRECT (minor gap) | The corollary needs v ≠ 0 in its statement. It is in the proof but not the statement. With v = 0, Δ = 0. |
| 3 | Value of adaptation | CORRECT | "Loss zero" assumes the middle cop's stance is unconstrained. Say so. |
| 4 | Noisy diagnosis | CORRECT_WITH_GAPS (minor) | Assume Σ_r + T is invertible (for example T ≻ 0). "Optimal among all policies" means among all measurable functions of y_t. |
| 5 | Too many middle cops | CORRECT (minor gaps) | (d) needs Q = qI, or read q as the per-axis variance; it also needs 0 < κ < 2 and w_t independent of e_t. |
| 6 | Crowd threshold | CORRECT_WITH_GAPS | Needs a mean-zero residual (E r = 0). Without it, neither the loss formula nor the "no middle cop = σ²" baseline holds. |
| 7 | Requisite variety | CORRECT_WITH_GAPS (minor) | The symmetry of the optimal Gaussian 2-level quantiser is justified only by citing Max (1960), who assumed symmetry. Replace with a one-line proof or cite Fleischer (1964). The "64%" reading holds only in one dimension. |
| 8 | Band of inaction | CORRECT_WITH_GAPS (substantive) | The conclusion is true but the proof does not establish it: see below. Also "<" should be "≤" (it fails at ρ = 0), and the objective function needs to be stated. |
| 9 | Perceptive vs reactive | CORRECT (minor gaps) | (b) AR(1): innovations must be independent of the past (Gaussian suffices). The proof assumes Gaussian but the statement does not say so. |
| 10 | Role polarisation | CORRECT (minor gaps) | (c) needs 0 < λ < 2 in the statement. The bias claim also needs 0 < 2k + λ < 2. "Shortfall" can be negative (an excess) when a₁ + a₂ > θ. |
| — | Robustness subsection | PARTLY INCORRECT | The claim that Proposition 1 holds for any strictly convex loss is false when stances are constrained (counterexample below). The claim that the best fixed stance does strictly worse is correct. |
| — | Worked example | CORRECT | m = (0.105, 0.580); tr Σ_r = 0.1441; losses 0.9635 and 0.2035. |

### Details

**Proposition 1.** The loss is strictly convex and coercive. A closed convex non-empty X gives a unique minimiser, which is the Euclidean projection. Correct.

**Proposition 2.** ‖r − v‖² − ‖r‖² = ‖v‖² − 2⟨r, v⟩. Correct. The corollary needs v ≠ 0.

**Proposition 3.** The bias–variance split is correct. tr Cov(θ, b) = tr Cov(b, θ), so the trace identity holds. "Loss zero" needs x_t = r_t to be feasible.

**Proposition 4.**
- J(K) = tr[(I−K)Σ(I−K)ᵀ] + tr[KTKᵀ]. The gradient −2(I−K)Σ + 2KT gives K\* = Σ(Σ+T)⁻¹. This needs Σ + T invertible.
- J(K\*) = tr Σ − tr[Σ(Σ+T)⁻¹Σ] = tr[Σ(Σ+T)⁻¹T]. Correct.
- The improvement tr[Σ(Σ+T)⁻¹Σ] = ‖(Σ+T)^{-1/2}Σ‖_F², which is zero if and only if Σ = 0. Correct.
- One-dimensional interval: J(k) < σ² ⇔ k(σ²+τ²) < 2σ² ⇔ 0 < k < 2k\*. Correct. Note that 2k\* > 1 when τ < σ.
- Gaussian optimality: E[r | y] is linear and is the MMSE estimator among functions of y_t. Correct.
- Restricting to rules centred on m loses nothing: the best affine rule a + Ky has a = (I − K)m.

**Proposition 5.**
- Recursion: e_{t+1} = θ_t + w_t − b − Σx_{i,t} − K̄e_t = (I − K̄)e_t + w_t. Correct.
- (a) The "if and only if" holds. The conjunction "bounded second moments and returns to zero without noise" is equivalent to ρ(I − K̄) < 1, because the second condition alone already forces ρ < 1.
- (b) and (c) are correct for scalar gains. With k_i = 1, e_{t+1} = (1 − n)e_t, giving 1 step, ±e₀, and (n−1)^t growth.
- (d) Var e = q/[κ(2 − κ)], minimised at κ = 1 with value q. Correct, given stationarity (0 < κ < 2), w_t independent of e_t, and Q = qI.
- (e) Correct. Only the first mover needs k₁ = 1.
- Experiment C is consistent with q = 0.1: 0.1/0.19 = 0.526.

**Proposition 6.**
- Algebra: (a) gives k_c = σ²/(nσ² + τ²) and loss σ²τ²/(nσ² + τ²). (b) gives loss < σ² ⇔ k(nσ² + τ²) < 2σ² ⇔ n < 2 + τ²/σ² at k_s. Both verified. A numeric check at τ²/σ² = 2 gives losses 0.667, 0.556, 0.667, **1.000**, 1.556 for n = 1…5, so the crossing is at n = 4.
- **Gap:** x_i = k·y_i and the baseline "σ²" are right only if E r = 0. If E r = m ≠ 0:
  - the loss becomes (1 − nk)²(σ² + m²) + nk²τ²;
  - the baseline becomes σ² + m²;
  - the threshold changes.
- **Fix:** state that r is measured relative to its mean, so the others already play the best fixed stance. Alternatively use the centred rule x_i = m/n + k(y_i − m) against the best-fixed baseline tr Σ_r. Either way, all formulas then hold unchanged.

**Proposition 7.**
- The quantiser equivalence is correct. It is also a lower bound under noisy observation: each realisation picks one of K points, so the loss is ≥ E minⱼ‖r − xⱼ‖² ≥ D_K.
- D₂: for threshold t, the between-cell variance is φ(t)²/[Φ(t)(1 − Φ(t))]. Its maximum over t is at t = 0 (verified numerically), with value 2/π. So D₂ = 1 − 2/π = 0.36338 and the claim is right.
- **Gap:** the paper justifies symmetry by citing Max (1960), but Max imposed symmetry. Rigorous options:
  - cite Fleischer (1964), who showed the Lloyd–Max solution is unique for log-concave densities; or
  - include the one-line maximisation above.
- D₃ = 0.19017 and D₄ = 0.11748 were reproduced by exact-density Lloyd iteration. They match the paper's ≈0.190 and ≈0.117.
- **Interpretive caveat:** "two modes remove 64%" holds only for a one-dimensional residual. For a d-dimensional Gaussian, the best 2-point quantiser splits along the principal axis and removes (2/π)·λ_max(Σ_r). That is a fraction (2/π)·λ_max / tr Σ_r of the loss: 32% for an isotropic 2-D residual. The two optimal modes are also m ± σ√(2/π)·u₁, not the paper's good cop (g, 0) and bad cop (0, h) unless u₁ happens to align with those directions. Recommend adding "in one dimension" to the 64%/81% sentence.

**Proposition 8 (main issue).**
- (i) **The proof proves less than the statement.** It compares "switch, then hold +a for a fixed horizon h" with "do not switch". That excludes adaptive (closed-loop) strategies that switch now and switch back at a data-dependent time. So "a switch cannot pay unless |r| > c(1 − ρ)/(4a)", a claim about the optimal policy, does not follow from it.
  - A martingale check shows why the gap is real. For a stopping time τ, E Σ_{s<τ} r_{t+s} = r/(1 − ρ) − E[r_{t+τ}·1{τ<∞}]/(1 − ρ). An agent that exits after bad shocks therefore gains more than r/(1 − ρ), so a fixed-horizon comparison is not enough.
- (ii) **The conclusion is nevertheless true**, at least for symmetric unimodal innovations (e.g. Gaussian) under a discounted criterion (β ≤ 1). Proof sketch by value iteration:
  - Let D(r) = W(−a, r) − W(+a, r).
  - Induction hypothesis: D is odd, non-decreasing, concave on [0, ∞), and D(x) ≤ 4ax/(1 − βρ) for x ≥ 0.
  - Pair the innovations ±η. Concavity on ℝ₊ plus oddness gives E D(ρr + η) ≤ D(ρr) for r ≥ 0. A convolution argument with a symmetric unimodal density preserves concavity.
  - So Q(−a, r) − Q(+a, r) = 4ar + βE D(ρr + η) ≤ 4ar/(1 − βρ).
  - Switching is strictly better only if this exceeds c, which requires r > c(1 − βρ)/(4a) ≥ c(1 − ρ)/(4a).
  - The numerical value iteration (36 parameter combinations) confirms the optimal threshold always lies at or above the bound. It equals the bound at ρ = 0 and is far above it at high ρ: for example 0.50 against a bound of 0.125 at ρ = 0.9, c = 5. The paper's Experiment E thresholds (0.1, 0.4, 0.9 at ρ = 0.5) agree with this DP (0.12, 0.42, 0.85) to grid precision.
- (iii) **Strict inequality is wrong at ρ = 0.** Then (1 − ρ^h) = 1 and the reduction equals 4a|r| exactly. It also fails at r = 0. Use "at most".
- (iv) **The objective is unstated.** Total undiscounted cost is infinite. State a discounted criterion (the bound becomes c(1 − βρ)/(4a)) or an average-cost criterion (β → 1).
- **Minimal fix:** either (a) weaken the statement to "no switch-and-hold strategy over any fixed horizon pays unless …", or (b) keep the statement, add "symmetric unimodal innovations, discounted cost", and replace the proof with the value-function induction above.
- The text's claim that the band widens with c and with faster reversion is true both for the bound and for the DP thresholds.

**Proposition 9.**
- (a) Step 1/(2t) gives x_{t+1} = (1 − 1/t)x_t + r_t/t, the running mean. Correct.
  - E‖r_t − x_t‖² = tr Σ(1 + 1/(t−1)) for t ≥ 2, plus the t = 1 term.
  - The hindsight optimum has expectation (T − 1)tr Σ.
  - Regret = ‖m − x₁‖² + tr Σ(1 + H_{T−1}) = tr Σ ln T + O(1). Verified.
- (b) The conditional-mean bound is correct. For AR(1), the one-step prediction error is Var(η) = (1 − ρ²)σ². This needs innovations independent of the past; "uncorrelated" alone is not enough for a bound over non-linear predictors. Gaussian, as the proof assumes, is sufficient; say so in the statement.
- Minor: "past observations" should be the σ-field the agent actually has. If the agent sees past θ and b separately, condition on those.
- Interpretation: "A reactive agent captures a fraction ρ²" is correct for AR(1).
- **Proportionality:** the abstract says hindsight learning "converges to the best fixed role". That holds only for i.i.d. residuals; part (b) itself shows reactive agents beat fixed roles under persistence.

**Proposition 10.**
- Summing and substituting S_t = θ − e_t gives exactly e_{t+1} = (1 − 2k − λ)e_t + λ(θ − a₁ − a₂) − k(ε₁ + ε₂). Stable if and only if 0 < 2k + λ < 2.
- Fixed point e\* = λ(θ − a₁ − a₂)/(2k + λ). Correct.
- d_{t+1} = (1 − λ)d_t + λ(a₁ − a₂) + k(ε₁ − ε₂). The e_t terms cancel. Correct.
- (b) Var d_t = 2k²τ²t. Correct; needs d₀ deterministic and ε independent across caregivers and over time.
- (c) Variance 2k²τ²/[1 − (1 − λ)²]. Correct for 0 < λ < 2; add this condition to the statement.
- Experiment I is consistent: kτ = 0.09 gives 32.4 at t = 2000 and 0.409 at λ = 0.02.
- If the caregivers' misreadings are correlated with coefficient ρ_ε, the drift rate scales by (1 − ρ_ε). Worth one sentence.

**Robustness subsection.**
- "Proposition 1 holds for any loss strictly convex in the gap and minimised at zero": **false for constrained X.** The minimiser is then the L-projection argmin_{x∈X} L(r − x), not the Euclidean projection.
  - Counterexample: L(g) = g₁² + 10g₂², X = {x₁ + x₂ ≤ 0}, r = (1, 1).
  - The Euclidean projection is (0, 0); the true minimiser is (−9/11, 9/11).
  - Fix: "the unconstrained minimiser is r_t; with constraints it is the projection in the geometry of L."
  - The same caveat applies to the earlier remark that any positive-definite weighting "reduces to this case by a change of variables": X transforms too.
- "The best fixed stance does strictly worse unless the residual is constant": **correct.** It needs only a unique minimum at zero (not convexity), finite expected loss, and "almost surely constant".
- "Saturation turns divergence into oscillation between the bounds": plausible. A quick hand iteration with 3 agents, k = 1 and box bounds gives a ±3B two-cycle. But it is unproven; label it a conjecture or a simulation observation.

**Worked example.**
- m = 0.85·(0, 0.7) + 0.15·(0.7, −0.1) = (0.105, 0.580). The paper's "≈ (0.11, 0.58)" is fine, though 0.105 might be written in full.
- tr Σ_r = 0.15·0.85·‖(0.7, −0.8)‖² = 0.1275·1.13 = 0.1441.
- Good cop: 0.1441 + 0.8194 = 0.9635. Bad cop: 0.1441 + 0.0594 = 0.2035.
- All match the paper.

### Other numerical or text inconsistencies found while checking
1. **Finding 1 vs Finding 2.** Finding 1 calls the balanced blend the best fixed role (loss 0.591). Finding 2 says "the bad cop is by far the best fixed role (0.656 against 1.426 for the good cop)". In the additive condition the blend beats the bad cop on loss, so Finding 2 should read "the bad cop is far better than the good cop". This is consistent with Proposition 3: the blend is closer to m.
2. **Finding 3.** It says the balanced elder plus blend gives competence 0.808, "higher than" the warm elder with the best middle cop (0.805). The difference is 0.003, smaller than the stated 95% half-width of 0.005, so it is not a reliable difference. The loss comparison (0.221 vs 0.420) is solid. Note that this overclaim cuts *against* the middle cop.
3. **Finding 5.** It says "With no penalty, middle-cop policies dominate on competence". That is accurate, but the sensitivity JSON shows that at penalty 0 in the trust condition the bad cop still has a lower loss than the wise middle cop (0.260 vs 0.286). Only the naive middle cop (0.211) beats it. Reporting that the wise middle cop never beats the bad cop on loss in the trust condition would be more complete.
4. **Cheng et al. (2014).** "329 samples" should be "329 effect sizes (k = 329; N = 58,946)".
5. **Prop. 6 discussion.** "each should hold back by roughly a factor of n" holds only when τ² ≪ nσ². "Noise protects against crowding" concerns the threshold count, not the loss level; worth one clarifying clause.

### Novelty of the three "new" propositions (conceptual precedents; no verbatim overlap)
- **Proposition 6 (crowd threshold):**
  - Closest precedent: team decision theory (Radner 1962, *Ann. Math. Stat.*; Marschak & Radner 1972, *Economic Theory of Teams*). It treats quadratic team problems with private signals, where optimal linear rules account for teammates' responses.
  - The overreaction of independently calibrated agents is the well-known "double counting" in distributed estimation.
  - The specific threshold n < 2 + τ²/σ² seems not to be published, but it is a short corollary. Recommend citing Radner and toning the novelty claim down to "a simple corollary we did not find stated".
- **Proposition 9:** part (a) is the textbook follow-the-leader/running-mean regret for squared loss. Part (b) is the Kolmogorov–Wiener one-step prediction-error bound. Calling it a result "we did not find in prior work" overstates it; present it as an interpretation of known results.
- **Proposition 10:** there is a close control-theory precedent.
  - Several integral controllers acting on the same error leave their internal split undetermined. It drifts under noise or measurement bias, and the standard remedy is a *leaky* integrator, which trades robustness against a steady-state error.
  - That is exactly the paper's λ-anchor and its bias λ(θ − a₁ − a₂)/(2k + λ).
  - See Weitenberg, Jiang, Zhao, Mallada, De Persis & Dörfler, "Robust decentralized secondary frequency control in power systems: merits and trade-offs", *IEEE TAC* 2019 (arXiv:1711.07332), and the literature on decentralised integral control and power sharing that it cites.
  - The interpersonal reading may still be new, but the mathematics and the remedy should be credited.
- Possible extra citation for the stance space: the Parenting Styles Circumplex Inventory (Meisel et al., *Assessment*, 2025), which places parenting on a warmth × control circumplex.

---

## 2. Phase D: originality (verbatim or near-verbatim overlap)

Method: exact-phrase web searches (standard mode) on distinctive sentences. Thirty-four searches covered about 30 of the roughly 86 prose blocks (about 35%). They spanned:
- abstract and introduction;
- Background §§2.1–2.5;
- model, worked example and stance-space paragraph;
- discussion after Propositions 4, 5, 6, 7 and 10;
- the robustness subsection;
- ABM design and Findings 1 and 4;
- Discussion §§6.1, 6.4 and 6.5;
- Limitations and Conclusion.

| Paragraph (phrase searched) | Result |
|---|---|
| Abstract ("subtracts what the others around the target already supply") | No match |
| Intro ¶1 ("good-cop/bad-cop pair is so familiar … shorthand") | No match |
| §2.1 ¶1 ("resolved the person–situation debate by moving consistency…") | No match |
| §2.1 ¶3 ("Variability is not the virtue; fit is") | No match. The Cheng et al. figures (r = .23, 80% CrI [−.02, .49]; moderate for strategy–situation fit) are correctly paraphrased from the published abstract. |
| §2.1 ¶4 ("One adapts to be liked; the other to be useful") | No match |
| §2.3 ¶2 (Martin et al. sentence) | **Near-verbatim paraphrase of a source abstract (cited).** Paper: "Fathers' supportiveness predicted children's school readiness only when mothers' supportiveness was average or below". Martin, Ryan & Brooks-Gunn (2010) abstract: "fathers' supportiveness was associated with children's school readiness only when mothers scored average or below on supportiveness". Low risk because it is cited, but rephrase or quote it. |
| §2.3 ¶2 (Fletcher et al. 1999 sentence) | Close paraphrase of the cited abstract ("one authoritative parent … greater academic competence … consistent but not authoritative … internalized distress … not longitudinally"). Cited; acceptable, but a light rewording is advisable. |
| §2.3 ¶2 (Simons & Conger "buffer" sentence) | No verbatim match found. The source abstract could not be retrieved to compare. |
| §2.3 ¶3 ("Two lessons follow…") | No match |
| §2.4 ¶1 (Hilty & Carnevale description) | No match |
| §2.4 ¶2 ("would the role survive being explained openly") | No match |
| §2.5 ¶1 (Aristotle "ten pounds … six pounds") | Attributed quotation (Ross translation) in quotation marks. Fine. |
| §2.5 ¶3 ("Neither text explicitly makes the right response depend on") | No match |
| §2.5 ¶4 (Snow, "same meaning") | Idea correctly attributed to Snow (2010); no verbatim overlap |
| Prior use of the term "middle cop" | No prior formal use found |
| §3 stance-space paragraph | No match (related prior art: Meisel et al. 2025 PSCI) |
| Prop 4 discussion ("partial compensator"; "reacts fully to a noisy reading…") | No match. Conceptually close to Massey & Wu's (2005) "system neglect" overreaction finding, a possible extra citation. |
| Prop 5 discussion ("Two well-meaning adults who each fully compensate") | No match |
| Prop 6 discussion ("noise protects against crowding") | No match (an unrelated robot-swarm paper uses similar words) |
| Prop 7 discussion ("regulator with fewer responses…") | No match; a standard paraphrase of Ashby |
| Prop 10 discussion ("their total stays right but nothing pins down…") | No match |
| §4.10 robustness ("Several results survive beyond the quadratic…") | No match |
| §5 intro ("firmness from someone the target does not trust…") | No match |
| §5.1 design ("stylised zone of proximal development") | No match |
| Finding 1 ("supplying the right thing, not more things…") | No match |
| Finding 4 ("signature move … trust-sensitive relationship punishes") | No match |
| §6.1 ("not a compromise halfway…") | No match |
| §6.4 Implications ("useful question for a second adult") | No match |
| §6.5 ("has not banked warmth") | No match |
| Limitations ("We found no study of people deliberately choosing a stance…") | No match |
| Conclusion ("The good cop asks how to be kind…") | No match |

**Phase D verdict:** no verbatim copying from published text was found. Two literature-summary sentences closely paraphrase the abstracts they cite: Martin et al. (2010), near-verbatim; Fletcher et al. (1999), close. Recommend rewording both or putting the key phrase in quotation marks. Everything else checked appears original.

---

## 3. Mode 7: frame-lock

**Verdict: SUSPECTED (mild).** The paper is unusually candid about contrary evidence, so this is not severe frame-lock. But several structural and wording choices tilt toward the initial thesis.

**Evidence against frame-lock (to its credit):**
- It cites and uses contrary evidence:
  - the coping-flexibility credibility interval that includes zero (Cheng et al.);
  - the failed preregistered replication of contingent tutoring (Smit et al. 2025);
  - weak support for situational leadership;
  - Schofield's finding that a warm co-parent did not offset harsh parenting;
  - Berkien's finding that perceived dissimilarity between parents is harmful.
- It reports results that cut against the middle cop:
  - the consistent bad cop wins on loss when switching costs trust;
  - two balanced caregivers beat compensation;
  - random switching is worse than any fixed role;
  - several uncoordinated middle cops are worse than none.
- It calls the middle cop "second best" in the abstract, states the residual rule is not new, includes a random-switcher and a matched-input control, and reports a sensitivity grid in which the bad cop wins at penalty ≥ 0.1.
- The main trust penalty (0.05) is *not* cherry-picked in the middle cop's favour: at 0.02 the wise middle cop would look much better (competence 0.754 vs 0.578).

**Indicators of frame-lock:**
1. **The definition immunises the thesis.** The Definition makes the middle cop *whatever minimises expected loss given information*. So it cannot lose in principle. When the ABM shows a fixed bad cop winning, the text re-labels the result: "the middle-cop principle itself recommends a near-fixed role" (Finding 5). That makes the thesis unfalsifiable inside the paper. The honest reading is that the *implemented* residual-supplying policy loses in trust-sensitive relationships. The paper should keep two things apart:
   - the *residual rule* (a substantive behavioural hypothesis that can fail);
   - the *Bayes-optimal policy* (true by construction).
2. **Some headline claims go beyond the propositions.**
   - Abstract: "learns only from hindsight converges to the best fixed role". This is true only for i.i.d. residuals; Proposition 9(b) shows otherwise under persistence.
   - Abstract: "two caregivers … drift into extreme, opposite roles". This holds only with no personal default (λ = 0), and only for unbounded stances.
   - Conclusion: "worth exactly as much as the variance of what others leave uncovered". This holds only with perfect observation; with noise the value is tr[Σ(Σ+T)⁻¹Σ].
   - Three results are called new although they have close precedents (§1, novelty).
3. **Selective emphasis in the ABM summary.**
   - Finding 2 overstates the bad cop as "by far the best fixed role", contradicting the table.
   - Finding 5 reports that middle cops "dominate on competence" at zero penalty but omits that the wise middle cop never beats the bad cop on *loss* in the trust condition, even at zero penalty.
   - The "wise" middle cop is described as having parameters "set from theory rather than tuned on outcomes". But its warmth floor (0.2), its challenge ÷ max(trust, 0.5) and its band (0.1) are not derived from any proposition, which favours the adaptive policy.
4. **Alternative explanations get little weight.**
   - Predictability or consistency as a value in itself (attachment, stability of caregiving) appears only as a trust penalty in the ABM. It is not considered as a competing account of the evidence.
   - The target's own agency and preferences, and the paternalism of an agent who decides what the target "needs", are not discussed.
   - Strategic co-actor responses that undo the middle cop are deferred to Limitations.
5. **Title and closing line.** "The real cop is … the judgement that chooses between them" restates the starting intuition, even though the paper's own results show that in fragile relationships a consistent role is better. A closing sentence that carries the boundary condition would be more proportionate.

**Recommended fixes for Mode 7:**
- Separate "residual rule" from "Bayes-optimal policy" in the Definition and in Finding 5.
- Make the three abstract and conclusion sentences above conditional on their assumptions.
- Correct Finding 2. Add the loss comparison to Finding 5. Describe the wise middle cop's extra rules as design choices.
- Add one paragraph in the Discussion on competing explanations: consistency as a value in itself, target autonomy, and strategic co-actors.
- Tone down the novelty claims for Propositions 6, 9 and 10 and add the precedents.

---

*Scratch scripts were used for the checks above and were not saved with the project. Paper not modified.*
