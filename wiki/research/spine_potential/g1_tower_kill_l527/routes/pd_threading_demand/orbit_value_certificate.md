---
name: research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/orbit_value_certificate
title: The orbit-value form of the seed certificate
desc: |
  The kernel certificate equals 2^(L+1) times an integer combination of
  the realizer's own odd-step values. Divisibility of those values by
  the even steps already taken adds E_(L-s) bits of 2-adic precision,
  and a product formula bounds the real side by N(t_L+1). The seed
  floor then needs no sparsity, density or gap hypothesis. A short
  nonzero vector is still missing; a two-level coupling of exceptional
  seeds restates the target.
tags: []
sources: []
created: 2026-10-21T09:54:00Z
updated: 2026-10-21T09:54:00Z
---

# The orbit-value form of the seed certificate

***

This page rewrites the
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/siegel_lattice_certificate|kernel
certificate of the pd-threading sketch]] in terms of the values of the
orbit that realizes the word. The rewriting is an exact identity. It
adds 2-adic precision from the actual carry rule. It also replaces the
coefficient-growth term of Lemma 1 there by a logarithmic factor. As a
result the conditional exclusion holds for every positive realizer of
every word that is not eventually periodic. It needs no hypothesis on
sparsity, even density or even gaps. The open step is unchanged: a
short lattice vector whose certificate is nonzero. The page also shows
that a proposed coupling of exceptional seeds at two levels restates
that step, and it records a finite screen at slack one.

The statements are author-recorded arguments by Plasma AI, tier 0. No
L527 conclusion is claimed.

## The orbit-value series

Use the conventions of the certificate page: the shortcut map in the
coordinate `y = x + 1`, so that an odd step is `y -> 3y/2` and an even
step is `y -> (y+1)/2`; the seed `N = y_0`; `E_n`, the number of even
steps with at most `n` earlier odd steps; and

    f(q) = sum_n c_n q^n,    c_n = 2^(E_n) - 2^(E_(n-1)),    E_(-1) = 0.

Number the odd steps from `0`. The odd step with `n` earlier odd steps
occurs at time `t_n = n + E_n`; write `Y_n = y_(t_n)`. Since `x_(t_n)`
is odd, `Y_n` is even. Define

    W_n = 2^(E_n) Y_n / 2,    W(q) = sum_n W_n q^n.

Here a realizer is an integer seed `N = y_0` that follows the word. A
positive realizer has `x_0 = N - 1 > 0`, hence `N >= 2`.

**Lemma O1 (orbit-value series, proved).** For a realizer with seed `N`:

1. `W_n` is an integer divisible by `2^(E_n)`.
2. `2 W_0 = N + c_0`, and `2 W_n = 3 W_(n-1) + c_n` for `n >= 1`.
   Equivalently, `(2 - 3q) W(q) = N + f(q)`.
3. `N + f_(<=n)(2/3) = (2/3)^n 2 W_n = 2^(t_n) Y_n / 3^n`, where
   `f_(<=n)` is the truncation of `f` at degree `n`.
4. `N + f_(<=n)(2/3) = N prod (1 + 1/y_s)`, the product over the even
   times `s < t_n`.

*Proof.* Item 1 holds because `Y_n` is even. For item 2, the
orbit takes `e = E_n - E_(n-1)` even steps between the odd step
numbered `n-1` and the odd step numbered `n`. Hence
`2^e Y_n = 3 Y_(n-1)/2 + 2^e - 1`. Multiplying by `2^(E_(n-1))` gives
`2 W_n = 3 W_(n-1) + c_n`. Before the first odd step there are `E_0`
even steps, so `2^(E_0) Y_0 = N + 2^(E_0) - 1 = N + c_0`. Item 3
follows from item 2 by induction on `n`. For item 4, put
`P_t = 3^(O(t))/2^t`, where `O(t)` counts the odd steps before time
`t`. An odd step leaves `y_t/P_t` unchanged. An even step multiplies it
by `1 + 1/y_t`, since `((y+1)/2)/(P/2) = (y+1)/P`. At time `0` the ratio
is `N`, and at time `t_n` it is `2^(t_n) Y_n/3^n`. ∎

