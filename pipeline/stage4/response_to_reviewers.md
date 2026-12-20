# Response to Reviewers — Round 1

**Manuscript:** *Will the Real Cop Please Stand Up? A Formal and Agent-Based Theory of the Middle Cop* (revised; previously "… Notes Toward a Philosophy of the Middle Cop")
**Decision received:** Major Revision (all five reviewers).

We thank the reviewers. The three CRITICAL items changed the paper's main simulation result, and we report that change openly. Item numbers follow the author letter; roadmap IDs are in brackets. Locations refer to the revised `paper/main.tex` (section names) and the revised code (`pipeline/sim/mc_abm.py`, `mc_sim.py`, `make_numbers.py`). Every simulation number in the paper is generated from stored results by `make_numbers.py`.

## The three CRITICAL items

**DA-1 (crowd threshold models agents who ignore each other) [RR-25] — accepted.** Proposition 6 now (i) names the agents "as-if-alone" helpers and says they depart from the definition's intent; (ii) adds part (c): helpers who best-respond to the others' gains reach the team optimum k_c without communicating (Radner 1962), and repeated best-responding converges iff n < 2 + τ²/σ²; (iii) states all assumptions in the proposition (mean covered once, private misreadings with correlation ρ_ε, common gain, one-shot rule) and gives the threshold with correlated misreadings, (2σ²+(1+ρ_ε)τ²)/(σ²+ρ_ε τ²), which falls to 2 as ρ_ε→1; (iv) adds part (d), the "noise lowers loss up to τ²/σ² = 2n−3" result with derivation; (v) notes that if every helper also supplied the mean, the threshold falls to two or fewer. The Discussion now says the cure is awareness, not a coordination device. Checks: Table 4 (verification) and Fig. 1. In the multi-agent simulation, three as-if-alone helpers with full gains oscillate (unmet challenge changes sign in 84% of periods) and aware helpers do not (24%).

**DA-2 / R2-W1 (one-sided trust; warmth has no effect on growth) [RR-32, RR-33] — accepted; the main result reversed.** The simulation was rebuilt (`mc_abm.py`):
- three trust models — none; one-sided (the earlier model); responsive (main: trust also grows with responsiveness and falls with coldness when the target lacks support) — plus quadratic, threshold, reversal-only and unexplained-only change penalties, and decay [RR-32 a, b, d];
- two growth models — challenge-only (earlier) and main (stress slows growth, unmet support slows it, and support far beyond the need slows it) [RR-32 c];
- a two-way map of change penalty × responsiveness reward with both families re-tuned in every cell (Fig. 2), a map over reading noise × frequency of stern days, and a global Latin-hypercube sensitivity analysis over eleven parameters [RR-33].
Result: under the main model, the best rule beats the best fixed stance on the primary outcome (+0.019, 95% CI +0.019 to +0.020) and lowers stress; the advantage nearly vanishes next to a steady elder and reverses when changes cost more trust than responsiveness earns. The earlier negative finding is reproduced only for the preset policies under the earlier model and for one-sided trust with the new growth model. Abstract, Results, Discussion and Conclusion were rewritten accordingly.

## Item-by-item

