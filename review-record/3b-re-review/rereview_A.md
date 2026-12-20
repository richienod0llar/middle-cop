# Stage 3′ Verification Re-review — Reviewer A

**Scope:** Revision Roadmap items RR-1 … RR-27 (author-letter items 1–20; RR-23, RR-24, RR-26, RR-27 = letter item 19; RR-25 = letter item 20).
**Reviewer status:** independent of the manuscript author and of the round-1 panel. Same model family (Claude) as the round-1 panel and the author pipeline, so not an independent error process.
**Inputs:** `pipeline/stage3/editorial_decision_package.md` (roadmap), `pipeline/stage3/author_letter.md` (App. B map), `pipeline/stage3/review_seat*.md`, `pipeline/stage4/main_v2_pre_revision.tex` (original), `paper/main.tex` + `paper/numbers.tex` + `paper/references.tex` (revised), `pipeline/sim/*.py` + `pipeline/sim/results/`, and, only in Phase 2B, `pipeline/stage4/response_to_reviewers.md`.
**Order of work:** Phase 1 was written into this file before the revised manuscript or the response letter was opened. Phase 2A used the manuscripts and code only. Phase 2B opened the response letter last.

---

## PHASE 1 — Resolution criteria (written from the roadmap and round-1 reports only)

Each criterion is concrete and checkable. "Must" items are needed for RESOLVED; if only some are met the item is PARTIALLY RESOLVED; an explicit reasoned decision not to do a required part counts as DISAGREEMENT-JUSTIFIED only if the paper itself states the reason.

