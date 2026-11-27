---
name: research/models_computation/ct_finite_orbits/eight_generators
title: Eight class transpositions from uniform halting
desc: |
  A two-phase FRACTRAN source controls the suffixes retained by a seven-row
  floor-mask interpreter. Seven branch transpositions and a parity bridge
  give Pi^0_2-completeness for every fixed count at least eight.
tags: []
sources: []
created: 2026-11-05T00:00:00Z
updated: 2026-11-10T23:09:19Z
---

# Eight class transpositions from uniform halting

***

## Statement and external premises

For every fixed k>=8, deciding whether k given distinct individual canonical
class transpositions have only finite group orbits on Z is Pi^0_2-complete
under computable many-one reductions. A canonical transposition swaps a+mt
with b+nt for every integer t, where m,n>0, 0<=a<m, 0<=b<n, and the two
progressions are disjoint. Finite orbit sizes need not have a common bound.

The reduction uses two external published results. Endrullis,
Grabmayer and Hendriks, *Complexity of Fractran and Productivity*,
arXiv:0903.4366v3, Theorem 2.2, proves that first-applicable-fraction
FRACTRAN halting on every positive integer is Pi^0_2-complete. The
[[../library/endrullis_grabmayer_hendriks_2009_fractran_productivity/_index|source
card identifies that uniform theorem and its exact version]].

For the prime choice, Dusart, *Estimates of some functions over primes
without R.H.*, arXiv:1002.0442v1, Proposition 6.8, page 8, states that for
x>=396738 there is a prime in

    x < p <= x(1+1/(25 log(x)^2)).

Only its consequence that every fixed relative interval contains a prime
at sufficiently large scale is used. The
[[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/proposition_6_8|source
statement supplies this external prime-interval premise]]; no independent
proof of that premise or tier inherited from its source card is asserted.

The source is first placed in a narrow interval using two phase primes.
A mask update then retains its unused suffix. An additive separation lemma
controls the resulting extra bits on every input, not only on the intended
simulation. The seven-row counter interpreter below uses a reserve to bound
malformed invariant sectors, and a parity bridge turns its rows into eight
individual transpositions.

## 1. Source preprocessing with only two phase primes

Let P=(f_1,...,f_s) be an arbitrary FRACTRAN program and let D_0 be the least
common multiple of its reduced denominators, with D_0=1 for an empty list.
Choose a rational rho>1 whose reduced numerator and denominator are both
greater than one and coprime to D_0, and choose a sufficiently small rational eta>0. Require

    rho+5eta < 1+1/(4D_0),
    rho+5eta-1 < 2(rho-eta-1),
    rho-eta > 1.

Such a rho can be chosen arbitrarily close to one: take rho=(b+D_0)/b
with a large b=1 modulo D_0. Then choose eta small enough for all three
strict inequalities.

Choose increasing target values for the roots inside
`(rho+2eta,rho+3eta)`. For one sufficiently large n>=2 choose positive
integers C_i=1 modulo D_0 so that

    g_i=C_i*f_i,
    g_i/rho^(n-1)

lies in a small neighborhood of the i-th root target. This is possible because
the mesh D_0*f_i/rho^(n-1) tends to zero. Write u_i=D_0*g_i, a positive integer.
Replacing f_i by g_i preserves every selected original index on every positive
input: the accumulated C_i factors are coprime to D_0.

Choose fresh primes p>q, arbitrarily large, with theta=p/q sufficiently close
to rho that all roots g_i/theta^(n-1) are strictly increasing and lie in
`(rho+eta,rho+4eta)`, while theta lies in `(rho-eta,rho+eta)`. The source list is

    p/q,
    g_1*(q/p)^(n-1), ... , g_s*(q/p)^(n-1).

It is in increasing numerical order. The prime-interval premise stated above supplies primes in every fixed
relative interval at sufficiently large scale. Taking q near x and p near
rho*x therefore gives such pairs at arbitrarily large scale. Trial division
and rational comparisons provide an effective search for the required pair. Choose p,q above every prime factor of all original
fractions and C_i, and above every u_i.

