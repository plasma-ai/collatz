---
name: research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/mixed_words/alternative_bound
desc: "The complete resonant shadow and an alternative effective finite-defect reduction."
tags: []
sources: []
created: 2026-10-29T03:06:16Z
updated: 2026-10-29T03:06:16Z
---

# research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/mixed_words/alternative_bound

***

Standing: author proof with a finite exact local certificate. This is a
conditional subcase of the mixed rational-source argument, not an integer
cycle theorem. No independent verification or source-proof acceptance is
claimed. The actual primitive divisors and actual units remain those in
reductions.md; this argument introduces no free normalizer.

## Setting and the literal precision

Use the genuine H/L two-cluster hypotheses in reductions.md, including the
eventual order lemma, LAST, the actual nonaligned content carrier, nonclosing
words and enough cluster separation to derive AMP, K1 and the close-gap
threshold. The H word is 111 with height difference 2. Put p=2^18,
D=p-1 (this D is the small repunit, not the full-return denominator).
The primitive L divisor is 511; the H divisor is 1 or 3. The virtual map is

    Y+1=(25/6)(x_b+1).

K1 and the exclusions of B0=-1,-1/4 force

    b -> C = 1^j 3 g,  j>=3,  g nonempty,
    B0=T_g(-1/4),  G=sum(g).

Let Ftot=j+3+G. The exact threshold has

    Lambda=100/19,
    tau=log2((100/19)(1-2^-18)) in (2,3).

Thus an eventual close gap forces integer s_H>=Ftot. To convert this to
agreement with Y, retain the large q_H term: its valuation is
W_H+j-2. The sufficient separation W_H>=G+5 makes it vanish at precision
Ftot. This is available when W dominates all local spans, and must remain
an explicit hypothesis. Hence x_a and Y agree modulo 2^Ftot. Every forced
Y edge below that precision is an actual BOD edge, including its last
oddness bit, and all required initial edges must be nonclosing.

Strip j-1 exponent-one steps from x_b and Y. These are literal for both:
v2(x_b+1)=j+1 and v2(Y+1)=j. The remaining upper prefix is 13, while the
remaining lower prefix is 3. After these respective prefixes, the exact
affine relation is

    Y_*= (25 X_*+4)/9.                                  (R0)

The input suffix is precisely g. Its exact cylinder gives G+1 binary
bits of X_* and of Y_*, matching the precision left after the stripped
lower edges. No unknown final digit is used.

## Exact finite transducer

A state is (a,b,P_X,P_Y), meaning Y=aX+b with X odd, and the sets of still
possible four-letter block phases at the two endpoints. The known precision
of Y is 1+v2(a). Reading one literal X exponent e gives

    a <- a*2^e/3,  b <- b-a_old/3.

While the known precision forces a Y exponent f, consume it by

    a <- 3a/2^f,  b <- (3b+1)/2^f.

A forced exponent outside {1,3}, or an empty phase set, rejects the edge.
If the next valuation needs another bit, retain the state. The start is
(25/9,4/9), with phase sets after 13 and 3. Each step acts on an entire odd
residue cylinder; it does not test a single chosen state in place of the
cylinder.

r2_transducer.py constructs all reachable states using exact fractions.
r2_graph_check.py checks every outgoing edge, the affine identity, all
strong components, and separately checks the literal binary cylinders for
every path after cutting one cycle edge. The finite closure is:

* 114 states, 116 edges; no unexplored state.
* One cyclic component, on states 7,9,13,18. All four edges read 1 and
  output 1. At these states the map is Y+1=(25/81)(X+1).
* The component has a unique entrance, reached by seven input ones, and
  exits only by a 3. Deleting its return edge makes the graph acyclic.
* The resulting 187 path representatives have length at most 39, exponent
  at most 54, and at most eight letters 3. The direct cylinder check covers
  every representative and both one-letter extensions.

Consequently every accepted g either has exponent at most 54, or has

    g=1^L v,

