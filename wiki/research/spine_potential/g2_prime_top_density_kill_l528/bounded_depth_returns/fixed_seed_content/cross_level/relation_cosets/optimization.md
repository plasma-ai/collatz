---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/optimization
title: Complete content and precision optimization in one rank-one coset
desc: |
  Exact divisor progressions, convex finite-height minimization and multiplicative dyadic tails determine eight retained finite-bank optima.
tags: []
sources: []
created: 2026-10-26T18:15:00Z
updated: 2026-10-26T18:15:00Z
---

# Complete content and precision optimization in one rank-one coset

**Standing.** Author-recorded reductions and exact finite certificates.
The eight banks below are specified by ordinary seeds and finite cut lists.
No conclusion about an infinite divergent orbit is inferred from their optima.
The general algebra is supplied by
[[theory/g2_divergence/L4308_singleton_relation_coset/_index|L4308]],
although a rank-one formal image may also arise from a nonsingleton split.

## All content classes

Write the complete image of one genuine initial class as $f+\mathbb Zv$,
where $v=h(P,Q)$, $h>0$, $\gcd(P,Q)=1$. Assume

$$
D=Pf_B-Qf_A\ne0,\qquad \nu=Pz_0+Q\ne0.
$$

Choose $\alpha P+\eta Q=1$ and set $R=\alpha f_A+\eta f_B$.
The unimodular coordinates are $(R+hj,D)$, so their coefficient gcd is
exactly $\gcd(R+hj,D)$. L4308's primewise formula gives the maximum
attainable content $G$. Every attainable content divides $G$.

For every positive odd divisor $g\mid G$, solve
$R+hj=0\pmod g$. Its complete solution is a progression
$j=j_g+p_gu$. Dividing its full pair by $g$ gives integer affine data

$$
F_g(u)=b_g+us_g,\qquad
E_g(u)=F_g(u)(z_0)=E_{0,g}+uE_{1,g}.
$$

Some terms have larger true content; this is harmless because the
progression of their true odd content is also included.
Dividing by an additional power of two leaves
$2^{v_2(E)}/|F|_1$ unchanged. Therefore all odd divisors, not merely $G$,
must be considered.

## Exact finite minimization

For each valuation threshold $M$, solve $E_g(u)=0\pmod{2^M}$.
On its integer solution progression, $|F_g(u)|_1$ is convex and
piecewise linear. A minimum is attained at an integer next to a zero
of one coordinate. Also test neighbors of the evaluation zero to exclude
that zero term without discarding the rest of a flat minimum interval.
Each candidate is divided by its actual full gcd and compared using
the rational ratio $2^{v_2(E^{\rm prim})}/|F^{\rm prim}|_1$.

This covers every representative whose raw evaluation valuation is at
most the declared cap. Indeed, for any such representative use its true
odd-content progression and its exact valuation as the threshold.
The minimum-height candidate has at least that valuation and no larger
unnormalized height, so its normalized ratio is at least as good.
A candidate may itself have valuation exceeding the cap; this does
not invalidate coverage below the cap.

If $v_2(E_{0,g})<v_2(E_{1,g})$, all valuations in that progression are
fixed and one such minimization finishes the entire progression.
Otherwise put $a=v_2(E_{1,g})$, $B=|E_{1,g}|/2^a$ and
$C=E_{0,g}/2^a\bmod B$. All valuations are at least $a$.
For a signed odd integer $u$, an evaluation $u2^{a+e}$ exists exactly when

$$
u2^e\equiv C\pmod B,\qquad e\ge0.
$$

This is a finite multiplicative-orbit problem. Reduction by
$\gcd(C,B)=\gcd(u,B)$, cyclic subgroup membership at each prime power,
and compatibility of the exponent congruences determine all $e$.
The evidence checks complete subgroup orders, complete baby-step/giant-step
coverage and the resulting CRT conditions. Factorizations are checked
by product and recursively certified Lucas primality witnesses; a
probable-prime label alone is not an acceptance condition.

## Closing the unbounded tail

For $E=F_g(z_0)$, determinant elimination gives the exact identity

$$
|F_g|_1=
\frac{|PE-D/g|+|QE+z_0D/g|}{|\nu|}.
$$

Once $|E|$ is large enough that both coordinate signs have settled,
write $E=u2^M$ and $\kappa=z_0\operatorname{sgn}(Q)-\operatorname{sgn}(P)$.
When $P,Q\ne0$,