The series of Proposition 5 on the certificate page is
`h = (N + f)/(q - 2/3) = -3W`. So the integrality of `h` at an
integer seed is the integrality of the orbit values. Step 1 of that
proof therefore reads: `phi_L(A) = 0` exactly when `A` annihilates the
orbit values, `sum_i a_i W_(n-i) = 0`, for every `L <= n <= M`.

## The certificate as a combination of orbit values

Fix `L`, `1 <= s < L` and `M = 2L - s`, with the kernel `K_L`, its
lattice `Lambda_L`, the truncation `B_A = [A f]_(<=L)` and the height
`H(A)` of the certificate page. For `A` in `Lambda_L` put

    X_L(A) = sum_(i=0)^L a_i W_(L-i).

**Theorem O2 (proved).** For every realizer with seed `N` and every `A`
in `Lambda_L`:

1. `Lambda_A(N) = 3^L (N A(2/3) + B_A(2/3)) = 2^(L+1) X_L(A)`.
2. `2^(L - s + E_(L-s))` divides `X_L(A)`. Hence `2^(M + 1 + E_(L-s))`
   divides `Lambda_A(N)`.
3. If the realizer is positive and `A != 0`, then
   `|X_L(A)| < 3 H(A) W_L`.

*Proof.* Put `X(q) = A(q) W(q) = sum X_n q^n`, so that `X_L(A)` is its
coefficient of `q^L`. By Lemma O1(2), `(2 - 3q) X = N A + A f`. Since
`deg A <= L`, the coefficient of `q^n` for `n > L` reads
`2 X_n - 3 X_(n-1) = [A f]_n`, and this vanishes for `L < n <= M`.
Hence `2^(M-L) X_M = 3^(M-L) X_L`. Each `W_(M-i)` with `i <= L` is
divisible by `2^(E_(M-i))`, hence by `2^(E_(M-L))`, by Lemma O1(1).
So `2^(E_(M-L))` divides `X_M`. As `3` is odd and `M - L = L - s`,
this proves item 2.

For item 1, keep the terms of degree at most `L` in
`(2 - 3q) X = N A + A f`. If `X_(<=L)` is the truncation of `X`, this
gives `N A + B_A = (2 - 3q) X_(<=L) + 3 X_L q^(L+1)`. At `q = 2/3`
the first term vanishes, so
`N A(2/3) + B_A(2/3) = 3 X_L (2/3)^(L+1) = 2^(L+1) X_L / 3^L`.

For item 3, a positive realizer has `W_n > 0`, and Lemma O1(2) gives
`W_(n-1) <= (2/3) W_n`. So
`|X_L| <= H(A) sum_(i=0)^L W_(L-i) < H(A) W_L sum_(i>=0) (2/3)^i
= 3 H(A) W_L`. ∎

Item 2 improves the divisibility `2^(M+1)` of Lemma 1 on the certificate
page by `2^(E_(L-s))`. This is where the actual carry rule enters: the
summands of `X_M` at the far end of the window carry the even steps
already taken. The
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/carry_coefficient_coupling|sparse
non-word control]] satisfies items 1 and 3 with its integral states
`u_n` in place of `W_n`, since its recursion is Lemma O1(2) at `N = 2`.
Its coefficients do not have the form `2^(E_n) - 2^(E_(n-1))`, so the
divisibility by an even count has no analogue there.

## The seed floor

**Corollary O3 (proved).** Let `N >= 2` be a positive realizer whose
values `y_0, ..., y_(t_L)` are pairwise distinct. If `A` lies in
`Lambda_L` and `Lambda_A(N) != 0`, then

    N (t_L + 1) > 2^(2L - s + 1 + E_(L-s)) / (3^(L+1) H(A)).      (1)

