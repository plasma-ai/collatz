---
name: research/g2_divergence/occupation_exponent_l980
desc: |
  The attack on the occupation exponent of a divergent orbit, the
  largest eta with #{t : x_t <= V} = O(V^(1-eta)): L980 holds
  eta* = 1 - H(log_3 2) = 0.0500444... for every V, and single-length
  parity-class counts stop there. The open link is a power saving for
  starts that fail to descend over kappa log_2 V steps, worth
  kappa eta*; flatness of Syracuse values mod 2^(eps N) would give
  (1 + eps) eta*. Author-recorded sketch with finite counts; no tier.
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-11-03T18:05:12Z
---

# research/g2_divergence/occupation_exponent_l980

[[research/g2_divergence/_index|..]]

[[research/g2_divergence/occupation_exponent_l980/evidence/_index|evidence/]]: The multi-window probe: exact counts of the starts in [2^(N-1), 2^N)
whose iterate after k windows of N steps is at least 2^N/3, for
k <= 4 and N <= 24, with a plain-integer recount, an overflow guard and
pinned witness rows. Calibration for the open link, not a proof.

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
starts. The L609 bootstrap and L980 both count parity classes of a single
length, and their ceiling is `eta*` (Barrier below).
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
class. The counts are calibration: they prove neither `(K_kappa)` nor (E) at
any length.

## Attempts and post-mortem

**This round's progress.** Step 3 narrows the weak form of the gap to
condition (E), a fixed-time flatness statement, with the implication proved.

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

**What the attempts taught.** Both reduce the gap to digit equidistribution
of 3-adically defined integers read 2-adically, at full scale, and Step 3
shows that the first increment past `eta*` needs only the fixed-time form (E).
The moved-steps attack is the nearest retry, with `r` growing like a small
multiple of `N` and Fourier analysis mod `2^j` of the translates. A wholly
different angle would bring in entropy-increase theorems for `x -> 3x` on
2-adically structured sets, the finite-scale relatives of Host's and
Hochman–Shmerkin's normality theorems; that needs quantitative versions with
power savings, which the corpus does not hold.

## Standing of the sketch

Held, author-recorded: Steps 0 and 1 (the arguments of L980(a)-(b)), the case
`kappa = 1`, which with them gives `eta*`, and the implication of Step 3.
Open: `(K_kappa)` for every `kappa > 1`, any power saving beyond `eta*`, and
condition (E) for `j` linear in `N`. Conditional: (E) with `j = floor(eps N)`
gives every exponent below `(1 + eps) eta*`, and `(K_kappa)` gives every
exponent below `kappa eta*`. Not attempted here: the window-uniform version for
windows `[a, a + k)`, where Garcia–Tal's translation step blocks the
iteration.
