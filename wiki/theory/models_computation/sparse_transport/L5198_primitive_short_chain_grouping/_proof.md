---
name: theory/models_computation/sparse_transport/L5198_primitive_short_chain_grouping/_proof
title: "Proof of the primitive short-chain grouping obstruction"
desc: "A coupled original family, a whole-class prefix certificate and a primitive grouped-cost lower bound."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: "2026-10-27T00:00:00Z"
---

# Proof of the primitive short-chain grouping obstruction

***

Use the claim's Conventions. The fixed carry can also be reconstructed as

    B=3^7(3^8*699598486275416597+11185*2^53)+8479*2^67.

The finite prefix certificate and original J=4096 witness are retained at
`wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/renewals/assets/`.
The owning evidence entry point replays them with exact arithmetic. No
unbounded conclusion depends on a finite source panel.

## The complete original short chain


This targets the remaining suggestion in L5196's continuation: group chains
of small bursts between large valuation gaps while keeping the original
height allowance. It also tests the repair that a completed periodic chain
must pay before another chain starts.

The proposed cheap-grouping supplier is a proposed extension, not a claim made
by L5196. Its purpose is to keep the number of coordinates bounded while
preserving a small finite-place product on O(log R) unpaid windows, whose
coordinate heights remain fixed powers of R. Both the grouping price and
the exceptional-plane argument would need uniform justification.

Fix p=q=1,K=4,e=1 in L5190-L5194. Then a0=51,L=78,M=3^54. Let B be
the exact fixed prefix carry and v0 its least positive odd ternary residue:

    v0 = [9(5*2^78+B)-2^83] * 2^-85  (mod M).

As in the retained constructor, for v positive odd in this residue class,

    u=(1+4v)/9,  z=32u-5,
    n=(2^78 z-B)/3^51,  R=n+1,  m=(3n+11)/4.

The original and companion literally reach X=16v-1 and Y=24u+1 at clocks 81 and
78. The next four original odd steps and one even step reach x0=(81v-1)/2
at original clock 86, when e=1.

For any r>=2 choose t>0 with

    t = (9v0+1) * 2^(-(3r+1))  (mod 9M),
    t = 7  (mod 8),
    v=(2^(3r+1)t-1)/9.                                (F1)

The moduli are coprime. These conditions give an odd three-unit v with
the entire original ternary guard, not merely an independent binary word.
They give e=1 and

    x0 = 9*8^r*t-5.

For fixed r all solutions form an actual original progression with step
3*2^(89+3r). Choosing its least t gives 0<t<8*3^56. All source and companion
formulas remain literal, and neither original is replaced by a successful
neighbor. The companion remains the prescribed m, at its certified clock 78;
no new merger with it is asserted.

The complete next chain is explicit:

    x_j = 9^(j+1) * 8^(r-j) * t - 5,       0<=j<=r-1.  (F2)

For j<r-1 this has odd run k=2 and complete even tail e=1, and
x_(j+1)=(9x_j+5)/8. Its shifted value has v3(x_j+1)=0, so its canonical
rank is x_j+1 and increases. The last displayed state also has k=2.
Since t=7 mod8, its complete tail has e=2. The resulting odd state and
canonical rank are

    y_r=(9^(r+1)t-5)/2,
    rho(pi(y_r))=F_r=3*9^r*t-1.                        (F3)

At y_r, k=1,s=1 and hence j=2. The literal word after x0 is
(OOE)^(r-1) OOEE, of length 3r+1. No arbitrary word or rational seed
was substituted for an actual original.

### Certify original nonpayment, including the prefix

The source rank is R=lambda v+delta, where lambda=2^85/3^53<2 and
delta<0. Thus

    R < (4/9)*8^r*t.                                   (F4)

The ranks in (F2) and F_r in (F3) exceed this bound. All intermediate odd
letters preserve their pair; stripping an even tail gives the listed next
pair. Therefore the whole chain and its completed exit stay above R.

