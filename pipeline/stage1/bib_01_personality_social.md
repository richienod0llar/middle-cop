# Stage 1 Bibliography, Domain 01: Personality & Social Psychology

**Project:** The Middle Cop. An agent who observes the target and the co-actors, works out what the target is missing (support or challenge), and takes the complementary stance. The *relational residual* is the gap between what the target needs and what the co-actors already supply.

**Verification method.** Every DOI was resolved against the Crossref REST API (`https://api.crossref.org/works/<DOI>`). I checked authors, year, title, journal, volume, issue and pages against that record. Abstracts and findings were checked against PubMed, OpenAlex, publisher records or WebSearch. Non-DOI items (books, the ASCD article) were checked by WebSearch against library and publisher records. Crossref has a typo in one author name (Day et al., 2002: "Shleicher"). PubMed gives the correct spelling, "Schleicher", and the reference below uses it.

**Count:** 34 verified sources. ★ marks the 18 core sources the paper should cite. The rest are supporting sources or counter-evidence.

---

## A. Person × situation: if–then signatures, situational strength, density distributions

### ★1. Mischel & Shoda (1995)
Mischel, W., & Shoda, Y. (1995). A cognitive-affective system theory of personality: Reconceptualizing situations, dispositions, dynamics, and invariance in personality structure. *Psychological Review, 102*(2), 246–268. https://doi.org/10.1037/0033-295X.102.2.246
- **Verified via:** https://api.crossref.org/works/10.1037/0033-295X.102.2.246
- **Evidence grade:** Theory (major theoretical paper)
- **Annotation:** Proposes the Cognitive-Affective Personality System (CAPS). In this model, personality is a stable network of mediating units (encodings, expectancies, goals, affects, competencies). It produces stable *if–then* situation–behaviour profiles rather than the same behaviour everywhere. Behavioural variation across situations is treated as meaningful personality structure, not error.
- **Relevance to Middle Cop:** This is the main theoretical anchor. The Middle Cop can be formalised as an if–then signature. The new part is that the "if" includes what the *co-actors* are doing ("if partner is soft → be firm"), not only features of the target or setting. This **supports** the framing and **differentiates** it, because CAPS situations are usually not defined by what other people supply.

### ★2. Shoda, Mischel & Wright (1994)
Shoda, Y., Mischel, W., & Wright, J. C. (1994). Intraindividual stability in the organization and patterning of behavior: Incorporating psychological situations into the idiographic analysis of personality. *Journal of Personality and Social Psychology, 67*(4), 674–687. https://doi.org/10.1037/0022-3514.67.4.674
- **Verified via:** https://api.crossref.org/works/10.1037/0022-3514.67.4.674
- **Evidence grade:** Peer-reviewed empirical
- **Annotation:** Children at a summer camp were observed extensively. Each child showed a stable, distinctive profile of behaviour across psychologically defined interpersonal situations, such as being warned by an adult or approached by a peer. The profiles were stable over time. This is the main empirical demonstration of behavioural signatures.
- **Relevance to Middle Cop:** Shows that people vary their behaviour across situations in reliable ways, and that interpersonal situations (who does what to me) are the units that matter. This **supports** the measurability of a Middle-Cop signature. Empirical prediction: a Middle Cop's profile should flip depending on the co-actor's stance.

### 3. Kenrick & Funder (1988)
Kenrick, D. T., & Funder, D. C. (1988). Profiting from controversy: Lessons from the person–situation debate. *American Psychologist, 43*(1), 23–34. https://doi.org/10.1037/0003-066X.43.1.23
- **Verified via:** https://api.crossref.org/works/10.1037/0003-066X.43.1.23
- **Evidence grade:** Theory / narrative review
- **Annotation:** Reviews the person–situation debate that followed Mischel (1968). Concludes that trait consistency is real but shows up best under certain conditions: aggregated behaviour, knowledgeable raters, relevant behaviours, and person × situation interactions.
- **Relevance to Middle Cop:** Gives background for the claim that flexibility and consistency are not opposites. The Middle Cop may be consistent at the level of its *rule* (always supply the residual) while its *behaviour* varies.

### ★4. Meyer, Dalal & Hermida (2010)
Meyer, R. D., Dalal, R. S., & Hermida, R. (2010). A review and synthesis of situational strength in the organizational sciences. *Journal of Management, 36*(1), 121–140. https://doi.org/10.1177/0149206309349309
- **Verified via:** https://api.crossref.org/works/10.1177/0149206309349309 (abstract read in the Crossref record)
- **Evidence grade:** Theory / narrative review
- **Annotation:** Defines situational strength as the extent to which situations limit the expression, and so the predictive validity, of individual differences. Sorts operationalisations into four facets: constraints, consequences, clarity and consistency. Reviews the evidence and sets out a research agenda.
- **Relevance to Middle Cop:** The Middle Cop's stance choice matters most in *weak* situations, where no clear script fixes the right stance. **Differentiating point:** in the Middle-Cop model, co-actors' stances are part of what makes a situation "strong" or "weak". A harsh co-actor creates a cue that the Middle Cop reads and works against.

