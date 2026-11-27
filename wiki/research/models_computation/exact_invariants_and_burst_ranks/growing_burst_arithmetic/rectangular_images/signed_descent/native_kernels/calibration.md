---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/calibration
title: "Signed separation and the correct dual scale"
desc: "Exact counterexamples to rank and unscaled dual shortcuts, with the necessary source-scaled dual condition."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T07:07:29Z
---

# Signed separation and the correct dual scale

***

## Signed consumer and source-zero affordability

Use P=243, Q=128, R=115, rho=P/Q, lambda=Q/P and the unchanged native
integer chart y=(115x+251)/36. Native finite words have y=106 mod115
and Q y_(j+1)=P y_j+R epsilon_j. For t+n<=J put

    M_(h,i)=epsilon_(h+i), 0<=h<t, 0<=i<=n,
    Lambda=ker_Z M,
    phi(c)=sum_i c_i rho^i,
    pm(c)=max(sum c_i^+,sum c_i^-),
    eta(c)=lambda^t pm(c).

Extend the finite digits by zero. Then C=y_J rho^(-J),
u_i=C rho^i-y_i lies in [0,1), and y_0<=C<y_0+1. For c in Lambda,

    E(c)=sum c_i y_i is in Q^t Z,
    E(c)=C phi(c)-delta(c), |delta(c)|<=eta(c).

Thus `|phi|>eta` implies E!=0 and

    y_0+1 > (Q^t-eta)/|phi|.                         (SC)

This proof is L8181's finite signed consumer with the positive-part
norm sharpening. It is **proved**, at its finite stated scope. If USL supplies
`eta<|phi|<=Q^t*2^(-G)` with G->infinity, (SC) gives
`y_0+1>2^G-1`, excluding an infinite positive calibration path. The
subtracted error must be kept; it does not invalidate that implication.

**False rank inference:** cheap near rows need not lie in a
rank-(d-1) sublattice without a source-dependent affordability bound.
For word 00, t=n=1, Lambda=Z^2. Choose G=8, so the price cutoff is
Q^t*2^(-G)=1/2. Every nonzero integer row with |phi|<1/2 is near,
because pm>=1 and lambda=128/243>1/2. Nevertheless

    (243,-128), (-112,59)

are two cheap near rows, with phi=0 and 1/128, and their determinant
is 1. They generate the whole kernel. This refutes the stated rank
inference, not USL.

**False inference without affordability:** near does not imply E=0.
The native original x_0=97447 has y_0=311296 and the paired word 00.
The rows (2,-1) and (3,-2) are a unimodular near basis. Their phi
values are 13/128 and -51/64, their eta values 256/243 and 128/81,
and their nonzero E values are 31616 and -248064. Their combination
(3,-2)-2(2,-1)=(-1,0) is outside the slab. Nearness is a cone
condition, not a vector subspace.

The valid source-zero assertion is instead

    C |phi(c)| + eta(c) < Q^t  =>  E(c)=0.           (AFF)

For such rows, and phi!=0, C=delta/phi. A cutoff on |phi| alone does
not control eta. Under a genuine fixed source, AFF is the corrected
input to any rank or layer-spacing argument. The source-zero kernel
can also have full rank if y is in the rational row space; a good-order
nonvanishing hypothesis is needed when asserting codimension exactly
one. L8188 provides that hypothesis at its stated good orders.

Consequence: retain SC and USL. Discard the assertion that source-free
slab-fullness automatically supplies a primitive normal to a proper
source-zero sublattice. It silently drops both coefficient size and
the original source.

## Rational-root arithmetic

For an integer polynomial c of degree n, Q^n c(P/Q) is an integer.
If c(P/Q)=0 and c is nonzero, its leading coefficient is divisible
by Q. Thus ||c||_infinity<Q excludes an exact root, but it gives only
the general nonzero lower bound |c(P/Q)|>=Q^(-n). That lower bound is
much smaller than lambda^t pm(c) at the useful fixed aspects.

The specific repair "small coefficients force dominance" is **false**:

    c(z)=(2-z)^5=(32,-80,80,-40,10,-1), t=n=5.

Its maximum coefficient is 80<Q, but

    phi=371293/34359738368,
    eta=4191888080896/847288609443,
    log2(|phi|/eta)=-18.804476... .

It belongs to the kernel of the all-zero ten-digit word, which has a
fully native positive CRT realizer; that realizer and all twenty
conductors were checked. Its E is nonzero. This is a failure of the
arithmetic shortcut, not of the existence of some other dominant row
on that word (e_0 already works).

