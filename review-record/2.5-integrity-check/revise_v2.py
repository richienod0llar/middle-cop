"""Stage 2.5 corrections to paper/main.tex. Every replaced passage must occur exactly once."""
import re
import sys
from pathlib import Path

P = Path('/Users/rudraksha.samdhani/middle-cop-paper/paper/main.tex')
s = P.read_text()


def rep(old, new):
    global s
    n = s.count(old)
    if n != 1:
        sys.exit(f'expected 1 occurrence, found {n}: {old[:90]!r}')
    s = s.replace(old, new)


def rep_between(start, end, new, keep_end=True):
    """Replace text from `start` (inclusive) up to `end` (exclusive if keep_end)."""
    global s
    i = s.index(start)
    j = s.index(end, i)
    s = s[:i] + new + s[j:]


# ---------------------------------------------------------------- preamble
rep('\\usepackage{makecell}', '\\usepackage{makecell}\n\\input{numbers.tex}')

# ---------------------------------------------------------------- abstract
rep_between('\\begin{abstract}', '\\medskip\\noindent\\textbf{Keywords:}', r"""\begin{abstract}
\noindent
Folk psychology knows two roles for people who help, raise or persuade someone: the \emph{good cop}, who supplies warmth and support, and the \emph{bad cop}, who supplies structure and challenge. We formalise a third, the \emph{middle cop}: an agent who reads what a target needs, subtracts what the others around the target already supply, and supplies the remainder, becoming the good or the bad cop as that remainder changes. The residual rule is old (it is the best response in public-good provision without income effects and the core of functional leadership theory), so the contribution is integrative. In a support--challenge model we prove ten propositions that connect research on flexibility, complementarity, caregiving, negotiation, ethics, control and learning. Most restate known results in this setting. One combines them into a result we did not find stated: uncoordinated middle cops, each calibrated as if acting alone, beat having none only when their number is below $2+\tau^2/\sigma^2$, two plus the ratio of diagnostic noise to situational variability. Two give known mathematics an interpersonal reading: caregivers who both compensate, without a personal default, drift into opposite roles while the target's needs appear met; and an agent that learns only from hindsight cannot beat the best fixed role unless the situation is persistent. An agent-based family simulation confirms that the best fixed role is set by the co-actor and that switching without diagnosis is worse than the best fixed role. It also shows where the middle cop stops helping: when the friend's challenge depends on trust and stance changes erode it, a consistent, mostly firm stance outperforms the implemented middle-cop rules, and two balanced caregivers outperform a lopsided one plus a middle cop. The middle cop is a second-best repair whose value depends on accurate reading, coordination, and a relationship that tolerates change.

""")

# ---------------------------------------------------------------- introduction
rep("The rule ``contribute what is needed minus what others already contribute'' is the best response in models of private public-good provision \\citep{bergstrom1986}",
    "The rule ``contribute what is needed minus what others already contribute'' is, in the absence of income effects, the best response in models of private public-good provision \\citep{bergstrom1986}")
rep_between("\\item \\textbf{A formal model with ten propositions}", "\\item \\textbf{A relational decomposition",
r"""\item \textbf{A formal model with ten propositions} (Section~\ref{sec:results1}). Most translate known results (from public economics, team theory, stabilisation policy, control, quantisation and online learning) into this setting, which is useful because it shows they are facets of one problem. One, a crowd threshold for uncoordinated middle cops (Proposition~\ref{prop:crowd}), is a short corollary that we did not find stated. Two give known mathematics an interpersonal reading: role polarisation under mutual compensation (Proposition~\ref{prop:polar}), which mirrors drift between parallel integral controllers, and the difference between perceptive and reactive agents (Proposition~\ref{prop:learn}).
""")
rep("Harsh control is the parenting dimension most strongly linked to children's externalising problems \\citep{pinquart2017}",
    "Harsh and psychological control are the parenting dimensions most strongly linked to children's externalising problems \\citep{pinquart2017}")

