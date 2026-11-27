---
name: theory/g2_divergence/L11329_initial_joint_envelope/_refutation
desc: "Exact source-31 initial rows and complete 122-price box exclusion at a later full-pd cut of the same depth."
tags: []
sources: []
created: 2026-10-29T04:22:11Z
updated: 2026-10-29T04:22:11Z
---

# theory/g2_divergence/L11329_initial_joint_envelope/_refutation

We refute [[theory/g2_divergence/L11329_initial_joint_envelope/_index|the initial-budget continuation statement]].
Let $d(x)=v_2(x+1)$ and
$D(x)=\sup_{h\geq0}(3d(T^h(x))-2h)$. A cut is full pd when
$D(X_t)=3d(X_t)$. For a convergent orbit the evidence computes the full
future, then propagates $D(X_t)=\max(3d(X_t),D(X_{t+1})-2)$ backward
from $D(1)=3$. It does not replace the full depth by a finite prefix maximum.

For $n=31$ the bank entrance is at time 5. The first full-pd endpoint bank
with two independent rays is at $t_0=8$. The entire source floor holds until
the first value below 31 at time 56. The initial minimizing rays are:

| Endpoint pair | Donor offsets | Conductor | Original ray | Local row at 8 | Quality |
| --- | --- | --- | --- | --- | --- |
| 6, 8 | 5, 5 | 1 | $(81,49)$ | $(1,-1)$ | $256/65$ |
| 6, 8 | 6, 5 | 1 | $(1,1)$ | $(8,1)$ | $16$ |

Thus $R_0=65/512$. Complete enumeration of the declared initial literal bank
checks minimality, not merely the availability of these two rows.

At $u=12$ the original is $X_{12}=155$. Both cuts 8 and 12 have
$d=2$ and full $D=6$, and every intervening original value is at least 31.
The affine prefix at 12 has $s_{12}=9$, $C_{12}=24707$.

By [[theory/g2_divergence/L11328_literal_joint_potential/_index|the joint-product price bound]], any pair with $R\leq R_0$ would have

$$P_i\leq\left\lfloor31^2\frac{65}{512}\right\rfloor=122.$$

Enumerate every primitive local pair $(a,b)$ with
$1\leq a\leq122$ and $-122\leq b\leq122$. Pull it back by taking
the complete gcd of $(a3^9,a24707+b2^{12})$. Remove source-zero evaluations
before taking their binary orders. There are 18223 nonzero primitive rows
in this box. Distinct local primitive directions give distinct original
directions because the affine change of coordinates is invertible.

The two least exact values of $P/Q$ are attained at:

| Local row at 12 | Primitive original ray | $Q$ | $P/Q$ |
| --- | --- | --- | --- |
| $(5,-7)$ | $(32805,31621)$ | $524288/32213$ | $225491/524288$ |
| $(1,-11)$ | $(2187,-2261)$ | $2048/139$ | $1529/2048$ |

Their product is

$$\frac{344775739}{1073741824}>\frac{65}{512}.$$

Hence the proposed budget is impossible for every pair in the finite box.
The price bound excludes every row outside the box. This excludes even
arbitrary future endpoint banks at the one common cut 12. It does not claim
that the displayed box minimum is the global optimum at unrestricted price.

The integer arithmetic and coverage are replayed by `potential_initial.py`
and `potential_envelope.py` under the shared evidence entry point. The
counterexample invalidates the indicated local full-pd and whole-floor rule.
It does not refute a hypothesis additionally requiring a divergent orbit,
nor a larger source-dependent or cofinal envelope.