### ★5. Fleeson (2001)
Fleeson, W. (2001). Toward a structure- and process-integrated view of personality: Traits as density distributions of states. *Journal of Personality and Social Psychology, 80*(6), 1011–1027. https://doi.org/10.1037/0022-3514.80.6.1011
- **Verified via:** https://api.crossref.org/works/10.1037/0022-3514.80.6.1011
- **Evidence grade:** Peer-reviewed empirical (experience sampling)
- **Annotation:** Experience-sampling studies show that within-person variation in Big Five states is large, often as large as between-person differences. Yet each person's distribution of states (mean, SD) is stable across weeks. Traits are recast as density distributions of states.
- **Relevance to Middle Cop:** Gives a formal statistical object for modelling: a Middle Cop is an agent whose distribution of stance states is wide (high SD on warmth/firmness) and *conditioned on co-actor states*. This **supports** using distributional agent parameters in the JASSS simulation.

### 6. Fleeson & Jayawickreme (2015)
Fleeson, W., & Jayawickreme, E. (2015). Whole trait theory. *Journal of Research in Personality, 56*, 82–92. https://doi.org/10.1016/j.jrp.2014.10.009
- **Verified via:** https://api.crossref.org/works/10.1016/j.jrp.2014.10.009
- **Evidence grade:** Theory
- **Annotation:** Combines the descriptive side of traits (density distributions of states) with explanatory social-cognitive mechanisms that produce state changes in response to situations. A trait is the whole package: the distribution plus the processes that generate it.
- **Relevance to Middle Cop:** Lets the paper treat "Middle-Cop-ness" as a whole trait: a descriptive signature (wide, anti-correlated stance distribution) plus an explanatory mechanism (residual-diagnosis → complementary response). **Supports** the theoretical structure.

---

## B. Flexibility constructs: psychological, regulatory, coping, emotion-regulation

### ★7. Kashdan & Rottenberg (2010)
Kashdan, T. B., & Rottenberg, J. (2010). Psychological flexibility as a fundamental aspect of health. *Clinical Psychology Review, 30*(7), 865–878. https://doi.org/10.1016/j.cpr.2010.03.001
- **Verified via:** https://api.crossref.org/works/10.1016/j.cpr.2010.03.001
- **Evidence grade:** Theory / narrative review
- **Annotation:** Defines psychological flexibility as how a person adapts to changing situational demands, reconfigures mental resources, shifts perspective, and balances competing desires, needs and life domains. Argues that rigidity, not any particular behaviour, is the common thread of many forms of psychopathology.
- **Relevance to Middle Cop:** Gives the health and adaptation case for stance flexibility. **Differentiates:** psychological flexibility is about the individual. The Middle Cop's flexibility is *other-directed* (it serves the target's needs) and *relational* (it depends on co-actors).

### ★8. Bonanno & Burton (2013)
Bonanno, G. A., & Burton, C. L. (2013). Regulatory flexibility: An individual differences perspective on coping and emotion regulation. *Perspectives on Psychological Science, 8*(6), 591–612. https://doi.org/10.1177/1745691613504116
- **Verified via:** https://api.crossref.org/works/10.1177/1745691613504116 (abstract read in the Crossref record)
- **Evidence grade:** Theory / integrative review
- **Annotation:** Names the "fallacy of uniform efficacy": the assumption that a given strategy is always adaptive or always maladaptive. Proposes regulatory flexibility as three sequential components: (1) sensitivity to context, (2) a diverse repertoire, and (3) responsiveness to feedback.
- **Relevance to Middle Cop:** The three components map directly onto the Middle Cop's loop: *observe/diagnose* (context sensitivity) → *have both stances available* (repertoire) → *update after the target responds* (feedback). The "fallacy of uniform efficacy" is the formal version of "neither good cop nor bad cop is always right". **Strongly supports**, and makes a useful architecture for the paper's model section.

### 9. Cheng (2001)
Cheng, C. (2001). Assessing coping flexibility in real-life and laboratory settings: A multimethod approach. *Journal of Personality and Social Psychology, 80*(5), 814–833. https://doi.org/10.1037/0022-3514.80.5.814
- **Verified via:** https://api.crossref.org/works/10.1037/0022-3514.80.5.814
- **Evidence grade:** Peer-reviewed empirical
- **Annotation:** Develops multimethod (diary and laboratory) measures of coping flexibility. Treats it as fitting strategies to the controllability of stressors, not simply varying them.
- **Relevance to Middle Cop:** Gives a method template: Middle-Cop flexibility should be scored as *fit* between stance and residual need, not as raw variability.

