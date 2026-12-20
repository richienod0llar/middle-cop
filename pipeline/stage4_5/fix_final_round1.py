"""Stage 4.5 round-1 fixes (citation wording, claims, proofs, numbers)."""
import sys
from pathlib import Path

P = Path('/Users/rudraksha.samdhani/middle-cop-paper/paper/main.tex')
s = P.read_text()


def rep(old, new):
    global s
    n = s.count(old)
    if n != 1:
        sys.exit(f'expected 1, found {n}: {old[:100]!r}')
    s = s.replace(old, new)


# ---- abstract
rep(r"with independent misreadings, helpers who take each other into account reach the best group outcome without communicating.",
    r"with independent misreadings, helpers who know how many others are helping and use the equilibrium gain reach the best group outcome without communicating.")
rep(r"Across \GRN{} re-tuned random parameter settings the fixed stance was significantly better in \GRHelpFixedSig\% and the rule in \GRHelpRuleSig\%.",
    r"Across \GRN{} random parameter settings with both re-tuned, the fixed stance was significantly better in \GRHelpFixedSig\% and the rule in \GRHelpRuleSig\%, a roughly even split; when only need-contingent responsiveness builds trust, the fixed stance won more often (\GRContFixedSig\% against \GRContRuleSig\%).")

# ---- background: section 2.2 (support)
rep(r"Support that recipients notice can undermine their sense of efficacy, while ``invisible'' support helps without that cost \citep{bolger2000}, and spouses who receive more support than they want are less satisfied, much as those who receive less \citep{brock2009}.",
    r"Support that recipients notice carries an emotional cost, while ``invisible'' support helps without it \citep{bolger2000}, and in a longitudinal study of spouses, receiving more support than wanted was the greater risk to marital satisfaction, more so than receiving less \citep{brock2009}.")
rep(r"These findings shape our simulation: support helps growth up to the need and slows it beyond, and trust grows with responsiveness, not only with consistency.",
    r"These findings shape our simulation: support helps growth up to the need and slows it beyond (with a weaker penalty for excess than for shortfall, a modelling assumption that runs against the marital evidence and that we vary), and trust grows with responsiveness, not only with consistency.")
# ---- 2.3
rep(r"Functional leadership and team adaptation describe a monitor--assess--act loop that fills unmet needs \citep{hackman1986,zaccaro2001,morgeson2010,burke2006,kaiser2010}.",
    r"Functional leadership and team adaptation describe a monitor--assess--act loop that fills unmet needs \citep{hackman1986,zaccaro2001,morgeson2010,burke2006}, and leadership research treats mastering opposite behaviours as a skill \citep{kaiser2010}.")
rep(r"In social insects, response-threshold models have agents act on work others leave undone and specialise over time \citep{bonabeau1996,beshers2001}, agent-based models in this journal have studied how roles emerge \citep{duong2005}",
    r"In social insects, response-threshold models have agents act on work others leave undone \citep{bonabeau1996}, and in variants with reinforcement they specialise over time \citep{beshers2001}; agent-based models in the \emph{Journal of Artificial Societies and Social Simulation} have studied how roles emerge \citep{duong2005}")
# ---- 2.4
rep(r"inconsistent discipline by one parent predicts adolescent problem behaviour \citep{halgunseth2013}, and a warm co-parent did not reliably offset the other parent's harshness \citep{schofield2016}.",
    r"parents' inconsistent discipline predicts early adolescent problem behaviour, partly through delinquency-oriented attitudes \citep{halgunseth2013}, and a warm co-parent buffered the link between the other parent's harshness and adolescents' self-rated health but amplified its link with gains in body mass index \citep{schofield2016}.")
rep(r"Adolescents grant adults authority over moral and conventional matters while claiming personal issues as their own \citep{smetana1994}, so a non-parent's limits are likely to be accepted when they concern shared conventions and come from someone already trusted.",
    r"Adolescents and parents agree that parents hold authority over moral and conventional matters, while adolescents claim personal issues as their own \citep{smetana1994}; by extension, we suggest, a non-parent's limits are more likely to be accepted when they concern shared conventions and come from someone already trusted.")