# ---------------------------------------------------------------- background
rep("A meta-analysis of 329 samples found", "A meta-analysis of 329 effect sizes ($N=58{,}946$) found")
rep_between("What happens when two caregivers differ?", "On the other side,",
r"""What happens when two caregivers differ? In one study, adolescents with one authoritative parent did better academically than adolescents whose parents agreed with each other but were not authoritative, while homes with one authoritative and one non-authoritative parent showed more internalised distress at the time, a difference that did not persist over time \citep{fletcher1999}. Two authoritative parents produced the best outcomes, but one authoritative parent could in most cases buffer a child against a less optimal style \citep{simons2007}. In a large longitudinal sample, a father's supportiveness mattered for children's school readiness mainly when the mother's supportiveness was at or below average \citep{martin2010}, which is the residual logic observed in the wild. """)
rep("children's perceived dissimilarity between parents in warmth predicted problems over and above the level of parenting \\citep{berkien2012}",
    "children's perceived dissimilarity between parents in warmth was associated with more internalising and externalising problems over and above the level of parenting, although the effects were small \\citep{berkien2012}")
rep("and a warm co-parent did not reliably offset the effects of harsh parenting \\citep{schofield2016}",
    "and a warm co-parent buffered the link between the other parent's harshness and adolescents' self-rated physical health but amplified its link with gains in body mass index \\citep{schofield2016}")
rep("A later study of the team tactic supported a model of strategic role differentiation, with an asymmetry depending on the target's initial inclination \\citep{brodt2000}.",
    "Two later studies of the team tactic largely supported a social-cognitive model of how it persuades, except for an asymmetry depending on the target's initial inclination \\citep{brodt2000}.")
rep("In interrogation, contrast tactics contribute to false confessions \\citep{kassin2004,kassin2010}.",
    "In interrogation, tactics that combine pressure (maximisation) with sympathy (minimisation), the structure of the good-cop/bad-cop routine, are implicated in false confessions \\citep{kassin2004,kassin2010}.")
rep("and it describes harmony (\\emph{he}) as different contributions acting in due degree \\citep{ames2001}.",
    "and it describes harmony (\\emph{he}) as the feelings, once aroused, each attaining due measure, which Ames and Hall read as the blending of different elements into a whole \\citep{ames2001}.")
rep("and describes him as ``a complete concert'' \\citep{mengzi2008}.",
    "and describes him as ``a complete concert'' (\\citealp{legge1895}; for a modern translation see \\citealp{mengzi2008}).")
rep("The residual best response, with its one-for-one crowding out, is standard in private public-good provision \\citep{bergstrom1986}, and warm-glow giving explains why real offsetting is partial \\citep{andreoni1990}.",
    "The residual best response is standard in private public-good provision, where government contributions financed from contributors crowd out private giving one-for-one \\citep{bergstrom1986}, and warm-glow giving explains why real offsetting is partial \\citep{andreoni1990}. Team decision theory analyses quadratic problems in which several agents act on private signals \\citep{radner1962}.")
rep("oscillations in supply chains and the beer game \\citep{sterman1989,lee1997}, and crowding in the minority game \\citep{arthur1994,challet1997,savit1999}.",
    "oscillations in supply chains and the beer game \\citep{sterman1989,lee1997}, crowding in the minority game \\citep{arthur1994,challet1997,savit1999}, and drift between parallel integral controllers, which engineers remove with droop or leaky integration \\citep{simpsonporco2013,weitenberg2019,tegling2019}.")

