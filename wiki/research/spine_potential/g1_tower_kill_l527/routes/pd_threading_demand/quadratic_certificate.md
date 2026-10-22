---
name: research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/quadratic_certificate
title: The quadratic seed certificate with as many constraints as degree
desc: |
  A seed certificate built from f and f^2 with L+1 constraints at
  degree L. The dyadic content of its constraint rows is repaid by the
  2-adic precision of its tail, so by Bombieri-Vaaler a positive share
  of an independent system of kernel vectors lies below the height
  budget when even counts stay within o(L) of a line, with margin about
  (2 - log2 3)L. A positive
  realizer forces their evaluations into one plane. Excluding that
  degeneracy is the open step. No L527 proof.
tags: []
sources: []
created: 2026-10-21T15:30:00Z
updated: 2026-10-21T15:30:00Z
---

# The quadratic seed certificate with as many constraints as degree

***

This page continues the
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/siegel_lattice_certificate|kernel
certificate of the pd-threading sketch]] and its
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/orbit_value_certificate|orbit-value
form]]. It approximates `f` and `f^2` together. A first finite screen of
this quadratic form, with about `L/10` kernel directions, failed the
height budget on the dense H1 control. The deciding parameter is the
number of constraints. With `L + 1` constraints at degree `L`:

- the dyadic content that the actual carry rule puts into each
  constraint row is repaid by the extra 2-adic precision of the
  certificate's tail (Theorem Q2, Corollary Q3);
- consequently, on every word whose even counts stay within `o(L)` of a
  line, a positive proportion of a Bombieri–Vaaler system of kernel
  vectors lies below the height budget, with a margin of about
  `(2 - log2 3)L` bits;
- a positive realizer forces every such vector's evaluation into one
  plane in the three-dimensional evaluation space (Proposition Q4).

The height half of the short-witness hypothesis is therefore supplied
on that class of words. The open step is the nonvanishing half alone:
excluding the hyperplane degeneracy at infinitely many levels. TENDING
is not used anywhere on this page.

The statements are author-recorded arguments by Plasma AI, tier 0.
Theorem Q2 consumes Theorem 2 of
[[../library/bombieri_vaaler_1983_siegel_lemma/_index|Bombieri and
Vaaler's Siegel lemma, a product bound for independent integral kernel
vectors]], held at the card's standing (claims checked, proofs
unverified). No L527 conclusion is claimed.

## The certificate

Use the conventions of the orbit-value page: `y = x + 1`, seed `N = y_0`,
`E_n` the number of even steps before the odd step numbered `n`,
`E_(-1) = 0`, `c_n = 2^(E_n) - 2^(E_(n-1))`, `f = sum c_n q^n`, and
`[f^2]_m = sum_(a+b=m) c_a c_b`. Every coefficient is a nonnegative
integer; `v2(c_m) = E_(m-1)` when `m >= 1` and `c_m != 0`, and `c_0` is
odd or zero. For integers `L >= 1` and `1 <= K <= 2L + 1` put
`M = L + K` and

    Lambda_(L,K) = { (A, B) in Z[q]^2 : deg A, deg B <= L,
                     [A f^2 + B f]_n = 0 for L < n <= M },
    C = -[A f^2 + B f]_(<=L),    P(q, z) = A z^2 + B z + C,
    ev(A, B) = 3^L (A(2/3), B(2/3), C(2/3)),
    I_N(A, B) = 3^L P(2/3, -N) = N^2 ev_1 - N ev_2 + ev_3.

Write `H` for the largest absolute coefficient of `A` and `B`, and
`S_L = sum_(m<=L) c_m (2/3)^m`. The word-only number

    beta_(L,K) = min( E_K, min_(1<=a<=K) (E_(a-1) + E_(K-a)) )

is a lower bound for the 2-adic valuation of every coefficient that
can reach the tail beyond `M`.

**Lemma Q1 (certificate, proved).** Let nonzero `(A, B)` lie in `Lambda_(L,K)`.

1. `ev(A, B)` lies in `Z^3`. For every realizer with seed `N`,
   `2^(M + 1 + beta_(L,K))` divides `I_N(A, B)`.
2. If `N >= 2` is a positive realizer, then
   `|I_N(A, B)| < 3^(L+1) H ((N + S_L)^2 + N + S_L)`. If its values
   `y_0, ..., y_(t_L)` are pairwise distinct and `T_L = t_L + 1`, this is
   at most `6 * 3^L H N^2 T_L^2`.
