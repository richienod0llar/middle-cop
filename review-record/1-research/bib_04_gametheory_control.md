# Stage 1 — Bibliography 04: Game theory, evolutionary dynamics, control theory, cybernetics

Domain agent: game theory / evolutionary dynamics / control / cybernetics.
Verification date: 2026-12-20. I checked every included entry against Crossref metadata (api.crossref.org/works/<DOI>) or a publisher or library record. I list the verification URL for each. Grades: **A** = primary record (DOI/publisher/Crossref) confirms the metadata, and the primary text or an authoritative abstract confirms the content claim; **B** = metadata confirmed, but the content claim rests on an abstract or a reliable secondary source; **C** = metadata confirmed only in part (noted in the entry).

Proposition key: P1 complementary residual minimises convex loss · P2 duplicate stances redundant · P3 adaptive dominates fixed, gap = Var(residual) · P4 misdiagnosis cost / shrinkage · P5 n simultaneous best-responders become unstable (n·k<2), fixed by damping or turn-taking · P6 switching cost → hysteresis / threshold · P7 regret when need is learned · P8 requisite-variety lower bound.

---

## A. Conditional strategies and evolutionary dynamics

### 1. Nowak & Sigmund (1993)
Nowak, M., & Sigmund, K. (1993). A strategy of win-stay, lose-shift that outperforms tit-for-tat in the Prisoner's Dilemma game. *Nature, 364*(6432), 56–58. https://doi.org/10.1038/364056a0
- Verified via: https://api.crossref.org/works/10.1038/364056a0 ; https://www.nature.com/articles/364056a0 ; PubMed 8316296
- Evidence grade: A (metadata); B (content, from abstract)
- Annotation: Evolutionary simulations of the iterated Prisoner's Dilemma with noise. The state-contingent rule Pavlov (win-stay, lose-shift) beats tit-for-tat: it corrects mistakes, and it exploits unconditional cooperators. A conditional strategy that reacts to the last outcome beats both fixed strategies and simpler reactive ones.
- Relevance: Canonical precedent for P3, in spirit: a rule that conditions on the situation beats fixed rules. Note the difference. WSLS conditions on *own payoff feedback*, but the Middle Cop conditions on *the target's residual need given the other actors' stances*. That difference is our novelty claim. WSLS is also self-correcting under noise, which is relevant to P4.

### 2. Kraines & Kraines (1989)
Kraines, D., & Kraines, V. (1989). Pavlov and the prisoner's dilemma. *Theory and Decision, 26*(1), 47–79. https://doi.org/10.1007/BF00134056
- Verified via: https://api.crossref.org/works/10.1007/BF00134056 ; https://link.springer.com/article/10.1007/BF00134056
- Evidence grade: A (metadata); B (content)
- Annotation: Introduces "Pavlov", a strategy that learns to cooperate or defect through reward and punishment. The paper estimates how long Pavlov takes to learn cooperation. Pavlov learns to cooperate with its clone faster than with tit-for-tat.
- Relevance: Early learning-based contingent strategy. Supports P7 (learning the right stance takes time; learning speed depends on the partner). One *Nature* reference list cites this as 1988, pp. 47–63. That is wrong: Crossref confirms 1989, pp. 47–79.

### 3. Imhof, Fudenberg & Nowak (2007)
Imhof, L. A., Fudenberg, D., & Nowak, M. A. (2007). Tit-for-tat or win-stay, lose-shift? *Journal of Theoretical Biology, 247*(3), 574–580. https://doi.org/10.1016/j.jtbi.2007.03.027
- Verified via: https://api.crossref.org/works/10.1016/j.jtbi.2007.03.027 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC2460568
- Evidence grade: A (metadata); B (content)
- Annotation: A finite-population mutation–selection model with ALLD, ALLC, TFT and WSLS. TFT is never selected itself, but it lowers the selection threshold that lets WSLS take over. WSLS is favoured when the benefit-to-cost ratio is high enough.
- Relevance: Shows that a contingent strategy's advantage depends on the *population context*, i.e. on which other strategies are present. That matches the Middle Cop's premise that the best stance depends on the other actors. It also cautions against P3: dominance by the adaptive rule holds only under conditions (here, b/c thresholds). We should state the conditions of our dominance result just as explicitly. (Crossref gives the August 2007 issue date; PMC gives 24 Mar 2007 as e-pub.)