# ---------------------------------------------------------------- model: definition
rep_between("\\begin{definition}[Middle cop]", "\\paragraph{The sibling example in the model.}", r"""\begin{definition}[Middle-cop rule]
An agent follows the middle-cop rule if, in each period, it supplies its reading of the residual, shrunk toward its running estimate of the mean residual by its confidence in that reading: $x_t=\hat m_t+K_t(\hat r_t-\hat m_t)$, where $\hat r_t$ is its reading of what the target needs minus what the co-actors supply, $\hat m_t$ its estimate of the mean residual and $K_t$ a gain.
\end{definition}

The rule is a behavioural hypothesis, and it can fail: it ignores costs that its reading does not capture, such as trust lost when a stance changes. It should be kept apart from the \emph{optimal policy}, which minimises the target's expected loss given everything the agent knows and is best by construction. In the quadratic, additive model of this section the two coincide when the gain is calibrated (Propositions~\ref{prop:residual} and~\ref{prop:noise}); in the agent-based model of Section~\ref{sec:results2} they do not, and we report how the rule fares there. The rule's consistency lies in its form and its end, which are fixed; its behaviour varies with what the agent reads. A \emph{perceptive} agent reads $r_t$ (possibly with noise) before acting; a \emph{reactive} one sees only past outcomes.

""")

# ---------------------------------------------------------------- results I
rep("This is the interpersonal version of the public-good best response \\citep{bergstrom1986}.",
    "This is the interpersonal version of the public-good best response without income effects \\citep{bergstrom1986}.")
rep("If the existing stances already meet the target's need in the direction of $v$ ($\\langle r,v\\rangle\\le 0$), adding $v$ strictly increases the loss.",
    "If the existing stances already meet the target's need in the direction of $v\\neq0$ ($\\langle r,v\\rangle\\le 0$), adding $v$ strictly increases the loss.")
rep("The loss of the best fixed stance matched the theoretical value $2[(1-\\gamma)^2\\sigma^2+\\sigma_\\eta^2]$ to within 0.03 at every $\\gamma$",
    "The loss of the best fixed stance matched the theoretical value $2[(1-\\gamma)^2\\sigma^2+\\sigma_\\eta^2]$ to within \\AMaxDev{} at every $\\gamma$")
rep("is worse than the best fixed stance by 0.84 units at every $\\gamma$",
    "is worse than the best fixed stance by \\ARandExLo--\\ARandExHi{} units at every $\\gamma$ (though better than the good cop)")
rep("Real middle cops misread situations. Suppose the agent sees $y_t=r_t+\\varepsilon_t$, where the noise $\\varepsilon_t$ has covariance $T$ and is independent of $r_t$.",
    "Real middle cops misread situations. Suppose the agent sees $y_t=r_t+\\varepsilon_t$, where the noise $\\varepsilon_t$ has covariance $T$, is independent of $r_t$, and $\\Sigma_r+T$ is invertible.")
rep("Experiment B confirms the prediction exactly: the calibrated loss matched $\\sigma^2\\tau^2/(\\sigma^2+\\tau^2)$ to three decimals for every noise level",
    "Experiment B confirms the prediction: the calibrated loss matched $\\sigma^2\\tau^2/(\\sigma^2+\\tau^2)$ to within \\BMaxDev{} at every noise level")
rep("\\item With scalar gains summing to $\\kappa$, the steady-state variance of the unmet need is $q/[1-(1-\\kappa)^2]$ per dimension, minimised at $\\kappa=1$.",
    "\\item With scalar gains summing to $\\kappa\\in(0,2)$ and $Q=qI$, the steady-state variance of the unmet need is $q/[1-(1-\\kappa)^2]$ per dimension, minimised at $\\kappa=1$.")
rep("(for example $0.525$ against $0.526$ at $\\kappa=1.9$); sharing the gain or taking turns restores the single-agent loss (about $0.10$) for every $n$ from 1 to 4.",
    "(at $\\kappa=1.9$, between \\CNineLo{} and \\CNineHi{} across $n$, against \\CNineTh{} predicted); sharing the gain or taking turns restores the single-agent loss (\\CFixLo--\\CFixHi) for every $n$ from 1 to 4.")