3. For a positive realizer with those distinct values, `I_N(A, B) = 0`
   whenever `log2 H` is below

       b_(L,K)(N) = M + 1 + beta_(L,K) - L log2 3 - log2(6 N^2 T_L^2).

   Its seed-free part is `b0_L = 2L + 2 + beta_(L,L+1) - log2(6 * 3^L)`
   at `K = L + 1`, so that `b_(L,L+1)(N) = b0_L - 2 log2(N T_L)`.

*Proof.* Integrality holds because `deg A, deg B, deg C <= L`. By Lemma
O1, `(2 - 3q) W = N + f` with `W` in `Z[[q]]`. Evaluation at `q = 2/3`
is a ring homomorphism from `Z[[q]]` to the 2-adic integers, since
`|2/3|_2 < 1`, and it kills `2 - 3q`; so `f(2/3) = -N` 2-adically and

    P(2/3, -N) = P(2/3, f(2/3)) = sum_(n > M) [A f^2 + B f]_n (2/3)^n,

because the coefficients of `P(q, f(q))` vanish through degree `L` by the
choice of `C` and on `(L, M]` by membership. For `n > M` the coefficient
`[A f^2 + B f]_n` is an integer combination of `c_m` and `[f^2]_m` with
`m = n - i > M - L = K`. Here `v2(c_m) >= E_(m-1) >= E_K`. A term
`c_a c_b` of `[f^2]_m` with `a = 0` or `b = 0` has valuation at least
`E_(m-1)`. If `a, b >= 1`, decrease them to `a' <= a`, `b' <= b` with
`a' + b' = K + 1` and `a', b' >= 1`; monotonicity of `E` gives
`v2(c_a c_b) >= E_(a'-1) + E_(b'-1) >= beta`. Each term of the tail
then has valuation at least `M + 1 + beta`, and so does `I_N`.

For item 2, `|ev_1| <= H sum_i 2^i 3^(L-i) < 3^(L+1) H`, and likewise
for `ev_2`. Since all coefficients are nonnegative,
`|C(2/3)| <= sum_i |a_i| (2/3)^i S_L^2 + sum_i |b_i| (2/3)^i S_L
<= 3H(S_L^2 + S_L)`, using `sum_(m<=L)[f^2]_m (2/3)^m <= S_L^2`. Then
`N^2 + N + S_L^2 + S_L <= (N + S_L)^2 + N + S_L <= 2(N + S_L)^2`, and
Lemma O1(4) with distinct values gives `N + S_L <= N T_L`. Item 3
follows: a nonzero `I_N` would have absolute value at least
`2^(M + 1 + beta)`. ∎

This is the basic quadratic congruence with the tail valuation
`beta` added; `beta` plays the part of `E_(L-s)` in Theorem O2. Item 1
holds for the 2-adic seed of any word.

## Covolume of the kernel

For `L < n <= M` let `r_n` be the constraint row
`([f^2]_(n-i))_(0<=i<=L)` followed by `(c_(n-i))_(0<=i<=L)`, so that
`(A, B)` lies in `Lambda_(L,K)` exactly when every `r_n . (A, B) = 0`.
For a nonzero row let `v_n` be the least valuation of its nonzero
entries and

    rho_n = log2 ||r_n||_1 - v_n >= 0.

**Theorem Q2 (proved, consuming Bombieri–Vaaler Theorem 2).** Let `rho`
be the rank of the rows and `k = 2L + 2 - rho >= 2L + 2 - K`. Then
`Lambda_(L,K)` contains `k` linearly independent vectors `x_1, ..., x_k`
with

    sum_i log2 H(x_i) <= sum_n rho_n,

the sum taken over the nonzero rows. In particular some nonzero vector
has `log2 H <= (sum_n rho_n)/k`, and for every `b > 0` at least
`k - (sum_n rho_n)/b` of the `x_i` have `H(x_i) < 2^b`.

