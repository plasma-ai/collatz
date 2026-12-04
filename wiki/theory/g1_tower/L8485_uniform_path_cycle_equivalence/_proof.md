---
name: theory/g1_tower/L8485_uniform_path_cycle_equivalence/_proof
desc: Uniform cycle loss is equivalent to a paid path bound at the same slack; repetition also proves P5 sufficiency.
tags: []
sources: []
created: 2026-10-28T02:08:38Z
updated: 2026-10-28T02:08:38Z
---

# theory/g1_tower/L8485_uniform_path_cycle_equivalence/_proof

***

Write $F_\sigma(P)=(1-\sigma)N_P-\sum_P\log_2C_i$.
Constants may depend on $q,s,h,\sigma$, but not on any path data.

## Paths imply cycles

Repeat a fixed cycle $R$ times, regarding it as a path from one of its
banks $M$ back to $M$. Apply the path inequality, divide by $R$, and let
$R$ tend to infinity. The endpoint terms and the additive constant vanish,
giving $F_\sigma\le At$ for that cycle. The same argument works with any
fixed finite coefficient on $\log_2M$, including $1+\sigma$. There is no
interchange with a supremum over cycles.

## Cycles imply paths

For the positive sign, let $k_h$ be the least integer with $2^{k_h}>q^h$.
Prepend to a path from $M$ to $n$ the edge
$$
2^{k_h}M=q^h+x,\qquad x=2^{k_h}M-q^h.
$$
It is a legal edge from one to $M$ and has weight greater than
$-\log_2M-\sigma k_h$. Close $n$ to one with $D=h$ and the least $k$
such that $2^k>q^hn$. Its toll $y=2^k-q^hn$ lies in $(0,2^k)$, so its
weight exceeds $-\sigma\log_2n-\sigma(h\log_2q+1)$.
All exponents meet $h$, all tolls are positive integers, and oddness and
reduction modulo $q$ show the natural units. Applying the cycle bound to
the resulting $w+2$ edges proves the path assertion with
$$
B=2A+\sigma(k_h+h\log_2q+1).
$$

For the negative sign, enter with $K=h$ and the least $D\ge h$ satisfying
$q^D>2^hM$. Then $x=q^D-2^hM>0$ and
$x\le(q^h+q2^h)M$, so the entry weight is at least
$-\log_2M-\log_2(q^h+q2^h)$. Close using
$D=h$, $K=\lfloor\log_2(q^hn)\rfloor$ and $y=q^hn-2^K$.
Since $q^hn$ is odd and greater than one, $0<y<2^K$ and $K\ge h$.
Its weight is greater than $-\sigma\log_2n-\sigma h\log_2q$.
Thus $B=2A+\log_2(q^h+q2^h)+\sigma h\log_2q$ suffices.
The same natural-unit check applies. A coefficient one on $\log_2M$
implies the weaker coefficient $1+\sigma$, since $M\ge1$.

## The P5 implication

Apply the stated P5 hypothesis to $R$ copies of a fixed cycle. With
$N$ and $t$ denoting one copy's totals, divide by $R$ and let $R$ increase.
The endpoint prices disappear and $N_P/w=N/t$ stays fixed. Hence
$$
\frac{(1-\eta)N-\sum_i\log_2C_i}{t}
\le A_0+B_0\log_2(1+N/t).
$$
Putting $a=N/t$ gives
$$
\mu\le -(1/100-\eta)a+A_0+B_0\log_2(1+a).
$$
The right side has finite supremum because $\eta<1/100$. No logarithmic
form estimate, source theorem, or dimension-dependent constant enters this
implication. Its P5 premise remains unproved.

## Scope

The proposed path estimate U, after its negative-linear term is moved to
the left, is exactly a bound on $F_\sigma$ with coefficient $1+\sigma$ on
the source price. It is therefore equivalent to the supplier at its own
slack. For $\sigma<1/100$ it is sufficient for the native supplier L3789,
but the converse from slack $1/100$ to smaller slack is not proved.
This is not a strict weakening of the supplier.

Integer endpoints are used to build legal positive natural-unit entry and
closing edges. Repetition itself uses one fixed cycle, not a distribution
of words. The controls are generalized cycles modulo $6$ or $10$; no
actual-orbit implication is asserted.