rep("Suppose each of $n$ middle cops has a private noisy reading $y_{i,t}=r_t+\\varepsilon_{i,t}$ (independent noise, variance $\\tau^2$) of a residual with variance $\\sigma^2$, and supplies $x_{i,t}=k\\,y_{i,t}$.",
    "Suppose the co-actors already supply the best fixed stance, so that the residual has mean zero and variance $\\sigma^2$ (equivalently, agents respond to deviations from the mean residual). Each of $n$ middle cops has a private noisy reading $y_{i,t}=r_t+\\varepsilon_{i,t}$ (independent noise, variance $\\tau^2$) and supplies $x_{i,t}=k\\,y_{i,t}$.")
rep("Coordinated middle cops benefit from numbers because their independent readings average out; each should hold back by roughly a factor of $n$.",
    "Coordinated middle cops benefit from numbers because their independent readings average out; each should hold back, by roughly a factor of $n$ when $\\tau^2\\ll n\\sigma^2$.")
rep("The threshold has a counter-intuitive consequence: \\emph{noise protects against crowding}. Agents who are unsure of their reading shrink their responses and overlap less.",
    "The threshold has a counter-intuitive consequence: \\emph{noise protects against crowding}, in the sense that it raises the number of uncoordinated agents a group can absorb. Agents who are unsure of their reading shrink their responses and overlap less, although each still does worse than it would with a clearer reading.")
rep("We did not find this result in prior work, although it is close in spirit to crowding in the minority game \\citep{challet1997,savit1999}. Experiment H matches the formula to two or three decimals,",
    "Part (a) is an instance of team decision theory \\citep{radner1962}, and the over-reaction of separately calibrated agents is close in spirit to crowding in the minority game \\citep{challet1997,savit1999}; we did not find the threshold in (b) stated, although it is a short corollary. Experiment H matches the formula to within \\HMaxRel\\% (relative),")
rep("A middle cop with only two modes, good cop and bad cop, already removes $2/\\pi\\approx64\\%$ of the loss a fixed cop suffers; a third mode removes $81\\%$.",
    "In one dimension, a middle cop with only two modes, a softer and a firmer one, already removes $2/\\pi\\approx64\\%$ of the loss a fixed cop suffers, and a third mode removes $81\\%$. (In $d$ dimensions the two best modes lie along the residual's main axis and remove $(2/\\pi)\\lambda_{\\max}(\\Sigma_r)$ of the total $\\tr\\Sigma_r$.)")
rep("Lloyd iteration on 400{,}000 Gaussian draws gave $D_K$ of $1.002$, $0.364$, $0.190$ and $0.118$ for $K=1$ to $4$, matching the tabulated values \\citep{max1960}.",
    "Lloyd iteration on 400{,}000 Gaussian draws gave $D_K$ of \\DKOne, \\DKTwo, \\DKThree{} and \\DKFour{} for $K=1$ to $4$, within $0.002$ of the tabulated values \\citep{max1960}.")

