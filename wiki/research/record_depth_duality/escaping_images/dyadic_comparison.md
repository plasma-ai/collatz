---
name: research/record_depth_duality/escaping_images/dyadic_comparison
desc: "A complete conditional depth/FAST sketch using signed dyadic ranks, with exact gluing and scoped local obstructions."
tags: []
sources: []
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:00Z
---

# research/record_depth_duality/escaping_images/dyadic_comparison

***

The target is boundedness of every positive integer shortcut Collatz orbit.
The [[theory/models_computation/L9553_dyadic_deficit_depth/_index|dyadic deficit
consumer]] is an alternative to the hard-factor floor plus wide-path coverage.
It requires the whole maximal escaping forest at each stated cut.

## Complete conditional argument

For a divergent orbit, strict record times obey $\tau_i\le D(R_i)$.
Let $H(Y)$ be the maximum first exit time below $Y$ and let $N_m(Y)$
be the size of the complete escaping image. L9553 proves
$H(Y)\le m+N_m(Y)$ and $D(y)\le H(Y)$ at divergent endpoints
$y\le Y$. In particular a logarithmic residual rank at a logarithmic
time suffices; the counting error need not be below one.

The open [[theory/models_computation/L9558_dyadic_deficit_budget/_index|dyadic
budget]] bounds the cumulative positive defects of
$N_{m+b}(2^q)\le N_m(2^{q-1})+\delta_b(q)$. If its constants are
$b,B$, L9553 gives $D(y)\le(b+B)\log_2y+O(1)$ at divergent endpoints.
For any $C>b+B$, the separate
[[theory/models_computation/L9551_distinct_residue_fast/_index|distinct-source
floor]] would give matching FAST if it held for some $\beta>0$ at a
density $p<(1+1/C)/\log_2 3$. These two open inputs imply boundedness.
Neither input is established by the finite data or the identities below.

For illustration, the finite fit $b=32,B=1$ would allow $C=34$ and
$p=16/25$, since $3^{544}<2^{875}$. Only the density must match $C$;
any positive floor exponent would suffice. The
[[research/record_depth_duality/characteristic_hard_factors/_index|hard-factor
consumer]] still separately requires its hard floor, arbitrary-path coverage,
and matching FAST. Its all-factor recurrence cannot be replaced by the
linear characteristic-factor recurrence.

## Exact native comparison and its obstruction

[[theory/models_computation/L9555_dyadic_forest_gluing/_index|L9555]] proves
that upper excursions returning below $Y$ attach to old leaves. Its
weighted graph of old roots recovers escape, height, and image rank without
changing any source or endpoint. Cycles and absorbed components are retained
in the classification and excluded only from the escaping forest.

For a larger component $C$ write
$D_C(m)=|E_{m+b}(2Y)\cap C|-|E_m(Y)\cap C|$. If $A_m$ counts
old image vertices no longer escaping below $2Y$, then exactly

$$N_{m+b}(2Y)-N_m(Y)=\sum_C D_C(m)-A_m.$$

Local root-age comparison fails even on retained edges. A simple family
takes the least dyadic $Y\ge288\cdot3^n$ and a root
$r\in[8Y/9,Y)$ with $r\equiv-1\pmod{3^n}$ and $r\equiv9\pmod{32}$.
Its old height is at least $n$, but its two-step return is an old singleton
root that escapes $2Y$ in three more odd steps. This defeats a fixed
allowance against the destination alone, while the source already carried
the long ancestry.

Keeping both old heights does not repair the local bound.
[[theory/models_computation/L9556_retained_unary_grafts/_index|L9556]]
constructs a complete unary destination of length $d\ge n$ and an
incoming root of height at least $n$. Their retained join exceeds both old
heights by at least $n+2$. It also controls every other old component
feeding that larger component. Consequently
[[theory/models_computation/L9557_separable_deficit_cost/_index|L9557]]
proves a linear-in-$Y$ lower bound for
$\sum_C\max_m(D_C(m))_+$ for every fixed lag. This rules out that
specific separable budget. The signed sum before taking a maximum is a
different assertion and remains open.

## Exact finite tests

All values below concern complete forests, not sampled paths.

| Larger dyadic exponent $q$ | $\delta_{16}(q)$ | $\sum_{r=2}^q\delta_{16}(r)$ | $\delta_{32}(q)$ | $\sum_{r=2}^q\delta_{32}(r)$ |
|---:|---:|---:|---:|---:|
| 12 | 5 | 10 | 0 | 0 |
| 16 | 18 | 31 | 2 | 2 |
| 20 | 0 | 40 | 0 | 2 |
| 22 | 3 | 43 | 0 | 2 |
| 23 | 0 | 43 | 0 | 2 |
| 24 | 81 | 124 | 22 | 24 |

At $q=12,b=16,m=28$, the large image has 33 vertices and the old
image 28, with intersection 26. The new lower vertices are
$911,1367,1822$; the two old-only vertices are $91,182$.
Thus both zero deficit and lower-part containment fail.

At $q=20,b=16,m=14$, positive component terms sum to 305, negative
terms have magnitude 1387, and absorbed old components supply 2903
further credits. The signed global difference is $-3985$; its positive
maximum over all times is zero. In contrast the sum of separate positive
time maxima is 521. At $q=16,b=32,m=44$, twelve positive units and
ten absorbed credits leave the exact global deficit two.

The complete-unary certificates at prescribed heights $n=12,41,53,306,665$
have target lengths $d=12,42,53,307,665$ and smaller dyadic exponents
$34,114,147,801,1728$. These are native ancestry constructions, not
characteristic hard factors. Their large rows are sparse guarded certificates,
not ambient forest censuses.

## Failure point and next link

The missing input is a uniform bound on the cumulative positive time maxima
of the signed whole-forest comparison. The local geometry and separate
component charges do not supply it. A successful charge must keep correlations
between positive terms, negative terms, and absorbed components at the same
scale and time. The exact signed finite comparison is implemented and does
not refute the hypothesis. A larger census alone would not prove it.

The [[theory/models_computation/L9554_flat_word_cover_cost/_index|flat
full-forest word-cover lower bound]] also gives no impossibility for every
symbolic representation or a uniform induction. Finite ratios on depth-pruned
images do not prove an asymptotic lower bound there. Unary inverse roots and
hard positive gaps are distinct arithmetic objects: below eight the native
inverse path is $5,3,6$, while $G_B(5)=7$. A length-$k$ gap word with
$b$ B-letters has $3^b$ classes modulo $3^k$, not one native-root class.
Indeed, each A step permits one current residue modulo three and each B
step permits all three. After a prefix has fixed the lower ternary digits,
the next chosen residue fixes one further digit: the affine numerator
coefficient is a power of two and is invertible modulo three. Thus the
allowed residue choices give exactly $3^b$ distinct original classes.
A quantitative, original-source bridge is required to relate their floors.

The [[research/record_depth_duality/escaping_images/evidence/_index|executable
evidence]] checks the native controls too. It retains their cycles outside
the escaping set; none of these identities proves boundedness for a control.
No independent tier, strict-weakness claim, or proof of the uniform inputs
is supplied.
