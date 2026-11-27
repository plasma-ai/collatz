---
name: theory/g0_cycles/L2469_affine_rounding_transfer/_proof
desc: "Exact affine-floor transfer and rank hypotheses, complete finite strip tests, and the shifted dyadic carry certificate."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2469_affine_rounding_transfer/_proof

***

Author-recorded proof and finite evidence for [L2469](_index.md).
The conditional constructor is separate from the unresolved existence
of a useful cell on every ordinary source. The [entry point](evidence/main.py)
rebuilds the finite facts; none of its cached output is a premise.

## An exact nonlinear ordinary operation

Let one positive ordinary primitive cycle have rows

    q*x_i+c=2^e_i*x_next,

with q>=3 odd and c odd; the main application is q=3,c=1. Choose
integers a,d>0 and b and suppose z_i=floor((a*x_i+b)/d)>0. Define
s_i=v2(z_i), y_i=z_i/2^s_i, and f_i=e_i+s_next-s_i. The exact additional
row condition is

    2^e_i*z_next-q*z_i=c*2^s_i.                    (R1)

If all f_i>=1, these equations give the positive ordinary target
q*y_i+c=2^f_i*y_next, with the same K,A and every incident equation
preserved. Put r_i=a*x_i+b-d*z_i, so 0<=r_i<d. Then (R1) is exactly

    2^e_i*r_next=q*r_i+a*c+b*(2^e_i-q)-d*c*2^s_i. (R2)

The labels are constant across source-one rows precisely when those
rows remain one. For a binary source, any nonconstant cyclic labeling
constant across every source-one row and with f_i>=1 strictly saves exits: every downward label jump is -1 and
turns a source two into a target one. With a primitive source this
strictly lowers the primitive-exit rank. A nontrivial ordinary plus
source has A<2K, so the same-count target cannot be trivial. Nonbinary
sources require their own exit/minimum comparison.

Conversely take a complete cyclic integer r,s walk satisfying (R2),
0<=r_i<d, s_i>=0, f_i>=1, and gcd(d,Delta)=1, where Delta=2^A-q^K.
Let N_s,N_t denote the unit-forcing numerators of its source and target.
The one-turn affine identity is

    d*2^s_0*c*N_t=a*c*N_s+(b-r_0)*Delta.           (R3)

Thus an ordinary source makes its target ordinary. The bounds on r
then identify z_i with the actual floor, rather than an unrelated
residue walk. Choosing d a power of two makes the guard automatic.
All carries and the one-turn seam are retained. A finite forward
closure alone is not the hypothesis.


For precision, for a word e of length K and sum A define

    N(e)=sum_(j=0)^(K-1) q^(K-1-j)*2^(e_0+...+e_(j-1)).

Every cyclic phase is c*N_i/Delta. All N_i and Delta are odd,
and N_i>0. Positivity of the source therefore gives c/Delta>0.
The same sign proves positivity of the target defined by the legal
word f. Equation (R2) makes a*x_i+b-r_i and d*2^s_i*y_i obey the
same inhomogeneous cyclic recurrence. Their difference obeys
2^e_i*w_next=q*w_i; one turn forces w=0 since 2^A!=q^K.
This proves (R3) and its phasewise versions without presupposing
that the proposed target is integral.

Since Delta divides c*N_s and is coprime to d*2^s_0, (R3) proves
Delta divides c*N_t. The rotated numerator identities propagate
this divisibility to every phase, because Delta is odd. Thus all
y_i are positive odd integers. Consequently z_i=2^s_i*y_i is
integral, its exact valuation is s_i, and 0<=r_i<d identifies it
with the claimed floor. Dividing (R1) by 2^s_i gives every target
row and its exact valuation. Conversely an actual floor satisfying
(R1) gives (R2) by direct substitution, with no residue selection
inferred from rational closure alone.

For the binary rank clause, source-one rows remain one by the
stated constancy. Every negative jump is at an old two; legality
makes that jump exactly -1, turning the two into one. A nonconstant
cyclic label has a negative jump, and no old one becomes an exit.
Hence presented exits strictly decrease. Taking the target's
primitive root can only further decrease this count. The source's
primitivity is required to compare with its original primitive rank.
For q=3,c=1 a nontrivial positive ordinary source has A<2K, since
2^A is the product of 3+1/x_i, each at most4 and at least one below4.
The target therefore cannot be a repetition of the odd fixed point1,
whose only exponent is2. These facts do not force the required labels.

This is a source-conditioned family of affine states
(a*x+b-r_i)/(d*2^s_i), with a common scalar slope before extracting
powers of two. Its denominators and states may grow with the source.
The formal full-shift and bounded-state obstructions in L2458/L2462
and L2468 are not claimed to supply its ordinary coverage.

## Two false shortcuts and the reciprocal first test

For an ordinary binary source let r_i=x_i mod3, v_i=(x_i-r_i)/3.
If e_prev is its predecessor exponent, r_i=3-e_prev and
M v=r_i-1, where (Mv)_i=2^e_i*v_next-3*v_i. The target obtained from
these bit labels is exactly x_prev with exponent e_prev. Its labels
need not be block-constant at source ones. Modulo-three integrality
therefore gives a rotation, not a descent. The identity is checked
on all 3750 binary ordinary rows with odd predecessor at most10000.

For reciprocal rounding v=floor(x/d), odd d>=3, a bit split would
give r=x-dv, beta=1-r mod2 and

    2^e*r_next=3r+1-d*beta,
    0<=r,r_next<d,
    e=1 implies beta_next=beta.