### ★10. Cheng, Lau & Chan (2014)
Cheng, C., Lau, H.-P. B., & Chan, M.-P. S. (2014). Coping flexibility and psychological adjustment to stressful life changes: A meta-analytic review. *Psychological Bulletin, 140*(6), 1582–1607. https://doi.org/10.1037/a0037913
- **Verified via:** https://api.crossref.org/works/10.1037/a0037913 ; abstract via PubMed PMID 25222637
- **Evidence grade:** Meta-analysis (k = 329, N = 58,946)
- **Annotation:** Overall coping flexibility–adjustment link r = .23 (95% CI [.19, .28]). The 80% credibility interval [−.02, .49] crosses zero. Effects were **moderate for "strategy–situation fit" and perceived-ability conceptualisations** and **small for broad repertoire, balanced profile, and cross-situational variability**. Effects were moderated by culture (stronger in less individualistic samples) and by age.
- **Relevance to Middle Cop:** **Critical for honesty.** Variability alone predicts little. *Fit* predicts more. The Middle Cop's value has to come from accurate diagnosis of the residual, not from switching for its own sake. The credibility interval crossing zero means that in some populations flexibility gives no benefit. This should go in the paper's limitations and set the baseline the simulation compares against (a random switcher vs. a residual-fitting agent).

### ★11. Aldao, Sheppes & Gross (2015)
Aldao, A., Sheppes, G., & Gross, J. J. (2015). Emotion regulation flexibility. *Cognitive Therapy and Research, 39*(3), 263–278. https://doi.org/10.1007/s10608-014-9662-4
- **Verified via:** https://api.crossref.org/works/10.1007/s10608-014-9662-4
- **Evidence grade:** Theory / review
- **Annotation:** Frames emotion-regulation flexibility as the ability to vary regulation in step with changing contextual demands. Stresses that a strategy's adaptiveness depends on the person × strategy × context match.
- **Relevance to Middle Cop:** Gives the "synchrony with context" language. The Middle Cop extends this from *self*-regulation to *interpersonal* regulation of a target, where the context includes other regulators. **Supports and differentiates.**

---

## C. Self-monitoring

### ★12. Snyder (1974)
Snyder, M. (1974). Self-monitoring of expressive behavior. *Journal of Personality and Social Psychology, 30*(4), 526–537. https://doi.org/10.1037/h0037039
- **Verified via:** https://api.crossref.org/works/10.1037/h0037039
- **Evidence grade:** Peer-reviewed empirical (scale development and validation)
- **Annotation:** Introduces the Self-Monitoring Scale. High self-monitors watch situational cues to social appropriateness and adjust their self-presentation. Low self-monitors act more from inner states and dispositions.
- **Relevance to Middle Cop:** The closest established individual difference to the "observe first" step. **Differentiates sharply:** high self-monitors adapt to *fit in* (match what is expected). The Middle Cop adapts to *fill a gap* (often doing what is *not* currently present). The Middle Cop is anti-conformist by design.

### 13. Gangestad & Snyder (2000)
Gangestad, S. W., & Snyder, M. (2000). Self-monitoring: Appraisal and reappraisal. *Psychological Bulletin, 126*(4), 530–555. https://doi.org/10.1037/0033-2909.126.4.530
- **Verified via:** https://api.crossref.org/works/10.1037/0033-2909.126.4.530
- **Evidence grade:** Theory / integrative review
- **Annotation:** Reviews 25 years of self-monitoring research, including debates about the scale's factor structure and the construct's validity. Defends self-monitoring as a meaningful construct linked to impression management and the shaping of social worlds.
- **Relevance to Middle Cop:** Contains the measurement criticisms the paper should expect if it proposes a "Middle-Cop scale". Also shows that situational adaptation is sometimes read as low authenticity (see Tensions).

### 14. Day, Schleicher, Unckless & Hiller (2002)
Day, D. V., Schleicher, D. J., Unckless, A. L., & Hiller, N. J. (2002). Self-monitoring personality at work: A meta-analytic investigation of construct validity. *Journal of Applied Psychology, 87*(2), 390–401. https://doi.org/10.1037/0021-9010.87.2.390
- **Verified via:** https://api.crossref.org/works/10.1037/0021-9010.87.2.390 ; abstract via PubMed PMID 12002965 (note: Crossref misspells "Schleicher")
- **Evidence grade:** Meta-analysis (136 samples, N = 23,191)
- **Annotation:** Self-monitoring relates to organisational outcomes including job performance and leadership emergence. There are sex differences (higher scores in men).
- **Relevance to Middle Cop:** Indirect **support**: situational sensitivity pays off at work. Still a dyadic, conformity-oriented construct, not a residual-filling one.

---

## D. Interpersonal circumplex and complementarity (including anticomplementarity)

### 15. Leary (1957)
Leary, T. (1957). *Interpersonal diagnosis of personality: A functional theory and methodology for personality evaluation*. Ronald Press.
- **Verified via:** https://archive.org/details/interpersonaldia00learrich ; https://openlibrary.org/works/OL240796W
- **Evidence grade:** Book (classic)
- **Annotation:** Introduces the interpersonal circle, with dominance–submission and love–hate (affiliation) as orthogonal axes. Proposes that interpersonal behaviour tends to "pull" particular responses from others.
- **Relevance to Middle Cop:** The good cop / bad cop axis sits in Leary's space: warm vs. cold affiliation, with some control. Use it as the coordinate system for stance vectors in the model. *(Note: one archive.org record mentions Wiley. The 1957 first edition is Ronald Press; Wiley published a 1977 reprint.)*

