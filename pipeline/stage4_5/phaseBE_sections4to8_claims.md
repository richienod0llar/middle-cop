# Stage 4.5, Phase B/E: citation context and claim verification (Sections 4–8, Declarations, Appendices A–B)

Verifier: independent agent, not the author of the paper. Sources checked: `paper/main.tex` (macros resolved from `paper/numbers.tex`), `paper/references.tex`, `pipeline/sim/results/*.json` and `pipeline/sim/mc_sim.py`. I re-derived the propositions myself. Sources were checked through PubMed metadata (Martin 2010; Cheng 2014), web abstracts and mirrors (Hilty & Carnevale 1993; Smit 2025; Weitenberg 2019; Tegling 2019; Jacobson & Christensen; Stein 2009) and Crossref, plus my own knowledge of the canonical sources. Notes from earlier stages were used only where I could not reach the source, and that is flagged where it applies.

## TASK 1: Citations (all 51 instances in scope)

Totals: **ACCURATE 42 · MINOR_DISTORTION 8 · MAJOR_DISTORTION 0 · UNVERIFIABLE 1**

| # | Loc. | Claim (abridged) | Key | Verdict | Evidence / fix |
|---|---|---|---|---|---|
| 1 | §4.1 after P2 | the negotiation finding that two competitive opponents did worst (an analogy) | hilty1993 | ACCURATE | Black-hat/black-hat was the worst sequence for closing the gap and reaching agreement; black-hat/white-hat was the best. |
| 2 | §4.2 | Friedman's warning about badly informed stabilisation | friedman1953 | ACCURATE | Friedman shows that stabilisation policy can raise variance when it is poorly correlated with the disturbance. |
| 3 | §4.2 | Brainard's attenuation principle | brainard1967 | ACCURATE | Multiplier uncertainty calls for a smaller response. |
| 4 | §4.3 | Cournot adjustment with more than three firms | theocharis1960 | ACCURATE | Unstable for n>3 (neutral at n=3). Cited as an analogue. |
| 5 | §4.3 | step-size bounds in consensus | olfatisaber2007 | ACCURATE | Discrete-time consensus needs ε<1/Δ. |
| 6 | §4.4 | team-theoretic logic | radner1962 | ACCURATE | In quadratic teams, person-by-person optimal rules are team-optimal, which is what P6(c) uses. |
| 7 | §4.4 | "double counting" in distributed estimation | julier1997 | ACCURATE | Covariance intersection was motivated by divergence or overconfidence when correlated estimates are fused as if independent. |
| 8 | §4.6 | schismogenesis: "each party's behaviour provokes more of the opposite in the other … differences accelerate … track conflict" | bateson1935 | MINOR_DISTORTION | Bateson defines two forms: *symmetrical* (more of the same) and *complementary* (more of the opposite). The sentence describes only the complementary form. **Fix:** "…from Bateson's schismogenesis, in which (in its complementary form) each party's behaviour provokes more of the opposite in the other…" |
| 9 | §4.6 | polarisation process in couple therapy: change efforts entrench both positions | jacobson1996 | ACCURATE | The polarisation process is a core concept of IBCT: partners' efforts to change each other increase polarisation. |
| 10 | §4.6 | response-threshold models "in which specialisation is reinforced and becomes stable" | bonabeau1996 | MINOR_DISTORTION | Bonabeau et al. (1996) is the *fixed*-threshold model, with no reinforcement. Reinforcement is Theraulaz, Bonabeau & Deneubourg (1998), *Proc. R. Soc. B* 265, 327–332 (DOI to confirm: 10.1098/rspb.1998.0299). **Fix:** cite Theraulaz et al. 1998 for reinforcement, or reword: "in which differences in response thresholds, fixed or reinforced by experience, make specialisation stable". |
| 11 | §4.6 | same | beshers2001 | ACCURATE | The review covers both fixed and reinforced threshold models. |
| 12 | §4.6 | parallel integral controllers anchored by droop or leaky integration | simpsonporco2013 | ACCURATE | Droop-controlled inverters: synchronisation and proportional power sharing. |
| 13 | §4.6 | same | weitenberg2019 | ACCURATE | Proposes decentralised *leaky* integral control in place of pure decentralised integral control, which is not robust to measurement bias or noise. |
| 14 | §4.6 | same | tegling2019 | ACCURATE | Shows noise-driven variance and drift of distributed integral states. Note: it recommends aligning or centralising the integral states, not droop. It supports "the mathematics is familiar" but not the "anchor with droop" clause, which is covered by #12–13. |
| 15–18 | §5 | ODD protocol | grimm2006, grimm2010, grimm2020, railsback2019 | ACCURATE (×4) | |
| 19–20 | §5 | ABMs as generative explanation | epstein1999, epstein2008 | ACCURATE (×2) | Epstein 2008 is a general "why model" essay that stresses explanation. Acceptable. |
| 21 | §5 F8 | fathers' supportiveness mattered mainly when mothers' supportiveness was average or below | martin2010 | ACCURATE | Abstract (PubMed, doi:10.1037/a0018073): "fathers' supportiveness was associated with children's school readiness only when mothers scored average or below on supportiveness." |
| 22–23 | §6.2 | own cross-role inconsistency | sheldon1997, donahue1993 | ACCURATE (×2) | |
| 24 | §6.2 | how others perceive inconsistency | cialdini1995 | ACCURATE | The Preference for Consistency scale includes an "others' consistency" factor. It is a trait measure, so "how much people value consistency in others" would be more exact (optional). |
| 25 | §6.3 | staged good-cop/bad-cop routine fails respect and transparency, "so it remains manipulation" | noggle1996 | MINOR_DISTORTION | Noggle's account calls manipulation an attempt to make someone's beliefs, desires or emotions fall short of ideals. Transparency is not his criterion, and he does not discuss good cop/bad cop. **Fix:** "…so it remains manipulation on accounts that define manipulation as steering someone's beliefs or emotions away from what they would accept on reflection \citep{noggle1996}." |
| 26 | §6.3 | judging what another "needs" is paternalistic unless justified; consent | dworkin1972 | ACCURATE | |
| 27 | §6.3 | firmness = structure, not harshness | pinquart2017 | ACCURATE | Behavioural control is linked to fewer externalising problems; harsh and psychological control to more. |
| 28 | §6.3 | no coalition with the target against a caregiver | minuchin1974 | ACCURATE | Cross-generational coalitions. |
| 29 | §6.4 | people differ in reading accuracy and in bias when reading their own stance | sadler2003 | UNVERIFIABLE | I could not retrieve the abstract (PsycNet loads by script; Crossref has no abstract). The stage-2.5 note quotes "more trait dominant participants perceived themselves to act more dominantly than they actually did", which fits my recollection. **Fix:** the author should confirm this sentence against the paper's results section. |
| 30 | §6.4 | same (reading others) | engel2014 | ACCURATE | |
| 31–33 | §6.4 | a third party outside the primary caregiving relationship "may change stance at lower cost and is less likely to be drawn into coparenting conflict" | teubert2010, dubois2005, vandam2018 | MINOR_DISTORTION (×3) | The sources show that coparenting conflict harms child adjustment (Teubert) and that natural mentors are linked to better youth outcomes (DuBois; Van Dam). Neither shows that outsiders switch stance at lower cost or avoid the conflict. **Fix:** "Coparenting conflict is associated with poorer child adjustment \citep{teubert2010}, and natural mentors outside the family with better youth outcomes \citep{dubois2005,vandam2018}; a trusted third party may therefore be able to change stance at lower cost, a conjecture to test." |
| 34 | §6.4 | acceptance of limits partly depends on the limit's domain | smetana1994 | ACCURATE | Domain-dependent legitimacy, studied for *parental* authority. Extending it to friends is the author's inference, and the sentence presents it that way. |
| 35 | §6.4 | flexibility–adjustment link stronger in less individualistic samples | cheng2014 | ACCURATE | Abstract (PubMed, doi:10.1037/a0037913): "stronger in samples from countries lower (vs. higher) in individualism." |
| 36 | §6.4 | on one influential reading, Confucian tradition treats fitting conduct to relational context as central | ames2001 | ACCURATE | Hedged, and the text notes the debate. |
| 37 | §6.5 | stress buffering | cohen1985 | ACCURATE | |
| 38 | §6.5 | child effects | bell1968 | ACCURATE | |
| 39 | §6.5 | unpredictable caregiving signals linked to poorer cognitive development | davis2017 | ACCURATE | |
| 40 | §6.5 | "a caregiver may soften because someone else is firm" | hernandezleal2017 | MINOR_DISTORTION | This is a survey of multi-agent *learning* under non-stationarity, with nothing about caregivers. **Fix:** "…because someone else is firm, so that the helper faces a moving target, as in multi-agent learning \citep{hernandezleal2017}". Or cite family-systems or compensation evidence for the caregiver claim. |
| 41 | §6.5 | contrast as an alternative mechanism | hilty1993 | ACCURATE | The authors attribute black-hat/white-hat effectiveness partly to a contrast effect. |
| 42 | §7 | contingent tutoring failed a preregistered replication | smit2025 | ACCURATE | N=285; the effect of contingent instruction on independent performance did not replicate. |
| 43 | §7 | situational leadership has weak support | thompson2009 | ACCURATE | |
| 44–46 | §7 | evidence on parental compensation is observational | fletcher1999, martin2010, simons2007 | ACCURATE (×3) | All are survey or observational designs. |
| 47 | §7 | negotiation findings concern extraction | hilty1993 | ACCURATE | |
| 48 | App. A, P7 | log-concave density, so locally optimal quantiser is unique | kieffer1983 | ACCURATE | Title states exactly this (squared error is a convex weighting). |
| 49 | App. A, P7 | values for K=3,4 | max1960 | ACCURATE | Max's table gives 0.1902 and 0.1175; the paper has ≈0.190 and 0.117 (simulation gives 0.191 and 0.118). |
| 50 | App. B §1 | "variability without fit does not help" | cheng2014 | MINOR_DISTORTION | The meta-analysis found *small positive* effects for cross-situational variability and repertoire, and moderate effects for fit. **Fix:** "variability without fit helps less than fit \citep{cheng2014}". |
| 51 | App. B §1 | second adult's support matters most when the first's is low | martin2010 | ACCURATE | See #21. |