The exact simple-cycle test for odd d<=10001 has10122 cycles,
122 with nonconstant beta, and none of those with positive Delta.
The graph has vertices0,...,d-1 and exactly the legal edges in
the displayed formula. The enumeration starts at the least residue
of each cycle and forbids every repeated interior vertex; thus it
counts every simple cycle once, with each exponent decoration.
This is a finite simple-cycle result only. It is not an exclusion of
all closed walks, all denominators, or ordinary sources. The example
d61,r=(15,23,35,53,40),e=(1,1,1,2,2) has Delta=-115; merely finding
a nonconstant residual cycle does not supply the positive sector.

Replacing1 by t, with gcd(t,d)=1 and0<t<d, gives
beta=(t-r) mod2 and 2^e*r_next=3r+t-d*beta. Through odd d101 the
2106 parameter pairs have5047 simple cycles,443 with nonconstant
labels,379 with positive Delta, and188 also coprime to d. None of
these188 lies in3/2<A/K<8/5 or has minimum at least33; the largest
minimum is319/13. These tests do not certify a relevant universal
supplier or rule out longer composite closed walks.

Dropping the coprimality/residue guard is false even on an actual
ordinary source. At t4,d7, e=(2,2), beta=(0,1), r=(0,1), the
residual walk closes but the source is the repeated trivial point1,
whereas its proposed target(3,1) starts at11/7. Delta=7 shares d.
The actual floor residues of that source are(4,4), not(0,1).

## The height-two failure and its shifted repair

Use the primitive K29,A46 binary source

    (1,1,1,1,1,2,2,2,1,2,1,2,2,2,1,2,2,1,2,2,1,2,2,2,1,1,2,2,2)

and all293 normalized height-two full-g admitted repairs in L2466. Write x_i=N_i/Delta and z_i=2^s_i*y_i for each
repair. The unshifted strip condition

    0<=alpha*x_i-z_i<1 for every i

is equivalent to max_i(z_i/x_i)<min_i((z_i+1)/x_i). No one of the
293 targets satisfies it, even allowing every real alpha. The least
required one-sided width is1518377620/1203124727>1. This refutes a
unit-width unshifted reconstruction of those repairs, not an
ordinary-only selector and not higher label heights.

A common offset changes the condition to

    max_i(alpha*x_i-z_i)-min_i(alpha*x_i-z_i)<1.

The minimum width is a convex piecewise-linear calculation. Every
possible breakpoint is a pairwise crossing of two residual lines;
checking these and alpha=0 exhausts alpha>=0. The source
values are distinct, so the spread tends to infinity with alpha;
there is no missing minimizing endpoint at infinity. Exactly one of the293
targets has width below one. Its block labels are

    (1,0,2,1,0,2,1,0,1,0,1,1,1,0,1,1,0),

its minimizing slope and offset are

    alpha=18124390929/10149238666,
    beta=5596749955/10149238666,
    width=4837539564/5074619333<1.

A real strip is not yet an integer carry certificate. Center its
strict margin, choose d=2^h, and choose a in the required congruence

    a*(N_s/g)=d*(2^s_0*N_t/g) mod (Delta/g),

near alpha*d; choose b near (beta+(1-width)/2)*d to center the
strict residual margin. The resulting exact certificate is

    a=490870658909, b=158001103016, d=274877906944=2^38,
    N_s=294134303872339, Delta=1738366812781, g=39409,
    N_t=262423123744019.

The target exponent word is

    (1,1,1,1,1,1,4,1,1,1,1,4,1,1,1,3,1,1,3,2,1,2,1,3,1,1,2,1,3).

Extend each block label across its source block1^k 2. Generate the
rotated numerators by N_next=(3*N+Delta)/2^e. Then every

    r_i=(a*N_i+b*Delta-d*2^s_i*N_t_i)/Delta

is an integer, between4827052893 and267317067357, hence in[0,d).
Every equation(R2), target exponent, and identity(R3) holds exactly.
The target still has full gcd39409, and has9 exits rather than17.
Both source and target are rational; the source denominator is
Delta/g. Here the certificate gives the integer remainder equations
and the real unit strip, not an actual floor identity at a rational
source: integrality of z is essential to that implication. No ordinary countercycle or new ordinary exclusion follows
just from this numerical witness.

For these parameters and binary e, (R2) permits only s=0,1,2:
3r+a+b*(2^e-3)-2^e*r_next<3d+a+b<8d. Thus the finite grammar
with all r in[0,d) and these three s labels is explicit and complete
for this operation, although its full language has not been counted.

## Controls and the remaining mathematical bet

The general formula uses native q,c. On the ordinary5x+1 source
17,43,27 with exponents(1,3,3), the simple rounding
z=floor((31x+1)/16) gives z=(33,83,52), labels(0,0,2), and target
33,83,13 with exponents(1,5,1). This is the native13 cycle and is
retained. The same formula is not a legal descent on either native
3x-1 cycle through5 or17, or on the5x+1 cycle through13; on the
plus3 fixed point1 it gives the same fixed point. Exact native tests
retain them all. The generic affine transfer itself is sign covariant.
Any plus3 exclusion must still use the plus-specific source supplier,
one-exit base, primitive rank, and A<2K; none is replaced by rounding.

No ordering or coalescence premise is used, so H19 nesting, normalized
aliases and arbitrary finite ordinary continuations remain intact.

The next hard input is an ordinary-source theorem producing a legal
nonconstant affine rounding cell, or excluding a least-rank ordinary
source for which every such cell fails. The shifted height-two family
has a first-tested exact repair outside the failed unshifted subclass.
It does not imply that every source has such a cell. General nonbinary
coverage, arbitrary old suffixes and unbounded different interiors
remain open, as do the complete language and height consumers.
No full-target gap is claimed closed. This is a live source-dependent
construction to test, not a weaker-keystone classification.
