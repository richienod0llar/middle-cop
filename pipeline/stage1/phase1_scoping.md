# Stage 1 · Phase 1 — Scoping Deliverables

Project: *Will the Real Cop Please Stand Up? A Formal Theory of the Middle Cop*
Date: 2026-12-20 · Mode: deep-research `full` (inside academic-pipeline) · Target: JASSS / Cognitive Science–style theory + simulation paper, 8–10k words

---

## 1. Research Question Brief (research_question_agent)

### Topic decomposition
- **Core construct:** an agent whose interpersonal *stance* (support ↔ challenge) is chosen by (a) the target's current need and (b) the stances *already supplied by co-actors*, not by temperament.
- **Distinguishing feature (to defend as novel):** the *relational residual*. Existing constructs condition behaviour on the *situation* (phronesis, CAPS, regulatory flexibility, contingent tutoring, situational leadership). The middle cop conditions on *situation minus what others are doing*.
- **Domains:** personality & social psychology; developmental psychology (parenting, coparenting, scaffolding); family systems; negotiation; virtue ethics & Confucian ethics; game theory; control theory / cybernetics; multi-agent learning; online learning (bandits).

### Candidate RQs and FINER scores (1–5)

| # | Candidate | F | I | N | E | R | Mean |
|---|---|---|---|---|---|---|---|
| A | Is "middle cop" a coherent construct distinct from phronesis and psychological flexibility? (conceptual only) | 5 | 3 | 2 | 5 | 3 | 3.6 |
| B | **Under what conditions does an agent who sets its stance to the complementary residual of a target's need and co-actors' stances do better than fixed-stance agents, and what formal properties (optimality, redundancy, stability, learnability) describe this advantage?** | 4 | 4 | 4 | 5 | 4 | **4.2** |
| C | Do people who self-report "middle-cop" behaviour produce better outcomes in families/teams? (empirical survey) | 2 | 4 | 3 | 4 | 4 | 3.4 |
| D | How should a team allocate good/bad-cop roles to maximise negotiation outcomes? (narrow negotiation model) | 4 | 3 | 2 | 4 | 3 | 3.2 |

*Justification:* B is feasible without human-subjects data (formal theory + simulation), novel in its relational-residual framing and its multi-agent stability results, and keeps A as its conceptual front end. C becomes the paper's *proposed* empirical test, not a claimed result.

### Recommended primary RQ (B)
> **Under what conditions does a *middle cop* — an agent that sets its interpersonal stance to the complementary residual of a target's need and the stances already supplied by co-actors — outperform fixed-stance agents (good cop, bad cop, or a fixed blend), and which formal properties (optimality, redundancy, dominance, stability under multiple adaptive agents, learnability) characterise that advantage and its limits?**

### Sub-questions
- **SQ1 (conceptual):** How does the middle cop relate to and differ from phronesis / the mean relative to us, the Confucian timely mean, CAPS if–then signatures, regulatory and psychological flexibility, contingent tutoring, situational leadership, coparenting role division, interpersonal complementarity, and the good-cop/bad-cop tactic? What, if anything, is new?
- **SQ2 (formal):** In a support–challenge model, what can be *proved* about: (i) optimality of the complementary residual; (ii) redundancy of duplicate stances; (iii) dominance of adaptive over fixed stances, with a closed-form gap; (iv) the cost of misdiagnosis under noisy observation; (v) stability when several agents adapt at once ("too many middle cops"); (vi) switching costs and hysteresis; (vii) regret when the need must be learned; (viii) a requisite-variety lower bound?
- **SQ3 (computational):** In an agent-based simulation, how do middle-cop policies compare across situational variance, observation noise, number of adaptive co-actors, and trust/standing dynamics, and where does the advantage vanish or reverse?