Recently added keys outside my section scope, checked on request: dixit1989 (§2, switching costs produce bands of inaction: hysteresis band, ACCURATE); hazan2007 (§2, logarithmic regret: ACCURATE); smetana1994 in §3 (the right to define need shifts toward the target with age, consistent with adolescents' expanding personal jurisdiction: ACCURATE); radner1962 and julier1997 in §2 (ACCURATE).

## TASK 2: Claims

Totals (40 claims: 34 high-impact, 6 sentinel): **SUPPORTED 33 · OVERSTATED 5 · UNSUPPORTED 2 · UNVERIFIABLE 0** (one provenance caveat, C23)

### High-impact claims

| ID | Claim (location) | Verdict | Evidence / softer wording |
|---|---|---|---|
| C1 | "ten propositions, most of them known results restated" (Abstract) | SUPPORTED | There are 10 propositions; P1–5 and P7–9 are textbook. |
| C2 | Novelty: as-if-alone helpers beat no helper **only when** n<2+τ²/σ² (Abstract, §4.4, §1) | SUPPORTED | Re-derived: the loss is below σ² iff k[nσ²+τ²(1+(n−1)ρ)]<2σ²; with k_s this gives the stated threshold. The threshold falls as ρ rises, so "only when n<2+τ²/σ²" is a correct necessary condition for every ρ∈[0,1]. Simulations (H2) match the formula within 1.0%; thresholds 4/3/2.5/2 for τ²/σ²=2. The novelty is hedged ("we did not find"); see the novelty search below. |
| C3 | "with independent misreadings, helpers who take each other into account reach the best group outcome without communicating" (Abstract) | OVERSTATED | P6(c) needs helpers to know n and the others' gain, i.e. already to be at equilibrium. Learning it by simultaneous best replies diverges for n≥2+τ²/σ². **Softer:** "helpers who know how many others are helping and use the equilibrium gain reach the best group outcome without further communication." |
| C4 | The best rule beats the best fixed stance (+0.019 [0.019, 0.020]) when reading is accurate, change is cheap or responsiveness pays, and the residual varies; the fixed stance wins under high noise or when trust punishes change (Abstract, §6.1, §8) | SUPPORTED | abm_main responsive/full/warm_moody +0.019 [0.019, 0.020]; maps (C19). |
| C5 | Global analysis: fixed stance significantly better in 52%, rule in 44% (Abstract, F4) | SUPPORTED | abm_global_retuned: share_fixed_sig 0.52, share_rule_sig 0.44, median −0.003; contingent 0.56/0.40, median −0.011. |
| C6 | As-if-alone caregivers over-correct; roles drift unless defaults are kept (Abstract, F7) | SUPPORTED | 3 as-if-alone agents, k=1: oscillation 0.80, loss 2.98; aware: 0.24 and 0.018. Drift: 24% extreme and 22% central (uniform gives 20/20); anchored: 8% and 49%. |
| C7 | P6(b) formula, threshold falling to 2 as ρ→1 | SUPPORTED | Algebra checked; at ρ=1 the threshold is (2σ²+2τ²)/(σ²+τ²)=2. |
| C8 | P6(c): the symmetric best-response equilibrium is k_c; repeated best responses converge iff n<2+τ²/σ² | SUPPORTED | FOC re-derived. The Jacobi iteration matrix has eigenvalues −(n−1)σ²/(σ²+τ²) and σ²/(σ²+τ²), so the "iff" holds from any start. The code (`mc_sim.py` l.597–608) uses simultaneous updates. |
| C9 | "helpers who *learn* it by replying to each other **in turns** over-correct beyond the same threshold" (§4.4 text after P6) | **UNSUPPORTED (wrong as worded)** | P6(c) and the code concern *simultaneous* replies. Replies *in turns* (one helper at a time) are Gauss–Seidel on the strictly convex common loss (Hessian 2(σ²11ᵀ+τ²I) is SPD), so they converge for every n. I checked this numerically: n=3, 5, 10 at τ²/σ²=1 all converge to k_c. Taking turns is in fact one of the paper's own remedies. **Fix:** "helpers who learn it by replying to each other simultaneously (each to the others' previous gains) over-correct beyond the same threshold; replying one at a time converges". Add "simultaneously" in the §6.1 sentence "helpers who find it by replying to each other over-correct when there are many of them". |
| C10 | "If each helper also supplied the mean residual m … bias (n−1)m … the threshold would fall to two or fewer whatever the noise; the agent-based test in Section 5 shows this" (§4.4) | **UNSUPPORTED (as stated)** | With bias (n−1)m the loss is (n−1)²‖m‖²+V(n). Against no helper (σ²+‖m‖², mean uncovered), n=2 gives ‖m‖²+V(2), which is always lower because V(2)<σ². So the threshold never falls to ≤2 under this reading. Against a σ² baseline the outcome depends on ‖m‖²/σ²: it holds for all noise only if ‖m‖²≳σ²/2. I checked numerically: with ‖m‖²=0.05, three helpers still beat the baseline at τ²/σ²=2 and 8. The ABM crowd test has **no zero-helper arm**, so it cannot show a threshold relative to no helper. It shows only that each added as-if-alone helper lowered competence (0.678→0.484→0.362→0.297). **Fix:** "…contributing (n−1)²‖m‖² to the loss, so each extra helper hurts once ‖m‖² exceeds the variance it removes (with ‖m‖²≥σ²/2, even a second helper hurts whatever the noise); in the agent-based test of Section 5 competence fell with every helper added." |
| C11 | "we did not find the threshold itself stated" (§4.4); "a corollary we did not find stated" (Abstract) | SUPPORTED | My own searches found no prior statement (see below). The hedge is appropriate. |
| C12 | The novelty claim rests on integration, the crowd corollary and the interpretive readings; equivalents may exist (§7) | SUPPORTED | |
| C13 | P8 numerical: band ≥ bound (b) in all 18 settings; far above when persistent (0.53 vs 0.125); equal within grid precision at ρ=0 | SUPPORTED | J_band_dp.json: 18/18 settings ≥ bound_b. At ρ=0: 0.125/0.5125/1.2625/0.1375 against 0.125/0.5/1.25/0.125, i.e. within one grid step of 0.0125. |
| C14 | Falsification criterion (§3) and "close to what happens across broad ranges, so we make no general claim"; F4 "by the criterion … do not support the middle cop as a general rule" | SUPPORTED | 52% vs 44% significant, median −0.003 (contingent 56/40). This is a bare majority, so "close to" is the right strength. The criterion is openly labelled as post hoc. |
| C15 | F1: modest margin; small compared with the friend/no-friend gap; contingent +0.015; fine grid +0.012; no trust dynamics +0.087 | SUPPORTED | All match the JSON and macros. |
| C16 | F1 causal reading: "what helps is supplying the right thing with a tuned gain, not varying or adding"; "differences between rules appear once trust and growth respond" | SUPPORTED | Controls: random 0.387, matched 0.342, plain 0.478, tuned 0.664. With no trust dynamics, plain/corrected/tuned are 0.683/0.670/0.687. |
| C17 | F2: the earlier negative result came from an untuned rule and a predictability-only trust model | SUPPORTED | Earlier model: corrected−bad −0.028, tuned +0.011. One-sided trust with full growth −0.018; responsive +0.019, contingent +0.015. |
| C18 | F3: best fixed role set by the co-actor; rule firmer next to a warm elder (1.093 vs 0.595); near tie warm-steady (+0.003); balanced +0.057/+0.051; competence ordering | SUPPORTED | Values check out. Directionally, moody > steady in both elder types, and the stern-frequency gradient appears in the map. |
| C19 | F4 maps: rule wins 11/20 (contingent 10/10); wins at zero penalty; at 0.05 loses with η_r=0 and wins with η_r≥0.03; loses throughout at 0.2; **"the rule wins up to a noise level of 0.30"**, fixed wins from 0.45 | OVERSTATED (one clause) | At τ=0.30, p_stern=0.15 the difference is +0.000 [−0.001, 0.002], a tie. **Softer:** "the rule wins or ties up to a noise level of 0.30". Everything else matches abm_maps.json, including the SRRC ordering (pen −0.56, trust0 +0.31, η_r +0.30, p_stern −0.27, τ −0.22, elder_s −0.21; all others ≤0.18). |
| C20 | F5: trust losses come from genuine reversals, not misreading (0.22/0.22/0.76); plain-rule trust < random; penalty variants | SUPPORTED | |
| C21 | F6: voice shrinks the advantage (0.007/0.003/0.003); softening used in 0.1% of periods and makes no difference; robustness variants | SUPPORTED | signed and signed_nocost both +0.019 with negc ≈0.08–0.09%. |
| C22 | F7 crowd test: "made things worse with every helper added … **because** each also supplied the mean residual"; aware helpers improved "because their noisy readings averaged out" | OVERSTATED (causal clause) | The numbers are right: 0.678→0.484→0.362→0.297; aware 0.695/0.702/0.706; τ=0.4 gives 0.338 vs 0.661. But no arm separates the mean double-supply from the gain effect. **Softer:** "…consistent with each also supplying the mean residual (Section 4.6); the runs do not separate this from the gain effect." |
| C23 | F8: the model reproduces Martin et al.'s pattern, "which was not used to build it" | SUPPORTED (with a caveat) | Pattern: +0.420 vs +0.086 competence; stress 1.815 vs −0.002. The source is accurate (#21). "Not used to build it" concerns development history and cannot be checked from the artefacts. The ODD is consistent with it. |
| C24 | §6.1: neither headline survives; the advantage is modest and shrinks with voice; the limits match P4, P8 and P3 | SUPPORTED | |
| C25 | §6.1: "helpers who find it by replying to each other over-correct when there are many of them" | SUPPORTED, with the same precision fix as C9 | True for simultaneous replies only. Add "simultaneously". |
| C26 | §6.2: the one-sided trust model treated rule-governed and random switching alike | SUPPORTED | Plain-rule trust 0.08 vs random 0.23 (it even penalised the rule more). |
| C27 | §6.3: the helper almost never softened demands, with or without costs | SUPPORTED | negc 0.08% and 0.09%. |
| C28 | §8 conclusion summary | SUPPORTED | Consistent with the propositions and C4/C5. |
| C29 | Prediction 3 model figures (0.80 vs 0.24) | SUPPORTED | |
| C30 | Prediction 4 / P10: drift grows like √t, is undirected and unrelated to conflict | SUPPORTED (model) | I_polarisation: 32.2 vs 32.4 at t=2000. |
| C31 | §4 opening: "**Every** proposition was checked numerically against a simulation of its own setting" | OVERSTATED | Table 4 and `mc_sim.py` cover P3–P10 only (experiments A–F, H, I, J). P1–P2 have no check. **Softer:** "Propositions 3–10 were checked numerically…; Propositions 1–2 are one-line identities." |
| C32 | P10 text: with bounded stances the split becomes roughly uniform | SUPPORTED | share_hist [94, 76, 81, 77, 88, 87]. |
| C33 | P9 reading: hindsight learner captures at most ρ² of the value | SUPPORTED | σ²−(1−ρ²)σ²=ρ²σ². |
| C34 | P6(d): noise lowers as-if-alone loss up to τ²/σ²=2n−3 | SUPPORTED | Derivative re-derived; H2 argmin 1/3/5 for n=2/3/4. |

