# Bibliography 05 — Multi-agent learning, bandits / online learning, computational-modelling methodology

Domain agent: bib_05. Date of verification: 2026-12-20.
Verification rule applied: every entry below was confirmed against at least one primary or authoritative index record (publisher page, Crossref API, arXiv, PMLR/NeurIPS/AAAI proceedings, JASSS, or the publisher's own catalogue). Anything not confirmed is in "Excluded".

Evidence grades: **A** = foundational peer-reviewed theorem / canonical method paper or authoritative textbook; **B** = peer-reviewed empirical/method paper (benchmark evidence); **C** = peer-reviewed methodological/position paper or survey; **D** = arXiv-only preprint or tangential application.

Regret-bound wording: where I state a bound I say where it was verified. When the primary PDF could not be text-extracted (scanned or font-encoded), the statement comes from a verified secondary quotation; this is marked.

---

## A. Multi-agent RL: emergent/dynamic roles and credit assignment

### 1. Wang, Dong, Lesser & Zhang (2020) — ROMA
**APA 7:** Wang, T., Dong, H., Lesser, V., & Zhang, C. (2020). ROMA: Multi-agent reinforcement learning with emergent roles. In *Proceedings of the 37th International Conference on Machine Learning* (Proceedings of Machine Learning Research, Vol. 119, pp. 9876–9886). PMLR. https://proceedings.mlr.press/v119/wang20f.html (arXiv:2003.08039)
**Verified via:** https://proceedings.mlr.press/v119/wang20f.html ; https://arxiv.org/abs/2003.08039
**Evidence grade:** B
**Annotation:** Roles are learned as a stochastic latent variable conditioned on each agent's local observations, with regularisers that make roles identifiable from behaviour and specialised. Agents with similar roles share learning and specialise in sub-tasks. On StarCraft II micromanagement (SMAC) the learned roles are reported as specialised, dynamic (they change within an episode) and identifiable. Note: arXiv v2 used the working title "ROMA: Role-Oriented Multi-Agent Reinforcement Learning"; cite the PMLR title.
**Relevance to Middle Cop:** This is the ML precedent closest to "stance is a role that is inferred from context, not fixed." The Middle Cop differs in the rule for choosing the role: it is the complement of the co-actor's role relative to the target's need, not a role that emerges from clustering similar agents. Cite it to show that dynamic, context-conditioned roles are already accepted, and to set out what is new.

### 2. Wang, Gupta, Mahajan, Peng, Whiteson & Zhang (2021) — RODE
**APA 7:** Wang, T., Gupta, T., Mahajan, A., Peng, B., Whiteson, S., & Zhang, C. (2021). RODE: Learning roles to decompose multi-agent tasks. In *International Conference on Learning Representations (ICLR 2021)*. https://openreview.net/forum?id=TTUVg6vkNjK (arXiv:2010.01523)
**Verified via:** https://iclr.cc/virtual/2021/poster/2717 ; https://arxiv.org/abs/2010.01523 ; https://www.cs.ox.ac.uk/publications/publication14514-abstract.html
**Evidence grade:** B
**Annotation:** Joint actions are clustered into role-specific action subspaces by their effects on the environment and on other agents. A role selector then works on a coarser time scale, and role policies act in the smaller action spaces. The ICLR abstract reports state-of-the-art results on 9 of 14 SMAC scenarios (arXiv v1 says 10 of 14; use the ICLR figure) and transfer to settings with three times as many agents.
**Relevance to Middle Cop:** It gives a formal decomposition (a role is a restricted action set chosen by a higher-level selector) that maps directly onto the Middle Cop's two-level structure: diagnose, then select a stance from {support, challenge}. The key point is that RODE defines roles by their *effect on other agents*, which is what complementarity needs.

### 3. Foerster, Farquhar, Afouras, Nardelli & Whiteson (2018) — COMA
**APA 7:** Foerster, J., Farquhar, G., Afouras, T., Nardelli, N., & Whiteson, S. (2018). Counterfactual multi-agent policy gradients. *Proceedings of the AAAI Conference on Artificial Intelligence, 32*(1), 2974–2982. https://doi.org/10.1609/aaai.v32i1.11794
**Verified via:** Crossref record for 10.1609/aaai.v32i1.11794 (authors, volume 32, issue 1); https://ora.ox.ac.uk/objects/uuid:37e732fe-a876-4699-8ee3-d556bfd235b3 (pages 2974–2982); https://arxiv.org/abs/1705.08926
**Evidence grade:** A (canonical credit-assignment method)
**Annotation:** A centralised critic with decentralised actors. Each agent's advantage is computed against a **counterfactual baseline** that marginalises out only that agent's action while holding the other agents' actions fixed: A^a(s,u) = Q(s,u) − Σ_{u'^a} π^a(u'^a|τ^a) Q(s,(u^{−a},u'^a)). This isolates the agent's marginal contribution to the joint return. It is implemented by a critic that computes the baseline in one forward pass (the formula is in standard notation; check symbols against Eq. in arXiv:1705.08926 before typesetting), and it was evaluated on decentralised StarCraft micromanagement.
**Relevance to Middle Cop:** This is the formal core of the "complementary residual." The value of the Middle Cop's stance *given the co-actor's fixed stance* is exactly a counterfactual marginal contribution. Propositions can be framed as "the Middle Cop maximises its COMA-style advantage when its stance fills the target's residual need." Cite it as the MARL formalisation of "act on what is missing, holding others fixed."

