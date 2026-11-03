---
name: theory/g2_divergence/L980_divergent_occupation_exponent/_proof
desc: |
  The one-step recursion compares the orbit times below V with the times
  below W exactly N = floor(log_2 V) steps later and with the parity
  classes mod 2^N that fail to descend; an exact class count, a binomial
  tail bound and induction over powers of three give the exponent
  1 - H(log_3 2) with constant 9.0222....
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-11-03T00:00:00Z
---

# theory/g2_divergence/L980_divergent_occupation_exponent/_proof

This proves the statement of
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]].
The argument is author-recorded by Plasma AI, tier 0.

Throughout, `T(n) = n/2` for even `n` and `T(n) = (3n+1)/2` for odd `n` on the
positive integers, `(x_t)_(t>=0)` is a divergent positive orbit, and
`A(V) = #{t >= 0 : x_t <= V}` for real `V > 0`. For `n >= 1` and `N >= 0`,
the parity vector `v_N(n)` is the word `(T^i(n) mod 2)_(0<=i<N)`, and its
weight `O_N(n)` is the number of ones in it.

## 0. What divergence supplies

A divergent orbit takes pairwise distinct values: if `x_a = x_b` with `a < b`,
the orbit is periodic from time `a` on, hence bounded. Since `x_t -> infinity`,
only finitely many times carry values below `V`, so `A(V)` is finite.
The orbit never visits `1` or `2`: both lie on the cycle `1 -> 2 -> 1`, so a
visit would repeat a value two steps later. Hence `A(V) = 0` for `V < 3`.
These are the only two uses of divergence, and the first is load-bearing: on
the cycle `1 <-> 2` every time `t` has `x_t <= 2`.

## 1. Parity classes

**Lemma 1** (Terras). For every `N >= 0`, `v_N(n)` depends only on
`n mod 2^N`, and the induced map from `Z/2^N` to `{0,1}^N` is a bijection.
Hence exactly `binomial(N, O)` residue classes mod `2^N` have weight `O`.

*Proof.* If `n == n' (mod 2^N)` with `N >= 1`, then `n` and `n'` have the same
parity and `T(n) - T(n')` equals `(n - n')/2` or `3(n - n')/2`, so
`T(n) == T(n') (mod 2^(N-1))`; induction on `N` gives `v_N(n) = v_N(n')`. If
`n` and `n'` are incongruent mod `2^N`, let `k = v_2(n - n') < N`. Their first
`k` parity bits agree by the first part, and on each common step the
difference is halved or multiplied by `3/2`, so
`T^k(n) - T^k(n') = 3^(O_k(n)) (n - n')/2^k`, which is odd. The parity bits at
position `k` differ, so the map is injective on the `2^N` classes and hence
bijective. ∎

**Lemma 2** (affine form). For `n >= 1` and `N >= 0`, with `O = O_N(n)`,

\[
 2^N T^N(n) = 3^O n + c,
 \qquad 0 \le c \le 2^{N-O}\,(3^O - 2^O),
\]

so `T^N(n) < 3^O (n + 2^(N-O))/2^N`.

*Proof.* Induction on `N` from `c = 0` at `N = 0`: an even step keeps `O` and
`c`, and an odd step replaces `(O, c)` by `(O + 1, 3c + 2^N)`, since
`2^(N+1) (3 T^N(n) + 1)/2 = 3 (3^O n + c) + 2^N`. Unrolling, if
`i_1 < ... < i_O` are the odd times among `0, ..., N-1`, then
`c = sum_(m=1)^O 3^(O-m) 2^(i_m)`. The `O - m` odd times after `i_m` are
distinct and below `N`, so `i_m <= N - O + m - 1`, and

\[
 c \le \sum_{m=1}^{O} 3^{O-m}\, 2^{N-O+m-1}
   = 2^{N-O} \sum_{m=1}^{O} 3^{O-m} 2^{m-1}
   = 2^{N-O}\,(3^O - 2^O). \qquad\blacksquare
\]

The cap is attained by the class whose parity vector puts all `O` ones last.

## 2. The one-step recursion, part (a)

Fix real `V >= 1`, put `N = floor(log_2 V)`, so `2^N <= V < 2^(N+1)`, and fix
`W > 0`. Split `S = {t : x_t <= V}` into

\[
 S_1 = \{t \in S : x_{t+N} < W\},
 \qquad
 S_2 = \{t \in S : x_{t+N} \ge W\}.
\]

The shift `t -> t + N` is injective, so it maps `S_1` injectively into
`{u : x_u < W}` and `#S_1 <= A(W)`. By Section 0, `t -> x_t` is injective, so
it maps `S_2` injectively into

\[
 G = \{\, n \in [1, V] \cap \mathbb{Z} : T^N(n) \ge W \,\}.
\]

Let `n` lie in `G` with `O = O_N(n)`. Since `n <= V < 2^(N+1)` and
`2^(N-O) <= 2^N`, Lemma 2 gives

\[
 W \le T^N(n) < \frac{3^O (n + 2^{N-O})}{2^N}
   < \frac{3^O \cdot 3 \cdot 2^N}{2^N} = 3^{O+1}.
\]

So the weight of `n` lies in `Omega(W) = {O : 3^(O+1) > W}`. Each residue
class mod `2^N` meets `[1, V]` in at most two integers, because `V < 2^(N+1)`,
and by Lemma 1 exactly `binomial(N, O)` classes have weight `O`. Hence

\[
 A(V) = \#S_1 + \#S_2
   \le A(W) + 2 \sum_{0 \le O \le N,\ 3^{O+1} > W} \binom{N}{O}.
 \qquad\blacksquare
\]

