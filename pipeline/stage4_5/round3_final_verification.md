# Stage 4.5, round 3 (final allowed round): verification of the round-2 fixes

Verifier: independent agent; I did not write the paper or the fixes. Date: 2026-12-20.
Inputs: `paper/main.tex` (558 lines), `paper/numbers.tex`, `pipeline/stage4_5/round2_final_verification.md`, `pipeline/stage4_5/fix_final_round2.py`, `pipeline/sim/results/abm_crowd.json`, `abm_global_retuned.json`, and `pipeline/sim/mc_abm.py` (`simulate_multi`, `exp_multi`). I modified no project file except this report. Line numbers refer to the current `main.tex`.

## Verdict: **PASS** (0 blocking items; a few advisories remain)

| | Result |
|---|---|
| Round-2 blocking items B1–B11 | 11 of 11 RESOLVED |
| New errors in the sentences the fix script changed | 0 blocking (2 minor advisories) |
| Mathematics of the new proof sentences (B6, B7) | Correct. I checked them analytically and numerically. |
| Numbers against `numbers.tex` and the JSON files | All match |
| Compilation | Exit 0. No undefined references or citations, no Rerun warning, no overfull boxes. 174 cited keys and 174 bibitems. |

---

## 1. B1–B11, item by item

| ID | Line | Status | Current wording and check |
|---|---|---|---|
| B1 | 417 | RESOLVED | "helpers acting as if alone made things worse with every helper added beyond the first: competence was \CRMidNZeroAloneAuc{} with no helper, \CRMidNOneAloneAuc{} with one, …". The macros are 0.460 / 0.678 / 0.484 / 0.362 / 0.297. `abm_crowd.json` (τ=0.15, as-if-alone) gives auc 0.4596, 0.6784, 0.4837, 0.3621 and 0.297. The values decrease monotonically after the first helper, and the sentence no longer contradicts itself. |
| B2 | 262 | RESOLVED | "…the agent-based test in Section~\ref{sec:results2} shows as-if-alone helpers doing worse with each one added beyond the first, and beating no helper only up to two." True: 0.484 > 0.460 > 0.362. This is consistent with Finding 7. |
| B3 | 404 | RESOLVED | "a roughly even split (with \GRN{} draws, the 95\% margin of each share is about $\pm6$ percentage points)". 1.96·√(p(1−p)/300) is 5.61 at p=0.437 and 5.66 at p=0.513, so "about ±6" holds. The unarchived "earlier runs with 100 draws" clause has been removed, which closes that advisory as well. |
| B4 | 344 | RESOLVED | "a third set of runs places zero to four helpers". This matches the ODD (l. 552: "zero to four helpers"), Finding 7 and `exp_crowd_abm`. |
| B5 | 344 | RESOLVED | "Cells with the same number of adaptive agents use the same random numbers." Code check: `exp_multi` calls `simulate_multi(..., seed=SEED+2000)` for every cell. Inside, the draws are `rng.random(R)` each period, then `rng.standard_normal((R,2,2))` if n_adapt ≥ 2, then `rng.standard_normal((R,2))` if n_adapt ∈ {1,3}. The draw order depends only on n_adapt, not on `aware` or k0. So the new sentence is exactly true, and the old one ("all cells") was false. |
| B6 | 528 (statement 257) | RESOLVED | The proof of (c) now reads: "From any starting gains, simultaneous replies follow k↦a[1−(11ᵀ−I)k] with a=σ²/(σ²+τ²); the iteration matrix −a(11ᵀ−I) has eigenvalues −(n−1)a and a, so the iteration converges iff (n−1)a<1, that is iff n<2+τ²/σ². Each helper's loss is the target's loss, a strictly convex quadratic in (k₁,…,kₙ) with Hessian 2(σ²11ᵀ+τ²I), so replies taken one helper at a time are exact coordinate descent and converge to k_c for every n." See §2 for the mathematics. |
| B7 | 229 (statement), 524 (proof) | RESOLVED | Statement: "A bias that the helper does not correct adds ‖Kβ‖² to the loss of any linear rule, and the optimal gain becomes Σ_r(Σ_r+T+ββᵀ)⁻¹, which in one dimension is lower". Proof: "With a bias the loss is tr[(I−K)Σ_r(I−K)ᵀ]+tr[K(T+ββᵀ)Kᵀ], minimised at Σ_r(Σ_r+T+ββᵀ)⁻¹." The statement and proof now agree. See §2 for the mathematics. |
| B8 | 453 | RESOLVED | "…fails the first two even when it serves the child, so on these premises it remains manipulation." The cite has moved: "on Noggle's account \citep{noggle1996} the staged routine is manipulative because the feelings it induces do not fit the situation, whether or not it is later explained." Noggle (1996) defines manipulation as trying to make a person's beliefs, desires or emotions fall short of their ideals, and for emotions the ideal is fit to the situation. The sentence is therefore supported, and it is consistent with the §2.5 sentence (l. 94). The respect and transparency premises are no longer attributed to Noggle. |
| B9 | 102 | RESOLVED | "We treat the residual rule as a \emph{hedged} principle, which holds where the conditions that make a residual a reason obtain \citep{vayrynen2006}; the trust result in Section~\ref{sec:results2} is itself a case in which they do not." This is Väyrynen's construal: the hedge restricts the principle to the conditions under which the feature is a reason. The default/defeat vocabulary is gone, and "they" has a clear referent (the conditions). |
| B10 | 86 | RESOLVED | "parents' inconsistent discipline predicts early adolescent problem behaviour indirectly, through delinquency-oriented attitudes \citep{halgunseth2013}". According to PubMed, the abstract reports a mediated path: inconsistent discipline predicts more delinquent-oriented attitudes, which in turn predict more antisocial and less socially competent behaviour (Halgunseth et al. 2013, [DOI](https://doi.org/10.1037/a0031962)). Round 2 checked the full text, which reports no significant direct path, so "indirectly" is accurate. |
| B11 | 161 | RESOLVED | "the right to define need should, we think, shift toward the target with age, as adolescents increasingly claim personal jurisdiction \citep{smetana1994}". The normative claim is now the authors' own, and the cite supports only the descriptive clause. According to PubMed, Smetana & Asquith (1994) report that adolescents treated contested issues as under their personal jurisdiction and that "personal reasoning and judgments increased with age" ([DOI](https://doi.org/10.1111/j.1467-8624.1994.tb00809.x)). Supported. |

## 2. Mathematics of the new proof sentences

**B6, simultaneous replies.** Helper i's loss is E(r − k_i y_i − Σ_{j≠i} k_j y_j)², with y_j = r + ε_j, Var r = σ², independent ε_j with variance τ², and r of mean zero, as the proof's loss formula assumes. The first-order condition is σ² − k_i(σ²+τ²) − σ²Σ_{j≠i}k_j = 0, that is k_i = a(1 − Σ_{j≠i}k_j). In vector form this is k ↦ a[1 − (11ᵀ−I)k], as written.

The eigenvalues of 11ᵀ−I are n−1 (once) and −1 (n−1 times). So the iteration matrix has eigenvalues −(n−1)a and a. Since 0<a<1, the spectral radius is below one iff (n−1)a<1, which is equivalent to (n−1)σ² < σ²+τ², that is n < 2+τ²/σ². At equality, the eigenvalue −1 gives a persistent oscillation, which matches the strict inequality. Correct.

**B6, one at a time.** Every helper's objective equals the target's loss L(k) = σ²(1−Σk_j)² + τ²Σk_j². Its Hessian is 2(σ²11ᵀ+τ²I), which is positive definite for τ²>0. A best reply by one helper is an exact minimisation of L along one coordinate, which is Gauss–Seidel on an SPD system. That converges from any start to the unique minimiser, which by symmetry is k_c·1 with k_c = σ²/(nσ²+τ²). Correct for every n.

Numerical check: τ²/σ² ∈ {0.5, 1, 2, 3.7}, n = 1…10, random starts.
- The eigenvalues match.
- Simultaneous iteration converges exactly when n < 2+τ²/σ².
- Sequential iteration reaches k_c to 1e−8 in every case.
- A finite-difference Hessian matches 2(σ²11ᵀ+τ²I).

**B7.** With x = m + K(y−m) and y − m = u + ε, where E ε = β and Cov ε = T, we get r − x = (I−K)u − K(ε−β) − Kβ. The loss is tr[(I−K)Σ_r(I−K)ᵀ] + tr[KTKᵀ] + ‖Kβ‖². Since ‖Kβ‖² = tr[Kββᵀ Kᵀ], this is the expression in the proof. The gradient is −2(I−K)Σ_r + 2K(T+ββᵀ), which vanishes at K = Σ_r(Σ_r+T+ββᵀ)⁻¹. The loss is strictly convex in K because Σ_r+T+ββᵀ ≻ 0, given the l. 226 invertibility assumption. In one dimension the optimal gain is σ²/(σ²+τ²+β²) < k\* for β≠0, so "lower" is correct.

Numerical check: 200 random cases with d ∈ {1,2,3}. No perturbation of the stated K lowered the loss, and the two loss expressions agree. Correct.

**Independence wording (advisory from round 2).** "independent of the current residual and misreading" now appears in both the statement (l. 229) and the proof (l. 524). This is the exact condition under which the cross term vanishes. The β term also drops out of the cross term, because E(m−m̂) = 0.

## 3. Other sentences changed by the fix script

| Line | Change | Check |
|---|---|---|
| 78 | Brock: "was a greater risk to marital satisfaction than receiving less" | The repetition is gone. The abstract says overprovision was "a greater risk factor for marital decline than underprovision". Accurate. |
| 82 | "replication work in the same journal has shown how sensitive models of trust can be to their details \citep{will2008}" | Will & Hegselmann (2008), "A replication that failed", is in JASSS, the journal named earlier in the sentence. The replication failed and exposed dependence on unreported model details, so the claim is supported. Grammar fine. |
| 457 | "Natural mentors outside the family are associated with better outcomes for adolescents \citep{dubois2005,vandam2018}" | Both sources are correlational: a national survey and a meta-analysis of associations. Accurate. The fact clause and the conjecture clause stay separate. |
| 229, 524 | Independence wording | See §2. |

Consistency with the rest of the paper:
- Prop. 6(c): the statement (l. 257), proof (l. 528), discussion (l. 262: "replying to each other all at once over-correct beyond the same threshold, while helpers who reply in turns do not"), §4.6 remedies (l. 242) and §6.1 (l. 445) all agree.
- Prop. 4: the statement and proof agree. No other sentence in the paper still says that a bias "lowers the optimal gain" without qualification. I searched every occurrence of "bias".

Numbers:
- Every macro cited in the changed sentences matches `numbers.tex`, and `numbers.tex` matches the JSON. This covers \GRN = 300, \GRHelpRuleSig = 44 (43.7%), \GRHelpFixedSig = 51 (51.3%), and the CRMid/CRHi values listed above.
- `abm_global_retuned.json` has n = 300 for both trust forms.

## 4. Compilation

Command: `cp -r paper/* scratchpad/r3c && tectonic --keep-logs main.tex`.
- Exit status 0, and the PDF is 374,402 bytes.
- `main.log` contains no "undefined" string (no undefined references or citations), no LaTeX Warning lines and no Rerun request.
- There are no overfull boxes. Underfull hbox warnings appear only in the table at lines 155–157 and in the paragraphs at lines 61–62 and 151–152. They are cosmetic.
- Cited keys: 174. Bibitems: 174. There are no orphans in either direction.

## 5. Advisories (non-blocking)

1. Prop. 6(c) proof: the symbol k is the others' common scalar gain in the first-order condition and the gain vector in the iteration that follows. Writing **k** or (k₁,…,kₙ) for the vector would avoid the clash.
2. Prop. 6(c) proof: strictly, "converges iff (n−1)a<1" means convergence from every starting point; starts on the stable eigenspace converge anyway. "From any starting gains" already implies this reading, so no change is needed.
3. Carried over from round 2:
   - SRRCs for growth width (+0.177) and η_w (+0.173) are close behind τ (−0.18).
   - Aristotle wording against Brown's 2009 revision.
   - Confirmation of Sadler & Woody (2003).
   - McGrath page number.
   - Optional Fisher (1961) cite.
4. Underfull boxes in the table at lines 155–157 (layout only).

## 6. Blocking items

None. The final integrity gate passes.
