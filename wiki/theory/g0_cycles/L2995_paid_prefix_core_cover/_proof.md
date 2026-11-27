---
name: theory/g0_cycles/L2995_paid_prefix_core_cover/_proof
desc: "Exact prefix-order cores and conditional paid height exclusions with all run, length and cyclic-product costs retained."
tags: []
sources: []
created: 2026-10-29T04:23:05Z
updated: 2026-10-29T04:23:05Z
---

# theory/g0_cycles/L2995_paid_prefix_core_cover/_proof

***

Fix

    F0=43289/1909, Fbar=F0+1=45198/1909.

For an ordered odd word, define B_i=sum_(t<i) a_t and prefix S_i by

    S_0=0, B_0=0,
    S_(i+1)=3*S_i+2^B_i, B_(i+1)=B_i+a_i.

The prefix row is x_i=(3^i X+S_i)/2^B_i. Introduce

    R_i=(S_i-F0*2^B_i)/3^i.

For i<j, write its actual block as x_j=lambda*x_i+b, with b>0. Then

    R_j<=R_i
      iff b <= (1-lambda)*F0
      iff lambda<1 and b/(1-lambda)<=F0.                 (PC)

The second equivalence uses positive unit forcing: b>0 forces lambda<1.
Thus one comparison of ordered prefix coordinates is precisely the allowed
core condition, including its fixed-point bound. It is not a residue-class
or conductor test. The increment and closing identities are

    R_(i+1)-R_i = 2^B_i * (1+F0*(3-2^a_i))/3^(i+1),
    R_K-R_0 = D*(m-F0)/3^K.                            (PC2)

One-exponents are upward steps and every exponent at least two is downward.
The closing increment is positive when the source minimum exceeds F0.

For a declared maximum core length h, a dynamic program keeps the state
"in an unabsorbed one-run" or "at a core boundary", with cost (r,L,M):
number of unabsorbed runs, their total length and number of core tokens.
A core ending at j can start at any i in [j-h,j) with R_i>=R_j.
Sorting the exact R_i and maintaining a sliding suffix-minimum tree gives
these transitions in O(K log K) exact arithmetic operations. Bit complexity
is not unit-cost: the rational coordinates have O(A+K+log K) bits and their
comparisons retain all numerator and denominator bits. A fixed cut is tested;
no claim of optimality over all cyclic cuts is made. Both consistent end
states are considered, and every selected token is independently replayed
from its own S and D.

On all 242 non-all-one five-letter words over {1,2,3}, at h=1,2,5, the
algorithm agrees with a separate direct block dynamic program: 726 checks.
This supports the implementation; (PC) and the transition proof are the
mathematical reduction.

### Minimum-rooted improvement

If the source is rooted at its actual minimum m>F0, no core starting there
can lower it. The first exponent is one, the final exponent is at least two,
and a parsing with that cut and boundary state zero begins with an
unabsorbed one-run. Thus its smallest run start is **m itself**. This pays the
minimum-to-boundary transfer with factor one. For an arbitrary cut the older
bound n_*<=2^h*m remains valid. The minimum-rooted condition is part of the
construction; it is not asserted for an arbitrary globally optimal parsing.
Also R_i>R_0 at every proper prefix of such a source. This ordered excursion
condition by itself will not supply the integrality missing below.

## Paid height theorem

Assume a nontrivial ordinary positive unit cycle and a cyclic parsing into
cores of length at most h satisfying (PC), separated by r>=1 nonempty
one-runs of lengths L_i. Put L=sum L_i and let M count cores.

Every such core has slope less than alpha=24/25, uniformly in h. Indeed the
smallest possible numerator for k odd steps is 3^k-2^k, so a core fixed point
at most F0 requires

    lambda <= F0/(F0+1-(2/3)^k).

For k>=8 this is below 24/25 because F0<24*(1-(2/3)^8). The seven smaller
k are checked by their first possible power of two; they too have smaller
slope. This avoids treating the old 3/4 bound as valid for enlarged cores.

Write a string of cores after run i as t_i*x+(1-t_i)*F_i, with
0<F_i<=F0. At the actual run-start labels n_i put z_i=n_i+1. Then

    z_(i+1)=lambda_i*z_i+E_i,
    lambda_i=t_i*(3/2)^L_i,
    E_i=(1-t_i)*(F_i+1), 0<E_i<Fbar,
    product lambda_i=3^K/2^A=1-delta<1.              (H1)

All rows and both cyclic seams belong to the same source. Choose a cyclic
phase whose backward proper products are at most one: among the partial sums
of log(lambda_i) choose a minimum. Earlier partial sums dominate it, and a
wrapped difference gains the negative total sum, proving the assertion. Unrolling (H1) there
and taking the smallest run start gives

    z_* < r*Fbar/delta.                              (H2)

Ordinary integrality gives 2^(L_i+1) dividing n_i+1 and hence
L_i<=log2(z_i/2). Since n_i>=33>F0, the convex combination in (H1) also gives
z_(i+1)<(3/2)^L_i*z_i. For w_i=log2(z_i/2)>0,

    w_(i+1)<log2(3)*w_i.

Starting at z_*, and using c=158497/100000>log2(3), let
D_r=sum_(0<=j<r)c^j. Then

    L < D_r*log2(r*Fbar/(2*delta)).                  (H3)

No run index is dropped. The ordinary lower floor is precisely where
rational shadows can fail; retaining just its real inequality does not
recover integrality.

