---
name: research/g2_divergence/occupation_exponent_l980
desc: |
  The attack on the occupation exponent of a divergent orbit, the
  largest eta with #{t : x_t <= V} = O(V^(1-eta)): L980 holds
  eta* = 1 - H(log_3 2) = 0.0500444... for every V, and single-length
  parity-class counts stop there. The open link is a power saving for
  starts that fail to descend over kappa log_2 V steps, worth
  kappa eta*. Its first step, worth (1 + eps) eta*, is the tilted mass of
  one interval, which reduces to exponential Fourier decay of one
  self-similar measure at small numerators, dual to Syracuse characters.
  Author-recorded sketch with finite counts; no tier.
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-11-03T20:16:58Z
---

# research/g2_divergence/occupation_exponent_l980

[[research/g2_divergence/_index|..]]

[[research/g2_divergence/occupation_exponent_l980/evidence/_index|evidence/]]: The probe for the open links: multi-window non-descent counts for
N <= 24, the flatness ratios of (E), the tilted interval mass Psi with
a check of Step 3a's bound, and the Fourier coefficients of mu_theta
with Parseval, duality and recursion checks and the slow family at
powers of 3. Calibration for the open links, not a proof.

***

These approaches concern
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980, the
occupation bound with exponent eta* that this sketch starts from]]. The claim
card owns its statement, proof and standing; this page keeps the sketch toward
a larger exponent, the barrier the card's method meets, and the finite counts
behind the open links.

## Target

Map `T(n) = n/2` for even `n`, `(3n+1)/2` for odd `n`. For a divergent
positive orbit `(x_t)` put `A(V) = #{t : x_t <= V}`. The occupation exponent
is the supremum of the `eta` for which some constant `C` gives
`A(V) <= C V^(1-eta)` for every divergent orbit and every `V`. Equivalently,
the running maximum of every divergent orbit grows at least like
`T^(1/(1-eta))`. The statement must be proved without knowing whether a
divergent orbit exists, and it needs the divergence hypothesis: the cycle
`1 <-> 2` visits `[1, 2]` at every step.

The targets are `eta >= 1/2`, a running maximum at least quadratic in time,
and `A(V) = V^(o(1))`. The best held value is `eta* = 1 - H(log_3 2)` from
L980, for every `V` with the explicit constant `9.0222...`.
[[theory/spine_potential/L609_lifetime_occupancy_density/_index|L609's
bootstrap gives the weaker exponents log(200/199)/log(3/2) to 1/58, only
beyond class thresholds near (3/2)^4078]], and the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/_index|Garcia–Tal
import's re-derived Heppner constants]] give `1/200`.

**Heuristic, not a claim.** In the stochastic model, conditioning the
log-walk with steps `log(3/2)` and `-log 2` at probability `1/2` each to
escape to infinity tilts it by the harmonic function `n`: odd steps then have
probability `3/4` and the log-drift is `(3/4) log(3/2) - (1/4) log 2`, about
`0.1308` per step. A divergent orbit behaving like that walk would have
`A(V) = O(log V)`. So every `eta < 1` is expected; the difficulty is proving
anything for a single hypothetical orbit.

## Sketch

Notation follows L980's proof: `theta = log_3 2`, `h = H(theta)`,
`eta* = 1 - h`, `z = theta/(1 - theta)`, `N = floor(log_2 V)`, `v_N(n)` the
parity vector of length `N` and `|v|` its weight; for a word `v` of length
`N`, `x_v` is the least residue in `[0, 2^N)` with parity vector `v` and
`y_v = T^N(x_v)` its Syracuse value.

**Step 0 (held, the general one-step recursion).** For every integer `M >= 0`
and reals `V, W > 0`,

\[
 A(V) \le A(W) + \#G_M(V, W),
 \qquad
 G_M(V, W) = \{\, n \in [1, V] \cap \mathbb{Z} : T^M(n) \ge W \,\}.
\]

