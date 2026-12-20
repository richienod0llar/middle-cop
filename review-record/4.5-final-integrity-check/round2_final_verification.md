# Stage 4.5, round 2: final verification of the round-1 fixes

Verifier: independent agent; I did not write the paper or the fixes. Date: 2026-12-20.
Inputs: `paper/main.tex` (558 lines), `paper/numbers.tex`, `paper/references.tex`, `pipeline/sim/mc_abm.py`, `pipeline/sim/results/abm_global_retuned.json`, `abm_crowd.json` and `abm_maps.json`, `pipeline/stage4_5/fix_final_round1.py`, plus the four round-1 reports. I modified no project file except this report. Line numbers refer to the current `main.tex`.

## Verdict: **FAIL** (11 blocking items, each a one-sentence fix; listed in §6)

| | Count |
|---|---|
| Round-1 findings checked (merged where two reports flagged the same sentence) | 42 |
| RESOLVED | 34 |
| PARTIALLY RESOLVED | 5 |
| UNRESOLVED | 3 |
| New errors introduced by the fixes | 3 |
| Compilation | Clean: exit 0, no undefined references or citations, 174 cited keys = 174 bibitems |

---

## 1. Round-1 findings, item by item

### 1a. Citations, Abstract and §§1–3 (phaseB: 18 MINOR_DISTORTION)