The preceding 86-letter prefix is certified on a fixed whole progression,
not extrapolated from eleven samples. From (F1), v=-1/9 mod128, which gives

    n = A mod Delta,
    A=5888016586187344508119678971,
    Delta=3*2^92=14855280471424563298789490688.

Replay A for 86 letters. At each odd state at time d, with odd count q_d
and affine carry B_d, the retained exact profile checks

    s_d=v3(T^d(A)+1)<q_d+1,
    alpha_d=(3^q_d/2^d)*(2/3)^s_d >=1,
    alpha_d A + (B_d/2^d+1)*(2/3)^s_d >= A+1.

For n=A+Delta*l, the literal prefix is fixed by its binary modulus.
The change at time d has ternary valuation q_d+1, so s_d is exactly
unchanged. These rational inequalities then give rank(T^d(n))>=n+1
for every l>=0. Even states normalize to the next listed odd state.
The full table is retained and regenerated in the exact checker; it is a finite
certificate for this explicitly fixed prefix, not an asymptotic assumption.

## Grouping cost

Use r odd endpoints from (F2) in L5196's positive numerator. Put h=r-1
and V=(x0+1)/4=18*8^h*t-1. Its individual offset coordinates are

    U_j=8^j 9^(h-1-j),       0<=j<h.

Consequently the entire short-gap group has coefficient

    C_h=sum_j U_j=9^h-8^h,
    9^h V + C_h = 8^h (2*9^r*t-1).                    (G1)

Every connecting gap is exactly three. Both C_h and V are three-units,
and C_h is odd. The ungrouped finite-place form product is exactly
V/8^h=18t-8^-h. The two-coordinate grouped product is exactly
(V/8^h) C_h. Thus grouping loses the factor C_h, with no binary or ternary
content to discard. The relations 9U_(j+1)=8U_j explain why the large-gap
coefficient-matching argument does not exclude the ungrouped exceptional
planes here.

For the bounded least t in (F1), log2 R=3r+O(1), whereas

    log2 C_h / log2 R -> log2(9)/3 = 1.05664... .        (G2)

Therefore the proposed uniform bound C_h<=C_epsilon R^epsilon is false
for every epsilon<log2(9)/3. Even a fixed constant times R is too small
on this sequence. This concerns the cost of the displayed grouping. It
does not refute L5196 for fixed r, its ungrouped product, an occupation
bound, or every possible growing-dimensional method.

### Repair test: divide the grouped vector by its full gcd

This is a real possible repair: grouping can create a common factor absent
from the ungrouped vector. It must be tested, rather than silently ignored.
In the r=4 least-parameter sample the grouped gcd is 7.

The obstruction nevertheless has a primitive actual-source version.
Let t=t0+B_* l, where B_*=8*3^56, t0 is the least solution of (F1), and
C=C_h. Since gcd(C,6)=1, the coefficient of l in

    V=18*8^h(t0+B_*l)-1

is invertible modulo every prime dividing C. Each such prime excludes
one residue of l. If k is their number, inclusion-exclusion counts at least

    H prod_(p|C)(1-1/p) - 2^k

allowed integers in any H consecutive choices. Taking H=2^(2k+1) makes
this positive, using prod(1-1/p)>=2^-k. Hence one can choose a positive
t=O(4^k) with gcd(V,C)=1, without changing any source guard or nonpayment
identity. Since C>=k! and log C=O(r), k=o(r). This yields

    log2 t=o(r),   log2 R=3r+o(r),   gcd(9^h V,C_h)=1.

The same limit (G2) follows. Full primitive-vector cancellation therefore
does not restore the cheap grouping estimate. This proof is elementary
and uses no external gcd theorem. In the finite panel a single extra
allowed lift repairs the r=4 gcd; every other tested least t is already
primitive. These lifts construct the counterfamily, not a replacement
payer for an already fixed source.