| # | Item [RR] | Response | Where |
|---|---|---|---|
| 1 | Title [RR-1] | Retitled: "Will the Real Cop Please Stand Up? A Formal and Agent-Based Theory of the Middle Cop". | Title |
| 2 | Abstract [RR-2] | Rewritten and shortened (≈260 words): trust result stated for the implemented rules under named trust models; "mostly firm" dropped; crowd and drift sentences restated; best-fixed-role claim shown for four kinds of elder; "two balanced caregivers" claim removed (see 31). | Abstract |
| 3 | Signed stances [RR-3] | All three done. Negative challenge = softening the co-actor's demands; reconciled with the ethics rule (risk of undermining a co-parent); allowed in a simulation variant with strain on the friend–elder relation and triangulation stress. The tuned rule used it in 0.1% of periods and it made no difference, so we dropped it as a distinguishing contribution. | §3 sibling example; §5 Finding 6; §6.3; App. B |
| 4 | Contribution claims [RR-4] | Variance decomposition moved to the set-up as a standard identity and removed from the novelty claims; combined predictions added (signature × relational value × trust balance). | §1; §3 "Co-actors, residual and loss"; §6.6 |
| 5 | Psychology literature [RR-5] | Added optimal matching (Cutrona & Russell 1990), stress buffering (Cohen & Wills 1985), invisible support (Bolger et al. 2000), overprovision (Brock & Lawrence 2009), trust and responsiveness (Rempel et al. 1985; Reis 2012), multiple caretakers (van IJzendoorn et al. 1992), inconsistent discipline (Halgunseth et al. 2013), interparental child-rearing disagreement (Jouriles et al. 1991), counter-evidence on complementarity (Orford 1986). All references verified via Crossref/catalogues before citing. We did not add Thomas & Chess's goodness-of-fit, whose original edition we could not verify; optimal matching covers the same point. | §2.2–2.4 |
| 6 | Parents → siblings and friends [RR-6] | New paragraph on how far parental findings carry over; adolescents' domains of authority (Smetana & Asquith 1994). | §2.4 |
| 7 | Benevolent vs manipulative [RR-7] | Premises stated (respect for reasoning, transparency, who decides need); staged parental routine judged manipulative (Noggle 1996); openness test necessary, not sufficient; consent and voice added; paternalism (Dworkin 1972). | §2.5; §6.3 |
| 8a | Aristotle [RR-8] | Dispute acknowledged (Brown 1997); helper's act vs target's total distinguished (we claim the latter); trade book replaced by Hursthouse 1999 and Russell 2009. | §2.6 |
| 8b | Citations [RR-9] | Bekker numbers, Zhongyong ch. 2, Mencius 5B.1. The Annas and Snow paraphrases were removed or reduced to general citations because we could not check page numbers. | §2.6 |
| 8c | Yanzi precedent [RR-10] | Acknowledged in the Introduction, §2.6 and Table 1 (Durrant, Li & Schaberg 2016); novelty rests on formal results. | §1; §2.6; Table 1 |
| 8d | Situationism [RR-11] | Restated (morally irrelevant features); reply via Kamtekar (2004); question of following the rule under pressure left open; Fletcher removed. | §2.6 |
| 8e | Particularism [RR-12] | Strongest form stated; shared grief and united-front cases; default-principle reply (Väyrynen 2006); trust result noted as a defeating case. | §2.6 |
| 9 | Formal and simulation precedents [RR-13] | Response-threshold models (Bonabeau et al. 1996; Beshers & Fewell 2001); JASSS work on roles and trust (Duong & Grefenstette 2005; Will & Hegselmann 2008); double counting in distributed estimation (Julier & Uhlmann 1997). | §2.3; §2.7; Prop. 6 discussion |
| 10 | Table 1 [RR-14] | Footnote with filling rules; rows for optimal matching, response-threshold models and Yanzi (optional S4 also done). | Table 1 |
| 11 | Two axes [RR-15] | New Table 2 (construct, poles, measures); challenge ≠ dominance stated; autonomy-support axis discussed; "harsh" → "stern" in the Introduction. | §3 |
| 12 | Need [RR-16] | Operational definitions and who decides; bias added to Prop. 4 and to the simulation (biased readings of support or challenge); shared misreadings in Prop. 6(b). | §3 "Need"; Prop. 4; Prop. 6; §5 Finding 6 |
| 13 | Additivity [RR-17] | Weighted contributions in the analytic remark (W⁻¹ r); simulation variant with the friend's support weighted 0.6 (rule still ahead, +0.022). | §4 last subsection; §5 Finding 6 |
| 14 | Symmetric penalty [RR-18] | Stated as a simplification; evidence for costs of excess support cited; the simulation's growth function penalises under-support more than over-support; variants with no and doubled over-support cost reported. | §3; §5 Finding 6; App. B |
| 15 | Costs to others [RR-19] | New paragraph on helpers' and co-actors' costs, including gendered emotional labour (Hochschild 1983); strain cost modelled in the signed variant (optional S5 partly). | §3 |
| 16 | One definition [RR-20] | Definition 1 now defines a rule family (level and incremental forms, K ≻ 0, allowed add-ons, K = 0 excluded); Table 3 shows which agent each result concerns; falsification criterion stated in advance. | §3; Table 3 |
| 17 | Target's voice [RR-21] | Target support-seeking variant added: the rule's advantage shrinks from +0.019 to about +0.003–0.007; age-shift of the right to define need and adolescents' acceptance of limits discussed. | §3; §5 Finding 6; §6.4 |
| 18 | Labels, figure, table [RR-22] | Analytic checks consolidated in Table 4 and Fig. 1; matched-input and balanced-elder conditions in Table 5; old sensitivity table replaced. | §4; §5 |
| 19 | Small fixes [RR-23, 24, 26, 27] | Negotiation result called an analogy; "can capture at most ρ²"; estimating the mean added to Prop. 4; noise result (2n−3) with derivation; d-dimensional claim removed, distribution dependence stated. | §4 |
| 20 | Crowd threshold [RR-25] | See DA-1 above. | Prop. 6 |
| 21 | Band of inaction [RR-28] | Option 2: (b) stated as a property of switch-and-hold strategies; value iteration over 18 settings shows the optimal threshold is a band at or above the bound (b) in 18/18; tie case fixed (strict inequality, "there is an optimal policy"); relation to Experiment E explained. | Prop. 8; Table 4; App. A |
| 22 | Role polarisation [RR-29] | Renamed "role drift"; bounded long-run split reported (shares roughly uniform: 20% beyond 90% for one caregiver, as uniform implies); Bateson's schismogenesis cited and the distinguishing pattern stated; Prediction 4 restated. We did not cite a couple-therapy source we could not verify. | Prop. 10; §5 Finding 7; §6.6 |
| 23 | Multi-agent simulation [RR-30] | Parent + elder (adaptive, bounded, with defaults) + friend; crowding and drift tested there; formula checks shrunk to one table and one figure. | §5 Design, Finding 7; Table 4; Fig. 1, Fig. 3 |
| 24 | Outcomes [RR-31] | Primary outcome declared (competence averaged over the run); policy-dependence of need stated; stress as a measure that does not move with the need. | §5 Design |
| 25 | Trust and warmth [RR-32] | See DA-2 / R2-W1 above. | §5 |
| 26 | Sensitivity [RR-33] | Penalty × responsiveness map; noise × stern-frequency map; global sensitivity; tuned band discussed relative to noise; 0.05 was chosen before trust results were seen, but its trust model was later revised (stated). | §5 Finding 4; App. B |
| 27 | Fair benchmark [RR-34] | Both families tuned with comparable budgets (169 vs 160 configurations), same replications and run length (600 periods), evaluated on fresh replications with common random numbers; trade-off clouds (Fig. 4); preset comparison (corrected rule vs bad cop) reported; ranges widened and checked so tuned settings do not sit at grid edges. | §5 Design; Findings 1, 9; Table 5 |
| 28 | Rename "wise" [RR-35] | Now "corrected rule (preset)"; tuned rules called "best rule". | §5 |
| 29 | Statistics [RR-36] | Common random numbers; paired differences with 95% CIs; claims softened where intervals overlap. | Tables 5 and 6; §5 |
| 30 | Findings 1–3 [RR-37–39] | Plain, corrected and tuned rules compared without trust dynamics; competence and stress lead; trust losses decomposed (stern-day reversals, not noise); "on both measures" qualified. The earlier Finding 2 explanation (overshooting) was removed with the old model. | §5 Findings 1–3, 5 |
| 31 | Finding 5 [RR-40] | Friend's stance optimised next to every elder; 2×2 elder design; balanced elder's lack of stern days now explicit; the earlier claim is reported as partly a moody-vs-steady comparison. | §5 Finding 3; Table 5; App. B |
| 32 | Conclusion [RR-41] | Middle cop kept as a rule; trust result stated as a limit; judgement above the rule stated as a separate normative claim; fragile-relationship advice removed. | §6.1; §8 |
| 33 | Consistency [RR-42] | Reply to situationism presented as conceptual; "responsiveness to the right reason, anchored by a default"; own vs perceived inconsistency separated; within-situation variation from misreading acknowledged; explained switching as a hypothesis. | §6.2 |
| 34 | Implications and culture [RR-43, 44] | Family advice removed; culture as a hypothesis with a named moderator; Confucian claim hedged as one reading. | §6.4 |
| 35 | Rivals, predictions, study [RR-46] | Stress buffering, target seeking, child effects (Bell 1968), consistency as a value (Davis et al. 2017), strategic co-actors, contrast, selection; unique prediction ("firmer next to a warm caregiver") stated and shown in the model (mean challenge 1.09 vs 0.60); numerical forms for crowding and drift; a three-person lab task measuring target outcomes. | §6.5–6.6 |
| 36 | Code [RR-48] | Code, results, sensitivity scripts, seeds and the archived earlier simulation (`mc_sim_v1_pre_integrity.py`; earlier ABM in `mc_sim.py`, experiment G) are ready for deposit. **Pending author action:** the public archive and DOI will be added when the repository is created. The journal's current code policy is to be confirmed by the author. | Declarations |
| 37 | Model description [RR-49] | Full ODD element list with "none" where applicable; independent empirical pattern (Martin et al. 2010) reproduced (friend's effect on competence 0.42 at low elder support vs 0.09 at high). | App. B; §5 Finding 8 |
| S1 | Philosophical links [RR-45, optional] | Not added: we could not verify the suggested sources within this revision; "second-best" is now used in its plain sense only. | — |
| S2 | Further alternatives [RR-47, optional] | Added: co-actors' awareness as a remedy (Prop. 6c), contrast effects, selection effects. Not added: rupture and repair (left for future work). | Prop. 6; §6.5 |
| S3 | Philosophical subtitle [optional] | Declined in favour of item 1 (author's choice). | Title |
| S4 | Classical-precedents row | Done (Yanzi row). | Table 1 |
| S5 | Model helper costs | Partly (strain cost in the signed variant). | §5; App. B |
| S6 | Population model; non-Gaussian verification | Not done; noted as future work. | §7 |
| S7 | Moment-by-moment measurement | Added to the proposed study. | §6.6 |

## Answers to the reviewers' questions (selected)

1. **Same tuning budget, still losing?** No: under responsive trust the tuned rule wins; under one-sided trust with support-sensitive growth the tuned fixed stance wins (Table 6).
2. **Was 0.05 fixed in advance?** Yes, before any trust results, but the trust model was later revised; the tipping point depends on the responsiveness reward (Fig. 2).
3. **Source of trust loss?** Genuine role reversals on stern days (trust 0.22 with and without noise; 0.76 without stern days, one-sided model).
4. **Primary outcome?** Competence averaged over the run; stress and loss are secondary.
5–6. **Why did warmth not build trust / affect growth?** It was a modelling omission; both now enter the main model.
7–8. **Grid edges; 300 vs 600 periods; balanced elder not optimised?** Ranges widened, same run length for search and evaluation, optimised next to every elder.
9. **Penalty on explained changes?** The "unexplained-only" variant penalises only changes not matched by a change in the reading; the rule wins (+0.043).
10. **Third axis?** Discussed; not simulated.
11. **Earlier corrected rule?** Reported as "corrected rule (preset)" and archived.
12. **Code DOI?** Pending repository creation (see item 36).
13. **Two or more adaptive caregivers?** Yes (Finding 7).
14. **Optimal band proof?** Numerical evidence only (Prop. 8 and Table 4).
15. **Who supplies the mean in the crowd threshold?** The co-actors or one designated helper; if every helper also supplies it, the threshold falls to two or fewer.
16. **Correlated misreadings?** Threshold falls toward two (Prop. 6b).
17. **Which update rule?** Table 3; drift survives in the incremental form with gain below one.
18. **Negative challenge?** Softening a co-actor's demands; rarely used and dropped as a distinguishing feature.
19. **Measuring need?** §3; the target's preference counts increasingly with age.
20. **Distinguishing pattern?** "Firmer next to a warm caregiver", which stress buffering and target seeking do not predict.
21. **Drift vs schismogenesis?** Drift grows like √t in a random direction unrelated to conflict; escalation accelerates and tracks conflict.
22. **Why accept limits from a friend?** Trust earned through responsiveness, and the domain of the limit (Smetana & Asquith 1994).
23. **Rule or judgement?** A rule; judgement above the rule is a separate normative claim.
24. **Zero gain; floors?** Zero gain excluded; floors and effective aim are allowed add-ons.
25. **Shared grief / united front?** Default-principle reply (§2.6).
26. **Mixed view?** Accepted: responsiveness to the right reason, anchored by a default.
27. **Yanzi?** Acknowledged; the middle cop differs in being formalised and tested, not in the idea.
28. **Openness test?** Necessary, not sufficient; a staged routine is still manipulation.
29. **Duty or supererogation?** Left open (§6.4).
30. **Calibrated gain as the main philosophical payoff?** Noted in §6.1; not developed further.
31. **Is the helper's own act intermediate?** No; we claim only that the target's total is (§2.6).

## Changes we did not make, and why
- Optional philosophical links (S1), population-level network model (S6), third simulated axis, couple-therapy citation, Thomas & Chess goodness-of-fit: not added, mainly because we could not verify sources within this revision or because they widen scope.
- Code DOI: awaiting the author's repository.