### 4. Wolpert & Tumer (2001) — difference utilities ("wonderful life utility")
**APA 7:** Wolpert, D. H., & Tumer, K. (2001). Optimal payoff functions for members of collectives. *Advances in Complex Systems, 4*(2–3), 265–279. https://doi.org/10.1142/S0219525901000188
**Verified via:** Crossref (10.1142/s0219525901000188; vol. 04, issue 02n03, pp. 265–279); https://ideas.repec.org/a/wsi/acsxxx/v04y2001i02n03ns0219525901000188.html
**Evidence grade:** A
**Annotation:** This paper derives private utilities for agents in a "collective" that are both *aligned* with the world utility (factoredness) and *learnable* (high signal-to-noise). The central construct is the difference utility, D_i = G(z) − G(z_{−i} ∪ c_i): global utility minus global utility with agent i's contribution replaced by a fixed "clamped" value (written here in standard notation; check against the paper before typesetting). This is the origin of the "difference rewards" that COMA's counterfactual baseline later generalised. (A reprint appears as a 2002 chapter in *Modeling Complexity in Economic and Social Systems*, World Scientific, pp. 355–369, doi:10.1142/9789812777263_0020. Cite the 2001 journal version.)
**Relevance to Middle Cop:** This gives an agent-level objective whose optimum is "contribute what the collective lacks." The Middle Cop's utility can be written as a difference utility over the target's outcome, with the co-actor's stance held fixed. That links the folk concept to a 25-year-old formal literature, and it also makes the novelty claim narrower.

### 5. Hernandez-Leal, Kaisers, Baarslag & Munoz de Cote (2017) — non-stationarity survey
**APA 7:** Hernandez-Leal, P., Kaisers, M., Baarslag, T., & Munoz de Cote, E. (2017). *A survey of learning in multiagent environments: Dealing with non-stationarity* (arXiv:1707.09183). arXiv. https://arxiv.org/abs/1707.09183
**Verified via:** https://arxiv.org/abs/1707.09183v2 ; https://ir.cwi.nl/pub/32804
**Evidence grade:** C (arXiv survey; v1 28 Jul 2017, v2 11 Mar 2019. CWI lists it as a 2018 output. Cite as arXiv, not as a journal paper.)
**Annotation:** The survey sorts how learners deal with non-stationarity caused by other adapting agents into five increasingly sophisticated categories: **ignore, forget, respond to target opponents, learn opponent models, theory of mind**. It draws on game theory, RL and bandits.
**Relevance to Middle Cop:** The Middle Cop sits explicitly in the "learn opponent (co-actor) models / theory of mind" tier: it conditions on a model of the co-actor's stance. Use this taxonomy to place the Middle Cop and to motivate a simulation baseline ladder (e.g., a fixed-stance agent = "ignore", a sliding-window agent = "forget", the Middle Cop = "model co-actor").