The proof is L980(a)'s with `M` in place of `N`: a time `t` with `x_t <= V` is
charged to the time `t + M` when `x_(t+M) < W`, an injective charge, and
otherwise to its value, which lies in `G_M(V, W)` and determines `t` because a
divergent orbit takes distinct values. L980(a) is the case `M = N`, where
Terras's bijection counts `G_M` exactly by parity weight.

**Step 1 (held, the induction).** If `#G_M(V, V/3) <= B V^beta` for every
`V >= 3`, with `M` allowed to depend on `V` and `0 < beta < 1`, then
`A(V) <= B V^beta/(1 - 3^(-beta))` for every `V`. The proof is L980(b)'s
induction over powers of three with `A(V) = 0` below `3`. So any power bound
on the non-descending starts below `V`, at any horizon, is an occupation
exponent.

**Step 2 (the gap: non-descent beyond one window).** For real `kappa` with
`1 < kappa < 1/eta*`, the open link is

\[
 (K_\kappa)\qquad
 \#G_{\lfloor \kappa N \rfloor}(V, V/3) \le V^{1 - \kappa\eta^* + o(1)} .
\]

By Steps 0 and 1, `(K_kappa)` gives every exponent below `kappa eta*`.
`(K_2)` would give about `0.1`, and `(K_10)` gives exponents above `1/2`,
since `10 eta* > 1/2`. Beyond `kappa = 1/eta*` the count must be read as
`V^(o(1))`: if for every `epsilon > 0` some horizon `M = O(log V)` has
`#G_M(V, V/3) = O(V^epsilon)`, Steps 0 and 1 give `A(V) = V^(o(1))`. At
`kappa = 1` the count is L980's Lemma 3, so the link is held there, and any
power saving beyond it at any `kappa > 1` passes the barrier below.

**Step 3 (held, conditional: flat Syracuse values give `kappa = 1 + eps`).**
Fix `N >= 4` and `1 <= j <= N/2`. Suppose that for every weight `w` with
`3^(w+j+2) > 2^(N+j)`, both `e` in `{0, 1}` and every residue `b`,

\[
 (E)\qquad
 \#\{\, v \in \{0,1\}^N : |v| = w,\ y_v + e\,3^w \equiv b \pmod{2^j} \,\}
 \le K \Bigl( \binom{N}{w} 2^{-j} + 1 \Bigr).
\]

Then for every `V` in `[2^N, 2^(N+1))`

\[
 \#G_{N+j}(V, V/3) \le 2 K z^2\, V^{h}\, 2^{-j \eta^*} + 2 K (N+1)\, 2^{j}.
\]

