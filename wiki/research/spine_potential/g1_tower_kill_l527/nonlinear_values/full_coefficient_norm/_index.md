---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm
title: Full coefficient norms for nonlinear word auxiliaries
desc: |
  Actual numerator costs, graded bank exclusions and exact prefix order support paid covering families; the arbitrary-H1 direction-cost estimate remains open.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T03:31:25Z
---

# Full coefficient norms for nonlinear word auxiliaries

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/evidence/_index|evidence/]]: Portable reconstruction of actual lifts, aligned squares, original-bank comparisons and the critical H1 counterexample.

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/finite_realizers|finite_realizers]]: The free signed envelope bounds positive residues; its converse does not extend automatically to a prescribed growing kernel family.

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/_index|prefix_profiles/]]: Graded covering families, exact uniform prefix order and fully priced nonlinear repairs expose the remaining H1 direction-cost estimate.

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/regime_split|regime_split]]: Finite real normalization yields a regime split; critical and linear-envelope exclusions leave the general arithmetic return estimate open.

***

The target remains [[theory/spine_potential/L527_g1_tower_kill/_index|L527's exclusion of positive integer H1 orbits]].
The construction uses the actual word series and its original bank. The
strict Thue--Morse value is a calibration, with no automatic occurrence in H1.
All results here have author standing. No cofinal supplier is proved.

## Whole-target argument

For a hypothetical H1 orbit keep $N=x_0+1$. With $E_n$ earlier even
steps, $E_{-1}=0$, and $t_n=n+E_n$, define
$f_n=2^{E_n}-2^{E_{n-1}}$. The
[[theory/g1_tower/L3480_nonlinear_orbit_certificate/_index|finite orbit identity]] gives

$$
3^n(N+F_n)=2^{t_n}(x_{t_n}+1),\qquad
F_n=\sum_{j\le n}f_j(2/3)^j,\qquad -f(2/3)=N\text{ in }\mathbb Z_2.
$$

For odd $p\ge3$ and offset $e=\pm1$, the same identity uses
$N=(p-2)x_0+e$, $y_t=(p-2)x_t+e$, and
$p^n(N+eF_n)=2^{t_n}y_{t_n}$, with $\alpha=-e f(2/p)=N$.
The multiplier-five seed-seven bank is $22$, and the minus-17 bank is $16$.

Choose actual integer polynomials $A_1,\ldots,A_D$ of degree at most $L$,
put $B=[\sum A_kf^k]_{0..L}$, and impose every residual coefficient through
$M>L$ equal to zero. Set

$$
C(q,Z)=\sum_{k=1}^D(-e)^kA_k(q)Z^k-B(q),\qquad R(Z)=p^LC(2/p,Z).
$$

Let $g$ be the full coefficient gcd of nonzero $R$, $z=R/g$, and $\kappa$
a certified primitive order at $\alpha$. The
[[theory/g1_tower/L3496_full_coefficient_norm/_index|full coefficient norm theorem]] supplies

$$
W_*(C)=\sum_k D_L(A_k)+D_L(B),\qquad
G_*(C)=\frac{2^\kappa g}{W_*(C)},\qquad G_*\le N^D
$$

whenever $z$ has no positive integer root. Here
$D_L(A)=\sum_i|A_i|2^ip^{L-i}$. All numerators and full content are paid.
A finite prefix may certify additional order, but its precision must include
that assertion; the contact endpoint alone does not certify arbitrary order.

**[GAP]** Supply actual root-free lifts from arbitrary H1 prefixes with
$G_*^{1/D}\to\infty$. This contradicts the same positive integer $N$.
For growing $D$, merely having $G_*\to\infty$ is insufficient.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/_index|graded prefix construction]]
gives a more flexible sufficient supplier. At each fixed trial bound $b$,
price every lift by $U_b=D_L(B)+\sum_kD_L(A_k)b^k$ and certify its order
from its own original prefix. All rows with $2^\kappa g/U_b>1$ force a
compatible bank at most $b$ to be a common integer root. A covering
family without such a root excludes those banks directly, without a
shared degree or a sum-of-squares operation. The exact uniform prefix
order and paid odd-content and signed-product constructions are held;
the cofinal covering supplier for arbitrary H1 is still open.

The theorem also provides a concrete alternative: two input lifts with no
common positive integer root can be aligned in primitive order and squared.
Their sum has no positive integer root and preserves the smaller input gain
per degree when the orders are exact. With certified lower bounds only, the
loss is at most a factor $2$ in the squared gain. This operation still needs
cheap input lifts; image rank does not supply them.

## Finite constructions and what they distinguish

The integer kernel contains every original coefficient equation. Its weighted
embedding includes the coefficients of every $A_k$ and of the actual $B$.
Integer reduction gives literal lifts; it does not assert a global minimum.
The complete finite evidence reconstructs both the older finite-$F_L$ norm
and this sharper norm on the same lifts.

