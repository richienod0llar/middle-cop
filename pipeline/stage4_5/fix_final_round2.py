"""Stage 4.5 round-2 fixes (B1-B11 and advisories)."""
import sys
from pathlib import Path

P = Path('/Users/rudraksha.samdhani/middle-cop-paper/paper/main.tex')
s = P.read_text()


def rep(old, new):
    global s
    n = s.count(old)
    if n != 1:
        sys.exit(f'expected 1, found {n}: {old[:110]!r}')
    s = s.replace(old, new)


# B1
rep(r"helpers acting as if alone made things worse with every helper added: competence was",
    r"helpers acting as if alone made things worse with every helper added beyond the first: competence was")
# B2
rep(r"the agent-based test in Section~\ref{sec:results2} shows as-if-alone helpers doing worse with each one added.",
    r"the agent-based test in Section~\ref{sec:results2} shows as-if-alone helpers doing worse with each one added beyond the first, and beating no helper only up to two.")
# B3 (+ advisory: drop unarchived seed clause)
rep(r"(with \GRN{} draws these shares are precise to about $\pm3$ percentage points; earlier runs with 100 draws varied by more across seeds)",
    r"(with \GRN{} draws, the 95\% margin of each share is about $\pm6$ percentage points)")
# B4
rep(r"a third set of runs places one to four helpers next to a moody elder and a steady parent;",
    r"a third set of runs places zero to four helpers next to a moody elder and a steady parent;")
# B5
rep(r"All crowding cells use the same random numbers.",
    r"Cells with the same number of adaptive agents use the same random numbers.")
# B6: proof of Prop 6(c)
rep(r"Repeated best responses follow $k\mapsto[\sigma^2-(n-1)k\sigma^2]/(\sigma^2+\tau^2)$, a linear map with slope $-(n-1)\sigma^2/(\sigma^2+\tau^2)$, which converges iff its absolute value is below one, that is iff $n<2+\tau^2/\sigma^2$.",
    r"From any starting gains, simultaneous replies follow $k\mapsto a[\mathbf 1-(\mathbf 1\mathbf 1^\top-I)k]$ with $a=\sigma^2/(\sigma^2+\tau^2)$; the iteration matrix $-a(\mathbf 1\mathbf 1^\top-I)$ has eigenvalues $-(n-1)a$ and $a$, so the iteration converges iff $(n-1)a<1$, that is iff $n<2+\tau^2/\sigma^2$. Each helper's loss is the target's loss, a strictly convex quadratic in $(k_1,\dots,k_n)$ with Hessian $2(\sigma^2\mathbf 1\mathbf 1^\top+\tau^2I)$, so replies taken one helper at a time are exact coordinate descent and converge to $k_c$ for every $n$.")
# B7: Prop 4 bias, statement and proof
rep(r"A bias adds $\lVert K\beta\rVert^2$ to the loss of any linear rule, so it lowers the optimal gain;",
    r"A bias that the helper does not correct adds $\lVert K\beta\rVert^2$ to the loss of any linear rule, and the optimal gain becomes $\Sigma_r(\Sigma_r+T+\beta\beta^\top)^{-1}$, which in one dimension is lower;")
rep(r"With a bias, the extra term $\lVert K\beta\rVert^2$ is increasing in the gain.",
    r"With a bias the loss is $\tr[(I-K)\Sigma_r(I-K)^\top]+\tr[K(T+\beta\beta^\top)K^\top]$, minimised at $\Sigma_r(\Sigma_r+T+\beta\beta^\top)^{-1}$.")
# advisory: exact independence condition
rep(r"if the helper must estimate $m$ with an unbiased estimate $\hat m$ independent of the current reading and uses",
    r"if the helper must estimate $m$ with an unbiased estimate $\hat m$ independent of the current residual and misreading and uses")
rep(r"If $m$ is replaced by an unbiased estimate $\hat m$ independent of the current reading,",
    r"If $m$ is replaced by an unbiased estimate $\hat m$ independent of the current residual and misreading,")
# B8: Noggle placement
rep(r"A staged parental good-cop/bad-cop routine fails the first two even when it serves the child, so it remains manipulation \citep{noggle1996}.",
    r"A staged parental good-cop/bad-cop routine fails the first two even when it serves the child, so on these premises it remains manipulation.")
rep(r"on Noggle's account the staged routine fails because the feelings it induces do not fit the situation, whether or not it is later explained.",
    r"on Noggle's account \citep{noggle1996} the staged routine is manipulative because the feelings it induces do not fit the situation, whether or not it is later explained.")
# B9: Väyrynen
rep(r"We treat the residual rule as a \emph{hedged} principle, which holds unless defeating conditions obtain \citep{vayrynen2006}; the trust result in Section~\ref{sec:results2} is itself a case in which the default is defeated.",
    r"We treat the residual rule as a \emph{hedged} principle, which holds where the conditions that make a residual a reason obtain \citep{vayrynen2006}; the trust result in Section~\ref{sec:results2} is itself a case in which they do not.")
# B10: Halgunseth
rep(r"predicts early adolescent problem behaviour, partly through delinquency-oriented attitudes \citep{halgunseth2013},",
    r"predicts early adolescent problem behaviour indirectly, through delinquency-oriented attitudes \citep{halgunseth2013},")
# B11: Smetana normative claim
rep(r"the right to define need should shift toward the target with age \citep{smetana1994}",
    r"the right to define need should, we think, shift toward the target with age, as adolescents increasingly claim personal jurisdiction \citep{smetana1994}")
# advisories
rep(r"receiving more support than wanted was the greater risk to marital satisfaction, more so than receiving less \citep{brock2009}.",
    r"receiving more support than wanted was a greater risk to marital satisfaction than receiving less \citep{brock2009}.")
rep(r"and replication work here has shown how sensitive models of trust can be to their details \citep{will2008}.",
    r"and replication work in the same journal has shown how sensitive models of trust can be to their details \citep{will2008}.")
rep(r"Natural mentors outside the family benefit adolescents \citep{dubois2005,vandam2018},",
    r"Natural mentors outside the family are associated with better outcomes for adolescents \citep{dubois2005,vandam2018},")

P.write_text(s)
print('ok')