### ★16. Kiesler (1983)
Kiesler, D. J. (1983). The 1982 interpersonal circle: A taxonomy for complementarity in human transactions. *Psychological Review, 90*(3), 185–214. https://doi.org/10.1037/0033-295X.90.3.185
- **Verified via:** https://api.crossref.org/works/10.1037/0033-295X.90.3.185
- **Evidence grade:** Theory
- **Annotation:** Presents a refined interpersonal circle and a formal taxonomy of complementarity. Complementarity means correspondence on affiliation and reciprocity on control. Anticomplementarity means opposite on both axes. Acomplementarity is the case in between.
- **Relevance to Middle Cop:** **Key differentiating source.** Classical complementarity predicts responses to the *partner's* behaviour toward *me* (a dyad). The Middle Cop picks a stance in response to a *co-actor's* behaviour toward a *third party* (a triad). The paper should place the Middle-Cop rule within Kiesler's taxonomy: toward the co-actor, the Middle Cop is anticomplementary on affiliation (cold when the co-actor is warm). Toward the target, it supplies the missing component.

### ★17. Tracey (1994)
Tracey, T. J. (1994). An examination of the complementarity of interpersonal behavior. *Journal of Personality and Social Psychology, 67*(5), 864–878. https://doi.org/10.1037/0022-3514.67.5.864
- **Verified via:** https://api.crossref.org/works/10.1037/0022-3514.67.5.864 ; abstract via PubMed PMID 7983580
- **Evidence grade:** Peer-reviewed empirical (80 female dyads, behavioural coding)
- **Annotation:** Complementarity was supported under Carson's, Kiesler's and Wiggins's definitions. Fit improved when base rates of behaviour were taken into account. Complementarity was stronger after *friendly* than after *hostile* antecedents.
- **Relevance to Middle Cop:** **Supports** a default complementary "pull". **Nuance:** the asymmetry (hostility pulls complementary responses less reliably) suggests a Middle Cop may find it harder to be the good cop next to a harsh co-actor than the reverse. This is a testable asymmetry for the simulation.

### 18. Sadler & Woody (2003)
Sadler, P., & Woody, E. (2003). Is who you are who you're talking to? Interpersonal style and complementarity in mixed-sex interactions. *Journal of Personality and Social Psychology, 84*(1), 80–96. https://doi.org/10.1037/0022-3514.84.1.80
- **Verified via:** https://api.crossref.org/works/10.1037/0022-3514.84.1.80 ; abstract via PubMed PMID 12518972
- **Evidence grade:** Peer-reviewed empirical (112 dyads, SEM)
- **Annotation:** Trait affiliation and dominance predicted situational behaviour, and each partner's behaviour also influenced the other's. Partners elicited *similar* affiliation and *opposite* dominance. Trait-linked perceptual biases appeared (dominant people overestimated their own dominance). No sex differences.
- **Relevance to Middle Cop:** Shows that behaviour is jointly produced by trait and partner. The perceptual-bias finding is a **challenge**: Middle Cops may misjudge their own stance. A dominant person may think they are being the "soft" one. Diagnosis error should be a parameter in the model.

### 19. Markey, Funder & Ozer (2003)
Markey, P. M., Funder, D. C., & Ozer, D. J. (2003). Complementarity of interpersonal behaviors in dyadic interactions. *Personality and Social Psychology Bulletin, 29*(9), 1082–1090. https://doi.org/10.1177/0146167203253474
- **Verified via:** https://api.crossref.org/works/10.1177/0146167203253474 ; abstract via PubMed PMID 15189605
- **Evidence grade:** Peer-reviewed empirical (158 participants, observational)
- **Annotation:** With real partners (no confederates), behaviour followed the circumplex pattern. Dominance induced submission and friendliness induced friendliness, consistent with Carson (1969).
- **Relevance to Middle Cop:** Ecologically valid evidence of the dyadic pull the Middle Cop must sometimes *resist*. Co-actors' warmth pulls the Middle Cop toward warmth, so being the bad cop takes deliberate effort against the pull.

