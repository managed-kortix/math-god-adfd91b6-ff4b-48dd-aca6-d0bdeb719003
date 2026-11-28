# Cycle 49: sharp tail-norm retention obstruction

Status: elementary abstract Hilbert-space audit only. No arithmetic bound,
novelty claim, moving projection theorem, budget closure, or RH result.
Continues Cycle 48 with its physical definitions unchanged.

Let B be nonzero, c=B+H, p=||B||^2, x=<B,H>/p,
s=||H||^2/p, and d=||c||^2/p. Then x^2<=s and
d=1+2x+s. The canonical prefix projection satisfies

    Q_cp/p = (1+x)^2.

A relative norm constraint ||H||<=K||B|| alone therefore gives precisely
Q_cp/p >= max(1-K,0)^2. This is sharp by collinear vectors.
It does not suffice when K>=1.

With d prescribed, feasibility in a real Hilbert space of dimension at least
two is exactly

    max(-1-sqrt(d),(d-1-K^2)/2) <= x <= -1+sqrt(d).

Indeed s=d-1-2x, and the constraints are x^2<=s<=K^2.
The interval is nonempty precisely when
max(1-K,0)^2<=d<=(1+K)^2. Minimizing (1+x)^2 over it gives

    inf Q_cp/p = [max(d+1-K^2,0)/2]^2.

All points are realizable: take B=e1 and
H=x e1+sqrt(s-x^2)e2, then rescale. Thus zero retention at
positive total energy is possible exactly when 0<d<=K^2-1.

For an entirely rational example, B=e1 and H=-e1+e2 give
||H||^2=2p, ||c||^2=p, Q_cp=0. Rescaling both vectors by
(log a)^(-3/2) preserves all ratios and gives target-scale total energy
without any prefix retention. This is not a physical Mobius counterexample.
At the boundary K=1, however, d>=delta>0 implies sharply
Q_cp>=delta^2 p/4 (for feasible delta<=4).

Independent hostile auditor derived these formulas from Cycle 48; the owning
core independently checked the feasible interval, minimization, and rational
example. Reproduction: python3 millennium-prize/riemann-hypothesis/verify_cycle49_retention.py.

Next arithmetic task: estimate the actual signed <B,H>, or an actual tail
norm with a strictly subunit constant. A generic O(||B||) tail bound is not
enough. Even a physical total-energy lower bound need not certify the stronger
prefix target when K>1, although it could already resolve the physical
checkpoint. Do not replace either missing arithmetic estimate by this audit.