# band of inaction: statement and text
rep_between("Changing stance is not free:", "% =====================================================================\n\\subsection{Reading the room versus learning from hindsight}" if False else "\\subsection{Reading the room versus learning from hindsight}", r"""Changing stance is not free: it can confuse the target or erode trust. Let a binary middle cop choose $x_t\in\{-a,+a\}$ on one axis after reading the residual $r_t$, and pay $c>0$ for each switch.

\begin{proposition}[Band of inaction]\label{prop:band}
\begin{enumerate}[label=(\alph*)]
\item Suppose the agent minimises expected discounted cost $\E\sum_t\beta^t[(r_t-x_t)^2+c\,\mathbf{1}\{x_t\ne x_{t-1}\}]$ with $\beta\in(0,1)$. For any residual process, an optimal policy never switches when $|r_t|\le c(1-\beta)/(4a)$.
\item Suppose the residual is autoregressive, $r_{t+1}=\rho r_t+\eta_{t+1}$ with $\rho\in[0,1)$ and mean-zero innovations. Relative to not switching, switching at $r_t=r$ and then holding the new stance for any fixed number of periods reduces expected loss by at most $4a|r|/(1-\rho)$, so such a switch cannot pay unless $|r|>c(1-\rho)/(4a)$.
\end{enumerate}
\end{proposition}

Part (a) holds for every policy but is weak when the future is weighted heavily; part (b) is sharper but covers only switch-and-hold strategies. Both say the same thing qualitatively: a middle cop should not respond to every small change, and the band within which it holds its role widens with the cost of switching. This is the interpersonal form of the band of inaction in investment under uncertainty \citep{dixit1989}. In Experiment E, which uses an autoregressive residual with unit variance, $a=1$ and 1{,}500 periods, the optimal switching threshold was zero without switching costs and grew with them (for $\rho=0.5$: \EUHalfHalf, \EUHalfTwo{} and \EUHalfFive{} for $c=0.5$, 2 and 5), always above the bound in part (b), because a switch may later need to be undone (Figure~\ref{fig:E}).

\begin{figure}[t]
\centering
\includegraphics[width=\textwidth]{figures/E_switching_cost.pdf}
\caption{Experiment E. Mean loss plus switching cost as a function of the switching threshold. Dots mark the optimum; the dotted line is the fixed cop.}
\label{fig:E}
\end{figure}

""")

rep("\\item No agent that acts only on past observations can do better per period than $\\E[\\tr\\Cov(r_t\\mid r_1,\\dots,r_{t-1})]$. For independent residuals this is $\\tr\\Sigma_r$, the loss of the best fixed cop. For a one-dimensional autoregressive residual with persistence $\\rho$ and variance $\\sigma^2$, it is $(1-\\rho^2)\\sigma^2$.",
    "\\item No agent that acts only on past observations can do better per period than $\\E[\\tr\\Cov(r_t\\mid r_1,\\dots,r_{t-1})]$. For independent residuals this is $\\tr\\Sigma_r$, the loss of the best fixed cop. For a one-dimensional Gaussian autoregressive residual with persistence $\\rho$, variance $\\sigma^2$ and innovations independent of the past, it is $(1-\\rho^2)\\sigma^2$.")
rep("Learning from hindsight converges to the best \\emph{fixed} role at a logarithmic rate \\citep{hazan2007}, but no further.",
    "With independent residuals, learning from hindsight approaches the best \\emph{fixed} role with regret that grows only logarithmically \\citep{hazan2007}, but it cannot do better than that role.")
rep("In the original intuition, ``observing the situation'' is not decoration: it is the part that makes the middle cop possible. Experiment F matched part (a) within simulation error at every horizon (for example 24.16 observed against 24.24 predicted at $T=10{,}000$).",
    "In the original intuition, ``observing the situation'' is not decoration: it is what lets the middle cop capture the full value of adaptation. Both parts are textbook results (the running-mean regret for squared loss and the one-step prediction-error bound for stationary processes); the contribution here is the interpretation. Experiment F, which draws $m$ uniformly from $[-2,2]^2$ with $\\Sigma_r=I$ and $x_1=0$, matched part (a) within simulation error at every horizon (for example \\FObs{} observed, 95\\% interval \\FLo--\\FHi, against 24.24 predicted at $T=10{,}000$).")
rep("\\item With a personal default ($\\lambda>0$), the split is stationary with variance",
    "\\item With a personal default ($0<\\lambda<2$), the split is stationary with variance")