*Proof.* If `rho=0`, the standard coordinate vectors prove the claim.
Otherwise choose rows `R` forming a basis of the row space; the integer
kernel of the matrix `T_R` they form is `Lambda_(L,K)`. Row `n` of
`T_R` is divisible by `2^(v_n)`, so every maximal minor of `T_R`, and
hence their gcd `D`, is divisible by `prod_(n in R) 2^(v_n)`. Hadamard's
inequality for the Gram matrix gives
`sqrt(det(T_R T_R^t)) <= prod_(n in R) ||r_n||_2 <= prod ||r_n||_1`.
Bombieri–Vaaler Theorem 2 supplies `k` independent integral kernel
vectors with product of sup norms at most `sqrt(det(T_R T_R^t))/D`,
which is at most `2^(sum rho_n)` since every `rho_n >= 0`. Each
`H(x_i) >= 1`, so at most `(sum rho_n)/b` of them can reach or exceed `2^b`. ∎

The covolume obeys the same bound: it equals
`sqrt(det(T_R T_R^t))/D`, the gcd of maximal minors being the index of
the saturated row lattice over the row lattice (Smith normal form), and
a primitive sublattice of `Z^m` having the covolume of its orthogonal
complement. The finite screen below checks the covolume form.

**Corollary Q3 (regular words, proved).** Fix `kappa >= 0` and put
`Delta = max_(0<=j<=2L+1) |E_j - kappa j|`. At `K = L + 1`:

1. `rho_n <= kappa (L+1) + 2 kappa + 8 Delta + log2(2L + 3)` for every
   nonzero constraint row with `L < n <= 2L + 1`;
2. `beta_(L,L+1) >= kappa L - 2 Delta`.

Hence, for a positive realizer with distinct values,

    b_(L,L+1)(N) - (sum_n rho_n)/k
      >= (2 - log2 3) L + 2 - 3 kappa - 10 Delta - log2(2L + 3)
         - log2(6 N^2 T_L^2).                                   (Q-margin)

When the right side is positive, `Lambda_(L,L+1)` has a nonzero vector
below the budget, and so do at least
`k (1 - (sum rho_n)/(k b_(L,L+1)(N)))` of the Bombieri–Vaaler vectors.

*Proof.* Row `n` has `||r_n||_1 = sum_(m=n-L)^n ([f^2]_m + c_m)`. The
`c`-part telescopes to `2^(E_n) - 2^(E_(n-L-1)) < 2^(E_n)`. The other part
is at most `sum_(m<=n) [f^2]_m = sum_(a<=n) c_a (2^(E_(n-a)) - 1)`, which is
below `(n + 1) 2^(sigma(n))` with `sigma(n) = max_a (E_a + E_(n-a))`, and
`sigma(n) <= kappa n + 2 Delta <= E_n + 3 Delta`. So
`log2 ||r_n||_1 <= log2(n + 2) + E_n + 3 Delta`. Entries `c_m` of the row
have `m >= n - L >= 1`, hence valuation at least `E_(n-L-1)`. A term
`c_a c_b` of an entry `[f^2]_m` has valuation at least `E_(m-1)` when `a`
or `b` is zero, and otherwise at least
`kappa (m - 2) - 2 Delta >= E_m - 2 kappa - 3 Delta`. So
`v_n >= E_(n-L-1) - 2 kappa - 3 Delta`, and item 1 follows from
`E_n - E_(n-L-1) <= kappa (L + 1) + 2 Delta`. Item 2: `E_(L+1) >=
kappa (L+1) - Delta` and `E_(a-1) + E_(L+1-a) >= kappa L - 2 Delta`.
Combining the items with `M + 1 = 2L + 2` and `k >= L + 1` gives
(Q-margin); the last assertion is Theorem Q2. ∎

The even density `kappa` cancels. Each row costs about `kappa L` bits
of height, and the tail valuation `beta` refunds the same `kappa L` bits
of 2-adic precision. What remains is the margin of the precision
`M + 1 = 2L + 2` over the factor `3^L`. For a fixed seed and
`Delta = o(L)`, (Q-margin) is eventually positive, since
`T_L <= 2L + log2 N + 1` on a positive orbit. A positive divergent
orbit has `E_n <= n log2(3/2) + log2(N T_n)`. When also `Delta = o(L)`,
this gives `kappa <= log2 3 - 1` up to `o(1)`, and the affordable share
of the Bombieri–Vaaler vectors is at least
`(2 - log2 3)/(2 - log2 3 + kappa) - o(1)`, hence at least
`2 - log2 3 - o(1)`.

