---
name: theory/g0_cycles/literal_compensation/L10628_changed_count_point_returns/_proof
desc: "Author proof of L10628, including its exact hypotheses, controls and limitations."
tags: []
sources: []
created: 2026-10-29T10:30:40Z
updated: 2026-10-29T10:30:40Z
---

# theory/g0_cycles/literal_compensation/L10628_changed_count_point_returns/_proof

***

## Exact residual criterion

Write the full source and target maps as
$F_b(X)=\lambda X+b\gamma$ and $G_b(Z)=\rho Z+b\delta$,
where the words are nonempty and positive and $\lambda\ne1$.
For $T_b(X)=uX+tb$, put

$$
\alpha=\frac{u(\rho-1)}{\lambda-1}.
$$

If $(\rho-1)t+\delta=\alpha\gamma$, coefficient comparison proves

$$
G_b(T_b(X))-T_b(X)=\alpha(F_b(X)-X).\tag{R}
$$

At an actual source fixed point, this pays the complete target seam.
For multiplier3, integer $b,X$, positive target determinant and
$u,t\in\mathbb Z[1/6]$, the denominator of $T_b(X)$ divides both a
2,3-smooth integer and the target determinant, which is coprime to six.
It is therefore integral. Cyclic carries prove every prefix integral;
positive $T_b(X),b$ prove positivity, and each next positive-exponent
edge proves oddness and the exact valuation.

The identity (R) is weaker than $G_bT_b=T_bF_b$. A nonconstant affine
functional conjugacy would force $\rho=\lambda$, hence equality of
the powers of 3 and 2 in the counts. More generally, a nonconstant
rational conjugacy finite at the source fixed point has a first nonzero
Taylor term of order $r\ge1$. Comparing that term forces
$\rho=\lambda^r$, so target counts are $r$ times source counts. This
does not obstruct the point residual (R).

## Native 125

The full source word at anchor1501, all its phases, and the target word
are retained in `evidence/assets/native.json` under this result's
research owner. The complete census starts this source at899 and gives
original primitive period 74, total118 and maximum 181729. At anchor1501
the first four actual phases are $(1501,1157,899,1411)$, with initial
exponents $(2,2,1)$. Take

$$
T_b(X)=\frac{57X+487b}{1024},\qquad T_{125}(1501)=143.
$$

The target word is

$$
(1,2,1,2,1,1,3,1,2,1,1,2,4,1,2,2,1,1,4).
$$

Its primitive counts are $(19,33)$, minimum 143 and maximum 1261. The
coefficient criterion above holds exactly for the two full words. The
evidence checks both coefficients of (R), every source and target edge,
and both seams. In particular no extra rational source replaces the
original native 125 cycle. Eliminating $b$ through the three adjacent
actual equations gives

$$
143=\frac{-429(1501)+162(1157)+159(899)+326(1411)}{1024}.
$$

All four coefficients are nonzero. Both source and target have unit
rational conductor 125. The period drops from74 to19.

## Native 251

The source through 1445 has primitive counts $(50,80)$ and maximum 319051.
Take

$$
T_b(X)=\frac{9X+41b}{256},\qquad T_{251}(1445)=91.
$$

The exact 40-letter target array and all its phases are in the same
asset. Its primitive counts are $(40,74)$ and maximum 15787. The full
source and target maps satisfy (R); their conductors are both251.
The first four actual source phases give

$$
91=\frac{-33(1445)-14(2293)-11(3565)+26(5473)}{256}.
$$

The target lies partly below forcing but strictly lowers original
period. Thus an obstruction to above-forcing-preserving descent does
not exclude every positive changed-count target.

## Controls and the unproved selection step

The same residual algebra holds for $3x-1$ through 17 to5 using
$T_b(X)=X+12b$, and for negative $3x+1$ through$-17$ to$-5$ using that
same chart. For $5x+1$, $T_b(X)=X-4b$ maps17 to13 and has a complete
residual identity. Both primitive periods are3, but the maximum rises
from43 to83. That control is a valid point certificate and is not a
rank descent. A paid seam alone supplies no rank inequality.

The two useful native target words were chosen from complete native
censuses. Once a conductor-compatible target has been selected, a source
point identity does not explain why such a target can always be selected.
For an ordinary source this would require a nontrivial ordinary target;
the missing choice is precisely the unresolved mathematical input.
These examples neither refute an ordinary-only selector nor construct one.

## Verification record

Author-recorded full argument at tier 0. The fixed certificate checks and
finite enumerations described above are reproduced by
`wiki/research/g0_cycles/higher_support_literal_descent/closed_return_repairs/evidence/main.py`, with explicit failure checks active under
Python optimization. They do not constitute independent review or a proof
of the missing all-source implication.