The factor `2` and the exponent `O + 1` are both needed:
[the evidence driver](evidence/main.py) exhibits `V` for which the exceptional
count exceeds the single class count, and starts with `T^N(n) >= 3^O`.

## 3. The binomial tail

Put `theta = log_3 2 = 0.6309297...`, `z = theta/(1 - theta) = 1.7095112...`
and `h = H(theta)`, where `H(u) = -u log_2 u - (1-u) log_2(1-u)`.

**Lemma 3.** For every `N >= 1`,

\[
 \sum_{O:\ 3^{O+2} > 2^N} \binom{N}{O} \le z^2\, 2^{N h}.
\]

*Proof.* Every `O` in the sum satisfies `O + 2 > N theta`. For `z >= 1` and
`O > a`, `z^(O-a) >= 1`, so with `a = N theta - 2`,

\[
 \sum_{O > a} \binom{N}{O} \le \sum_{O=0}^{N} \binom{N}{O} z^{O-a}
   = (1+z)^N z^{-a} = z^2 \bigl((1+z)\, z^{-\theta}\bigr)^N .
\]

Here `z >= 1` because `theta > 1/2`, and
`(1+z) z^(-theta) = (1-theta)^(-1) ((1-theta)/theta)^theta
= theta^(-theta) (1-theta)^(-(1-theta)) = 2^(H(theta))`. ∎

## 4. The exponent, part (b)

Let `C* = 2 z^2/(1 - 3^(-h))`. We show `A(V) <= C* V^h` for every `V > 0` by
induction on `k = max(0, floor(log_3 V))`. If `V < 3`, then `A(V) = 0` by
Section 0. If `V >= 3`, the claim holds at `V/3`, whose `k` is smaller. Apply
(a) with `W = V/3`: the condition `3^(O+1) > V/3` reads `3^(O+2) > V`, and it
implies `3^(O+2) > 2^N` because `V >= 2^N`. Lemma 3 and `2^N <= V` give

\[
 A(V) \le A(V/3) + 2 z^2\, 2^{N h}
   \le C^* (V/3)^h + 2 z^2\, V^h
   = V^h \bigl(C^* 3^{-h} + 2 z^2\bigr) = C^* V^h ,
\]

the last step being the definition of `C*`. ∎

Numerically `h = 0.9499555...`, `eta* = 1 - h = 0.0500444...` and
`C* = 9.0222505...`. The same induction closes with the rounded constant
`9.03`, since `9.03 * 3^(-h) + 2 z^2 <= 9.03`, and with constant `10` and
exponent `19/20`, since for `V >= 1` the error term `2 z^2 2^(N h)` is at most
`2 z^2 V^(19/20)` and `10 * 3^(-19/20) + 2 z^2 <= 10`. Both inequalities, and
`h < 19/20`, are certified in interval arithmetic by the evidence driver. The
choice `W = V/3` is close to optimal for this constant: with `W = V/lambda`
the induction closes at `2 z^(1 + log_3 lambda)/(1 - lambda^(-h))`, which is
smallest near `lambda = 3`.

## 5. Windows and the running maximum, part (c)

Any `L + 1` consecutive values `x_s, ..., x_(s+L)` are distinct and at most
their maximum `X`, so `L + 1 <= A(X) <= C* X^h`. Solving for `X` gives
`X >= ((L+1)/C*)^(1/h)`; solving `L + 1 <= A(X) < 10 X^(19/20)` gives
`X > ((L+1)/10)^(20/19)`. The running maximum is the case `s = 0`, `L = T`. ∎

## 6. Reciprocal sums, part (d)

For `s > h`, Tonelli's theorem gives

\[
 \sum_{t \ge 0} x_t^{-s}
   = \sum_{t \ge 0} \int_{x_t}^{\infty} s\, u^{-s-1}\, du
   = \int_0^{\infty} s\, u^{-s-1} A(u)\, du
   \le s\, C^* \int_3^{\infty} u^{h-s-1}\, du
   = \frac{s\, C^*\, 3^{h-s}}{s-h},
\]

using `A(u) = 0` for `u < 3` and part (b). At `s = 1` the bound is
`C* 3^(h-1)/(1-h) = 170.64...`, below `171`. ∎

## 7. Remarks

**Where the exponent comes from.** The only counting input is Lemma 1 at the
single length `N = floor(log_2 V)`, the longest length at which the integers
of `[1, V]` fill the parity classes. The classes counted in `G` are those whose
weight is at least about `theta N`, and there are `V^(h + o(1))` of them. Every
exponent from this argument is therefore at most `eta*`, whatever `W` and
however the lengths are chosen; the obstruction and the multi-window statement
that would pass it are recorded on
[[research/g2_divergence/occupation_exponent_l980/_index|the occupation-exponent research page]].

**The Chernoff step is the only loss.** The tail in Lemma 3 is within a
constant factor of its largest term, and that term is
`O(N^(-1/2) 2^(N h))` by Stirling's formula, so the same induction gives
`A(V) = O(V^(1-eta*)/sqrt(log V))`. This sharper form is not part of the
statement and its constant is not computed.

**Relation to Garcia–Tal.** Part (a) is the collision step of Garcia–Tal's
Proposition 2 on the window `[1, V]`, where no translation is needed: two
orbit values never share a later iterate, so the map `t -> t + N` is injective,
and the low part of the window is the same count at a lower scale rather than
a pigeonhole bound. Heppner's Proposition 1 is replaced by the exact class
count of Lemma 1, which supplies explicit constants; iterating the step gives
the exponent `eta*` where the uniterated balance of the two terms gives less.