### 6. Buşoniu, Babuška & De Schutter (2008) — MARL survey
**APA 7:** Buşoniu, L., Babuška, R., & De Schutter, B. (2008). A comprehensive survey of multiagent reinforcement learning. *IEEE Transactions on Systems, Man, and Cybernetics, Part C (Applications and Reviews), 38*(2), 156–172. https://doi.org/10.1109/TSMCC.2007.913919
**Verified via:** https://www.dcsc.tudelft.nl/~bdeschutter/pub/abs/07_019.html ; https://cs.utexas.edu/~shivaram/readings/b2hd-BusoniuBD2008.html
**Evidence grade:** C (authoritative survey)
**Annotation:** This is the standard survey of MARL. It frames the learning goal as a trade-off between **stability** (convergence to a stationary policy) and **adaptation** (responding to other agents' changing behaviour), and it discusses the non-stationarity and coordination problems that arise when several learners adapt at once. It classifies algorithms by cooperative, competitive and mixed task types.
**Relevance to Middle Cop:** The stability–adaptation trade-off is the formal version of the Middle Cop's dilemma: switch stance when the co-actor changes, but do not oscillate. It supports a proposition or simulation result on switching costs and hysteresis.

---

## B. Bandits and online learning

### 7. Lai & Robbins (1985) — asymptotic lower bound
**APA 7:** Lai, T. L., & Robbins, H. (1985). Asymptotically efficient adaptive allocation rules. *Advances in Applied Mathematics, 6*(1), 4–22. https://doi.org/10.1016/0196-8858(85)90002-8
**Verified via:** https://en.wikipedia.org/wiki/Lai%E2%80%93Robbins_lower_bound (citation and DOI); https://cs.utexas.edu/~shivaram/readings/b2hd-LaiRobbins1985.html ; bound statement cross-checked in Maillard, Munos & Stoltz (2011), https://ar5iv.labs.arxiv.org/html/1105.5820
**Evidence grade:** A
**Annotation:** This paper proves the first asymptotic frequentist lower bound for stochastic bandits with parametric reward families. For any uniformly good policy and any suboptimal arm a, **E[N_T(a)] ≥ (1/KL(ν_a, ν*) + o(1)) · log T**, so the regret satisfies **R_T ≥ (Σ_{a: Δ_a>0} Δ_a / KL(ν_a, ν*)) · log T + o(log T)**, i.e., **Ω(log T)**. It also builds upper-confidence-bound allocation rules that reach this bound asymptotically.
**Relevance to Middle Cop:** A Middle Cop that must *learn* which stance the target needs (support vs. challenge as two arms) cannot avoid Ω(log T) mis-stancings. This is a hard floor on the cost of diagnosis, and the paper can use it to argue that observation before action is necessary and costly.

### 8. Auer, Cesa-Bianchi & Fischer (2002) — UCB1
**APA 7:** Auer, P., Cesa-Bianchi, N., & Fischer, P. (2002). Finite-time analysis of the multiarmed bandit problem. *Machine Learning, 47*(2–3), 235–256. https://doi.org/10.1023/A:1013689704352
**Verified via:** https://www.doi.org/10.1023/A:1013689704352 ; https://mlanthology.org/mlj/2002/auer2002mlj-finitetime ; Theorem 1 constant quoted by Maillard, Munos & Stoltz (2011), https://ar5iv.labs.arxiv.org/html/1105.5820 (the primary PDF is a scan and could not be text-extracted)
**Evidence grade:** A
**Annotation:** For rewards with bounded support, UCB1 (index x̄_j + √(2 ln n / n_j)) achieves logarithmic regret **uniformly over time**, not only asymptotically. Verified statement (Theorem 1, as quoted by Maillard et al.): UCB1 pulls any suboptimal arm, up to any time T, at most **(8/Δ_a²) ln T + 1 + π²/3** times in expectation. Multiplying by Δ_a and summing gives **R_T ≤ 8 Σ_{a:Δ_a>0} (ln T / Δ_a) + (1 + π²/3) Σ_a Δ_a = O(K log T / Δ_min)**. This matches the Lai–Robbins order up to constants.
**Relevance to Middle Cop:** This is the default "learning Middle Cop" baseline for the simulation: an agent that does not observe the co-actor but treats stance choice as a two-armed bandit. The finite-time bound gives an analytic benchmark the ABM can be checked against (a validation step for ODD "Submodels").

### 9. Auer, Cesa-Bianchi, Freund & Schapire (2002) — Exp3 (adversarial bandits)
**APA 7:** Auer, P., Cesa-Bianchi, N., Freund, Y., & Schapire, R. E. (2002). The nonstochastic multiarmed bandit problem. *SIAM Journal on Computing, 32*(1), 48–77. https://doi.org/10.1137/S0097539701398375
**Verified via:** https://www.microsoft.com/en-us/research/?p=579916 (venue, vol./pages, abstract); DBLP BibTeX https://dblp.uni-trier.de/rec/bibtex/journals/siamcomp/AuerCFS02
**Evidence grade:** A
**Annotation:** The paper makes no statistical assumptions: an adversary has full control over the payoffs. Over T plays, the per-round payoff of Exp3 approaches that of the best single arm at rate **O(T^{−1/2})** (equivalently, cumulative regret O(√T) for fixed K), and the paper proves a matching lower bound. (A precursor appeared at FOCS 1995 as "Gambling in a rigged casino.") I did not verify the explicit constant/K-dependence from the primary text, so do not quote one without checking it.
**Relevance to Middle Cop:** Co-actors and targets are adaptive, not stationary, and may even work against the Middle Cop (e.g., a sibling who games the "good cop"). Exp3 gives the robustness guarantee for a Middle Cop that assumes nothing about how the co-actor behaves. Compare it with UCB1 to show what is gained by *modelling* the co-actor rather than treating it as adversarial noise.

### 10. Garivier & Moulines (2011) — switching (piecewise-stationary) bandits
**APA 7:** Garivier, A., & Moulines, E. (2011). On upper-confidence bound policies for switching bandit problems. In *Algorithmic Learning Theory (ALT 2011)* (Lecture Notes in Computer Science, Vol. 6925, pp. 174–188). Springer. https://doi.org/10.1007/978-3-642-24412-4_16
**Verified via:** https://mlanthology.org/alt/2011/garivier2011alt-upperconfidence ; https://researchr.org/publication/GarivierM11 ; bounds from the arXiv version https://ar5iv.labs.arxiv.org/html/0805.3415
**Evidence grade:** A
**Annotation:** This paper analyses Discounted-UCB and Sliding-Window-UCB when arm distributions change abruptly at Υ_T unknown breakpoints. Verified bounds (arXiv 0805.3415): D-UCB has regret **O(√(Υ_T T) log T)** and SW-UCB has **O(√(Υ_T T log T))** when tuned with knowledge of Υ_T and T. Any policy suffers **Ω(√T)** on a two-breakpoint construction, so both are optimal up to log factors. (The volume editors were not verified and are left out on purpose. Add them only after checking the Springer page for the DOI.)
**Relevance to Middle Cop:** A target's need flips (e.g., from needing support to needing challenge) at unknown times. This is exactly a switching bandit. SW-UCB is the formal model of a Middle Cop that weights recent observations ("observe the situation now"). Breakpoint count Υ_T quantifies how volatile the situation is, a natural ABM parameter.

### 11. Besbes, Gur & Zeevi (2014) — variation-budget non-stationary bandits
**APA 7:** Besbes, O., Gur, Y., & Zeevi, A. (2014). Stochastic multi-armed-bandit problem with non-stationary rewards. In *Advances in Neural Information Processing Systems 27* (pp. 199–207). Curran Associates. https://proceedings.neurips.cc/paper/2014/hash/903ce9225fca3e988c2af215d4e544d3-Abstract.html
**Verified via:** https://www.gsb.stanford.edu/faculty-research/publications/stochastic-multi-armed-bandit-problem-non-stationary-rewards (NIPS 27, pp. 199–207); https://ar5iv.arxiv.org/html/1405.3316 (extended version: *Stochastic Systems*, 2019, 9(4), 319–337)
**Evidence grade:** A
**Annotation:** Mean rewards may drift subject to a total-variation budget V_T. The minimax regret is of order **(K V_T)^{1/3} T^{2/3}**. It ranges from **T^{2/3}** (constant V_T) to **linear in T** (V_T growing linearly), and the proposed policies are minimax-optimal up to a log K factor. This makes the link between the amount of allowed variation and the achievable regret precise, and it bridges the stochastic and adversarial settings.
**Relevance to Middle Cop:** This gives a *proved* trade-off the paper can cite directly: the faster the target's needs drift, the more any stance-learner must lose, and when the drift is linear, learning without observation is worthless. That gives a formal reason why the Middle Cop needs *direct observation of the co-actor and the target* (side information) rather than trial-and-error alone.

### 12. Lattimore & Szepesvári (2020) — *Bandit Algorithms*
**APA 7:** Lattimore, T., & Szepesvári, C. (2020). *Bandit algorithms*. Cambridge University Press. https://doi.org/10.1017/9781108571401
**Verified via:** https://www.cambridge.org/core/books/bandit-algorithms/8E39FD004E6CE036680F90DD0C6F09FC ; https://assets.cambridge.org/97811084/86828/copyright/9781108486828_copyright_info.pdf (hardback ISBN 9781108486828)
**Evidence grade:** A (authoritative textbook)
**Annotation:** This is the reference textbook (536 pp.) covering stochastic, adversarial and Bayesian bandits, lower bounds, linear and contextual bandits, non-stationary bandits, and Thompson sampling. Use it as the single citation for standard definitions (regret, sub-Gaussian rewards, minimax vs. instance-dependent bounds) and for the textbook proofs of the UCB, Exp3 and Lai–Robbins results.
**Relevance to Middle Cop:** It is the notational anchor for the formal section, so the propositions can be stated in standard regret language and reviewers can check them against a textbook.

### 13. Langford & Zhang (2007) — Epoch-Greedy (contextual bandits)
**APA 7:** Langford, J., & Zhang, T. (2007). The epoch-greedy algorithm for multi-armed bandits with side information. In *Advances in Neural Information Processing Systems 20* (pp. 817–824). https://papers.nips.cc/paper/2007/hash/4b04a686b0ad13dce35fa99fa4161c65-Abstract.html
**Verified via:** https://proceedings.neurips.cc/paper/2007/hash/4b04a686b0ad13dce35fa99fa4161c65-Abstract.html ; NeurIPS metadata JSON (pp. 817–824)
**Evidence grade:** A
**Annotation:** This paper formalises bandits with observable side information (contextual bandits). Epoch-Greedy alternates exploration and exploitation epochs, needs no knowledge of the horizon T, and has regret controlled by a supervised-learning sample-complexity term S, scaling as **O(T^{2/3} S^{1/3})** or better. (Some versions are titled "...for contextual multi-armed bandits"; the NeurIPS proceedings title is used here.)
**Relevance to Middle Cop:** The Middle Cop is a contextual bandit: the context is the co-actor's observed stance plus the target's state, and the arms are the stances. This paper shows that context can be used to learn a *policy* (a stance as a function of the situation), not a single best stance. This is the formal difference between Middle Cop and "always good cop."

### 14. Li, Chu, Langford & Schapire (2010) — LinUCB
**APA 7:** Li, L., Chu, W., Langford, J., & Schapire, R. E. (2010). A contextual-bandit approach to personalized news article recommendation. In *Proceedings of the 19th International Conference on World Wide Web (WWW '10)* (pp. 661–670). ACM. https://doi.org/10.1145/1772690.1772758
**Verified via:** https://arxiv.org/abs/1003.0146 (related DOI listed); https://www.doi.org/10.1145/1772690.1772758
**Evidence grade:** B
**Annotation:** This paper introduces LinUCB: the expected reward of each arm is linear in a context vector, and the algorithm chooses the arm with the highest upper confidence bound on that linear prediction. On a Yahoo! Front Page dataset of over 33 million events it reports a 12.5% click lift over a context-free bandit, with offline replay evaluation.
**Relevance to Middle Cop:** LinUCB is a concrete, implementable algorithm for the ABM's "learning Middle Cop": a linear model of target improvement given features (co-actor stance, target deficit), with optimism under uncertainty. It also gives empirical evidence that context-aware choice beats context-free choice, which matches the paper's central claim.

### 15. Cesa-Bianchi & Lugosi (2006) — *Prediction, Learning, and Games*
**APA 7:** Cesa-Bianchi, N., & Lugosi, G. (2006). *Prediction, learning, and games*. Cambridge University Press. https://doi.org/10.1017/CBO9780511546921
**Verified via:** https://cesa-bianchi.di.unimi.it/predbook/ ; https://search.ub.tum.de/vufind/Record/DE-604.BV043944088 (DOI); https://assets.cambridge.org/97805218/41085/copyright/9780521841085_copyright.pdf (ISBN 978-0-521-84108-5)
**Evidence grade:** A (authoritative monograph)
**Annotation:** This is the standard monograph on prediction with expert advice: exponentially weighted forecasters, regret against the best expert, tracking the best expert (shifting experts), bandit feedback, and the links between no-regret learning and equilibria in repeated games.
**Relevance to Middle Cop:** Treat "good cop" and "bad cop" as two experts. The Middle Cop is then a forecaster that tracks the best expert *as it shifts* over time. The "tracking the best expert" results give a formal guarantee for switching stances, and the game-theory chapters connect to the bib_04 (game theory) domain.

### 16. Zinkevich (2003) — online convex programming
**APA 7:** Zinkevich, M. (2003). Online convex programming and generalized infinitesimal gradient ascent. In *Proceedings of the Twentieth International Conference on Machine Learning (ICML 2003)* (pp. 928–936). AAAI Press. https://cdn.aaai.org/ICML/2003/ICML03-120.pdf
**Verified via:** https://mlanthology.org/icml/2003/zinkevich2003icml-online (pp. 928–936); https://aaai.org/?p=70848 ; PDF XMP metadata on the gwern.net copy (lists pp. 928–935. **Page-range discrepancy, 928–935 vs 928–936; the published sources disagree.**)
**Evidence grade:** A
**Annotation:** This paper defines the online convex optimisation (OCO) framework and shows that projected online gradient descent ("Greedy Projection") with step size η_t ∝ t^{−1/2} attains **O(√T)** regret against the best fixed point in hindsight. It also gives a dynamic-regret guarantee against slowly moving comparators and extends the results to infinitesimal gradient ascent in repeated games. Canonical modern statement (Hazan, below, Thm 3.1): **Regret_T ≤ (3/2) G D √T** with η_t = D/(G√t). I could not extract Zinkevich's own constants from the PDF.
**Relevance to Middle Cop:** If stance is a continuous variable s ∈ [0,1] (0 = pure support, 1 = pure challenge) rather than binary, Middle Cop learning is OCO. Zinkevich's dynamic-regret result is the formal tool for tracking a target need that moves.

### 17. Hazan (2016) — *Introduction to Online Convex Optimization*
**APA 7:** Hazan, E. (2016). Introduction to online convex optimization. *Foundations and Trends in Optimization, 2*(3–4), 157–325. https://doi.org/10.1561/2400000013
**Verified via:** https://nowpublishers.com/article/Details/OPT-013 (2016; vol. 2, no. 3–4, pp. 157–325). Theorem statements checked in the 2nd edition, https://ar5iv.labs.arxiv.org/html/1909.05207. **Note:** the monograph's front matter gives the preferred citation year as 2015; the publisher listing uses 2016.
**Evidence grade:** A (authoritative monograph)
**Annotation:** Verified (2nd ed., arXiv:1909.05207): **Theorem 3.1:** online gradient descent with η_t = D/(G√t) guarantees **Regret_T ≤ (3/2)·G·D·√T** for all T ≥ 1. **Theorem 3.2:** any OCO algorithm incurs **Ω(D G √T)** regret in the worst case, even when losses are i.i.d. **Theorem 1.5 (Hedge):** Σ_t x_tᵀℓ_t ≤ Σ_t ℓ_t(i*) + ε Σ_t x_tᵀℓ_t² + (log N)/ε. (Verify theorem numbering against the 2016 edition before citing numbers.)
**Relevance to Middle Cop:** It provides the matching upper and lower bounds for a continuous-stance Middle Cop and a clean proof template for the paper's propositions. The Ω(√T) bound even in stationary settings is a useful sober reminder for the discussion.

---

## C. Computational modelling as theory building; ABM documentation

### 18. Epstein (1999) — generative social science
**APA 7:** Epstein, J. M. (1999). Agent-based computational models and generative social science. *Complexity, 4*(5), 41–60. https://doi.org/10.1002/(SICI)1099-0526(199905/06)4:5<41::AID-CPLX9>3.0.CO;2-F
**Verified via:** Crossref API record (vol. 4, issue 5, pp. 41–60; DOI as given); https://ui.adsabs.harvard.edu/abs/1999Cmplx...4e..41E/abstract
**Evidence grade:** C (foundational methodological paper)
**Annotation:** This paper sets out the generativist position, usually summarised as "if you didn't grow it, you didn't explain its emergence." Check the exact wording against the paper before quoting it. A macro-pattern is explained when a population of heterogeneous, boundedly rational agents interacting locally can generate it. It positions ABMs as a new scientific instrument and discusses their relation to deduction and induction.
**Relevance to Middle Cop:** It justifies the simulation's role: the paper should *grow* target outcomes (e.g., better developmental trajectories under good cop + Middle Cop than under two fixed-stance actors) from local stance rules, not just assert them. (Note a second DOI variant ending "3.3.CO;2-6" appears on ADS; Crossref returns "3.0.CO;2-F", so use the Crossref one.)

### 19. Epstein (2008) — "Why model?"
**APA 7:** Epstein, J. M. (2008). Why model? *Journal of Artificial Societies and Social Simulation, 11*(4), 12. https://www.jasss.org/11/4/12.html
**Verified via:** https://www.jasss.org/11/4/12.html
**Evidence grade:** C
**Annotation:** This paper argues that everyone who projects or imagines consequences is already modelling, so the only choice is between implicit and explicit models. It lists 16 reasons to build models other than prediction, among them explanation, guiding data collection, illuminating core dynamics, discovering new questions, and "revealing the apparently simple … to be complex, and vice versa."
**Relevance to Middle Cop:** It pre-empts the reviewer objection "your ABM does not predict real families." The Middle Cop model's goals are explanation, illuminating core dynamics, and generating testable questions. It is the standard JASSS citation for this framing.

### 20. Smaldino (2017) — "Models are stupid, and we need more of them"
**APA 7:** Smaldino, P. E. (2017). Models are stupid, and we need more of them. In R. R. Vallacher, S. J. Read, & A. Nowak (Eds.), *Computational social psychology* (pp. 311–331). Routledge. https://doi.org/10.4324/9781315173726-14
**Verified via:** Crossref https://api.crossref.org/works/10.4324/9781315173726-14 (author, title, pp. 311–331, Routledge 2017); editors via https://www.routledge.com/Computational-Social-Psychology/Vallacher-Read-Nowak/p/book/9781138951655
**Evidence grade:** C
**Annotation:** This chapter argues that formal models are deliberately "stupid" (simplified), and that this is what makes them useful. Verbal theories hide assumptions, while models expose them and make them open to criticism. It calls for many simple models in social psychology rather than a few complex ones.
**Relevance to Middle Cop:** It defends the deliberately minimal two-stance (support/challenge), three-agent model, and it supports presenting the formal model as a precise version of a verbal folk concept rather than a full account of parenting.

### 21. Guest & Martin (2021) — modelling forces theory building
**APA 7:** Guest, O., & Martin, A. E. (2021). How computational modeling can force theory building in psychological science. *Perspectives on Psychological Science, 16*(4), 789–802. https://doi.org/10.1177/1745691620970585
**Verified via:** Crossref record (vol. 16, issue 4, pp. 789–802; DOI as given)
**Evidence grade:** C
**Annotation:** This paper introduces a "path function" model of research (framework → theory → specification → implementation → hypothesis → data) and argues that writing a computational implementation forces theorists to fill gaps that verbal theory leaves open. Some theories turn out to be inconsistent or underspecified only when someone tries to implement them.
**Relevance to Middle Cop:** This is the best-fitting methodological frame for the whole project: the verbal "Middle Cop" idea is turned into a specification (propositions) and an implementation (ABM). The paper should say explicitly which ambiguities the implementation forced it to resolve (e.g., what counts as "what the target is missing").

### 22. Robinaugh, Haslbeck, Ryan, Fried & Waldorp (2021) — formal theory as toolkit
**APA 7:** Robinaugh, D. J., Haslbeck, J. M. B., Ryan, O., Fried, E. I., & Waldorp, L. J. (2021). Invisible hands and fine calipers: A call to use formal theory as a toolkit for theory construction. *Perspectives on Psychological Science, 16*(4), 725–743. https://doi.org/10.1177/1745691620974697
**Verified via:** Crossref record (vol. 16, issue 4, pp. 725–743; DOI as given)
**Evidence grade:** C
**Annotation:** This paper argues that psychology's theory problem calls for formal theories that can be simulated to check whether they produce the target phenomena. It proposes a step-by-step method: identify robust phenomena, formulate a prototheory, develop a formal model, check its adequacy against the phenomena, and evaluate its overall value. A worked example of panic disorder is given.
**Relevance to Middle Cop:** It gives a concrete procedure the paper can follow and cite: the phenomena are the known benefits of combining support with challenge (from the psychology domain bibliographies), the prototheory is the complementary-residual principle, the formal model is the propositions plus the ABM, and the adequacy check is whether the simulation reproduces those phenomena.

### 23. Grimm et al. (2006) — original ODD protocol
**APA 7:** Grimm, V., Berger, U., Bastiansen, F., Eliassen, S., Ginot, V., Giske, J., Goss-Custard, J., Grand, T., Heinz, S. K., Huse, G., Huth, A., Jepsen, J. U., Jørgensen, C., Mooij, W. M., Müller, B., Pe'er, G., Piou, C., Railsback, S. F., Robbins, A. M., … DeAngelis, D. L. (2006). A standard protocol for describing individual-based and agent-based models. *Ecological Modelling, 198*(1–2), 115–126. https://doi.org/10.1016/j.ecolmodel.2006.04.023
**Verified via:** Crossref record (28 authors; vol. 198, issue 1–2, pp. 115–126; DOI as given)
**Evidence grade:** A (community standard)
**Annotation:** This paper introduced ODD (Overview, Design concepts, Details) as a standard format for describing individual-/agent-based models. It was tested by 28 modellers to make model descriptions complete, readable and replicable.
**Relevance to Middle Cop:** It is the required provenance citation when stating that the ABM is documented with ODD. (APA 7: list the first 19 authors, an ellipsis, then the final author.)

### 24. Grimm et al. (2010) — ODD first update
**APA 7:** Grimm, V., Berger, U., DeAngelis, D. L., Polhill, J. G., Giske, J., & Railsback, S. F. (2010). The ODD protocol: A review and first update. *Ecological Modelling, 221*(23), 2760–2768. https://doi.org/10.1016/j.ecolmodel.2010.08.019
**Verified via:** Crossref record (vol. 221, issue 23, pp. 2760–2768; DOI as given)
**Evidence grade:** A
**Annotation:** This paper reviews the first years of ODD use and revises the protocol: it clarifies the elements, restructures the design concepts, and responds to criticisms.
**Relevance to Middle Cop:** It is cited alongside the 2006 and 2020 papers in the ODD statement, following JASSS convention.

### 25. Grimm et al. (2020) — ODD second update (JASSS)
**APA 7:** Grimm, V., Railsback, S. F., Vincenot, C. E., Berger, U., Gallagher, C., DeAngelis, D. L., Edmonds, B., Ge, J., Giske, J., Groeneveld, J., Johnston, A. S. A., Milles, A., Nabe-Nielsen, J., Polhill, J. G., Radchuk, V., Rohwäder, M.-S., Stillman, R. A., Thiele, J. C., & Ayllón, D. (2020). The ODD protocol for describing agent-based and other simulation models: A second update to improve clarity, replication, and structural realism. *Journal of Artificial Societies and Social Simulation, 23*(2), 7. https://doi.org/10.18564/jasss.4259
**Verified via:** https://www.jasss.org/23/2/7.html ; Crossref record
**Evidence grade:** A (current community standard; published in the target journal)
**Annotation:** This is the current ODD version. It has **seven elements**: (1) Purpose and patterns; (2) Entities, state variables and scales; (3) Process overview and scheduling; (4) Design concepts (11 concepts, extensible); (5) Initialisation; (6) Input data; (7) Submodels. It adds guidance for social-science models, stresses "patterns" for structural realism, and states that the O/D/D labels are not to be used as headings.
**Relevance to Middle Cop:** It is the exact template for the paper's ODD appendix, from the target journal itself. The "Purpose and patterns" element should list the empirical patterns (from the psychology bibliographies) that the Middle Cop model is meant to reproduce.

### 26. Wilensky & Rand (2015) — ABM textbook
**APA 7:** Wilensky, U., & Rand, W. (2015). *An introduction to agent-based modeling: Modeling natural, social, and engineered complex systems with NetLogo*. MIT Press.
**Verified via:** https://penguinrandomhouse.com/books/657114/an-introduction-to-agent-based-modeling-by-uri-wilensky-and-william-rand ; https://www.jstor.org/stable/j.ctt17kk851 ; ISBN 978-0-262-73189-8 (multiple retailer listings)
**Evidence grade:** A (standard textbook)
**Annotation:** This is a comprehensive textbook on ABM methodology using NetLogo: model design, verification, validation, replication, and analysis of ABM output (including parameter sweeps and sensitivity analysis).
**Relevance to Middle Cop:** It is a reference for verification/validation/replication practice in the simulation section, especially "docking" the ABM against analytic results (the bandit bounds above).

### 27. Railsback & Grimm (2019) — ABM textbook, 2nd ed.
**APA 7:** Railsback, S. F., & Grimm, V. (2019). *Agent-based and individual-based modeling: A practical introduction* (2nd ed.). Princeton University Press.
**Verified via:** https://press.princeton.edu/isbn/9780691190822 ; Crossref book DOI record 10.2307/jj.28274141
**Evidence grade:** A (standard textbook)
**Annotation:** This is a practical textbook by the ODD authors. It covers model design, ODD documentation, pattern-oriented modelling, sensitivity analysis, and the "theory development" use of ABMs (contrasting alternative behavioural submodels against observed patterns).
**Relevance to Middle Cop:** Its pattern-oriented "theory development" cycle fits comparing alternative stance rules (fixed good cop, fixed bad cop, random, mimic, Middle Cop/complementary) against target patterns, which is the core simulation experiment.

### 28. Hu & Keller (2015) — ABM of child maltreatment and prevention (JASSS)
**APA 7:** Hu, X., & Keller, N. (2015). Agent-based modeling and simulation of child maltreatment and child maltreatment prevention. *Journal of Artificial Societies and Social Simulation, 18*(3), 6. https://doi.org/10.18564/jasss.2783
**Verified via:** https://www.jasss.org/18/3/6.html
**Evidence grade:** D (tangential application; peer-reviewed)
**Annotation:** This ABM covers social-ecological factors at the individual, relationship and community levels, with behavioural/cognitive submodels for parent agents. It is used to compare prevention strategies (community resource centre, neighbourhood stress reduction, building social connections). It does **not** model allocation of parent training itself; that was earlier preliminary work (Keller & Hu, 2013, not verified here).
**Relevance to Middle Cop:** It is a JASSS precedent for modelling caregiving/parenting dynamics with ABMs. It shows the journal accepts family-process models, and it is a contrast case: its parent agents have fixed behavioural tendencies, not stances that adapt to a co-caregiver.

### 29. Gostoli & Silverman (2020) — ABM of care provision in kinship networks
**APA 7:** Gostoli, U., & Silverman, E. (2020). Social and child care provision in kinship networks: An agent-based model. *PLoS ONE, 15*(12), e0242779. https://doi.org/10.1371/journal.pone.0242779
**Verified via:** https://pmc.ncbi.nlm.nih.gov/articles/PMC7710125
**Evidence grade:** D (tangential application; peer-reviewed)
**Annotation:** This ABM covers informal and paid social care and child care in the UK. Agents decide whether to provide care themselves or buy it for kin, based on health, employment, finances, and social/physical distance. In policy experiments, only a 50% state contribution to formal care substantially reduces unmet need, and policies aimed at one type of care spill over onto the other.
**Relevance to Middle Cop:** It is the closest verified ABM of *who supplies what kind of support to whom within a family network*. Its spill-over finding (one provider's input changes others' optimal inputs) is a structural analogue of complementarity. Its decision rules are economic, not stance-based, which shows the gap the Middle Cop model fills.

---

## Excluded (could not verify, or verified but out of scope)

- **A dedicated survey of role-based MARL.** Searches returned only general MARL surveys (e.g., arXiv 2312.10256, 2507.10142) and a Springer method paper on dynamic role discovery (doi 10.1007/s40747-023-01071-x). I could not confirm any of them as a *role-based MARL survey* with full metadata, so none is included. Excluded.
- **Keller & Hu (2013), parent-training resource allocation with an ABM** (Springer chapter, doi 10.1007/978-3-642-37210-0_2 appears in search snippets). Not independently verified (title/venue/pages not confirmed). Excluded.
- **Explicit constants for Exp3** (e.g., "2√(e−1)·√(gK ln K)"). The primary PDF could not be text-extracted and no verified secondary source quoted them. Only the O(T^{−1/2}) per-round rate is asserted (entry 9).
- **Zinkevich (2003) exact Theorem 1 constants.** Not extracted from the primary source. Only the O(√T) order and Hazan's restatement are asserted (entries 16–17).
- **Freund & Schapire (1997) Hedge, original paper.** Not searched or verified. Hedge is cited only through Hazan (2016).

## Counter-evidence / tensions

1. **The novelty of "complementary residual" is limited by credit-assignment theory.** Difference utilities (Wolpert & Tumer, 2001) and counterfactual baselines (Foerster et al., 2018) already formalise "an agent's value is its marginal contribution with others held fixed." Reviewers at JASSS/Cognitive Science may see the Middle Cop as a re-labelling. The defensible novelty is (a) applying it to a *target's* developmental need with two opposite, non-additive stances, (b) the observational diagnosis step, and (c) the link to the psychology of support/challenge. Do not claim the marginal-contribution idea itself as new.
2. **Learning-theoretic floors cut against an "always right" Middle Cop.** Lai–Robbins (Ω(log T)), the Ω(√T) bound for switching bandits (Garivier & Moulines), and the (K V_T)^{1/3} T^{2/3} rate under drift (Besbes et al.) show that any agent who must *learn* the needed stance will mis-stance a non-vanishing number of times. When needs drift at a linear rate, no learner can do better than linear regret. So propositions claiming the Middle Cop is optimal must assume the target's need is *observable* (perfect or noisy diagnosis), or must state regret, not optimality. This constrains how the "proved conclusion" can be worded.
3. **Non-stationarity is two-sided.** The co-actor may also adapt to the Middle Cop (Hernandez-Leal et al., 2017; Buşoniu et al., 2008). If the good cop softens further *because* a bad cop is present, complementary adaptation can drive the stances apart into polarised extremes rather than balance. The ABM should test whether co-adaptation converges or oscillates. This is a real risk to the main claim, not a nuisance.
4. **Adversarial vs. stochastic framing.** UCB-style guarantees assume stochastic rewards; Exp3 handles adversaries but at O(√T) rather than O(log T) cost. Which framing applies to a sibling/target is an empirical question, and the regret guarantees change by orders of magnitude between them.
5. **Methodology critiques of ABMs.** Epstein (2008) and Smaldino (2017) defend explanation without prediction, but the same literature (Robinaugh et al., 2021; Railsback & Grimm, 2019) demands that the model reproduce *independently established* patterns. Without empirical patterns from the psychology domain, the ABM risks being a demonstration of its own assumptions.
6. **Bibliographic inconsistencies to handle carefully:** Zinkevich (2003) pages are 928–936 (mlanthology/DBLP) vs. 928–935 (PDF metadata). Hazan's monograph year is 2016 (publisher) vs. 2015 (front matter). Hernandez-Leal et al. is arXiv-only (2017; v2 2019). The RODE result count is 9/14 (ICLR) vs. 10/14 (arXiv v1). The Epstein (1999) DOI has two variants (use the Crossref one).
