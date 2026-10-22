---
name: research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/siegel_lattice_certificate
title: Siegel kernel lattices and the seed certificate
desc: |
  An original-seed certificate built from the word's own integer
  power series in q = 2/3. For words with unbounded odd runs, the
  certificate is nonzero on the full kernel space at infinitely many
  levels, by an elementary Pade argument. A short nonzero vector is
  still missing. Sparse positive coefficients and long zero runs alone
  cannot supply it: an explicit non-word series has those properties
  and a positive integer seed. Actual carry coefficients remain essential.
tags: []
sources: []
created: 2026-10-21T07:07:00Z
updated: 2026-10-21T07:07:00Z
---

# Siegel kernel lattices and the seed certificate

***

This page attacks the certificate branch of the
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/_index|pd-threading
sketch]]. That branch asks for an integer linear form in the original seed
with a proved nonzero 2-adic valuation, and with coefficients small enough
to give a lower bound on the seed that tends to infinity. The
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/growing_shift_attempt|earlier
determinant attempt]] had nonvanishing only through finite tail checks, and
its coefficient heights were too large on irregular histories. Here the
variable is changed, so that the series has small integer coefficients. The
certificate is then the evaluation of an integer lattice vector. The full
kernel space gives a nonzero certificate at infinitely many levels; there
is no bound on the height of that vector. A short nonzero vector within
the stated budget would suffice on the sparse face. The linked
orbit-value floor below supplies a uniform budget for general positive
realizers; its short-witness hypothesis remains open. The statements are
author-recorded arguments by Plasma AI, tier 0. No L527 conclusion is claimed.

## The seed series

Use the shortcut map and the coordinate `y = x + 1`, so that an odd step is
`y -> 3y/2` and an even step is `y -> (y+1)/2`. Index the even steps of an
infinite parity word with infinitely many odd and even steps by
`k = 0, 1, 2, ...`, and let `o_k` be the number of
odd steps before the `k`th even step. Composing the steps gives, for a
realizer with `y_0 = N`,

    2^t y_t = 3^O(t) N + sum over even s < t of 2^s 3^(O(t)-O(s)).

The even step `s` with index `k` has `s = k + o_k`. Dividing by `3^O(t)`
and letting `t` grow 2-adically gives

    N + f(2/3) = 0 in Z_2,     f(q) = sum_k 2^k q^(o_k) = sum_n c_n q^n.   (1)

This is the threading identity of the route in another normalization. Its
gap-one form is Lemma T. The coefficients `c_n` are nonnegative integers:
`c_n` sums `2^k` over the even steps that follow exactly `n` odd steps.
Thus `c_n = 0` exactly when no even step lies between the `n`th and the
`(n+1)`th odd step. An odd run of length `delta` gives `delta - 1`
consecutive zero coefficients. Put

    C_M = max(1, c_0, ..., c_M),    kappa(M) = log2 C_M.

On a gap-one tail `c_n` is `0` or a single power `2^k`, where `k` counts the
completed hops. If the depths of **all canonical anchors** tend to
infinity, then `kappa(M) = o(M)`.
More generally `kappa(M)` is about the number of even steps among the
first `M` odd steps. It is linear in `M` when long factors have a positive
even density. H1 concerns pd anchors only. Even together with `g = 1`
on every canonical hop, it does not imply `kappa(M) = o(M)`; the
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/carry_coefficient_coupling|gap-one
positive-density control]] has H1 and `kappa(M)/M -> 3/7`.

## Levels, lattices and the certificate

Fix `L` and `1 <= s = s_L < L`, and put `M = 2L - s`. Let

    K_L = { A in Q[q], deg A <= L : [A f]_n = 0 for L < n <= M },

and let `Lambda_L` be the lattice of its integer points. Its rank `r_L` is
at least `s + 1`, since there are `L + 1` unknowns and `M - L` equations.
For `A` in `K_L` write `B_A = [A f]_(<=L)` and `R_A = [A f]_(>M)`, so that
`A f = B_A + R_A` as formal power series. For a polynomial `A` let `H(A)`
be its largest absolute coefficient.

