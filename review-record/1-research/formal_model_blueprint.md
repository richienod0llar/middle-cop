# Formal Model Blueprint — The Middle Cop

Status: Stage 1 methodology deliverable. Every proposition below is checked numerically in `pipeline/sim/mc_sim.py` (experiment letter given). Novelty notes follow the novelty check (bib_06): the subtraction rule itself is the standard best response in private public-good provision (Bergstrom, Blume & Varian 1986), and simultaneous best-response instability has a Cournot analogue (Theocharis 1960, to be verified). The paper's contribution is the **integration** and the **consequences** (P3–P8), not P1.

## Setup
- Stance space ℝ^d (d = 2: support, challenge). Period t.
- Target's need θ_t; co-actors' total stance b_t; focal agent's stance x_t.
- Loss ℓ_t = ‖θ_t − b_t − x_t‖² (Euclidean; any positive-definite weighting W works by change of variables).
- **Residual** r_t := θ_t − b_t (what is missing). Mean m, covariance Σ_r.
- Policies: *fixed* (x_t ≡ x), *good cop* x = (g,0), *bad cop* x = (0,h), *middle cop* x_t = f(observations).

## P1 Complementary residual (groundwork; credit BBV 1986)
For a closed convex feasible set X ⊂ ℝ^d, the unique minimiser of ℓ_t is Π_X(r_t).
*Proof.* Strictly convex quadratic in x; projection theorem. ∎

## P2 Marginal value and redundancy
Adding stance v to a configuration with residual r changes the loss by Δ = ‖v‖² − 2⟨r,v⟩. It helps iff ⟨r,v⟩ > ‖v‖²/2.
*Corollary (redundancy).* If the existing stances already meet the need in v's direction (⟨r,v⟩ ≤ 0), adding v strictly hurts. A second good cop when support is already met is harmful, not neutral.
*Proof.* Expand ‖r − v‖². ∎ (Exp A, good-cop row.)

## P3 Value of adaptation = variance of the residual (Exp A)
E ℓ(fixed x) = tr Σ_r + ‖m − x‖², minimised at x = m. A middle cop who sees r_t has loss 0. Hence
**V := tr Σ_r = tr Σ_θ + tr Σ_b − 2 tr Cov(θ, b).**
- The best *fixed* role is set by the **mean** residual m; whether to be a middle cop at all is set by its **variance**.
- V = 0 iff co-actors track need perfectly (b − θ a.s. constant). V is largest when co-actors move *against* need (Cov(θ,b) negative).
- In the parable, m points to "challenge" (elder is warm), so the best fixed role is bad cop; the elder's stern days create the variance that only a middle cop removes.
*Proof.* Bias–variance decomposition. ∎ Simulation matches theory to 3 decimals across γ ∈ [−1,2].

## P4 Noisy diagnosis: calibrated vs naive middle cop (Exp B)
Observe y = r + ε, ε ⟂ r, Cov ε = T. Linear policies x = m + K(y − m):
E ℓ = tr[(I−K)Σ_r(I−K)ᵀ + K T Kᵀ], minimised by **K\* = Σ_r(Σ_r + T)^{-1}** with loss tr(Σ_r(Σ_r+T)^{-1}T).
- Gain over best fixed = tr(Σ_r(Σ_r+T)^{-1}Σ_r) ≥ 0, = 0 iff Σ_r = 0. A calibrated middle cop is never worse than the best fixed cop.
- **Naive middle cop (K = I)** has loss tr T: worse than the best fixed cop iff tr T > tr Σ_r (noise exceeds situational variability) — a formal version of Friedman's (1953) warning about badly informed stabilisation.
- Scalar: any gain k ∈ (0, 2k\*) beats the fixed cop, k\* = σ²/(σ²+τ²).
- If (r, ε) are jointly Gaussian, the linear rule is optimal among all policies (conditional mean).
*Proof.* Differentiate the quadratic in K; Gaussian conditional expectation. ∎ Simulation matches theory exactly (e.g. τ=σ: 0.499 vs 0.500).