The same estimate for the linear certificate, with `K` constraints and
`L + 1 - K` kernel directions, gives row content about
`kappa L K/(L + 1 - K)` per direction against a budget of about
`K(1 + kappa) - (log2 3 - 1) L`. Optimizing `K`, a margin remains only
when `kappa < (2 - log2 3)^2/(4(log2 3 - 1)) = 0.0736...`. This
explains why the linear certificate met its budget on the gap-one
formal lists, whose even counts grow sublinearly, but not on the dense
control, whose even density is `3/7`. It compares upper bounds and
proves no absence of short linear vectors.

**Which H1 words are regular.** Corollary Q3 needs
`10 Delta < (2 - log2 3) L` up to logarithmic terms at the chosen
levels. This holds at all large `L` when the even count per odd step
converges. L594 and H1 give no statement about even density, and an
oscillating density can make `Delta` proportional to `L`. Neither the
corollary nor anything else on this page uses TENDING.

## The realizer's hyperplane

**Proposition Q4 (proved).** Let `N` be a positive realizer with
distinct values, and let `b = b_(L,K)(N)`.

1. Every `(A, B)` in `Lambda_(L,K)` with `log2 H < b` has
   `I_N(A, B) = 0`; its evaluation lies in the plane orthogonal to
   `n_N = (N^2, -N, 1)`. The sublattice these vectors span lies in
   `ker I_N`, and its evaluation has rank at most two. This kernel has
   corank one in `Lambda_(L,K)` only if the restriction of `I_N` to
   that whole lattice is nonzero.
2. The vectors with `ev(A, B) = 0` are exactly `(3q - 2) Lambda_(L-1,K+1)`,
   the same `M`. Hence the evaluation rank of `Lambda_(L,K)` equals
   `rank Lambda_(L,K) - rank Lambda_(L-1,K+1)`. The smaller lattice
   here uses the same defining equations, including at degree zero
   or when its number of constraints exceeds the range of Q2.
3. Whenever `b>0`, at `K = L + 1` the sublattice in item 1 has rank
   at least `k (1 - (sum rho_n)/(k b))`. Corollary Q3 makes this a
   positive proportion of `L` at all sufficiently large levels of a
   regular word.

*Proof.* Item 1 is Lemma Q1(3). For item 2, `A(2/3) = B(2/3) = 0` and
Gauss's lemma give `A = (3q - 2) A_1` and `B = (3q - 2) B_1` with integral
`A_1, B_1` of degree at most `L - 1`. With `G = A_1 f^2 + B_1 f`, the
telescoping
`sum_(n<=L) (3 G_(n-1) - 2 G_n)(2/3)^n = -2 G_L (2/3)^L` shows
`C(2/3) = 2 G_L (2/3)^L`. So `ev = 0` means `G_L = 0`, and membership
means `3 G_(n-1) = 2 G_n` for `L < n <= M`; together they say
`G_n = 0` for `L - 1 < n <= M`, which is membership of `(A_1, B_1)` in
`Lambda_(L-1,K+1)`. The converse reverses each step. Item 3 is
Theorem Q2 with `b` in place of its threshold. ∎

So the following word-only hypothesis would close the certificate
branch on regular words:

> **(BalQ)** There are infinitely many `L` at which the vectors of
> `Lambda_(L,L+1)` with `log2 H <= b0_L - sqrt(L)` have evaluation rank
> three.

At a fixed seed, `2 log2(N T_L)` is eventually below `sqrt(L)`, since
`T_L <= 2L + log2 N + 1`. So the vectors of (BalQ) are eventually
affordable for that seed, and Proposition Q4(1) would put their
evaluations in a plane. A sufficient seed-free variant
is a sign certificate: an affordable vector with `ev_1 >= 0`,
`ev_2 <= 0`, `ev_3 >= 0`, not all zero, has `I_N > 0` for every
`N > 0`. Either form, at infinitely many levels, contradicts each fixed
positive realizer through Lemma Q1. Neither is proved.

