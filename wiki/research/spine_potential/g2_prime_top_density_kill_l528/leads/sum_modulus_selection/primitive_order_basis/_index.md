---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_order_basis
title: Primitive order bases and a qualifying growth-law failure
desc: |
  An exact primitive two-column recurrence supplies the rational Padé
  spanning family. Its proposed factor-16 local height law fails at
  adjacent low-collision, full, untrapped jump levels 569 and 570.
  No eventual height theorem or general selector is refuted.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T11:28:41Z
---

# Primitive order bases and a qualifying growth-law failure

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_order_basis/evidence/_index|evidence/]]: Exact replay of primitive and raw order bases, the literal low-collision
jump windows at levels 569 and 570, and their factor-16 growth-law
counterexample. Includes full generators and content certificates.

***

**Standing.** Author-recorded construction, proof and finite counterexample
by Plasma AI. The proposed local growth law below is false. The uniform
exponential height required by
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|Theorem SM]]
remains open. No lower bound on the shortest rational spanning family or
the shortest modular witness is proved.

The construction specializes Beckermann and Labahn, *Fraction-Free
Computation of Matrix Rational Interpolants and Matrix GCDs*, SIAM Journal
on Matrix Analysis and Applications 22 (2000), 114–144, Definition 7.1,
Table 2 and Theorems 7.2–7.3, printed pages 132–136
([primary author text](https://cs.uwaterloo.ca/~glabahn/Papers/exact.pdf)).
Those statements and displayed arguments were read; their complete
same-paper proof dependencies were not independently audited. The
specialization, primitive update and spanning proof needed here are
given below without assuming the source's general feasibility theorem.
The source's degree bounds are not exponential coefficient-height bounds.
Its section 3 uses Cramer determinants and Hadamard; its discussion on
page 141 gives no cancellation theorem for the contents considered here.
No novelty is claimed for order bases or their predictable degrees.

## Target and current proof sketch

Let `a_n` belong to `{-1,1}`, `F(X)=sum a_n X^n`, and

```text
M_r[i,k] = a_(2r+1+i-k),       0<=i<r, 0<=k<=2r,
Lambda_r = ker_Z M_r,
beta = log_2(243/128).
```

Use the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/difference_quotient|signed-agreement score]]
`E_r=max(7R-beta(i+k))` over both signs and all agreeing intervals
`[i,i+R)` and `[i+k,i+k+R)` in `[1,3r]`, with `i,k,R>=1`.
The intended missing object is a rational spanning family of integer
vectors in `Lambda_r`, of height at most `2^(c r)` for one fixed `c<5`,
at infinitely many actual full, untrapped jump levels with `E_r<r/10`.

The held construction below supplies the rational spanning family, but
does not supply that height. Primitive normalization of each column is
legitimate for this purpose: Theorem SM(b) does not require the displayed
family to be a saturated integer basis. At a full, untrapped level over
5 or 23, Lemma J supplies an arbitrary-height escaping integer vector.
Under a proposed positive realizer, SM1 annihilates the rational evaluation
functional on a sufficiently short spanning family, hence on that
escaping vector; SM2 contradicts its coordinate sum. These remain the
sum-modulus lead's candidate tier-0 arguments.

If high scores `E_r>=r/10` occur at unbounded levels of a source which is
not eventually periodic, its finite signed agreements extend to finite
right-maximal ones. The scores are unbounded, so
[[theory/g2_divergence/L797_sign_run_rational_bound/_index|L797's
author-recorded rational-value bound]] supplies the other branch.
Otherwise the low-score condition holds eventually at every level.

Thus the attempted construction would have handled the remaining
aperiodic pair-balanced sources if its height law had held. It does not
establish that exclusion. The passage beyond pair balance, P5 and
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|the full
bounded-depth horn L528]] remain separate gaps. L683 is not assumed.

## A primitive integer recurrence

For `s>=0` define the rational polynomial module

```text
A_s = {(Q,P) in Q[X]^2 : QF-P = 0 modulo X^s}.
```

Columns are ordered `V_1=(Q_1,P_1)` and `V_2=(Q_2,P_2)`. Start with
the identity matrix and `nu=(0,0)`. At every order keep each whole
column primitive over the integers, with positive diagonal leading
coefficient `l_j`. The degree conditions are

