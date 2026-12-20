# Stage 1 · Phase 3 — Synthesis Report

Inputs: bib_01 … bib_06 (≈180 verified entries, ≈165 unique after de-duplication), formal_model_blueprint.md (P1–P10), simulation results A–I (`pipeline/sim/results`).

## 1. One-paragraph synthesis
Five literatures describe pieces of the same decision without naming the whole. Psychology shows that what predicts good outcomes is **fit between response and situation**, not variability as such (Cheng, Lau & Chan 2014; Bonanno & Burton 2013), and that a person's consistency lies in stable *if–then* patterns rather than fixed behaviour (Mischel & Shoda 1995; Snow 2010). Family research shows that one authoritative caregiver **buffers** a child against a less effective one (Fletcher, Steinberg & Sellers 1999; Simons & Conger 2007; Martin et al. 2010) but also that **perceived caregiver discrepancy** and **harshness** are risks (Berkien et al. 2012; Teubert & Pinquart 2010; Pinquart 2017; Schofield et al. 2016). Group research shows that groups spontaneously split warmth and task roles between **fixed specialists** (Bales & Slater 1955). Leadership and team science describe doing "whatever is not being adequately handled" (functional leadership; McGrath 1962 via Hackman & Walton 1986) and monitoring and backing up teammates (Porter et al. 2003; Salas et al. 2005). Economics and control theory provide the mathematics: the residual best response (Bergstrom, Blume & Varian 1986), attenuation under uncertainty (Friedman 1953; Brainard 1967), instability of simultaneous adjustment (Theocharis 1960; Olfati-Saber et al. 2007), bands of inaction (Dixit 1989), requisite variety (Ashby 1956) and learning bounds (Lai & Robbins 1985; Hazan et al. 2007). Philosophy supplies the normative frame: the mean "relative to us" and practical wisdom (Aristotle; Russell 2009), Confucian timeliness and harmony of different contributions (Mencius 5B1; Ames & Hall 2001), and the situationist challenge to character (Doris 2002) together with its CAPS-based reply (Snow 2010). **No source joins these into one model of an agent who chooses a signed support↔challenge stance toward one target by subtracting what co-actors currently supply.** That joint, and its consequences, is the paper's contribution.

## 2. Thematic synthesis

### Theme A — Fit beats flexibility (convergent)
- Meta-analytic: strategy–situation fit predicts adjustment; variability alone does not (Cheng et al. 2014, k = 329).
- Formal mirror: P3 (value of adaptation = residual variance, but only for an agent who reads the residual) and the random-switcher control (Exp A: random switching is *worse* than the best fixed stance by exactly the variance it injects; Exp G: random switcher is among the worst policies).
- **Implication:** define the middle cop by *residual-fitting*, never by "flexibility".

### Theme B — Compensation works, but is second-best and has costs (divergent → resolved)
- Supports: buffering by one authoritative parent; second caregiver's warmth matters most when the first's is low.
- Against: two authoritative caregivers are best; caregiver discrepancy predicts problems; warm co-parent does not reliably offset harshness.
- Resolution in the model: the middle cop is the best response *given* co-actors who are fixed or one-sided (P1–P3); it is not claimed to beat every caregiver being balanced. Costs are modelled explicitly: switching/trust (P7, Exp G), polarisation (P10), harshness (bad cop defined as structure/demand, not hostility).