# ---- 2.5
rep(r"The good-cop/bad-cop tactic has been studied mainly as a way to extract concessions \citep{hilty1993,brodt2000,rafaeli1991,cialdini1975,vankleef2004,vankleef2009}, and in interrogation,",
    r"The good-cop/bad-cop tactic has been studied mainly as a way to extract concessions \citep{hilty1993,brodt2000,rafaeli1991}, alongside related sequential-request and emotional tactics \citep{cialdini1975,vankleef2004,vankleef2009}, and in interrogation,")
rep(r"a parental good-cop/bad-cop routine staged ``for the child's own good'' still works by steering the child's emotions rather than by giving reasons, which is the mark of manipulation on influential accounts \citep{noggle1996}.",
    r"a parental good-cop/bad-cop routine staged ``for the child's own good'' works by inducing feelings that do not fit the child's actual situation (the stern parent is not really as angry as shown), which on Noggle's account is what makes influence manipulative \citep{noggle1996}.")
# ---- 2.6 Aristotle locators, Väyrynen
rep(r"Aristotle defines virtue as a mean ``relative to us'', not the arithmetic mean of the object (\emph{Nicomachean Ethics} II.6, 1106a26--b7), and the right response to feel and act ``at the right times, with reference to the right objects, towards the right people, with the right motive, and in the right way'' (1106b21--23; \citealp{aristotle2009}).",
    r"Aristotle defines virtue as a state lying in a mean ``relative to us'' (\emph{Nicomachean Ethics} II.6, 1106b36--1107a2), not the arithmetic mean of the object (1106a26--b7): feelings are intermediate and best when felt ``at the right times, with reference to the right objects, towards the right people, with the right motive, and in the right way'' (1106b21--23), and the same holds for actions (1106b23--24; \citealp{aristotle2009}).")
rep(r"We treat the residual rule as a \emph{default} principle, which holds unless defeated \citep{vayrynen2006};",
    r"We treat the residual rule as a \emph{hedged} principle, which holds unless defeating conditions obtain \citep{vayrynen2006};")
# ---- 2.7 formal precedents
rep(r"The residual best response is standard in public-good provision \citep{bergstrom1986,andreoni1990}.",
    r"The residual best response is standard in public-good provision \citep{bergstrom1986}, and real offsetting is partial \citep{andreoni1990}.")
# ---- section 3
rep(r"It can be measured as the gap between the target's desired and received support \citep{brock2009}, by observer ratings of developmental need, or by clinicians.",
    r"It can be measured by observer ratings of developmental need, by clinicians, or, for support, from the target's reports of how much support it wants relative to what it receives \citep{brock2009}.")
rep(r"And excess is penalised as much as shortfall on both axes; the evidence that over-provided support is costly \citep{bolger2000,brock2009} supports a penalty, not its symmetry, so the simulation uses a growth function in which over-support costs less than under-support.",
    r"And excess is penalised as much as shortfall on both axes. The evidence that visible support has costs \citep{bolger2000} and that over-provided support can be the greater risk \citep{brock2009} supports a penalty for excess, not its symmetry; the simulation's growth function penalises excess support less than shortfall, which runs against the marital evidence, so we vary the excess penalty from 0 to 2.")
rep(r"Helpers bear emotional labour \citep{hochschild1983} and may become",
    r"Helpers do emotion work \citep{hochschild1983} and may become")
rep(r"Emotional labour is unevenly distributed and often divided along gender lines \citep{hochschild1983},",
    r"Emotion work is unevenly distributed and often divided along gender lines \citep{hochschild1983},")

# ---- section 4: intro, Prop 4, Prop 6
rep(r"Full proofs are in Appendix~\ref{app:proofs}. Every proposition was checked numerically against a simulation of its own setting;",
    r"Full proofs are in Appendix~\ref{app:proofs}. Propositions~\ref{prop:value}--\ref{prop:polar} were checked numerically against simulations of their own settings (Propositions~\ref{prop:residual} and~\ref{prop:redundancy} are elementary);")
rep(r"if the helper must estimate $m$, its loss rises by at most $\tr\Cov(\hat m)$.",
    r"if the helper must estimate $m$ with an unbiased estimate $\hat m$ independent of the current reading and uses a symmetric gain with $0\preceq K\preceq I$, its loss rises by at most $\tr\Cov(\hat m)$.")