**Lemma 1 (certificate, proved).** Let `N` be an integer satisfying (1),
and let `A` lie in `Lambda_L`. Then

    Lambda_A(N) = 3^L (N A(2/3) + B_A(2/3))

is an integer divisible by `2^(M+1)`, and

    |Lambda_A(N)| <= 3^(L+1) H(A) (|N| + (L+1) 2^kappa(L)).

Hence `Lambda_A(N) != 0` implies

    |N| >= 2^(M+1) / (3^(L+1) H(A)) - (L+1) 2^kappa(L).     (2)

*Proof.* `A` and `B_A` have integer coefficients and degree at most `L`,
so `Lambda_A(N)` is an integer. The series `g = N + f` has integer
coefficients and converges 2-adically at `2/3`, where it vanishes by (1).
Since `A` is a polynomial, `(A g)(2/3) = A(2/3) g(2/3) = 0` in `Q_2`. The
terms of `A g` of degree at most `L` are `N A + B_A`, and the terms of
degree in `(L, M]` vanish. So
`N A(2/3) + B_A(2/3) = -R_A(2/3)` in `Q_2`. The series `R_A` has integer
coefficients and starts in degree `M + 1`, and `|2/3|_2 = 1/2`. This gives
the divisibility. For the size bound, `|A(2/3)| <= 3 H(A)` and each
coefficient of `B_A` is at most `(L+1) H(A) 2^kappa(L)` in absolute value. ∎

The [[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/orbit_value_certificate|orbit-value
page]] sharpens Lemma 1. The certificate equals `2^(L+1)` times an
integer combination of the realizer's odd-step values, and it is
divisible by `2^(M+1+E_(L-s))`. For a positive realizer with distinct
values, the subtracted term of (2) is replaced by a factor `t_L + 1`,
where `t_L` is the time of the odd step numbered `L`.

The certificate has 2-adic precision `M + 1`, about
`(2 - epsilon) L` for `s = floor(epsilon L)`. The logarithm of the
displayed bound on its coefficient height is
`L log2(3) + log2 H(A) + kappa(L) + O(log L)`.
On the sparse face, if `log2 H(A) = o(L)`, the ratio of precision to
this height budget tends to `(2-epsilon)/log2(3)`. Its limit as
`epsilon` decreases to zero is `2/log2(3) > 1.26`. Both coefficient
growth and fixed positive slack must be retained in the comparison.
There is an elementary short-vector bound. Set `n = L+1`, `m = M-L`
and `C = C_M`. Choose an integer `H > (2nC)^(m/(n-m))`. The `(H+1)^n`
vectors in `{0,...,H}^n` have at most `(nCH+1)^m <= (2nCH)^m`
images under the Toeplitz matrix. Since `H^(n-m) > (2nC)^m`, two have
the same image. Their nonzero difference lies in `Lambda_L` and has
height at most `H`. This is subexponential in `L` when
`kappa(M) = o(M)` and `s = floor(epsilon L)`. It controls one vector,
without showing that its seed certificate is nonzero.

**Lemma 2 (a real witness test, proved).** Suppose in addition that the
real series `f(2/3)` converges, as it does when every canonical depth of a
gap-one word tends to infinity. Let `N >= 2` be the seed of a positive realizer and put
`alpha = N + f(2/3) > 2` in the reals. Then for `A` in `K_L`

    N A(2/3) + B_A(2/3) = alpha A(2/3) - R_A(2/3)     (real evaluation),

and therefore `2|A(2/3)| > |R_A(2/3)|` implies `Lambda_A(N) != 0`.

*Proof.* The identity `A f = B_A + R_A` holds as convergent real series at
`2/3`. Rearranging gives the displayed identity. Its right side is nonzero
under the stated inequality, because `alpha > 2`. ∎

