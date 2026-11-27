---
name: theory/models_computation/source_elimination/L13112_complete_power_reference_bound/_proof
title: "Complete power-bank reference bound: proof"
desc: "A complete inverse cut, one finite ordinary kernel and exact transfer of the original price prove the unbounded odd-excess obstruction."
tags: []
sources: []
created: "2026-10-30T07:48:05Z"
updated: 2026-10-30T08:04:30Z
---

# Complete power-bank reference bound: proof

***

## Statement

Let N>=41 satisfy N=41 mod486, put

    X=2^N, n=(512X-1129)/729, K=v3(X-2894).

Then n is a positive odd integer and K>=6 is finite. For every s>=0,
every positive q<n, and every native shortcut 3x+1 word from q to
S_(N+s)=3^(N+s)-1, its odd count b satisfies

    b > N+s+K.                                             (1)

There is no bound on its even count or total length. The proof uses the
finite reference kernel below. It is a constraint on these power-exit
banks, not nonpayment at every source cut. Larger odd excess, other cuts
and numerical mergers remain available.

This is related to L5280's positive-reference method, which was reread.
The additional ingredient here is the complete reverse cut at N+s and
an exact finite forward-orbit kernel for every nonnegative power shift;
it does not assert novelty for positive comparison arguments generally.
L5254 concerns a different packet family and a bounded fractional excess.

## Complete reverse cut, without a budget hypothesis

Let M=N+s. An incoming payer must have b>M odd letters. Indeed, in shifted
coordinates every positive O multiplies by3/2 and every positive E does
not increase the state. If b<=M, its endpoint would satisfy

    3^M <= (3/2)^b(q+1) < (3/2)^M*2^N <=3^M,

because q+1<=n<2^N. Thus the incoming word has at least M letters.

Reverse its final M letters from S_M. After j of these letters, with o_j
odd inverses, the actual unshifted state has the exact expression

    x_j=2^j*3^(M-o_j)-c_j,
    c_0=1,
    E: c ->2c,
    O: c ->(2c+1)/3.                                      (2)

For j<=M the leading term is an integer. Actual integrality therefore
makes every c_j an integer; the O step cannot evade this argument before
its o_j reaches M. Each c_j is positive, and an O does not increase a
positive integer c. If p of the first M letters are E, their last state is

    Z=3^p*2^M-c,  c in H_p, 1<=c<=2^p,                    (3)

where H_p is the complete inverse 3x-1 shadow tree from1 with exactly p
E letters and arbitrary O letters. This auxiliary shadow is not claimed
to converge under the forward 3x-1 map. Its fixed point at1 permits padding
with initial O letters. Consequently every finite word witnessing c in H_p
can be embedded into the first M letters whenever its length is at most M.

The remaining inverse word V has length ell and odd count v. Writing its
unshifted inverse numerator constant as B>=0 gives

    q(X)=[2^ell(3^p*2^s X-c)-B]/3^v
        =alpha X-beta,
    alpha=2^(s+ell)*3^(p-v), beta=(2^ell c+B)/3^v>0.        (4)

The full odd count is b=M-p+v. Define d=v-p=b-M, which is positive for
a payer. Equations (2)-(4) retain the original q and full donor clock
M+ell. They discard no initial reserve, separated E block, or nonpower donor.
They are a different cut of the complete bank, not a theorem that it pays.

## The positive reference kernel

Set

    X0=2894, n0=(512X0-1129)/729=2031, theta=512/729,
    Q=floor(theta*X0)=2032.

Exact direct iteration of every integer q0=1,...,2032 reaches the {1,2} cycle.
Across these trajectories the maximum is638468. The complete H_p sets needed
below are

    H_0={1}, H_1={2}, H_2={3,4}, H_3={6,8}, H_4={11,12,16}.

Their completeness follows by starting with H_0, applying E, and retaining
every possible O interruption. An O strictly decreases c>1, while the O loop
at1 changes neither state nor cost. Independent finite-state traversal of
(c,p) gives the same sets in `wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/evidence/util/core_checks.py`.

