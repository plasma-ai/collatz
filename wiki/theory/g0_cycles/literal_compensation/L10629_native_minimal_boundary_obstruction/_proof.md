---
name: theory/g0_cycles/literal_compensation/L10629_native_minimal_boundary_obstruction/_proof
desc: "Author proof of L10629, including its exact hypotheses, controls and limitations."
tags: []
sources: []
created: 2026-10-29T10:30:40Z
updated: 2026-10-29T10:30:40Z
---

# theory/g0_cycles/literal_compensation/L10629_native_minimal_boundary_obstruction/_proof

***

## Complete finite census reduction

For a positive native $3x+b$ cycle of primitive counts $(k,a)$ and minimum
$z$, multiplication of the exact edge ratios gives

$$
2^a=\prod_i(3+b/x_i)\le(3+b/z)^k.
$$

Thus $2^az^k\le(3z+b)^k$. Also $2^a>3^k$, so
$a\ge\operatorname{bitlength}(3^k)$. For each $1\le k\le74$ the
largest integer satisfying this inequality is found by exact integer
binary search at that smallest $a$. The maximum is149010, attained at
$(k,a)=(41,65)$. Larger totals only decrease the bound. Every possible
odd minimum is followed for74 odd steps, stopping early only after a
return to the start or a value below the proposed minimum. Therefore a
cycle of period at most74 cannot be missed. There is no maximum-value
cutoff or unproved escape rule.

The resulting native 125 census, with every word and phase retained and
recomputed by the evidence, has the following primitive counts and minima.

| Counts | Minima |
| --- | --- |
| $(1,7),(1,3),(1,2)$ | $1,25,125$ respectively |
| $(3,5)$ | $575,475$ |
| $(4,8)$ | $85$ |
| $(8,16)$ | $35$ |
| $(17,27)$ | $4675,8675$ |
| $(19,33)$ | $143,47$ |
| $(74,118)$ | $899$ |

In particular there is only one period 74 cycle, and no other such cycle
with a smaller maximum.

## Half crossings and repetitions

For a presentation with counts $(2v,2a)$, define cyclically

$$
d_i=\sum_{j=i}^{i+v-1}e_j-a,\qquad
m_i=2^{d_i}x_{i+v}-x_i.
$$

An oriented crossing has $m_i<0<m_{i+1}$. Direct source equations give
$m_{i+1}=(3m_i+b(2^{d_i}-1))/2^{e_i}$. The three even primitive cycles
in the table have, respectively, the complete crossing sets

$$
\{(-7/25,1)\},\quad\{(-1,4)\},\quad\{(-1,3)\},
$$

where each pair is $(m_i/b,d_i)$. The last is the source. An even
presentation of an odd primitive cycle has identical halves, so $d=m=0$.
An even repetition of an even primitive cycle likewise has identical
halves. An odd repetition of one of the even primitive cycles preserves
its half discrepancies and differences: the extra full circuits cancel
from the half total. Thus repetitions create no missing height-three,
difference-one crossing. Together with the complete period bound this
proves the claimed absence below the original rank.

## The erasure's exact missing divisibility

Rotate the source through 899 to heavy phase 12133, paired with light 1501:
$12133=8(1501)+125$. Its half counts are $(37,59)$. In both incident
half words, remove the exponent1 at zero-based position35. The resulting
full word is retained in `native.json` under `erasure`. Its half counts
are $(36,58)$ and it still has the required minimal boundary. Its light
fixed point is

$$
Y'=\frac{60128082403436873875}{138135740854712623},\qquad
D'=2^{58}-3^{36}=138135740854712623.
$$

The erased light row has value5323, prefix total54, and one remaining
letter 1. Substitution into the shortened return gives exactly

$$
Y'=1501-\frac{3\,2^{53}(5323+125)}{D'}.
$$

Since $\gcd(D',6)=1$, integrality would require $D'\mid5448$.
In fact $\gcd(D',5448)=1$. This is a complete rational return whose new
determinant is unpaid, not a problem with an initial seed alone.

## Scope and repair

The result excludes constructions that retain the stated boundary on
this native source. The positive period 19 native target through 143
changes the boundary and exists. An ordinary-source supplier may use
full unit-forcing admission, which this native source lacks. The native
obstruction does not refute such a supplier.

## Verification record

Author-recorded full argument at tier 0. The fixed certificate checks and
finite enumerations described above are reproduced by
`wiki/research/g0_cycles/higher_support_literal_descent/closed_return_repairs/evidence/main.py`, with explicit failure checks active under
Python optimization. They do not constitute independent review or a proof
of the missing all-source implication.