rep("A personal default anchors the split, at the cost of a small, predictable bias. In everyday terms: be a warm bad cop or a firm good cop, not a pure one. This is consistent with the evidence that warmth and demand work best when one person supplies both \\citep{baumrind1966,kleinfeld1975,cohen1999}.",
    "A personal default anchors the split, at the cost of a small, predictable bias. In everyday terms: be a warm bad cop or a firm good cop, not a pure one. This is consistent with the evidence that warmth combined with demand works better than either alone, which in those studies one adult supplies \\citep{baumrind1966,kleinfeld1975,cohen1999}. The mathematics is familiar in control engineering: when several integral controllers act on one shared error, only their sum is controlled, the split between them drifts under noise, and engineers anchor it with droop or leaky integration at the price of a steady-state error \\citep{simpsonporco2013,weitenberg2019,tegling2019}. The interpersonal reading is ours. With bounded stances the split cannot grow without limit; it wanders across the feasible range instead, so that many runs end with the two caregivers near opposite extremes.")
rep("without anchoring the split's variance grew linearly ($35.1$ at $t=2{,}000$ against $32.4$ predicted, within sampling error), while the unmet need stayed small ($0.019$); with $\\lambda=0.02$ the split's variance settled at $0.42$ against $0.41$ predicted.",
    "without anchoring the split's variance grew linearly (\\IVarSplit{} at $t=2{,}000$ against \\IVarTh{} predicted), while the unmet need stayed small (\\IGap); with $\\lambda=0.02$ the split's variance fluctuated between \\IAncLo{} and \\IAncHi{} for $t\\ge500$, against \\IAncTh{} predicted.")
rep("Several results survive beyond the quadratic, additive setting. Proposition~\\ref{prop:residual} holds for any loss that is strictly convex in the gap and smallest when the gap is zero. So does the qualitative content",
    "Several results survive beyond the quadratic, additive setting. The unconstrained part of Proposition~\\ref{prop:residual} ($x^\\ast=r_t$) holds for any loss that is strictly convex in the gap and smallest when the gap is zero; with constraints, the minimiser is the projection in the geometry of that loss rather than the Euclidean one. The qualitative content")
rep("of Proposition~\\ref{prop:value}: for such a loss,", "of Proposition~\\ref{prop:value} also survives: for such a loss,")

# ---------------------------------------------------------------- results II (rewritten)
rep_between("\\section{Results II: an agent-based family scenario}\\label{sec:results2}",
            "% =====================================================================\n\\section{Discussion}",
            Path('/Users/rudraksha.samdhani/middle-cop-paper/pipeline/stage2_5/results2_v2.tex').read_text())

# ---------------------------------------------------------------- discussion
rep("First, the middle cop is a \\emph{second-best} role. It is the best response to co-actors who are fixed or one-sided, not a substitute for every caregiver being balanced. The family literature and our simulation agree on this.",
    "First, the middle cop is a \\emph{second-best} role. It is the best response to co-actors who are fixed or one-sided, not a substitute for every caregiver being balanced. The family literature and the trust condition of our simulation agree on this.")
rep("because the child's needs still look met.\n",
    "because the child's needs still look met. A fourth limit comes from the simulation: where the target's trust in the middle cop is fragile, the cost of changing stance can exceed the value of adapting, and a consistent, mostly firm stance does better than the rule.\n")
rep("The tactic serves the person who uses it, and it can produce false confessions \\citep{kassin2004,kassin2010}.",
    "The tactic serves the person who uses it, and interrogation tactics with its structure are implicated in false confessions \\citep{kassin2004,kassin2010}.")