where v lies in a finite explicitly reconstructible list, |v|<=39,
sum(v)<=54, and v is empty or begins with 3. Every g has at most eight
letters 3. Arbitrarily many loop traversals add only ones.

The apparent positive entropy inferred from the depth census is false for
this coupled language. After the first defect its number of length-n words
is O(n); including the arbitrary first run of ones gives O(n^2). A finite
depth growth ratio did not prove positive entropy.

The uniform local binary-content cap is genuinely false. The exact negative
rational control

    x=-43/27,  Y=-281/81,
    Y+1=(25/6)(x+1)

has literal words 1113 1^infinity and 11313 1^infinity, respectively; both
reach -1. These are BOD-admissible with suitable phases. Thus arbitrary
precision can remain admissible. This is a local shadow control, not a
positive complete source, an actual canonical amplitude match, or a
counterexample to the quiet-close conclusion. The graph instead classifies
the surviving shadow and can be combined with K1.

## K1 bounds the initial number of defects

Write l=|g| and k_g for its number of threes. The lower labels obey A<B.
Indeed a reversed temporal interval cannot lose 18 heights under DENS/HW.
Put n=B-A and F=S_B-S_A. HW gives n>=30 and F>18. The binary valuation of
the lower barycenter therefore has a unique dominant term:

    -v2(B0)=S_B-18=G+2,  so S_B=G+20.               (R1)

There is no cancellation exception at d=18. Since mu_B>mu_A, z_B>z_A,
and the normalized forward intercepts lie between 1/3 and 64,

    mu_B/3 <= B0 < 65 mu_B,
    mu_g/12 <= T_g(-1/4) < 64 mu_g.

Thus, with q=B-l,

    1/780 < 3^q/2^20 < 192.

The parity in (R1) makes q even, so

    q in {8,10,12,14,16},
    k_B=k_g+(20-q)/2 <=14.                         (R2)

Here k_B counts threes in the entire initial prefix to B. In particular the
word w from A to B contains at most 14 threes. Using
18<(alpha-1)n-2k_w+1.01 and its opposite inequality gives 30<=n<=80,
and F=n+2k_w<=108. Safe rational bounds are
19/12<alpha<317/200, checked by integer powers.

## The long-loop identity has a nonunit coefficient

For a word W write T_W(x)=P_W x+c_W and
delta_W=T_W(-1)+1. In the shifted coordinate x+1 the map is
P_W(x+1)+delta_W. Put

    M=(p P_w-1)/D,
    g=1^L v,  c=|v|+q-n,  A=L+c,
    k_A=k_B-k_w,
    U=(3/2)^c 4^-k_A,  V=(3/4)P_v,
    H=delta_v-(p/D)delta_w.

If the threes in the initial prefix to A occur at positions
0<=r_1<...<r_k<A, k=k_A<=14, define

    R_A=1+sum_(i=1)^k 2*4^(i-1)*(2/3)^r_i.

The exact shifted expansion is
z_A+1=(3/2)^A 4^-k R_A. K1 is consequently equivalent to

    R_A=R_*+epsilon*(2/3)^L,
    R_*=V/(M U),  epsilon=H/(M U).                  (R3)

The decisive information discarded by a shadow-only proof is that R_*
has a denominator prime other than 2 or 3. Indeed

    M=(3^n-2^(F-18))/(D*2^(F-18)).

Its numerator is prime to six and exceeds D: n>=30 and
P_w>2^16 make this immediate. After reduction, M still has a numerator
prime to six greater than one. Since U and V are 2,3-units by definition in this
identity, R_*=V/(M U) retains such a prime in its denominator. In particular
it is not in Z[1/3]. This is not an assertion that the canonical scalar
itself is a unit; M's nonunit part is exactly what is used.

For fixed finite data w,v,q,k_A, the possible limits of R_A as the defect
positions vary are finite sums of the same kind with some final positions
sent to infinity. Every limit lies in Z[1/3]. Compactness already rules out
unbounded L in (R3). The following elementary floor makes the bound effective.