| ID | Source | Criteria for RESOLVED |
|---|---|---|
| RR-1 | EIC-W8, R3-W11, DA-18 | (a) Title/subtitle no longer claims "a Philosophy (of the Middle Cop)"; (b) title or subtitle names the model/method (e.g., complementary role-taking / residual best response, analytic results, ABM). A playful main title may stay. Alternative path: a stand-alone philosophy section answering RR-7, RR-10–12, RR-42. |
| RR-2 | EIC-W9, R1-W5 + abstract parts of DA-1, R1-W2, DA-2, R2-W1, DA-4, DA-9, R1-W12 | (i) "Two balanced caregivers outperform…" is qualified to the condition(s) where shown, or restated per RR-40; (ii) trust result attributed to the *implemented heuristics* under the stated trust dynamics; "mostly firm" dropped unless the revised trust variants support it; (iii) crowd-threshold sentence restated per RR-25 (as-if-alone/unaware, independence, mean supplied once); (iv) polarisation restated per RR-29 (drift / not pinned down); (v) "best fixed role is set by the co-actor" not presented as a simulation finding unless ≥2 elder profiles shown; (vi) abstract shorter than original (original word count to be measured; EIC target ≈330 words). Every abstract number must match numbers.tex. |
| RR-3 | DA-7, R2-W7, R3-W8(iv), R2-W2(iv) | Path (a): §1 contributions, Table 1 and §4.1 no longer present signed stance as distinguishing; text says negative stances are not simulated. Path (b): psychological definition of negative challenge; §6.3 reconciles it with the anti-coalition safeguard; an ABM condition with negative stances plus a coalition/relationship cost is reported with results traceable to code. |
| RR-4 | EIC-W7, DA-12 | (a) tr Cov(θ−b) decomposition removed from the contribution list and from the §7 novelty sentence (moved to setup/interpretation); (b) at least one named, testable prediction explicitly attributed to the *combination* of results that does not follow from any single proposition (e.g., joint dependence of optimal designation on τ²/σ² and the trust penalty). |
| RR-5 | R2-W3, R2-W5, DA-17 | Discussed (not just cited): goodness of fit (Thomas & Chess); optimal matching (Cutrona & Russell); stress buffering (Cohen & Wills); invisible support (Bolger et al.); trust components / perceived responsiveness (Rempel et al.; Reis et al.); multiple-attachment hierarchies; inconsistent discipline / parental disagreement (Frick; Block); counter-evidence on complementarity (Orford; Sadler et al.). §2.2 no longer presents complementarity as settled. A paragraph treats inconsistent discipline as the strongest empirical case against a switching third party. All new references must exist and support the sentence. |
| RR-6 | R2-W10 | A scope paragraph states conditions for generalising from mother–father coparenting to sibling/friend/mentor triads (authority, obligation, permanence), using the sibling/mentoring sources already cited; "caregivers" in Prop 10 is reconciled. |
| RR-7 | R3-W8, R2-W9 | (a) Explicit premises for benevolent vs extractive (rational agency, transparency, whose conception of need governs); (b) staged benevolent good-cop/bad-cop routine (Noggle manipulation) addressed as counter-example; (c) publicity test's status (necessary / sufficient) stated with reason; (d) §6.3 safeguards include the target's consent and voice. |
| RR-8 | R3-W7(b)(c) | (a) "Relative to us" dispute flagged with a citation (Brown 1997 or equivalent); Milo/trainer third-party structure noted; (b) paragraph distinguishing (i) agent's act intermediate vs (ii) target's total at optimum, and stating which the paper claims; (c) Schwartz & Sharpe no longer the authority for phronesis (NE VI + scholarly sources instead). Also: quantitative symmetric reading stated as modelling idealisation (overlaps RR-18). |
| RR-9 | R3-W14 | Aristotle cited with Bekker numbers; Zhongyong with chapter numbers; Mengzi with book/chapter (5B1, etc.); Annas and Snow paraphrases page-cited; Annas wording checked (paraphrase not presented as a quotation unless verbatim). |
| RR-10 | R3-W6 | Yanzi *he/tong* stew passage (*Zuozhuan*, Duke Zhao 20) cited and discussed as a direct precedent for a co-actor-conditioned, signed corrective; the §2.5 claim "Neither text…" no longer implies classical novelty; novelty relocated to formal/structural consequences. (Mengzi 7A26, Analects 11.22, Plutarch: "consider" — optional.) |
| RR-11 | R3-W4, R3-W9 | (a) Situationist challenge restated as sensitivity to morally *irrelevant* features; (b) reply that the rule tracks a morally relevant feature, citing Kamtekar (2004); (c) agent-level worry (can people follow the rule under situational pressure?) discussed and linked to §2.2 complementarity pull and to bias in the reading; (d) Slingerland (2011) engaged; (e) Fletcher removed from the situationism sentence or separated as normative situation-sensitivity; (f) Kupperman repositioned. |
| RR-12 | R3-W3 | A paragraph/subsection with (i) Dancy's holism in its strongest form; (ii) counter-cases to the rule's fixed valence (shared grief; united adult front; θ depends on b); (iii) generalist reply (Ross prima facie duties; default/hedged principles); (iv) trust result read as an instance where the rule's valence flips. |
| RR-13 | EIC-W6, R1-W2 (lit.) | (a) Positioning paragraph vs response-threshold / task-allocation models (Bonabeau et al. 1996; Theraulaz et al. 1998; Beshers & Fewell 2001) with the stated contrast (drift from noise vs threshold reinforcement); (b) social-simulation (JASSS etc.) work on trust and role emergence cited; (c) §4.4 or §2.6 reports the data-fusion double-counting search and how it bears on Prop 6(b) novelty. New citations must be real and relevant. |
| RR-14 | R2-W12, DA-17 | Table 1 footnote with operational coding criteria for each column and a one-line justification for each ✓ cell; a row for optimal matching of support. (Classical-precedents row optional.) |
| RR-15 | R2-W2 | (a) Mapping table: each axis, pole definitions, parenting construct + measure, circumplex octant, meaning of negative values; (b) explicit statement that the vertical axis is structure/demandingness, not dominance; circumplex claim dropped or qualified; (c) d = 3 extension with autonomy support discussed; (d) "harsh" no longer used for high-challenge co-actors in §1. |
| RR-16 | R2-W3, DA-10, R3-W8(iii), R3-W4 (bias), R1-W2(i) | (a) Operational definition + measurement route for "need"; (b) statement of whose conception governs; (c) bias term and correlated-noise case in closed form (§4.2 or appendix) with effect on the value of adaptation; (d) an ABM condition with biased or correlated readings reported, traceable to code and numbers.tex. |
| RR-17 | DA-5, R2-W3(b) | Either an evidence-based substitutability argument with sources, or provider weights (b = Σw_j x_j; S = Σ w_j s_j) with a statement of which propositions change. |
| RR-18 | R2-W4, R3-W7(a) | Either new citations that actually support penalising excess on each axis (e.g., support overprovision — Brock & Lawrence 2009; overparenting) replace the authoritative-parenting justification, or an asymmetric-loss variant is reported; plus explicit statement that the symmetric quantitative need is a modelling idealisation, not Aristotle exegesis. |
| RR-19 | DA-6, R2-W9 | A paragraph on costs to the middle cop (emotional labour, role strain, friendship with co-actor) and co-actors (authority softened, blame at the polarised pole), including the gendered distribution of compensatory roles. (Per-agent cost term optional.) |
| RR-20 | R3-W2, DA-8, R1-W6, EIC-W4 | (a) One definition used consistently; (b) rule-*family* statement with admissible components (residual reading; gain bounded away from 0 so K=0 does not nest fixed roles; optional band; optional relational constraints) and each ABM policy classified; (c) a table mapping each proposition to its agent model (perceptive/reactive; level/incremental; aware/unaware); (d) a pre-stated criterion for what would count against the *construct* rather than an implementation. |
| RR-21 | R2-W9, DA-10, DA-IA#3 | (a) An ABM condition with at least one target-agency mechanism (legitimacy weights by domain/source; stated preference in loss; or target seeks missing input) and a report of whether the middle cop is still needed, traceable to code/numbers; (b) §6 discusses developmental stage and the legitimacy of a non-parent friend. |
| RR-22 | EIC-W13 | (a) Experiment labels sequential in order of appearance; (b) ABM figure includes matched-input and balanced-elder conditions or explains their absence; (c) Table 3 "Best fixed stance" column filled or explained for penalty rows, with statement whether re-optimised per p. |
| RR-23 | R2-W11 | Hilty & Carnevale comparison presented as an analogy or dropped; no longer a "formal counterpart". |
| RR-24 | R1-W9 | "Captures ρ²" reworded to "can capture at most"; a sentence on the plug-in case (estimated m, σ²) or an adaptive-filtering citation; Prop 4's "never worse" scoped to known m (or plug-in caveat). |
| RR-25 | DA-1, R1-W2 | (a) Prop 6(b) agents labelled "as-if-alone"/"unaware" with explicit statement that this departs from Def. 1; (b) Bayes–Nash corollary with proof showing aware agents reach k_c without communication; (c) Prop 6 itself states all four scope conditions: independent noise, mean residual already supplied exactly once, common gain, static rule; (d) abstract carries the same scope; (e) ρ_ε generalisation and mean-duplication term given; (f) "noise protects against crowding" qualified to independent noise; (g) "uncoordinated" replaced or defined; (h) §6.1 no longer says a coordination device is needed; (i) Prediction 3 restated in terms of as-if-alone beliefs; (j) §7 consistent. Math in proofs must be correct. |
| RR-26 | DA-13 | Sentence "each still does worse than it would with a clearer reading" replaced by: for n ≥ 2, added noise lowers group loss until τ²/σ² = 2n−3; derivative given in App. A (check: dL/dt ∝ n(3+t−2n)). |
| RR-27 | R1-W8 | Sentence after Prop 7 on d dimensions carries (a) the Gaussian qualifier; (b) a proof or citation; (c) a note that the result is distribution-dependent (two-point residual removed fully by two modes). |