The test in Lemma 2 involves only the word, not `N`. Positivity of the
realizer enters through `alpha > 2`. For a rational periodic word whose
series converges at `2/3` in both completions, the two evaluations are
the same rational number, so `alpha = 0` at its rational seed. Thus the test
does not apply to the negative cycles of the shortcut map. For example, the
word `(110)` repeated has `f(q) = q^2/(1 - 2q^2)` with value `4`, which is
the seed `N = -4` of the cycle through `-5`.

## Nonvanishing at infinitely many levels

**Lemma 3 (rationality, proved).** Let `h` lie in `Q[[q]]`. Suppose that for
every `L >= L_0` there are polynomials `Lambda_L != 0` and `P_L` with
`deg Lambda_L <= b_L`, `deg P_L <= b_L - 1`, `b_L = L - s_L`, `s_L >= 0`,
`b_L -> infinity`, and

    Lambda_L h - P_L = O(q^(2 b_L + s_L + 1)).

Then `h` is a rational function.

*Proof.* Put
`Delta_L = Lambda_(L+1) P_L - Lambda_L P_(L+1)`. Writing it as
`Lambda_(L+1)(P_L - Lambda_L h) - Lambda_L (P_(L+1) - Lambda_(L+1) h)`
shows that its order is at least
`min(2 b_L + s_L + 1, 2 b_(L+1) + s_(L+1) + 1)`. Its degree is at most
`b_L + b_(L+1) - 1`. Since `b_L <= L` and `b_(L+1) <= L+1`,
the first order exceeds that degree by at least one and the second by
at least three. So
`Delta_L = 0`, and all the quotients `P_L/Lambda_L` are equal for
`L >= L_0`. Let `X = Lambda_(L_0) h - P_(L_0)`. For each `L >= L_0`, the
equality of quotients gives `Lambda_L X = Lambda_(L_0) (Lambda_L h - P_L)`.
Hence the order of `X` is at least
`2 b_L + s_L + 1 - deg Lambda_L >= L + 1`. This holds for every `L`, so
`X = 0`, and `h = P_(L_0)/Lambda_(L_0)`. ∎

**Lemma 4 (non-rationality, proved).** If `c_n = 0` on arbitrarily long runs
of consecutive `n`, and `c_n != 0` for infinitely many `n`, then `f` is not a
rational function. In particular, the series of every word with infinitely
many even steps and unbounded odd-run lengths is not rational.

*Proof.* Let `f = P/Q` with `Q(0) != 0` and `deg Q = d`. For `n > deg P`
the coefficients satisfy `Q(0) c_n = -sum_(1 <= j <= d) Q_j c_(n-j)`. Thus
`d` consecutive zeros beyond `deg P` force every later coefficient to
vanish. ∎

TENDING supplies the unbounded runs, since the pd depths tend to infinity.
So does any orbit whose odd-run lengths are merely unbounded.

**Proposition 5 (nonvanishing, proved).** Let `f` be any nonrational
series in `Q[[q]]`; in particular, Lemma 4 supplies this hypothesis for
a word with infinitely many even steps and unbounded odd runs. Let `N`
be rational, and let `1 <= s_L < L` with `L - s_L` tending to infinity.
Identity (1) is not needed here. Then for infinitely many `L` the linear form
`phi_L(A) = N A(2/3) + B_A(2/3)` does not vanish identically on `K_L`.
At each such level, every set of `r_L` linearly independent vectors of
`Lambda_L` contains one at which `Lambda_A(N) != 0`.

*Proof.* The series `g = N + f` lies in `Q[[q]]`, and `q - 2/3` is a unit
of `Q[[q]]`. Let `h = g/(q - 2/3)`. When `N` is the integer seed of (1),
`h` even has integer coefficients: they lie in `Z[1/2]` by the expansion of
`1/(q - 2/3)`, and in `Z_2` because `g(2/3) = 0`. Only `h` in `Q[[q]]` is
used below.

