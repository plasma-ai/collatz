---
name: research/g2_divergence/occupation_exponent_l980
desc: |
  The occupation exponent of a divergent orbit, the largest eta with
  #{t : x_t <= V} = O(V^(1-eta)): L980 holds the effective bound
  eta* = 1 - H(log_3 2) for every V, and L13632 unconditionally reaches
  eta = 781/10000 (non-effective, via L13533 + L13609 + L13630/L13631,
  surpassing L13608's global Base-2 ceiling 0.0771 and L13583's 727/10000).
  L13584 and L13585 file effective Fourier/collision bridges; an
  unconditional effective exponent past eta* and eta >= 1/2 stay open.
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-12-07T12:19:40Z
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
and `A(V) = V^(o(1))`. Unconditionally (with a non-effective constant from
`L13533` and the Subspace theorem),
[[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632
(tier 0) proves `eta = 781/10000 = 0.0781` (`beta = 9219/10000`, window and
running-maximum exponent `10000/9219 > 13/12`, reciprocal convergence at
`s = 12/13`, `L12950` excursion slope `> 1/12`)]] by combining
[[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630
(Base-2 spectral transfer operator)]] and
[[theory/spine_potential/L13631_base3_spectral_transfer_operator/_index|L13631
(Base-3 spectral transfer operator)]] inside
[[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_index|L13609
(Base-3 dual integration)]], surpassing both
[[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583
(`eta = 727/10000`)]] and the global infinite-`b` Base-2 ceiling
`eta <= 0.0771` of
[[theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/_index|L13608]]
(within the separated Fourier–Hölder barrier `eta < 0.095318...` of
[[theory/spine_potential/L13607_separated_fourier_holder_occupation_wall/_index|L13607]]),
and improving
[[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531
clause (d) (tier 0, `beta = 0.94932`, non-effective)]] as well as the
conditional `L1162` ceiling `0.0709208...` below. For explicit constants valid
at every `V >= 1`, the best held value remains `eta* = 1 - H(log_3 2)` from
L980 (`C* = 9.0222...`);
[[theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/_index|L13584
(tier 0)]] and
[[theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/_index|L13585
(tier 0)]] establish self-contained effective bridges from `L^2`-energy,
tilt-free `Geom(log_2 3)` decay, phase-free two-copy collisions, or
exceptional-set Fourier decay.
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
divergent orbit takes distinct values. L980(a) is the case
`M = N = floor(log_2 V)`. There a start of `G_N(V, W)` has a parity weight `O`
with `3^(O+1) > W`, each parity class of length `N` holds at most two integers
up to `V`, and Terras's bijection counts the classes of each weight exactly.
So `#G_N(V, W)` is at most twice the sum of `binomial(N, O)` over the
`O <= N` with `3^(O+1) > W`. This is an upper bound for `G_N` and not a count
of it: at `(N, V, W) = (3, 15, 5)` the starts `1` and `9` have the same word
`101`, and only `9` lies in `G_N`.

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

**Step 3 (held, conditional: flat Syracuse values give `kappa = 1 + epsilon`).**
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
`2^(L-M)` is its fair value. For `N >= 4` and `1 <= j <= N/2`, without assuming
(E), for every `V` in `[2^N, 2^(N+1))`,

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
`y_v mod 2^j` not favor residues with heavy continuations, and it is exactly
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

Three reports continue Step 3b. They come from one outside work on this
sketch. They are not derived here and are not among the held items of
"Standing of the sketch". The programs of that work are not in the
repository.

*(v) A majorant form of (ii) and (iii).* *Report, not derived here.* A second
reader judged this bound correct after one repair, which follows the argument.
The reader did not audit the theorem on the Selberg majorant that the argument
cites, and proved the case `C = 1` in another way, given in (vii). For
integers `1 <= L < M` and an integer `C` with `1 <= C <= 2^L`,

\[
 \Psi(L, M) \le 2^{L-M}\Bigl(1 + \frac1C\Bigr)(1 + 2S),
 \qquad
 S = \sum_{l=1}^{M}\ \sum_{u} |m_l(u)| ,
\]

where the inner sum is over the odd `u` with `0 < u < C 2^(l-L)`.

*Argument.* Let `I` be the arc `[0, (2^L - 1)/2^M]` of the circle, of length
less than `2^(L-M)`, and put `D = C 2^(M-L) - 1`. The argument uses the Selberg
majorant of `I` of degree `D`: a trigonometric polynomial, the sum of
`s_k e(k x)` over `|k| <= D`, that is at least the indicator of `I`, with
`s_0 = |I| + 1/(D + 1)` and `|s_k| <= |I| + 1/(D + 1)` for every `k`. The
source takes these properties from the literature, cited from memory, and
names chapter 1 of Montgomery's *Ten Lectures*; the library holds no card for
them. Since `1/(D + 1) = 2^(L-M)/C`, every `|s_k|` is at most
`2^(L-M) (1 + 1/C)`. Evaluate the polynomial at `(x mod 2^M)/2^M` and integrate
against `mu_theta`. The result is at least `Psi(L, M)`. A frequency `k != 0`
has `|k| <= D < 2^M`, because `C <= 2^L`. So `k = 2^(M-l) u` with `u` odd and
`1 <= l <= M`, its integral is `m_l(u)`, and `|k| < C 2^(M-L)` reads
`|u| < C 2^(l-L)`. The two signs of `u` give the factor `2`, since `m_l(-u)` is
the conjugate of `m_l(u)`. ∎

*The repair.* The source states the bound for every integer `C >= 1`. For
`C > 2^L` the polynomial has frequencies that are non-zero multiples of `2^M`.
Their integrals are `1`, and they are not in `S`; at `L = 1`, `M = 3` and
`C = 3` the frequency `8` is one. So the argument above needs `C <= 2^L`. For
`C > 2^L` the second reader gets the same bound in another way: expand the
indicator of the residues below `2^L` on the residues modulo `2^M`. Each
coefficient has modulus at most `2^(L-M)`, and each non-zero residue is
`2^(M-l) u` with `u` odd and `0 < u < 2^l`, which is within the cutoff. So the
displayed bound holds for every integer `C >= 1`. The uses below take
`C <= 4`.