For eta=(33-F0)/34=9854/32453, multiplying
lambda_i>(n_(i+1)-F0)/(n_i+1) gives product lambda_i>=eta^r. Since

    (3/2)*(24/25)^10<1, (24/25)^30<eta,

we obtain the fully charged core-count and length inequalities

    M<=10L+30r-1,
    K<=(10h+1)L+30hr-h.                             (H4)

The original seven-step dictionary still has its sharper constants
M<=2L+5r-1 and K<=15L+35r-7. It is treated separately.

### Explicit conditional premises

The numerical exclusions below assume:

1. H: m<(2^18433/3)K^(17/3), the minimum inequality recorded by L2921, used here solely as an explicit hypothesis.
   It is not a maximum-label bound or a new upstream audit.
2. V: every ordinary unit start 1<=n<2^71 reaches the trivial cycle, with the
   strict endpoint and published-computation qualification in
   `library/barina_2025_improved_verification_limit/section_6.md`.
   That computation was not rerun or independently verified here.

The implications from H and V are proved here; neither premise is promoted.
Premise V also supplies n_i>=2^71>33 for a hypothetical nontrivial source,
so the new conditional exclusion needs no further imported small-start audit.
If r=0, composition of the contracting cores has fixed point at most F0 and
V excludes a nontrivial ordinary cycle directly.
For the original dictionary use

    K < 15*D_r*(18441+6*log2 K)+35r-7.

For arbitrary h use a=10h+1 and b=30h. The minimum-rooted version gives

    K < a*D_r*(18433+6*log2 K)+br-h,                 (H5)

and an arbitrary cut pays 18433+h instead of 18433. A dyadic 2^k exceeding
the right side at K=2^k and exceeding 9aD_r gives K<2^k, since ln 2>2/3
makes the difference increasing beyond that point.

No enumeration through this large K bound is used. The positive atanh
series gives strict 256-bit rational brackets for log2(3). Euclidean floor
sums prove that the two endpoint floors agree for **every** 1<=K<=N:
the sum of their nonnegative differences is zero. Another floor-sum
difference counts exactly those K with ceil(K*upper)-K*upper<=2^-b.
If it is zero, all positive gaps A-K log2(3) exceed 2^-b. Concavity on
[0,1] gives 1-2^-g>=g/2, so delta>2^(-b-1). Larger A only increases delta.
The Euclidean recurrence is checked against direct sums on small domains;
no floating-point logarithm or continued-fraction cutoff is a premise.

Feed this delta bound back through (H3)--(H4), decrease N, and repeat until
the bound stabilizes. If r*Fbar*2^(b+1)-1<2^71, (H2) supplies an ordinary
run start in the published verified range, a contradiction.

### Exact first-test bounds

For the original dictionary the specified calculation covers r<=71. At r=71:

    K<=285463113881376358, delta>2^-60,
    n_* < 3699791977730639143106699/1909 < 2^71.

At r=72 this particular estimate gives K<=471841206106074531 and
delta>2^-63, and its resulting envelope exceeds 2^71. That is a failed
estimate, not an ordinary counterexample or a sharp limit on block methods.

For the uniform 24/25 core dictionary, including the full h cost:

| Maximum core length h | r covered by this certificate | Final K bound at that r |
| --- | ---: | ---: |
| 32 | 64 | 243117626654069392 |
| 128 | 61 | 243667386725948094 |
| 512 | 58 | 244647010124312897 |
| 2048 | 55 | 245738472902339830 |

Each uses delta>2^-60. At h=2048, r=55 the run-start envelope is
2866036039087114829166731/1909<2^71. These are conditional class theorems,
not a uniform bound on how a source must parse.

### Finite source certificates

| Source | h | r | L | M |
| --- | ---: | ---: | ---: | ---: |
| Original306 | 32 | 11 | 54 | 18 |
| Modified306 | 32 | 11 | 54 | 18 |
| Third306 | 32 | 7 | 19 | 14 |
| Long-first | 2048 | 47 | 249 | 54 |
| Long-third | 2048 | 44 | 193 | 50 |

Every row falls in a covered class. The lower h tests on the long words give
r=(390,218,105,47) and (417,219,125,44) at h=(32,128,512,2048). Their
first three entries fail the corresponding paid criterion; the last succeeds.
These are fixed minimum cuts and need not equal earlier minima over all cuts.
Each token, its exact fixed point, both ends of the circular parsing and the
minimum-run-start property are retained and replayed. No rational conductor
was used to obtain this exclusion criterion.

The smaller seven-step dictionary and its 3/4 contraction bound are the
separate specialization in [[theory/g0_cycles/L2982_three_run_contracting_core_exclusion/_index|L2982, which supplies those dictionary constants]].
The conditional implication proved here does not consume the truth of H or V:
it assumes them. The source of H is
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921's qualified minimum estimate]],
and the library path above records V's published-computation scope.
Neither premise is independently reverified by the finite evidence here.
The real analogues for rational cycles do not have the ordinary divisibility
2^(L_i+1)|(n_i+1); the counterfamilies on
[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/closing_splices|the closing-splice page]] show that keeping only its
real floor does not force a successful cover.


## Verification record

Author-recorded proof, tier 0. The executable checks are author checks of the
declared finite instances and algorithms. They confer no independent tier and
no uniform positive-cycle conclusion.
