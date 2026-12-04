---
name: theory/g0_cycles/L7921_source_denominator_seam_lattice/_proof
desc: "An ordinary sum source gives an exact denominator-sensitive seam lattice and a conditional non-reversal bound."
tags: []
sources: []
created: 2026-10-28T01:50:00Z
updated: 2026-10-28T01:50:00Z
---

# theory/g0_cycles/L7921_source_denominator_seam_lattice/_proof

***

Write G=LC-A and q=X-LY. The actual source equations give

    dG=Mq,    X+LY=dS.

By L7905, every ordinary unit first start has x=r modulo B, where

    r=(2^(a+H)-A)c^(-1) modulo B.

The native first-half equation 2^(a+H)Y=cX+dA and oddness of Y,d
give X=dr modulo B. Consequently x=r modulo B is equivalent to

    x=(X+Bz)/d,    z=-X B^(-1) modulo d.

The inverse exists because d is odd. L7905 also supplies the ordinary
second path, with y=(S-x)/L; 0<x<S is precisely positivity of both starts.

Substitution into x_t=(cx+A)/2^(a+H) and
y_t=(cy+C)/2^(a-H) yields

    delta=x-y_t=2L(M/d)z,
    k=x-Lx_t=q/d+(2LD/d)z.

The initial and final signed differences are respectively delta+k and
delta-k. Their product is delta^2-k^2. Factoring this quadratic in z
shows its roots are -q/(2B) and q/(4cL); its leading coefficient is
positive because M>D>0. It is negative exactly between the two roots,
regardless of their order. Positivity still clips this open interval.

If |q|<=4cL, one root has absolute value at most one and the other
strictly less than one, since 2B>4cL. The open reversal interval admits
only the integer z=0. For d>1, its required residue excludes zero,
because gcd(X,d)=1. This proves the conditional exclusion.

For d=1 that last exclusion is false: z=0 gives x=X,y=Y, the actual
exchanged source. No size estimate in this proof excludes that point.
When d>1 and |q|>4cL, the full residue location is still needed.