### Sentinel sample (6 of ~60 remaining claims, randomly drawn)

| ID | Claim | Verdict | Note |
|---|---|---|---|
| S1 | §3 sibling example: m≈(0.11, 0.58), trΣ≈0.14, good cop 0.96, bad cop 0.20 | SUPPORTED | Recomputed: m=(0.105, 0.580), trΣ=0.144, 0.963, 0.203. |
| S2 | Table 4 P9: regret 24.55 (23.3–25.7) vs 24.24 | SUPPORTED | Theory: trΣ(1+H₉₉₉₉)=21.575, plus E‖m−x₁‖²=2.667 (m~U(−2,2)²), total 24.24. |
| S3 | Table 4 P7: D₁–D₄ = 1.001, 0.364, 0.191, 0.118 | SUPPORTED | Matches D_requisite_variety.json. |
| S4 | F6: most of the unmet-need loss came from over-support (0.092/0.150; 0.136/0.258; 0.283/0.313) | SUPPORTED | The best fixed stance is 53%, so "most" is only just true. |
| S5 | P4: "if the helper must estimate m, its loss rises by at most tr Cov(m̂)" | OVERSTATED (minor) | The proof needs m̂ unbiased (otherwise the bound is E‖m̂−m‖²) and ‖I−K‖≤1. The latter holds for symmetric 0⪯K⪯I and in 1-D, but not automatically for the non-symmetric K*=Σ(Σ+T)⁻¹ when Σ and T do not commute. **Softer:** "…rises by E‖(I−K)(m̂−m)‖², at most tr Cov(m̂) for an unbiased m̂ in one dimension or when Σ_r and T commute." |
| S6 | ODD §7 / F4: eleven parameters in the global analysis | SUPPORTED | srrc has 11 keys. |