```text
deg V_j[j] = nu_j,             l_j > 0,
deg V_i[j] < nu_j              for i != j,
deg V_j[row] <= nu_j           for both rows,
deg V_1[2] < nu_1.
```

Here `V_i[j]` means row `j` of column `i`, and the zero polynomial
has degree minus infinity. The last two conditions say that the matrix
of leading coefficients at the column degrees is upper triangular
and nonsingular. These are both degree conditions of the equal-shift
Popov form; row reduction alone would not suffice.

At order `s` put

```text
e_j = [X^s](F Q_j-P_j).
```

Choose the nonzero discrepancy of least `nu_j`, breaking ties by the
smaller column index. Write its index as `i` and the other as `j`.
With a coefficient of negative index interpreted as zero, form

```text
t   = [X^(nu_j-1)] V_i[j],
W_j = e_i V_j-e_j V_i,
W_i = l_j e_i X V_i-t W_j.                                  (1)
```

Divide each complete `W` column by the positive gcd of all its
coefficients and choose its sign to make its diagonal leading
coefficient positive. Call those contents `k_i,k_j`; increase `nu_i`
by one. The factor `l_j` in the pivot update is essential.

**Order, determinant and spanning.** Both columns of (1) have order
at least `s+1`. The transformation relative to the old columns has
determinant `l_j e_i^2 X`. Consequently induction gives

```text
det(V_1,V_2) = D_s X^s,        D_s = l_1 l_2 > 0,
D_(s+1) = l_j e_i^2 D_s/(k_i k_j).                          (2)
```

These statements also prove the module-basis property directly.
Whenever columns of order `s` have determinant `D_s X^s`, the
coordinates of any `(Q,P)` in `A_s` are

```text
(P_2 Q-Q_2 P)/(D_s X^s),
(-P_1 Q+Q_1 P)/(D_s X^s).
```

The numerators are divisible by `X^s`, since each `P` is congruent
to `FQ` there. The coordinates therefore belong to `Q[X]`.
The determinant is nonzero, so the representation is unique.
Both discrepancies cannot vanish: that would put every polynomial
combination in `A_(s+1)`, whereas `(0,X^s)` belongs to `A_s`
but not `A_(s+1)`.

**Degree induction.** The nonpivot diagonal has leading coefficient
`e_i l_j` at degree `nu_j`; the pivot diagonal has leading coefficient
`l_j e_i l_i` at degree `nu_i+1`. In row `j`, the term of degree
`nu_j` in `l_j e_i X V_i` is exactly canceled by `t W_j`.
In row `i`, the nonpivot degree is at most the old `nu_i`.
This proves the new row conditions and shows that both columns are
nonzero.

For column degrees, if `e_j!=0` then the pivot rule gives
`nu_i<=nu_j`, so `deg W_j<=nu_j`; if `e_j=0` the assertion is
immediate. A nonzero `t` implies `nu_j-1<=nu_i`, so the correction
cannot raise the new pivot's degree beyond `nu_i+1`. If the pivot
is column 1, the old strict lower-left bound improves this to
`nu_j<=nu_i`, and the lower-left leading entry remains zero.
If the pivot is column 2 and `e_1!=0`, the tie rule gives
`nu_2<nu_1`, preserving the strict lower-left bound in the new
nonpivot column; when `e_1=0` that column is merely scaled.
Thus both degree conditions persist.

In particular `nu_1+nu_2=s`. Positive diagonal normalization makes
the leading determinant coefficient `l_1 l_2`, proving the value of
`D_s` in (2), including its sign.

**Agreement with the raw source recurrence.** Write the raw columns
as `B_j=(d_s/l_j)V_j`, whose diagonal leading coefficients are the
common scalar `d_s`. Their discrepancies are `d_s e_j/l_j`, and
the source's degree-correction coefficient is `d_s t/l_i`.
Substitution into its two updates gives

```text
B'_j = d_s W_j/(l_i l_j),
B'_i = d_s W_i/(l_i^2 l_j).
```

The nonzero rational scales disappear under primitive normalization.
The new common raw diagonal is its pivot discrepancy, so this proves
the proportionality inductively over `Q`. The primitive construction
itself needs only integer arithmetic and gcd division, not a theorem
about the raw recurrence's exact integral divisions. Those divisions
are also checked in the retained finite computation.