## P5 Too many middle cops (Exp C)
n adaptive agents, x_{i,t+1} = x_{i,t} + K_i e_t, e_t = θ_t − b − Σ_i x_{i,t}; need follows θ_{t+1} = θ_t + w_t (w iid, Cov Q).
Then **e_{t+1} = (I − K̄) e_t + w_t**, K̄ = Σ_i K_i.
(a) Stable iff spectral radius ρ(I − K̄) < 1; for scalar gains iff **0 < Σ_i k_i < 2**.
(b) 1 < Σk_i < 2: damped over-correction (the target is flipped between too soft and too harsh); Σk_i ≥ 2: sustained or exploding oscillation.
(c) **Everyone best-responds fully (k_i = 1):** n = 1 fixes the gap in one step; **n = 2 oscillates forever (e_{t+1} = −e_t)**; n ≥ 3 diverges, |e_t| = (n−1)^t |e_0|.
(d) Steady-state variance (scalar) q/(1 − (1 − κ)²), κ = Σk_i, minimised at **κ = 1**: adaptive agents must *share* the residual (gains sum to 1).
(e) Turn-taking (sequential updates) with k = 1 converges in one round: the first mover closes the gap and the rest see zero.
*Proof.* Linear recursion; eigenvalues of I − K̄. ∎ Simulation: n=2 → ±1 forever; n=3 → 1, −2, 4, −8…; steady-state loss depends only on nk and matches theory (e.g. nk=1.9: 0.525 vs 0.526).
Novelty note: analogue of Cournot adjustment instability (Theocharis 1960); new here is the interpersonal reading and the coordination remedies.

## P6 Requisite variety: how many modes does a middle cop need? (Exp D)
If the agent can use only K stances, its minimum expected loss (with perfect observation) equals the optimal K-level quantisation distortion D_K of the residual distribution. D_1 = tr Σ_r (fixed cop) ≥ D_2 ≥ … → 0.
For a scalar Gaussian residual: **D_2 = (1 − 2/π)σ² ≈ 0.363σ²**, D_3 ≈ 0.190σ², D_4 ≈ 0.117σ² (Max 1960).
→ A middle cop with only two modes (good cop / bad cop) recovers **2/π ≈ 63.7 %** of the full value of adaptation.
Link to Ashby: finite form, outcome variety ≥ disturbance variety / regulator variety.
*Proof.* A K-stance policy is a quantiser of r; optimum is the Lloyd–Max quantiser. For K=2, symmetric threshold 0, levels ±σ√(2/π) = E[r | r>0]; loss = σ² − (E|r|)² = σ²(1 − 2/π). ∎ Lloyd iteration on 400k draws: 0.3649 vs 0.3634.

## P7 Switching costs → band of inaction (Exp E)
Binary stance x ∈ {−a, +a}, switching cost c > 0, scalar AR(1) residual with persistence ρ ∈ [0,1).
Holding +a instead of −a in period t+s yields expected gain 4a E[r_{t+s} | r_t = r] = 4a ρ^s r. So the total expected gain from switching now, relative to never switching in the episode, is at most 4ar/(1−ρ).
**Switching cannot pay unless |r| > c(1−ρ)/(4a)**: a non-empty band of inaction that widens with c and with fast mean reversion.
Simulation: the optimal band u\* is positive and grows with c (ρ=.5: c=.5→.1, 2→.4, 5→.8), and is wider than this lower bound (switches may need undoing).

## P8 Learning: reading the room vs learning from hindsight (Exp F)
(a) If the agent sees only feedback *after* acting and r_t is iid, the follow-the-mean rule (OGD, η_t = 1/(2t)) has
**E Regret_T = ‖m − x_1‖² + tr Σ_r (1 + H_{T−1}) = tr Σ_r ln T + O(1)** against the best fixed stance (H = harmonic number). Simulation: T=10⁴ predicted 24.24, observed 24.16.
(b) But hindsight learning only converges to the **best fixed cop**. With iid residuals no feedback-only learner beats tr Σ_r per period; with AR(1) residuals the best lagged predictor achieves (1 − ρ²)σ² per dimension. So a *reactive* middle cop captures a fraction ρ² of the value of adaptation, and only a *perceptive* one (observes before acting) captures it all (minus noise, P4).
→ "Observing the situation", in the user's original definition, is mathematically necessary, not decorative.
*Proof.* (a) direct expectation of a running mean; (b) the conditional-variance lower bound. ∎

## Agent-based scenario G (robustness, honest boundary conditions)
Sibling scenario, non-additive (friend's challenge lands only in proportion to trust; trust grows with warmth, shrinks with abrupt stance changes); target competence grows when challenge is near need (ZPD-style).
Results (200 reps, 95% CI):
- **No trust dynamics:** middle cop policies win clearly (gap 0.136 vs best fixed 0.590 / bad 0.645; final competence 0.805 vs 0.775).
- **Trust that is hurt by stance changes (penalty 0.05):** a *consistent bad cop* has the lowest gap (0.264), the naive middle cop collapses trust (0.08) and loses on growth (0.39), and the theory-derived "wise" middle cop keeps more trust and has the best competence among adaptive policies (0.60, vs bad 0.57) but a higher gap (0.42).
- Wider switching bands trade gap for trust and growth (band 0.5 at penalty 0.05: competence 0.735); at a high penalty (0.2) the fixed blend and bad cop are better.
→ **Boundary condition:** the middle cop's signature move (turning warm on the elder's stern days) pays only when the relationship tolerates stance changes. When standing is fragile, the middle-cop principle itself recommends a near-fixed role with rare switches. This connects to the coparenting-inconsistency literature and must be reported, not hidden.

