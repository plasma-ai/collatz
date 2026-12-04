---
name: research/spine_potential/ge_bin_source_forms/selection
title: "Selection tests and the remaining integer lift"
desc: "Exact finite witnesses, sign and cofactor repairs, and the specific inputs still missing from a universal source-form supplier."
tags: []
sources: []
created: 2026-10-28T16:55:00Z
updated: 2026-10-28T20:17:56Z
---

# Selection tests and the remaining integer lift

All experiments here are finite tests of author-recorded constructions.
The [[research/spine_potential/ge_bin_source_forms/evidence/_index|executable evidence]]
retains literal words, complete positive sources and integer coefficient
vectors. Lattice reduction was a candidate generator. No returned basis
is a certificate of the global optimum, and no finite population of
varying sources is a single infinite survivor. The
[[research/spine_potential/ge_bin_source_forms/sign_selection|positive-tail selection account]]
develops the sign route beyond these quotient and cofactor tests.

## What the quotient changes

The polynomial forms satisfy the exact identity and certificates in
[[theory/spine_potential/L10493_ge_finite_nonvanishing/_index|L10493]]. Under integral onto-ness,
[[theory/spine_potential/L10494_ge_residual_quotient/_index|L10494]] identifies their image with
$$\Lambda=\{(a,b)\in\mathbb Z^2: ay_0+115b\equiv0\pmod{128^{d+s}}\}.$$
The zero-form line is $(a,b)=(115k,-y_0k)$. Requiring $P(1)$ nonzero
modulo 115 excludes it and also excludes zero rational evaluation.
However, a point of this quotient still needs an integral lift with
affordable coefficients. Onto-ness, rank two and escape indices 128
or 115 are not price estimates for that lift.

For $d=126,s=63$, the onto examples have residual-kernel rank 64 and
zero-image rank 62. The algebra explains why large evaluation weights
can yield many exact-zero rows. Divisibility by $128X-243$ alone
does not imply zero state evaluation: for $P=(128X-243)Q$ one has
$Y_n(P)=115Q(S)\epsilon_n$. The
[[theory/spine_potential/L10500_ge_terminal_shadow_rank/_index|rational-rank construction]]
even gives fitted root-ideal forms with nonzero state value. Rows on
the zero-image subspace must be distinguished from these forms;
neither type has a free coefficient-price bound.

The quotient identity is checked on all 512 length-nine words at
$d=5,s=3$: 376 have integral onto-ness and 486 permit a next-residual
escape. These counts test the algebra only. The constant and
alternating controls retain their degenerate ranks.

## Retained form witnesses

The initial rigid search includes a norm-122 row of effective degree
107, fitting 63 residuals, with threshold about 341.72 bits. It
exceeds a tentative 280-bit numerical estimate, so that estimate is
not an upper bound. The source has about 3590.80 bits; its full
height is never discarded. The fixed-norm theorem [[theory/spine_potential/L10496_ge_fixed_norm_separation/_index|L10496]]
is a different, almost-sure statement and gives no useful bound for
this source.

Growing-norm rows with the finite next-residual certificate include:

| Degree allowance | Effective degree | Norm | Fit length | Next residual | Threshold bits |
| --- | --- | --- | --- | --- | --- |
| 192 | 180 | 1963 | 96 | 171 | 684.47 |
| 256 | 249 | 4702 | 128 | -96 | 907.61 |
| 384 | 354 | 21325 | 192 | 264 | 1353.60 |
| 512 | 506 | 77657 | 256 | -2404 | 1803.54 |

These thresholds conservatively use the full coefficient norm and
$128^s$, even though the certificates permit sharper constants.
The same source has about 10757.34 bits. The final row has the exact
valuation $v_2(Y_0)=1794$; it is nonzero and does not contradict its
source. Stronger real pricing at allowance 126 yields a threshold
about 1149.63 bits at a coefficient norm of about 327 bits, on a
source of about 3585.20 bits. No small-norm cap was silently retained.

Coset-filtered examples on one 512-digit source of about 3590.58 bits
give unmultiplied thresholds about 454.16, 568.73, 887.13 and 1143.27
bits as the evaluation weight increases. There is a limitation on
interpreting that test: a nonzero evaluation satisfies
$|P(p/q)|\ge q^{-d}$. Hence any coset threshold is strictly less than
$$m q^{d+s}\rho^{-n}.$$
At $d=126,s=63,n=0,m=1$ this ceiling is 1323 bits, below the source
before any optimization. Such a fixture does not test the long-prefix,
fixed-small-source regime that an infinite survivor would eventually
provide.

For a closer horizon test, keep the source
$44845516219039159071969236150648831$ and its literal 18-digit prefix
111100000010110001 unchanged. With $d+s=17$, the best retained row
has $d=14,s=3$, $E=36196$, $m=20$, and
$$P(243/128)=\frac{3705}{316912650057057350374175801344},
\qquad Y_0=524288000.$$
Its mixed-congruence threshold is about 111.465425 bits, below the
finite source constant $C_{18}=\rho^{-18}y_{18}$ at 115.110519 bits.
The gap is about 3.645094 bits. This is a useful input for source-aware
quotient/lift optimization, not an optimality or stopping certificate.