---

## PHASE 2A — Evidence (revised manuscript, original manuscript, code; response letter NOT yet opened)

Line numbers are for `paper/main.tex` (revised) unless marked "orig." (= `pipeline/stage4/main_v2_pre_revision.tex`). Macro values were resolved from `paper/numbers.tex`. I also checked that every macro used in `main.tex` is defined, that every `\cite` key has a `\bibitem` (and vice versa), and that `main.pdf` has no "??" references.

### Verdicts per item

**RR-1 (Title): RESOLVED.** l. 29–30: "Will the Real Cop Please Stand Up? / A Formal and Agent-Based Theory of the Middle Cop". The word "Philosophy" is gone and the subtitle names the method (formal plus ABM). The keyword "practical wisdom" was also dropped (l. 41). §2.5 is kept as motivation (path (a) of R3-W11).

**RR-2 (Abstract): PARTIALLY RESOLVED.** Checked against (i)–(vi), l. 39:
- (i) The "two balanced caregivers outperform…" claim is removed. The 2×2 elder design is in Table 5 / Finding 3. ✓ But the sentence that replaces it, "the gain grows with the co-actor's variability and nearly vanishes next to a steady caregiver", is **contradicted by the paper's own numbers**: next to a *balanced, steady* elder the paired advantage is `\MRespFullBSDiffAuc` = +0.051, almost as large as next to the balanced, moody elder (+0.057). It "nearly vanishes" only next to the *warm*, steady elder (+0.003). See NEW-1.
- (ii) "Mostly firm" is dropped. The trust result is stated for "the best middle-cop rule" under "the main model", with the reversal condition given. ✓ However, "It reverses … as in the earlier one-sided trust model" is ambiguous. Under the *earlier model* (one-sided trust with challenge-only growth) the tuned rule *wins* (`\MOneChWMDiffAuc` = +0.011). The reversal happens only for one-sided trust combined with the new growth model (`\MOneFullWMDiffAuc` = −0.018). See NEW-9.
- (iii) The crowd sentence now says "as if they were the only helper", gives the correlated-noise direction, and gives the aware-helper result. ✓ (partly). It still omits the "mean already supplied once" and static-rule scope that the roadmap asked to put in the abstract. "Helpers who take each other into account reach the best group outcome without communicating" leaves out the convergence caveat of Prop 6(c) (NEW-2).
- (iv) Polarisation is restated as "roles drift apart unless each keeps a default style". ✓
- (v) "Best fixed role is set by the co-actor" is no longer in the abstract. In the body it is shown for four elder profiles (Finding 3, l. 401). ✓
- (vi) The abstract is shorter: about 298 words in the original against about 277 now (`wc` after stripping TeX commands). ✓
- New loose wording: "aware helpers do not [oscillate]". In fact they oscillate in 24% of periods, against 79% for as-if-alone helpers and about 20% for a single adaptive helper (NEW-10).
- **Residual:** fix the steady-caregiver clause, clarify which one-sided model reverses, add the mean-once scope (a few words), and add the convergence caveat.

**RR-3 (Signed stance): RESOLVED (path (a), plus a test).**
- §1 contributions (l. 57–62) no longer mention signed stances.
- Table 1's column is now "Two axes, warmth and demand" (l. 118), where the original read "Signed stance, two axes".
- The original §4.1 sentence "What is new about the stance space is that the residual can have either sign" is gone.
- The sibling example (l. 198) treats negative challenge as "an option with costs".
- Finding 6 (l. 414) reports a signed variant (`mc_abm.py` l. 363: `cmin=-0.4, strain_k=0.1, tri=0.1`). The tuned rule used negative challenge in `\VSignedNeg` = 0.1% of periods. The paired difference is `\VSigned` = +0.019, identical to the main model. The paper states "we drop it as a distinguishing feature".
- §6.3 (l. 452) links this to the anti-coalition safeguard.
- Minor: the psychological definition is still only "softening the elder's demands". The "strain" cost is implemented as a further cut to the elder's effective challenge, not as a cost to the relationship (NEW-12).

**RR-4 (Contribution claims): PARTIALLY RESOLVED.**
- (a) ✓ The decomposition is now "A standard identity follows" in §3 (l. 163). It is absent from the contribution list (l. 57–62) and from the novelty sentence in Limitations (l. 482).
- (b) ✗ Contribution 4 (l. 61) promises "Predictions that only the combination of results makes, including … a third party following the rule becomes firmer next to a warm caregiver, and its value grows with the caregiver's variability". "Firmer next to a warm caregiver" follows from Prop 1 alone. "Value grows with variability" follows from Prop 3 alone. §6.6 (l. 466–471) labels Prediction 1 "unique to the middle cop", which means unique against *rival accounts*, not unique to the *combination of propositions*. No prediction is shown to need two or more results jointly. (The penalty × responsiveness winner map, Fig. 2, would be a natural candidate, but it is not presented that way.)
- **Residual:** name one prediction and say why no single proposition implies it, or reword contribution 4 to "predictions that separate the middle cop from rival accounts".

