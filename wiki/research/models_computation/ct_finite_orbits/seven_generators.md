---
name: research/models_computation/ct_finite_orbits/seven_generators
title: Toward seven class transpositions
desc: |
  A finite carry quotient and a modified mask reset isolate possible
  seven-generator reductions. Exact counterexamples show why the remaining
  phase guards cannot simply be discarded.
tags: []
sources: []
created: 2026-11-05T00:00:00Z
updated: 2026-11-05T00:00:00Z
---

# Toward seven class transpositions

***

The [[research/models_computation/ct_finite_orbits/eight_generators|eight-generator
construction supplies the uniform-halting reduction, its narrow FRACTRAN
source and its seven-row interpreter]]. The target here is six individual
branch transpositions and one bridge, preserving finite components on every
integer. The arguments below are author-recorded research, not an
independently examined seven-generator theorem.

There are two concrete routes: contract a finite carry matching to combine
scan and wrap, or implement a modified reset within an existing finite
header. Either would give the smaller reduction if a uniform effective
compiler realized its complete guarded graph by seven canonical CTs,
preserving component finiteness and controlling signed residual sectors,
zero and malformed configurations. Together with the existing Pi^0_2
membership argument, this would prove Pi^0_2-completeness at seven. An
abstract six-row table, or equality of translation vectors, does not supply
that compiler.

## A finite carry quotient

Use the counter conventions of the eight-generator interpreter, but take
U+V=d instead of d-1. Ordinary copying has U>=1 and update

    D-1, W+1, Q+1, U-1, V+1, K+2, E-4, T+1.

Introduce the matching H, with T unchanged:

    U=0, V=d, K>=d:
      U+d, V-d, Q+1, K-d, E+(d-1).

It preserves d(Q+D)+V, K-Y-W-V and the proper total. Normalize to
0<=V<d. A copy step from U>=2 becomes an ordinary scan; a step from U=1
followed by H becomes the original wrap, including its E change d-5.
The remaining rows use their complete guards, with the zero-remainder
acceptance endpoint changed to U=d,V=0. Their translations commute with
H wherever both paths are legal. Missing reserve-limited edges only delete
edges of the normalized graph; sufficiently funded proper runs survive.

Retain D,Y,Z,W,B,T and replace the other coordinates by

    R=U+V,    C=dQ+V,    P=K+U,    F=dE+(d-1)V.

The integer kernel is exactly the direction of H. On R=d a fiber has at
most two points, and a nontrivial fiber is the actual carry pair
(U,V)=(0,d),(d,0). In the correct sector K=M+Y+W+V, so an endpoint with
V=d has K>=d and really can normalize. This last conclusion does not
follow from R=d alone.

The proper total descends because

    U+V+Q+K+E = P+(C+F)/d.

Thus contraction preserves finite components in the correct sector.
Wrong invariant sectors still have no growth, and their conserved total
bounds finitely many original tuples before taking the image. The retained
clock keeps an intended nonhalting path infinite. This gives a sound
abstract six-row quotient.

Its missing guard is explicit. With v=C mod d, normalized coordinates are

    U=d-v, Q=(C-v)/d, K=P-d+v, E=(F-(d-1)v)/d.

The scan rejection condition remains Y+W+v>=1. At Y=W=0 it requires
C not divisible by d, while acceptance requires the complementary zero
remainder. Neither this complement nor the image-lattice and reserve
conditions have been compiled into one source progression per row. For
example, in the literal code b^C with integer b>1 and d>=3, any AP containing
b and b^2 also contains b^d: b^2-b divides b^d-b. Such an AP cannot accept
every positive remainder and reject remainder zero. This only rules out
that literal test. Keeping K restores its convenient lower-bound guard but
also keeps the carry motion K-=d and its extra helper.

## A reset with a reusable source proof

The narrow source of the eight-generator construction has

    d=D_0 p^(n-1)q,    n>=2,
    M=sum_i 2^r_i,    ell=min_i r_i,    H=max_i r_i,
    H+1<2ell.

Its first fraction is p/q, with numerator D_0 p^n; the roots have numerators
u_i q^n. Consume its phase-count and additive-separation lemmas: accepted
fractions with offsets at most H+1 cannot increase the total p,q valuation;
on a constant-phase tail their offsets are at least epsilon*d; and no
genuine offset is a sum of two or more such phase-preserving offsets.

