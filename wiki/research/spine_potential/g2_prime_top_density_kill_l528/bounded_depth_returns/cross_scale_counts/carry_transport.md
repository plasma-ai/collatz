---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/carry_transport
title: "Selected translations and common-prefix carry transport"
desc: |
  Exact shifted CRT queries and affine transport retain the selected zero fibre;
  nonzero support separation and coherent rigidity leave its count open.
tags: []
sources: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:40:00Z
---

# Selected translations and common-prefix carry transport

***

**Standing.** Author-recorded mathematics and finite evidence. No
independent review is claimed. The uniform counting estimates and L528 remain
open. The [overview](_index.md) states the complete sketch and its gaps.

The coordinates, complete marginal sets, band labels, and equations (FH),
(6H), (F3), and (SB) are defined in
[the counting constructions](windows_counts.md). All counts deduplicate
ordinary integers; no word multiplicity or independent-residue law is used.

## Binary-aligned pairs

For `j_b=ceil(b/5)` retain only `a=p mod 2^(j_b)`. Every zero-translation
pair survives and the band-46 collision is removed. L4250 applies to this
restricted family without alteration. Its uniform collision estimate is open.

For the complete bands 3 through 60, the retained pair totals are 90,478
at j_b=ceil(b/5), and 5,047,477 at j_b=ceil(b/10). Both restricted C2
counts are zero. The complete collision enumeration has just the two
band-46 representations, and both fail either alignment filter. These are
finite identities, not bounds for the growing family.

Here is a precise reduction of the claimed binary saving. Let `A_j` be the
integers whose first j shortcut parity symbols are a prefix of the P5
language; the cut may occur inside a block. Put

    w_(b,j)(p)=#{a in F_b:a=p mod 2^j}.

Then, exactly,

    |H_b^Q|=sum_(p in P_b intersect A_j) w_(b,j)(p).          (A)

The future suffix grammar only bounds a nonzero weight by
`O(theta^(L_b-j))`. It does not show that a small proportion of the past
integers lie in `A_j`. To obtain the model's `Q^(-1)` saving, one needs
joint binary-prefix survival among the actual ternary past residues, not
just the suffix word count. The latter alone saves `theta^(-j)`.

Exact cylinder tests of (A):

| b | j | future count | past count | past points in A_j | max w | aligned pairs |
|---:|---:|---:|---:|---:|---:|---:|
| 18 | 4 | 2 | 2 | 2 | 2 | 2 |
| 22 | 5 | 3 | 2 | 0 | 2 | 0 |
| 40 | 8 | 209 | 71 | 9 | 63 | 478 |
| 46 | 10 | 653 | 159 | 8 | 132 | 782 |
| 54 | 11 | 3287 | 668 | 15 | 523 | 6054 |
| 60 | 12 | 10929 | 1550 | 19 | 1499 | 22382 |

At b=18 only one of the two partial-prefix past points matches an actual
future residue in this real band. This is why (A) keeps its weights rather
than replacing prefix admissibility by existence of a full future.

**Failure point: open.** The joint survival estimate in (A) is unproved.
Even proving the model-sized number of retained pairs would leave their
collision estimate to prove. Alignment is a valid correction, not a
completed absolute incidence bound.

## The shifted CRT operator

For prescribed b,t, count `r_b(t)` by writing `a=p+t`. The real interval is

    max(2^b,2^b+t) <= a < min(2^(b+1),2^(b+1)+t).          (I)

For partial forward and backward states the complete constraints are

    A=2^L, Q=3^K,
    r2=-E*3^(-O) mod A,
    r3=t+C*2^(-J) mod Q,
    r(t)=r2+A[(r3-r2)A^(-1) mod Q],
    a >= t+ceil((C+4Q)/2^J).                              (CRT-t)

The future congruence forces the completed forward blocks. The backward
congruence forces the completed past blocks of p, not of a. Refine the
smaller prime-power modulus. Once AQ exceeds the clipped interval width,
there is at most one ordinary a. Test that integer through the **remaining
full windows**, the future terminal depth, and the current depth of p.
Deduplicate accepted `(a,p)` pairs. The current p-depth guard is essential
when t is nonzero; it cannot be inherited from the future of a.

