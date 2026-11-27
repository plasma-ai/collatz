---
name: theory/models_computation/guarded_mod8/L1232_multiletter_reset_guarded_comparison/_proof
desc: "A nine-state C3 lift requiring a multi-letter reset has uniform phase mixing and nonnegative guarded comparisons on K6 and K8. Complete argument at author standing."
tags: []
sources: []
created: 2026-10-25T01:13:28Z
updated: 2026-10-25T01:13:28Z
---

# theory/models_computation/guarded_mod8/L1232_multiletter_reset_guarded_comparison/_proof

## Structure and the three reset columns

Use q,l in C3 and the nine-state action

    D0(3q+l)=3q+l+1 modulo 9,
    D1(3q+l)=3q+r(l), r=(0,1,0).

Neither letter has rank three: their ranks are nine and six. The word
1001 has rank three and acts by

    (q,0) -> (q,0),
    (q,1) -> (q+1,0),
    (q,2) -> (q,0).

All words commute with q-translation; hence rank is at least three.
The exact generated monoid has 90 elements: 9 of rank nine, 54 of rank
six, and 27 of rank three. Its rank-three elements have the factorization

    D_w=C_c J^t E_a,
    C_c[(q,l),q']=1_[q'=q+s_c(l)],
    E_a[q,(q',l)]=1_[q=q',l=a],

where J increments q, a,t range over C3, and

    s_0=(0,1,0), s_1=(0,2,0), s_2=(0,1,2).                (COL)

Thus its minimum ideal still has group C3, three column types and
three row types. The checker enumerates the monoid by closure and checks
each factorization. No inference from the three-state base's trivial
minimum group is made.

Prepending a letter acts on the column types by EXACTLY the base maps:

    c --0--> c+1 modulo 3,
    c --1--> (0,1,0)_c.                                  (BACK)

Indeed the unnormalized new column phase is
delta_b(l)+s_c(r_b(l)), where

    delta_0(l)=1_[l=2], r_0(l)=l+1 modulo 3,
    delta_1(l)=0,       r_1(l)=r(l).

Subtract its value at l=0. This gives the indicated s_(BACK(c)).
Appending any word to an already rank-three word preserves c: the
remaining action changes only t and a. These are matrix identities,
not asymptotic assertions.

The base fair-bit chain has stationary law

    pi=(2,2,1)/5.

The backward column chain has the same law by (BACK). Equivalently,
start a fresh fair diagonal word and stop when its product first has
rank three. Its eventual column distribution is exactly pi. To see
the equality without assuming optional stopping for a stationary law,
the column has stabilized forever once rank three is reached. The
chance of not reaching it in n bits is at most
(15/16)^floor(n/4), since any disjoint occurrence of 1001 suffices.
For a long fixed word, its column can be computed backwards from any
terminal column; the finite irreducible backward chain converges to pi.
The error from having not yet reset tends to zero. Therefore the
absorption distribution is pi. The exact 21-state transient quotient
resolvent independently gives (2/5,2/5,1/5) and mean first-reset length
16. The waiting language has not been replaced by a fixed-width window.

## 2 Uniform mixing from two reset profiles

Apply L1231 to the reset columns below. Fourier-transform q at a
nontrivial cube root zeta. The normalized
one-step transfer in the pi-weighted Hilbert space is A=T/2, where

    T=[[tau1, tau0, 0],
       [0,    tau1,tau0],
       [tau1+zeta*tau0,0,0]].

The twists can act on an arbitrary ancillary Hilbert space and vary
independently at every position. The following proof does not assume
that these unitaries commute. For a five-step product, let B_w be the
unnormalized single-word operator and y=2^-5 sum_w B_w v. Stationarity
and the exact variance identity give

    ||v||_pi^2-||y||_pi^2
      =2^-5 sum_(|w|=5) ||B_w v-y||_pi^2.                 (LOSS)

The sum of the squared norms of B_w v, with these probabilities, is
||v||_pi^2: the phase and ancillary factors are unitary, and the base
chain preserves pi. This is why nonnormal digit maps cause no problem.

The two words 10010 and 01001 reset the base. Their phase profiles are

    phi=(1,zeta,1), psi=(zeta,1,zeta),

respectively. Accordingly their outputs lie in the fixed subspaces
F_phi={phi tensor h} and F_psi={psi tensor h}, irrespective of all the
letter twists. Both profiles have pi-norm one, and

    |<phi,psi>_pi|^2=|(3 zeta+2 zeta^2)/5|^2=7/25.

If P,Q are these two subspace projections, then
||P+Q||=1+sqrt(7)/5 in every ancillary dimension. Retaining just these
two summands in (LOSS) proves

    ||v||_pi^2-||y||_pi^2
       >= (1-sqrt(7)/5) ||y||_pi^2/32.

Consequently every such five-step product satisfies

    ||A_1...A_5||_pi^2 <= 160/(165-sqrt(7)) < 80/81,
    ||T_1...T_n||_pi/2^n <= (sqrt(80/81))^floor(n/5).     (MIX)

Strict one-step contraction would be FALSE: take scalar twists
tau0=1, tau1=zeta and v=(1,zeta,zeta^2). Then Av=zeta*(1,zeta,1),
and both v and Av have pi-norm one. The reset-word proof is a genuine
multi-step repair, with no assertion that five steps is minimal.

The incomplete block has norm at most one after normalization, by
one-step Jensen and stationarity. The conjugate character has the same
bound. This proves uniform q mixing against every finite ordinary group
reader and every arithmetic twist, including the growing 3^M modulus.
The error after conditioning is bounded by a fixed constant times
3^M (sqrt(80/81))^floor(n/5). A sufficiently large fixed top-length
constant C in L1222 makes it tend to zero on the actual finite walls.
There is no fixed-M-to-growing-M inference.

The S3/base chain on 18 states is irreducible and aperiodic; exact
reachability from every state and return lengths 3 and 4 are checked.
Its stationary measure is uniform on S3 times pi. Together with (MIX)
this gives the unique positional law uniform on S3 x C3 times pi.
The ordinary S3 endpoint law is the full reader support from L1221.
The fixed low suffix resets the base to one fixed state, so the actual
terminal support is S3 x C3 with all 18 atoms 1/18+o(1). Direct exact
evaluation of 160 low bits gives terminal base 0 on both K6 and K8.
Only the existence of a fixed terminal base is needed for the proof.

[[theory/models_computation/guarded_mod8/L1231_reset_column_contraction/_index|L1231 proves the general reset-column projection criterion]].

## 3 The delayed kernel and its actual rate

The comparison class in this section consists of any fixed finite number
of diagonal blocks P_b or P_b tensor D_b, where the P actions are
representations of the same marked S3 pair. Forward crossings and both
markers are arbitrary natural matrices/vectors. Positive actual
free-degree relevance is retained. Different nonlocal lifts are not
silently included in the joint class.

Precisely, with Omega_H and the guard of L1222, a lower value Y in this
class with a positive free-degree coefficient on the chosen actual
boundary/support data cannot form a lexicographically weak pair with a
finite-range upper. The same conclusion holds for a natural upper in
this class, because its guarded weakness first forces exact boundedness
on these wall endpoints. The argument does not assert that every
nonzero value retains such a coefficient after the boundaries are fixed.

After an intact rank-three diagonal word, a path's base state agrees
with the actual base. Its relative q-coordinate is then constant while
it stays in that block. Thus the synchronized coordinates are
Q_i(g,q)=P_i(g) tensor J^q and the injection E_i(l). A plain P block
omits the q and l factors.

Pack a crossing together with subsequent steps until a target block
has read a rank-three diagonal word since the most recent crossing.
An intervening crossing restarts this waiting test. The resulting
macros partition every interior block path, with finite nonnegative
boundary factors. For a one-crossing macro b w, write
D_w=C_c J^t E_a. If the actual pre-crossing state is (g,q,l), its
actual phase after the macro is

    q_end=q+delta_b(l)+s_c(r_b(l))+t.

Its internal right reduced factor is therefore

    D_w E_a^T J^(-q_end)
       = C_c J^(-q-delta_b(l)-s_c(r_b(l))).                (RED)

It is independent of the wait length, the common phase t, and the
terminal base a. The ordinary product through w cancels with the
inverse endpoint group product, leaving P(b)^-1 P(g)^-1. The left
factor is the synchronized injection at (g,q,l). Multiplication by
the arbitrary nonnegative crossing preserves nonnegativity. Thus a
reduced macro depends only on the 324 decorations

    (g,q,l,b,c), g in S3, q,l,c in C3, b in {0,1}.

The checker verifies (RED) for all 486 combinations of rank-three
monoid element and q,l,b, independently of the monoid factor check.

The future reset column is independent of the past state and of the
crossing letter for fair bits. Its law is pi by the column construction above. Hence
the top frequency of a decoration is

    a_(g,q,l,b,c)=pi_l pi_c/36.                           (RATE)

These 324 rates sum to one. This is a sum over the full waiting
language, not the probability of any one guessed reset word.

All truncation obligations have a bound. A long macro has at most B-1
crossings, where B is the number of blocks. Each intervening diagonal
stretch avoids 1001, or it would already have synchronized. Disjoint
four-bit trials, together with the polynomial number of placements of
the fixed number of crossings, give polynomial times geometric decay
of the iid total macro mass. Diagonal products are 0/1, and the finite
crossing matrices contribute only a fixed multiplicative bound.
The actual periodic tail has a rank-three period product, so a fixed
number of complete periods bounds the lengths of tail macros as well.
Thus the fixed-cutoff, bounded-total-mass and subsequent R-to-infinity
argument of L1226 applies. It supplies ordered count polynomials at
the rates (RATE), with nonnegative coefficients. The two-piece
uniform-top argument is applied at fixed cutoff before the cutoff is
discarded. No independence between the actual top and its fixed low
tail is needed.

For boundaries, prescribe a leading word with B disjoint copies of
1001, and take a fixed low suffix containing B complete reset periods.
A path has fewer than B crossings, so one copy in each boundary is
entirely diagonal. All initial and final unsynchronized contributions
are consequently contained in fixed finite words. Their coefficients
are nonnegative, the leading word is common, and the suffix factors
are recovered from the actual terminal (g,q) and the known suffix.
They are not thrown away as lower-order errors.

Finally, a maximal free-degree term cannot contain a macro with several
crossings. For every internal base l, the word

    V_l=0^(3-l) 1001 0^(6+l)

fixes every (q,l), contains a reset, and has length 13. A power with
exponent divisible by its ordinary S3 reading order also reads the
group identity. Insert that diagonal loop at a positive intermediate
state between two crossings. It preserves the accepted path and
separates the crossings into different macros. A plain permutation
block uses a group-identity power of 1001. The insertion preserves
the ordinary reader and fixed boundaries; the actual q may move
within its full C3 endpoint fiber. Hence the largest active free
degree over all 18 compatible endpoints could be increased if such
a clustered maximal term existed, a contradiction. All highest-degree
macros therefore have one crossing and use (RED).

The same argument retains exact boundedness at degree zero: a positive
interior macro would give a positive free coefficient at some compatible
endpoint, since its finite word has positive top probability. If all
free coefficients vanish on the support, every such interior path
vanishes there exactly; only the fixed finite boundary sum remains.
This is the needed natural-upper conclusion, with no hidden growing
remainder and without deleting the positive-relevance condition on
the lower value.

## 4 Exact K6 and K8 brackets

The evidence entry point reconstructs each actual rational tail and
computes the forward nine-state and S3 products and the BACK column
strictly after every possible crossing position. The column recurrence
is independently checked against direct first-reset look-ahead at
258 positions per wall, including wraparound. The cyclic joint counts
sum to their exact periods. These are complete period enumerations,
not samples; the look-ahead checks test their column indexing.

All 324 brackets are strictly positive on each wall. The least certified
lower bounds are:

| Wall | Joint period | Worst (g,q,l,b,c) | Count | Top rate | Lower bracket |
|---|---:|---|---:|---|---|
| K6 | 3274476 | ((1,2,0),0,1,0,2) | 7474 | 1/450 | 1397941/10232737500 |
| K8 | 40455030 | (identity,0,2,0,2) | 45075 | 1/900 | 36734717/37926590625 |

Explicitly these margins are

    (5151/250)/450 - 20*7474/3274476,
    (26944/1000)/900 - 26*45075/40455030.

The logarithm inequalities are checked by exact integer powers. The
phase twist over one binary period is 1 for K6 and 0 for K8; the S3
orders are respectively 2 and 3. Altering the incoming group or phase
translates the count labels, while the top rates depend only on l,c.
Any incoming base synchronizes after a fixed prefix of the periodic
tail, changing counts by O(1). Thus the bounds cover every compatible
tail configuration required in the leading comparison.

The leading polynomial derivative replaces one factor by its positive
bracket. At positive degree it yields c R A_top^(d-1)>0 after the
fixed-cutoff errors have been chosen small. Maximize over all 18
compatible endpoint configurations. The maximizing later endpoint
has probability 1/18+o(1) on each sufficiently long finite wall.
The expected-number-of-increases argument of L1222 then supplies
arbitrarily many lower increases against a bounded natural upper.
If the natural upper is itself in this class, guarded weakness forces
its free degree to zero, and the delayed-kernel argument above bounds it exactly. This
completes the stated natural-upper comparison for the new multi-letter
reset class, with arbitrary fixed finite block count and the same
actual positive relevance as L1224.

## Integrality and controls

The comparison uses L1222's actual finite positive guarded CRT numerals,
prime to 3 and outside E4. A rational center prescribes finite low
residues only. Inserted return words establish positive coefficients;
they are not asserted to create new Collatz trajectories. The algebraic
reader lemmas also apply to words for the cyclic controls, but the
comparison requires its specified positive wall and strict tail bracket.
The positive cycles 5,7,10 for 3x-1 and
17,43,108,54,27,68,34 for 5x+1 remain uncertified.