*Step 1.* For `A` in `K_L`, `phi_L(A) = 0` if and only if
`[A h]_n = 0` for `L <= n <= M`. If `[A h]_n` vanishes on that range, then
`A h = C + O(q^(M+1))` with `deg C <= L - 1`. Multiplying by `q - 2/3`
shows that the part of `A g` of degree at most `L` is `(q - 2/3) C`, and
this vanishes at `2/3`. Conversely, suppose `phi_L(A) = 0`. Then
`[A g]_(<=L) = (q - 2/3) C` with `deg C <= L - 1`. Hence
`(q - 2/3)(A h - C) = O(q^(M+1))`. Since `q - 2/3` is a unit of `Q[[q]]`,
`A h - C = O(q^(M+1))`.

*Step 2.* Suppose `phi_L` vanishes on `K_L`. By Step 1, `K_L` is the null
space of the `(M - L + 1) x (L + 1)` matrix `(h_(n-i))`, with
`L <= n <= M` and `0 <= i <= L`. `K_L` is also the null space of
`M - L` linear equations. Hence that matrix has rank at most `M - L`, so
its rows are dependent. A dependence `(lambda_n)` gives
`Lambda_L(q) = sum_(L <= n <= M) lambda_n q^(M-n)`. It is nonzero, has
degree at most `b_L = M - L = L - s_L`, and its product with `h` has no
terms in degrees `b_L` through `M`. With `P_L = [Lambda_L h]_(< b_L)`,
this is the hypothesis of Lemma 3, because `M = 2 b_L + s_L`.

*Step 3.* If `phi_L` vanished on `K_L` for every large `L`, Lemma 3 would
make `h`, hence `f = (q - 2/3) h - N`, rational, contrary to the hypothesis.
Finally, `r_L` independent vectors of `Lambda_L` span `K_L`, so the
nonzero linear form `phi_L` is nonzero on one of them. ∎

Proposition 5 is the nonvanishing that the determinant attempt lacked. It
is qualitative: it does not say how short the witnessing vector is.

## The conditional exclusion

For a lattice of rank `r`, let `lambda_r` be its last successive minimum.
Fix a sequence `H_L >= 1` with `log2 H_L <= cL + o(L)`, and write
`S_L(H)` for the span of the vectors of `Lambda_L` of height at most
`H_L`. Set `alpha_L(A) = A(2/3)`, `beta_L(A) = B_A(2/3)`, so
that `phi_L = N alpha_L + beta_L`.

**Theorem 6 (conditional).** Consider a word with infinitely many even
steps, and suppose that `kappa(L) <= gamma L + o(L)`. Fix `epsilon` in
`(0, 2 - log2 3)`, put `s_L = floor(epsilon L)`, and let
`c + gamma < 2 - epsilon - log2 3`. Each of the following hypotheses,
which involve only the word, excludes the realizers named with it.

> (Bal) The odd-run lengths are unbounded, and
> `lambda_(r_L)(Lambda_L) <= H_L` for all large `L`.
> This excludes every integer satisfying (1), positive or negative.
>
> (Pencil) For infinitely many `L`, `alpha_L` and `beta_L` are linearly
> independent on `S_L(H)`. This also excludes every integer satisfying (1).
>
> (W) The real series `f(2/3)` converges, and for infinitely many `L` some
> `A` of height at most `H_L` in `Lambda_L` satisfies
> `2|A(2/3)| > |R_A(2/3)|`. This excludes every positive realizer.

*Proof.* Suppose an integer `N` satisfies (1). In each case there are
infinitely many `L` and, at each of them, a vector `A` of `Lambda_L` of
height at most `2^(cL + o(L))` with `Lambda_A(N) != 0`. Under (Bal), take
`r_L` independent vectors attaining the successive minima. They span
`K_L`, so at the levels of Proposition 5 one of them has
`Lambda_A(N) != 0`. Under (Pencil), `phi_L = N alpha_L + beta_L` is
nonzero on `S_L(H)`. Under (W) with `N >= 2`, use Lemma 2. Inequality (2)
then gives
`|N| >= 2^((2 - epsilon - log2 3 - c) L - o(L)) - (L+1) 2^(gamma L + o(L))`,
which tends to infinity. ∎