For an actual positive realizer, there is a related dual description
provided that `I_N` is nonzero on the full kernel. The functional
`I_N/2^(M+1+beta)` is then a nonzero integral functional there, and its
coefficient vector `N^2 U_a - N U_b - Z` is an integer vector with
word-only parts: `U_a` and `U_b` carry `2^i 3^(L-i)` on the `A` and `B`
coordinates, and `Z` carries the truncated sums. Its projection to the
kernel's span has norm at most `2^(-b)` up to a factor polynomial in
`L`. If `k` independent kernel vectors had height at most `2^h`, every
nonzero integral functional would take a nonzero integer value on one
of them, so its dual norm would be at least `2^(-h)/(2L + 2)`. With `h`
near the covolume per rank, this is larger than `2^(-b)` by about the
margin of (Q-margin). Thus a positive realizer for which this functional
is nonzero cannot have an entire independent system that short. Q2
does not supply such a system: it bounds a product and gives a positive
share of affordable vectors. If `I_N` vanishes on the full kernel,
the projected functional is zero and this dual argument says nothing.
Failure of (BalQ) alone also does not furnish a positive integer `N`
normal to the affordable evaluations.

**What the degeneracy cannot come from on H1 words.** On the actual
convergent controls below, the degeneracy comes from an algebraic, in
fact rational, relation satisfied by the eventually periodic word's
series. A word with unbounded odd runs and infinitely many even steps
has series coefficients with arbitrarily long zero runs and infinitely
many nonzero terms. A P-recursive sequence whose leading coefficient
polynomial has no root beyond `n_0` vanishes from the first run of zeros
past `n_0` that is as long as its order. So the series is not D-finite
and not algebraic over `Q(q)`. For completeness, an algebraic `f` would
lie in the finite-dimensional field `Q(q,f)` over `Q(q)`. In
characteristic zero this field is closed under differentiation:
differentiating its irreducible equation expresses `f'` in that field,
and the quotient rule handles every other element. Its derivatives
would therefore satisfy a linear differential equation over `Q(q)`.
Clearing denominators and comparing coefficients gives a nontrivial
polynomial-coefficient recurrence of fixed order, contradicting the
zero-run argument. This removes the mechanism behind the controls'
degeneracy; it does not prove (BalQ).

The [[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/quadratic_specialization|seed-floor
and linear-specialization analysis]] gives the sign floor's timing
ceiling and tests two selectors. Its finite failures do not refute
(BalQ); affordable nonvanishing remains open.

## Finite screen

[evidence/main.py](evidence/main.py), leg 21, checks the following in
exact arithmetic. The words are the dense H1 control of the
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/carry_coefficient_coupling|carry-coefficient
page]] (blocks `1^(4s) 0 (10)^(3s-ceil(sqrt s))`) and a deterministic
formal block word with odd runs `d_j`, windows of length `tau_j = 4 + j`
whose odd runs are at most three, and
`d_(j+1) = ceil((2 tau_j + V_j)/3)`, `V_j = 2 + isqrt(j)`. No realizer
or pd structure is asserted for the second word beyond these block
inequalities. Heights are base-2 logarithms; the budget is the
seed-free `b0_L`.

| Word | `L` | Rank | Covolume per rank | Row-content bound per rank | Budget | Largest / smallest LLL row |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| dense | 20 | 21 | 7.5 | 12.0 | 13.7 | 7.4 / 6.7 |
| dense | 30 | 31 | 10.5 | 17.2 | 19.9 | 10.7 / 9.6 |
| dense | 40 | 41 | 13.4 | 22.1 | 27.0 | 13.6 / 12.7 |
| dense | 60 | 61 | 19.5 | 31.3 | 42.3 | 20.7 / 19.3 |
| block word | 20 | 21 | 10.9 | 15.6 | 14.7 | 10.9 / 10.0 |
| block word | 30 | 31 | 14.4 | 21.2 | 22.9 | 14.6 / 13.6 |
| block word | 40 | 41 | 16.8 | 26.4 | 32.0 | 17.2 / 16.1 |
| block word | 60 | 61 | 22.5 | 36.9 | 49.3 | 23.1 / 22.3 |

At every listed level the reduced basis is balanced and lies entirely
below the budget, the affordable evaluations have rank three, and an
affordable row or two-row sum meets the sign cone. The rigorous
row-content bound of Theorem Q2, in its integer form, is below the
budget at every listed level of the dense control and from `L = 30`
on the block word. Between `L = 20` and `L = 60` the margin between
budget and largest row grows from 6.3 to 21.6 bits on the dense control
and from 3.8 to 26.2 bits on the block word, linear growth of the kind
(Q-margin) predicts. These are finite levels of formal words: they
test the construction and say nothing about the asymptotic (BalQ).

