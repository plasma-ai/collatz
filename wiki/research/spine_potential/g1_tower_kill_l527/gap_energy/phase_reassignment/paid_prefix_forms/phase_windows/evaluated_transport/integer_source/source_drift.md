---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/source_drift
desc: Exact real-source drift and the scoped critical-word and repetition repairs.
tags: []
sources: []
created: 2026-10-28T23:00:53Z
updated: 2026-10-28T23:00:53Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/source_drift

***

These source identities and formal-word controls are author-recorded.
[[theory/g1_tower/L3865_pd_chain_clock_budget/_index|L3865 supplies the
complete toll smallness]], and [[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452
supplies the fixed one-row arithmetic inequality used for the logarithmic-depth
family]]. None of these formulas controls a growing term-count constant.

## What actual H1 integrality really supplies: proved

Write `Gamma_N=alpha P_N-K_N` and `S_N=C_N/3^P_N`. Exactly,

```text
u_N=2^Gamma_N (u_0+S_N).
```

For each actual positive H1 row put
`b_i=A_i/2^k_i`, `r_i=b_i/u_(i+1)`. The key integer input is
`u_(i+1)>=1`, giving

```text
0<r_i<=b_i<2^(-delta k_i),
log2 u_(i+1)-log2 u_i = alpha D_i-k_i+eta_i,
eta_i=-log2(1-r_i)>0.
```

Eventually `eta_i<=(2/ln 2)2^(-delta k_i)`, so eta_i tends to zero.
Consequently

```text
log2 u_N=log2 u_0+Gamma_N+sum_(i<N)eta_i,
sum eta_i=o(N),
log2(u_0+S_N)=log2 u_0+o(N).
```

This is an actual source/clock coupling, and excludes a hypothetical H1
schedule with `Gamma_N<=-cN` along a cofinal subsequence. It does **not**
show summability of eta_i, boundedness of S_N, or linear positive growth of
Gamma_N in K_N. Thus an unrestricted use of
`theta=u_0+S_infinity` and of a bank cost "linear in K_i on an H1 tail"
needs an additional hypothesis.

## A precise formal H1 test of those stronger inferences

Take

```text
d_i=16+floor(log2(i+1)),
P_N=sum_(i<N)d_i,
K_N=floor(alpha P_N),
g_i=K_(i+1)-K_i-d_(i+1),
word = product_i 1^d_i 0^g_i.
```

The gaps are positive. Consecutive depths differ by at most one,
`3d_(i+1)<=5d_i+2g_i`, and the anchor scores strictly decrease. Moreover
`Q_i=3d_(i+1)-2g_i>=d_i`, so every anchor is pd and the minimum pd
depth tends to infinity. This is literal positional H1. Its phase excess
is `0<=Gamma_N<1`, not a positive multiple of K_N.

With the actual unit-run tolls `A_i=2^g_i-1`, the *complete* real source
increments are

```text
S_(i+1)-S_i
 =(1-2^(-g_i)) 2^(-d_(i+1)-Gamma_(i+1)),
2^(-d_(i+1)-2) <= S_(i+1)-S_i < 2^(-d_(i+1)).
```

These are comparable to 1/(i+2), so S_N grows on the order of log N and
S_infinity is infinite. This proves failure of the inference from positional
H1 and the complete affine identities to a finite real source limit. It is
not an integer H1 orbit. The evidence constructs 512 exact rows using bit lengths
of `3^P_N`, checks every gap and clearance, and verifies both rational
increment bounds. No floating logarithm decides a bit or sign.

The repair can actually exclude this family, using a held arithmetic input.
If a fixed positive integer realized it, its banks would be O(log N), hence
`log2 u_i=O(log log i)`, while `d_i` is of order log i. Apply L1452's
fixed one-row inequality:

```text
k_i-log2 A_i
 <= log2 u_i+epsilon log2(2^k_i u_(i+1))+c(1,epsilon).
```

The left side exceeds d_(i+1), and
`k_i<=alpha d_i+1`. Choosing fixed epsilon<1/(2alpha) gives a contradiction
for large i. Thus the critical family has no fixed positive integer realizer,
conditional only on the held L1452 theorem. This is a proper-family result,
not a new universal arithmetic premise.

## Exact failure of the general repair

For arbitrary H1 rows, the bank may be large relative to every bounded
number of subsequent clock depths. Neither eta_i=o(1) nor the one-row
inequality bounds that bank in terms of such a window. Applying L1452 to
a larger moving window retains its entire starting bank and its constant
`c(m,epsilon)`. The needed window may have unbounded m. No bound for that
constant in the required window is supplied, and returning to the original
source retains all preceding tolls instead of eliminating this price.

Accordingly, the exact missing input is a simultaneous bound for complete
window luck versus its bank, initial depth, and growing term-count constant,
or an original-source estimate with the same effect. The bounded-Gamma
example is excluded by the stated fixed-term input, but the diffuse, large-bank
case remains. The [occupation argument](occupation.md) separately excludes
bounded-above Gamma in general on actual H1.
Calling *all* bank growth linear would hide that distinction rather than
resolve it. This source-coupled repair gives no cofinal bound for that case.

## Repetition has an exact price but insufficient coverage

For a labelled native block V, with `a=q^P`, `b=2^K` and toll C, repeated
w times, the affine calculation gives

```text
(a-b)u+C=0 mod b^w,
(a-b)u+C=b(u'-u).
```

Thus either u'=u or `|u'-u|>=2^((w-1)K)`. The proof can be written directly
by multiplying the w-block identity by a-b; a-b and a are odd. A periodic
*integer orbit* follows from u'=u only when the repeated labelled block
also returns the depth/state, as the native word convention requires. An
unlabelled affine bank map alone does not certify a whole-state cycle.

The exact first test of a repetition-only coverage claim is the formal word

```text
d_i=16+i+floor(sqrt(i)), g_i=1.
```

Depths increase strictly by one or two. The anchor-score condition holds,
and `Q_i=3d_(i+1)-2` tends to infinity, so it is positional H1. Every
native row `(d_i,1,d_(i+1)+1)` is distinct. It has no nonempty repeated
row block at all. The evidence verifies 256 rows and constructs twelve
exact positive prefix realizers. The infinite no-repetition conclusion
follows from the strict increase, not the finite scan.

This settles only coverage by the exact repeated-block lemma. It does not
exclude arbitrary paid twisted identities, and does not prove this formal
word has an integer realizer. L3864's special ramp formulas and the stair
construction retain their own scopes. No dichotomy from general H1 into
those families is proved.