**RR-5 (Psychology literature): PARTIALLY RESOLVED.**
- Added and discussed (§2.2, l. 78; §2.3, l. 82; §2.4, l. 86–88):
  - optimal matching (Cutrona & Russell 1990), also as a Table 1 row;
  - stress buffering (Cohen & Wills 1985);
  - invisible support (Bolger et al. 2000);
  - overprovision (Brock & Lawrence 2009);
  - trust and responsiveness (Rempel et al. 1985; Reis 2012);
  - multiple attachment figures (van IJzendoorn et al. 1992; real, checked);
  - inconsistent discipline (Halgunseth et al. 2013; real, J Fam Psych 27(2) 293–302; it supports "inconsistent discipline predicts adolescent problem behaviour");
  - parental disagreement (Jouriles et al. 1991);
  - counter-evidence on complementarity (Orford 1986).
- §2.3 now says "the evidence for these rules is mixed". ✓
- l. 86 says inconsistency is "the strongest empirical case against a switching third party, and our model has to price it". ✓ This is a sentence, not a paragraph.
- **Missing:** goodness of fit (Thomas & Chess) is absent. **Residual:** add it, or give a reason in the paper.

**RR-6 (Parents → siblings/friends): RESOLVED.** l. 88: "Most of this evidence concerns mothers and fathers … the parental findings carry over only partly." It uses domains of authority (Smetana & Asquith 1994) and the sibling and mentor sources already cited. Permanence and obligation are not discussed explicitly. This is minor.