*Consequence for (iii).* Suppose `(D_(a,c))` holds for some `0 < a < 1` and
`0 < c < 1`, with a constant `C_0`. Take `L = N + 1`, `M = N + j` and `C = 1`,
with `j <= a N/(1 - a)`. A level `l` enters `S` only for `l >= N + 2`, through
the `2^(l-N-2)` odd `u` below `2^(l-N-1)`. These are at most `2^(a l)`, because
`(1 - a) l <= N + 1`. So

\[
 S \le C_0 \sum_{l=N+2}^{N+j} 2^{\,l-N-2-cl}
   \le \frac{C_0}{4\,(1 - 2^{c-1})}\; 2^{\,j - c(N+j)},
\]

which is bounded when `j <= c N/(1 - c)`. Hence `(E_theta)` holds with a
constant `K` at `j = floor(epsilon N)`, for every
`epsilon <= min(c/(1 - c), a/(1 - a), 1/2)`, and Steps 3a, 0 and 1 give every
exponent below `(1 + epsilon) eta*`. Against (iii), the condition
`a > 2 lambda` is not needed, and `c` takes the place of `c'`.

*What the count consumes.* Step 3a turns any bound
`Psi(N+1, N+j) <= 2^(-(h + delta) j + o(N))` at `j = floor(epsilon N)` into
the exponent `eta* + delta epsilon`. The fair value has `h + delta = 1`. Each
letter past the first `N + 1` has weight at most `theta`, so
`Psi(N+1, N+j) <= theta^(j-1)`, which has `log_2(1/theta) = 0.6644...` in the
place of `h + delta`. So a bound for `Psi` moves the occupation exponent only
when its rate per unit of `j` is above `h = 0.9499...`. A rate between
`0.6644...` and `h` gives nothing.

*(vi) The coefficients on a lattice.* *Report, not derived here.* A second
reader read these arguments and did not verify the path bound of 3 below or
the use of Ridout's theorem. Fix an odd `u`. For `j >= 0` and `k >= 0` let
`M_j(k)` be `m_j` at the numerator `u 3^(-k)`, with the inverse of `3` taken
modulo `2^j`, and for `K >= 0` put `phi(j, K) = (u 3^(-K) mod 2^j)/2^j`. So
`M_l(0) = m_l(u)` and `M_0(k) = 1`. Splitting on the first parity bit as in
(iv), at any numerator, gives the exact recursion

\[
 M_j(k) = (1-\theta)\, M_{j-1}(k) +
   \theta\, e\bigl(-\varphi(j, k+1)\bigr)\, M_{j-1}(k+1),
\]

and, modulo `1`, `phi(j-1, K) = 2 phi(j, K)` and `phi(j, K-1) = 3 phi(j, K)`.
Write `||y||` for the distance from `y` to the nearest integer. For `K >= 1`
the *depth* of the site `(j, K)` is `d(j, K) = -log_3 ||phi(j, K)||`. If `r` is
the residue of `u 3^(-K)` modulo `2^j` of least absolute value, then
`3^K r - 2^j t = u` for an integer `t`, and `3^d = 2^j/|r|`. The source checked
the recursion against enumeration at the levels `8` and `12`.

Fix `0 < eps < 1/6` and put
`q_eps = 1 - 2 theta (1 - theta)(1 - cos(pi eps))`, which is less than `1`.
Call `(j, k)` *good* when `j >= 2` and `||phi(j, k+1)|| >= eps`, and *bad*
otherwise. Define `g_j(k)` by `g_0(k) = 1`; at a bad site by one step of the
recursion without its phase,
`g_j(k) = (1 - theta) g_(j-1)(k) + theta g_(j-1)(k+1)`; and at a good site,
with `y = phi(j, k+1)`, by two steps,

\[
 g_j(k) = (1-\theta)^2\, g_{j-2}(k) +
   2\theta(1-\theta)\,|\cos \pi y|\; g_{j-2}(k+1) + \theta^2\, g_{j-2}(k+2).
\]

A *path* goes from a bad site to one of its two successors and from a good
site to one of its three, down to level `0`. Let `N_l(u)` be the least number
of good sites on a path from `(l, 0)`, and `D_max` the largest depth of a site
`(j, K)` with `2 <= j <= l` and `1 <= K <= l`.

1. For every `l >= 1`, `|m_l(u)| <= g_l(0) <= q_eps^(N_l(u))`.
2. Along consecutive bad sites of a path with `j >= 2`, the quantity
   `||phi(j, k+1)||` is multiplied by exactly `2` at a step that keeps `k`,
   and by exactly `2/3` at a step that raises `k`.
3. A run of consecutive bad sites with `j >= 2` has at most
   `W = ceil(log_2 3 (D_max - log_3(1/eps))) + 1` sites, and so `N_l(u)` is
   at least `floor((l - 1)/(W + 2))`.

*Arguments.* For 1, two steps of the recursion write `M_j(k)` as a combination
of `M_(j-2)(k)`, `M_(j-2)(k+1)` and `M_(j-2)(k+2)`. The coefficients have the
moduli `(1 - theta)^2`,
`theta (1 - theta) |e(-phi(j-1, k+1)) + e(-phi(j, k+1))|` and `theta^2`. Since
`phi(j-1, k+1) = 2y` modulo `1`, the middle one is
`theta (1 - theta) |1 + e(y)| = 2 theta (1 - theta) |cos(pi y)|`. Induction on
`j` gives `|M_j(k)| <= g_j(k)`. The three coefficients at a good site sum to
`1 - 2 theta (1 - theta)(1 - |cos(pi y)|)`, which is at most `q_eps`, and the
two at a bad site sum to `1`. So induction also gives `g_j(k) <= q_eps^n`,
with `n` the least number of good sites on a path from `(j, k)`.