### 20. Tracey (1993)
Tracey, T. J. (1993). An interpersonal stage model of the therapeutic process. *Journal of Counseling Psychology, 40*(4), 396–409. https://doi.org/10.1037/0022-0167.40.4.396
- **Verified via:** https://api.crossref.org/works/10.1037/0022-0167.40.4.396 ; content described in secondary sources (Friedlander's 1993 commentary in *J. Counseling Psychology*; MSU theses that test its stage hypotheses), found via WebSearch
- **Evidence grade:** Theory (with supporting data). The abstract was not directly accessible; the description below follows secondary summaries.
- **Annotation:** A three-stage model of successful therapy. Complementarity is high early (rapport), *drops* in a middle "work" stage where the therapist does not give the expected complementary response, and rises again late. Friedlander's commentary disputed whether negative complementarity is useful.
- **Relevance to Middle Cop:** The clearest published case of *deliberately withholding* the expected complementary response for the target's benefit. This is a professional analogue of the Middle Cop turning "bad cop" when the system is too comfortable. Counter-view: the commentary questions it. *(Cite carefully. The paper should confirm the exact wording against the full text.)*

---

## E. Leadership versatility, social intelligence, team-level sensitivity

### ★21. Kaiser & Overfield (2010)
Kaiser, R. B., & Overfield, D. V. (2010). Assessing flexible leadership as a mastery of opposites. *Consulting Psychology Journal: Practice and Research, 62*(2), 105–118. https://doi.org/10.1037/a0019987
- **Verified via:** https://api.crossref.org/works/10.1037/a0019987 ; abstract via https://api.openalex.org/works/doi:10.1037/a0019987
- **Evidence grade:** Peer-reviewed (methodological and applied, with predictive demonstration)
- **Annotation:** Argues that coworker ratings of general "adaptability" are a weak way to measure flexibility. Proposes measuring flexible leadership as mastery of *opposing but complementary* behaviours, such as forceful vs. enabling, and shows that this predicts leadership effectiveness. Related work by the same group links "lopsidedness" (overdoing one pole) to lower effectiveness ratings. That claim comes from secondary or practitioner sources and is not verified here.
- **Relevance to Middle Cop:** **Strong support.** "Forceful vs. enabling" is essentially bad cop vs. good cop. Versatility, meaning the ability to do either as needed, predicts effectiveness. The Middle Cop adds the *selection rule*: choose the pole the target is not getting from others.

### 22. Zaccaro, Gilbert, Thor & Mumford (1991)
Zaccaro, S. J., Gilbert, J. A., Thor, K. K., & Mumford, M. D. (1991). Leadership and social intelligence: Linking social perspectiveness and behavioral flexibility to leader effectiveness. *The Leadership Quarterly, 2*(4), 317–342. https://doi.org/10.1016/1048-9843(91)90018-W
- **Verified via:** https://api.crossref.org/works/10.1016/1048-9843(91)90018-W ; DOI handle resolves to Elsevier (https://doi.org/api/handles/10.1016/1048-9843(91)90018-W)
- **Evidence grade:** Theory / conceptual. The abstract was not accessible; the annotation is limited to what the title and citing literature say.
- **Annotation:** Proposes that leader social intelligence has two parts: *social perceptiveness* (reading the needs and requirements of a group and situation) and *behavioural flexibility* (responding differently as those needs require). Later work by Mumford, Zaccaro and colleagues cites it for linking social judgment to leaders' adaptation to others.
- **Relevance to Middle Cop:** Gives the leadership-literature version of the two-step Middle-Cop process (perceive → flex). **Supports.**

### ★23. Woolley, Chabris, Pentland, Hashmi & Malone (2010)
Woolley, A. W., Chabris, C. F., Pentland, A., Hashmi, N., & Malone, T. W. (2010). Evidence for a collective intelligence factor in the performance of human groups. *Science, 330*(6004), 686–688. https://doi.org/10.1126/science.1193147
- **Verified via:** https://api.crossref.org/works/10.1126/science.1193147 ; abstract via OpenAlex
- **Evidence grade:** Peer-reviewed empirical (2 studies, N = 699, groups of 2–5)
- **Annotation:** Found a general "c factor" of group performance across varied tasks. It was not strongly correlated with average or maximum member intelligence, but was correlated with average **social sensitivity** (Reading the Mind in the Eyes), **equality of conversational turn-taking**, and the proportion of women.
- **Relevance to Middle Cop:** Supports the idea that *reading others* is a group-level asset. A Middle Cop is a socially sensitive member who also adjusts what they contribute based on what others contribute. **Contested**: see #26.

### 24. Engel, Woolley, Jing, Chabris & Malone (2014)
Engel, D., Woolley, A. W., Jing, L. X., Chabris, C. F., & Malone, T. W. (2014). Reading the mind in the eyes or reading between the lines? Theory of mind predicts collective intelligence equally well online and face-to-face. *PLoS ONE, 9*(12), e115212. https://doi.org/10.1371/journal.pone.0115212
- **Verified via:** https://api.crossref.org/works/10.1371/journal.pone.0115212
- **Evidence grade:** Peer-reviewed empirical
- **Annotation:** Theory-of-mind ability (RME) predicted collective intelligence equally well in online, text-only groups and face-to-face groups. This suggests the effect goes beyond reading facial cues.
- **Relevance to Middle Cop:** Supports the *diagnosis* step as theory-of-mind inference about co-actors and target, which the simulation can treat as an observation-noise parameter.

