---
name: research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/first_crossing
desc: "The exact carry/guard comparison is the coefficient stopping-time conjecture; coarse-window and monotone-guard replacements fail on literal unit paths."
tags: []
sources: []
created: 2026-10-28T06:12:00Z
updated: 2026-10-28T06:12:00Z
---

# research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/first_crossing

***

## First crossing and its exact scope

For a word P of length N and odd count K, write

    T_P(x)=(A*x+C)/B,
    A=3^K, B=2^N, D=B-A.

A first coefficient crossing has D>0 and every proper prefix
multiplier at least one. For odd input its last letter is zero,
K>=1 and N=bit_length(3^K). Let chi(x) be its first crossing time,
and sigma(x) the first time the actual orbit falls below x, with
infinity allowed for either. Nonnegative affine carry gives
sigma(x)>=chi(x). If chi is infinite, sigma is infinite as well.
Otherwise strict descent at that crossing is equivalent to
sigma(x)=chi(x). Thus the assertion for every ordinary x>1 is
exactly the coefficient stopping-time conjecture, including infinity.

At a hypothetical nonterminal cycle's own minimum m>1, the full
period fixed-point equation D*m=C>0 guarantees a coefficient crossing
within one traversal. Its endpoint cannot be below m. Consequently
the unrestricted assertion implies exclusion of nonterminal cycles.
Its restriction to hypothetical cycle minima is equivalent to that
cycle exclusion, by this implication and vacuity in the other
direction. No converse from cycle exclusion to the unrestricted
coefficient stopping-time conjecture is obtained.