rep(r"Reaching this equilibrium by repeated best responses, each helper replying to the others' last gains, converges if and only if $n<2+\tau^2/\sigma^2$.",
    r"Reaching this equilibrium by repeated \emph{simultaneous} best responses, all helpers replying at once to the others' last gains, converges if and only if $n<2+\tau^2/\sigma^2$; replies taken one helper at a time converge for any $n$.")
rep(r"Part (c) says that awareness of the others is enough to reach the best outcome, but only if helpers already use the equilibrium gain: helpers who \emph{learn} it by replying to each other in turns over-correct beyond the same threshold, so beyond it they need a convention such as dividing the correction equally, or a designated helper.",
    r"Part (c) says that awareness of the others is enough to reach the best outcome if helpers use the equilibrium gain. Helpers who adjust toward it by replying to each other all at once over-correct beyond the same threshold, while helpers who reply in turns do not; so beyond the threshold they need either turn-taking or a convention such as dividing the correction equally, or a designated helper.")
rep(r"If each helper also supplied the mean residual $m$, the group would add a bias $(n-1)m$, contributing $(n-1)^2\lVert m\rVert^2$ to the loss, and the threshold would fall to two or fewer whatever the noise; the agent-based test in Section~\ref{sec:results2} shows this.",
    r"If each helper also supplied the mean residual $m$, the group would add a bias $(n-1)m$, contributing $(n-1)^2\lVert m\rVert^2$ to the loss, so the threshold falls further the larger the mean is relative to $\sigma^2$; the agent-based test in Section~\ref{sec:results2} shows as-if-alone helpers doing worse with each one added.")
# ---- Prop 10 discussion
rep(r"in which each party's behaviour provokes more of the opposite in the other, so that differences accelerate in one direction and track conflict \citep{bateson1935},",
    r"in which, in its complementary form, each party's behaviour provokes more of the opposite in the other, so that differences accelerate in one direction and track conflict \citep{bateson1935},")
rep(r"It also differs from response-threshold models of division of labour, in which specialisation is reinforced and becomes stable \citep{bonabeau1996,beshers2001}:",
    r"It also differs from response-threshold models of division of labour with reinforcement, in which specialisation is reinforced and becomes stable \citep{beshers2001}:")

# ---- section 5 findings
rep(r"raises competence over the best fixed stance by \MRespFullWMDiffAuc{} (95\% CI \MRespFullWMDiffAucLo{} to \MRespFullWMDiffAucHi) and lowers stress by \MRespFullWMDiffStress{} (Table~\ref{tab:abm}).",
    r"raises competence over the best fixed stance by \MRespFullWMDiffAuc{} (95\% CI \MRespFullWMDiffAucLo{} to \MRespFullWMDiffAucHi) and changes mean stress by \MRespFullWMDiffStress{} (Table~\ref{tab:abm}).")
rep(r"the best fixed stance wins on competence (\MOneFullWMDiffAuc) although the rule still lowers stress (\MOneFullWMDiffStress).",
    r"the best fixed stance wins on competence (\MOneFullWMDiffAuc) although the rule still has lower stress (difference \MOneFullWMDiffStress).")
rep(r"Across reading noise and frequency of stern days, the rule wins up to a noise level of \MapTauRuleMax{} and the fixed stance wins from \MapTauFixedMin{} upward",
    r"Across reading noise and frequency of stern days, the rule wins or ties up to a noise level of \MapTauRuleMax{} and the fixed stance wins from \MapTauFixedMin{} upward")
rep(r"the rule was significantly better in \GRHelpRuleSig\% of draws and the fixed stance in \GRHelpFixedSig\% (contingent trust: \GRContRuleSig\% and \GRContFixedSig\%); the median difference was \GRHelpMedian{} (\GRContMedian).",
    r"the rule was significantly better in \GRHelpRuleSig\% of draws and the fixed stance in \GRHelpFixedSig\%, a roughly even split (with \GRN{} draws these shares are precise to about $\pm3$ percentage points; earlier runs with 100 draws varied by more across seeds). When only need-contingent responsiveness builds trust, the fixed stance won more often (\GRContFixedSig\% against \GRContRuleSig\%). The median difference was \GRHelpMedian{} (contingent: \GRContMedian).")