## Novelty search: crowd threshold n<(2σ²+(1+ρ)τ²)/(σ²+ρτ²), or n<2+τ²/σ²

Searches covered: multiple agents responding as if alone to private noisy signals with an overreaction threshold; decentralised controllers double-counting a disturbance; single-agent shrinkage applied by several agents; team-optimal decentralised estimation (Afshari & Mahajan 2018); information-and-volatility (Angeletos–La'O type); crowded trades. **I found no explicit prior statement of either threshold.** The closest prior work, in order of formal closeness:

1. **Theocharis (1960); Fisher (1961, RES 28:125–135); Hahn (1962); Okuguchi (1964).** The convergence condition in P6(c) has exactly the Cournot best-response form. The slope is −(n−1)σ²/(σ²+τ²), which at τ²=σ² gives Theocharis's n<3. Fisher's increasing marginal cost plays the role of τ² and relaxes the bound. This is the closest *formal* antecedent, and it should be cited for P6(c) next to Radner.
2. **Radner (1962)**: k_c as the team optimum in a quadratic Gaussian team. This antecedent is for part (a)/(c), not (b).
3. **Julier & Uhlmann (1997)**: double counting under ignored correlation, the qualitative mechanism behind (b).
4. **Bradley et al. (2011), Shotgun parallel coordinate descent**: P coordinates updated in parallel, each "as if alone", diverge beyond P≈d/ρ(XᵀX)+1. A structural analogue in optimisation.
5. **Stein (2009, J. Finance, "Sophisticated investors and market efficiency")**: crowding, where arbitrageurs who cannot tell how many others are trading collectively overshoot. The closest *qualitative* economic statement of the as-if-alone problem.

Remark: part (b) is equivalent to "k_s<2k_c", i.e. the familiar rule that any gain in (0, 2×optimal) beats doing nothing (P4) applied to the group gain. This supports calling it a corollary. The specific n-threshold looks unstated as far as these searches reach, but it is elementary, and the "we did not find" hedge should stay.

## Required fixes (priority order)

1. **C9/C25:** change "in turns" to "simultaneously" (§4.4); add "simultaneously" in §6.1. Optionally note that one-at-a-time replies converge.
2. **C10:** rewrite the m-bias sentence in §4.4 (threshold depends on ‖m‖²/σ²; the ABM has no zero-helper arm).
3. **C3:** abstract: "helpers who know how many others are helping and use the equilibrium gain…".
4. **C31:** "Propositions 3–10 were checked numerically".
5. **C19:** "wins or ties up to 0.30". **C22:** soften "because each also supplied the mean residual". **S5:** qualify the m̂ bound.
6. Citations: #8 bateson1935 (complementary form); #10 bonabeau1996 (fixed threshold; add Theraulaz et al. 1998 for reinforcement); #25 noggle1996 (attribute to his account); #31–33 teubert/dubois/vandam (split fact from conjecture); #40 hernandezleal2017 (frame as analogy); #50 cheng2014 in ODD ("helps less", not "does not help"); #29 sadler2003 (author to confirm against the paper); consider adding Fisher 1961 at P6(c).