Keep the constant J_0 from that source construction. Increase its prime
scale so epsilon*d>=J_0+4 and distinct genuine offsets differ by at least
J_0+4. The finitely many limiting fraction values have positive gaps, so
the same effective prime search supplies these conditions.

For positive even A and positive N, select the least applicable set bit r
and replace the mask rule by

    N'=(d+r)N/d,       A'=M+floor(A/2^r)+1.       (1)

No applicable bit means halting. Since r>=1 and the selected suffix is odd,
A' is even. The interval [M,2M] is invariant. From arbitrary positive even
A, the inequality A'<=M+A/2+1 eventually bounds A by 2M+2, so every later
accepted position is at most H+1.

To prove uniform termination, suppose an infinite run exists and pass to a
constant-phase tail. Define

    S_0=0,       S_(t+1)=M+floor(S_t/2^r_t).

The shadow is a sum of shifted copies of M. Additive separation makes their
bits disjoint. At most J_0 copies survive, and each copy's bit gaps exceed
J_0+3. Hence S_t has no J_0+1 consecutive one bits. At every phase-preserving
position r, only the newest copy can contribute: an older contribution
would decompose a genuine offset. Therefore bit_r(S_t)=bit_r(M) for t>=1.

For e_t=A_t-S_t, one has e_t>=1 and

    e_(t+1)=1+floor((S_t+e_t)/2^r_t)-floor(S_t/2^r_t)
             <=1+ceil(e_t/4).

Eventually e_t is 1 or 2. Adding either value cannot carry into a position
r>=J_0+3, since that would require a forbidden run of consecutive ones.
The actual mask and M therefore agree at every phase-preserving candidate
position. Every eventual acceptance is genuine, and all genuine bits are
present, preserving the first-applicable priority. This contradicts uniform
halting of the original source.

Conversely, start a nonhalting source input with exactly n-1 phase factors
and A=M. After a genuine acceptance at r, the new low bits are

    {1} union {r_j-r : r_j>r is genuine}.

They lie below ell. Indeed, (M>>r) has bit zero but no bit one, so adding
one produces exactly this set. The bit at one requires the fraction
(d+1)/d, whose denominator needs n phase factors. After a root, each
difference numerator d+(u_j-u_i)q^n requires the absent p^(n-1). After a
copy, each d+u_j q^n-D_0 p^n requires n phase factors. Thus all new low bits
are inapplicable, and the original infinite run survives. Uniform halting
of (1), even restricted to A in [M,2M], is therefore equivalent to the
original uniform-halting problem.

At acceptance Y=0 and Z=(floor(A/2^r)+1)/2. The reset Y+=(M+1), with Z
unchanged, realizes (1) exactly under A=Y+2Z-1. Its reserve charge increases
by one relative to the eight-generator reset. This suggests identifying
Y=0 with Y=M+1 in a bounded header. The identification must retain the
complete reset guard, including Q=0, and exclude Y=1 from halving.

## Why the completed-growth guard matters

The narrow source itself gives a counterexample to dropping Q=0. Use its
uniformly halting preprocessing of [1/2]:

    D_0=2, n=15, p=5711, q=5167, g=9/2,
    ell=2p^14(p-q), H=9q^15-d, M=2^ell+2^H.

Put A_*=M+(M>>ell)+1 and N=p^13 q x, initially x=1. The low bits of A_*
are 1 and H-ell; both require fifteen phase factors and are inapplicable.
The first applicable bit is always the copy at ell, and its reset returns
exactly A_*. A pending quotient Q_0 merely adds dQ_0 to the division
accumulator, leaving every remainder unchanged.

Resetting before growth therefore preserves D=N and adds (p-q)N/q to Q.
After q=5167 such passes, growing and then resetting gives

    N'=545N,       A'=A_*.

Since 545 is odd and smaller than q, the phase distribution and oddness of
x persist. The genuine source from each bank input makes one copy and then
halts; the relaxed reset instead repeats forever.

This path can be funded. In the plus-one variant, the clocked restart
spends M+2 reserve units. Remove T and increase each nongrow reserve update
by one, so those rows conserve proper mass and restart spends M+1. Keep
the grow update E+=L. With the source constants
a=4(H+2)(M+2), L=a(d+1), and b=qa, E>=bN pays the postponed passes. At the
bank's return conservation gives

    E'=E+(L-1)544N >= b(545N).

