# ODD description of the middle-cop agent-based model

Overview, Design concepts and Details protocol (Grimm et al. 2006, 2010, 2020). Mathematics is written in LaTeX notation. Taken from Appendix B of the paper.
## 1. Purpose and patterns

To test whether a middle-cop rule does better than fixed stances for a developing target, under which trust and growth assumptions, and what happens with several adaptive caregivers. Patterns used for evaluation: the best fixed role depends on the co-actor (Proposition 3 of the paper); variability without fit helps less than fit (Cheng et al. 2014); and, as an independent pattern not used in construction, a second adult's support matters most when the first adult's support is low (Martin et al. 2010).


## 2. Entities, state variables and scales

Single-helper scenario: the target (stress $z\in[0,2]$, competence $q\in[0,1]$, trust in the friend $\in[0,1]$), the elder (stance), the friend (stance in $[0,1.5]\times[c_{\min},1.5]$ with $c_{\min}=0$, or $-0.4$ in the signed variant; running estimates of the residual's mean and variance), and a friend--elder strain variable in the signed variant. Multi-agent scenario: the target, a parent and an elder sibling (stances in $[0,1.2]^2$, default styles) and the friend. One period is an interaction episode; runs last 600 periods (3{,}000 for drift).


## 3. Process overview and scheduling

Each period: (1) need $s^\ast=0.4+z$, $c^\ast=0.3+0.9q$; (2) the elder's stance: base $+N(0,0.1^2)$ per axis, or the stern stance $(0.2,0.9)+N(0,0.1^2)$ with probability $p_{\text{stern}}$ (0.15 for moody, 0 for steady elders; lopsided base $(0.9,0.1)$, balanced base $(0.55,0.55)$); (3) the friend reads the residual (need minus the elder's effective stance) plus $N(0,0.15^2)$ noise and any bias, and chooses its stance; (4) totals: support $S=s_e+w\,s_f$ (weight $w=1$, or 0.6 in a variant); with target voice $v$, effective support $S+v\max(s^\ast-S,0)$; challenge $C=c_e(1-\text{strain})+\text{trust}\cdot c_f$ (trust $\equiv1$ without trust dynamics); (5) growth: $\Delta q=0.02\,e^{-(C-c^\ast)^2/0.08}(1-q)\,f_sf_z-0.004q$, with $f_s=\min(S/s^\ast,1)\,e^{-0.5\max(S-s^\ast,0)}$ and $f_z=1/(1+z)$ in the main growth model, and $f_s=f_z=1$ in the challenge-only model; (6) stress: $z\leftarrow0.85z+0.15[\max(s^\ast-S,0)+\max(C-c^\ast,0)]+0.3\cdot\mathbf 1\{\text{setback}\}$ (probability 0.05) $+0.1\max(-c_f,0)$ in the signed variant, clipped to $[0,2]$; (7) trust: $\Delta\text{trust}=\eta_w s_f(1-\text{trust})+\eta_r\,\text{resp}\,(1-\text{trust})-\eta_c\,\text{cold}\,\text{trust}-p\,\text{pen}\,\text{trust}-\delta(\text{trust}-0.5)$, where resp is the fraction of the day's unmet need removed by the friend, cold $=\max(s^\ast-S,0)\,e^{-s_f/0.1}$, pen the $L_1$ size of the stance change (or its variant forms), and $(\eta_w,\eta_r,\eta_c,p,\delta)$ are $(0.03,0,0,0.05,0)$ for one-sided and $(0.03,0.03,0.03,0.05,0)$ for responsive trust; (8) strain (signed variant): $\leftarrow0.9\,\text{strain}+0.1\max(-c_f,0)$. Multi-agent scenario: the same need, growth and stress, with caregivers updating $x\leftarrow\text{clip}(x+k(e+\varepsilon)-\lambda(x-a))$ and the friend updating incrementally with responsive trust.


## 4. Design concepts

*Basic principles:* the residual rule and the propositions of the "Analytic results" section of the paper. *Emergence:* competence, stress and trust trajectories; oscillation and role drift in the multi-agent scenario. *Adaptation:* the friend's rule (Definition 1 of the paper); caregivers' incremental correction. *Objectives:* none are optimised by agents; policies are tuned by the modeller on the primary outcome. *Learning:* running estimates of the residual's mean and variance. *Prediction:* none. *Sensing:* noisy readings of the residual. *Interaction:* through the target's need. *Stochasticity:* elder moods and noise, reading noise, setbacks; common random numbers across policies. *Collectives:* none. *Observation:* competence over the run (primary), stress, unmet-need loss, trust, switching rate, oscillation of the unmet challenge, caregivers' shares of each axis.


## 5. Initialisation

$z=0.5$, $q=0.2$, trust $0.5$; fixed policies start at their stance, rules at $(0.4,0.4)$ with mean estimate $(0,0.5)$ and variance estimate $0.1$; caregivers start at their defaults; the friend in the multi-agent scenario starts at $(0.3,0.3)$.


## 6. Input data

None. *Contingent trust:* responsiveness credit $=\text{clip}\big(\langle x_t-x_{t-1},\,r_t-r_{t-1}\rangle/(\lVert r_t-r_{t-1}\rVert^2+0.01),0,1\big)$, where $r$ is the true residual. *Composite outcome:* competence over the run minus half of mean stress. *Fine grid:* $61\times61$ fixed stances (step 0.025), 20 tuning replications. *Crowd test:* zero to four helpers; helpers share a running estimate of the residual's mean and variance; no trust dynamics; 200 replications of 600 periods; reading noise 0.15 and 0.4; common random numbers within each helper count.


## 7. Submodels and experiments

Fixed and rule families and tuning as in the "Agent-based model" section of the paper. Maps: both families re-tuned in each cell with reduced grids ($9\times9$ fixed, 96 rule configurations), 12 tuning and 100 evaluation replications. Global sensitivity: 300 Latin-hypercube draws per trust form over $p\in[0,0.2]$, $\eta_r,\eta_w,\eta_c\in[0,0.06]$, reading noise $[0.02,0.6]$, $p_{\text{stern}}\in[0,0.3]$, stress effect $[0,2]$, growth width $[0.04,0.16]$, initial trust $[0.2,1]$, elder support $[0.6,1]$, over-support cost $[0,2]$; both families re-tuned in every draw with reduced grids (12 replications) and evaluated on 60 fresh replications; standardised rank-regression coefficients. Multi-agent crowding: 200 replications of 600 periods per cell; drift: 400 replications of 3{,}000 periods. Analytic experiments: as described in Table 5 of the paper and archived with the code, each with its own seed.