For a fixed state and interval `[lo,hi)`, its unfiltered lattice count is

    floor((hi-1-r(t))/(AQ)) - floor((lo-1-r(t))/(AQ)).       (FL)

This supplies an exact carry-quotient formulation, including the clipped
real interval and the positive oldest endpoint. It makes no independent
residue assumption. [the shifted CRT checker](evidence/_index.md) implements this operator and
checks its results against separately rebuilt complete marginal sets.

| b | t | state visits | singleton tests | distinct candidate integers | accepted pairs |
|---:|---:|---:|---:|---:|---:|
| 18 | 42000 | 77 | 13 | 12 | 1 |
| 36 | 42000 | 2421 | 452 | 365 | 0 |
| 46 | 1740118957192 | 16527 | 2743 | 2300 | 2 |
| 60 | 42000 | 232793 | 38519 | 31663 | 0 |
| 60 | 0 | 232793 | 38322 | 31546 | 0 |
| 60 | 1740118957192 | 232793 | 38442 | 31665 | 0 |

The b=18 hit is `(393212,351212)`. The b=46 hits are exactly the retained four-history fixture's
two representations. This tests a selected-translation carry
construction, not a larger brute-force orbit census.

The naive estimate for (FL) replaces it by interval length divided by AQ
with an error bounded by one. At the first singleton level that error is
the entire candidate. Applying it separately to the surviving history cells
leaves tens of thousands of candidates in the b=60 test. The full predicates
remove them, but no uniform estimate for that removal has been proved.

There is also no uniform fixed-depth pruning argument: for any compatible
fixed pair of prefixes and fixed t, the modulus and positive lower bound
are fixed, so every sufficiently wide translated band contains a lift.
Any exclusion must use refinement growing with b or aggregate arithmetic
of the carries. This observation does not refute such refinement.

For the factorial repair one must bound the two simultaneous equations
(6H), after excluding identical labelled representations, rather than
estimate the three large ordinary moments separately. For the separated
repair one must correlate (CRT-t) with the **actual weighted small-band
translation set**, not all t in the interval. The target input can be
stated exactly as an aggregate discrepancy bound for these floor pulses,
with the remaining predicates retained, strong enough for (F3) or (SB).
Neither the elementary floor error nor the valuation code supplies it.

**Failure point: open, not false.** The arithmetic distribution of the
determined singleton integers under the remaining two-adic and three-adic
tests is unproved. The operator itself is complete and tested. Its next
use should aggregate and cancel histories before applying absolute bounds;
merely raising the tested band does not advance this gap.

## Common-prefix transport

### A lossless selected-fibre code

For a in F_b, take its literal P5 prefix W through the first block crossing
`j_b=ceil(b/2)` shortcut steps. Write its exact state as `(J,O,E)`:

    2^J a_1=3^O a+E,
    ceil(b/2)<=J<=ceil(b/2)+3,
    (2/3)J<=O<=(3/4)J.

Retain a pair `(a,p) in F_b x P_b` only when

    a=p mod2^J, and
    p_1=(3^O p+E)/2^J is in D.                         (T1)

The same literal prefix W is then valid for p. Equality modulo 2^J forces
its first J shortcut parities; the extra terminal-D test is essential.
Both starts stay in their original band. All past guards on p, and the
complete original future guard on a, remain unchanged. For these pairs
define

    t=a-p,
    u=a_1-p_1=3^O(t/2^J).                             (T2)

This is cancellation of the **actual common deposit E**, not omission of
an affine carry. Retain the two-coordinate label `(t,u)`, so the original
integer translation has not been forgotten. Let `rhat_b(t,u)` count the
retained labelled pairs. In particular

    rhat_b(0,0)=N_b.

Indeed t=0 retains every original joint integer, and u=0 also forces t=0.
The code is not asserted to be injective on nonzero pairs within a band;
their actual multiplicities are retained.

### The nonzero cross-scale support is disjoint

For a retained pair with t nonzero, `|t|<2^b` and `2^J|t`. Thus

    O<=v3(u)=O+v3(t/2^J)
      < O+(b-J)log_3(2)
      < (2/3)b+J/12
      <= (17b+7)/24.                                  (T3)