## Repairs and their first tests

**Exact tiny evaluation.** [[theory/spine_potential/L10495_ge_unit_evaluation_cost/_index|L10495]] constructs
$q^dV_d(\rho)=1$ with linear initial coefficient cost. Its digit
residuals do not vanish for free. Correction feasibility fails on the
positive 11 cylinder at $d=s=1$. On the fixed 18-digit fixture where
the Hankel map is onto, every correction at $d=13,s=4$ already costs
more than two million in coefficient norm; the proposed initial
linear scale is 2193. The lower bound, not the large coefficients of
one Hermite right inverse, is the obstruction to that proposal.

**Positive quotient.** For $a>0$ and an integral polynomial $Q$ with
nonnegative coefficients,
$$P=a+(qX-p)Q,\quad P(\rho)=a,\quad
Y_n(P)=a y_n+R Q(S)\epsilon_n>0.$$
If the coefficient masses of $P$ are $H_+,H_-$, then
$H_--H_+=R\|Q\|_1-a$, since $P(1)=a-R\|Q\|_1$.
This sign is exact, but does not remove that mass from the price.
For $P_m=1+X^m(qX-p)$, its residual is
$\epsilon_j+q\epsilon_{j+m+1}-p\epsilon_{j+m}$.
The four choices of the last two digits give
$\epsilon_j$, $\epsilon_j+128$, $\epsilon_j-243$, or $\epsilon_j-115$.
It vanishes exactly when all three digits are zero. Thus shifting the
root block to high degree supplies no longer fit without a long zero
run at the original position. The exact sign identity passes both
constant controls and the retained positive finite tests. A general
nonnegative solution of the forced carry equations with a paid mass
remains open.

**Affine cofactors.** [[theory/spine_potential/L10499_ge_affine_cofactor_certificate/_index|L10499]] supplies an exact
escape if the augmented minor is nonzero modulo 115. The retained
tests at $s=4,8,16,32,64,96$ include a zero determinant at $s=8$;
the other five have the required residue. Their unmultiplied
thresholds are about 23.66, 88.12, 167.88, 294.71 and 412.19 bits
on the same unchanged 256-digit source. The general Hadamard bound
has a source ceiling tending to zero as $s$ grows. This does not
rule out much smaller actual source-conditioned cofactors.

**Uniform nonlinear product.** [[theory/spine_potential/L10498_ge_periodic_product_content/_index|L10498]] retains the
correlation between periodic roots. It gives $7(2^k-1)$ guaranteed
binary bits plus an actual displacement valuation, rather than
$7k2^k$ independent bits. Its uniform real bound is too large even
before paying the source. This rejects that product estimate, not
all nonlinear content constructions.

## Two further inputs that are still missing

For $k$ past digits and $m$ future digits at position $n$, the state
obeys
$$y_n\equiv Rq^{-k}A_{\rm past}\pmod{p^k},\qquad
y_n\equiv-Rp^{-m}A_{\rm future}\pmod{q^m}.$$
Turning either residue into the state requires its integer lift or
the corresponding bounds $0\le y_n<p^k$ and $0\le y_n<q^m$.
For a fixed positive source at large $n$ one may choose
$k>\log_p(C\rho^n)$ and $m>\log_q(C\rho^n)$, retaining the source
offsets. No quantitative structure theorem for this low-lift
conversion is proved here. Dropping the lift is false: the words
00 and 01 have least positive coset-106 sources 311296 and 1827456;
after their common digit 0 their states are 590976 and 3469311,
both 0 modulo 243, but their next digits differ. Their lifts are
2432 and 14277. Uniform word counts test neither height condition.

For the series $F(z)=\sum\epsilon_jz^j$, even a one-root geometric
auxiliary kernel gives
$$\sum_j\epsilon_j\sigma^j(1-\sigma^j)=F(\sigma)-F(\sigma^2).$$
The source fixes the binary-adic value of $F(\sigma)$, not that of
$F(\sigma^2)$. Zudilin's 2005 finite identities (3)--(10) in the
[[../library/zudilin_2005_tschakaloff_irrationality/_index|Tschakaloff paper]]
have a different reindexing closure. No such closure for these
arbitrary literal digits is derived or assumed. A multivalue repair
would have to supply the new relations and their denominators;
ordinary shifts instead return to the residual-kernel problem above.

## Exact remaining gap

The dictionary, finite identities, nonvanishing consumers, quotient,
unit-evaluation construction and the conditional cofactor construction
are proved at author standing. Uniform unit correction is false on
the explicit finite source. Free cheap correction and free high-degree
sign fitting fail their displayed tests. A general small-minor or
height-controlled integral-lift supplier is **open**, not refuted.
The formal real-word and almost-sure arguments do not determine the
digits of a fixed positive ordinary integer. GE_bin remains open.