### Scope
**IN SCOPE:** dyadic and small-group (n ≤ 6) caregiving, mentoring, tutoring, team and negotiation settings modelled abstractly; a two-dimensional stance space (support, challenge); formal propositions with proofs; agent-based simulation; conceptual synthesis across psychology, philosophy, game theory, control and learning theory.
**OUT OF SCOPE:** new human-subjects data (a study is *proposed* only); clinical or forensic interrogation practice; deceptive or coercive tactics; large-population cultural evolution.
**DOMAIN:** interdisciplinary — social/personality psychology, ethics, formal social science.
**TIMEFRAME:** literature from antiquity (primary texts) to Dec 2026.
**GEOGRAPHY:** no restriction; Western and East Asian philosophical sources.
**POPULATION:** abstract agents standing for caregivers, mentors, teammates and the targets they support.

### Assumptions
1. A target's need at a given time can be represented as a point in a low-dimensional support–challenge space.
2. Co-actors' contributions combine roughly additively (relaxed in the simulation).
3. The outcome falls as the total supplied stance moves away from need (a convex loss).
4. Agents observe need and co-actor stances with noise.

---

## 2. Methodology Blueprint (research_architect_agent)

- **Paradigm:** formal theory building + generative social science (pragmatist). Mathematical modelling and agent-based simulation as "existence proofs" of mechanisms (Epstein-style generative explanation), not as empirical confirmation.
- **Method:**
  1. *Conceptual synthesis* (narrative/integrative literature review) → construct definition and differentiation table (SQ1).
  2. *Formal model* → definitions, propositions, proofs (SQ2). Tools: convex optimisation, linear systems / discrete-time stability (spectral radius), bias–variance decomposition, multi-armed / contextual bandit regret, Ashby's variety counting.
  3. *Agent-based simulation* (SQ3), documented with the **ODD protocol**, Python/NumPy, fixed seeds, full code released. Factorial design over situational variance σ², observation noise τ², number of adaptive agents n, adjustment gain k, switching cost c, trust dynamics on/off. Outcomes: mean squared need-gap, target "growth" proxy, trust, oscillation index. ≥ 100 replications per cell, 95% CIs.
  4. *Proposed empirical study* (not run): preregistrable vignette or diary design with testable predictions derived from the propositions.
- **Data:** secondary literature only; simulated data.
- **Validity criteria:** internal (proof correctness, independent re-derivation at integrity stage; code tests reproduce analytic results such as the dominance gap and the stability threshold); construct (differentiation table against neighbouring constructs); external (stated limits; mapping to known empirical anchors such as the black-hat/white-hat ordering effect, contingent-tutoring results, coparenting findings); robustness (non-quadratic loss, non-additive combination, heterogeneous agents).
- **Reporting:** JASSS conventions (ODD, code availability); theorems in the main text, long proofs in an appendix.
- **Ethics:** no human subjects; AI-assistance disclosure; the "manipulation" objection addressed directly (the middle cop is defined as acting for the target, not extracting concessions).

---

## 3. Devil's Advocate — Checkpoint 1

| # | Challenge | Severity | Resolution required |
|---|---|---|---|
| 1 | **Relabeling risk.** "Middle cop" may just be phronesis or psychological flexibility under a new name. | Major | SQ1 must deliver a differentiation table; the claimed novelty is the *relational residual* (conditioning on co-actors) + its multi-agent consequences. If the literature already formalises this, narrow the claim. |
| 2 | **Tautology risk.** If the outcome is defined as distance from need, "supplying the residual is optimal" is trivially true. | Major | Treat Prop. 1 as definitional groundwork only. The paper's weight must rest on the *non-obvious* results: noise and misdiagnosis cost, instability with several adaptive agents, switching-cost hysteresis, standing/trust constraints, and the learning bound. |
| 3 | **No empirical data.** Claims of "proof" could be read as claims about real people. | Major | State clearly that theorems hold *inside the model*; simulation shows mechanisms; the human prediction is a proposed, preregistrable study. |
| 4 | **Stance space too thin.** Support–challenge may be a 2-D cartoon of richer interpersonal behaviour. | Minor | Ground it in interpersonal circumplex (warmth/dominance) and in parenting warmth/control; say the results generalise to d dimensions. |
| 5 | **Manipulation overlap.** The good-cop/bad-cop literature is about extracting concessions. | Minor | Keep the ethical distinction (target-directed vs. extraction) explicit. |

**Verdict: PASS with conditions 1–3 carried into Phases 2–4.** No Critical issue.