This conjecture is already
[[../library/terras_1976_stopping_time_problem/_index|Terras's Conjecture 2.9]].
That paper's section 2 also reports the coefficient stopping-time
range through 2592. The rerunnable finite consequence
[[theory/models_computation/L8428_first_crossing_size_bound/_index|L8428 through 970 odd steps]]
does not advance that reported numerical range. The arguments below
are derived directly; no imported source theorem is a premise.

## Ascent quantum and coefficient records

Number the odd letters j=0,...,K-1 and let their positions be a_j.
The prefix inequalities give 2^a_j<=3^j and hence

    C/A=(1/3)*sum_j 2^a_j/3^j <= K/3.

For a nondecreasing endpoint y, put delta=y-x>=0. Then

    delta=(A/B)*(C/A)-(D/B)*x < (A/B)*K/3,
    C=D*x+B*delta.                                  (1)

Conversely an integer delta>=0 with D dividing C-B*delta and
x=(C-B*delta)/D>=2 gives an actual ordinary source for that
specified word: A*x+C=B*(x+delta) pays its unique source residue
modulo B, and successive reductions modulo two pay every physical
parity. At offset q>0, replace C by q*C and K/3 by q*K/3.

Read a positive cycle from its own minimum m. Every nonempty suffix
returning a row x_j to m has multiplier strictly below one: its
nonnegative carry and x_j>=m give slope<=1, and a zero carry means
an all-zero suffix, whose slope is strictly below one. Thus the full
coefficient is lower than every proper prefix coefficient. Its
successive strict record lows partition the cycle into first-crossing
links. The total increase across all increasing links is less than
q*k/3, where k is the full odd count. Every record row consequently
lies in [m,m+q*k/3). No lower bound on decreasing links follows that
would contradict closure.

## Where literal unit integrality enters

For a matched negative unit template prefix carrying -a to -e, its
ordinary source gives the positive integer pivot

    t=(x+a)/2^L>=1.

The local template descent results use this before their finite
remainders. At offset q the corresponding pivot is (x+q*a)/2^L;
normalizing the source to x/q normalizes the pivot to t/q, for which
only t/q>=1/q is available. Keeping the unit constants and the
lower bound one after normalization is invalid.

The odd-step inequality (3x+1)/2<=2x also uses x>=1 at unit offset.
For offset q it requires x>=q. The native 3x+5 cycle 1,4,2 has N=3
and K=1, refuting an offset-independent bound N<=2K. The
[[research/models_computation/finite_binary_carry_surgery/source_gap_transport|source-gap interface]]
has another genuine unit input: divisibility of an upper source row
by q is automatic at q=1. Its height cost still needs control.

Scaled controls therefore refute selection from unqualified word
shape and scaled carry bounds. They do not forbid every use of
ordinary unit pivot inequalities or actual source divisibility.

## Exact carry and guard must be compared together

For a specified first-crossing word let x_*(P) be the least integer
at least two in the class

    x = -C*A^(-1) modulo B.

Strict descent for every ordinary source in that class is equivalent to

    D*x_*(P)>C.                                    (2)

Larger representatives only increase the left side. For word 10,
x_*=5, because one is excluded. Equation (2) for all first-crossing
words is the coefficient stopping-time conjecture.

The coarse size bound H_K=floor(K*A/(3*D)) contains all possible
nondecreasing sources, but need not contain only such sources.
Literal source 27 follows

    11011111010110111011110100111011011111100111100010101000100

to 23 at its first crossing. Here N=59, K=37,

    C=1100931843921811423,
    D=126176846412426125,
    floor(C/D)=8,  H_K=44.

Thus the proposed empty coarse window [2,H_K] is false. Sources
47->46 and 63->61 also descend while lying in their common coarse
window H_K=141, with N=54 and K=34.

### Maximal-carry repair

The latest possible position of odd letter j is floor(log_2(3^j)).
These positions increase by at least one and can all occur together;
putting the remaining zeros at the end gives a first-crossing word.
Therefore the exact maximal carry at fixed K is

    Cmax(K)=sum_(j=0)^(K-1)
      3^(K-1-j)*2^floor(log_2(3^j)).                (3)

This is a direct derivation of the relevant carry envelope, not a
new numerical method. It does not replace the source's actual C.
The sharper empty-window claim also fails: floor(Cmax/D)=32 for
27 and 103 for 47 and 63. All three sources lie inside those
windows and strictly descend.

### Monotone-guard repair

An admissible swap 10->01 at position i after j previous ones gives

    C'-C=3^(K-1-j)*2^i,
    x'_0-x_0=-2^i*3^(-j-1) modulo 2^N.            (4)

The least real representatives have neither monotone order. The
first-crossing swap 11100->11010 raises C from 19 to 23 and lowers
the guard from 23 to 11. The swap 1110100->1101100 raises C from
73 to 85 and raises the guard from 7 to 59. The latter actual
endpoints are 5 and 38. The retained enumeration checks all 4,403
first-crossing words with K=1,...,12 and formula (3); it is not an
unbounded proof of (2).

### Near-zero distribution test

An exact dynamic program counts admissible first-crossing words by
length and odd count. Literal inputs 1,...,65536 supply exact counts
in the windows ending at 32, 256, 4096 and 65536. At length N, a
uniform-placement comparison would predict H times the number of
words divided by 2^N, for H<=2^N. For H=65536 the following examples
show no useful systematic separation:

| N | Actual count | Uniform-placement mean |
| --- | --- | --- |
| 20 | 188 | 663/4 |
| 21 | 250 | 8045/32 |
| 24 | 196 | 51033/256 |
| 29 | 75 | 663535/8192 |

Small-window zeros usually have comparison means below one. These
finite observations prove neither uniform placement nor arithmetic
depletion. No independence premise is inferred from them.

## Two-modulus identity and its remaining input

Split a primitive offset-q cycle at its first crossing as W=PR,
with affine data (A,B,C) and (a,b,c). Put D_P=B-A, D_R=b-a,
D_W=B*b-A*a and delta=T_P(m)-m at its minimum m. Exact closure gives

    q*C=D_P*m+B*delta,
    q*c=D_R*m-a*delta,
    D_W=a*D_P+B*D_R,
    D_W*delta=q*(D_R*C-D_P*c),
    gcd(D_P,D_W)=gcd(D_P,D_R).                     (5)

The last equality uses gcd(D_P,B)=1. It is word data. If C_W is the
full carry, the least positive odd offset realizing the word as an
ordinary positive cycle is

    q0=D_W/gcd(C_W,D_W).

Every other odd offset realizing it is an odd multiple of q0. Those
scalings leave the nonzero defect's 2-adic valuation unchanged.
Recognizing q0=1 still needs the complete numerator divisibility.

The 45 retained primitive control cycles contain 18 single-record-link
and 27 multiple-link examples. For a primitive cycle delta=0 exactly
when the first crossing completes the period. Among the multiple-link
examples the gcd in (5) is one in 25 cases and five in two; defect
valuations 0,1,2,3 occur 14,7,3,3 times. Every retained q is its word's
q0. These are exact witness statistics, not a completeness claim for
the discovery search or a theorem excluding all two-modulus methods.

**Remaining input:** prove (2) for the actual paired carry and guard,
or use additional cycle-conditioned source information. The former is
the coefficient stopping-time conjecture; the latter, at a hypothetical
cycle minimum, is equivalent to the cycle target. The empty-window,
monotone-guard and bare gcd replacements do not pay that input.