## An explicit, deliberately coarse cutoff

All finite parameters satisfy n<=80, F<=108, |v|<=39, sum(v)<=54,
|c|<=80, k<=14. Rational-height arithmetic gives

    denominator(R_*) <=2^1024,  |epsilon|<=2^1024.

For clarity, safe numerator/denominator bit bounds are M:179, U:188,
V:80, delta_w:276, delta_v:139, H:434. Multiplying/dividing adds these
bounds. Thus both R_* and epsilon have height below 1024.

After a partial sum whose last position is r (r=0 before placing a term),
its distance from R_* is at least

    Delta >= 1/(denominator(R_*)*3^r) >=2^(-1024-2r).

Equality is impossible because that partial sum is in Z[1/3]. All remaining
positive terms, if the next position is s, sum to less than
2^29*(2/3)^s <=2^(29-s/2). The error in (R3) is at most
2^(1024-L/2). Therefore if

    L>=4102+4r  and  s>=2112+4r,

the tail plus the error is less than Delta/4, a contradiction. Starting at
r=0 and placing at most 14 terms, put P_0=0 and P_(i+1)=2112+4P_i.
Either L<4102+4P_i at some stage, or every successive position is bounded
by P_i. At the final stage the error alone cannot bridge the same floor.
Consequently

    L < 4102+4P_14 = 755914245382 <2^40,
    G=L+sum(v) <2^41.                                (R4)

The finite no-loop paths already have G<=54. This proves a universal
constant cutoff for the R2 post-defect K1 problem under the stated
quiet-close and separation hypotheses. It does NOT prove that no solution
exists below the cutoff. No search of that cutoff was run or proposed.

r2_finite_bound.py tests (R3) on 200 varied exact word configurations, checks
the surviving prime denominator and verifies all numerical height/cutoff
constants. The argument, not those sampled configurations, proves (R4).

## Tested replacement for the crude bound

r2_gap_prune.py partitions the compact finite-defect set into exact rational
intervals. A branch is pruned only when its entire interval misses R_*;
an infinite remaining range of next positions is bounded by a geometric
tail. Finite termination follows from the same nonunit denominator and the
fixed number of defects. The first test, w=1^31, exit v=3, q=12, k_A=5,
uses 856 nodes, inspects positions only through 39, and certifies exclusion
for every L>=34. A phase-zero initial prefix with five threes needs A>=17,
whereas here A=L-18; hence a source candidate would need L>=35. This entire
parameter family is excluded. It covers all increasing position choices,
even those violating BOD, so is a valid upper-domain check.

r2_one_defect.py extends the same proof to the lower words containing zero
or one 3 and the exit g=1^L3, L>=7. It treats n=30,31,32 in the zero-defect
case and n=33,34,35 in the one-defect case, exactly the HW-possible lengths,
every location of the defect and all five q values. This is 525 finite
parameter families. The geometric separation puts every surviving L below
63; 2159 source-feasible lengths remain. In every one the proposed R_A
still has a denominator prime other than 3, so none can be an initial word.
Thus the entire stated subfamily is excluded, not merely sampled. The
complete affine-map decoder is available after that denominator filter;
no candidate in this test reaches it.

The compact-set method alone does not complete its finite K1 problem.
The [eight-bit resonant exclusion](resonance.md) supplies the full
conditional R2 conclusion by a different modular argument. The parameter list and source
coincidences must be preserved; neither the finite reduction nor the
zero/one-defect certificate is a completed R2 exclusion. Higher-defect lower words, other finite exits and acyclic paths are
included in that modular conclusion; they are not excluded by the
small-family compact-set certificate alone.

The original long-return nonunit scalar, actual positive-gap witness,
primitive divisions, pair reductions and fallback cases retain their
separate standings. The argument above does not address RF, the other
support patterns, unmatched aligned forms, source inputs, one-law assembly,
or the integral supplier equivalent to L526.