Here `b-J>0` follows from t being a nonzero integer multiple of 2^J;
`log_3(2)<2/3`; and the lower bound is `v3(u)>=b/3`.
If b>=3 and `c>=(5/2)b`, then

    (17b+7)/24 < (5/6)b <= c/3.

Consequently a nonzero u from band b cannot equal one from band c.
This proves an exact cancellation/classification of all nonzero
**augmented-label** collisions in that separated range. It does not prove
that the original four-history collisions (FH) have disjoint support:
(T1) is an additional filter and equality of u is an additional equation.

The construction also works with `j_b=ceil(b/5)`. In that version

    (2/15)b<=v3(u)<(41b+20)/60,

so nonzero supports are disjoint when `c>=6b`, b>=3. This weaker prefix
filter provides actual retained nonzero pairs for the finite test.

### The common zero component

For b>=3, c>=(5/2)b, the exact result is

    sum_(t,u) rhat_b(t,u) rhat_c(t,u) = N_b N_c.        (T4)

Thus the separated energy of these augmented labels is

    Dhat_(5/2)(B)=2 sum_(b<c<=B,c>=(5/2)b) N_b N_c.    (T5)

Infinite P5 still forces `Dhat_(5/2)(B)>=(2/5)B^2+O(B)`.
But (T3) supplies **no upper bound** for (T5). It would be erroneous to
infer zero energy from disjoint nonzero valuation ranges. Algebraically,
in the space of square-summable functions on Z^2,

    rhat_b=N_b delta_(0,0)+g_b.

The separated g_b supports are orthogonal. Their common delta component
is precisely the unbounded component that the desired estimate must control.
Subtracting it deletes the information the consumer needs. The usual signed
subtraction of within-band terms leaves (T5) intact.

This is an exact failure point for the proposed repair: **nonzero-channel
orthogonality alone does not bound the zero channel**. It is not a proof
that a selected-zero carry bound is impossible, nor a refutation of (F3)
or (SB). In particular this successful classification cannot be reported
as `C3=o(B^3)` or `D_rho=o(B^2)` for the original translations.

### Finite tests, including surviving controls

[the transport checker](evidence/_index.md) regenerates the complete marginal sets by CRT,
constructs every retained pair by matching binary residues, replays the
prefix on both ordinary integers, and checks (T2)--(T3) with integers.
No interval or orbit census is used. The table is:

| b | retained at j=ceil(b/2) | retained at j=ceil(b/5) |
|---:|---:|---:|
| 18 | 0 | 0 |
| 22 | 0 | 0 |
| 40 | 0 | 68 |
| 46 | 0 | 0 |
| 54 | 0 | 573 |
| 60 | 0 | 1614 |

All retained pairs in these models are nonzero, since the original N_b
are zero. One full-window ternary example is

    b=40, a=1157610476636, p=1442575119452,
    J=11, O=8, E=5668,
    a_1=3708536297468, p_1=4621452811880,
    t=-284964642816, u=-912916514412, v3(u)=9.

The two original band-46 collision pairs are checked again as genuine
members of F_46 x P_46. The prefix filter discards them; that is not
a refutation or reclassification of the original collision equation.

The selected fibre is explicitly tested using the singleton bookkeeping
past sets at `(b,a)=(18,393212)` and `(46,86964497809404)`. These a's have
genuine complete future histories. Both pass (T1) at t=0, their labels
are `(0,0)`, and their ordered separated cross count is two. The singleton
past sets are **not** asserted to be the original P_b. This is the positive
control that prevents an unsupported zero-energy inference from (T3).

The native signed and quinary affine calculations are tested as well:

    3x-1: (a,p)=(644,580), (a_1,p_1)=(724,652),
           t=64, u=72; p has depth-two predecessor 516.
    5x+1: (a,p)=(32380,32188), (a_1,p_1)=(101188,100588),
           t=192, u=600; p has depth-three predecessor 4120.