In orbit values, `Y_L > 2^(L - s + 1 - (E_L - E_(L-s))) / (3 H(A))`.

*Proof.* Theorem O2 gives
`2^(L - s + E_(L-s)) <= |X_L| < 3 H(A) W_L`, and Lemma O1(3) gives
`W_L = (3/2)^L (N + f_(<=L)(2/3))/2`. The even times before `t_L`
number at most `t_L`, and their values are distinct integers at least
`2`. So Lemma O1(4) gives

    N + f_(<=L)(2/3) <= N exp(sum_(j=2)^(t_L+1) 1/j) <= N (t_L + 1).

Combining the three inequalities gives (1). The orbit-value form follows
from `W_L = 2^(E_L) Y_L / 2`. ∎

Every positive realizer of a word that is not eventually periodic has
pairwise distinct values: a repeated value makes the orbit, and hence
its word, periodic from then on. Every divergent orbit has distinct
values by
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29, which
supplies distinct values on divergent orbits]]. The time is bounded as
well: `Y_L >= 2` and Lemma O1(3, 4) give
`2^(t_L + 1) <= 3^L N (t_L + 1)`, so `t_L = O(L + log N)`.

Compare inequality (2) of Lemma 1 on the certificate page, which reads
`|N| >= 2^(M+1)/(3^(L+1) H(A)) - (L+1) 2^kappa(L)`. That bound
estimated `B_A(2/3)` by its coefficient sizes and discarded the
weights `(2/3)^n`. Inequality (1) instead uses the realizer's own
product. The subtracted term `(L+1) 2^kappa(L)` becomes the factor
`t_L + 1`, and the even count `E_(L-s)` now enlarges the bound.

## Conditional exclusion without a coverage restriction

Use the notation of Theorem 6 on the certificate page: `H_L >= 1` with
`log2 H_L <= cL + o(L)`, `S_L(H)` the span of the vectors of
`Lambda_L` of height at most `H_L`, `alpha_L(A) = A(2/3)` and
`beta_L(A) = B_A(2/3)`.

**Theorem O4 (conditional).** Fix `epsilon` in `(0, 2 - log2 3)`, put
`s_L = floor(epsilon L)`, and let `c < 2 - log2 3 - epsilon`. Consider a
word with infinitely many even steps that is not eventually periodic.
Each of the following hypotheses excludes every positive realizer of
the word.

> (Bal) The series `f` is not rational, and
> `lambda_(r_L)(Lambda_L) <= H_L` for all large `L`.
>
> (Pencil) For infinitely many `L`, `alpha_L` and `beta_L` are linearly
> independent on `S_L(H)`.

No bound on `kappa(L)`, on the even density or on the even gaps is
assumed. Unbounded odd runs make `f` irrational by Lemma 4 of the
certificate page.

*Proof.* As in Theorem 6, each hypothesis gives infinitely many `L` with
a vector `A` of height at most `H_L` and `Lambda_A(N) != 0`. Under (Bal)
this uses Proposition 5. The realizer has distinct values, so Corollary
O3 applies. Since `E_(L-s) >= 0` and `t_L = O(L + log N)`, it gives
`log2 N >= (2 - log2 3 - epsilon - c) L - o(L)` along those `L`,
which tends to infinity. ∎

Theorem 6 required `c + gamma < 2 - epsilon - log2 3`, where `gamma`
bounds `kappa(L)/L`. Theorem O4 removes `gamma`. In particular:

- The
  [[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/carry_coefficient_coupling|gap-one
  H1 control with positive even density]] has `kappa(L)/L -> 3/7`, which
  exceeds `2 - log2 3`. It no longer falls outside the budget. Its
  status now turns only on the short-witness hypothesis.
- The normalization at a limiting odd density on the certificate page
  is not needed for the budget. General oscillating histories are
  covered by Theorem O4 as stated.