### 25. Riedl, Kim, Gupta, Malone & Woolley (2021)
Riedl, C., Kim, Y. J., Gupta, P., Malone, T. W., & Woolley, A. W. (2021). Quantifying collective intelligence in human groups. *Proceedings of the National Academy of Sciences, 118*(21), e2005737118. https://doi.org/10.1073/pnas.2005737118
- **Verified via:** https://api.crossref.org/works/10.1073/pnas.2005737118 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8166150
- **Evidence grade:** Meta-analysis (22 studies, 1,356 groups; reported N is 5,279 in the paper's abstract, 5,349 in the CMU press release)
- **Annotation:** Strong meta-analytic support for a general CI factor. Collaboration *process* predicted CI more strongly than individual skill or group composition. Social perceptiveness mediated the link between the proportion of women and performance.
- **Relevance to Middle Cop:** "Process beats composition" **supports** the claim that *how* members coordinate their contributions (for example, filling gaps) matters more than who they are.

### 26. Bates & Gupta (2017)
Bates, T. C., & Gupta, S. (2017). Smart groups of smart people: Evidence for IQ as the origin of collective intelligence in the performance of human groups. *Intelligence, 60*, 46–56. https://doi.org/10.1016/j.intell.2016.11.004
- **Verified via:** https://api.crossref.org/works/10.1016/j.intell.2016.11.004 ; WebSearch summaries (open-access PDF at research.ed.ac.uk)
- **Evidence grade:** Peer-reviewed empirical (replication studies)
- **Annotation:** Across replication studies, group performance was largely explained by members' individual IQ. This disputes the claim that a distinct c factor driven by social sensitivity exists apart from individual ability.
- **Relevance to Middle Cop:** **Counter-evidence.** The paper should not lean too hard on Woolley et al. (2010). Cite both sides, and Riedl et al. (2021), and frame social sensitivity as plausible but contested.

---

## F. Warmth + demand ("tough love", warm demander, authoritative, wise feedback)

### ★27. Kleinfeld (1975)
Kleinfeld, J. (1975). Effective teachers of Eskimo and Indian students. *The School Review, 83*(2), 301–344. https://doi.org/10.1086/443191
- **Verified via:** https://api.crossref.org/works/10.1086/443191 ; https://scholarworks.alaska.edu (ISER report record)
- **Evidence grade:** Peer-reviewed empirical (observational and interview, Alaska high schools)
- **Annotation:** Identified two traits of effective teachers of Alaska Native students: strong personal warmth, communicated mainly through nonverbal channels, and active demandingness. The other teacher types lacked one or both. Usually credited as the origin of the "warm demander" concept. **Caveat:** at least one commentator says the exact phrase does not appear in the original report, so attribute the *concept*, not necessarily the label.
- **Relevance to Middle Cop:** Shows empirically that targets do best when they get *both* warmth and demand. **Key tension:** Kleinfeld finds the best outcome when *one* adult supplies both. The Middle Cop instead spreads the two across actors and asks how one actor should fill in what the others leave out.

### 28. Bondy & Ross (2008)
Bondy, E., & Ross, D. D. (2008). The teacher as warm demander. *Educational Leadership, 66*(1), 54–58. https://ascd.org/el/articles/the-teacher-as-warm-demander
- **Verified via:** https://ascd.org/el/articles/the-teacher-as-warm-demander
- **Evidence grade:** Practitioner article (not peer-reviewed). Full text was not directly accessed; the summary follows the ASCD record and citing articles.
- **Annotation:** Describes warm demanders as teachers who build relationships, convey belief in students, and insist on effort and respect as non-negotiable while giving support. Traces the concept back to Kleinfeld (1975).
- **Relevance to Middle Cop:** Gives a readable illustration of the two-dimensional (warmth × demand) space. Cite only as illustrative, given its grade.

### ★29. Baumrind (1966)
Baumrind, D. (1966). Effects of authoritative parental control on child behavior. *Child Development, 37*(4), 887–907. https://doi.org/10.2307/1126611
- **Verified via:** https://api.crossref.org/works/10.2307/1126611 (Crossref lists the start page only; 887–907 confirmed via multiple citing sources in WebSearch)
- **Evidence grade:** Theory / review (introduced the authoritative / authoritarian / permissive typology)
- **Annotation:** Distinguishes authoritative control (firm, rational and warm) from authoritarian (firm and cold) and permissive (warm and lax) parenting. Argues that the authoritative combination is best for child development.
- **Relevance to Middle Cop:** The best-known statement that *warmth + firmness together* is best. In the Middle-Cop frame, authoritative parenting is the target's *total input*. In a family or team, that total can be reached by one actor or by actors with complementary stances. The Middle Cop is the actor who keeps the total authoritative when co-actors lean authoritarian or permissive. (The two-parent "good cop/bad cop" split is the natural test case. The family-systems literature on coparenting belongs to another domain's search.)