**RR-7 (Benevolent vs manipulative): RESOLVED.** §2.4 (l. 94) and §6.3 (l. 452) contain:
- the premises (respect for the target's reasoning, transparency, who decides need);
- the staged parental routine judged manipulative (Noggle 1996);
- "The openness test … is therefore necessary, not sufficient";
- consent and voice added, with paternalism tied to Dworkin (1972).

**RR-8 (Aristotle): RESOLVED.**
- The dispute is flagged with a citation (Brown 1997, Phronesis 42; real).
- The paragraph separating the helper's act from the target's total says the paper makes the second claim (l. 98).
- Schwartz & Sharpe is replaced by Russell 2009 and Hursthouse 1999.
- Minor: the Milo/trainer third-party structure is not noted (the trainer passage was in fact removed). NE VI is not cited directly.

**RR-9 (Classical loci): RESOLVED.**
- NE II.6 is cited at 1106a26–b7 and 1106b21–23, *Zhongyong* at ch. 2 and *Mengzi* at 5B.1.
- The Annas paraphrase and citation are removed (annas2011 is no longer cited).
- Snow is cited only for a general "related point", so no page is needed.

**RR-10 (Yanzi precedent): RESOLVED.**
- The Yanzi *he/tong* stew passage is cited in §1 (l. 54), §2.5 (l. 100) and a Table 1 row (Durrant, Li & Schaberg 2016).
- The original "Neither text explicitly…" sentence is gone.
- l. 100: "We therefore rest any claim to novelty on the formal and simulated results, not on the idea."

**RR-11 (Situationism): PARTIALLY RESOLVED.** The roadmap acceptance checks are met; two required sub-parts are missing.
- (a) The challenge is restated as being about morally *irrelevant* features. ✓
- (b) Kamtekar (2004) is cited. ✓
- (c) The agent-level worry is stated ("Whether real people can follow such a rule under situational pressure is an empirical question"). ✓ It is not linked to the §2.3 complementarity pull or to bias in the reading.
- (d) Slingerland (2011) is absent. ✗
- (e) Fletcher is removed. ✓
- (f) Kupperman is removed rather than repositioned. Acceptable.
- **Residual (minor):** add the Slingerland engagement and the one-sentence link to the complementarity pull and the bias term (now in Prop 4).

**RR-12 (Particularism): RESOLVED (minor residual).** l. 102 contains:
- holism stated: "a feature that counts in favour … in one context can count against it in another";
- two counter-cases (shared grief, a united front);
- the default-principle reply (Väyrynen 2006; real, Ethics 116);
- the trust result as a defeating case.

The θ-depends-on-b counter-case and the Rossian reply are absent. The treatment is three sentences.

**RR-13 (Formal/simulation precedents): PARTIALLY RESOLVED.**
- (a) Response-threshold models are cited (Bonabeau et al. 1996; Beshers & Fewell 2001, l. 82; Table 1 row). The required **contrast (drift from noise vs threshold reinforcement) is not stated**. l. 82 only says these models do not concern a warmth–firmness stance toward one person. The Prop 10 discussion contrasts drift with schismogenesis, not with threshold reinforcement.
- (b) JASSS work is cited (Duong & Grefenstette 2005, real and on point). Will & Hegselmann 2008 is real but is a *failed replication* of Macy & Sato's trust model, which is a weak basis for "have studied how roles and trust emerge" (NEW-11).
- (c) The double-counting search is reported (l. 106, l. 262, citing Julier & Uhlmann 1997). The analogy is loose: double counting in fusion comes from unknown correlations, whereas here the action is duplicated. It is acceptable as an "analogous" remark.
- **Residual:** one sentence on threshold reinforcement vs noise-driven drift, and a stronger JASSS trust citation.

**RR-14 (Table 1): RESOLVED (minor residual).** The coding-rule footnote is present (l. 136), the optimal-matching row is present, and the optional classical row (Yanzi) was added. The rules are generic with a few worked examples. There is no one-line justification for each ✓ cell.

**RR-15 (Two axes): RESOLVED (minor residual).**
- Table 2 (l. 146–159) gives axis, construct, poles and measures.
- l. 144: "Challenge means structure and demandingness, not dominance … the link to that literature is loose."
- An autonomy-support third axis is mentioned (one sentence).
- "Harsh" is replaced by "stern" in §1 (l. 50).
- The table has no circumplex-octant column and no row for what negative values mean. The circumplex link is now disavowed, so the octant is largely moot.

**RR-16 (Need): RESOLVED.**
- Definition, measurement routes, and who decides (l. 161).
- A bias term in Prop 4: "A bias adds ‖Kβ‖² … lowers the optimal gain". I checked the proof (l. 523).
- Correlated misreadings in closed form in Prop 6 (l. 249–256). The thresholds 4.0, 3.0, 2.5, 2.0 for ρ = 0, .25, .5, 1 at τ²/σ² = 2 match the formula.
- ABM biased-reading variants (`mc_abm.py` l. 366; Finding 6: `\VBiasS` = +0.022, `\VBiasC` = +0.037).

**RR-17 (Additivity): RESOLVED.**
- l. 163 states that one-for-one addition is a simplification.
- l. 324 gives the weighted inputs b + Wx and says Props 3–4 hold after rescaling. Prop 5 already allows matrix gains.
- ABM variant with w = 0.6 (`\VWeight` = +0.022; ODD step 4).

**RR-18 (Symmetric penalty): RESOLVED.**
- l. 163 says the evidence (Bolger 2000; Brock 2009) "supports a penalty, not its symmetry".
- The ABM growth term penalises over-support less than under-support: the ODD f_s has slope ≈ 0.5 above the need against ≈ 1/s* ≈ 1.1 below it, and under-support also raises stress.
- Variants with no over-support cost and with a doubled cost are reported (`\VOverZero` = +0.036, `\VOverHigh` = +0.014).
- The symmetry is labelled a "simplification". Saying "not an exegesis of Aristotle" is implicit via l. 98 (the mean "contested").

**RR-19 (Costs to others): RESOLVED.** The paragraph at l. 165 covers emotional labour, the "bad guy" role, strain with the co-actor, the co-actor's softened authority and blame, and the gendered distribution (Hochschild 1983). Hochschild's *Second Shift* would fit the family context better. The optional cost term is partly done through the signed variant (see NEW-12 on its labelling).

**RR-20 (One definition): RESOLVED.**
- Def. 1 (l. 169–171) defines a rule family in level and incremental forms, with K ≻ 0, admissible add-ons (band, default, effective aim), and K = 0 excluded.
- Table 3 (l. 175–194) maps each proposition to its agent model.
- The falsification criterion is at l. 196.
- ABM policies are classified (l. 340; Table 3, last row).
- Minor: K ≻ 0 is not "bounded away from 0", but the tuned grid starts at 0.25 of the calibrated gain. There is a typo, "K(ê_t)", for K ê_t.

**RR-21 (Target agency): RESOLVED.**
- A target-voice variant (`mc_abm.py` l. 146, 362) shrinks the advantage from +0.019 to +0.007, +0.003 and +0.003 (Finding 6).
- The developmental age shift is at l. 161. Legitimacy of a non-parent friend is discussed via domain and trust (l. 88, 456).
- Rule-vs-fixed is reported, but friend-vs-no-friend under voice is not. This is minor.

**RR-22 (Labels, figure, table): RESOLVED (minor residual).**
- The A–I experiment labels are gone. The analytic checks are in Table 4 by proposition.
- Matched input and all four elders are in Table 5.
- The old penalty table is replaced by Fig. 2, with both families re-tuned in each cell (stated in the caption).
- **Stray label:** l. 276 still says "The simulation of Experiment~E", but no experiment is lettered anywhere else (NEW-8).

**RR-23 (Hilty & Carnevale): RESOLVED.** l. 216: "is an analogy, not a test."

**RR-24 (Captures / plug-in): RESOLVED (new minor issue).**
- l. 282: "can capture at most a fraction ρ²". ✓
- The plug-in case is added to Prop 4 (l. 229): "if the helper must estimate m from n past readings, its loss rises by tr Cov(m̂)". The proof (l. 523) shows only "≤ tr Cov(m̂) … with equality at K = 0" (NEW-7).

**RR-25 (Crowd threshold): PARTIALLY RESOLVED.**
- (a) Agents are labelled "as-if-alone", and the paper says they depart "from Definition 1's intent" (l. 252, 262; Table 3). ✓
- (b) Prop 6(c) gives the Bayes–Nash equilibrium = k_c with proof (l. 257, 527). I checked the FOC by hand: k_i(σ²+τ²) = σ² − (n−1)kσ², and the symmetric solution is σ²/(nσ²+τ²). ✓ The proof assumes ρ_ε = 0, but the statement of (c) does not say so (NEW-5).
- (c) Scope is stated in the set-up paragraph (l. 246): mean covered once, correlation ρ_ε, applied once per period; Prop 6 itself says "common gain". ✓
- (d) The abstract carries part of the scope (as-if-alone, correlated misreadings) but not "mean supplied once" or the static rule. Partial.
- (e) The ρ_ε generalisation is in closed form ✓. The mean-duplication term is given only in words, and imprecisely (NEW-6).
- (f) "Noise protects" is qualified: "with correlated misreadings this protection weakens" (l. 262). ✓
- (g) "Uncoordinated" is gone (grep: 0 hits). ✓
- (h) §6.1 (l. 444): "the cure is awareness of the others, which in the model needs no communication beyond knowing how many are helping". The coordination-device sentence is gone. ✓
- (i) Prediction 3 is restated in terms of as-if-alone helpers and awareness (l. 469). ✓ Its numbers, however, come from the incremental multi-agent model (NEW-3).
- (j) §7 (l. 482): "the crowd-threshold corollary with its limits". ✓
- **But** the interpretation "Part (c) says the cure is awareness, not a coordination device" (l. 262, l. 444 and the abstract) ignores the convergence clause of Part (c) itself (NEW-2).
- **Residual:** fix NEW-2, NEW-5 and NEW-6, and add the mean-once condition to the abstract.

**RR-26 (Noise lowers group loss): RESOLVED.**
- Prop 6(d) (l. 258) replaces the old sentence. "clearer reading" has 0 hits.
- The derivative is in App. A (l. 527): L = 1 − n/u + (n²−n)/u², dL/du = [nu − 2n(n−1)]/u³ < 0 for t < 2n−3. I checked this algebra myself.
- In `H2_crowd_extensions.json` the argmin is t = 1, 3, 5 for n = 2, 3, 4. ✓

**RR-27 (d-dimensional claim): RESOLVED.** The unproven d-dimensional sentence (orig. l. 291) is deleted. l. 270 now reads "In one dimension and for Gaussian residuals … the fraction depends on the residual's distribution". The 1-D value is proven in App. A. The two-point example is not named, but the distribution-dependence note covers it.

### NEW issues introduced by the revision (within scope)

| ID | Severity | Location | Issue | Suggested fix |
|---|---|---|---|---|
| NEW-1 | **MAJOR** | Abstract l. 39; Finding 3 l. 401; §6.1 l. 442; Prediction 2 l. 468; Conclusion l. 492 | The claim that the rule's advantage "nearly vanishes next to a steady caregiver" (Pred. 2: "near zero"; Conclusion: "nearly ties next to a steady co-actor") is contradicted by Table 5. Advantage by elder: balanced steady +0.051 [`\MRespFullBSDiffAuc`]; balanced moody +0.057; warm moody +0.019; warm steady +0.003. Finding 3 reports the warm-steady near-tie "as Proposition 3 predicts" and calls the balanced-moody gap the largest, but never mentions the balanced-steady +0.051. Next to a balanced elder, moodiness barely changes the advantage. This is presumably because the endogenous need (c* = 0.3 + 0.9q; s* = 0.4 + z) makes the residual vary even when the elder is steady. | Report the balanced-steady result. Restate the claim as "next to a warm, steady elder". Explain that the target's own development creates residual variance that Prop 3's tr Σ_r includes. Revise Prediction 2 and the Conclusion. |
| NEW-2 | **MAJOR** | Prop 6(c) gloss l. 262; §6.1 l. 444; abstract l. 39 | Prop 6(c) says repeated best responses converge only if n < 2 + τ²/σ², the same bound as the as-if-alone threshold in (b). (The code confirms divergence for n = 3 and 5 at τ²/σ² = 1, `H2_crowd_extensions.json`.) Awareness reached by adjustment therefore fails exactly in the crowds where as-if-alone helpers do harm. There, k_c is reached only by equilibrium reasoning from common knowledge of n, σ² and τ² (a tacit form of coordination, as the round-1 synthesiser noted) or by some damped adjustment the paper does not show. "The cure is awareness, not a coordination device" and "reach the best group outcome without communicating" overstate (c). | Add one or two sentences. Either show that damped or partial best response converges for any n (it does for a small enough step), or say that above the threshold awareness must be deductive (common knowledge). Soften the abstract accordingly. |
| NEW-3 | MINOR (flag to RR-30 reviewer) | Finding 7 l. 416; Prediction 3 l. 469; abstract | In the ABM, "aware" means each incremental corrector divides its gain by the number of adaptive agents (`mc_abm.py` l. 464). That is Prop 5's total-gain remedy, not Prop 6(c)'s equilibrium gain for level rules on private readings. The 79% vs 24% oscillation figures cited for crowding and in Prediction 3 test Prop 5's overshoot (total gain 3 vs 1), not the Prop 6(b) threshold n < 2 + τ²/σ². The sole claimed new result therefore has no ABM test. | Say which proposition the multi-agent runs test, or add a level-rule ABM condition for Prop 6(b)/(c). |
| NEW-4 | MINOR | Table 4 row "Prop. 6" (l. 306); `mc_sim.py` l. 596–607 | The "equilibrium" check is tautological: `equilibrium_gain` and `team_optimum` are both set by the same formula s2/(n·s2+tau2). The "(d) confirmed" check is an analytic argmin, not a simulation. Table 4 presents both as numerical code verification. | Simulate best-response play on draws, or label these rows as analytic consistency checks. |
| NEW-5 | MINOR | Prop 6(c) statement l. 257 vs proof l. 527 | The statement does not limit (c) to independent misreadings, but the proof uses ρ_ε = 0. The result does hold generally: with correlation, both the equilibrium and the team optimum equal σ²/(nσ² + τ²(1+(n−1)ρ_ε)). | State the general form, or add "with independent misreadings". |
| NEW-6 | MINOR | l. 262 | "If each helper also supplied the mean residual … the threshold would fall to two or fewer whatever the noise." With duplicated means the loss gains (n−1)²‖m‖² against ‖m‖² for no helper. Whether n ≥ 3 is worse than none overall depends on ‖m‖²/σ², not on the noise alone. Only the mean component is worse "whatever the noise". The formula R1 asked for is not given. | Give the term (n−1)²‖m‖² and state the condition. |
| NEW-7 | MINOR | Prop 4 l. 229 vs proof l. 523 | The statement says the loss "rises by tr Cov(m̂)". The proof shows "≤ tr Cov(m̂)", with equality only at K = 0. Also, if m̂ is the mean of past *biased* readings it inherits β, which the statement does not address. | Change to "by at most", and note the bias interaction. |
| NEW-8 | MINOR | l. 276 | A stray "Experiment~E" remains, although the experiment letters were removed everywhere else (Table 4 is organised by proposition). | Replace it with "the average-cost simulation (Table 4, Prop. 8 row)". |
| NEW-9 | MINOR | Abstract l. 39; Finding 2 l. 399 | "It reverses … as in the earlier one-sided trust model" can be read as "under the earlier model", but there the tuned rule wins (+0.011). The reversal (−0.018) needs one-sided trust *plus* the new growth model. Finding 2's phrase "When changes of stance cost trust and nothing else builds it" contradicts the one-sided model's warmth term (η_w = 0.03), which the same paragraph says the tuned rule exploits. | Say "with one-sided trust and support-sensitive growth". Fix "nothing else builds it". |
| NEW-10 | MINOR | Abstract l. 39 | "aware helpers do not [oscillate]": they oscillate in 24% of periods, against 79% for as-if-alone helpers and about 20% for a single helper at the same gain (`abm_multi.json`). | Write "oscillate no more than a single helper". |
| NEW-11 | MINOR | l. 82 | Will & Hegselmann (2008) is a failed replication of Macy & Sato's trust model (verified: JASSS 11(3)3). It does not show that "agent-based models in this journal have studied how … trust emerge[s]". | Cite the substantive model (Macy & Sato 2002) and/or another JASSS trust ABM, keeping W&H as a caution if wanted. |
| NEW-12 | MINOR | l. 165, l. 414, ODD l. 545; `mc_abm.py` l. 115, 194–195 | The "strain on the friend–elder relation" is implemented as a persistent extra cut to the elder's *effective challenge*, c_e(1 − strain). This amplifies the softening rather than costing the friend or the relationship anything. The only cost borne is the triangulation stress term (0.1·max(−c_f, 0)). The paper's description ("the friend–elder relation is strained and the target is caught between them") overstates what is modelled. | Describe it accurately ("softening persists and adds stress to the target"), or add a real relational cost (e.g., to trust or to the elder's support). |

Spot-checked new citations (web search): Halgunseth et al. 2013 (exists; supports the sentence); van IJzendoorn et al. 1992 (exists; supports "several attachment figures"); Will & Hegselmann 2008 (exists; weak fit, NEW-11). From catalogue knowledge, without a web check: Brown 1997, Kamtekar 2004, Väyrynen 2006, Dworkin 1972, Julier & Uhlmann 1997, Duong & Grefenstette 2005, Bolger et al. 2000, Brock & Lawrence 2009, Rempel et al. 1985, Orford 1986, Jouriles et al. 1991 and Cohen & Wills 1985 match their stated venues and are used for claims they plausibly support.

---

## PHASE 2B — Claim matching (response letter opened only now)

| Item | Letter claim (summary) | Matches Phase-2A? | Notes |
|---|---|---|---|
| RR-1 | Retitled | Yes | — |
| RR-2 | Rewritten, ≈260 words; trust result for implemented rules; "mostly firm" dropped; best-fixed-role for four elders; balanced-caregiver claim removed | Mostly | My rough count is about 277 words (minor). The letter does not mention the replacement clause "nearly vanishes next to a steady caregiver", which is false for the balanced steady elder (NEW-1). |
| RR-3 | "All three done … reconciled with the ethics rule … strain on the friend–elder relation and triangulation stress" | **Overstates slightly** | The reconciliation is one sentence noting the rule seldom uses it. "Strain on the relation" is implemented as amplified softening, not a relational cost (NEW-12). The drop as a distinguishing feature is accurate. |
| RR-4 | "Combined predictions added (signature × relational value × trust balance)" | **Overstates** | The paper never shows that any prediction needs the combination; each follows from one proposition or from the ABM. |
| RR-5 | List of additions; Thomas & Chess omitted because the source could not be verified | Yes | Accurate and transparent. The reason is given in the letter but not in the paper. |
| RR-6 | New paragraph; Smetana & Asquith | Yes | — |
| RR-7 | Premises, Noggle, necessary-not-sufficient, consent, Dworkin | Yes | — |
| RR-8 | Brown; act vs total; Hursthouse/Russell | Yes | The Milo note is not claimed and not done. |
| RR-9 | Bekker, ch. 2, 5B.1; Annas/Snow removed or generalised | Yes | Accurate and transparent. |
| RR-10 | Yanzi in §1, §2, Table 1; novelty on formal results | Yes | — |
| RR-11 | Restated; Kamtekar; pressure question open; Fletcher removed | Yes, but incomplete | Slingerland is silently omitted: it is neither done nor listed under "Changes we did not make". |
| RR-12 | Strongest form; grief and united front; Väyrynen; trust as defeat | Yes | The θ-depends-on-b case is silently omitted (minor). |
| RR-13 | Response-threshold; "JASSS work on roles and trust"; Julier & Uhlmann | **Overstates slightly** | Will & Hegselmann is a failed replication, not work on trust emergence. The required contrast (threshold reinforcement vs noise drift) is silently omitted. |
| RR-14 | Footnote with rules; extra rows | Yes | Per-cell justifications are not claimed. |
| RR-15 | Table 2; challenge ≠ dominance; autonomy axis; "harsh" → "stern" | Yes | — |
| RR-16 | Definitions; bias in Prop 4 and ABM; shared misreadings in Prop 6(b) | Yes | — |
| RR-17 | W⁻¹r remark; w = 0.6 variant (+0.022) | Yes | Matches `\VWeight`. |
| RR-18 | Simplification stated; overprovision evidence; asymmetric growth; over-support variants | Yes | — |
| RR-19 | Paragraph; gendered labour; strain cost "partly" | Yes | Same labelling caveat as RR-3. |
| RR-20 | Rule family; Table 3; falsification criterion | Yes | — |
| RR-21 | Voice variant (+0.019 → +0.003 to +0.007); age shift; acceptance of limits | Yes | Matches `\VVoiceA–C`. |
| RR-22 | Checks consolidated; matched input and balanced elder in Table 5; old table replaced | Yes | The stray "Experiment E" remains (NEW-8). Letter item 21 also says "relation to Experiment E explained", but the label is no longer defined in the paper. |
| RR-23/24/26/27 | Analogy; "at most ρ²"; mean estimation added; 2n−3 with derivation; d-dim claim removed | Yes | NEW-7 (the plug-in statement is an equality where the proof gives a bound) is not mentioned. |
| RR-25 | (i)–(v) as listed; "the cure is awareness, not a coordination device"; "as-if-alone helpers … oscillate (unmet challenge changes sign in **84%** of periods) and aware helpers do not (24%)" | **Overstates; one wrong number** | (1) **84% is wrong**: `numbers.tex` `\MuThreeAloneKTenOsc` = 0.79 and `abm_multi.json` = 0.794, and the paper says 79%. (2) "States all assumptions in the proposition": they are in the set-up paragraph (acceptable, but not literally true). (3) "The cure is awareness" ignores the convergence clause the letter itself quotes (NEW-2). (4) The multi-agent figures test Prop 5's mechanism, not Prop 6 (NEW-3). (5) "Aware helpers do not" oscillate: they do in 24% of periods. |
| DA-2 summary (context for RR-2) | "The advantage nearly vanishes next to a steady elder" | **Overstates** | True only for the warm, steady elder (+0.003). The balanced, steady elder gives +0.051 (NEW-1). |

---

## Summary table

| Item | Phase-2A verdict | Letter claim accurate? | Residual action needed |
|---|---|---|---|
| RR-1 | RESOLVED | Yes | None |
| RR-2 | PARTIALLY RESOLVED | Mostly; omits a false replacement clause | Fix "nearly vanishes next to a steady caregiver" (NEW-1); clarify which one-sided model reverses (NEW-9); "aware helpers do not" → "rarely" (NEW-10); add the mean-once scope and the convergence caveat for the crowd sentence (NEW-2) |
| RR-3 | RESOLVED | Slightly overstated (reconciliation; "relation strain") | Describe the strain mechanism accurately (NEW-12) |
| RR-4 | PARTIALLY RESOLVED | Overstated | Name one prediction that needs ≥2 results jointly, or reword contribution 4 |
| RR-5 | PARTIALLY RESOLVED | Accurate (omission disclosed in letter) | Add goodness of fit, or give the reason in the paper |
| RR-6 | RESOLVED | Yes | None |
| RR-7 | RESOLVED | Yes | None |
| RR-8 | RESOLVED | Yes | Optional: note the Milo/trainer structure |
| RR-9 | RESOLVED | Yes | None |
| RR-10 | RESOLVED | Yes | None |
| RR-11 | PARTIALLY RESOLVED | Accurate as far as it goes; Slingerland silently omitted | Engage Slingerland 2011; link the agent-level worry to complementarity pull and bias |
| RR-12 | RESOLVED (minor residual) | Yes | Optional: θ-depends-on-b counter-case |
| RR-13 | PARTIALLY RESOLVED | Slightly overstated | State the threshold-reinforcement vs noise-drift contrast; replace or supplement Will & Hegselmann (NEW-11) |
| RR-14 | RESOLVED (minor residual) | Yes | Optional: per-cell justifications |
| RR-15 | RESOLVED (minor residual) | Yes | Optional: negative-value row in Table 2 |
| RR-16 | RESOLVED | Yes | None |
| RR-17 | RESOLVED | Yes | None |
| RR-18 | RESOLVED | Yes | None |
| RR-19 | RESOLVED | Yes (same strain caveat) | NEW-12 wording |
| RR-20 | RESOLVED | Yes | Typo K(ê_t) |
| RR-21 | RESOLVED | Yes | None |
| RR-22 | RESOLVED (minor residual) | Yes | Remove the stray "Experiment E" (NEW-8) |
| RR-23 | RESOLVED | Yes | None |
| RR-24 | RESOLVED | Yes (NEW-7 not mentioned) | "rises by" → "rises by at most" (NEW-7) |
| RR-25 | PARTIALLY RESOLVED | **Overstated; 84% figure wrong (79%)** | Address the convergence caveat in the gloss, §6.1 and the abstract (NEW-2); generalise (c) or restrict it to ρ_ε = 0 (NEW-5); give the mean-duplication formula (NEW-6); mean-once scope in the abstract; clarify that the ABM tests Prop 5, not Prop 6 (NEW-3); relabel the tautological check (NEW-4) |
| RR-26 | RESOLVED | Yes | None |
| RR-27 | RESOLVED | Yes | None |

**Counts (27 items):** RESOLVED 21 (5 of them with minor residuals: RR-12, RR-14, RR-15, RR-22, plus RR-24 with a new minor issue); PARTIALLY RESOLVED 6 (RR-2, RR-4, RR-5, RR-11, RR-13, RR-25); UNRESOLVED 0; DISAGREEMENT-JUSTIFIED 0.
**New issues:** 2 MAJOR (NEW-1, NEW-2) and 10 MINOR (NEW-3 to NEW-12). None CRITICAL.
**Overstated letter claims:** RR-25/DA-1 (wrong 84% figure; "cure is awareness"; "aware helpers do not oscillate"); DA-2 summary ("nearly vanishes next to a steady elder"); RR-4 ("combined predictions"); RR-3 and RR-19 ("strain on the friend–elder relation"); RR-13 ("JASSS work on … trust"). Silent omissions, not disclosed in "Changes we did not make": Slingerland (RR-11), the threshold-reinforcement contrast (RR-13), θ-depends-on-b (RR-12).