competing = r"""
\subsection{Competing explanations}

Three alternative readings of the evidence deserve a place next to ours. First, consistency may be valuable in itself, not only as a means to trust. People differ in how much they want others to be consistent \citep{cialdini1995}, and a predictable caregiver may matter to a child for reasons that the loss function here does not represent. On this reading, the fixed role's success in the trust condition is not a boundary condition of the middle cop but evidence for a rival principle. Second, the model is paternalistic: it assumes that someone other than the target knows what the target needs. Targets have their own views and agency, and a middle cop who misjudges what is ``missing'' may override them; the noise term of Proposition~\ref{prop:noise} captures misjudgement but not disagreement. Third, co-actors may respond strategically to the middle cop, for example by becoming softer because someone else is firm \citep{hernandezleal2017}. That response could undo the middle cop's contribution or produce the polarisation of Proposition~\ref{prop:polar} by a different route. Distinguishing these readings from ours is a task for the empirical studies proposed below.

"""
rep("\\subsection{Testable predictions and a proposed study}\\label{sec:predictions}",
    competing + "\\subsection{Testable predictions and a proposed study}\\label{sec:predictions}")

# ---------------------------------------------------------------- limitations
rep("We found no study of people deliberately choosing a stance to complement a co-actor.",
    "We found no study of people deliberately choosing a stance to complement a co-actor for the target's benefit.")
rep("Proposition~\\ref{prop:band} gives a necessary condition for switching, not the optimal policy.",
    "Proposition~\\ref{prop:band} gives necessary conditions for switching, not the optimal policy. The agent-based model tests only some propositions (the role of the co-actor's mean stance, variability without fit, and the band of inaction); crowding, polarisation and the noise-gain formula are tested only in the analytic experiments. The wise rule's parameters were set a priori, not derived, and it was revised once during development, after an earlier version performed poorly; its parameters were not tuned further.")
rep("Several are known results translated into this setting, and we have tried to credit them; the claim to novelty rests on the integration, the relational decomposition and Propositions~\\ref{prop:learn}, \\ref{prop:crowd} and~\\ref{prop:polar}, and we cannot rule out that equivalent results exist in literatures we did not search.",
    "Most are known results translated into this setting, and we have tried to credit them; the claim to novelty rests on the integration, the relational decomposition, the crowd threshold of Proposition~\\ref{prop:crowd} and the interpersonal readings of Propositions~\\ref{prop:learn} and~\\ref{prop:polar}, and we cannot rule out that equivalent results exist in literatures we did not search.")

# ---------------------------------------------------------------- conclusion
rep_between("The good cop asks how to be kind; the bad cop asks how to be firm.", "% =====================================================================\n\\section*{Declarations}", r"""The good cop asks how to be kind; the bad cop asks how to be firm. The middle cop asks the question that comes first: what is missing here, and how sure am I? We have shown that this question has precise answers in a simple model. With perfect observation, being a middle cop is worth exactly the variance of what others leave uncovered; with noise, it should be done in proportion to how well one can read the situation; it requires reading before acting to capture its full value; it should be done by one person or by several in coordination; and those who do it should keep a personal default so that mutual compensation does not drive them to extremes. The same analysis shows where the idea stops working: when switching is random rather than diagnosed, when every caregiver could simply be balanced, and when the relationship cannot absorb a change of stance. Will the real cop please stand up? On this account, the real cop is not one of the two roles but the judgement that chooses between them, including the judgement that, in a fragile relationship, it is better to choose one role and hold it.

""")

# ---------------------------------------------------------------- appendix A
rep("$J$ is a convex quadratic in $K$ with gradient $-2(I-K)\\Sigma_r+2KT$; setting it to zero gives $K^\\ast=\\Sigma_r(\\Sigma_r+T)^{-1}$.",
    "$J$ is a convex quadratic in $K$ with gradient $-2(I-K)\\Sigma_r+2KT$; setting it to zero gives $K(\\Sigma_r+T)=\\Sigma_r$, so $K^\\ast=\\Sigma_r(\\Sigma_r+T)^{-1}$ when $\\Sigma_r+T$ is invertible.")
rep("(d) In steady state $\\Var e=(1-\\kappa)^2\\Var e+q$,",
    "(d) For $0<\\kappa<2$ and $Q=qI$, in steady state $\\Var e=(1-\\kappa)^2\\Var e+q$,")