| # | Key (round-1 row) | Status | Line | Current wording and check |
|---|---|---|---|---|
| 1 | bolger2000 (r26) | RESOLVED | 78 | "Support that recipients notice carries an emotional cost, while 'invisible' support helps without it". Matches the abstract. |
| 2 | brock2009 (r27) | RESOLVED | 78 | "in a longitudinal study of spouses, receiving more support than wanted was the greater risk to marital satisfaction, more so than receiving less". PubMed abstract: "overprovision of support was a greater risk factor for marital decline than underprovision" ([DOI](https://doi.org/10.1037/a0015402)). *Advisory:* "the greater risk … more so than" says the same thing twice; cut "more so than receiving less" or "the greater". |
| 3 | kaiser2010 (r46) | RESOLVED | 82 | Removed from the monitor–assess–act cite. Now: "leadership research treats mastering opposite behaviours as a skill \citep{kaiser2010}". |
| 4 | halgunseth2013 (r69) | **PARTIAL** | 86 | "parents' inconsistent discipline predicts early adolescent problem behaviour, partly through delinquency-oriented attitudes". "By one parent" is gone. But the full text (PMC3881539) reports "no significant direct relation between inconsistent discipline and adolescent behaviors". Only the indirect effects were significant. "Partly through" implies a direct path as well. **Fix:** "…predicts early adolescent problem behaviour indirectly, through delinquency-oriented attitudes \citep{halgunseth2013}". |
| 5 | schofield2016 (r70) | RESOLVED | 86 | "a warm co-parent buffered the link between the other parent's harshness and adolescents' self-rated health but amplified its link with gains in body mass index". |
| 6 | smetana1994, §2.4 (r77) | RESOLVED | 88 | "Adolescents and parents agree that parents hold authority over moral and conventional matters … by extension, we suggest, a non-parent's limits…". |
| 7–9 | cialdini1975, vankleef2004, vankleef2009 (r90–92) | RESOLVED | 94 | These now support "related sequential-request and emotional tactics", not good-cop/bad-cop itself. |
| 10 | noggle1996, §2.5 (r95) | RESOLVED | 94 | "works by inducing feelings that do not fit the child's actual situation … which on Noggle's account is what makes influence manipulative". Consistent with Noggle's account that manipulation makes emotions fall short of their ideals (fit to the situation). |
| 11 | aristotle2009 (r96) | RESOLVED | 98 | Definition at 1106b36–1107a2; object mean at 1106a26–b7; the feelings quotation at 1106b21–23; actions at 1106b23–24. All check against Ross NE II.6. *Advisory:* Brown's 2009 revision of the wording is still unseen. Confirm against the printed edition. |
| 12 | vayrynen2006 (r117) | **PARTIAL** | 102 | "We treat the residual rule as a *hedged* principle, which holds unless defeating conditions obtain \citep{vayrynen2006}; the trust result … is itself a case in which **the default is defeated**." "Hedged" is now Väyrynen's term. But the clause that follows still uses the default/defeat vocabulary he does not adopt, and the leftover "the default" no longer has a referent. **Fix:** "…a *hedged* principle, which holds where the conditions that make a residual a reason obtain \citep{vayrynen2006}; the trust result in Section~\ref{sec:results2} is itself a case in which they do not." |
| 13 | andreoni1990 (r119) | RESOLVED | 106 | "standard in public-good provision \citep{bergstrom1986}, and real offsetting is partial \citep{andreoni1990}". |
| 14 | brock2009, §3 measure (r183) | RESOLVED | 161 | "or, for support, from the target's reports of how much support it wants relative to what it receives". Need can be measured as received support plus the reported gap. Acceptable. |
| 15 | smetana1994, §3 (r184) | **UNRESOLVED** | 161 | Unchanged: "the right to define need should shift toward the target with age \citep{smetana1994}". A normative "should" is cited to a descriptive finding. The phaseBE report rated this ACCURATE; phaseB rated it MINOR. I side with phaseB because the fix is trivial. **Fix:** "…should, we think, shift toward the target with age, as adolescents increasingly claim personal jurisdiction \citep{smetana1994}, …". |
| 16 | bolger2000, §3 (r185) | RESOLVED | 163 | "The evidence that visible support has costs \citep{bolger2000}…". |
| 17 | brock2009, §3 (r186) | RESOLVED | 163 | "over-provided support can be the greater risk \citep{brock2009} … the simulation's growth function penalises excess support less than shortfall, which runs against the marital evidence, so we vary the excess penalty from 0 to 2". Code: the excess factor is `exp(-over·max(S−s*,0))`, with `over` drawn from [0, 2] in `exp_global_retuned`. True. |
| 18 | hochschild1983 (r187) | RESOLVED | 165 | Both sentences now say "emotion work". |

### 1b. Citations, §§4–8 and appendices (phaseBE: 8 MINOR_DISTORTION)

| # | Key | Status | Line | Current wording and check |
|---|---|---|---|---|
| 19 | bateson1935 (#8) | RESOLVED | 292 | "in which, in its complementary form, each party's behaviour provokes more of the opposite". |
| 20 | bonabeau1996 (#10) | RESOLVED | 82, 292 | §2.3: "response-threshold models have agents act on work others leave undone \citep{bonabeau1996}, and in variants with reinforcement they specialise over time \citep{beshers2001}". §4.6 now cites only beshers2001 for reinforcement. Both are accurate. Theraulaz et al. (1998) remains optional. |
| 21 | noggle1996, §6.3 (#25) | **PARTIAL** | 453 | The first sentence is unchanged: "A staged parental good-cop/bad-cop routine fails the first two [respect, transparency] even when it serves the child, so it remains manipulation \citep{noggle1996}." A correct Noggle sentence was appended after it: "on Noggle's account the staged routine fails because the feelings it induces do not fit the situation, whether or not it is later explained". The respect-and-transparency argument is still attributed to Noggle, and the two sentences now give different grounds under the same cite. **Fix:** drop the cite from the first sentence ("…so on these premises it remains manipulation.") and put it on the second ("on Noggle's account \citep{noggle1996} the staged routine is manipulative because…"). |
| 22–24 | teubert2010, dubois2005, vandam2018 (#31–33) | RESOLVED | 457 | Fact and conjecture are now separate: "Natural mentors outside the family benefit adolescents … coparenting conflict predicts worse adjustment …; we conjecture that a trusted third party … can change stance at lower cost". *Advisory:* the mentoring evidence is correlational, so "are associated with better outcomes for adolescents" is more exact than "benefit adolescents". |
| 25 | hernandezleal2017 (#40) | RESOLVED | 463 | "(by analogy with the non-stationarity that adaptive co-players create in multi-agent learning; …)". |
| 26 | cheng2014, ODD (#50) | RESOLVED | 542 | "variability without fit helps less than fit". |

### 1c. Claims (phaseBE: 5 OVERSTATED, 2 UNSUPPORTED) and the data report's comparison and proof issues

| # | Item | Status | Line | Current wording and check |
|---|---|---|---|---|
| 27 | C3, abstract, aware helpers | RESOLVED | 39 | "helpers who know how many others are helping and use the equilibrium gain reach the best group outcome without communicating". |
| 28 | C9, "in turns" | RESOLVED (text) | 257, 262 | "repeated *simultaneous* best responses … converges iff n<2+τ²/σ²; replies taken one helper at a time converge for any n". Discussion: "replying to each other all at once over-correct …, while helpers who reply in turns do not". **The new claim in the statement has no proof; see #40.** |
| 29 | C25, §6.1 | RESOLVED | 445 | "helpers who find it by replying to each other all at once over-correct … taking turns or a convention … is the safer remedy". |
| 30 | C10 = data C3 = Prop. 6 gap (ii), mean duplication | **PARTIAL** | 262 | "…contributing (n−1)²‖m‖² to the loss, so the threshold falls further the larger the mean is relative to σ²; the agent-based test in Section 5 shows as-if-alone helpers **doing worse with each one added**." The first clause is now correct. I checked numerically: against the no-helper loss ‖m‖²+σ², the admissible n shrinks as ‖m‖² grows and never falls below 2. The ABM clause is false for the first helper: competence rises from 0.460 with none to 0.678 with one (`abm_crowd.json`). **Fix:** "…shows as-if-alone helpers doing worse with each one added beyond the first, and beating no helper only up to two." |
| 31 | C19, noise map | RESOLVED | 404 | "wins or ties up to a noise level of 0.30". `abm_maps.json`: at τ=0.30 the values are +0.005 [0.004, 0.006], +0.000 [−0.001, 0.002] and +0.008 [0.003, 0.013]; for τ≥0.45 all six cells are negative with CIs excluding zero. |
| 32 | C22, crowd causal clause | RESOLVED | 417 | "consistent with each also supplying the mean residual". The same sentence has a new contradiction; see N1. |
| 33 | C31, "every proposition" | RESOLVED | 204 | "Propositions 3–10 [\ref{prop:value}–\ref{prop:polar}] were checked … (Propositions 1 and 2 are elementary)". The labels resolve to 3, 10, 1 and 2. |
| 34 | S5 = Prop. 4 gap (i), estimated mean | RESOLVED | 229, 524 | The statement now needs an unbiased m̂ independent of the current reading and a symmetric 0⪯K⪯I. The proof gives tr[(I−K)Cov(m̂)(I−K)ᵀ] ≤ tr Cov(m̂). Correct. *Advisory:* "independent of the current residual and misreading" is the exact condition for the cross term to vanish. |
| 35 | Data C1, noise wording | RESOLVED | 404 | Same as #31. |
| 36 | Data C2, "lowers stress by −0.060" | RESOLVED | 398, 400 | "changes mean stress by −0.060" and "the rule still has lower stress (difference −0.118)". Both match `numbers.tex`. |
| 37 | Data C4 = Mode 6 item 1, ODD §7 | RESOLVED | 554 | It now describes the re-tuned analysis: 300 draws per trust form, with ranges identical to `exp_global_retuned` in `mc_abm.py` (l. 494–496), 12 tuning and 60 evaluation replications. The old 150-draw description is gone. |
| 38 | Prop. 4 gap (ii), bias | **UNRESOLVED** | 229, 524 | Unchanged: "A bias adds ‖Kβ‖² to the loss of any linear rule, so it lowers the optimal gain". The proof says "the extra term ‖Kβ‖² is increasing in the gain". "Increasing" and "lowers" are exact only in one dimension. For matrix gains the minimiser is Σ_r(Σ_r+T+ββᵀ)⁻¹, and the statement concerns a helper that does not subtract β. **Fix (statement):** "A bias that the helper does not correct adds ‖Kβ‖² to the loss of any linear rule; the optimal gain becomes Σ_r(Σ_r+T+ββᵀ)⁻¹, which in one dimension is lower." **Fix (proof):** replace the sentence with "With a bias the loss is tr[(I−K)Σ_r(I−K)ᵀ]+tr[K(T+ββᵀ)Kᵀ], minimised at Σ_r(Σ_r+T+ββᵀ)⁻¹." |
| 39 | Mode 6 item 2, multi-agent random numbers | **UNRESOLVED** | 344 | Unchanged: "All crowding cells use the same random numbers." `simulate_multi` is unchanged. It draws from one generator in a different order for 1, 2 and 3 adaptive agents, so only cells with the same number of adaptive agents share random numbers. **Fix:** "Cells with the same number of adaptive agents use the same random numbers." Alternatively, pre-draw the streams in `simulate_multi` as `exp_crowd_abm` does, and regenerate. |
| 40 | Prop. 6 gap (i), simultaneous vs one-at-a-time | **PARTIAL** | 257, 528 | The statement and discussion are now correct. I checked numerically (τ²/σ² ∈ {0.5, 1, 2}, n up to 10, random asymmetric starts): sequential replies converge to k_c with error ~1e−16; simultaneous replies diverge for n>2+τ²/σ². But the proof of (c) still treats only the symmetric simultaneous map and says nothing about one-at-a-time replies, which the statement now asserts. **Fix (append to proof (c)):** "From any starting gains, simultaneous replies follow k ↦ a[1 − (11ᵀ−I)k] with a=σ²/(σ²+τ²); the iteration matrix −a(11ᵀ−I) has eigenvalues −(n−1)a and a, so it converges iff (n−1)a<1. Each helper's loss is the target's loss, a strictly convex quadratic in (k₁,…,kₙ) with Hessian 2(σ²11ᵀ+τ²I), so replies taken one helper at a time are exact coordinate descent and converge to k_c for every n." |

### 1d. Non-verdict notes

| # | Item | Status | Evidence |
|---|---|---|---|
| 41 | Leftover note in bibitem `kassin2010` | RESOLVED | `references.tex` l. 273–274 now holds only the reference and DOI. |
| 42 | "in this journal" referent | RESOLVED | Line 82: "agent-based models in the *Journal of Artificial Societies and Social Simulation* have studied…" (duong2005 and will2008 are both in JASSS). *Advisory:* the same sentence goes on "and replication work **here** has shown…". Change it to "in the same journal". |

Not counted (advisory in round 1, still open): the McGrath quotation has no page number; two Table 1 codings are generous; Sadler & Woody (2003) was UNVERIFIABLE (author to confirm); Fisher (1961) is an optional cite at P6(c); in `make_numbers.py` the `"sw"`/`"switch"` key is cosmetic. Phase A: the three Crossref anomalies (astrom2008, urmson1973, beshers2001) are parser artefacts. All three DOIs resolve (handle API returns 200).

---

## 2. New errors introduced by the fixes

**N1 (blocking). Finding 7, line 417:** "helpers acting as if alone made things worse with every helper added: competence was \CRMidNZeroAloneAuc{} [0.460] with no helper, \CRMidNOneAloneAuc{} [0.678] with one, …". The sentence contradicts itself, because adding the first helper raised competence by 0.22. Everything else matches `abm_crowd.json`: 0.484, 0.362 and 0.297 for two to four helpers; the level CIs of 0 vs 2 helpers ([0.459, 0.461] vs [0.483, 0.485]) and of 0 vs 3 helpers are separated, so "beat having none only up to two helpers" holds, and holds at τ=0.4 as well (0.460 / 0.625 / 0.516 / 0.406). **Fix:** "…made things worse with every helper added beyond the first: …".

**N2 (blocking). Finding 4, line 404:** "with \GRN{} [300] draws these shares are precise to about ±3 percentage points". For p≈0.5 and n=300, ±2.9 points is one standard error. The 95% margin is ±5.7 points, and the margin on the difference between the two shares is about ±11 points. **Fix:** "with 300 draws the 95% margin of each share is about ±6 percentage points". Alternatively, keep ±3 and call it a standard error.

**N3 (blocking). §5 design, line 344:** "a third set of runs places one to four helpers". The code (`exp_crowd_abm`, `for n in [0,1,2,3,4]`), the ODD (l. 552: "zero to four helpers") and Finding 7 all include a no-helper arm. **Fix:** "places zero to four helpers".

---

## 3. Number and comparison sentences rechecked against the results files

All of the following match `numbers.tex` and the JSON files:
- **Global analysis** (`abm_global_retuned.json`, n=300 per form):
  - helpful form: rule significantly better in 43.7% (printed 44), fixed in 51.3% (51), median −0.0035 (−0.003), R² 0.66;
  - contingent form: 32.7% (33) vs 62.7% (63), median −0.024;
  - abstract and F4: "a roughly even split", and "fixed stance won more often (63% against 33%)", are both supported;
  - the six SRRCs quoted (pen −0.46, η_r +0.30, elder_s −0.29, p_stern −0.28, trust0 +0.28, τ −0.18) are the six largest by absolute value. *Advisory:* growth width (+0.177) and η_w (+0.173) are within 0.01 of τ.
- **Crowd test** (`abm_crowd.json`): every printed macro matches (τ=0.15: 0.460/0.678/0.484/0.362/0.297 alone; 0.695/0.702/0.706 aware; τ=0.4 four helpers: 0.338 vs 0.661). Random numbers are common across all cells, because the streams are pre-drawn, so both the §5 "common random numbers" and the ODD "within each helper count" are true.
- **Noise map:** "wins or ties up to 0.30, fixed wins from 0.45" is true (#31). "\MapTHighestSOften{} at noise 0.6 with frequent moods" = −0.051, which matches τ=0.6, p=0.3.
- **Stress:** −0.060 [−0.063, −0.058] (responsive) and −0.118 (one-sided). Both are described correctly.
- **Abstract:** +0.019 [0.019, 0.020] is unchanged and correct.
- "earlier runs with 100 draws varied by more across seeds": the round-1 audit's fresh samples support this (52/42, 48/45, 41/54), but those runs are not archived. *Advisory:* drop the clause or archive the runs.

## 4. Propositions 4 and 6 after revision

- **Prop. 4.** The estimated-mean part is correct (#34). The bias part is still imprecise for d>1 (#38).
- **Prop. 6 (a), (b), (d) and the threshold formula:** unchanged and correct.
- **Prop. 6 (c):** the statement is correct, and I confirmed it numerically, but the one-at-a-time claim needs the proof sentence given in #40.
- **Discussion after Prop. 6:** consistent with (c).
- **Mean-duplication sentence:** the first clause is correct; the ABM clause needs "beyond the first" (#30).

## 5. Compilation

Command: `cp -r paper/* scratchpad/r2c && tectonic main.tex`.
- Exit status 0. With `--keep-logs`, `main.log` has no "undefined" (no undefined references or citations) and no "Rerun" warning.
- The only warnings are underfull boxes (Table 2, two bibitems). There are no overfull boxes.
- 174 cited keys and 174 bibitems, with no orphans either way.
- The PDF is 373,406 bytes, against 373,401 for the stored `paper/main.pdf`; the difference is the timestamp.

## 6. Blocking items and exact fixes (all text-only; no rerun needed unless you choose the code route in B6)

| ID | Line | Fix |
|---|---|---|
| B1 (N1) | 417 | "…made things worse with every helper added **beyond the first**: competence was…" |
| B2 (#30) | 262 | "…shows as-if-alone helpers doing worse with each one added **beyond the first, and beating no helper only up to two**." |
| B3 (N2) | 404 | "(with \GRN{} draws **the 95% margin of each share is about ±6 percentage points**; …)" |
| B4 (N3) | 344 | "places **zero** to four helpers" |
| B5 (#39) | 344 | "**Cells with the same number of adaptive agents** use the same random numbers." |
| B6 (#40) | 528 | Append the simultaneous and one-at-a-time convergence argument given in #40 to the proof of Prop. 6(c). |
| B7 (#38) | 229, 524 | Bias: the optimal gain becomes Σ_r(Σ_r+T+ββᵀ)⁻¹ (lower in one dimension), for a helper that does not correct its bias; proof sentence as given in #38. |
| B8 (#21) | 453 | Move \citep{noggle1996} from "…so it remains manipulation" to the "on Noggle's account" sentence. |
| B9 (#12) | 102 | "…a *hedged* principle, which holds where the conditions that make a residual a reason obtain \citep{vayrynen2006}; the trust result … is itself a case in which they do not." |
| B10 (#4) | 86 | "…predicts early adolescent problem behaviour **indirectly, through** delinquency-oriented attitudes \citep{halgunseth2013}" |
| B11 (#15) | 161 | "…should, **we think**, shift toward the target with age, **as adolescents increasingly claim personal jurisdiction** \citep{smetana1994}" |

**Advisory (non-blocking):**
- Brock: remove the repetition in "the greater risk … more so than".
- "replication work here" → "in the same journal".
- Mentoring: "benefit adolescents" → "are associated with better outcomes for adolescents".
- Prop. 4: say "independent of the current residual and misreading".
- SRRC: note that growth width and η_w are close behind τ.
- "earlier runs with 100 draws": archive the runs or drop the clause.
- Still open from round 1: Aristotle wording against Brown's revision, Sadler 2003 confirmation, McGrath page number, Fisher 1961.

Once B1–B11 are applied and the paper recompiles, I expect this gate to pass. The fixes touch no number and no code output.