The near-recurrence idea remains **open** at a directional separation
bound. The real coefficients a in a near row-space representation are
not integers merely because the digit matrix is integral. An error
below 1/2 cannot be rounded to an exact recurrence without also paying
their denominators. A generic minor/conditioning bound gives a loss of
order t log(t), which does not supply the desired exponential-direction
bound at unbounded t. The rational root alone has not repaired it.

## Source-zero identities and bounded-support rigidity

The least native positive realizers at J=8,12,14 were reconstructed,
with exact sources respectively

    17460369449073319,
    105146315335394367771739,
    355984186755536391139562587.

At t=floor(J/3), exact combinations of kernel rows give respectively
4,4,6 independent source-zero directions. The finite zero-tail anchor
satisfies C phi=delta on each, as it must. Their smallest tested
coefficient-height logs are 44.40,47.06,70.19 bits. These are different
finite originals, not one hypothetical infinite path. The identities
are linear-algebra consequences and by themselves force no periodic
tail or cheap lift.

A valid conditional rigidity repair is **proved**: if a fixed finite
set of nonzero integer coefficient vectors, with uniformly bounded
support and height, supplies annihilation to arbitrarily large depths
of one infinite binary word, one vector recurs at unbounded depths
and annihilates every shift. Solving for its last nonzero coefficient
makes the next digit a deterministic function of a fixed finite digit
block, so the binary word is eventually periodic. Positivity excludes
that calibration path. The missing input is the uniform support and
height (or a genuine substitute); two growing, changing rows do not
give it. This repair is open at that input, not a new unconditional
rigidity theorem.

## The scaled dual condition

The unscaled pseudo-source equivalence omits the Q^t scale. It is
**false as stated**, even with a nonzero primitive projected integer.
For the all-zero bank with n=1 and any t, row space R_M=0 and

    x=(128,243)=128*(1,rho)

is a primitive integer pseudo-source of constant alpha=128 and zero
error. Simultaneously c=e_0 is dominant and has SC certificate
approaching 7t bits. Tests at t=2,8,64 give approximately 14, 56 and 448 bits.
Thus the existence of an unscaled small pseudo-source does not mean
the absence of a cheap escaping row. A finite nonzero-row-space
example is word 010, t=1,n=2: x=(1,0,4), alpha=1 has projected error
6487/16384<lambda, while e_0 is dominant with about 7 bits.

Here is the **proved necessary dual condition** for an actual source.
Let V=ker_R M, let pi_V be orthogonal projection and put
f=pi_V(1,rho,...,rho^n). The integer kernel Lambda is primitive, and

    Lambda* = pi_V(Z^(n+1)).

Indeed every integer functional on a primitive sublattice extends to
Z^(n+1). Divisibility E(c) in Q^t Z gives

    w=pi_V(y)/Q^t in Lambda*.

The first t terms of u lie in the row space of M. The remaining tail
has coordinates lambda^t u_(i+t), each in [0,lambda^t). Therefore

    ||w-(C/Q^t) f||_2 <= sqrt(n+1) P^(-t).          (DUAL)

This keeps both the correct coefficient alpha=C/Q^t and the correct
error P^(-t), rather than C and lambda^t. The identity and squared
error bound were checked with rational orthogonal projections on all
three native least-source examples above. No floating-point projector
is used. DUAL is necessary; it is not a proved converse to slab-fullness
and it is not a theorem excluding such dual points. In particular,
w may be zero without the good-order nonvanishing input.

Consequence: a CVP search on the unscaled relaxation would solve the
wrong question. Keep the exact dual scale and full lattice. Its
directional separation, with dimension paid, is a live calibration
repair, and the source-free equivalence is discarded.

## Retained larger signed witnesses

Four exact words of lengths 60, 96, 128 and 200, with their selected
integer rows, are retained in evidence/assets/signed_rows.json. Their
signed certificate logs are approximately 150.95, 242.21, 324.27 and
510.05 bits. The checker reconstructs each positive native original,
replays both conductors per digit and checks every kernel equation,
divisibility, nonvanishing and the exact rational certificate.
These are lower bounds for the best row of each displayed finite word,
not a minimum over all words, a basis-completeness assertion or an
asymptotic rate. A finite changing-original family is not one infinite
positive source. The row finder uses a fixed 2^60 embedding; only its
returned rows, not completeness of that search, are certified.

The dual necessity is filed as [[theory/models_computation/growing_burst_arithmetic/L8192_scaled_native_dual_condition/_index|L8192]]; its converse and useful-direction bound remain open.
