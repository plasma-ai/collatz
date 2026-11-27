---
name: theory/g0_cycles/L2685_signed_integer_agreement_arcs/_proof
desc: "Every boundary-agreement arc of an ordinary periodic target has one nonzero integer difference parameter bounded by both source endpoints at every vertex."
tags: []
sources: []
created: 2026-10-27T12:20:09Z
updated: 2026-10-27T12:20:09Z
---

# theory/g0_cycles/L2685_signed_integer_agreement_arcs/_proof

***

Use the actual forcing-f source, with physical phases x_i. Define h,ell,r,
H and alpha from its word as in L2683, and put
P_i=2^ell_i*x_i, Q_i=2^r_i*x_(i+t), S_i=P_i+Q_i. Thus all these
coordinates are ordinary and positive, and P_(i+t)=Q_i.

First R_i differs from P_i and Q_i at every phase. On ordinary inputs the
partial normalized map is deterministic:

```text
R -> (3R+f*lowbit(R))/2^alpha_i.
```

Equality with P at one phase would persist for t steps, forcing
R_i=R_(i+t)=P_(i+t)=Q_i. But P_i=Q_i is impossible for a primitive source:
if H_i>0 their valuations differ, and if H_i=0 equal physical phases
contradict primitive period 2t. The same reasoning applies to Q.

On an ell-agreement arc the forcing terms cancel. Put E=sum_arc alpha.
Then

```text
2^E*(R_(s+L)-P_(s+L))=3^L*(R_s-P_s).
```

The differences are nonzero integers and two is coprime to three, so
R_s-P_s=2^E*z for a nonzero integer z. Propagating yields
R_(s+j)-P_(s+j)=C_j*z at every vertex. The target strip inequalities
0<R<P+Q are exactly -P<C_j*z<Q.

If z>0, all C_j<Q_j are necessary and z=1 satisfies these inequalities
whenever they hold. If z<0 the same argument with z=-1 uses all C_j<P_j.
A larger absolute value cannot repair a failed sign. This is feasibility
of the interval inequalities, not sufficiency for a legal target. In
particular the sign cannot be selected independently at separate vertices.
Exchange P,Q for r-agreement. The OR of the two sign conditions is
unchanged by the source half-swap, although the boundary labels exchange.

The endpoint bounds follow from abs(R-P)<S at the first and last vertex.
At unit forcing, a target that changes one oriented boundary only on a
contiguous block of m positions must therefore satisfy

```text
m > t-log_3(max_i S_i).
```

This applies to a contiguous support block; it does not limit arbitrary
scattered corrections.

## Evidence scope

The shared evidence checks the signed difference equations and every vertex
bound on 6,426 actual-forcing targets: every target in twelve smaller
strips and one target in the (23,37) strip. A separate finite-state counter
tracks both boundary agreement lengths and exchanges their labels at the
half seam. It is checked against direct legal-word enumeration on all
smaller strips. The large-strip count is complete, but its target replay
is sampled.

Counts using rational unit-normalized sizes are diagnostics, not
applications of this ordinary lemma to those references. In particular the
denominator-1753 reference still has 33 diagnostic survivors despite
nonordinary U. The (10,16) and (23,37) references have ordinary unit U but
nonordinary S. The lemma does not supply a target or exclude those references.
