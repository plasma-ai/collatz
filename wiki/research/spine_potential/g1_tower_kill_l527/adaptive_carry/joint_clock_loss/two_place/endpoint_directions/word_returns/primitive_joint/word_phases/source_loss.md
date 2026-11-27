---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/source_loss
desc: "The universal finite-chain U-phase estimate implies L527; exact residue counts do not provide its missing original-source bound."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/source_loss

***

All quantities follow [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/_index|the raw complete-word convention]].
The sufficient implication below is author-recorded. U-phase itself is
open, and its converse is not established.

[[theory/g1_tower/L12059_actual_word_phase_loss/_index|L12059]] records the
exact open finite-chain statement, with every raw-word and uniformity
quantifier retained.

## The actual-word loss estimate

The actual phase version considered here is the following candidate, not a
proved theorem. On every finite chain of consecutive actual pd anchors
whose intervening exits are non-pd, use the complete raw edges and put

    Ex=N-log2 M-sum log2 A_i,
    L=sum log2(2+K_i+D_i).

**U-phase:** for every epsilon>0 there are finite constants C(epsilon),
c(epsilon), independent of the orbit and chain length, such that

    Ex <= epsilon*(N+a*S)+C(epsilon)*L+c(epsilon).    (U-phase)

No separate primitive-normalization assumption is inserted into this raw
statement. Each edge already comes from one ordinary positive integer
trajectory. This avoids falsely applying a normalized-staircase statement
to unnormalized raw coordinates.

The implication U-phase => L527 is direct. H1 gives late consecutive pd
anchors with d_i->infinity and Q_i=3d_(i+1)-2G_i>0. Every stretch starts
and ends even. The retained toll estimate gives
log2 A_i< a G_i <(3/5)a K_i <.951 K_i. Thus Ex>=.049N-log2 M.
The fixed original source and its initial depth give S<=N+O(1).
For completeness, after t shortcut steps y=x+1 satisfies
y_t<=(3/2)^t y_0. At anchor j the elapsed time is
t=N+d_0-d_j, so log2(m_j/M)<=(a-1)N+a(d_0-d_j)
<=(a-1)N+a d_0. If E=sum log2(2^K_i m_(i+1)/(3^D_i m_i)),
positivity gives aS+E=N+log2(m_j/M), proving the assertion.
Also K_i->infinity, so j=o(N), and Jensen gives

    L<=j log2(2+(N+S)/j)=o(N).

Taking epsilon=.01 makes epsilon*(1+a)<.049, a contradiction for large N.
For the numerical comparisons one can use exact 3^306<2^485. The pd decomposition is the one in L577/L1453. This route does not consume
L3797 or the generalized PC_h(b) assertion. Those remain obligations of
the generalized-path alternative, not silently discharged premises.

The finite control domain is explicit. `phase_tests.py` follows 2,111 stated
positive seeds all the way to 1 (225,122 total, overlapping orbit steps).
The periodic 1,2 tail certifies the suffix maxima before that endpoint,
so these are exact pd classifications, not first-half window guesses.
It retains 32,550 complete gaps with non-pd exits and tests all 99,790
contiguous windows made from them. Every window keeps its actual starting
bank and all tolls. No sample independence is assumed.

At epsilon=1/100 and additive constant zero, the largest diagnostic
required coefficient is approximately 1.26564. It occurs on an actual window
starting from x=2047 (also reached after three steps from seed 1819):

    d=11, G=4, w=0100, d_next=6,
    M=1, m_next=519, D=12, K=10, A=15,
    2^10*519=3^12+15.

Both anchors are genuinely pd; the intervening pd depths have minimum 2.
The exact inequality 2^990>3^12*(15*24)^100 refutes C=1, c=0 here.
It does NOT refute C=1 with an unspecified additive constant, and certainly
does not refute U-phase with unspecified C and c.

C=2, c=0 passes all 99,790 windows by exact integer comparisons:

    2^(99N) <= 3^S [M prod A_i prod(2+K_i+D_i)^2]^100.

The logarithms only rank witnesses. The C=2 guards are integer arithmetic.
At minimum pd depth 3 and 4, the largest displayed ratios are approximately
.956325 and .591606. In this 2,111-seed census there are no complete
windows with every pd depth at least 8. The separately retained depth-64
toll-13 control lies outside this census. No asymptotic inference is drawn
from these finite depths.