For every p,s>=0 and c in H_p, consider

    Z0=3^p*2^s X0-c.                                      (5)

If any such Z0 is in one of the2032 trajectories, then p<=4, since
3^5*2894-2^5>638468 and the lower bound increases with p. The corresponding
finite s bounds leave39 triples (p,s,c). The entire intersection has exactly
one row:

    (p,s,c,q0,ell,v)=(1,0,2,2031,9,7), Z0=8680.           (6)

Its alpha is 3*2^9/3^7=theta. Targets are all above2, so repeatedly cycling
at1/2 produces no extra row. This is an exact finite input to the proof,
recomputed without cached results. `wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/evidence/util/reference_bank.py` and `wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/evidence/util/core_checks.py` use
separate shadow traversals and both recover (6).

## Transfer of the kernel to every originally priced bank

Suppose a putative actual payer in (4) has d<=K. The difference between its
numerators at X and X0 is

    2^(s+ell)*3^p*(X-X0),

divisible by3^v. Its reference specialization q0=q(X0) is therefore an
integer. It is positive and V is a genuine native inverse path from Z0:
a first nonintegral denominator3 cannot be removed by later inverse E or O;
thus final integrality forces integrality at every prefix. Starting from
positive integer Z0, each such inverse step stays positive.

Now

    n-q = (n0-q0)+(theta-alpha)(X-X0).                     (7)

If alpha>=theta, strict actual payment implies q0<n0. If alpha<theta,
equation (4) and beta>0 instead give q0<alpha X0<theta X0. In either case
1<=q0<=2032, so (6) applies. But (6) gives q0=n0 and alpha=theta, making
(7) zero. This contradiction proves (1). In particular the argument does
not discard payers with nonpositive leading price margin.

No cycle-exclusion inference is drawn from the auxiliary 3x-1 shadow.
The actual original, donor, reference states and finite trajectories are
ordinary positive integers. They provide the finite kernel and integrality
used above; arbitrary rational or 3-adic reference states would not give (6).

## Consequence for finite ternary codebooks

For P=243*2^3940 and N(t)=527+P*t, the valuation v3(2^P-1)=6 implies
that for every m>=0 there is a unique residue r_m mod3^m satisfying

    2^(527+P*r_m)=2894 mod3^(m+6).

For completeness, write g=2^P. The elementary lifting identity gives
v3(g^(3^m)-1)=m+6. From a solution r modulo 3^m, the three candidates
r+d*3^m, d=0,1,2, change the next normalized residue by a nonzero
multiple of d modulo 3. Exactly one solves the next congruence. The
initial congruence holds modulo 3^6, so induction gives the asserted
unique compatible residues. Every positive t in that residue class has
K>=m+6, so (1) excludes every payer to every S_(N+s), s>=0, with odd excess
b-(N+s)<=m+6. Such positive ordinary t exist for every m.

Therefore a finite list of fixed reduced bank words, even with different
nonnegative shifts and arbitrarily long symbolic initial O bulks, cannot
cover this family if its odd excesses are bounded. This is an ordinary-input
statement, not an asserted positive integer realizing an infinite limit.
No ordinary integer realizes the coherent 3-adic parameter: equality at
all precisions would force the rational power 2^(527+P*t) to equal2894,
which is not a power of2. A source-dependent unbounded construction is not
excluded. Its useful first mismatch remains to be constructed.


## Current verification and controls

This is an author derivation with exact executable finite evidence. It has
not undergone an independent adversarial review. The finite kernel, whole
reverse-cut identities and all four stipulated 3x-1 and 5x+1 positive cycles
are checked by the linked evidence. The auxiliary minus-map inverse tree
does not assert termination for that map. The original family prefix's
second O is not native on either control. The result is about the specified
3x+1 affine family, not a common argument excluding the controls' cycles.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/_index|The research sketch retains the unrestricted acquisition and arbitrary-original gaps]].