- Theorem O4 does not separate free hops from canonical passages, gap
  one from larger gaps, or H1 from H2. It belongs on the H2-overlap
  ledger. TENDING supplies the unbounded runs used for (Bal), and
  nothing else.

The open step is the hypothesis itself, now with the same budget for
every word. For a fixed positive realizer, Corollary O3 forces every
vector of `Lambda_L` of height below the bound in (1) into the
hyperplane `X_L = 0`. By the remark after Lemma O1, such a vector
annihilates the orbit values on the whole window: they satisfy a short
linear recurrence there. Proving (Bal) or (Pencil) for a class of words
therefore remains at least as strong as excluding the positive
realizers of that class. No arithmetic that forces a nonzero short
certificate is supplied here.

## The window form

The proof of Theorem O2 uses only the window. Let `m >= L` be an
odd-step index, let `1 <= l <= L`, and let `A` have degree at most `L`
with `[A f]_n = 0` for `m < n <= m + l`. Put
`X_m(A) = sum_(i=0)^L a_i W_(m-i)`. The same argument gives
`2^(l + E_(m+l-L))` dividing `X_m(A)` and, for a positive realizer and
`A != 0`, `|X_m(A)| < 3 H(A) W_m`. Hence either `X_m(A) = 0` or

    Y_m > 2^(l + 1 + E_(m+l-L) - E_m) / (3 H(A)).

The certificate is thus a statement about the orbit value at an
arbitrary odd step, read from about `2L` odd steps of word around it.
The original seed plays no special role; at a pd anchor of depth `d`
the bound applies to its value `2^d m`. At a positive realizer, every
short vector with `X_m = 0` records an exact linear relation among the
orbit values. Moving the window changes where the floor is read, but
it does not supply the nonvanishing that the exclusion needs.

## A full-rank congruence lattice

The proof of Theorem O2 needs only 2-adic smallness of the window
coefficients, not their vanishing. This gives a full-rank lattice that
contains `Lambda_L`.

For `A` of degree at most `L` put `D_n(A) = [A f]_n`. For `n > L` the
recursion in that proof reads `2 X_n = 3 X_(n-1) + D_n`. Iterating it
`K` times gives

    3^K X_L = 2^K X_(L+K) - sum_(j=1)^K 3^(K-j) 2^(j-1) D_(L+j).

Each `W_(L+K-i)` with `i <= L` is divisible by `2^(E_K)`, and every
nonzero `c_m` has 2-adic valuation `E_(m-1)`. Hence `D_(L+j)` is
always divisible by `2^(E_(j-1))`. Fix a precision `T >= 1` and let

    Gamma_T = { A in Z^(L+1) : D_(L+j)(A) = 0 mod 2^(T-j+1)
                for every j >= 1 with j - 1 + E_(j-1) < T }.

**Proposition O5 (proved).** For every realizer, every `A` in `Gamma_T`
has `2^T` dividing `X_L(A)`. The lattice `Gamma_T` has rank `L + 1`
and index at most `2^(B(T))` in `Z^(L+1)`, where

    B(T) = sum_(i >= 0) max(0, T - i - E_i),

a number that does not depend on `L`. It contains `Lambda_L` when
`T = L - s + E_(L-s)`. For a positive realizer with distinct values,
`A` in `Gamma_T` and `X_L(A) != 0` imply

    N (t_L + 1) > 2^(T + L + 1) / (3^(L+1) H(A)).

*Proof.* Take `K = T` in the display. The first term on the right has
valuation at least `T + E_T`. The summand of index `j` has valuation at
least `j - 1 + E_(j-1)`, which is at least `T` when the row is not
constrained, and at least `T` by the defining congruence otherwise. So
`2^T` divides `3^T X_L`, hence `X_L`. Each constrained row imposes
`T - j + 1 - E_(j-1)` bits beyond the automatic divisibility; this
bounds the index. Exact kernel vectors satisfy every congruence with
`j <= L - s`, and at `T = L - s + E_(L-s)` the rows with `j > L - s`
are not constrained. The floor is the proof of Corollary O3 with `T`
in place of `L - s + E_(L-s)`. ∎