The copy rule p/q has priority and clears all q factors. If fewer than n-1
phase factors remain, no root applies. Otherwise a root moves n-1 factors
from p to q, updates the data by g_i, and exactly n-1 copies move them back.
Every arbitrary input therefore halts or simulates the original program after
a finite phase prefix. The total number of p and q factors is invariant.
For the converse, strip these fresh primes from any nonhalting original input
and start it with p^(n-1). Hence uniform halting is equivalent.

The common denominator is

    d=D_0*p^(n-1)*q.

Its copy numerator is D_0*p^n; its root numerators are u_i*q^n. There is always
at least the copy rule, including when P is empty. For their increasing
positive offsets r_i=m_i-d put

    M=sum_i 2^r_i,       ell=min_i r_i,       H=max_i r_i.

At sufficiently large scale, H+1<2ell and (H+1)/d<rho+5eta-1<1/D_0.
The mask M is even and nonzero. Its highest set bit is a genuine instruction.

## 2. Constants fixed before the prime scale

Put b=rho+5eta and choose a rational B_0>rho+eta. Choose an integer
U_0>2D_0*B_0^n, also above all u_i. For

    1<=u<=U_0,       -(n-1)<=j<=1,

the number (u/D_0)*rho^j is never one except for j=0,u=D_0. For positive j the
coprime numerator of rho obstructs integrality of u=D_0/rho; for negative j
its coprime denominator obstructs u=D_0*rho^(-j). Thus the finite nonempty
collection of absolute differences from one, excluding that exception, has
a positive minimum delta. If necessary enlarge U_0 rather than leave this
collection empty.

Shrink the allowed relative prime intervals so that, uniformly over this
finite collection,

    |(u/D_0)*theta^j-(u/D_0)*rho^j| < delta/2.

Set epsilon=delta/2 and choose an integer

    J_0 > (b-1)/epsilon + 2.

Finally increase the prime scale so that

    q > 2D_0*B_0^n,
    min(p,q) > J_0*max(U_0,D_0),
    epsilon*d >= 2,
    (H+1)/d < b-1,
    H+1 < 2ell.

All constants n,B_0,U_0,delta,epsilon,J_0 were fixed before this final scaling.

## 3. What arbitrary accepted fractions can do to the phase count

For every numerator m with d<m<=d+H+1, one has m<2d. If m contained at
least n+1 phase-prime factors, counting multiplicity, then

    m >= q^(n+1) > 2D_0*B_0^n*q^n > 2d,

a contradiction. Thus every such fraction m/d weakly decreases the total
number of phase factors in the current data N.

On a run whose phase count is constant, every accepted numerator has exactly
n phase factors and has the unique form

    m=u*p^a*q^(n-a),       0<=a<=n,       1<=u<=U_0,
    m/d=(u/D_0)*theta^(a-n+1).

The factor u is coprime to p and q. Since m/d>1, the choice of delta gives

    r=m-d >= epsilon*d.

The case a=n-1 is impossible: its fraction is u/D_0, and the interval
`1<m/d<b<1+1/D_0` contains no such rational with integer u.

For reference, a phase-preserving wrong fraction below the first genuine
copy p/q must have a<=n-2. Indeed a=n would require u<D_0 and would give
theta*u/D_0 <= theta*(D_0-1)/D_0 <1; a=n-1 was just excluded. Hence each such low
step strictly decreases the p exponent. This proves termination of a low-only
tail, but the synchronization proof below also rules out interleaving with
genuine copies.

## 4. A genuine offset has no short additive decomposition

Let r_* be any genuine offset. There do not exist t>=2 offsets r_1,...,r_t
of phase-preserving fractions in the preceding numerator range with

    r_*=r_1+...+r_t.

Such a relation has t*epsilon*d<=H, hence t<J_0. Writing m_j=d+r_j gives

    m_* = sum_j m_j - (t-1)d.                 (1)

Suppose first that m_*=D_0*p^n is the copy numerator. Let a_min be the least
p exponent among the m_j. If a_min<n-1, the terms at that exponent have,
after factoring p^a_min, coefficient q^(n-a_min) times a positive sum of
u_j. That sum is at most tU_0<p, so it does not vanish modulo p. The other
terms in (1) have larger p valuation. This contradicts the copy's valuation n.
The value a=n-1 is unavailable, so all a_j=n. Factoring p^(n-1) in (1), the
remaining expression is

    p*sum_j u_j - (t-1)D_0q,

