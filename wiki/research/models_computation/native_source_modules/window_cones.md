---
name: research/models_computation/native_source_modules/window_cones
title: "Matched words, ordered cones and the native cancellation gap"
desc: "Exact compression of repeated-word rays, the failure of ordered transport at four native cuts, and fully paid wider contacts that leave the cofinal rate open."
tags: []
sources: []
created: 2026-10-29T22:00:00Z
updated: 2026-12-09T06:46:49Z
---

# Matched words, ordered cones and the native cancellation gap

The [complete head reduction](first_odd.md) asks for a cofinal upper
q_(M,D)-1=o(1/X_D) at one hypothetical divergent ordinary source.
These author arguments test three constructions for that upper: matching
literal words, transporting a positive combination across one chronological
cut, and increasing the degree under the actual window guard. The first
does not work at the state-size-guarded cuts; the second fails at four
specified finite cuts; the third produces finite contacts but no useful
cofinal rate. No divergence exclusion or independent standing follows.

## Literal word classes give exact ray classes

Keep x_0=N>0, e_i=x_i mod2, o_i=sum_(j<i)e_j, and
g_i=2^i e_i/3^o_(i+1). For b=M-D-1, write the column beginning at s as

```text
c_s=(g_s,...,g_(s+b-1)), 1<=s<=D+1.
w_s=2^s/3^o_s=t_s/x_s.
c_s=w_s h(e_s,...,e_(s+b-1)),
h(e)_k=2^k e_k/3^(e_0+...+e_k), 0<=k<b.          (C1)
```

Assume all columns are nonzero. Equal words have proportional positive
columns by (C1). Conversely proportional positive columns have the same
zero coordinates, hence the same literal binary word. Word classes and
positive ray classes therefore agree exactly. This uses the literal
constant offset +1 and the actual parity-dependent ternary denominator.

There is a sharp real compression within each class. Write its columns
as lambda_j v with lambda_j>0. Replace each intermediate lambda_j by
a convex combination of its minimum and maximum. Applying the same
replacement separately to positive and negative coefficients preserves
both their total signed coefficient and their column sum, and cannot
increase their l1 norm after equal coordinates are combined. Thus the
full head problem can use at most two extreme columns per word class.
This is a rational real-norm construction. It does not give a free
coefficient clearing, preserve the low polynomial, or preserve its evaluated
endpoint; every changed head still needs the full reconstruction and price.

Suppose instead that the proposed construction cancels each word class
separately. Put rho_w=lambda_min/lambda_max in a class with unequal
extrema. Its least norm for head sum one is exactly

```text
q_w=(1+rho_w)/(1-rho_w).                          (C2)
```

The two extreme columns attain this with coefficients
1/(1-rho_w) and -rho_w/(1-rho_w). For any other coefficients with
positive mass P and negative mass R, zero column sum gives
lambda_min P<=lambda_max R and the reversed inequality. Consequently
P+R>=q_w |P-R|. A class with equal extrema has head sum zero.
Summing over classes proves that arbitrary mixtures of separately
cancelled word classes have minimum min_w q_w, or are infeasible if
every class has equal extrema. More matched blocks cannot improve on the
best matched pair within this construction. Genuine cancellation between
different words is required to escape it.

At the exact state-size guard

```text
max_(1<=s<=D+1) x_s < 2^b,                       (C3)
```

a nonrepeating native path has no repeated word: equality of b-letter
words gives 2^b dividing x_s-x_t, because the common affine multiplier
is odd. The size guard forces equality of the states, contradicting
nonrepetition. The simpler sufficient guard
3^(D+1)(N+1)<2^M implies (C3). This extends the existing
two-term obstruction of L12345 to the proposed class-by-class mixture;
the two-term obstruction itself is not new.

Even without (C3), a repeated-word pair does not supply a better rate
from bounded completion alone. Its first odd position v is common, so
its amplitude is t_s/[3 odd(x_s)]. If N<=t_s<=L and
X_D=max_s odd(x_s), the ratio of any two such amplitudes, smaller over
larger, is at least N/(L X_D). Thus every separately cancelled matched
class pays at least

```text
q_w-1 >= 2N/(L X_D-N)                            (C4)
```

when its extrema differ. This remains a conditional lower bound, not
an independent refutation of the divergence-conditioned upper target.

## One chronological sign change is not a general repair

Use head indexing c_j=(g_(D+1-j),...,g_(M-1-j)). For a cut h, an
ordered transport would have a_j>=0 for j<=h and a_j<=0 for j>h,
or the reverse, with C a=0 and sum a_j=1. Normalize each column by
its positive sum. A rational row y satisfying

```text
y.c_j>0 for j<=h,  y.c_j<0 for j>h                (C5)
```

separates the two entire positive cones. Taking its scalar product with
C a rules out every nonzero vector of either ordered sign orientation.
This excludes a construction with at most one sign change after zero
coefficients are omitted, not every signed head.