For 2, let `(j, k)` be bad with `j >= 2`, so `||y|| < eps`. The step to
`(j-1, k)` replaces `y` by `2y` modulo `1`, and `||2y|| = 2 ||y||` because
`||y|| < 1/4`. The step to `(j-1, k+1)` replaces it by a `y''` with
`3 y'' = 2y` modulo `1`. If that site is bad too, `||y''|| < 1/6` gives
`||3 y''|| = 3 ||y''||`, so `||y''|| = (2/3) ||y||`.

For 3, let a run start at a site `(j_0, k_0)` with `||y|| = eps 3^(-d_0)`,
`d_0 > 0`, and follow it through `n_0` steps that keep `k` and `n_1` steps
that raise it. By 2 the last site has
`||y|| = eps 3^(-d_0 - n_1) 2^(n_0 + n_1)`, and it is bad only if
`(n_0 + n_1) log_3 2 < d_0 + n_1`. The source then uses that the site
`(j_0, k_0 + 1 + n_1)`, which is `n_1` rows above the first site in its
column, has the depth `log_3(1/eps) + d_0 + n_1`. That depth is at most
`D_max`, and the two inequalities give
`n_0 + n_1 < log_2 3 (D_max - log_3(1/eps))`. The source states the depth of
that site without an argument. One reason, written for this page: in the
argument for 2 the residues of least absolute value satisfy `r'' = r/3` as
integers at a step that raises `k`, since the two sides are congruent modulo
`2^(j-1)` and differ by less than `5 eps 2^(j-1)`, and `r' = r` at a step that
keeps `k`. So `3^(n_1)` divides the residue `r_0` of the first site, and
`r_0/3^(n_1)` is the residue of least absolute value of `u 3^(-(k_0+1+n_1))`
modulo `2^(j_0)`. The count of good sites is routine and is compressed here:
on a path a good site uses two levels and a bad site one, and at most `W` bad
sites with `j >= 2` come in a row. ∎