which is nonzero modulo p because 0<(t-1)D_0<p. This again gives valuation n-1,
not n.

Suppose instead that m_*=u_*q^n is a root numerator. If any a_j=n, reduction
of (1) modulo q leaves p^n times a positive sum of u_j, lying strictly
between zero and q after the common p^n factor is removed. It cannot vanish.
Thus every a_j<=n-2, since a=n-1 is unavailable. Every m_j is then divisible
by q^2. The term -(t-1)d has q valuation exactly one, because
0<(t-1)D_0<q. The right side of (1) has valuation one, contradicting the root's
valuation n>=2.

This also forbids collisions between two differently shifted genuine masks:
an equality between their bit positions would write one genuine offset as
another genuine offset plus at least one accepted positive offset.

## 5. Uniform synchronization of the positive mask

Consider an infinite sequence of successful restarts with data N_t and masks
A_t. The shifted-floor interpreter gives

    N_(t+1)=N_t*(d+r_t)/d,
    A_(t+1)=M+floor(A_t/2^r_t)-1,             (2)

where r_t is a set bit of A_t, r_t>=1, and the fraction is integral. There
is no sentinel exception: the highest remaining bit is an instruction.

The mask recurrence is bounded eventually. Since r_t>=1,

    A_(t+1) <= M+A_t/2-1.

Thus after finitely many steps A_t<=2M-2, and this interval is invariant.
Since M<2^(H+1), all accepted positions then satisfy r_t<=H+1. Section 3
applies. The nonnegative phase count can decrease only finitely often, so on
a further infinite tail it is constant. All accepted positions on that tail
are at least epsilon*d and satisfy Section 4.

Starting at the beginning of this tail, define a shadow S_0=0 and

    S_(t+1)=M+floor(S_t/2^r_t).

The shadow is the sum of shifted copies of M inserted at preceding steps.
Different copies have disjoint set bits by Section 4, so there are no carries.
Copies shifted by more than H disappear, hence at most J_0 copies survive.
For t>=1, at any position r in the numerator range whose fraction preserves
the phase count, only the newest copy can have a bit: an older one there
would express its genuine original position as r plus at least one accepted
offset, contrary to Section 4. In particular, at the accepted position r_t,

    bit_r_t(S_t)=bit_r_t(M).                  (3)

Let e_t=S_t-A_t. From (2) and the shadow recurrence,

    e_(t+1)=1+floor(S_t/2^r_t)
                -floor((S_t-e_t)/2^r_t).

Because every shift is at least two, |e_t| contracts until |e_t|<=2; after
at most two further steps e_t belongs to {1,2}. In that range,

    e_(t+1)=1 if S_t modulo 2^r_t >= e_t,
              2 otherwise.

The first case has no borrow across the accepted bit, so (3) makes that bit
genuine. In the second case, a genuine one bit would be flipped to zero,
so an accepted bit must be nongenuine.

After a genuine acceptance, e=1 and the age-one copy of M has a bit at zero.
No other copy does: that would be an additive decomposition from Section 4.
This bit prevents borrowing at every following positive shift. Every later
accepted bit is therefore genuine as well.

An infinite nongenuine tail is impossible. Track any bit of a newly inserted
copy of M. Its position decreases by the accepted offsets until it passes
strictly below the next shift. It cannot land exactly at zero, since that
would be a forbidden additive decomposition, or a genuine first acceptance.
At its crossing it is at a positive position and contributes at least two
to the shadow's lower part. But a nongenuine acceptance requires that lower
part to be less than e<=2. This is a contradiction.

Consequently every infinite restart sequence eventually accepts genuine
fractions only. After the first late genuine acceptance, subtracting e=1
merely clears the shadow bit at zero. At every genuine instruction position
the actual mask therefore agrees with M. The first applicable source fraction
cannot be skipped. Any intervening applicable nongenuine bit would either
decrease the phase count, contrary to its constancy on this tail, or violate
(3). Thus the eventual selected-index sequence is exactly that of the source
FRACTRAN program on its current positive input. Uniform source halting rules
out the supposed infinite restart sequence.