rep("\\paragraph{Proposition~\\ref{prop:crowd}.} The total supplied is",
    "\\paragraph{Proposition~\\ref{prop:crowd}.} With $\\E r=0$ and $\\Var r=\\sigma^2$, the loss with no middle cop is $\\sigma^2$, and the total supplied is")
rep("For a scalar Gaussian with variance $\\sigma^2$, the optimal two-level quantiser is symmetric with threshold zero \\citep{max1960};",
    "For a scalar Gaussian with variance $\\sigma^2$ (take $m=0$ without loss of generality), a two-level quantiser with threshold $c\\sigma$ and conditional-mean levels has distortion $\\sigma^2[1-g(c)]$ with $g(c)=\\phi(c)^2/\\{\\Phi(c)[1-\\Phi(c)]\\}$, where $\\phi$ and $\\Phi$ are the standard normal density and distribution function. $g$ is maximised at $c=0$, where $g(0)=2/\\pi$; we verified this numerically on a grid of step $10^{-4}$ over $[-4,4]$, and it agrees with the tabulated optimum \\citep{max1960}. So the optimal two-level quantiser is symmetric with threshold zero;")
rep_between("\\paragraph{Proposition~\\ref{prop:band}.}", "\\paragraph{Proposition~\\ref{prop:learn}.}", r"""\paragraph{Proposition~\ref{prop:band}.} (a) Let $h_t$ be the agent's information when it chooses $x_t$ (including $r_t$), and let $V(x,h_t)$ be the optimal expected discounted cost from period $t$ on when the previous stance was $x$. Define $Q(y,h_t)=\E[(r_t-y)^2\mid h_t]+\beta\,\E[V(y,h_{t+1})\mid h_t]$, so that $V(x,h_t)=\min\{Q(x,h_t),\,Q(-x,h_t)+c\}$. From either stance the agent can switch at cost $c$ and then follow the other stance's optimal continuation, so $|V(+a,h)-V(-a,h)|\le c$ for every $h$. Hence
$Q(-a,h_t)-Q(+a,h_t)=4ar_t+\beta\,\E[V(-a,h_{t+1})-V(+a,h_{t+1})\mid h_t]\le4ar_t+\beta c$.
Switching from $-a$ to $+a$ is optimal only if $Q(-a,h_t)>Q(+a,h_t)+c$, which therefore requires $4ar_t>c(1-\beta)$. The case of switching from $+a$ to $-a$ is symmetric. (b) With $r_{t+1}=\rho r_t+\eta_{t+1}$ and mean-zero innovations, $\E[r_{t+s}\mid r_t=r]=\rho^sr$. In any period $(r+a)^2-(r-a)^2=4ar$, so holding $+a$ rather than $-a$ in period $t+s$ reduces expected loss by $4a\rho^sr$. Over a fixed holding horizon $h$ the total reduction is $4ar(1-\rho^h)/(1-\rho)\le4a|r|/(1-\rho)$. A switch costs $c$, so it cannot pay relative to not switching unless $4a|r|/(1-\rho)>c$. \qed

""")
rep("For a stationary Gaussian AR(1) process with variance $\\sigma^2$, $\\Var(r_t\\mid r_{<t})=\\Var(\\eta_t)=(1-\\rho^2)\\sigma^2$.",
    "For a stationary Gaussian AR(1) process with variance $\\sigma^2$ and innovations independent of the past, $\\E[r_t\\mid r_{<t}]=\\rho r_{t-1}$ and $\\Var(r_t\\mid r_{<t})=\\Var(\\eta_t)=(1-\\rho^2)\\sigma^2$.")

# ---------------------------------------------------------------- appendix B (rewritten)
rep_between("\\section{ODD description of the agent-based model}\\label{app:odd}", "\\input{references.tex}",
            Path('/Users/rudraksha.samdhani/middle-cop-paper/pipeline/stage2_5/odd_v2.tex').read_text())

P.write_text(s)
print('ok')