## P9 Crowding × misdiagnosis (NEW combined result; Exp H)
r ~ (0, σ²) iid; each of n middle cops reads y_i = r + ε_i with independent noise of variance τ², and responds x_i = k y_i.
Loss = (1 − nk)²σ² + nk²τ².
(a) Optimal symmetric gain **k_c = σ²/(nσ² + τ²)**, loss σ²τ²/(nσ² + τ²): when coordinated, more middle cops help (their noisy readings pool), but each must hold back by roughly 1/n.
(b) If each calibrates **as if alone** (k_s = σ²/(σ² + τ²), the P4 optimum), the group beats having no middle cop at all **iff n < 2 + τ²/σ²** (equality at n = 2 + τ²/σ²).
→ Noise *protects* against crowding: noisier agents shrink more and overlap less. With accurate agents (τ → 0) two uncoordinated middle cops already tie with none and three are worse than none.
*Proof.* (a) minimise the quadratic in k. (b) Loss < σ² ⇔ k(nσ² + τ²) < 2σ²; substitute k_s. ∎ Simulation matches theory to 2–3 decimals; crossings at exactly n = 3 (τ²=1), 4 (τ²=2), 6 (τ²=4).
Related prior work: Minority Game crowding (Challet & Zhang 1997; Savit et al. 1999), consensus step-size bounds (Olfati-Saber et al. 2007). Not found in prior work in this form.

## Novelty statement (revised after bib_04 and bib_06)
Individually, P1 (public-good best response), P3 (variance identity), P4 (Friedman/Brainard attenuation), P5 (Theocharis/consensus step-size), P6 (Lloyd–Max/Ashby), P7 (Dixit band of inaction), P8 (online learning) are known in their home fields. The paper's contribution: (i) a unifying interpersonal construct and formal model that shows these are facets of one decision problem; (ii) the relational decomposition of the value of adaptation through Cov(θ, b); (iii) the combined crowding × misdiagnosis threshold (P9); (iv) the perceptive-vs-reactive decomposition (P8b) as a formal reading of "observing the situation"; (v) ABM boundary conditions with standing/trust.

## P10 Co-adaptation drives role polarisation (NEW; Exp I)
Two adaptive agents, x_{i,t+1} = x_{i,t} + k(e_t + ε_{i,t}) − λ(x_{i,t} − a_i), private noise variance τ², static need.
Let S = x_1 + x_2 (total) and d = x_1 − x_2 (role split).
(a) e_{t+1} = (1 − 2k − λ)e_t + … : the **total** is stable for 0 < 2k + λ < 2 and the target's loss stays small.
(b) d_{t+1} = (1 − λ)d_t + λ(a_1 − a_2) + k(ε_1 − ε_2). With no anchoring (λ = 0) **d is a random walk: Var d_t = 2k²τ² t → ∞.** The two caregivers drift into ever more extreme, opposite roles (one ever harsher, one ever softer) while the target's aggregate need stays met, so the polarisation is **invisible in the outcome**.
(c) With anchoring λ > 0 (each keeps a personal default style a_i), d is stationary with Var = 2k²τ²/(1 − (1 − λ)²).
*Proof.* Linear change of variables (S, d); the d-recursion is AR(1) with unit root when λ = 0. ∎ Simulation: Var d_t grows linearly (t=2000: 35.1 vs 32.4 theory, sampling error ±10%); anchored stationary variance 0.40–0.44 vs 0.409; gap MSE ≈ 0.02 in both conditions.
Interpretation: a formal mechanism for good-cop/bad-cop polarisation between caregivers who each compensate for the other. It matters because extremes carry costs the additive loss ignores (harsh control is the most harmful parenting dimension, Pinquart 2017; one caregiver may leave). Remedy: keep a personal anchor (a warm bad cop / a firm good cop), consistent with the warmth-plus-demand findings (Baumrind; Kleinfeld; Cohen et al. 1999).
Related: non-stationarity in multi-agent learning (Hernandez-Leal et al. 2017); Holmström (1982) free riding is the opposite failure (agents who internalise others' contributions under-supply).