None of (Bal), (Pencil) and (W) is proved for an infinite word here.
They are distinct sufficient conditions for the short nonzero witness,
not equivalent formulations. (Pencil) and (W) need no unbounded runs;
leg 14 tests their finite-level predicates on its two stated word families.

On a gap-one tail whose **every canonical depth** tends to infinity,
`gamma = 0`. Then any of the three hypotheses, with any fixed
`c < 2 - log2 3` and a small enough `epsilon`, would exclude every
positive realizer of the tail. This would cover both faces of the sketch
on that restricted tail, since Theorem 6 does not distinguish canonical
passages from free hops. Covered hypotheses include the polynomial free
tails of the span-floor example, the escape schedule, and the all-pd
gap-one H1 face of L913. General gap-one H1 histories are not thereby covered.

**What (Bal) asks.** (Bal) is a statement about finite integer matrices
built from the word alone. It says that the kernel lattice of the
Toeplitz system `(c_(n-i))`, with `L < n <= M` and `0 <= i <= L`, has all
its successive minima below `2^(cL)`. It involves no seed and no 2-adic
precision in its formulation. Bounds based only on maximal minors do
not supply it: Hadamard's bound on a square minor with `m = M-L` rows
is `m^(m/2) C_M^m`. Its logarithm can be of order
`L(kappa(M)+log2 L)`, while the permissible witness height has logarithm
of order `L`. No cancellation by the common content of the minors is
proved here, and a bound on one short vector is insufficient.

None of the three hypotheses is free. For a word that does have an
integer seed `N`, Lemma 1 shows that every vector `A` with
`Lambda_A(N) != 0` satisfies
`H(A) >= 2^((2 - epsilon - log2 3) L - o(L))/(|N| + (L+1) 2^kappa(L))`.
So all vectors of `Lambda_L` below that height lie in the rational
hyperplane `phi_L = 0`. Under the strict exponent budget of Theorem 6,
(Pencil) fails at every large level. If the word has unbounded odd runs,
(Bal) fails at infinitely many levels, those of Proposition 5. On a
sparse word the lattice is exponentially unbalanced at those levels.
If the seed is positive and the real series converges, (W) also fails
at every large level, by Lemma 2. Thus proving a supplier for a class
of words is at least as strong as excluding the realizers named with
that supplier. Its word-only formulation does not make the missing
implication easier. Proposition 5 settles the
qualitative nonvanishing part; no theorem transfers that result to the
short vectors. The
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/carry_coefficient_coupling|sparse
non-word control]] proves that coefficient sparsity, nonnegativity,
subexponential growth and unbounded zero runs together cannot supply
that transfer. An argument for actual words must use additional structure.

## Finite evidence

[Leg 14 of the route evidence](evidence/main.py) runs exactly on the
linear and fluctuating depth lists of legs 10 and 13. For each list it
takes the levels `L = 40, 80, 160` with `M = 2L - floor(L/10)`. It
finds integer kernel vectors by reduction of a weighted integer embedding.
Each reduced vector solves the Toeplitz system, and their exact rational
rank equals the nullity. The certificate is divisible by `2^(M+1)` at the
least residue of the seed modulo `2^(4L_max + 64)`, where `L_max` is the
largest tested level. Adding `2^M` to that residue breaks the
divisibility. The leg also
checks that `A(2/3)` and `B_A(2/3)` are independent over the reduced
basis, which is (Pencil) at the tested level. It checks the real witness
test of Lemma 2 with an exact tail bound, and the certified floors from
(2). Two periodic controls are degenerate at every tested
level, and their real shadow `alpha` vanishes. They are constant depth 3,
whose rational seed is `N = -8/11`, and the word `(110)` repeated, whose
integer seed is `N = -4`.