### 4. Axelrod (1984)
Axelrod, R. (1984). *The evolution of cooperation*. Basic Books. (ISBN 0-465-02121-2)
- Verified via: https://jmvidal.cse.sc.edu/lib/axelrod:84.html ; https://en.wikipedia.org/wiki/The_Evolution_of_Cooperation (front-matter scan cited there: cloth 0-465-02122-0, paper 0-465-02121-2)
- Evidence grade: A (metadata, a book); content well known
- Annotation: Computer tournaments of the iterated PD. Tit-for-tat, a contingent strategy that is nice, retaliatory, forgiving and clear, wins. Axelrod argues that being *provocable but forgiving* sustains cooperation.
- Relevance: TFT mixes the "good cop" (cooperate) and "bad cop" (retaliate) depending on the partner's last move. It is the best-known dyadic ancestor of the Middle Cop. Our framework differs: it is *triadic*. It responds to the target's need *net of other helpers' stances*, not to a single partner's behaviour.

### 5. Axelrod & Hamilton (1981)
Axelrod, R., & Hamilton, W. D. (1981). The evolution of cooperation. *Science, 211*(4489), 1390–1396. https://doi.org/10.1126/science.7466396
- Verified via: https://api.crossref.org/works/10.1126/science.7466396
- Evidence grade: A
- Annotation: Shows that TFT is collectively stable (an ESS-like property) when the probability of future interaction is high enough. Cooperation based on reciprocity can start, survive and resist invasion.
- Relevance: Formal stability analysis of a contingent strategy. Useful when we ask whether a population of Middle Cops is evolutionarily stable against fixed good cops and bad cops (a possible extension of P3).

### 6. Hofbauer & Sigmund (2003)
Hofbauer, J., & Sigmund, K. (2003). Evolutionary game dynamics. *Bulletin of the American Mathematical Society, 40*(4), 479–519. https://doi.org/10.1090/S0273-0979-03-00988-1
- Verified via: https://api.crossref.org/works/10.1090/s0273-0979-03-00988-1
- Evidence grade: A (metadata); B (content)
- Annotation: Survey of replicator, best-response, imitation and adaptive dynamics, and of their convergence and non-convergence (cycles, chaos).
- Relevance: Reference text for the dynamical methods behind P5. Best-response dynamics need not converge, and the survey is the standard place to cite that.

---

## B. Role asymmetry, anti-coordination, complements and substitutes

### 7. Maynard Smith & Price (1973)
Maynard Smith, J., & Price, G. R. (1973). The logic of animal conflict. *Nature, 246*(5427), 15–18. https://doi.org/10.1038/246015a0
- Verified via: https://api.crossref.org/works/10.1038/246015a0
- Evidence grade: A
- Annotation: Introduces the evolutionarily stable strategy (ESS) and the Hawk–Dove contest. When the cost of fighting exceeds the value of the resource, the ESS is a mixed population of aggressive and conciliatory types.
- Relevance: Hawk–Dove is an anti-coordination game: the best reply to "hawk" is "dove" and vice versa. That is the payoff structure behind "complement whatever stance others take" (P1, P2). It is a formal ancestor of the idea that the stable mix of firm and soft roles depends on frequency.

### 8. Maynard Smith & Parker (1976)
Maynard Smith, J., & Parker, G. A. (1976). The logic of asymmetric contests. *Animal Behaviour, 24*(1), 159–175. https://doi.org/10.1016/S0003-3472(76)80110-8
- Verified via: https://api.crossref.org/works/10.1016/S0003-3472(76)80110-8
- Evidence grade: A (metadata); B (content)
- Annotation: Shows that an *uncorrelated* asymmetry, such as owner vs intruder, can settle contests. A conditional strategy such as "Bourgeois" (hawk if owner, dove if intruder) is an ESS and avoids costly escalation.
- Relevance: Strong precedent. Here a *role-conditional* strategy is evolutionarily stable because it uses a cue to assign complementary roles. The Middle Cop extends this: the conditioning cue is the *observed stance of the co-actor plus the target's need*, not an arbitrary role label. This partly anticipates the idea that conditioning on a situational cue produces complementary roles (P1/P2). Cite it as prior art.