The equal degree-count shifts `(2r+1,2r+1)` cancel from the pivot
comparison and from the degree conditions. They do not change this
prescribed sequence of generators; they determine which shifts are
allowed at its endpoint.

## The exact bounded-degree consumer

If `V_1,V_2` have the degree conditions above, then for any polynomial
coefficients `c_1,c_2`, not both zero,

```text
deg(c_1 V_1+c_2 V_2) = max_j(deg c_j+nu_j).
```

Indeed at the largest degree the coefficient vector is a nonzero
combination of a subset of the two independent leading columns.
There is no cancellation of that entire vector. It follows that
the integer pairs

```text
X^k V_j,       0<=k<=2r-nu_j,       j=1,2,                  (3)
```

form a rational basis for the pairs in `A_(3r+1)` with both degrees
at most `2r`. A negative upper limit means no shift of that column.
Projection to `Q` is injective: if `Q=0`, a polynomial `P` of
degree at most `2r` divisible by `X^(3r+1)` is zero. The image is
exactly `Lambda_r tensor Q`, since `P` is the truncation of `QF`
through degree `2r`.

At a full level (3) has `r+1` members. Its projected height is at
most the maximum denominator height of the active columns, and at
most their maximum pair 1-norm. Shifting changes neither norm.
This is a rational spanning construction, with no assertion of
integer saturation. A direct SM(a) application would instead need
an actual integral escaping vector within the budget.

## The proposed local law and its counterexample

Set

```text
H_r = max(1, ||Q_1||_1+||P_1||_1, ||Q_2||_1+||P_2||_1)
```

at order `3r+1`, including inactive columns. The deliberately
strong local proposal was

```text
E_r<r/10 and E_(r+1)<(r+1)/10  =>  H_(r+1)<=16 H_r.        (PG)
```

If PG held eventually along a whole low-score tail, it would give
`H_r<=C(a)2^(4r)`. For each fixed `0<epsilon<1` this would
eventually lie below `2^((4+epsilon)r)`. Lemma J would then select
unbounded full, untrapped levels inside that bound. This was the
intended height link; PG is false as a local assertion.

The exact input `a_0,...,a_1710`, both endpoint generator pairs, raw
normalization contents, and the three primitive updates are retained in
`evidence/assets/qualifying_pg.json.gz`. The input is the literal
coefficient list; replay does not use a pseudorandom generator or a
cached verdict. The window eligibility was selected before its heights.
Both adjacent levels meet all the proposed finite hypotheses:

| Item | `r=569` | `r=570` |
| --- | --- | --- |
| Actual difference-complexity jump index `N_1` | 1136 | 1139 |
| `L_g(N_1)` | 568 | 569 |
| `L_g(N_1+1)` | 569 | 571 |
| `ceil((N_1+1)/2)` | 569 | 570 |
| `rank_F5 M_r` | 569 | 570 |
| `rank_F5 [M_r;1]` | 570 | 571 |
| Order | 1708 | 1711 |
| Row degrees `(nu_1,nu_2)` | `(854,854)` | `(856,855)` |
| Number of shifts in (3) | 570 | 571 |
| Binary lengths of the two pair norms | `(2846,2840)` | `(2853,2850)` |

The complexity entries are checked by Berlekamp–Massey and separately
by exact ranks of the finite recurrence systems at the claimed length
and one smaller. The latter proves both existence and minimality.
Full rank and nontrapping are also checked directly on the window
matrices, independently of the jump implication.

For low collision, `243^250>2^1981` proves `beta>231/250`.
The complete maximal signed-run scan gives

```text
max(1750 R-231(i+k)) = 14035
```

in both windows, attained at `(i,k,R,sigma)=(8,7,10,1)`.
It checks 729299 and 731867 maximal runs respectively, including
both signs. An interior subrun has smaller length and no smaller
start, so these runs dominate every eligible interval. Thus
`E_r<14035/250`, and

```text
14035 < 25*569,       14035 < 25*570.
```

The exact norms satisfy

```text
138 H_569 < H_570 < 139 H_569.                              (4)
```