*The dual reading.* Let `rho_j = (c_(L+j-i))_(0<=i<=L)` be the carry
row of index `j`, and `b_j = T - j + 1`. The dual lattice of `Gamma_T`
is generated by `Z^(L+1)` and the vectors `rho_j/2^(b_j)` for the
constrained indices `j`. If `Gamma_T`
contains `L + 1` independent vectors of height at most `H`, then every
nonzero dual vector `v` has `||v||_1 >= 1/H`: some of those vectors
pairs with `v` to a nonzero integer, of absolute value at most
`H ||v||_1`. A positive realizer supplies the dual vector
`v = (W_(L-i))_i / 2^T`, because `A.v = X_L(A)/2^T` is an integer on
`Gamma_T`. It has `||v||_1 < 3 W_L / 2^T`. So the full-rank analogue of
(Bal) asks that no small integer combination of the scaled carry rows
`rho_j/2^(b_j)` lie unusually close to `Z^(L+1)`. A positive realizer
violates that through its own orbit values. This is a simultaneous
approximation statement about the 2-adic digits of the carries. No
proof of it for an infinite class of words is known here, and the
statement is stronger than the absence of a realizer, since it also
excludes short dual vectors that come from no orbit.

*Budget, heuristic only.* Suppose the even steps per odd step tend to
`gamma`, so that `B(T) = T^2/(2(1+gamma)) + o(T^2)`. If `Gamma_T` were
balanced, its last minimum would be about `2^(B(T)/(L+1))`. Taking
`L + 1` near `T/(2 log2 3 - 2)`, the floor would then exclude every
fixed positive seed when `gamma > 2 log2 3 - 3 = log2(9/8)`.
So the budget heuristic favours this lattice on faces with even
density above `log2(9/8)`, and favours the exact kernel of slack
`floor(epsilon L)` on sparse faces. A balanced lattice is precisely
what a positive realizer forbids. On the orbit of `27` at `L = 60` and
`T = 80`, sixty of the sixty-one reduced basis vectors computed in
[leg 17](evidence/main.py) have `X_L = 0`. On the 398-bit seed `3^251`,
every reduced vector has `X_L != 0`. Leg 17 also checks the
divisibility, the index bound, the floor and the containment of the
exact kernel on actual orbits.

## A two-level coupling of exceptional seeds

A proposed coupling compared two levels `L < L'`. On the short span
`S_L(H)`, the evaluation `A -> (alpha_L(A), beta_L(A))` has image of
rank `0`, `1` or `2`. Call `N` exceptional at `L` when
`N alpha_L + beta_L` vanishes on `S_L(H)`. Rank two leaves no
exceptional seed, and rank one leaves at most one. If the positive
exceptional sets at `L` and `L'` were disjoint, every positive realizer
would be bounded below by the smaller of the two floors (1). The aim
was a recurrence along sustained pd returns: a bound on the number of
levels across which one fixed positive seed stays exceptional.

**Why the coupling restates the target.** Let `N` be a positive
realizer with distinct values, and let `H_L <= 2^(cL + o(L))` with `c`
as in Theorem O4. Call `L` forced for `N` when the right side of (1),
with `H(A) = H_L`, is at least `N (t_L + 1)`. Corollary O3 shows that
every vector of height at most `H_L` has a vanishing certificate at a
forced level, so `N` is exceptional there. The right side grows
exponentially in `L` and `t_L` only linearly, so every sufficiently
large `L` is forced. So persistence is automatic for the realizer, and no
two forced levels have disjoint positive exceptional sets. A proof that,
at infinitely many levels, no positive integer is exceptional would
exclude every positive realizer. At a forced level the coupling yields
nothing, since `N` is exceptional there. Neither TENDING nor the pd
structure enters this dichotomy. The coupling adds a name, not an
inequality.