### 9. Holmström (1982)
Holmström, B. (1982). Moral hazard in teams. *The Bell Journal of Economics, 13*(2), 324–340. https://doi.org/10.2307/3003457
- Verified via: https://api.crossref.org/works/10.2307/3003457 ; https://ideas.repec.org/a/rje/bellje/v13y1982iautumnp324-340.html
- Evidence grade: A (metadata); B (content)
- Annotation: In team production with unobservable individual inputs, no budget-balancing sharing rule makes the efficient effort profile a Nash equilibrium. Free riding is unavoidable unless a budget-breaking principal is added.
- Relevance: Relevant to P2 and P5. When several agents contribute to one joint "correction", each one's incentive to adjust depends on the others. Holmström gives under-provision, while our P5 gives over-provision when everyone fully best-responds. The two together bracket the problem. P2's "duplicate stances are redundant" is the substitutes case, so contrast it with item 10.

### 10. Milgrom & Roberts (1990)
Milgrom, P., & Roberts, J. (1990). The economics of modern manufacturing: Technology, strategy, and organization. *American Economic Review, 80*(3), 511–528.
- Verified via: https://ideas.repec.org/a/aea/aecrev/v80y1990i3p511-28.html ; https://econpapers.repec.org/RePEc:aea:aecrev:v:80:y:1990:i:3:p:511-28
- Evidence grade: B (metadata confirmed by RePEc; no DOI; I could not confirm the JSTOR stable ID, so I omit it)
- Annotation: Models the firm with supermodular objectives. Complementary activities (each raises the marginal return of the others) are adopted together. The comparative statics need neither differentiability nor convexity.
- Relevance: Gives the formal language for P2. Same-sign stances (two bad cops) are *substitutes* in correcting the residual: diminishing or negative marginal value, i.e. submodular. Opposite, complementary stances fill different gaps. We can frame P2 as "duplicate stances are strategic substitutes". Supermodularity tools (Topkis) may give our comparative statics without convexity.

