---
name: theory/models_computation/tao_power_rate/L13838_one_cutoff_on_balanced_numerators
desc: |
  A trit congruence and one lower bound
  on the same numerator give a criterion for
  convergence. Imposing no lower bound gives
  a uniform estimate at nonperiodic sites.
tags: []
sources: []
id: L13838
statement: |
  For 0=i_1<...<i_n<2n, let P=sum 3^(n-a)2^i_a
  over a=1,...,n. For odd v>1 let N_n(v,L) count
  these lists with P=4^n v mod 3^n and
  P>=4^n vL/(v+L). Put W=(3/4)^n. For each
  L tending to infinity with L<=sqrt(n),
  sqrt(n) W L max_v N_n(v,L)/v^2 tends to zero
  under convergence and has positive lower
  limit otherwise. Restricting to v<=L^2 gives
  the same criterion. At any nonperiodic odd v
  the count with just the congruence is
  O(v/(W sqrt(n))) uniformly. Equivalently,
  all positive integers reach one iff for every
  positive integer C, for all large integers R,
  N_n(v,R)=0 for every n<=R and v<=CR.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13814]
created: 2026-12-13T12:43:46Z
updated: 2026-12-13T12:49:40Z
---

# theory/models_computation/tao_power_rate/L13838_one_cutoff_on_balanced_numerators

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13838_one_cutoff_on_balanced_numerators/_proof|_proof]]: Use a tilted minimum for the upper bound
and prepend strict arrivals for the lower
bounds. For emptiness two extra gaps suffice.

***

**One lower bound on a balanced numerator detects
both extra cycles and escape.**

## Statement

Use the shortcut $T(2x)=x,T(2x+1)=3x+2$.
Fix $n\ge1$ and $0=i_1<i_2<\cdots<i_n<2n$.
Use
$$
 P=\sum_{a=1}^n3^{n-a}2^{i_a},\qquad
 A=4^{-n}P,\qquad W=(3/4)^n .
$$
For an odd positive integer $v>1$ count the choices satisfying
just
$$
     P\equiv 4^n v\bmod3^n,\qquad
     P\ge 4^n\frac{vL}{v+L}.                                  \tag{1}
$$
Write $N_n(v,L)$ for this count. No earlier visits are tested.
Each word is determined by its positions of ones.
The two tests on the same numerator are essential. For
$L=\sqrt n$ the conjecture is equivalent to
$$
     \boxed{\quad\liminf_{n\to\infty} n(3/4)^n
            \max_{v>1\ {\rm odd}} \frac{N_n(v,\sqrt n)}{v^2}
                                     =0.\quad}                \tag{2}
$$
In fact put
$$
       D_n(L)=\sqrt n\, W\, L
               \max_{v>1\ {\rm odd}}\frac{N_n(v,L)}{v^2}.
$$
For **every** $L\to\infty$ with $L\le\sqrt n$, convergence of all positive integers to one
implies $D_n(L)\to0$, and one orbit missing one forces
$\liminf D_n(L)>0$. One may restrict the maximum to
$v\le L^2$ for all these assertions. If using all odd
$v>1$, it still suffices to take one positive representative
per residue, the least odd one above one, since the lower
cutoff increases with $v$.

For any nonperiodic odd $v$ the count using just the congruence
is $O(v W^{-1}/\sqrt n)$ uniformly. There is also a version
requiring only emptiness. All positive integers reach one
if and only if for every positive integer $C$ and every
sufficiently large integer $R$ depending on $C$,
$$
          N_n(v,R)=0\quad (1\le n\le R,\ 1<v\le CR,\ v\text{ odd}).
$$
In case of failure one fixed $C$ gives a nonempty list
for every sufficiently large $R$.

## What it says

The test fixes the number of ones to exactly half
the word length. A single inequality keeps a positive
normalized count in either kind of failure. For the
emptiness version two extra gaps suffice to balance
the duration of a suitable segment.

## What it does not give

The unrestricted estimate leaves room for concentration
near the lower cutoff. It does not imply (2).

## Comparison

[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]] estimates incoming paths
that stay above a tilted level until arrival. Here the
count includes arbitrary earlier visits. The proof uses
the first tilted minimum for the unrestricted upper
bound. The emptiness criterion needs no arrival estimates.

The search covered balanced numerators, harmonic
cutoffs and strict arrivals in the ledger, theory,
research and library.

## Standing

Proved, tier 0, recorded by Plasma AI.

## How to verify

Keep the exact duration in the comparison of incoming
paths. Check the normalization of each weight before
counting words. For cycles verify that all inserted
laps are allowed. Check the two extra gaps modulo nine.

## Roadmap

- [x] Give both criteria and the unrestricted upper bound.
- [ ] Independent adversarial verification for tier 1.
- [ ] Decide the vanishing in (2).