| Depth list | L | M | rank | basis height bits (min, max) | floor bits |
|---|---:|---:|---:|---:|---:|
| Linear | 40 | 76 | 5 | 6, 7 | 13 |
| Linear | 80 | 152 | 9 | 9, 11 | 28 |
| Linear | 160 | 304 | 17 | 16, 16 | 49 |
| Fluctuating | 40 | 76 | 5 | 7, 8 | 17 |
| Fluctuating | 80 | 152 | 9 | 12, 13 | 23 |
| Fluctuating | 160 | 304 | 17 | 19, 20 | 44 |

The reduced bases are balanced to within two bits. Their heights stay
below the number of hops below degree `M`, which is 21 at `L = 160` on
both lists. In the exploratory runs behind the leg, the real ratio
`|A(2/3)|/|R_A(2/3)|` was about `2^L` for every reduced vector; the leg
itself checks only the bound of Lemma 2. These are finite observations on
formal words. They establish none of the three hypotheses for an infinite
word and exclude no integer seed.
The floors are far below the least realizers of these finite prefixes;
the table shows only that the certificate is nontrivial at practical
sizes. In the tested `s = 1` case, reducing the slack does not help.
There the kernel has rank two, and
its determinant is a ratio of maximal Toeplitz minors to their gcd. But
the exploratory heights at `L = 160` were 82 bits on the linear list and
119 bits on the fluctuating list, against a precision excess of 66 bits.
So the scale `s = floor(epsilon L)` is the one that works on these
controls.

## Scope, screens and interfaces

*Currency and admission.* The certificate is an integer linear form in the
original seed `N`. Its precision is proved, and its height is explicit. It
is not a cylinder coordinate. It is not a per-hop toll either, since one
auxiliary vector uses every window up to degree `M`. The saturated coset
and finite near-critical staircases give no contradiction: a finite prefix
has positive realizers, and Lemma 1 only bounds them below. The exclusion
needs infinitely many levels.

*Schedules.* The escape schedule satisfies `gamma = 0`, as does any
gap-one tail whose every canonical depth tends to infinity. The forward
separation has shallow non-pd anchors, so no all-anchor depth conclusion
may be inferred. Their number matters: the positive-density control on
the carry-coefficient page has `g=1`, H1, and `gamma=3/7`. Backward
separation is not H1 and is not excluded by anything here. The finite
near-critical staircase is a legal finite-prefix input to Lemma 1;
the conditional exclusion concerns infinitely many levels, not such a prefix.

*H2 overlap.* Proposition 5 uses only unbounded odd runs, and Theorem 6
adds a word-only hypothesis and the sparsity bound. Neither uses the
eventual clearance floor of TENDING. So any proof of a hypothesis of
Theorem 6 for a class of words would also exclude H2 words of that class. This belongs on the H2-overlap
ledger. TENDING supplies unbounded runs for Proposition 5, but its full
eventually-always clearance condition supplies no height bound here.

*Positive even density.* On words whose long factors keep a positive even
density, `gamma` is positive in the variable `q`. This includes the
residual block family of
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/unit_term_reach|the
term-count reach page]]. For positive realizers the orbit-value floor
removes this cost: its Theorem O4 has the budget
`c < 2 - log2 3 - epsilon` for every word. The normalization at a
limiting density below is therefore not needed for the budget. Neither
supplies the missing short-witness theorem.

*Timing and consumers.* On a sparse word, even density is zero, so
the homogeneous clock satisfies `log2 P_t=(log2 3-1)t+o(t)`. The
level-`L` matrix needs the word through approximately
`M=(2-epsilon)L` odd steps, at time `(2-epsilon)L+o(L)`. Even granting
the hypothesized height `2^(cL+o(L))`, with `c>=0`, the exponent of the
displayed generic seed floor is
`K=(2-epsilon-log2 3-c)L-o(L)`. If that exponent is positive, its
height arrival is
`n*(K)=K/(log2 3-1)+o(L)`, strictly earlier than the matrix's word
horizon. A real tail witness can require still more information.
Thus this generic floor does not meet the door's timing bar for a Psi interface.
The orbit-value floor adds `E_(L-s)` to the exponent. For sufficiently
small height exponent and slack, its word horizon precedes the height
arrival when the limiting even steps per odd step lie between
`log2 3 - 4/3` and `log2 3 - 1`; that page gives the exact comparison.
Theorem 6 instead contradicts a fixed seed directly. It supplies no
payment to L578's financing cap or to L579(vi)'s telescope, and it uses
neither L578 nor L580. Nothing here uses Evertse's theorem.