### 11. Monderer & Shapley (1996)
Monderer, D., & Shapley, L. S. (1996). Potential games. *Games and Economic Behavior, 14*(1), 124–143. https://doi.org/10.1006/game.1996.0044
- Verified via: https://tildesites.bowdoin.edu/~mirfan/files/3210/Monderer_Shapley_1996_Potential%20Games.pdf (journal header: GEB 14, 124–143, 1996); DOI as listed in the Wikipedia "Potential game" reference list
- Evidence grade: A (metadata from the article's PDF header); B (content)
- Annotation: Defines potential games. In finite (generalized ordinal) potential games every sequence of *unilateral* improvement steps is finite (the finite improvement property), so sequential better-reply dynamics reach a pure Nash equilibrium.
- Relevance: Supports the *turn-taking* fix in P5. If agents update one at a time in a potential game, myopic best responses converge. If all update at once, they can cycle. Our "one Middle Cop at a time" fix is an instance of this known result. Cite it; do not claim it as new.

---

## C. Best-response overshooting, cycling and crowding

### 12. Ezekiel (1938)
Ezekiel, M. (1938). The cobweb theorem. *The Quarterly Journal of Economics, 52*(2), 255–280. https://doi.org/10.2307/1881734
- Verified via: https://api.crossref.org/works/10.2307/1881734 ; https://econpapers.repec.org/RePEc:oup:qjecon:v:52:y:1938:i:2:p:255-280.
- Evidence grade: A (metadata); B (content)
- Annotation: When producers set next period's supply in response to this period's price (a lagged best response), prices oscillate. The oscillation converges, persists or diverges depending on the relative slopes of supply and demand. If supply is more elastic than demand, it diverges.
- Relevance: The classic economics case of P5. A lagged reaction to an observed gap overshoots when the response gain is greater than 1. The cobweb divergence condition has the same form as our |1 − nk| < 1 condition. Prior art for the *form* of the instability result.

### 13. Shapley (1964)
Shapley, L. S. (1964). Some topics in two-person games. In M. Dresher, L. S. Shapley, & A. W. Tucker (Eds.), *Advances in game theory* (Annals of Mathematics Studies, No. 52, pp. 1–28). Princeton University Press.
- Verified via: https://ci.nii.ac.jp/ncid/BA02898094 (editors, publisher, series no. 52, 1964); JSTOR TOC https://www.jstor.org/stable/j.ctv173f1fh (ch. 1 begins p. 1, next chapter p. 29); RAND precursor RM-3672-PR https://apps.dtic.mil/sti/html/tr/AD0407345/index.html
- Evidence grade: A (metadata); B (content: the cycling claim is the standard reading confirmed by multiple secondary sources, e.g. https://en.wikipedia.org/wiki/Fictitious_play)
- Annotation: Gives a 3×3 non-zero-sum bimatrix game in which fictitious play does not converge. Play enters a stable limit cycle around the mixed equilibrium.
- Relevance: Shows that adaptive best-responding agents can cycle forever (P5). Use it to argue that "everyone adapting" does not guarantee convergence.

### 14. Arthur (1994)
Arthur, W. B. (1994). Inductive reasoning and bounded rationality. *American Economic Review, 84*(2), 406–411.
- Verified via: https://ccl.northwestern.edu/netlogo/models/ElFarol ; https://sites.santafe.edu/~wbarthur/elfarol.htm ; https://ocw.tudelft.nl/wp-content/uploads/ElFarolArtur1994.pdf (AER Papers & Proceedings, May 1994)
- Evidence grade: B (no DOI; metadata from several consistent records)
- Annotation: The El Farol bar problem. If everyone expects the bar to be quiet, everyone goes and it is crowded; if everyone expects a crowd, nobody goes. Shared deductive expectations defeat themselves, so agents need diverse inductive hypotheses.
- Relevance: A clean parable for "too many Middle Cops" (P5). If every bystander reasons "the target lacks challenge, so I'll be firm", the target gets too much challenge. Diversity or heterogeneity in the agents' models is a stabiliser.

### 15. Challet & Zhang (1997)
Challet, D., & Zhang, Y.-C. (1997). Emergence of cooperation and organization in an evolutionary game. *Physica A: Statistical Mechanics and its Applications, 246*(3–4), 407–418. https://doi.org/10.1016/S0378-4371(97)00419-6
- Verified via: https://api.crossref.org/works/10.1016/S0378-4371(97)00419-6 ; arXiv adap-org/9708006
- Evidence grade: A (metadata); B (content)
- Annotation: Introduces the Minority Game. N agents choose between two sides, the minority side wins, and agents adapt using strategies scored on a shared public history.
- Relevance: A formal anti-coordination model. "Be on the side others are not on" is exactly the Middle Cop's complementarity rule. It is the most direct agent-based ancestor for a JASSS submission and gives a ready-made simulation baseline.

### 16. Savit, Manuca & Riolo (1999)
Savit, R., Manuca, R., & Riolo, R. (1999). Adaptive competition, market efficiency, and phase transitions. *Physical Review Letters, 82*(10), 2203–2206. https://doi.org/10.1103/PhysRevLett.82.2203
- Verified via: https://api.crossref.org/works/10.1103/PhysRevLett.82.2203
- Evidence grade: A (metadata); B (content via the review https://arxiv.org/pdf/0811.1479)
- Annotation: In the Minority Game, outcomes depend only on α = 2^m/N, the strategy-space size relative to the number of agents. In the crowded phase (small α), attendance volatility is *worse than random coin-tossing*. Near a critical α_c it falls well below random.
- Relevance: **Close pre-emption of the qualitative P5.** When too many adaptive agents use the same information to anti-coordinate, collective outcomes become worse than if nobody adapted. Our n·k<2 condition is a linear, deterministic analogue. Cite this, and frame our contribution as the closed-form gain condition plus the social-role interpretation.

---

## D. Cybernetics

### 17. Ashby (1956)
Ashby, W. R. (1956). *An introduction to cybernetics*. Chapman & Hall.
- Verified via: https://en.wikipedia.org/wiki/An_Introduction_to_Cybernetics ; Internet Archive scan https://www.archive.org/download/introductiontocy00ashb/introductiontocy00ashb_bw.pdf (Wiley US issue; 1956 first publication)
- Evidence grade: A (metadata, a book); content well established
- Annotation: Ch. 11 states the Law of Requisite Variety: "only variety can destroy variety". A regulator can hold outcomes to a set of variety V_O only if V_O ≥ V_D / V_R, i.e. log V_O ≥ log V_D − log V_R.
- Relevance: **Directly gives P8.** An agent with only one stance (variety 1) cannot reduce outcome variety below the variety of disturbances (the target's needs). Our requisite-variety lower bound is an application of Ashby's theorem, not a new theorem. Cite it as such and add only the mapping (stance repertoire ↔ regulator variety).

### 18. Conant & Ashby (1970)
Conant, R. C., & Ashby, W. R. (1970). Every good regulator of a system must be a model of that system. *International Journal of Systems Science, 1*(2), 89–97. https://doi.org/10.1080/00207727008920220
- Verified via: https://api.crossref.org/works/10.1080/00207727008920220
- Evidence grade: A (metadata); B (content)
- Annotation: The Good Regulator Theorem. Under broad conditions, the simplest optimal regulator must be a mapping from the system's states, i.e. it must be (isomorphic to) a model of the system. Later commentary (e.g. arXiv 2508.06326) argues the theorem is weaker than its title suggests.
- Relevance: Grounds the Middle Cop's *diagnosis* step. To regulate well, the agent must model both the target's need and the other actors' stances. This supports the claim that observation and diagnosis are necessary, not optional (P3, P4). Note the critique, so we do not overclaim.

### 19. Wiener (1948)
Wiener, N. (1948). *Cybernetics: Or control and communication in the animal and the machine*. Technology Press; John Wiley & Sons; Hermann et Cie.
- Verified via: https://search.worldcat.org/title/14673572 ; https://libraries.mit.edu/150books/2011/04/04/1948/ ; https://historyofinformation.com/detail.php?id=664
- Evidence grade: A (metadata; three simultaneous 1948 imprints: Paris/Hermann, Cambridge MA/Technology Press, New York/Wiley)
- Annotation: Founding text of cybernetics. Negative feedback is the general principle of purposive behaviour. Wiener discusses "purpose tremor" and the oscillation that follows when feedback overcorrects.
- Relevance: Historical foundation for framing the Middle Cop as a negative-feedback controller. Wiener's overcorrection or oscillation discussion is an early statement of the P5 phenomenon. (For APA, use the imprint of the copy actually consulted.)

---

## E. Control theory and multi-agent feedback

### 20. Åström & Murray (2008)
Åström, K. J., & Murray, R. M. (2008). *Feedback systems: An introduction for scientists and engineers*. Princeton University Press. (ISBN 978-0-691-13576-2; e-book https://doi.org/10.1515/9781400828739)
- Verified via: https://www.degruyterbrill.com/document/doi/10.1515/9781400828739/html ; https://lup.lub.lu.se/record/3045087
- Evidence grade: A
- Annotation: Standard textbook on feedback, stability, PID and integral control, robustness and time delay. Integral action removes steady-state error but adds phase lag that can cause overshoot and oscillation. Delays reduce stability margins.
- Relevance: Citable source for the discrete-time stability condition behind P5. For e_{t+1} = (1 − nk)e_t, stability holds iff |1 − nk| < 1 ⇔ 0 < nk < 2. This is textbook material. Our contribution is to *interpret* n as the number of simultaneous "middle cops", not to prove the condition.

### 21. Olfati-Saber, Fax & Murray (2007)
Olfati-Saber, R., Fax, J. A., & Murray, R. M. (2007). Consensus and cooperation in networked multi-agent systems. *Proceedings of the IEEE, 95*(1), 215–233. https://doi.org/10.1109/JPROC.2006.887293
- Verified via: https://api.crossref.org/works/10.1109/JPROC.2006.887293 ; full text https://piccardi.faculty.polimi.it/VarieCsr/Papers/Olfati2007.pdf (I read the text: Lemma 3, Theorem 2, Theorem 4)
- Evidence grade: A
- Annotation: Theorem 2: the discrete-time consensus protocol x(k+1) = Px(k), with Perron matrix P = I − εL, reaches consensus on strongly connected digraphs when 0 < ε < 1/Δ (Δ = maximum degree). Theorem 4 (from Olfati-Saber & Murray, 2004): with a uniform delay τ, average consensus holds iff τ < π/(2λ_n). Hence τ < π/(4Δ) is sufficient, so high-degree hubs are fragile to delay.
- Relevance: **Pre-empts the mathematical core of P5.** Step size × (number of neighbours you respond to) must stay below a threshold, and the delay tolerance shrinks as degree grows. On a complete graph, λ_n = n, and the condition becomes ε·n < 2, our n·k < 2. P5's novelty is therefore *not* the stability condition but (a) the social-role mapping, (b) the claim that well-meaning adaptation by many observers is itself destabilising, and (c) delay or misdiagnosis interacting with crowding. We must cite this paper and present P5 as an application.

### 22. Sterman (1989)
Sterman, J. D. (1989). Modeling managerial behavior: Misperceptions of feedback in a dynamic decision making experiment. *Management Science, 35*(3), 321–339. https://doi.org/10.1287/mnsc.35.3.321
- Verified via: https://api.crossref.org/works/10.1287/mnsc.35.3.321 ; https://ideas.repec.org/a/inm/ormnsc/v35y1989i3p321-339.html
- Evidence grade: A (metadata); B (content)
- Annotation: Uses the Beer Distribution Game. Subjects use an anchoring-and-adjustment heuristic and ignore the supply line, i.e. orders already placed but not yet arrived. This "misperception of feedback" produces large, costly oscillations.
- Relevance: Human-subjects evidence for P5. People correcting a perceived gap while ignoring corrections already "in the pipeline" (by others or by their own earlier actions) overshoot and oscillate. That is the behavioural mechanism behind "too many middle cops". It also motivates a supply-line term (account for others' stances already applied) as the damping fix.

### 23. Lee, Padmanabhan & Whang (1997)
Lee, H. L., Padmanabhan, V., & Whang, S. (1997). Information distortion in a supply chain: The bullwhip effect. *Management Science, 43*(4), 546–558. https://doi.org/10.1287/mnsc.43.4.546
- Verified via: https://ideas.repec.org/a/inm/ormnsc/v43y1997i4p546-558.html ; https://www.gsb.stanford.edu/faculty-research/publications/information-distortion-supply-chain-bullwhip-effect
- Evidence grade: A (metadata); B (content from abstract)
- Annotation: Order variance exceeds sales variance and grows upstream (the bullwhip effect). The paper names four rational causes: demand-signal processing, rationing games, order batching and price variation.
- Relevance: Shows that variance amplification arises even among *rational* agents responding to noisy signals (P4 + P5). Noisy diagnosis passed through a chain of correctors amplifies rather than cancels. (The INFORMS page also hosts a 2004 reprint under DOI 10.1287/mnsc.1040.0266. The original 1997 article is the one cited here.)

---

## F. Stabilisation policy, hysteresis and attenuation

### 24. Phillips (1954)
Phillips, A. W. (1954). Stabilisation policy in a closed economy. *The Economic Journal, 64*(254), 290–323. https://doi.org/10.2307/2226835
- Verified via: https://api.crossref.org/works/10.2307/2226835
- Evidence grade: A (metadata); B (content via secondary, e.g. https://www.wgtn.ac.nz/__data/assets/pdf_file/0006/1878027/WP04-If-Bill-Phillips-were-Governor.pdf)
- Annotation: First application of proportional, integral and derivative feedback rules to macroeconomic stabilisation. With realistic lags, poorly tuned policy, especially strong integral action, can create cycles instead of damping them.
- Relevance: P/I/D maps onto Middle Cop stance rules: react to the current gap, the accumulated gap, or the trend. Supports P5 (aggressive correction plus lag means oscillation) and offers derivative or damping terms as the fix.

### 25. Friedman (1953)
Friedman, M. (1953). The effects of a full-employment policy on economic stability: A formal analysis. In *Essays in positive economics*. University of Chicago Press.
- Verified via: https://www.press.uchicago.edu/ucp/books/book/chicago/E/bo25773835.html (chapter listed in Part III); Forder & Monnery (2019), *Econ Journal Watch, 16*(1), 130–145, https://econjwatch.org/articles/why-did-milton-friedman-win-the-nobel-prize-a-consideration-of-his-early-work-on-stabilization-policy
- Evidence grade: C. Chapter and book confirmed. **Page range unverified:** sources conflict (an EconBiz record gives pp. 117–156 for the 1966 printing; I found no source for pp. 117–132). Take pages from a physical copy before final submission.
- Annotation: Let Z = X + Y (outcome = natural fluctuation + policy effect). Then σ_Z² = σ_X² + σ_Y² + 2r σ_X σ_Y. Policy lowers variance only if its effect is negatively correlated enough with the disturbance. With optimally sized policy, cutting variance in half needs |r| > ≈0.7. Badly timed (lagged) policy can raise variance. (Content via secondary sources: https://marginalrevolution.com/marginalrevolution/2006/11/milton_friedman_4.html and the Forder & Monnery article.)
- Relevance: **Key for P4.** A Middle Cop whose diagnosis is only weakly correlated with true need can *increase* the variance of the target's experience. The optimal intervention size scales with diagnostic accuracy (σ_Y* = −rσ_X), giving a minimum variance of σ_X²(1 − r²). That is essentially our misdiagnosis-cost result in a different setting, so cite it as prior art.

### 26. Brainard (1967)
Brainard, W. C. (1967). Uncertainty and the effectiveness of policy. *American Economic Review, 57*(2), 411–425.
- Verified via: https://en.wikipedia.org/wiki/Multiplier_uncertainty (AER 57(2):411–425, JSTOR 1821642); library record https://catalogo.biblio.unc.edu.ar/Record/economicas.20278/Details (May 1967, pp. 411–425)
- Evidence grade: B (no DOI; metadata from two consistent records)
- Annotation: The "Brainard attenuation principle". When the policy *multiplier* is uncertain (multiplicative uncertainty), the optimal response is smaller than under certainty equivalence. With additive uncertainty, certainty equivalence still holds.
- Relevance: Supports P4 and the damping fix in P5. When the Middle Cop is unsure how strongly their stance will land (multiplicative uncertainty about impact), they should *shade* the complementary response toward zero. This is a formal reason for "partial" middle-cop behaviour. Note the known counterpoint: under persistence uncertainty, aggressive responses can be optimal (Söderström, 2002; not verified here, so not cited).

### 27. Dixit (1989)
Dixit, A. (1989). Entry and exit decisions under uncertainty. *Journal of Political Economy, 97*(3), 620–638. https://doi.org/10.1086/261619
- Verified via: https://api.crossref.org/works/10.1086/261619 ; https://econpapers.repec.org/RePEc:ucp:jpolec:v:97:y:1989:i:3:p:620-38
- Evidence grade: A (metadata); B (content from abstract)
- Annotation: With sunk entry and exit costs and a random-walk price, the optimal policy has two triggers. Enter above a price higher than variable cost plus interest on entry cost; exit below a price lower than variable cost minus interest on exit cost. The band between them is hysteresis, which is significant even when sunk costs are small.
- Relevance: **Pre-empts the structure of P6.** Switching costs between stances give a band of inaction: keep the current stance until the need residual crosses an upper or lower trigger. Our hysteresis/threshold result is the Dixit band-of-inaction result applied to stance switching. Cite it, and claim only the application and any closed form we derive for our loss.

---

## G. Shrinkage and learning (for P4, P7)

### 28. James & Stein (1961)
James, W., & Stein, C. (1961). Estimation with quadratic loss. In J. Neyman (Ed.), *Proceedings of the Fourth Berkeley Symposium on Mathematical Statistics and Probability* (Vol. 1, pp. 361–379). University of California Press.
- Verified via: https://projecteuclid.org/euclid.bsmsp/1200512173 (as linked from https://mathworld.wolfram.com/James-SteinEstimator.html); MR 0133191
- Evidence grade: A (metadata; most sources give 361–379, but a few lecture notes give other ranges, which look like errors)
- Annotation: For p ≥ 3 independent normal means, shrinking the observation vector toward a fixed point strictly lowers total squared-error risk compared with the raw observations (the MLE). Under quadratic loss, the MLE is inadmissible.
- Relevance: Formal basis for P4. A Middle Cop who diagnoses many targets or dimensions from noisy cues should shrink each raw diagnosis toward a prior or base rate before responding. Full complementary response to a noisy reading is dominated.

### 29. Efron & Morris (1973)
Efron, B., & Morris, C. (1973). Stein's estimation rule and its competitors—An empirical Bayes approach. *Journal of the American Statistical Association, 68*(341), 117–130. https://doi.org/10.1080/01621459.1973.10481350
- Verified via: https://api.crossref.org/works/10.1080/01621459.1973.10481350
- Evidence grade: A (metadata); B (content)
- Annotation: Reinterprets James–Stein as empirical Bayes. The shrinkage factor is estimated from the data as the ratio of noise variance to total variance.
- Relevance: Gives the closed form we want for P4. The optimal response weight is w* = σ²_need / (σ²_need + σ²_noise), with residual risk shrinking accordingly. This is the bias–variance form of "how much should the Middle Cop trust their read?".

### 30. Lai & Robbins (1985)
Lai, T. L., & Robbins, H. (1985). Asymptotically efficient adaptive allocation rules. *Advances in Applied Mathematics, 6*(1), 4–22. https://doi.org/10.1016/0196-8858(85)90002-8
- Verified via: https://api.crossref.org/works/10.1016/0196-8858(85)90002-8
- Evidence grade: A (metadata); B (content)
- Annotation: Proves that in stochastic multi-armed bandits any consistent policy has regret growing at least logarithmically in time, with a constant set by KL divergences between arms. Policies achieving this bound exist.
- Relevance: Lower bound for P7. A Middle Cop learning which stance a target needs, from feedback alone, must accept Ω(log T) regret.

### 31. Auer, Cesa-Bianchi & Fischer (2002)
Auer, P., Cesa-Bianchi, N., & Fischer, P. (2002). Finite-time analysis of the multiarmed bandit problem. *Machine Learning, 47*(2–3), 235–256. https://doi.org/10.1023/A:1013689704352
- Verified via: https://api.crossref.org/works/10.1023/A:1013689704352
- Evidence grade: A (metadata); B (content)
- Annotation: Introduces UCB1 and proves logarithmic regret uniformly over time (finite-time), not only asymptotically.
- Relevance: Upper bound for P7. A UCB-style Middle Cop (try the less-tested stance while uncertain, then commit) gets O(log T) regret. Together with Lai & Robbins, P7 is fully covered by existing theory, so we should *cite* rather than re-prove it unless our structure (observing co-actors' stances as side information) changes the rate.

---

## Excluded (could not verify)

- **Kraines & Kraines (1988), *Theory and Decision* 26, 47–63.** A variant citation found in a *Nature* reference list. It conflicts with Crossref (1989, pp. 47–79), so I excluded the variant and kept the Crossref version (item 2).
- **Becker & Murphy (1992), "The division of labor, coordination costs, and knowledge", *QJE*.** Planned as a division-of-labour source. The Crossref lookup failed during this pass and I did not confirm volume, issue, pages or DOI, so it is excluded.
- **Söderström (2002), on aggressive policy under persistence uncertainty.** Mentioned only in a secondary source; not verified. Excluded and not cited.
- **Olfati-Saber & Murray (2004), *IEEE TAC* 49(9), 1520–1533.** Seen only in search snippets; I did not confirm it against a primary record. It is excluded as a stand-alone entry. Its delay result is cited through item 21, which restates it as Theorem 4.
- **Exact JSTOR stable IDs for Milgrom & Roberts (1990) and Brainard (1967).** Not confirmed on jstor.org, so omitted. Both articles are otherwise verified.
- **Friedman (1953) page range.** Unresolved (see item 25). The entry is kept without pages, graded C.

## Counter-evidence / tensions

1. **Adaptive dominance is conditional (vs P3).** Imhof et al. (2007) and Nowak & Sigmund (1993) show contingent strategies win only above benefit–cost or noise thresholds. In Shapley (1964) and the Minority Game (Challet & Zhang, 1997; Savit et al., 1999), adaptive agents can do worse than random. P3 holds for a *single* adaptive agent against fixed co-actors. It is not a population-level guarantee. State this boundary explicitly.
2. **P3's "gap = Var(residual)" is a textbook identity.** min_c E[(X − c)²] = Var(X), attained at c = E[X], against an adaptive E[(X − E[X|S])²]. The value-of-information gap is E[Var(E[X|S])]. Reviewers will see this as standard decision theory. Frame it as a lemma, not a headline theorem.
3. **P5 is mathematically pre-empted.** Olfati-Saber et al. (2007, Thm 2 & 4), the cobweb theorem (Ezekiel, 1938), basic discrete-time stability (Åström & Murray, 2008) and the Minority Game crowding phase all contain the n·k<2-type condition or its qualitative content. The novelty must be the social-role interpretation, the link to misdiagnosis and delay, and empirical or simulation predictions.
4. **P6 is pre-empted in form** by Dixit (1989): band of inaction, with hysteresis even at small switching costs.
5. **P8 is a direct corollary** of Ashby's (1956) Law of Requisite Variety. Present it as an application.
6. **P4 overlaps with Friedman (1953) and Brainard (1967).** The minimum variance is σ²(1 − r²) at optimal intervention size, and response is attenuated under multiplicative uncertainty. Counter-tension: attenuation is not universal. Under some uncertainty structures, aggressive responses are optimal (noted in central-bank literature, e.g. https://www.rba.gov.au/publications/rdp/2000/2000-07/uncertainty-and-smoothing.html). So "always shade your stance" should not be claimed unconditionally.
7. **Free riding vs overcorrection.** Holmström (1982) predicts *under*-provision among team members, while P5 predicts *over*-correction. Which one appears depends on whether agents internalise others' contributions (Holmström: they free-ride on them; P5: they ignore them, as in Sterman's supply-line neglect). The paper should model this parameter explicitly instead of assuming overcorrection.
8. **The Good Regulator theorem is contested.** Later work (arXiv 2508.06326) argues Conant & Ashby show only that *some* optimal regulators are models. Do not overclaim "a Middle Cop must model the situation."