## 6. A nonhalting source input survives the mask update

For a nonhalting original program, start a proper source input with exactly n-1 phase factors, initially all p,
and with A=M. We maintain A=M+B_low, with every bit of B_low below ell.
Because H+1<2ell, a genuine accepted position r>=ell shifts every old low bit
out. The new mask from (2) is

    M + (M >> r) - 1.

The subtraction removes the accepted low one bit without borrowing. Its
remaining low bits are exactly the positive differences r_j-r between
higher genuine positions and the accepted one. They lie below ell and do not
overlap M.

If the accepted rule was a root, all n-1 phase factors are now q. Higher
rules are roots too. Their difference numerator is

    d + (u_j-u_i)q^n,

which has p valuation zero and q valuation one, since p>|u_j-u_i| and n>=2.
The reduced denominator requires p^(n-1), absent from the current data.
Such dirty bits are inapplicable.

If the accepted rule was the first copy, every higher rule is a root. The
difference numerator

    d + u_jq^n - D_0p^n

is divisible by neither p nor q. Its reduced denominator requires n phase
factors, whereas the current input has only n-1. It too is inapplicable.
Thus every next selected rule is the intended first applicable genuine rule.
The dirty-reset interpreter reproduces the entire nonhalting source run.

## 7. The bounded mask map and reserve constants

Use the M,d constructed above. In particular M>=2 is even and contains
only genuine program bits, with no additional sentinel. Let H be the highest set-bit index of M, and set

    a=4(H+2)(M+2),       L=a(d+1).

For even A with M<=A<=2M and N>=1, find the least r>=0 such that bit r of A
is one and d divides (d+r)N. If none exists, halt. Otherwise set

    N'=(d+r)N/d,
    A'=M+floor(A/2^r)-1.

Because A is even, r>=1. Hence N'>N and A' is even with M<=A'<=2M-2.
The highest set bit is also tested and is executed when applicable; mask
exhaustion, rather than a top sentinel, means halting. For arbitrary A, that
bit need not be a genuine instruction of M.

## 8. Exact seven-row interpreter

Use nonnegative counters D,Y,Z,W,Q,U,V,B,K,E,T. Every row increases T by one.
The sector invariants are

    I=B+Y,       J=K-Y-W-V,       R=U+V.

The intended sector is I=M+1,J=M,R=d-1. Omitted coordinates do not change.

| row | guard | update apart from T+1 |
| --- | --- | --- |
| halve | W=0,Y>=2,K>=2 | Y-2,Z+1,B+2,K-2 |
| scan | B>=M,K>=M+1,Z>=1,D>=1,U>=1,E>=4 | D-1,W+1,Q+1,U-1,V+1,K+2,E-4 |
| wrap | B>=M,K>=max(M+1,d-2),Z>=1,D>=1,U=0,V=d-1,E>=max(0,5-d) | D-1,W+1,Q+2,U+(d-1),V-(d-1),K+(2-d),E+(d-5) |
| mask | D=0,W>=1,Z>=1,B>=1,E>=1 | Y+1,Z-1,B-1,K+1,E-1 |
| restore | Z=0,W>=1,Q>=1,K>=1 | D+1,W-1,Q-1,K-1,E+1 |
| grow | W=0,Y=0,V=0,U=d-1,B=M+1,K=M,Z>=1,Q>=1,D>=1 | D+1,Q-1,E+L |
| restart | W=0,Y=0,V=0,U=d-1,B=M+1,K=M,Q=0,Z>=1,D>=1,E>=M+1 | Y+(M+1),Z-1,B-(M+1),K+(M+1),E-(M+1) |

All decrements are guarded. I,J,R are preserved by every row. The sum of all
eleven counters is constant except at grow, where it rises by L+1.

In the intended sector, B>=M means Y<=1, and K>=M+1 means Y+W+V>=1. Thus
halve is separated from scan/wrap. The latter have D>=1, whereas mask has
D=0. Restore has Z=0. Grow/restart have Y=W=V=0 and therefore K=M, which
excludes scanning. The two scan rows and grow/restart are separately
distinguished by U and Q. Hence the intended sector is deterministic.