Both columns are active at both endpoints; this is not an inactive
column entering the family. The column norms alone do not refute a
different spanning-family bound. In fact the second displayed
denominator has coordinate sum nonzero modulo 5 at both endpoints,
and both displayed denominators have sup norm below `2^(5r)` at
these finite levels. They are genuine integral modular witnesses,
not finite-field vectors awaiting lifts.

Every aperiodic extension of the literal prefix retains these jump
indices and all its finite certificates. No infinite extension or
unspecified eventual threshold is refuted by (4).

## What the content computation decides

For `h_j=||Q_j||_1+||P_j||_1` and
`B=|e_i|h_j+|e_j|h_i`, the updates give the exact upper estimates

```text
h'_j <= B/k_j,
h'_i <= (|l_j e_i|h_i+|t|B)/k_i.                           (5)
```

The three intervening steps retain every integer in (1), (2) and
(5). Their binary lengths make the scale of cancellation visible:

| Old order | Pivot | Discrepancy lengths | Content lengths | New pair-norm lengths |
| --- | --- | --- | --- | --- |
| 1708 | 1 | `(2838,2833)` | `(5666,2835)` | `(2850,2844)` |
| 1709 | 2 | `(2839,2835)` | `(2836,5672)` | `(2849,2844)` |
| 1710 | 1 | `(2840,2836)` | `(5671,2835)` | `(2853,2850)` |

There is substantial exact cancellation, including a decrease at
the middle step. It does not pay for the complete three-step
transition. The primitive determinant constants also satisfy

```text
18737 D_1708 < D_1711 < 18738 D_1708.
```

The apparent potential `H_s^2/D_s`, with `H_s` here denoting the
maximum pair norm at order `s`, removes this determinant growth
only by putting it into the endpoint term:

```text
2 log H_t-2 log H_s
 = log D_t-log D_s
   + log(H_t^2/D_t)-log(H_s^2/D_s).
```

A bound on the last difference is not a height bound unless the
determinant boundary is controlled too. Since `D_s=l_1 l_2<=H_s^2`,
that boundary is a necessary part of any estimate for this
particular construction. No estimate with rate below 5 has been
proved for it. The displayed identity does not constitute an
amortized replacement for PG.

**Post-mortem.** The attempt sought to retain the source's full
rational span while making primitive content cancel every local
growth cost. The exact recurrence and spanning interface work.
The proposed quantitative cancellation fails on the intended
low-collision, full, untrapped jump windows. Its failure is not
explained by forgetting a scale factor, using only a degree theorem,
testing a periodic-defect example, or admitting an inactive column.
The source's degree structure has not converted determinant-sized
primitive coefficients into the needed uniform exponential bound.

Increasing the local multiplier or fitting an average does not
repair this argument. Retrying this construction needs a proved
telescoping estimate with its determinant boundary controlled,
and the actual SM rate on the same unbounded jump levels.
Another possibility is an explicit rational recombination of (3)
which produces smaller *integer* vectors with a new height estimate.
No such recombination estimate is supplied here; stating that
one should reduce the lattice merely returns to the original gap.
There is no established replacement height link.

This is a supported rejection of PG and a limitation of this
proposed primitive-column mechanism. The eventual primitive-height
question, the shorter-spanning-family question, the modular selector,
P5 and L528 remain unresolved. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/modular_fiber_count|rational
dual test]] would be needed for the different conclusion that every
short modular witness fails; the present large generator is not
such a certificate.

## Evidence and verification scope

From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_order_basis/evidence/main.py
```

The deterministic checker regenerates the primitive and raw
recurrences from the identity through order 1711, verifies their
exact divisions and agreement, and compares the regenerated objects
with the retained exact vectors. It also checks the complete
eligibility certificates, contents, strict ratio, integral modular
escape, and the degree-correction control on all 510 sign prefixes
of lengths 1 through 8. A corrupted generator must fail.
The `--quick` mode still checks the entire literal counterexample;
it omits its full raw comparison and reduces the small controls to
lengths 1 through 6.

These are author checks with exact integer and finite-field arithmetic,
using one thread of python-flint. They neither confer independent
verification nor supply an infinite height theorem. The algebraic
proof above supplies the general recurrence and rational spanning
interface; the finite certificate refutes only PG as stated.