### ★30. Cohen, Steele & Ross (1999)
Cohen, G. L., Steele, C. M., & Ross, L. D. (1999). The mentor's dilemma: Providing critical feedback across the racial divide. *Personality and Social Psychology Bulletin, 25*(10), 1302–1318. https://doi.org/10.1177/0146167299258011
- **Verified via:** https://api.crossref.org/works/10.1177/0146167299258011
- **Evidence grade:** Peer-reviewed empirical (experiments)
- **Annotation:** Names the "mentor's dilemma": the tension between giving honest criticism and keeping the recipient motivated and trusting, especially when the recipient may suspect bias. Feedback that combined high standards with assurance that the student could meet them ("wise" feedback) was seen as less biased and was more motivating than criticism alone or criticism softened with praise.
- **Relevance to Middle Cop:** This is the support-vs-challenge dilemma the Middle Cop resolves at the group level. **Tension:** here the *same* source combines challenge and support. Splitting them across actors (pure bad cop + pure good cop) may not reproduce the effect.

### 31. Yeager et al. (2014)
Yeager, D. S., Purdie-Vaughns, V., Garcia, J., Apfel, N., Brzustoski, P., Master, A., Hessert, W. T., Williams, M. E., & Cohen, G. L. (2014). Breaking the cycle of mistrust: Wise interventions to provide critical feedback across the racial divide. *Journal of Experimental Psychology: General, 143*(2), 804–824. https://doi.org/10.1037/a0033906
- **Verified via:** https://api.crossref.org/works/10.1037/a0033906 ; abstract via PubMed PMID 23937186
- **Evidence grade:** Peer-reviewed empirical (3 double-blind randomised field experiments)
- **Annotation:** "Wise feedback" (critical feedback framed by the teacher's high standards and belief in the student) increased essay revision rates and quality. Effects were strongest among African American students with low trust in school, and it halted a 2-year decline in trust. Attributional retraining raised grades and narrowed the achievement gap.
- **Relevance to Middle Cop:** Strong causal evidence that challenge works *when paired with* signalled support. **Supports** the residual logic (challenge alone fails without support), but **challenges** an assumption that the bad cop's challenge works independently of the relationship.

---

## G. Counter-evidence sources (consistency and authenticity)

### 32. Cialdini, Trost & Newsom (1995)
Cialdini, R. B., Trost, M. R., & Newsom, J. T. (1995). Preference for consistency: The development of a valid measure and the discovery of surprising behavioral implications. *Journal of Personality and Social Psychology, 69*(2), 318–328. https://doi.org/10.1037/0022-3514.69.2.318
- **Verified via:** https://api.crossref.org/works/10.1037/0022-3514.69.2.318
- **Evidence grade:** Peer-reviewed empirical (scale development)
- **Annotation:** Develops the Preference for Consistency scale. People differ in how much they value consistency in their own and *others'* responses, and this predicts behaviour in consistency-based influence paradigms.
- **Relevance to Middle Cop:** **Challenge.** Observers, including the target, who score high on preference for consistency may see a stance-switching Middle Cop as unreliable. This is a cost the model should include.

### 33. Sheldon, Ryan, Rawsthorne & Ilardi (1997)
Sheldon, K. M., Ryan, R. M., Rawsthorne, L. J., & Ilardi, B. (1997). Trait self and true self: Cross-role variation in the Big-Five personality traits and its relations with psychological authenticity and subjective well-being. *Journal of Personality and Social Psychology, 73*(6), 1380–1393. https://doi.org/10.1037/0022-3514.73.6.1380
- **Verified via:** https://api.crossref.org/works/10.1037/0022-3514.73.6.1380 ; abstract via OpenAlex
- **Evidence grade:** Peer-reviewed empirical (2 studies)
- **Annotation:** Big Five levels differed across roles, and within-person variation tracked how authentic people felt in each role. *Cross-role consistency* and *mean authenticity* were independent predictors of psychological and physical well-being.
- **Relevance to Middle Cop:** **Challenge for the actor, not the target.** Switching stances may cost the Middle Cop well-being if the switches feel inauthentic. Way out: if the Middle Cop's *goal* (the target's welfare) stays the same, stance changes may feel authentic. That is an empirical question worth raising.

### 34. Donahue, Robins, Roberts & John (1993)
Donahue, E. M., Robins, R. W., Roberts, B. W., & John, O. P. (1993). The divided self: Concurrent and longitudinal effects of psychological adjustment and social roles on self-concept differentiation. *Journal of Personality and Social Psychology, 64*(5), 834–846. https://doi.org/10.1037/0022-3514.64.5.834
- **Verified via:** https://api.crossref.org/works/10.1037/0022-3514.64.5.834
- **Evidence grade:** Peer-reviewed empirical (concurrent and longitudinal)
- **Annotation:** Higher self-concept differentiation (seeing oneself as having different traits in different roles) was associated with poorer psychological adjustment, concurrently and longitudinally. The authors read differentiation as fragmentation rather than specialisation.
- **Relevance to Middle Cop:** **Challenge.** Being "bad cop here, good cop there" could fragment the self. The Middle-Cop theory should separate *behavioural* variation driven by a unified rule from *self-concept* fragmentation.