Consequence: dimension compression cannot treat a long chain of bounded
gaps as a fixed-price coordinate. Primitive cancellation is insufficient.
Retaining more coordinates is allowed, but then the genuinely growing
dimension and its exceptional subspaces remain unestimated.

### Restrict the supplier to windows with actual odd excess

The asymptotic counterfamily above has sum k_i=2r and log2 R=3r+o(r).
It therefore does not refute a bound asserted only when the odd count
already exceeds the original height. This possible repair received its own
first test, rather than inheriting the unconditional negative verdict.

Use the actual J4096,lift1 source of L5195, with original bitlength 4186
and boundary bitlength 4190. Complete the last burst in its first two
adaptive blocks. There are 1668 odd runs, sum k_i=7436, and 3330 even
letters before the last endpoint. The completion is at boundary clock
10764 and the last counted odd run ends at 10766. Every counted state
remains above the unchanged original rank. All connecting gaps are <=18,
the final k is 2, and the last intervening even tail is 1.

Construct the exact ungrouped numerator, then combine all its offsets
and divide out the full gcd. The resulting vector is already primitive,
its grouped carry is a three-unit, and exact integer bounds give

    -5223 < log2(ungrouped form product) < -5221,
       95 < log2(primitive grouped form product) < 97,
     5317 < log2(grouping loss) < 5319.

Thus the direct single-group small-product construction fails on an
actual violating window too. This finite example is not an asymptotic
refutation of a bound with an unrestricted prefactor; for example it
only forces a very large such prefactor in a proportional-cost estimate.

There is a useful algebraic reason for the failure. Let V be the initial
odd unit and assume it and the total offset C are three-units. Let g be
the final connecting gap, and let d=gcd(3^N V,C). The last positive
offset alone gives C/2^D>=2^-g. Since d divides V,

    primitive grouped product = V*C/(2^D*d^2)
                              >= 1/(V*2^g).            (G3)

An odd last even-tail exponent ensures that C is a three-unit. Therefore
when V stays in a fixed finite set and g is bounded, this full grouping
cannot produce a product tending to zero at growing source height. The
J-family has V in such a finite set. This does not prove there are
infinitely many violating J-windows with these last-gap conditions; it
states exactly the case that a uniform argument would have to rule out
or treat differently. Fixed-r induction can delete a bounded final run,
but unboundedly many such deletions need a new cumulative bound.

The restricted repair is consequently open at this exact missing input.
The complete-group small-product computation itself is insufficient;
no universal impossibility for other groupings is claimed.

## Original and endpoint weights

Equations (F2)-(F4) refute automatic original payment at the end of the
short-period reserve. This is stronger than observing intermediate growth:
the entire completed chain, including its changed final even tail and
ternary normalization, remains unpaid.

The direct transport attempt has an exact failure as well. The source
and terminal pair both have j=2, so their natural weights are 4/R^2 and
4/F_r^2. From (F3)-(F4), for all r>=2,

    a(original)/a(exit) = (F_r/R)^2
                         > (81/4)*(81/64)^r.           (W1)

Any positive source pushforward b_exit has at least this original atom at
its endpoint, so b_exit<=C a is false for every C on these complete
short-burst families. The endpoint map is injective on the constructed
family: v3(F_r+1)=2r+1 recovers r, and then t. Later mergers remain
positive and uncontrolled.

The cost of transporting these prefixes is finite: r=O(log R), so their
signed path correction is summable under the original weights. This only
gives the usual bounded-error comparison with the positive exit source.
It does not estimate the exit's occupation. Replacing its original weight
by a fresh smooth endpoint envelope would lose the factor in (W1).
Long finite unpaid chains themselves do not refute E_N=o(N): their
source weights decrease, and every fixed tested source eventually pays.

Consequence: completing and compressing the periodic phase repairs its
representation and accounts for its prefix cost. It supplies no new
original-rank payment or all-time positive estimate. The next phase must
be carried with its original weight.