Exact rational rows satisfying (C5) are retained for every nontrivial
cut in the following complete systems:

| N | M | D | Window length b | Separating cuts |
| --- | --- | --- | --- | --- |
| 27 | 64 | 36 | 27 | 36 |
| 871 | 96 | 52 | 43 | 52 |
| 63728127 | 96 | 52 | 43 | 52 |
| 63728127 | 198 | 107 | 90 | 107 |

All four whole prefixes are nonrepeating and satisfy (C3). All 247
inequalities are checked over the rationals against the entire literal
columns. The third system uses the actual state-size guard; its simpler
source ceiling fails. The unrestricted signed head kernels are nonempty,
as the already retained unit-order contacts show. These certificates
therefore identify a failure of the ordered construction at these cuts,
without proving a universal restriction on native sign patterns.

## Wider actual windows permit cross-word transport, with its full bill

The first-odd proof only needs every high window to contain an odd input.
The source ceiling is sufficient, not necessary. Retaining this actual
guard allows larger D and supplies four exact ordered contacts. All
prefixes remain nonrepeating. Their bounds below are rational intervals;
the rows are witnesses and are not asserted to minimize either norm.

| N | M | D | Bound on q | Bound on W/Z | Primitive conductor K | Odd endpoint bit length |
| --- | --- | --- | --- | --- | --- | --- |
| 27 | 64 | 50 | 1.17<q<1.18 | 1.16<W/Z<1.17 | 54 | 22 |
| 63728127 | 198 | 150 | 44<q<45 | 44<W/Z<45 | 176 | 196 |
| 63728127 | 198 | 170 | 1.87<q<1.88 | 1.87<W/Z<1.88 | 139 | 125 |
| 63728127 | 198 | 186 | 1.009<q<1.010 | 1.009<W/Z<1.010 | 100 | 42 |

The first two also satisfy (C3), so their columns belong to distinct
word classes. Their ordered cancellations necessarily combine different
words. In particular the first row refutes the possible extension that
the state-size guard and nonrepetition alone prohibit every ordered
transport. It does not contradict the narrower four-system calculation.

Every head is normalized by sum a_j=1. Its full contact is reconstructed as

```text
A_j=a_j/2^j,
P_i=2^(-i) sum_(j=0)^i a_j g_(i-j), 0<=i<=D,
Z=N+sum_i 2^i P_i,
W=N sum_j |a_j|+sum_i |2^i P_i|.                  (C6)
```

The complete high convolution vanishes through M-1, and Z>0. Clearing
all coefficients and dividing the whole original affine gcd gives a
primitive value 2^K v with v odd. Its divisor price is exactly
|v| W/Z. Both the displayed conductor loss and the entire odd endpoint
are retained; the real prices are not primitive divisor prices. All
four contacts meet the first-odd lower, and all primitive bills exceed
their divisors. The smaller real excess in the last row supplies no
contradictory bound and no evidence of the required asymptotic rate.

The portable evidence is `evidence/main.py --part window_cones`, run with
`uv run --no-sync python` from the repository root. It reads
`evidence/assets/window_cones.json`, rebuilds all eight native systems,
checks every rational separator, and restores the four full original
bills. It uses no optimizer and is safe under Python -O. Allow about a
minute. Discovery infeasibility statuses and unretained numerical
locators are not evidence.

## Exact failure point and continuation

The matched-word attempt stops at (C3), and adding arbitrarily many
separately matched groups does not repair it by (C2). The ordered
cross-word attempt stops at the exact finite cone separators. Widening
the space repairs existence of such relations, including at an unchanged
state-size-guarded source, but does not acquire a cofinal useful norm or
an odd-endpoint refund. No hardest arithmetic link has been proved by
these tests.

The retained construction to continue is genuine cross-word cancellation
using the complete window matrix, allowing interleaved signs at the
original guarded degrees or actual guarded wider degrees. Finite
existence is established; the missing estimate is still the rate
q_(M,D)-1=o(1/X_D), or an independently paid replacement. It must use
the correlations of one literal ordinary source rather than generic
tail smallness, a word-class count, or a local congruence index.
No quantitative estimate for those correlations is supplied here.
The universal divergence-conditioned statement remains L529-equivalent
by contradiction and vacuity, with the complete positive column hull
as its acting tool. Its relation to the full seven-interface target is
not an independently confirmed strict weakening.

The signed 3x-1 cycles through 5 and 17 have negative normalized
increments and do not meet the positive-mass argument. The 5x+1 cycles
through 13 and 17 have repeated states, no bounded divergent completion,
and no eventual balanced ternary source ceiling. The four cycle controls
remain in the first-odd evidence; none is excluded by the finite cone
calculations. The seven application transfers, growing reset endpoints,
arbitrary H1 tapes, all original prices, admissible generation,
universal occurrence and nontrivial cycles remain open as in the
[complete application argument](argument.md).