The two earlier choices fail on the dense control at `L = 20`. With
`K = 2L - floor(L/10)`, the quadratic kernel's
covolume per rank is 47.1 bits against a budget of 35.7. The linear
kernel's covolume per rank exceeds its budget at every tested `K`
from `10` to `18`. Both failures are covolume comparisons, consistent
with the estimates above.

On the actual orbits of `27` and `31` at `L = 45`, and of `27` at
`L = 50`, every basis certificate is divisible by `2^(M + 1 + beta)`,
and replacing the seed by `N + 2` breaks this. The two orbits reach the
`1, 2` cycle after 41 and 39 odd steps, so their series are rational
and these windows lie in the periodic part. With the exact size bound
of Lemma Q1(2), the affordable rows (four to nine of them) all satisfy
`I_N = 0`, their evaluations have rank one, and none meets the sign
cone. The bases are strongly unbalanced: their smallest rows have
height 2 and their largest about `2^49` to `2^58`. This is Proposition
Q4 at work on realized words. The leg also checks Proposition Q4(2) at
`L = 20` on the dense control, and the word-shift transport described
below on the orbit of `27`.

## Attempts at the nonvanishing half

**Descent through the evaluation kernel.** Proposition Q4 puts a
sublattice of rank proportional to `L` into `ker I_N`, with evaluation
rank at most two. Integer combinations with zero evaluation lie in
`(3q - 2) Lambda_(L-1,K+1)`. Division itself is cheap even in coefficient
height: if `A=(3q-2)Q` has degree `d`, backward substitution gives

    Q_i=sum_(j=i+1)^d (A_j/3)(2/3)^(j-i-1),
    |Q_i|<=H(A)(1-(2/3)^(d-i))<H(A).

The same holds for `B`, so an integral quotient has strictly smaller
height than a nonzero pair. A comparison through unit-circle norms
would lose `log2(L+1)` bits, but this direct formula avoids that loss.
The idea was to repeat the argument at `(L - j, K + j)`, the same `M`.
There the budget gains at least `log2 3` per step. If the constraints
keep full row rank, the kernel rank falls by three per step, offering
a possible rank contradiction. The attempt breaks at
the combination step. The zero-evaluation combinations are bounded by
Bombieri–Vaaler only in product; no estimate keeping enough independent
combinations below the next budget is supplied. Neither the direct
division bound nor a rank calculation supplies those combinations.
Also, the full kernel's rank drops by three only when the relevant
constraint matrices have full row rank; Q2's lower bound alone does
not prove that assertion at every descended level. Thus this is an
unclosed construction, not an intrinsic loss from division or a
universal no-go for descent.

**The real place.** Every kernel vector satisfies
`P(2/3, S) = sum_(n>M) [A f^2 + B f]_n (2/3)^n` for the word's real value
`S = sum c_n (2/3)^n`, convergent when the even density is below
`log2 3 - 1`. For a realizer the affordable evaluations therefore lie
near the line where the plane orthogonal to `n_N` meets the plane
orthogonal to `(S^2, S, 1)`. Turning nearness into an exact relation
between two integer evaluations needs an error below `3^(-2L) H^(-2)`.
The real tail decays only like
`2^(-(M log2(3/2) - E_M))`, with `M` about `2L`, which is far too slow.
Exact collinearity would also not be a contradiction by itself.

**Shifting the word.** The suffix of the word after the odd step
numbered `j` has series `f^(j) = 2^(-E_j) q^(-j)(f - f_(<=j))` and seed
`Y_j`. The substitution `f = f_(<=j) + 2^(E_j) q^j f^(j)` maps the point
`(2/3, -N)` exactly to `(2/3, -Y_j)`, by Lemma O1(3). So the shifted
problems give no new evaluation point.

*Post-mortem.* All three attempts tried to manufacture nonvanishing from
the single 2-adic point `(2/3, -N)` and the single real value `S`. The
Collatz identity supplies one evaluation point at each place, and the
shift transports it to itself. These constructions supplied no
additional independent point for their proposed zero estimates.
A renewed descent needs individual-height control for enough
independent zero-evaluation combinations, together with the required
rank estimates. The real-place comparison needs a new joint bound
that pays the determinant's error threshold; its two separate bounds
do not do so. Possible replacements include a balance theorem for
this Toeplitz family, a second independent arithmetic point, or a new
functional relation. No such construction is in hand.