---

## Excluded (could not verify, or deliberately not included)

- **Kaplan & Kaiser (2003), "Developing versatile leadership," *MIT Sloan Management Review*, 44(4).** The article exists (sloanreview.mit.edu), but I did not confirm volume, issue and pages from a primary record. Practitioner outlet. Excluded under the "uncertain = fail" rule.
- **Kaiser & Kaplan claim of "~7,000 managers / ~60,000 raters, strong negative correlation between lopsidedness and effectiveness".** Only in a practitioner AMA article and a vendor research review (LVI Research Review PDF). Not peer-reviewed and not verified. Excluded as a citation; mentioned only as a lead under #21.
- **Bondy, Ross, Hambacher & Acosta (2013), *Urban Education*, warm-demander follow-up with first-year teachers.** Seen only in a secondary summary. Not verified.
- **Ware (2006), warm-demander pedagogy, *Urban Education*.** Seen only in a secondary summary. Not verified.
- **Kiesler (1996), *Contemporary Interpersonal Theory and Research* (Wiley), book with clinical guidance on not giving the complementary response.** Not searched to the iron-rule standard. Excluded; Kiesler (1983) covers the taxonomy.
- **Tracey, Albright & Sherry (1999), complementarity over the course of CBT.** Seen only in search snippets. Not verified.
- **Credé & Howardson (2017) / JMIS 2017 online-groups critique of the c factor.** Seen only in secondary mentions. Not verified. Bates & Gupta (#26) is the verified counter-source.

---

## Counter-evidence / tensions (for the paper's Discussion and Limitations)

1. **Fit, not flexibility, is what predicts outcomes.** Cheng et al. (2014): cross-situational *variability* and *broad repertoire* had only small links to adjustment. *Strategy–situation fit* had moderate ones. The 80% credibility interval includes zero. → The Middle Cop has to be defined and tested as *residual-fitting*, and the simulation needs a "random switcher" control to show that diagnosis accuracy, not variability, does the work. Bonanno & Burton's (2013) "feedback responsiveness" component also implies a cost when diagnosis is wrong.

2. **Consistency is valued, by observers and for the self.** Cialdini et al. (1995): people differ in how much they want others to be consistent. Donahue et al. (1993) and Sheldon et al. (1997): cross-role inconsistency is linked to lower well-being, alongside the independent role of authenticity. → Two costs to model: (a) *trust and predictability cost* on the target's side (a switching agent is harder to read), and (b) *authenticity cost* for the Middle Cop. Possible resolution: stay consistent at the level of the rule or goal and vary at the level of behaviour (Mischel & Shoda's stable if–then signature; Kenrick & Funder).

3. **One source with both stances may beat stances split across actors.** Kleinfeld (1975), Baumrind (1966), Cohen et al. (1999) and Yeager et al. (2014) all find benefits when *the same* agent combines warmth and demand. Wise feedback works partly because the critic is also the one who signals belief. → This directly challenges a naïve good-cop/bad-cop division of labour, and therefore a Middle Cop who just picks one pole. The paper should either (a) say the Middle Cop supplies the *missing marginal component* while keeping a baseline of warmth (a warm bad cop), or (b) model credibility, where challenge only works if the challenger has some relational capital.

4. **The pull toward complementarity works against the Middle Cop.** Markey et al. (2003), Sadler & Woody (2003) and Tracey (1994) show that partners elicit similar affiliation and opposite dominance. A Middle Cop next to a warm co-actor is pulled toward warmth. Becoming the bad cop takes effort against that pull. Tracey (1994) suggests hostility pulls complementary responses less reliably than friendliness does, so the switch may be asymmetric. Tracey's (1993) middle-stage drop in complementarity in successful therapy suggests that breaking the pattern on purpose can help, but Friedlander's 1993 commentary disputes this.

5. **Diagnosis is biased.** Sadler & Woody (2003): trait-dominant people overestimate their own dominance, and trait-affiliative people see interactions as warmer. → A real Middle Cop may misjudge the residual, including their own contribution to it. The model should include a diagnosis-noise or bias parameter. Social-sensitivity evidence (Woolley et al., 2010; Engel et al., 2014) suggests this skill varies between people.

6. **The collective-intelligence evidence is contested.** Woolley et al. (2010) and Riedl et al. (2021) support a social-sensitivity- and process-driven c factor. Bates & Gupta (2017) attribute group performance mainly to individual IQ. → Do not rest the team-level argument on the c factor alone.

7. **Self-monitoring is not the Middle Cop.** High self-monitors adapt to *match* expectations (Snyder, 1974; Gangestad & Snyder, 2000). The Middle Cop adapts to *supply what is missing*, which often means *not* matching. Reviewers may say "this is just self-monitoring" or "this is just complementarity". The relational-residual (triadic, co-actor-conditioned) rule is the defence, and it should be stated formally.