## A normalization at a limiting odd density

Suppose the word's odd density tends to `rho > 1/log2 3`. Choose
positive integers `a,b` with `b/a > rho`, and put `u=2^a/3^b < 1`.
Write `o_k=bn+j`, with `0<=j<b`. The corresponding term of (1) is

    2^k (2/3)^(o_k) = u^n 2^(k+(b-a)n+j) / 3^j.             (10)

Because `k/o_k -> 1/rho-1`, the exponent of two in the coefficient
is `(b/rho-a)n+o(n)`. Its negative values are bounded. Choose a
fixed nonnegative integer `C` clearing them all, put
`D=2^C 3^(b-1)`, and define

    F_n = sum_(o_k=bn+j, 0<=j<b)
               2^(C+k+(b-a)n+j) 3^(b-1-j),
    F(z) = sum_n F_n z^n.

Every `F_n` is a nonnegative integer, and (10) gives
`D N+F(u)=0` in `Z_2`. Summing the geometric weights `2^k` within
each block shows

    log2 max(1,F_0,...,F_L) <= gamma L+o(L),
    gamma = b/rho-a > 0.                                   (11)

An unbounded odd-run length gives arbitrarily long empty blocks;
infinitely many even steps give infinitely many nonzero coefficients.
Thus `F` is nonrational. Proposition 5 applies at the rational point
`u` too: its proof only uses that `z-u` is a formal unit and that
evaluation of a polynomial at `u` vanishes exactly when `z-u` divides it.

For the kernel of `F` with the same middle degrees, the integer
certificate is

    3^(bL) (D N A(u) + B_A(u)),

divisible by `2^(a(M+1))`. Since `|A(u)|<=H(A)/(1-u)`, a nonzero
certificate gives the exact lower bound

    |N| >= D^(-1) ((1-u) 2^(a(M+1))/(3^(bL) H(A))
                    - (L+1) 2^kappa_F(L)).                 (12)

Consequently a suitable version of (Bal) or (Pencil), with
`H(A)<=2^(cL+o(L))`, excludes integer seeds if

    c + gamma < a(2-epsilon) - b log2 3.                    (13)

The real version uses `2D |A(u)| > |R_A(u)|` for positive seeds.
The real series converges under the stated density hypothesis.
As `b/a` approaches `rho` from above, the right side of (13), minus
`gamma`, divided by `a` approaches `2-epsilon-rho log2 3 > 0`
for a sufficiently small positive `epsilon`. For the residual block
family `rho=16/25`, the choice `a=14,b=9` gives `gamma=1/16`.
For the gap-one positive-density control, `rho=7/10`, one can take
`a=7,b=5`, giving `gamma=1/7`.

These are explicit conditional interfaces, not proofs of their height
hypotheses. This normalization assumes a limiting density. For
positive realizers, the orbit-value floor covers general oscillating
histories without it.

## Disposition

The exact certificate, its real witness test and qualitative nonvanishing
are retained. No theorem gives a short nonzero witness for an infinite
class of actual word series. The generic supplier based on sparsity and
long zero runs is refuted by the sparse non-word control; summing to the
power-of-two coefficients only transports the same certificate, and those
coefficients fail the proposed positive-moment representation. A new
argument must use their arithmetic restriction with a quantified gain.
The orbit-value form of the certificate removes the coefficient-growth
cost for every positive realizer. Neither it nor the displayed
normalization supplies such a gain. The whole-H1 demand and its financing
composition remain open. No target case is claimed excluded by the new
certificate construction.