Thus the failure is an infinite growing component, not a long finite
excursion. An unconditional cyclic header is unsafe even for the intended
narrow source.

The clock removal itself preserves the original finite-component argument.
In the unrelaxed correct sector, each terminating deterministic component
has one terminal vertex. Proper mass never decreases forward, so that
terminal's mass bounds every predecessor and leaves only finitely many
counter tuples. Wrong sectors still have conserved mass. An intended
nonhalting source has unbounded data and remains an infinite component.

## Restoration mergers also need their endpoint guards

On (D,Y,Z,W,Q), identifying mask and restore in the same orientation kills
the vector k=(-1,1,-1,1,1). During restoration, a point with W=Y=F+1,
where F=floor(A/2^r), aliases a false acceptance. Its reset rule is

    A'=M+2 floor(A/2^r),                         (2)

rather than the original M+floor(A/2^r)-1. This admits a complete cycle for
the same halting fixture. Set delta=H-ell,

    m_w=4p^8q^7,       r_w=m_w-d.

Start with A=M+2^delta and N=p^14 x>=2M+1, with x coprime to p,q. False acceptance
at r_w applies 2(q/p)^6 and gives the low shadows ell-r_w+1 and H-r_w+1.
Here delta+1<r_w<ell and H-r_w+1<ell. The two new shadow numerators
have residues 1 and 2753 modulo p, so
they require p^14 and cannot apply to the new p^8q^6 phase state. Six
genuine copies restore p^14, return exactly A=M+2^delta, and double x.
The remaining shadow numerator has residues 2752 modulo p and 2569 modulo
q, and requires fifteen phase factors. It cannot force a different
acceptance, so the cycle repeats. The full alias gives B=M+1,K=M and
increases E by 2(F+1), leaving T unchanged; the ordinary growth funding
bound is not weakened.

For opposite orientations, remove T and rebalance the reserve to conserve
nongrow mass. This avoids that collision but has a different failure. Its
kernel is mask+restore. A copy point

    (D,Y,Z,W,Q)=(N-w,epsilon,z,w,Q)

has the equivalent representative

    (N-w+z,epsilon+z,0,w-z,Q-z).

When w>z and Q>z, the old restore guard is already available. Restoration
returns data N and the same next mask, although the division accumulator
advanced only w instead of N. The error N-w is unbounded; it is not merely
a one-step boundary error.

For a small complete witness take d=5, M=80, N>=600. The source fractions
9/5 and 11/5 halt uniformly by decreasing v_5(N). Partial copy lengths
[41,25,15,419] take the clean mask 80 to 84 and increase N by 100.
Thereafter [46,25,15,414] returns mask 84 and again increases N by 100.
The lengths sum to 500, with remainder one before the intervening set bit
and zero at position four. Their legality persists as N grows. Fixed
per-macro costs and the growth reserve fund the infinite path. This second
witness refutes general macro fidelity and preservation for arbitrary
sources; it does not establish a bad cycle for the restricted narrow-source
family. The same-orientation witness does use that family. Neither rules
out every possible stricter merger.

## Remaining construction and evidence

The useful next step is an explicit finite remainder or header construction
whose exposed progression performs the required work update as well as the
phase test. For the carry route it must distinguish zero from positive
remainder. For the reset route it must preserve the conditional endpoint
and the forbidden header value. A header predicate alone is insufficient:
if port j has scale c_j and a work multiplier lambda is centered at one,
its physical update is lambda*x+(1-lambda)c_j. Different c_j require
different intercepts unless another encoding removes that dependence.

Any proposed replacement must also prove finite components for all uncoded
integers. The existing signed-residual argument applies only after an exact
or safely restricted CT realization has been supplied. No impossibility
result for seven generators follows from these failed mergers.

The author checks are [finite carry fibers](evidence/seven_carry.py),
[plus-one masks and shadow carries](evidence/seven_mask.py),
[premature reset guards](evidence/seven_guards.py), and
[both restoration quotients](evidence/seven_restoration.py). Run each from
the repository root with `uv run --no-sync python` followed by its path.
The enormous narrow-source masks are represented sparsely; their checks
do not execute every counter microstep. Finite checks supplement the
arguments above and supply neither an independent examination nor the
missing seven-CT compiler.