$$
\frac{2^M}{|F_g|_1}
=\frac{|\nu|}
 {|u|(|P|+|Q|)+\operatorname{sgn}(u)\kappa D/(g2^M)}.
$$

Thus each allowed least-cofactor exponent progression approaches its
limit monotonically. All larger odd cofactors are separated from that
limit after an explicit cutoff, using

$$
\frac{2^M}{|F_g|_1}
\le
\frac{|\nu|}
 {|u|(|P|+|Q|)-|D|(z_0+1)/(g2^M)}
$$

whenever the denominator is positive. A cutoff $M_0$ satisfying
$2^{M_0+1}|P|>|D|$, $2^{M_0+1}|Q|>|D|z_0$, and
$2^{M_0+1}2(|P|+|Q|)>|D|(z_0+1)$ is sufficient for the retained
least-cofactor comparisons. Consecutive possible positive odd cofactors
differ by at least two. Together with the finite minimization, this
proves the global results below. A longer numerical scan alone would not.

## Seven full optimizations

All pairs are pulled to their stated original source; $M$ below is
the raw valuation before content division unless explicitly called primitive.
The [retained inputs](evidence/assets/rank_one_banks.json) give the seeds,
cut times and first-failure shifts.

| $z_0$ | Cut times | Exact global result |
| --- | --- | --- |
| $28$ | $5,6,7,9$ | Unattained supremum $62080/3031$ |
| $704$ | $12,13,14,16$ | Attained symbolic optimum at $M=309$, odd content $5550525$ |
| $77672$ | $18,19,20,28$ | Attained symbolic optimum at $M=188655$, odd content $774066134025$ |
| $837800$ | $25,26,29,30$ | Attained finite optimum, primitive precision $33$ |
| $8400512$ | $25,26,27,29$ | Unattained supremum $37659567512879104/5164727647$ |
| $63728128$ | $33,34,38,39$ | Attained finite optimum, primitive precision $43$ |
| $1980976057694848448$ | $69,87,88,91$ | Attained finite optimum, primitive precision $97$ |

The complete counts of odd-divisor progressions are respectively
$28,78,480,16,704,32,928$. In the four unbounded-valuation cases the
least odd cofactor is one. The other three have fixed raw valuation.
The two symbolic attained ratios are exactly

$$
\frac{1122713600}
 {1904531-\dfrac{419449194923212800}{5550525\cdot2^{309}}},
\qquad
\frac{270826550067200}
 {4518857129-\dfrac{904598155536052834415856844800}
 {774066134025\cdot2^{188655}}}.
$$

These expressions retain the small corrections that rounded logarithms
cannot distinguish from an unattained supremum.
The finite optima and their exact primitive witnesses are recomputed by
the [evidence entry point](evidence/main.py), not read from cached output.

## A globally-pd comb with no primitive pure-power evaluation

Use $z_0=704$ and cuts $(21,31,37,41)$.
Their adjacent contacts are $(4,7,8)$, and every cut is globally pd.
The complete orbit reaches the $2,3$ cycle, so the future condition is
checked beyond every cut. Its singleton coset has

$$
d=43046721,\qquad q=9720,\qquad I=243,\qquad
G=48789=3^3\cdot13\cdot139.
$$

Enumerating the entire dyadic orbit for every odd-content divisor gives
least possible absolute primitive odd cofactor $95$.
The only least-cofactor progression has negative sign, content $48789$,
and raw precision

$$
M=4058+7452j,\qquad j\ge0.
$$

In particular no member of this genuine coset has primitive evaluation
equal to a signed power of two. This is a counterexample to that
universal finite-bank assertion, while L4309's arbitrary-precision
conclusion still holds.

The exact global, unattained supremum of its primitive ratio is

$$
\frac{30316429312}{5185522655}.
$$

The finite part through raw precision $200$ lies below this number.
Every least-cofactor tail approaches it from below, and the displayed
tail inequalities put all larger cofactors below it too.
The full orbit enumeration and finite minimization are both rerun by
the evidence. They require no materialization of an infinite family.

This single convergent-source bank cannot refute selection among
cofinally many moving banks of a hypothetical divergent fixed-source
orbit. It specifies a real obstruction that a proposed height theorem
must address.