Each pair lies in one ordinary band, its two depth-two forward blocks
end at depth two, and the quinary integers all satisfy `z=1 mod3`.
These are short-history controls, not claims about complete growing
windows. For q=3 or 5 and sign c, common-word transport always gives
`u=q^O t/2^J`: the sign cancels with the common deposit. Accordingly the
support-separation mechanism alone is not ternary-specific and asserts
no quinary exclusion. The positive 3x-1 depth-two fixed anchor z=4 survives.

**Standing:** (T1)--(T5) are proved at author standing and tested. A uniform
upper bound for their remaining zero channel is **open**. The generic
inference from disjoint nonzero supports to zero total cross energy is
**false**, with the retained two-band zero control as its counterexample.

## Coherent histories and fixed-point strips

The transport exposed a possible stronger repair: require the two
representations to be connected by literal forward P5 histories, then use
the bounded affine carries of those histories. This gives a real rigidity
lemma, but its applicability to the original (6H) is an extra condition.

For a nonempty P5 word W, write its affine map as

    f_W(z)=M_W z+(M_W-1)h_W,
    M_W=3^O/2^J>1,
    h_W=E/(3^O-2^J).

The single-block values are `h_2=4`, `h_3=8/11`. Composition gives

    h_(V after W) =
      [M_V(M_W-1)h_W+(M_V-1)h_V]/(M_VM_W-1),

a convex combination. Therefore, for every word,

    8/11<=h_W<=4.                                    (H1)

This proof retains the full deposit; h_W is its exact normalized value.

**Matched-multiplier rigidity, proved.** Suppose a and p are ordinary
P5 anchors and words U,V have the same multiplier M. If

    a-p=f_U(a)-f_V(p)=t,

then `t=h_V-h_U`. But a,p are multiples of four, while
`|h_V-h_U|<=36/11<4`. Thus t=0. If the paths are literal, equal starting
points and equal shortcut time force the same path as well. Equal
multiplier is equivalent to equality of both O and J, by unique prime
factorization.

**Synchronous displacement injectivity, proved.** Fix a shortcut duration
J>0 and a band I_b. On ordinary starts in that band whose next J shortcut
steps form a complete P5 word, the function

    z -> T^J(z-1)+1-z

is injective. To see this, its value is `(M_W-1)(z+h_W)`.
For two words of the same duration but different odd counts, the larger
M is at least three times the smaller. Hence the ratio of their M-1
factors is greater than three. In contrast, with X=2^b,

    (2X-1+4)/(X+8/11)<3.

The displacements cannot be equal. When the odd counts coincide, (H1)
and the four-unit anchor spacing give equality of the starts as above.

The exact finite test checks all 510 nonempty words of at most eight
blocks. It compares every pair in the same (J,O) group and finds no
nonzero integral parallel translation. The code also generates 85
literal same-band starts from their complete binary cylinders and
checks the synchronous displacement assertion on them. The proof is
the bound (H1), not this finite enumeration.

### Where this coherent-return repair fails

Neither (FH) nor (6H) says that their different a's, or their different
p's, are joined by forward P5 histories of a common duration or multiplier.
For the actual band-46 collision, ordered so a_1<a_2 and p_1<p_2,

    a_2/a_1<9/8,  p_2/p_1<9/8.

Every nonempty positive P5 path increases its start by more than 9/8.
Thus those two a's are not joined by such a path, and neither are the
two p's. This gives an exact counterexample to applying coherent-return
rigidity indiscriminately to all original two-representation collisions.
It does not refute a classification of the three-representation case.

One can define a new collision count which imposes the missing coherence.
Infinite P5 supplies coherent zero pairs along its actual one orbit, so
its zero fibre remains useful. The lemma then deletes nonzero coherent
pairs. Again, the remaining quantity counts pairs of joint points on a
single orbit; it has no established subquadratic upper bound. Applying
injectivity as if it bounded the number of different zero pairs would
reintroduce the one-hit-per-band error. No such bound is claimed.

**Standing:** (H1) and the two rigidity assertions are **proved** at author
standing. The unqualified implication from (FH) to their coherence
hypotheses is **false**, with the band-46 collision as a counterexample.
An effective coding of (6H) into controlled coherent-return exceptions
remains **open**. The fixed-point strip supplies a useful exact test for
any proposed coding, not the missing coding itself.
