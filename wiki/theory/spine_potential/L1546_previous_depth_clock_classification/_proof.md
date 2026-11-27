---
name: theory/spine_potential/L1546_previous_depth_clock_classification/_proof
desc: Complete author argument with exact integer guards and stated scope.
tags: []
sources: []
created: 2026-10-26T16:17:00Z
updated: 2026-10-26T16:17:00Z
---

# theory/spine_potential/L1546_previous_depth_clock_classification/_proof

***

## Coordinates and the uniform class

For a literal input block 1^d 0 between anchors x=36v-5, one has

```text
v'=(3^d*v+c_d)/2^(d+1),  c_d=2^(d-2)-3^(d-2).
```

At the first anchor after depth r,

```text
2^(r+3)*v=3^(r-2)*(n+1)+2^r.
```

Uniform integrality here means integrality on the ENTIRE progression
v=beta_r modulo the specified power of three, not merely at unknown
integer realizers of infinite grammar tails. The output-word identity
is an identity of rational affine maps on each of the nine edges. These
requirements define the class being classified; a construction preserving
integers only on a smaller source-dependent subset is outside it.

## Finite reduction and enumeration

This is a complete finite classification for the class defined below.
Its exact enumeration is retained with the research page. It is not a
claim about unbounded state or an independent verification.

Consider all maps y=a_r*v+b_r, a_r>0, whose state is the preceding input
depth r in {2,3,4}. Every edge r to d has an arbitrary fixed finite output
word, with length N_(r,d) and odd count P_(r,d). No length cutoff is imposed.
Coefficient equality forces

    a_r/a_2=3^k_r/2^ell_r,
    P_(r,d)=d+k_d-k_r,
    N_(r,d)=d+1+ell_d-ell_r,
    k_2=ell_2=0.                                       (7)

Nonnegative odd counts on the edges involving2 imply -r<=k_r<=2.
Nonnegative even counts on every edge imply that theta_r=ell_r-k_r
has spread at most1. With theta_2=0 these give252 possible assignments
after all edge conditions. Thus the arbitrary output lengths are bounded
by the class's coefficient identities, not by an experimental cutoff.

For use at the FIRST input anchor, integer preservation is exactly

    a_r*3^(r-2) is integral,
    a_r*beta_r+b_r is integral,
    (beta_2,beta_3,beta_4)=(0,2,8).

These are the complete residue classes v=1/8 modulo 3^(r-2)
coming from the first-block identity above.
In particular a_2 is a positive integer. The self-loop at2 forces
b_2 in {-5,-7,-10}. Each other self-loop forces

    b_r=[C_(r,k)-a_r*c_r]/[2^(r+1)-3^r]                 (8)

Here C_(r,k)=3^r+2^k*3^(r-k)-2^(r+1) is the deposit of
1^k 0 1^(r-k), for 0<=k<=r. Once (7), a_2 and these self-loop
choices are fixed, every cross-edge is an exact finite deposit check.
Writing M_r=3^r/2^(r+1), any original completion improvement requires
a_r*M_r/36<1 for at least one r. This bounds a_2 explicitly for every
potential assignment and exhausts the class.

The strict first-anchor enumeration contains13021 slope trials and498
integer-guarded offset triples, with no map. Allowing a factor equal to1
gives84 maps and101 equal-factor cases. In every such case

    b_r=-1-2^r/3^(r-2),

which gives exactly the original source in the inverse of the first-block
identity. Thus no least-integer tie improvement is hidden at equality. The positive control
on depths{2,3} gives nine strict maps, including
a_2=17, a_3=34/3, b_2=-5, b_3=-11/3 and the repaired factor17/32
for either first depth.

For maps first used after TWO input blocks the larger residue classes
are v=0 modulo9,5 modulo27,53 modulo81; now a_2=p/9. The corresponding
paid factor is a_r*M_u*M_r/36. The same finite reduction gives105902
strict slope trials and3471 guarded offset triples, again no map.
The equality control gives60 maps and74 equal cases, all returning the
original integer. These are two specified state classes, not a prohibition
on every guarded prefix or larger arithmetic state.


## Reproducible completeness and equality

For two-anchor use, the last transition gives
2^(r+1)*v=c_r modulo 3^r, yielding residues 0,5,53 for r=2,3,4.
For one-anchor use the first-block identity gives v=1/8 modulo 3^(r-2).
These give the stated guards. Self-loops force output counts (r+1,r),
so all their deposits are enumerated by the position of their sole zero.

Write R_r=3^k_r/2^ell_r and a_2=p/s, where s=1 for one anchor
and s=9 for two anchors. Set E=1 and E=M_2 respectively. The complete
slope bound is

```text
1 <= p < max_r 36*s/(E*M_r*R_r)
```

for strict gain, with <= in the equality census. Since p is an integer,
this is a finite exact rational cutoff.

The code enumerates the 252 potential assignments, then every positive
slope numerator below (or at, for equality) the explicit paid bound,
then every self-loop deposit combination, then checks all nine cross-edge
deposits against the complete finite word sets. No numerical tolerance,
output-length truncation or solver judgement is used. For two anchors,
M_2 is the smallest possible first-block multiplier, so using it for the
slope bound includes every potentially paid pair (u,r).

For a prefix w of one or two blocks, write its length N, odd count P,
and carry C. Its endpoint coordinate is
v=(3^P*n/2^N+C/2^N+5)/36. When a_r*3^P/(36*2^N)=1,
the source difference is exactly a_r*(C/2^N+5)/36+b_r.
The enumerator checks that this is zero in all 101 and 74 equality cases.
The positive controls give nine one-anchor and 39 two-anchor strict maps
on depths {2,3}; thus the code does not prohibit the known guarded
two-depth construction by imposing a false fixed-clock assumption.

## Controls and limitations

The classification uses the exact 3x+1 constants c_d. The 3x-1 constants
have the opposite sign, and 5x+1 changes both the homogeneous factors and
the deposits. The cited formulas cannot be transferred unchanged. More
fundamentally this is an obstruction to a proposed map class, not a
convergence proof: finite-state affine failure would not alone distinguish
any of these maps. Larger states, smaller arithmetic domains, and
nonlinear or unbounded corrections are not classified here.