*Proof (author-recorded).* Let `x` lie in `G_(N+j)(V, V/3)`, with `O` odd
steps among its first `N + j`. By L980's Lemma 2,
`T^(N+j)(x) < 3^O (x + 2^(N+j-O))/2^(N+j)`. If `O < j`, this is below
`2 (3/2)^j`, which is less than `2^N/3` when `j <= N/2` and `N >= 4`, so
`O >= j`. Then `x + 2^(N+j-O) < 3 * 2^N`, so `T^(N+j)(x) < 3^(O+1)/2^j`, and
`T^(N+j)(x) >= V/3 >= 2^N/3` forces `3^(O+2) > 2^(N+j)`. Write
`v = v_N(x)`, `w = |v|`, and `b' = v_j(T^N(x))`, so `O = w + |b'|`, and
`3^(w+j+2) > 2^(N+j)` because `|b'| <= j`. Since `x <= V < 2^(N+1)`,
`x = x_v + e 2^N` with `e` in `{0, 1}`, and the affine form of Lemma 2 gives
`T^N(x) = y_v + e 3^w`. By Terras's bijection at length `j`, `b'` is fixed by
`y_v + e 3^w mod 2^j`, and `x` is fixed by `(v, e)`. Summing (E) over the
pairs `(w, b')` with `w + |b'| + 2 > theta (N + j)` and over `e`,

\[
 \#G_{N+j}(V, V/3)
 \le 2K \Bigl( 2^{-j}\, \#\{\, u \in \{0,1\}^{N+j} : 3^{|u|+2} > 2^{N+j} \,\} +
   (N+1)\, 2^{j} \Bigr),
\]

and L980's Lemma 3 at length `N + j` bounds the set by `z^2 2^((N+j)h)`, with
`2^((N+j)h - j) = 2^(N h) 2^(-j eta*) <= V^h 2^(-j eta*)`. ∎

With `j = floor(epsilon N)`, `0 < epsilon <= 1/2`, and `K = 2^(o(N))`, Step 3
gives `(K_(1+epsilon))`, and Steps 0 and 1 give every exponent below
`(1 + epsilon) eta*`, up to `1.5 eta*`. Condition (E) is narrower than
`(K_2)` for a stated reason: it concerns one explicit random variable, the
low binary digits of the Syracuse value of a uniformly random word of fixed
weight, at the single time `N`, with no orbit and no horizon beyond `N`. Its
difficulty is that it is mixed-radix and exponential. The value `y_v` is
fixed by the 3-adic residue `c_v 2^(-N) mod 3^w`, where `c_v` is Lemma 2's
additive term, and it is read mod `2^j` with `j` linear in `N`. The Syracuse
mixing estimates of the literature work in the 3-adic direction and decay
only polynomially.

**Step 3a (held, the quantity the count consumes).** Let `mu_theta` be the
law of the 2-adic integer whose parity bits are independent, each odd with
probability `theta`: the image of the `theta`-Bernoulli measure under the
inverse of the parity-vector map. For integers `1 <= L <= M` put

\[
 \Psi(L, M)
 = \sum_{0 \le x < 2^L} \theta^{O_M(x)}\,(1-\theta)^{M - O_M(x)}
 = \mu_\theta\{\, x \in \mathbb{Z}_2 : (x \bmod 2^M) < 2^L \,\},
\]

where `O_M(x)` is the weight of the parity vector of length `M` of `x`.
Terras's bijection gives `Psi(L, L) = 1`. For `M > L` the sum weighs the
parity continuations of the integers below `2^L` past their horizon, and
`2^(L-M)` is its fair value. Under the hypotheses of Step 3, for every `V` in
`[2^N, 2^(N+1))`,

\[
 \#G_{N+j}(V, V/3) \le z^2\, 2^{h(N+j)}\, \Psi(N+1, N+j).
\]

*Proof (author-recorded).* By Step 3's proof, every `x` in
`G_(N+j)(V, V/3)` has `O = O_(N+j)(x) > theta (N+j) - 2`, so
`1 < z^(O - theta (N+j) + 2)` because `z > 1`. With `M = N + j`,
`z^O = (1+z)^M theta^O (1-theta)^(M-O)` since `1 + z = 1/(1 - theta)`, and
`(1+z) z^(-theta) = 2^h` by L980's Lemma 3. So each such `x` counts less than
`z^2 2^(hM) theta^O (1-theta)^(M-O)`; sum over `x` in `[1, V]`, a subset of
`[0, 2^(N+1))`. ∎

Hence the scalar condition

\[
 (E_\theta)\qquad \Psi(N+1, N+j) \le K\, 2^{1-j}
\]

gives `#G_(N+j)(V, V/3) <= 2 K z^2 V^h 2^(-j eta*)`, Step 3's bound without
its second term, and with `j = floor(epsilon N)` Steps 0 and 1 give every
exponent below `(1 + epsilon) eta*`. `(E_theta)` is a fixed-time statement
about the same random variable as (E): `Psi(N+1, N+j)` sums, over `e` in
`{0, 1}` and words `v` of length `N`, the weight
`theta^|v| (1-theta)^(N-|v|)` times the tilted mass of the parity vector of
length `j` of `y_v + e 3^|v|`. It asks only that the tilted law of
`y_v mod 2^j` not favour residues with heavy continuations, and it is exactly
what the Chernoff step consumes. The proof sums only over the `x` with
`O > theta (N+j) - 2`, whose first `N` bits have weight above
`theta (N+j) - j - 2`, the weights (E) quantifies; on them (E) bounds the sum
by `2K (2^(-j) + (N+1) theta^N)`, so (E) also bounds the count through this
step.

**Step 3b (held: the Fourier form and a duality with Syracuse characters).**
Write `e(t) = exp(2 pi i t)` and, for `l >= 1` and an integer `u`, let

\[
 m_l(u) = \sum_{x \bmod 2^l} \mu_\theta(x + 2^l \mathbb{Z}_2)\; e(u x / 2^l)
\]

be the Fourier coefficient of `mu_theta` at the frequency `u/2^l`. The
following are author-recorded.

*(i) Duality.* For a word `v` of length `l` with least residue `x_v`, L980's
Lemma 2 gives `3^|v| x_v = 2^l y_v - c_v` with
`0 <= c_v <= 2^(l-|v|) (3^|v| - 2^|v|)`. Hence

\[
 m_l(u) = \sum_{v \in \{0,1\}^l} \theta^{|v|}(1-\theta)^{l-|v|}\;
   e\Bigl(\frac{u\, y_v}{3^{|v|}}\Bigr)\,
   e\Bigl(-\frac{u\, c_v}{3^{|v|}\, 2^l}\Bigr),
 \qquad
 0 \le \frac{c_v}{3^{|v|}\, 2^l} < 2^{-|v|}.
\]

Since `y_v == c_v 2^(-l) (mod 3^|v|)`, the first factor is the additive
character at `u` of the Syracuse residue of `v`. In the notation of
[[../library/tao_2019_almost_all_orbits/proposition_1_17|Tao's
Proposition 1.17]] that residue is `F_K(a_1, ..., a_K) mod 3^K`, with
`K = |v|`, `a_m` the gap from the `m`-th odd step to the next and `a_K` the
gap from the last odd step to the end of the word. Under the tilt the gaps are
independent with `P(a) = theta (1-theta)^(a-1)` until the word ends. This is
Tao's `Geom(log_2 3)`, of mean `log_2 3`, the law at which the maps
`x -> (3x+1)/2^a` have zero logarithmic drift; his proposition concerns
`Geom(2)`. So at a small numerator `u`, `m_l(u)` is, up to a factor within
`2 pi |u| 2^(-|v|)` of `1` in each term, the characteristic function of a
Syracuse residue at the integer frequency `u`.

*(ii) Fourier bound.* For integers `1 <= L < M` and reals `U_l >= 1`,

\[
 \bigl|\Psi(L, M) - 2^{L-M}\bigr|
 \le \sum_{l=L+1}^{M} 2^{l-M} \Bigl( \bigl(1 + \tfrac12 \ln U_l\bigr) F_l(U_l) +
   \tfrac{|2\theta-1|}{\sqrt 2}\,
     \bigl(1 + (2\theta-1)^2\bigr)^{(l-1)/2}\, U_l^{-1/2} \Bigr),
\]

where `F_l(U)` is the largest `|m_l(u)|` over odd `u` with `|u| <= U`.
*Proof.* Expand the indicator of the residues below `2^L` in the characters of
`Z/2^M`. The trivial character gives `2^(L-M)`. A character of exact level `l`,
at the frequency `2^(M-l) u` with `u` odd, has coefficient `0` when `l <= L`
and of modulus at most `2^(-M) min(2^L, 2^(l-1)/|u|)` when `l > L`, and it
pairs with `mu_theta` to give `m_l(u)`. Bound the numerators `|u| <= U_l` by
`F_l(U_l)` and the sum of `1/u` over odd `u` in `[1, U]` by
`1 + (ln U)/2`. Bound the rest by Cauchy–Schwarz, with the sum of `1/u^2` over
odd `u > U` at most `1/U` for each sign, and Parseval's identity: the sum of
`|m_l(u)|^2` over odd `u mod 2^l` is `2^(l-1) s^(l-1) (2 theta - 1)^2`, where
`s = theta^2 + (1-theta)^2` and `2 s = 1 + (2 theta - 1)^2`. ∎

*(iii) Conditional.* Suppose that for some `a` in `(0, 1]`, `c > 0` and `C`,
at every level `l >= 1`,

\[
 (D_{a,c})\qquad |m_l(u)| \le C\, 2^{-c l}
 \quad \text{for every odd } u \text{ with } |u| \le 2^{a l},
\]

and put `c' = min(c, a/2 - lambda)`, where
`lambda = log_2 sqrt(1 + (2 theta - 1)^2) = 0.0478...`, assumed positive.
Taking `U_l = 2^(a l)` in (ii) gives
`|Psi(L, M) - 2^(L-M)| <= C'' (M+1) 2^(-c' M)` with
`C'' = (C + 1)/(1 - 2^(c'-1))`. So for each
`epsilon < min(c'/(1 - c'), 1/2)`, `(E_theta)` holds with `K = 2` and
`j = floor(epsilon N)` once `N` is large, and Steps 3a, 0 and 1 give every
exponent below `min(eta*/(1 - c'), 1.5 eta*)`. A bound of polylogarithmic
strength, `F_l(2^(a l)) <= C_B l^(-B)`, gives `(E_theta)` only for `j` up to
about `(B - 1) log_2 N`: a saving of a power of `log V` in `A(V)`, not of a
power of `V`.

*(iv) A slow family of frequencies.* `(D_(a,c))` cannot be asked of every
numerator. At the computed levels `8 <= l <= 20` the largest `|m_l(u)|` over
odd `u` sits at `u = +-3^k`, with `k` between `l/4` and `0.45 l`, and `l`
times it stays between `0.59` and `0.70` (Finite counts), while the root mean
square over odd
`u`, which by Parseval is `|2 theta - 1| s^((l-1)/2)`, decays like `0.731^l`.
For `k >= 1` the self-similarity
`mu_theta = (1 - theta) (x -> 2x)_* mu_theta + theta (x -> (2x-1)/3)_* mu_theta`,
which splits on the first parity bit, gives the exact recursion

\[
 m_l(3^k) = (1-\theta)\, m_{l-1}(3^k) +
   \theta\, e\bigl(-3^{k-1}/2^l\bigr)\, m_{l-1}(3^{k-1}),
\]

so the frequencies `3^k/2^l` feed only on each other. Expanded, `m_l(3^k)` is
an average over lattice paths that lower `l` by one at each step and `k` by
one with probability `theta`. Along them `log_2(3^k/2^l)` moves by `+1` or by
`1 - log_2 3`, a walk with zero drift because `theta log_2 3 = 1`, and the
phase factors stay within `2 pi 3^(k-1)/2^l` of `1` while `3^(k-1)` is small
against `2^l`. Cancellation enters only where a path reaches `k = 0`, where
division by `3` moves the frequency to a numerator of the order of `2^l`, or
where `3^(k-1)` grows comparable with `2^l`. This is a reading of the exact
recursion, not a proof of the observed `1/l`. The critical tilt that the
Chernoff step needs is what makes the drift zero, so the slow family is
intrinsic to the method. The interval's transform weighs `u = +-3^k` at level
`l` by at most `2^(l-1-M) 3^(-k)`. `(D_(a,c))` with `a` below about `0.7` asks
for decay only beneath the family's peak once `l` is large, and the computed
maxima over `|u| <= 2^(l/2)` fall from `0.075` at `l = 8` to `0.012` at
`l = 20`.

So the open link of Step 3 takes the form `(D_(a,c))` with `c' > 0`:
exponential decay, at numerators below `2^(a l)`, of the Fourier coefficients
of one self-similar measure; by (i), exponential decay of Syracuse
characteristic functions under `Geom(log_2 3)` at integer frequencies up to a
power of the modulus. Tao's Proposition 1.17 gives `n^(-A)` for `Geom(2)` at
the frequencies prime to `3`; the corpus holds no estimate with an exponential
rate.

**Step 4 (what `(K_kappa)` asks).** The integers below `2^N` fill the parity
classes of length `N` exactly once each, but only one class in
`2^((kappa-1)N)` of length `kappa N`. For a near-critical word `v`, with
`3^|v|` comparable to `2^N`, the value `y_v` satisfies
`y_v == c_v 2^(-N) (mod 3^|v|)` and `0 <= y_v < 2 * 3^|v|`, so it is fixed by
a 3-adic residue of `v`, while the parity bits after the first `N` are a
2-adic function of it. `(K_kappa)` says that these bits rarely continue a
near-critical walk. It is a joint 2-adic and 3-adic equidistribution
statement at full scale, not a statement about either digit system alone.

**Step 5 (why the known methods stall).** Terras's and Everett's exactness
ends at length `log_2 V`. The fine-scale mixing estimates for Syracuse
residues mod `3^n` in
[[../library/tao_2019_almost_all_orbits/_index|Tao (2019)]] and in
[[../library/mazur_2026_natural_density_log_time/theorem_1_2|Mazur's
fixed-target rate, whose saving is a power of log N_0]] save only powers of
`log V`, and they average over starts rather than bounding one orbit's
starts. By Step 3b(i) the first open link is itself a statement of their
kind, a characteristic function of a Syracuse residue at a fixed time, so what
they lack there is the rate. The L609 bootstrap and L980 both count parity
classes of a single length, and their ceiling is `eta*` (Barrier below).
[[../library/rozier_2017_lower_bound_hypothesis/hypothesis_2_3|Rozier's
Lower Bound Hypothesis]], a conjecture, is the extreme form of the gap: it
would put every start whose parity vector of length `M` has ones-ratio near
`theta` above about `2^(eta* M)`, beyond `V` once `M > log_2 V/eta*`, and
the paper's Lemma 3.1 derives the 3x+1 conjecture from it. The cycle-counting
analog is the Equidistribution Conjecture stated after Theorem 4.2 of
[[../library/lagarias_1990_rational_cycles/_index|Lagarias (1990)]], whose
proved part uses the same constant `H(log_3 2)`.

## Barrier: critical hovering

Every count that Lemma 1 of L980 makes available is a count of parity classes
of one length at most `log_2 V`. The classes that fail to descend by a
constant factor over `floor(log_2 V)` steps are those of weight at least about
`theta` times the length, and there are `V^(h + o(1))` of them. A length
`alpha log_2 V` with `alpha < 1` saves only `V^(alpha eta*)`, and lengths
above `log_2 V` are no longer counted exactly. So no choice of `W`, lengths or
iteration in Steps 0–1 fed only by such counts gives more than `eta*`. The
orbit shape that saturates the counts is a run that hovers near one scale `V`
with every window near the critical odd density `theta` and every value
distinct: it would use up to `V^(h + o(1))` values near `V`, and window
counting cannot rule it out. Excluding it means showing that integers below
`V` cannot keep near-critical parity behaviour past `log_2 V` steps, which is
`(K_kappa)`. This is a precise obstruction to single-length class counting.
It is not an obstruction to the target.

## Finite counts

[The probe](evidence/main.py) counts `F_k(N)`, the starts `x` in
`[2^(N-1), 2^N)` with `T^(kN)(x) >= 2^N/3`. These are the top dyadic block of
`G_(kN)(V, V/3)` at `V = 2^N`. It runs for `k = 1, ..., 4` and `8 <= N <= 24`.
Two rows of its output:

| N | F_1 | F_2 | F_3 | F_4 |
| --- | --- | --- | --- | --- |
| 20 | 112159 | 39590 | 15557 | 7046 |
| 24 | 1289715 | 462275 | 177119 | 63197 |

At `N = 24` the exponents `log_2 F_k/N` are `0.846`, `0.784`, `0.726` and
`0.664` to the printed digits. Each extra window lowers the exponent by about
`0.06`, against the `eta*` per window of `(K_kappa)`; at `k = 1` the gap to
`h = 0.9499...` is of the size of the factor `N^(-1/2)` in L980's remark on
Stirling's formula. They separate `(K_2)` from a world in which near-critical
windows chain freely, where `F_2` would track `F_1`.

The probe also computes the flatness ratio of condition (E): the largest
left side of (E) divided by `binomial(N, w) 2^(-j) + 1`, over the weights, the
two values of `e` and the residues that (E) quantifies. The exact ratios are
`3/2`, `152/103` and `88/73` at `j = 4` and `N = 16, 20, 24`, and `112/51`,
`512/223` and `320/133` at `j = 8`, all below `2.41`, consistent with the
fluctuations of classes of these sizes rather than a bias of one residue
class.

For Step 3a the probe computes `Psi` in interval arithmetic from exact weight
counts of the starts below `2^(N+1)`, for `N` in `{12, 16, 20, 22}`, and
checks Step 3a's bound against exact counts of `G_(N+j)(V, V/3)` at
`V = 2^N`, `3 * 2^(N-1)` and `2^(N+1) - 1`. Every computed
`2^(j-1) Psi(N+1, N+j)` with `2 <= j <= N/2` lies strictly between `0.98` and
`1`. The least is above `0.986`, at `N = 16` and `j = 8`, and the least at
`N = 22` is above `0.994`. So `(E_theta)` holds with `K = 1` at every computed
size, where (E)'s flatness ratios reach `2.41`. The deficit below the fair
value is not a law: at longer horizons `2^(M-L) Psi(L, M)` exceeds `1`, and
the probe pins `L = 9`, `M = 36`, where it is above `2.2`.

For Step 3b the probe computes `m_l(u)` at levels `l <= 20`, checks Parseval's
identity at every level, the duality (i) at levels `8` and `12`, and the
recursion of (iv) for `3^k < 2^(l-1)`, and prints the level maxima. Four rows:

| l | largest over odd u | at u | l times it | largest over odd u, at most 2^(l/2) in size |
| --- | --- | --- | --- | --- |
| 8 | 0.0746 | 9 | 0.597 | 0.0746 |
| 12 | 0.0572 | 81 | 0.686 | 0.0422 |
| 16 | 0.0409 | 2187 | 0.654 | 0.0282 |
| 20 | 0.0327 | -19683 | 0.655 | 0.0120 |

At every level from `8` to `20` the largest coefficient sits at a power of `3`
up to sign. The counts are calibration: they prove neither `(K_kappa)`, (E),
`(E_theta)` nor `(D_(a,c))` at any length.

## Attempts and post-mortem

**Progress on the sketch.** Step 3 narrows the weak form of the gap to
condition (E), a fixed-time flatness statement, with the implication proved.
Step 3a replaces (E) by `(E_theta)`, which (E) implies and which is exactly
the quantity the count consumes. Step 3b reduces `(E_theta)` to
`(D_(a,c))`, exponential Fourier decay of one self-similar measure at small
numerators, and identifies those coefficients with Syracuse characters under
the critical gap law. The implications are proved; none of the premises is.
No exponent beyond `eta*` is held.

**Attempt on `(K_2)`: partial windows.** Fix the first `N - j` parity bits.
The starts of that class below `2^N` form an arithmetic progression of
`2^j` terms, and `T^(N-j)` maps it affinely onto a progression of difference
`3^w`, `w` the weight of the fixed bits. The `2j` parity bits that follow are
then the parity classes of a progression mod `2^(2j)`, whose first `j` bits are
equidistributed and whose last `j` bits are the same question one scale down.
The reduction is self-similar and gains nothing without a new input.

**Attempt on (E): moving the last odd steps.** For words `v = u 0^e 1 0^d`
with `u` and `e + d` fixed, the Syracuse residue moves by an amount that
depends only on `d`: `y_v == Y_u + 2^(-(d+1)) (mod 3^|v|)`, with `Y_u` fixed by
`u`, since the last odd step at position `N - 1 - d` contributes
`2^(N-1-d) * 2^(-N)` to `c_v 2^(-N)`. Moving the last `r` odd steps translates
`y_v` by sums of `3^s 2^(-d_s)` mod `3^|v|`, `s < r`, independent of the rest
of the word. (E) would follow if the least residues of these translates
equidistributed mod `2^j`, with `r` and `j` small positive fractions of `N`.
That is a Fourier question about sums of `3^s 2^(-d_s)` reduced mod `3^|v|`
and then read mod `2^j`, a mixed-radix analog of the Syracuse characteristic
functions. With one moved step the families have geometric size and are far
too small; no bound was obtained for growing `r`.

**Attempt on (E): the Fourier route through Step 3a.** The bet targeted
`(E_theta)` with `j` a positive fraction of `N`, worth every exponent below
`(1 + epsilon) eta*`, by Fourier analysis of `mu_theta`. It produced Steps 3a
and 3b and stopped at `(D_(a,c))`, for two reasons. First, decay uniform in
the numerator is false at the computed levels: on the family `u = +-3^k` the
coefficients fall only like `1/l`, through the zero-drift recursion of
Step 3b(iv). A proof has to separate the small numerators from that family,
as `(D_(a,c))` does. Second, at the small numerators Step 3b(i) turns the
needed decay into exponential decay of Syracuse characteristic functions at
integer frequencies. The pairing device tried here fixes the sums of
consecutive gaps, so that the intermediate odd steps move independently, and
bounds the character by a product over the pairs of averages of
`e(u 2^(-b)/3^s)` over a short range of `b`. Each average is far from `1` only
where `u 2^(-b) mod 3^s` is not close to `0` at the scale of that range. An
exponential rate needs that at a positive proportion of the pairs along a
random path of `(s, b)`. That is an equidistribution statement for `u 2^(-b)`
modulo powers of `3` which the corpus does not hold; Proposition 1.17's rate
is `n^(-A)`. The moved-steps family above is the case of Step 3b(i) in which
only the last odd steps move, and it meets the same statement.

**What the attempts taught.** All three reduce the gap to equidistribution of
3-adically defined quantities read 2-adically, at full scale. Step 3b makes
this exact: past L980, the content of (E) is the decay of `m_l(u)` at small
`u`, and the duality identifies those coefficients with Syracuse characters.
Two findings bear on the next round. The critical tilt carries a slow family
of frequencies, `+-3^k/2^l`, intrinsic to the method and suppressed in `Psi`
by the interval's transform.
And `(E_theta)` holds with `K = 1` at every computed size, so the premise is
true where it can be computed; the obstacle is proof, not truth at small
scales. Retrying this angle needs no new arrangement of known estimates but a
new estimate: an exponential-rate form of Proposition 1.17 for
`Geom(log_2 3)`, at integer frequencies below a power of the modulus. A
polylogarithmic form, the strength of Proposition 1.17, would save only powers
of `log V` (Step 3b(iii)). The same carry family, the 2-adic numbers
`-c_v/3^|v|` read at an archimedean scale, carries
[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/_index|the
carry-flatness instrument's (DECAY) count, whose probes found uniform 2-adic
depth flatness false at near-critical fibers and whose Fourier leg also stops
at an exponential upgrade of Proposition 1.17]]; the two lines meet at that
estimate. A wholly different angle would bound `Psi` without Fourier
analysis, through the exact self-similar recursion of the interval masses,
whose sets become intervals cut by residue classes mod `3^k`; like the partial
windows, that recursion is self-similar and needs a contraction estimate the
corpus does not hold. Entropy-increase theorems for `x -> 3x` on
2-adically structured sets, the finite-scale relatives of Host's and
Hochman–Shmerkin's normality theorems, remain the other angle; they need
quantitative versions with power savings, which the corpus does not hold.

## Standing of the sketch

Held, author-recorded: Steps 0 and 1 (the arguments of L980(a)-(b)), the case
`kappa = 1`, which with them gives `eta*`, the implication of Step 3, the
bound of Step 3a, and the duality, Fourier bound and conditional of
Step 3b(i)-(iii). Open: `(K_kappa)` for every `kappa > 1`, any power saving
beyond `eta*`, condition (E) for `j` linear in `N`, `(E_theta)` for `j`
linear in `N`, and `(D_(a,c))` for any `a` and `c` with `c' > 0`.
Conditional: (E) or `(E_theta)` with `j = floor(eps N)` gives every exponent
below `(1 + eps) eta*`; `(D_(a,c))` gives every exponent below
`min(eta*/(1 - c'), 1.5 eta*)`; `(K_kappa)` gives every exponent below
`kappa eta*`. Observed only: `(E_theta)` with `K = 1` at the computed sizes,
and the slow family of Step 3b(iv). Not attempted here: the window-uniform
version for windows `[a, a + k)`, where Garcia–Tal's translation step blocks
the iteration.