*Disposition.* Rejected as a supplier. It could reopen only with an
argument that computes the exceptional value of a word and shows that it
is not a positive integer, or that it changes at infinitely many levels.
That is the short-witness hypothesis.

## Slack one: a finite screen

The smallest slack `s = 1` gives the most kernel equations, rank two
at the tested levels, and the largest budget per level. If the two reduced
basis vectors have rank-two evaluation, then at least one of them has a
nonzero certificate for every seed `N`. Then (1) applies with `H(A)` the
larger height. [Leg 17 of the route evidence](evidence/main.py) computes
this on the linear and fluctuating depth lists of leg 14.

| Depth list | L | heights (bits) | `E_(L-1)` | floor bits |
|---|---:|---:|---:|---:|
| Linear | 40 | 10, 10 | 6 | 5.9 |
| Linear | 80 | 27, 29 | 9 | 6.0 |
| Linear | 120 | 53, 54 | 12 | -0.3 |
| Fluctuating | 40 | 13, 14 | 5 | 1.0 |
| Fluctuating | 80 | 44, 44 | 9 | -9.5 |
| Fluctuating | 120 | 82, 82 | 11 | -29.6 |

The floor bits are `log2` of the right side of (1) divided by
`t_L + 1`, with `t_L = L + E_L`. At the tested levels the heights grow
faster than the budget `(2 - log2 3) L + E_(L-1)`, and the margin turns
negative on both lists. This is a finite outcome on formal words, not
an asymptotic statement. It agrees with the earlier observation on the
certificate page: on these controls the useful scale is
`s = floor(epsilon L)`.

## Timing

Corollary O3 changes the timing comparison of the certificate page.
For a positive realizer the floor exponent of (1), with
`H(A) <= 2^(cL + o(L))`, is

    K_L = (2 - log2 3 - c) L - s + E_(L-s) - o(L).

The level-`L` matrix uses the word through `M = 2L - s` odd steps, at
time `t_M`. Suppose the even steps per odd step tend to `gamma`, with
`gamma < log2 3 - 1`, so that the homogeneous clock grows. Then
`log2 P_(t_M) = (2 - epsilon)(log2 3 - 1 - gamma) L + o(L)`, and the
running maximum of the clock up to `t_M` has the same asymptotic.
Comparing slopes with `K_L`, the word horizon `t_M` precedes the
height arrival `n*(K_L)` when

    gamma (3 - 2 epsilon) > 3 log2 3 - 4 + c + epsilon (2 - log2 3),

and it follows `n*(K_L)` when the reverse strict inequality holds.
At `c = epsilon = 0` the threshold is `gamma > log2 3 - 4/3`, which
lies between `1/4` and `3/7` because `2^19 < 3^12` and `3^21 < 2^37`.
The gap-one positive-density control, with `gamma = 3/7`, lies above it
for small `c` and `epsilon`. On the sparse face the generic floor is
still later than `n*(K_L)`, as on the certificate page. A general H1
history need not have a limiting `gamma`, and no short witness is
proved. So this is no Psi interface and no payment to L578 or L579(vi).

## Disposition

Retained: Lemma O1, Theorem O2, Corollary O3, the window form and
Proposition O5, all proved; Theorem O4, conditional on its word-only
hypothesis. They remove the coefficient-growth and coverage
restrictions from the certificate branch, uniformly over positive
realizers. The two-level coupling is rejected as a restatement. Slack
one fails at the tested levels on two formal controls. The full-rank
congruence lattice turns the missing hypothesis into a simultaneous
approximation statement about the carry rows, but does not prove it.
The missing link is a short vector with a nonzero certificate, for some
class of actual words. TENDING is not consumed beyond unbounded runs.
Nothing here uses L578, L580 or Evertse's theorem.