**Open input:** coefficient-one word membership
does not provide a uniform accumulated arithmetic loss. No operation has
yet bounded Ex by o(N) for the entire unchanged history. Fixed-dimensional
Evertse constants are still indexed by its number of summands.

## The exact source code and its limits

The pd constraint is the complete-word condition recorded in L1453. In exit-relative time, put

    Q=3d_next-2G=3K-5G.

For consecutive pd anchors with a non-pd exit,

    0<Q<=5d,
    3d_w(t)-2t<Q for every t inside the gap.         (PD)

Here d_w(t) is the exact remaining odd-run length at that word position;
it is zero at even letters. The upper bound follows from the first
anchor's pd score; the strict internal bound follows because the next pd
anchor is the first future maximizer. In a full H1 history Q_i->infinity
is retained as well. Merely asking d_i->infinity and Q_i>0 would forget
the possible bounded-depth pd points inside a long initial run.

For given starting depth d and clock K, an allowed word determines the
unique source-bank residue with an odd terminal bank:

    M = 3^(-d-o(w)) (2^K-A(w)) mod 2^(K+1).        (R)

This formula keeps exact terminal depth, rather than only terminal
integrality modulo 2^K. The original odd bank at depth d is paid; the
equation is not permission to change it between prefixes.

Since G<3K/5, gmax=floor((3K-1)/5). There are at most

    1+sum_(G=2..gmax)2^(G-2)=2^(gmax-1)

gap words before imposing (PD). The code density modulo 2^(K+1) is at
most 2^(gmax-K-2). This is an exact counting bound, sharper than treating
C as any integer <=2^(.951K). For a complete path with fixed initial depth
and j=o(N), there are binom(N-1,j-1) possible clock compositions. For each
composition the geometric word-count bound just proved is at most
2^(.6N). Since log2 binom(N-1,j-1)=o(N), the corresponding finite-prefix
code count is at most 2^(.6N+o(N)). This is an upper bound; multiple
selections giving the same code only lower its cardinality.

The first test enumerates every such code for K=8,10,12,16,20,24,28 and
the stated initial depths 2,5,11,K-1 (duplicates removed). It verifies
(PD), (R), and the full shortcut word by integer iteration for all
116,805 accepted codes in 27 rows. Some exact comparisons:

| K | d | code count / 2^(K+1) | least positive M |
|---|---|---|---|
| 10 | 11 | 15 / 2048 | 1 |
| 20 | 5 | 841 / 2097152 | 3355 |
| 24 | 5 | 5453 / 33554432 | 2555 |
| 28 | 5 | 24272 / 536870912 | 505 |

For the last row the witness is w=010010101111000, G=15, o=7,
A=57751, d_next=13, with 2^28=3^12*505+57751. It is an actual finite
integer word starting at x=16159. The local code census only promises
the stated necessary pd conditions; global pd is separately certified
in the convergent-orbit test where used.

Thus a residue set of very small density can still contain a small
ordinary bank; the least bank in these fixed-d rows is not even monotone
in K. None of this is an H1 counterexample. Counting and nesting alone
cannot exclude one fixed integer (nested singleton residue sets are a
counterexample to that inference alone).

**Unproved bridge:** using the smaller exact code entropy as the missing
U-phase loss requires an arithmetic location estimate. The count is proved, but the inference from count to a
lower bound for the one original source is false without an additional
arithmetic location estimate. Adding intermediate-bank integrality repeats
the same endpoint congruence and adds no independent filter. The remaining
input is a paid estimate for (R) along the deterministic unchanged history,
or a construction using that restriction which bounds the joint price.
It is unknown, not refuted by a changing-source census.

## Ordinary integrality and the live repair

For a fixed positive source, m_(i+1)>=1 gives

    0<e_i=-log2(1-A_i/(2^K_i m_(i+1)))
          <=-log2(1-2^(-49K_i/1000)).

Thus K_i tending to infinity implies E=o(j)=o(N). This does not assert
convergence of the correction to a finite limit. An infinite family of
words or positive finite realizers cannot replace the unchanged source.
[[theory/g1_tower/L12058_sharp_complete_word_toll_ceiling/_index|The compatible-residue criterion]]
identifies that source with eventual constancy of the least positive
prefix residues. Establishing a location estimate on those residues, with
all tolls paid, or a compatible primitive center selection using them,
remains the next mathematical input. Neither is supplied by the count.