### Theme C — Consistency lives in the rule, not the behaviour (philosophical convergence)
- Aristotle's mean relative to us; Mencius's timeliness; Snow's social-intelligence virtue; Annas's integrity as constancy of ends; Mischel–Shoda signatures.
- Counter: preference for consistency (Cialdini et al. 1995), cross-role inconsistency and well-being (Sheldon et al. 1997; Donahue et al. 1993); situationism (Doris 2002).
- Resolution: the middle cop has a fixed end (the target's good) and a fixed conditional policy; behavioural variability is predicted only *across* residual classes. Testable prediction (§5).

### Theme D — Many adaptive agents create new failure modes (convergent across fields)
- Crowding: minority game (Challet & Zhang 1997; Savit et al. 1999); consensus step-size bounds (Olfati-Saber et al. 2007); Cournot instability (Theocharis 1960); supply-line neglect (Sterman 1989).
- Model: P5 (too many middle cops oscillate/diverge), P9 (crowd threshold n < 2 + τ²/σ²), P10 (co-adaptation → role polarisation invisible in outcomes).
- Opposite failure: free riding (Holmström 1982) when agents internalise others' effort. Which one appears depends on whether agents ignore or anticipate others' adjustments.

### Theme E — Reading the room is necessary (convergent)
- Bonanno & Burton's context sensitivity; Ashby/Conant–Ashby; bandit lower bounds; contingent-tutoring theory (empirical support weakened by Smit et al. 2025's failed replication).
- Model: P4 (noise → shrink), P8 (feedback-only learning converges to the best *fixed* cop; only pre-action observation unlocks adaptation), P6 (two modes capture 2/π ≈ 64%).

## 3. Contradictions and how the paper handles them
| Contradiction | Evidence quality | Handling |
|---|---|---|
| Splitting roles across people vs. each person balancing both | Observational family studies on both sides | Middle cop as best response to *fixed/one-sided* co-actors; "both balanced" is a first-best benchmark the paper concedes |
| Good-cop/bad-cop order effect | Hilty & Carnevale 1993 supports black-then-white; Brodt & Tuchinsky 2000 abstract reports an asymmetry by target inclination, **not** role order | Cite only Hilty & Carnevale for order; describe Brodt & Tuchinsky accurately |
| Contingent tutoring efficacy | Wood et al. 1978 vs failed preregistered replication (Smit et al. 2025) | Present contingency as a theoretical principle with mixed evidence |
| Attenuation always optimal? | Brainard 1967 yes for multiplicative uncertainty; counter-cases exist | P4 stated for additive noise only |
| Good Regulator theorem | Contested reading | Use Ashby's variety law in finite form only (P6) |

## 4. Gap analysis
1. **No formal model** of a third, adaptive, benevolent role in the good-cop/bad-cop dichotomy.
2. **No triadic complementarity**: interpersonal complementarity is dyadic (Kiesler 1983; Tracey 1994).
3. **No analysis of what happens when several caregivers compensate at once** (oscillation, crowding, polarisation) in the family/mentoring literature.
4. **No empirical study** of people *intentionally* choosing a stance to complement a co-actor (bib_06), so the human test is a proposal.

## 5. Derived testable predictions (for the proposed empirical study)
1. Middle-cop behaviour should be consistent *within* residual classes and variable *across* them (CAPS-style signature), unlike random variability.
2. The benefit of a complementary third party should rise with the variance of the primary caregiver's stance and with its *mis*-tracking of need (P3: Cov(θ,b) < 0).
3. Two uncalibrated compensators should produce more target-reported "whiplash" (alternating soft/harsh) than one (P5).
4. In caregiver pairs who both compensate, role divergence should grow over time unless each keeps a personal default (P10).
5. The advantage should shrink or reverse where the relationship punishes stance changes (Exp G).

## 6. Devil's Advocate — Checkpoint 2
| # | Check | Finding | Verdict |
|---|---|---|---|
| 1 | Cherry-picking | Counter-evidence is included for every theme (consistency, discrepancy, failed replication, situationism, contested c factor). Exp G reports a case where the middle cop loses. | PASS |
| 2 | Confirmation bias | Novelty claims were cut back twice after bib_04/bib_06. Random-switcher and "both balanced" controls are in the design. | PASS, with action: add a "both balanced" caregiver condition to Exp G in Stage 2 |
| 3 | Logic chain | Theorems hold inside a quadratic, additive model; Exp G relaxes additivity; claims about people are labelled predictions. | PASS |
| 4 | Alternative explanations | Benefits of a third party could come from *more total input* rather than complementarity. | Action: Stage 2 should compare a same-total-input non-complementary agent (the random switcher partly covers this) |
| 5 | Over-claiming "proof" | Wording rule: "we prove, within the model, that…"; never "we prove that middle cops are better". | PASS (rule carried into writing) |

**Verdict: PASS.** Two minor actions carried into Stage 2. No Critical issue.