At the divergent-real-series H1 window $(L,M)=(63,186)$, unsectioned
quadratic rows have poor tested gain. Cubic release gives an actual root-free
witness with $2^{141}<G_*<2^{142}$. On the identical cubic square whose
finite-$F_{126}$ bound gives gain below one, the full norm yields
$2^{228}<G_*<2^{229}$. A square constructed with aligned primitive orders
has $2^{284}<G_*<2^{285}$. These distinguish a coarse norm failure from a
failure of the nonlinear operation. They do not prove universal degree repair.

The [[theory/g1_tower/L3497_critical_h1_bounded_truncations/_index|critical H1 word]]
has divergent real partial sums and every fully primitive single-truncation
gain below $128$. On that same word the $(20,57,3)$ coefficient kernel has
$2^{35}<G_*<2^{36}$, hence $G_*^{1/3}>128$. The corresponding aligned
square has $2^{73}<G_*<2^{74}$. Thus the tested nonlinear method does more
than any single truncation on that tape. Independently, the
[[theory/g1_tower/L3499_critical_word_integer_exclusion/_index|critical depth-shift counting proof]]
excludes its positive integer realizability, and that of every integer
depth shift of the same balanced family. This does not exhaust H1.

A modular sufficient condition gives an additional finite nonvanishing test:
a primitive polynomial nonzero at every residue modulo $3$ has no integer
root. A paid critical-word cubic at $(20,57)$ has residues
$2+2Z+2Z^2+Z^3$, whose values are $(2,1,1)$ modulo $3$, and
$2^{34}<G_*<2^{35}$. Finding a cheap lift in this residue class along every
H1 word remains open. Solvability from rank alone does not bound its cost.

## Transport through an entire coefficient block

On the critical word, $S_6=32$ and $S_7=38$. At $(L,D)=(12,3)$ the
construction extends $M=31$ through $37$, including all six new equations.
For an old saturated kernel $K$, full evaluation map $E$, and next residual
$\ell$, the zero-image fiber is $\ker_{\mathbb Z}(KE)K$. Choose a rational
$h$ in it with $\ell(h)=1$ and update $v\mapsto v-\ell(v)h$.
The [[theory/g1_tower/L3493_fiber_correction_area_law/_index|fiber correction mechanism]]
preserves old equations and evaluation; here all four polynomial coordinates
are preserved. Every rational denominator is explicitly cleared.

The transported polynomial is

$$
R(Z)=13824-182592Z+842166Z^2+1753416Z^3,
\qquad R/18=768-10144Z+46787Z^2+97412Z^3.
$$

Its exact primitive order is $37$. The initial norm is $6623622$; the final
to initial norm ratio lies strictly between $1$ and $2$. The six actual
corrections preserve the entire polynomial, not just a projected pair.
Freshly reduced rows do not always beat the transported row, so both sets
remain eligible candidates. Neither selection is a global minimum.

For fixed $L,D,R$, the coefficient fibers shrink as $M$ increases. Their
infimum full norm cannot decrease, and the actual primitive order of the
fixed polynomial cannot increase. Embedding an old lift at q-degree $L+1$
while still below its contact cutoff multiplies evaluation and norm by $p$
and leaves the primitive gain unchanged. New directions or genuinely new
degree are required; this observation does not obstruct such renewal.

## Controls, failures and remaining mathematics

The signed multiplier-three and multiplier-five controls retain
$G_*\le N^D$ for every nonzero tested certificate and $G_*\le N^{2D}$ for
eligible squares. Actual positive roots are rejected. The polynomial
$\Delta(s)=9(s-7)/4096$ retains its admissible root $7$.
Only identification with one positive integer gives the common ceiling.
Real series values, shifting residues, and unrelated phase values do not.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/finite_realizers|finite-realizer comparison]]
is an upper-bound interface, not a prohibition on word-dependent constructions.
The free envelope is target-equivalent on H1, while a prescribed growing
coefficient family has no automatic converse. No strictly weaker keystone
classification is claimed.

The repaired norm and the critical word decide between live constructions:
use the literal numerator and a submultiplicative polynomial norm; do not
replace the supplier by raw truncations or by real divergence. The next
needed theorem controls costs of changing root-separating directions across
H1 blocks, including arbitrary shallow non-pd bursts. The finite modular
filter and the full block transport have passed their first tests, but no
cofinal inequality follows. The existing affine two-lift body construction
remains a separate route, with its own actual costs.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/regime_split|real-deposit split and counting limits]]
retain the separate finite-real-sum and divergent-real-sum suppliers.
Linear anchor envelopes are excluded, while deep distinct integers alone
do not force reciprocal summability. No complete multiplier-five orbit
classification is inferred from a finite control run.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/evidence/_index|portable exact evidence]]
retains the construction algorithms, word formulas, original coefficient
checks, primitive contents, controls and finite comparisons.