rep(r"In the direct test of Proposition~\ref{prop:crowd}, helpers acting as if alone made things worse with every helper added: competence fell from \CRMidNOneAloneAuc{} with one helper to \CRMidNTwoAloneAuc{} with two and \CRMidNFourAloneAuc{} with four, because each also supplied the mean residual.",
    r"In the direct test of Proposition~\ref{prop:crowd}, helpers acting as if alone made things worse with every helper added: competence was \CRMidNZeroAloneAuc{} with no helper, \CRMidNOneAloneAuc{} with one, \CRMidNTwoAloneAuc{} with two, \CRMidNThreeAloneAuc{} with three and \CRMidNFourAloneAuc{} with four, so as-if-alone helpers beat having none only up to two helpers, consistent with each also supplying the mean residual.")

# ---- discussion
rep(r"Awareness of the others is enough if helpers already use the shared gain, but helpers who find it by replying to each other over-correct when there are many of them, so in practice a convention (divide the correction, take turns, or designate one helper) is the safer remedy.",
    r"Awareness of the others is enough if helpers use the shared gain; helpers who find it by replying to each other all at once over-correct when there are many of them, so in practice taking turns or a convention (divide the correction, or designate one helper) is the safer remedy.")
rep(r"The openness test, whether the role could be explained to the target, is therefore necessary, not sufficient.",
    r"The openness test, whether the role could be explained to the target, is therefore necessary, not sufficient; on Noggle's account the staged routine fails because the feelings it induces do not fit the situation, whether or not it is later explained.")
rep(r"And position matters: a trusted third party outside the primary caregiving relationship may change stance at lower cost and is less likely to be drawn into coparenting conflict \citep{teubert2010,dubois2005,vandam2018}.",
    r"And position may matter. Natural mentors outside the family benefit adolescents \citep{dubois2005,vandam2018}, and coparenting conflict predicts worse adjustment \citep{teubert2010}; we conjecture that a trusted third party outside the primary caregiving relationship can change stance at lower cost and is less likely to be drawn into that conflict.")
rep(r"\emph{Strategic co-actors}: a caregiver may soften because someone else is firm \citep{hernandezleal2017}.",
    r"\emph{Strategic co-actors}: a caregiver may soften because someone else is firm (by analogy with the non-stationarity that adaptive co-players create in multi-agent learning; \citealp{hernandezleal2017}).")

# ---- appendix B
rep(r"variability without fit does not help \citep{cheng2014};",
    r"variability without fit helps less than fit \citep{cheng2014};")
rep_old = r"Global sensitivity: \GSN{} Latin-hypercube draws over $p\in[0,0.2]$, $\eta_r,\eta_w,\eta_c\in[0,0.06]$, reading noise $[0.02,0.3]$, $p_{\text{stern}}\in[0,0.3]$, stress effect $[0,2]$, growth width $[0.04,0.16]$, initial trust $[0.2,1]$, elder support $[0.6,1]$, over-support cost $[0,1]$; 60 replications each; standardised rank-regression coefficients."
rep(rep_old,
    r"Global sensitivity: \GRN{} Latin-hypercube draws per trust form over $p\in[0,0.2]$, $\eta_r,\eta_w,\eta_c\in[0,0.06]$, reading noise $[0.02,0.6]$, $p_{\text{stern}}\in[0,0.3]$, stress effect $[0,2]$, growth width $[0.04,0.16]$, initial trust $[0.2,1]$, elder support $[0.6,1]$, over-support cost $[0,2]$; both families re-tuned in every draw with reduced grids (12 replications) and evaluated on 60 fresh replications; standardised rank-regression coefficients.")
rep(r"\emph{Re-tuned global analysis:} \GRN{} draws, both families re-tuned with reduced grids (12 replications) and evaluated on 60 fresh replications each; reading noise up to 0.6 and over-support cost up to 2. \emph{Crowd test:} helpers' readings share a running mean estimate; no trust dynamics; 200 replications of 600 periods; reading noise 0.15 and 0.4.",
    r"\emph{Crowd test:} zero to four helpers; helpers share a running estimate of the residual's mean and variance; no trust dynamics; 200 replications of 600 periods; reading noise 0.15 and 0.4; common random numbers within each helper count.")

P.write_text(s)
print('ok')