*Decay without a rate.* For a fixed odd `u` prime to `3`, `m_l(u)` tends to
`0` as `l` grows. The source derives this from 3 and from Ridout's theorem,
which it cites from memory and without a reference. The form used here is the
one that
[[../library/allouche_shallit_2003_automatic_sequences/_index|Allouche and
Shallit's book states without proof as its Theorem 13.5.1]]. Let `xi` be a
non-zero real algebraic number and `sigma, c_1, c_2, c_3 > 0`. Suppose
infinitely many fractions `p/q` have `|p/q - xi| <= c_1 |q|^(-sigma)`, where
`p = p' P` and `q = q' Q`, the integers `P` and `Q` are products of primes
from two fixed finite sets, and `0 < |p'| <= c_2 |p|^(sigma_1)` and
`0 < |q'| <= c_3 |q|^(sigma_2)` with `0 <= sigma_1, sigma_2 <= 1`. Then
`sigma <= sigma_1 + sigma_2`; the fractions need not be in lowest terms. The
card of that book records a check against the print for another theorem only.
Apply the theorem at `xi = 1` to the fractions `3^K r/(2^j t)` of the sites,
with the primes `3` and `2`. The relation `3^K r - 2^j t = u` gives
`|3^K r/(2^j t) - 1| = |u|/|2^j t|`, so `sigma = 1`. Here `t` is not `0`,
because `u` is prime to `3` and `K >= 1`. A site of depth `d` has
`|r| = 2^j 3^(-d)`, and `|t|` is `3^(K-d)` up to a bounded factor once
`2^j >= 2 |u|`. So `log |r| + log |t|` is `Lambda - d log 3 + O(1)`, where
`Lambda = j log 2 + (K - d) log 3` is the logarithm of each of `|3^K r|` and
`|2^j t|` up to `O(1)`, and `Lambda` tends to infinity with `j + K`. If
infinitely many sites had `d >= eps' (j + K)` for one `eps' > 0`, then
`d log 3 >= eps' Lambda`, and a subsequence of them would satisfy the
hypotheses with `sigma_1 + sigma_2 <= 1 - eps'/2`. The theorem excludes this.
So for every `eps' > 0`, `D_max <= 2 eps' l` for large `l`. By 3, `N_l(u)` is
then at least `1/(3.2 eps') - 1` for large `l`, and by 1 the upper limit of
`|m_l(u)|` is at most `q_eps^(1/(3.2 eps') - 1)`, for every `eps' > 0`. The
source states the step as a bound for the part of `X (X - u)` composed of `2`
and `3`, where `X = 3^K r`; the application to these fractions was written for
this page and has not been read by a second reader. The result has no rate,
is not effective, and gives nothing for `A(V)`.

*Two sites.* Let `(j, K)` and `(j', K')` be sites with `j' <= j` and
`K' >= K`, of depths `d` and `d'`, whose integers `X = 3^K r` differ. Then

\[
 2^{\,j-j'}\, 3^{-d} + 3^{\,K'-K-d'} \ge 1 .
\]

Both integers are `0` modulo `3^K` and `u` modulo `2^(j')`, so they differ by
at least `2^(j') 3^K`, and their absolute values are `2^j 3^(K-d)` and
`2^(j') 3^(K'-d')`. The sites of one run of bad sites share one integer.
Along a line `2^j 3^K = const`, the inequality keeps sites of depth at least
`d` with different integers about `d` rows apart. It gives no more: it allows
a positive share of deep sites.

*What (vi) gives.* At the computed sizes `D_max` is about `2 log_3 l` ("Finite
counts"). Even with `D_max = O(log l)` proved, which it is not, 3 gives at
best `|m_l(u)| <= exp(-c l/log l)`. An exponential rate needs the count that
"Attempts and post-mortem" describes.

*(vii) The open claim L1162 implies `(D_(a,c))`.* *Report, not derived here.*
A second reader judged this argument and repaired it. The statement and the
argument below are the repaired ones, and the three repairs are listed after
them.
[[theory/models_computation/tao_power_rate/L1162_uniform_odd_core_decay/_index|L1162
is the open claim of uniform twisted decay at odd integer cores]]. In its
notation, with other letters where this page has used them: `b_1, b_2, ...`
are independent with `P(b_i = b) = 2^(-b)` for `b >= 1`,
`B_j = b_1 + ... + b_j`, `X_n` is the sum of `3^(j-1) 2^(-B_j)` over `j <= n`,
modulo `3^n`, and `Phi_n(u, tau)` is the mean of
`exp(-2 pi i u X_n/3^n + i tau B_n)`. Put `rho = log_2 3 - 1` and
`nu_0 = -log rho/log 3 = 0.4880771320...`. L1162 says that some `C_1` and some
`0 <= nu < nu_0` have `|Phi_n(u, tau)| <= C_1 u^nu rho^n` for every `n >= 1`,
every positive odd `u` prime to `3` and every real `tau`. Its card writes
`a_i`, `A_j`, `kappa` and `kappa_0` for `b_i`, `B_j`, `nu` and `nu_0`.

*Statement.* Put `gamma = -log_2(2 (1 - theta)) = 0.4380326592...`,
`zeta = -log_2(1 - 2 theta/3) = 0.7874178016...` and
`Omega = theta/(3 - 4 theta) = 1.3247006966...`. Let `(C_1, nu)` be any pair
with `0 <= nu < nu_0` for which the bound of L1162 holds. Three things follow.

*(1)* For every `l >= 1` and every positive odd `u` prime to `3`,

\[
 |m_l(u)| \le (1-\theta)^l + 2 C_1\, l\, u^{\nu}\, \bigl(2(1-\theta)\bigr)^l +
   2\pi u\, \omega_l ,
 \qquad
 \omega_l = \Omega \Bigl( \bigl(1 - \tfrac{2\theta}{3}\bigr)^l - 2^{-l} \Bigr)
   \le 1.33 \cdot 2^{-0.787\, l} .
\]

*(2)* For every `l >= 1` and every odd integer `u`, with `3^k` the power of
`3` in `u` and `u' = |u|/3^k`,

\[
 |m_l(u)| \le \bigl(1 + 2 C_1\, l\, (u')^{\nu}\bigr)\, z^k\, \bigl(2(1-\theta)\bigr)^l +
   2\pi\, \Omega\, |u|\, \bigl(1 - \tfrac{2\theta}{3}\bigr)^l .
\]

So for every `0 < a <= 0.3` and every `0 < c < gamma - nu_0 a`, `(D_(a,c))`
holds at every level `l >= 1`, with the constant
`1 + 2 pi Omega + 2 C_1/(e ln 2 (gamma - nu_0 a - c))`. The choice
`c = 0.4379 - 0.4881 a` is allowed.

*(3)* Put `a* = gamma/(1 + nu_0) = 0.2943615286...`. For every real
`eta < eta*/(1 - a*) = 0.0709208395...` there is a constant `D_eta` with
`A(V) <= D_eta V^(1 - eta)` for every divergent positive orbit and every real
`V > 0`. Here `1/(1 - a*) = 1.4171562925...`. The exponent `eta*/(1 - a*)`
itself is not claimed.

*The duality in these variables.* Let `v` be a word of length `l` with its odd
letters at the positions `p_1 < ... < p_K`, counted from `0`, and put
`B_j = l - p_(K-j+1)` for `1 <= j <= K`. The differences `b_j = B_j - B_(j-1)`,
with `B_0 = 0`, are positive, and the words with `K` odd letters correspond
one to one to the lists `b_1, ..., b_K >= 1` with `B_K <= l`. This is the gap
list of (i) read backwards. In (i), `c_v` is the sum of `3^(j-1) 2^(l - B_j)`
over `j <= K`. So `y_v = X_K` modulo `3^K`, and `c_v/(3^K 2^l)` is
`w_v`, the sum of `3^(j-1-K) 2^(-B_j)` over `j <= K`. The identity of (i)
becomes

\[
 m_l(u) = (1-\theta)^l + \sum_{K=1}^{l} \theta^K (1-\theta)^{l-K}
   \sum_{B_K \le l} e\Bigl(\frac{u X_K}{3^K}\Bigr)\, e(-u\, w_v),
\]

the inner sum over the lists with `B_K <= l`, for every integer `u`.

*Argument for (1).* Put `c_K(B; u)` for the mean of `e(-u X_K/3^K)` on the
event `B_K = B`. Fourier inversion in `tau` over `[0, 2 pi]` gives
`|c_K(B; u)| <= C_1 u^nu rho^K`. A list with `B_K = B` has probability
`2^(-B)`, so the sum of `e(u X_K/3^K)` over those lists is `2^B` times the
conjugate of `c_K(B; u)`. Replace each factor `e(-u w_v)` by `1`. The cost is
at most `2 pi u w_v` for each word, and `2 pi u omega_l` in all, where
`omega_l` is the mean of `w_v` under `mu_theta`: the `i`-th odd letter of `v`,
at the position `p`, adds `3^(-i) 2^(p-l)` to `w_v`, a letter is odd with
probability `theta`, and the mean of `3^(-O)` over the `p` letters before it,
with `O` their number of odd letters, is `(1 - 2 theta/3)^p`. The geometric
series over `p < l` gives the closed form of `omega_l`, and the bound for it
holds because `Omega < 1.33` and `zeta > 0.787`. What is left of the sum is at
most

\[
 \sum_{K=1}^{l} \theta^K (1-\theta)^{l-K} \sum_{B=K}^{l} 2^B\, C_1 u^{\nu} \rho^K
 \le 2^{l+1} (1-\theta)^l\, C_1 u^{\nu} \sum_{K=1}^{l}
   \Bigl(\frac{\theta \rho}{1-\theta}\Bigr)^K ,
\]

and `theta rho = 1 - theta`, because `theta log_2 3 = 1`. So the last sum is
`l`. ∎

*Argument for (2).* A negative `u` gives the conjugate, so let `u = 3^k u'` be
positive. The splitting of (iv) on the first parity bit, at a numerator
`3 u_1`, reads
`m_l(3 u_1) = (1 - theta) m_(l-1)(3 u_1) + theta e(-u_1/2^l) m_(l-1)(u_1)`,
with a phase of modulus `1`. Let `t_k` be the number of letters of a
`theta`-Bernoulli word up to and with its `k`-th odd letter, with `t_0 = 0`.
Iterating the splitting until that letter, or down to the level `0`, gives

\[
 |m_l(3^k u')| \le
   \mathbb{E}\bigl[\, |m_{l-t_k}(u')| \,;\ t_k \le l \,\bigr] + \Pr(t_k > l) .
\]

On the event `t_k <= l` use (1) at the level `n = l - t_k`, which also holds
at `n = 0`, with `(1 - theta)^n <= (2 (1 - theta))^n`,
`omega_n <= Omega (1 - 2 theta/3)^n` and `n <= l`. On the event `t_k > l` use
`1 <= (2 (1 - theta))^(l - t_k)`. Together,

\[
 |m_l(3^k u')| \le \bigl(1 + 2 C_1 l (u')^{\nu}\bigr)\,
   \bigl(2(1-\theta)\bigr)^l\, \mathbb{E}\bigl[\bigl(2(1-\theta)\bigr)^{-t_k}\bigr] +
   2\pi\, \Omega\, u'\, \bigl(1 - \tfrac{2\theta}{3}\bigr)^l\,
   \mathbb{E}\bigl[\bigl(1 - \tfrac{2\theta}{3}\bigr)^{-t_k}\bigr] .
\]

A gap between odd letters has length `i` with probability
`theta (1 - theta)^(i-1)`. So for `x > 1 - theta` the mean of `x^(-t_k)` is
`(theta/(x - 1 + theta))^k`. At `x = 2 (1 - theta)` this is
`z^k = (3^k)^(nu_0)`, and at `x = 1 - 2 theta/3` it is `3^k`. This is (2). For
the numerators `|u| <= 2^(a l)`, `z^k (u')^nu <= |u|^(nu_0)`, and for
`a <= 0.3`, `zeta - a >= gamma - nu_0 a`. So
`|m_l(u)| <= (1 + 2 C_1 l + 2 pi Omega) 2^(-(gamma - nu_0 a) l)`, and
`l 2^(-x l) <= 1/(e x ln 2)` at `x = gamma - nu_0 a - c` gives the constant of
`(D_(a,c))`. ∎

*The interval estimate at `C = 1`, without the majorant.* Clause (3) needs (v)
at `C = 1` only, and the second reader proved that case without the theorem on
the Selberg majorant. For `1 <= L < M` put `D = 2^(M-L)`, let
`t_0 = (2^L - 1)/2^(M+1)` be the midpoint of the arc `I` of (v), and put
`d_r = cos(pi (r - (D - 1)/2)/D)` for `0 <= r < D`. Let `P(t)` be the sum of
`d_r e(r (t - t_0))` over `r`. On `I`, `|t - t_0| < 1/(2D)`. The product
`e(-(D - 1)(t - t_0)/2) P(t)` has the modulus of `P(t)`, and its real part is
the sum of `d_r cos(2 pi (r - (D - 1)/2)(t - t_0))`. On `I` each cosine is at
least `d_r`, which is positive. So on `I`, `|P(t)|` is at least the sum of the
`d_r^2`, which is `D/2` because the `D`-th roots of unity sum to `0`. Hence
`Q = |P|^2/(D/2)^2` is a trigonometric polynomial of degree `D - 1` that is
nowhere negative and is at least `1` on `I`. Its mean is `2/D`, and each of
its coefficients has modulus at most its mean. Integrating `Q` at
`(x mod 2^M)/2^M` against `mu_theta`, as in (v), gives
`Psi(L, M) <= 2 * 2^(L-M) (1 + 2S)`, with `S` the sum of (v) at `C = 1`. ∎

*Argument for (3).* Take `0 < a = c < a*`, so that `c < gamma - nu_0 a`, and
`epsilon = a/(1 - a)`, which is below `1/2`. By (2), `(D_(a,c))` holds with a
constant `C_0`. By the interval estimate and the computation of (v),
`(E_theta)` holds at `j = floor(epsilon N)`, when `j >= 1`, with
`K = 2 + C_0/(1 - 2^(c-1))`. Step 3a then gives
`#G_(N+j)(V, V/3) <= 2 K z^2 V^h 2^(-j eta*)`, and Steps 0 and 1 give
`A(V) <= D_eta V^(1 - eta)` at `eta = (1 + epsilon) eta*`. The second reader
wrote the constant out. With `beta = 1 - (1 + epsilon) eta*` and
`N_0 = max(4, ceil(1/epsilon))`, one may take `D_eta = B'/(1 - 3^(-beta))`,
where `B'` is the larger of `2^(N_0 (1 - beta))` and
`2 K z^2 2^((1 + epsilon) eta*)`. As `a` tends to `a*`, `(1 + epsilon) eta*`
tends to `eta*/(1 - a*)` from below. ∎

*The three repairs.* The source and the statement above differ in three
places.

- *Printed equalities between decimals.* The source prints
  `2 (1 - theta) = 2^(-0.4379)`, and for the waiting time a mean equal to
  `(3^k)^0.4881` at the exponent `0.4379`. These are not equalities. Exactly,
  `2 (1 - theta) = 2^(-gamma)`, which is below `2^(-0.4379)`, and the mean of
  `2^(gamma t_k)` is `(3^k)^(nu_0)`. The source's `0.294`, `1.417` and
  `0.0709` are rounded in different directions; the exact values are in (3).
- *The stopped walk.* The source bounds `|m_l(3^k u')|` by the mean of
  `|m_(l - t_k)(u')|` over all words, plus the probability that `t_k > l`, so
  that a negative level appears. The mean is taken on `t_k <= l` only. On
  that event the bound used at the shortened level is (1), which holds for
  every numerator, and not the window of `(D_(a,c))`: the numerator `u'` can
  lie outside the window of the shortened level. At `l = 17` and `u = 15` the
  word of `x = 2^13` has its first odd letter as its fourteenth letter, and
  the numerator `5` is left at the level `3`.
- *The frequency range of the interval estimate.* As the source states (v),
  for every cutoff `C`, its argument misses the frequencies that are non-zero
  multiples of `2^M`. At `L = 1`, `M = 3` and `C = 3` the frequency `8` is
  one. The repair is given in (v). Clause (3) uses `C = 1`, which has the
  separate proof above.

*What the second reader checked.* Each step above was read and recomputed,
with programs of the reader's own and no program of the source. By exact
integer arithmetic, on every residue and one positive lift of it at every
level `1 <= l <= 19`: the iterates, the word of each residue, the affine cap,
the identity of the duality, the number of lists at each height `B_K`, and the
mean of `w_v`. The reader also checked 22 positive lifts at the length `1537`.
At `l = 17` and `u = 1, 5, 7, 31`: the largest `|c_K(B; u)|/rho^K` over all
`1 <= K <= B <= 17` is below `0.877`, and with that finite input the steps of
the argument for (1), and (1) itself, hold against direct sums. The stopped
splitting of (2) was checked on all `2^18` words at `k = 4`. The interval
estimate was checked against exact masses at `(L, M) = (15, 23)` and
`(22, 27)`, and Step 3a on all `2^26` starts at `N = 25`. Certified values of
`|m_l(u)|` were computed at the levels `1217` and `1231` for
`u = 1, 5, 7, 11`, at `449` for two large numerators prime to `3`, and at
`320` for four powers of `3` and for `5 * 3^35`. For `u = 1`, the largest
`log_2` of the ratio of `|m_l(1)|` to `(l + 1) 2^(-0.4379 l)` lies between
`-2.49524` and `-2.49523` for `l <= 50`, at `l = 1`, and between `-29.28987`
and `-29.28986` for `800 <= l <= 1200`, at `l = 821`. The reader also ran the
argument on objects it must not exclude: the cycle `1 <-> 2`, the cycles of
`3x - 1`, the map `5x + 1`, a map whose residues do not correspond to parity
words, and the models of L1163, L1156, L1158 and L1179. For each it names the
hypothesis that fails, or checks that the identity holds.

*What the second reader did not check.* L1162 itself: no finite computation
verifies it. The theorem on the Selberg majorant that (v) cites: the reader
did not audit it, and the case `C = 1` has the separate proof above. The path
bound and the use of Ridout's theorem in (vi): the reader read them and did
not verify them. The tables of "Reported counts at larger sizes": the reader
did not reproduce them.

*What this says, and what it does not.* L1162 implies `(D_(a,c))` for the
critically tilted measure `mu_theta`, with no twist. The argument uses the
lists of every pair `(K, B_K)` with `K <= B_K <= l`, with the weights
`theta^K (1 - theta)^(l-K)`; it does not use one fiber of L1162. Its inputs
from the corpus are L1162, which is open, as the hypothesis, and
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980
(tier 0) for the parity bijection, the affine cap, the entropy identity and
the charging of the times of an orbit]]. Steps 3a, 0 and 1 of this page are
author-recorded. Not claimed: the converse; that `(D_(a,c))` asks strictly
less than L1162; any decay, or any occupation exponent beyond `eta*`, without
L1162; and the exponent `eta*/(1 - a*)` itself. The held (iii) would give a
smaller exponent, because of its cutoff term. The number `gamma` is equal to
the lower end `0.43803...` that
[[theory/models_computation/tao_power_rate/L1167_joint_fourier_rate_ceiling/_index|L1167
(tier 0) forces for the core exponent of L1162]]: both are
`log_2(log_2 3/(2 (log_2 3 - 1)))`. L1167 gives a necessary condition and is a
comparison only.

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
analog is the Equidistribution Conjecture stated in Section 4 before Theorems
4.1-4.2 of [[../library/lagarias_1990_rational_cycles/_index|Lagarias (1990)]],
whose proved part uses the same constant `H(log_3 2)`.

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
`V` cannot keep near-critical parity behavior past `log_2 V` steps, which is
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

**Reported counts at larger sizes.** The figures of this part come from the
outside work behind Step 3b(v)-(vii). They were computed in ball arithmetic by
programs that are not in the repository, and they were not rerun. They prove
no asymptotic statement.

*`(E_theta)` at `N = 60` and `N = 100`.* With Step 3b(v) at `C = 4` and
`j = 8`, the sum `S` has 511 coefficients and is `9.7e-8` at `N = 60` and
`1.7e-13` at `N = 100`. So `2^(j-1) Psi(N+1, N+j) <= 1.25 (1 + 2S)`, which is
below `1.2500003`: `(E_theta)` holds with `K < 1.2500003` at these two sizes
and this `j`. The probe of this page has `K = 1` for `N <= 22`. The outside
work also compared the bound of (v) with exact values of `Psi` at
`(L, M) = (8, 12), (10, 14), (12, 18), (14, 20)` and `C = 1, 2, 4`: it holds
in the twelve cases, with the bound between `1.81` and `3.43` times the fair
value and `Psi` between `0.965` and `1.001` times it.

*The rate of `m_l(u)` at small numerators.* Each entry is `-log_2 |m_l(u)|/l`.
The last column is the slope of `-log_2 |m_l(u)|` between `l/2` and `l` at the
largest size of the row.

| u | l = 50 | 100 | 200 | 400 | 800 | 1200 | slope |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0.4943 | 0.4985 | 0.4813 | 0.4716 | 0.4689 | 0.4690 | 0.4645 |
| 5 | 0.5294 | 0.5004 | 0.4638 | 0.4819 | 0.4695 | | 0.4630 |
| 7 | 0.5000 | 0.4914 | 0.5036 | 0.4646 | 0.4768 | | 0.4642 |
| 11 | 0.5194 | 0.5116 | 0.4748 | 0.4809 | 0.4691 | | 0.4629 |

The rate settles between `0.464` and `0.469`. That is above the rate
`0.4521...` of the root mean square over all odd numerators (Step 3b(iv)):
`log_2 |m_j(1)| + 0.4522 j` lies between `-27.8` and `-7.9` for
`600 <= j <= 1200`. So `m_l(1)` is exponentially smaller than the root mean
square, and the mean square is carried by rare large coefficients. It is also
above the rate `gamma = 0.4380...` that L1162 would give by Step 3b(vii): the
ratio of `|m_l(1)|` to `(l + 1) 2^(-0.4379 l)` is at most `2^(-2.5)` for
`l <= 50` and falls to `2^(-29)` for `800 <= l <= 1200`, and the numerators
`5`, `7` and `11` behave alike. So the consequence of L1162 for this measure
holds at every computed size, with a margin of about `0.03` bits per level.

*The slow family at larger levels, and a Hölder envelope.* One run at
`u = 3^504` and `l = 800` gives `m_j(3^k)` for every `j <= 296` and every `k`.
The second row is `j` times the largest `|m_j(3^k)|` over `k`; the largest
sits at `j - k log_2 3` about `1.1 sqrt(j)`. The third row is `log_2` of the
largest ratio of `|m_j(3^k)|` to `0.6 (3^k/2^j)^0.4522`, and the fourth says
where it is attained.

| j | 25 | 50 | 100 | 150 | 200 | 250 | 296 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| j times the largest coefficient | 0.609 | 0.512 | 0.464 | 0.454 | 0.447 | 0.446 | 0.443 |
| log_2 of the largest ratio | -0.60 | -0.13 | 1.66 | 3.56 | 5.52 | 7.52 | 9.38 |
| at `1 - k log_2 3/j` | 1.00 | 0.37 | 0.29 | 0.26 | 0.25 | 0.23 | 0.23 |

So the family of Step 3b(iv) keeps its decay like `1/j` to the level `296`.
An envelope `|m_l(u)| <= C (|u|/2^l)^0.4522` for every odd `u`, with the rate
of the root mean square, is exceeded on this family at the prefactor `0.6`:
the ratio grows by about `0.04` bits per level, and at `3^k` near `2^(j/2)`
and `j = 296` it is already about `2^2.1`. A second reader certified two such
excesses at the level `320`, at `3^100` and `3^155`. Finite values do not
decide the envelope with an arbitrary constant; if the growth continues, no
constant serves. The growth does not show for `l <= 25`. For numerators prime to
`3` that work found no violation: six numerators chosen to start inside a deep
site, at `l = 200` and `400`, gain at most `2^24` over `m_l(1)` and stay
`2^11` to `2^17.5` below the envelope.

*Depths on the lattice of Step 3b(vi), at `eps = 1/8`.* `D_max`, the longest
run of bad sites, the least number `N` of good sites on a path, and the rates
`-log_2(.)/l` of the majorant `g_l(0)` and of `q_eps^N`.

| u | l | `D_max` | `2 log_3 l` | longest run | N | rate of `g_l(0)` | rate of `q_eps^N` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 250 | 8.45 | 10.05 | 11 | 54 | 0.1465 | 0.0112 |
| 1 | 500 | 11.35 | 11.31 | 15 | 114 | 0.1409 | 0.0119 |
| 1 | 1000 | 11.35 | 12.58 | 15 | 225 | 0.1422 | 0.0117 |
| 1 | 2000 | 11.71 | 13.84 | 16 | 434 | 0.1418 | 0.0113 |
| 5 | 1000 | 11.40 | 12.58 | 16 | 213 | 0.1408 | 0.0111 |
| 7 | 1000 | 12.06 | 12.58 | 17 | 224 | 0.1405 | 0.0117 |

Among the sites that paths from `(l, 0)` can reach, the share of depth at
least `b` is within 12 percent of `2 * 3^(-b)` for `b <= 5` at `l >= 500`. So
at every computed size even the worst path meets a good site about every
`4.5` steps. This is observed to `l = 2000` and says nothing beyond that
size. The same work checked the inequalities
`|m_l(u)| <= g_l(0) <= q_eps^N` in 21 cases, at the numerators
`1, 5, 7, 11, 13, 9, 27` and `l = 16, 32, 48`.

## Attempts and post-mortem

**Progress on the sketch.** Step 3 narrows the weak form of the gap to
condition (E), a fixed-time flatness statement, with the implication proved.
Step 3a replaces (E) by `(E_theta)`, which (E) implies and which is exactly
the quantity the count consumes. Step 3b reduces `(E_theta)` to
`(D_(a,c))`, exponential Fourier decay of one self-similar measure at small
numerators, and identifies those coefficients with Syracuse characters under
the critical gap law. Through an independent multi-order dual-spectral joint-projection
route (`L13533` + `L13609` + `L13630`/`L13631`),
[[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632
(tier 0) establishes `eta = 781/10000 = 0.0781` (`beta = 9219/10000`)
unconditionally with a non-effective constant]], improving
[[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583
(`eta = 727/10000`)]], breaking `L13608`'s global infinite-`b` Base-2 ceiling
`0.0771`, and surpassing the conditional `L1162` ceiling `0.0709208...` of
Step 3b(vii) (while separated Fourier–Hölder architectures remain capped
below `0.095318...` by `L13607`). On the effective
Fourier route,
[[theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/_index|L13584
(tier 0)]] replaces the Selberg majorant with a self-contained Fejer majorant,
extends the bridge to small-frequency `L^2`-energy and tilt-free
`Geom(log_2 3)` `L^2`-energy at any positive rate and any finite frequency
exponent (compatible with `L1167`), and proves exact `Geom(log_2 3)` filter
dissipation and a paired-cosine positive majorant;
[[theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/_index|L13585
(tier 0)]] adds the phase-free two-copy `Geom(log_2 3)` collision bridge and
the exceptional-set Fourier bridge. No unconditional *effective* exponent
beyond `eta*` is held, and `eta >= 1/2` remains open.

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

**Reported attempt on `(D_(a,c))`: a positive majorant on the lattice.**
*Report, not derived here.* No second reader has judged it. The attempt is
Step 3b(vi). It targeted `(D_(a,c))` at a fixed numerator, first `u = 1`, by
a positive majorant that contracts at every site whose phase is at least `eps`
from the integers. It reduces the decay to a statement about the depths
`d(j, K)`: on all but a share `2^(-c l)` of the paths from `(l, 0)`, a positive
proportion of the sites are good. A run of bad sites has one integer `X` and
at most about `1.585 d` sites when its depth is `d`, and the site after a run
is good. So the statement fails only if deep sites are packed along the path.
*The quantity with no bound* is a count. For one fixed depth `d`, take the
sites on the line `2^j 3^K = 2^l 3^d` with `K <= theta l`, and count those of
depth at least `d`: the `K` for which the residue of `u 3^(-K)` modulo `2^j`
has its top `1.585 d` binary digits equal. The fair value is `2 * 3^(-d)` for
each site. The inequality for two sites in Step 3b(vi) is the only bound
obtained, and it allows a positive share of such sites. The attempt needs any
constant factor below that, at one depth, in a form that holds along almost
every path. Ridout's theorem bounds the depth of one site and not the number
of deep sites. On the 3-adic side of the same estimate,
[[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/_index|L1151
(tier 0) bounds the total depth of a fixed number of black-triangle
crossings]], and
[[theory/models_computation/tao_power_rate/L1152_sparse_crossing_budget/_index|L1152,
which is open, is the budget for a number of crossings that grows linearly]].
The attempt stops where the Fourier route above stops. By Step 3b(vii) the
estimate it needs follows from the open claim L1162, and the corpus has no
proof of either.

Two more findings of the same work, reported and not derived here. First, an
envelope `|m_l(u)| <= C (|u|/2^l)^gamma'` with one exponent for every odd `u`
is in doubt at the rate of the root mean square: on `u = 3^k` the computed
ratio grows with the level ("Finite counts"), and finite values do not decide
it. If the growth continues, an envelope of this kind has to be restricted to
numerators prime to `3`, or to carry a factor that grows with the power of
`3` in `u`. Second, a certificate that checks a
contraction inequality block by block on a finite quotient, the phases read
modulo `3^q` together with real intervals, cannot certify decay. Where the
known ternary digits are zero and the real coordinate is near `0`, the block
operator is the Markov operator of the zero-drift walk of Step 3b(iv), with no
phase and spectral radius `1`, and every cell reaches such a cell in boundedly
many steps. The source gives this as an argument below the standard of a
proof. It is the counterpart on this side of
[[theory/models_computation/tao_power_rate/L1156_finite_profile_potential_obstruction/_index|L1156
(tier 0), which excludes potentials built from a finite valuation profile for
the 3-adic estimate]].

## Standing of the sketch

Held, author-recorded (tier 0): Steps 0 and 1 (the arguments of L980(a)-(b)),
the case `kappa = 1`, which with them gives `eta*`, the implication of Step 3,
the bound of Step 3a, the duality, Fourier bound and conditional of
Step 3b(i)-(iii), the unconditional non-effective exponent `eta = 781/10000`
(`beta = 9219/10000`) in
[[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]]
(via
[[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_index|L13609]],
[[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630]],
and
[[theory/spine_potential/L13631_base3_spectral_transfer_operator/_index|L13631]],
surpassing
[[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583]]'s
`727/10000` and
[[theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/_index|L13608]]'s
Base-2 ceiling `0.0771`), the separated Fourier–Hölder barrier `0.095318...` in
[[theory/spine_potential/L13607_separated_fourier_holder_occupation_wall/_index|L13607]],
the self-contained Fejer
majorant, `L^2`-energy, and tilt-free `Geom(log_2 3)` bridges with `L1167`
compatibility in
[[theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/_index|L13584]],
and the phase-free two-copy collision and exceptional-set Fourier bridges in
[[theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/_index|L13585]].
Open: an *effective* exponent strictly above `eta*` (valid with explicit
constants at every `V >= 1`), any unconditional exponent near `eta >= 1/2` or
beyond the `L13607` separated Fourier–Hölder barrier (`eta < 0.095318...`),
`(K_kappa)` for every `kappa > 1`, condition (E) for `j` linear in `N`,
`(E_theta)` for `j` linear in `N`, `(D_(a,c))` for any `a, c > 0`, and the
effective inputs of `L13584` and `L13585`.
Conditional: (E) or `(E_theta)` with `j = floor(epsilon N)` gives every
effective exponent below `(1 + epsilon) eta*`; `(D_(a,c))` or `(L2_(a,beta))`
gives explicit effective exponents via `L13584`; tilt-free `Geom(log_2 3)`
`L^2`-energy decay (`L13584`), two-copy collision decay (`L13585`), or
exceptional-set decay (`L13585`) each gives an effective exponent strictly
above `eta*`; `(K_kappa)` gives every exponent below `kappa eta*`. Observed
only: `(E_theta)` with `K = 1` at the computed sizes, and the slow family of
Step 3b(iv). Not attempted here: the window-uniform version for windows
`[a, a + k)`, where Garcia–Tal's translation step blocks the iteration.

Reported, not derived here. Step 3b(vii), that the open claim L1162 implies
`(D_(a,c))` for `a <= 0.3` and every effective exponent below
`eta*/(1 - a*) = 0.0709208395...`, was judged and repaired by a second reader,
who also proved the interval estimate it needs (`L13583` surpasses this
ceiling unconditionally with a non-effective constant, and `L13584` replaces
the Selberg majorant of Step 3b(v) with a self-contained Fejer majorant). The
lattice bound of Step 3b(vi) and the decay without a rate at a fixed numerator
prime to `3` were read by that reader and not verified. The figures of
"Reported counts at larger sizes" were not rerun. L1162 remains open, and no
unconditional effective exponent beyond `eta*` is held.