## 9. Counter macro semantics

A dirty canonical configuration for (A,N) has

    D=N, Y=M+1, Z=(A-M)/2, W=Q=V=B=0,
    U=d-1, K=2M+1,

with arbitrary T and sufficient E. The effective floor-mask is Y+2Z-1=A.
Before halving at candidate r, put

    q_r=floor((d+r)N/d).

The data coordinates have D=N,W=0,Q=q_r-N,V=(d+r)N mod d and U=d-1-V.
The current effective mask Y+2Z-1 is floor(A/2^r); after the first candidate
Z=0 at this stage.
Halving leaves Y=0 when the current bit is one and Y=1 when it is zero.
If the bit is zero, or it is one and V>0, copying D to W takes exactly N
steps. The quantity d(Q+D)+V rises by one each time. Mask restoration then
moves Z to Y, and data restoration returns W to D while decreasing Q by N.
This advances the candidate numerator by one and changes the residual mask
from A_r to floor(A_r/2).

At a successful candidate r, Y=0 and Z=(floor(A/2^r)+1)/2. Growth changes
D from N to N'=(d+r)N/d. Restart then leaves

    Y=M+1,       Z=(floor(A/2^r)-1)/2,

which is exactly the next macro mask A'. If the remaining mask is zero,
Y=1,Z=0 and the run stops. If the remaining mask is one, Y=2 halves to
Y=0,Z=1, correctly executing that highest remaining bit if it is applicable.

The B bound is respected whenever A<=2M: after the first mask restoration,
Y=A/2+1<=M+1, and later residual masks only shrink. The identity
K=M+Y+W+V gives K>=2 during halving, K>=d-2 at a wrap, and K>=W during
data restoration. At the copy endpoint Q=q_(r+1)>=N, so every one of the
N quotient decrements during data restoration is legal.

Before a restart, there are at most H+2 tested candidates. Scanning spends at
most 4(H+2)N reserve. The quantity Y+2Z starts at A+1<=2M+1 and decreases
once per mask step, so those steps spend at most 2M+1 more. Restart spends
M+1. Thus total reserve expenditure is at most

    4(H+2)N+3M+2 <= aN.

An accepted r>=1 gives g=N'-N=rN/d>=N/d, so Lg>=aN'. Starting with E>=aN
pays every step, including the next restart, and leaves E>=aN'. Hence every
infinite dirty-mask macro run lifts to an infinite counter run.

## 10. Every counter configuration

In the intended sector, a path avoiding grow/restart has Y+2Z nonincreasing;
mask decreases it. Eventually there are no mask steps, then no halve steps,
and finally only scans decreasing D or restores decreasing W. Such a path
is finite. Growth decreases Q and then restarts or stops. Every infinite
path therefore restarts infinitely often.

After any restart, the effective A=M+2Z is even and at least M, and D>=1.
If A>2M, the first, inactive bit r=0 is scanned. Its mask restoration would
need Y=A/2+1>M+1. Instead B reaches zero while Z remains positive, and no
row applies. Consequently any infinite path reaches a dirty canonical
configuration with M<=A<=2M. Its later macro masks lie below 2M.

Suppose the dirty-mask map terminates for every even A in [M,2M] and every
N>=1. Then every intended-sector counter path terminates. Determinism and
the increasing nonnegative clock imply every weak component is finite:
each component is the finite-depth, finitely branching predecessor set of
one terminal vertex.

If any of I=M+1,J=M,R=d-1 fails, grow and restart are disabled. The invariant
values cannot change along undirected edges, and the total nonnegative
counter sum is conserved. The entire component lies in a finite simplex.
This also handles overlapping guards in malformed sectors.

Thus uniform termination of the bounded mask map implies that all counter
components are finite. Sections 3--5 establish this termination whenever the
original FRACTRAN program halts uniformly. Conversely, Section 6 supplies an
infinite bounded-mask trajectory from a nonhalting source input, and the
reserve calculation lifts it to infinitely many distinct clocked vertices.
This proves the required equivalence for the entire nonnegative counter
lattice.

## 11. Eight individual canonical transpositions

Choose distinct primes p_i for the eleven counters and put b_i=p_i^F,
where F is a positive common multiple of every p_j-1. Then the bases are
pairwise coprime, p_i divides b_i, and b_j=1 modulo p_i for j!=i. Every
nonzero integer has a unique whole-base decomposition

    x=u product_i b_i^c_i,       c_i>=0,

where u is signed and no whole b_i divides u. Proper factors of the bases
may remain in u. A branch's guard is compiled using

    c_i=t       : x=b_i^t modulo p_i b_i^t,
    c_i>=t>0    : x=0 modulo b_i^t.

Combine compatible tests on the same counter, omit vacuous bounds, and use
CRT across the distinct prime supports. This gives one canonical source
class r(d_0). Lower tests are exact; an exact test implies the decoded
exponent is t, but may exclude residual labels. When u=1, every true exact
test passes because all other bases are one modulo p_i. Thus the tests are
sound in every residual sector and complete in the residual-one sector.

For the branch translation delta, including the E and T updates, define

    lambda=product_i b_i^delta_i.

Every decrement has an explicit lower or exact guard, so the denominator
of lambda divides both r and d_0. Put r'=lambda r and d'=lambda d_0.
These are integers with 0<=r'<d'. The single canonical transposition

    tau_{(2r)(2d_0),(2r'+1)(2d')}

swaps an even source class with an odd target class. Add the parity bridge
J=tau_{0(2),1(2)}. Contracting its pairs gives exactly the selected counter
edges. For nonzero payloads every signed residual sector is a subgraph of
the counter graph, since multiplication by lambda preserves u. Finite
components remain finite after deleting edges. The residual-one sector
retains the complete infinite witness when the source does not halt
uniformly. Replacing each contracted vertex by its two bridge endpoints
preserves finiteness of components.

The lower-only scan row includes payload zero. Its homogeneous map sends
zero to zero, so the lifted edge is just {0,1}, also an edge of J. Exact
tests exclude zero. The inverse image of payload zero under any branch is
again zero, so {0,1} is a separate finite orbit.

The seven translation vectors are distinct; their independent
prime supports make the seven multipliers distinct. They all have
clock-base exponent one, so no branch has slope one or equals J. Every
guard has a nonempty box of counter configurations, hence a nonempty
source progression. We obtain exactly eight distinct individual canonical
class transpositions.

For fixed k>=8, replace J by k-7 disjoint restrictions

    tau_{(2j)(2(k-7)),(2j+1)(2(k-7))},       0<=j<k-7.

Their edge sets partition the bridge and preserve the orbit graph. These
restrictions have slope one and are distinct from one another and all
seven branch transpositions. This gives Pi^0_2-hardness at every such
fixed length, with no efficiency bound on the constants.

## 12. Membership and scope

For a finite computable list of involutions, the orbit of x is finite if
and only if some finite set containing x is closed under all the
involutions. Such a finite set is a decidable certificate. The statement
that all integer orbits are finite therefore has the Pi^0_2 form

    for every integer x there exists a finite generator-closed set
    containing x.

Together with the reduction this proves the stated completeness result.
No conclusion about three through seven generators follows from this
argument, and no optimality or publication-novelty claim is made.

## Checks and standing

The [independent whole-conclusion examination](evidence/verify/uniform_8/report.md)
returned refutation-failed for the frozen argument, with the uniform-FRACTRAN
and prime-interval theorems retained as external premises. Its independent
checker reads the frozen table and rejects four deliberate faults. The review
covers the parameter choices, arbitrary mask and counter configurations, signed
residuals, zero, the exact count, padding and membership. No claim tier,
publication novelty or optimality is asserted. The statement is the claim card
[[theory/models_computation/L13480_eight_transposition_finite_orbit_completeness/_index|L13480]].

From the repository root, run

    uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/evidence/eight_generators.py
    uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/evidence/eight_source.py

The first standalone checker tests the seven-row table, complete bounded-mask
macros, the cutoff for larger malformed masks, the mass and sector identities,
and literal CT edges on signed residual labels and guard boundaries. The
second concerns the source preprocessing and mask synchronization. Both use
exact arithmetic and explicit failures under ordinary and optimized Python.
Their finite coverage supplements the universal proofs above.
