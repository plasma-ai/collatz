---
name: theory/g1_tower/L13117_resonant_source_sunit_finiteness/_proof
desc: Complete author proof on the published fixed-length S-unit finiteness premise, with full original content and explicit limits.
tags: []
sources: []
created: 2026-10-30T08:23:48Z
updated: 2026-10-30T08:23:48Z
---

# theory/g1_tower/L13117_resonant_source_sunit_finiteness/_proof

## Published input

Use Evertse, *On sums of S-units and linear recurrences*, Compositio
Mathematica 53 (1984), Theorem 1, page 227, with c=1 and d=0. In a fixed
number field, for a fixed finite set S of places containing the infinite
places, there are finitely many projective S-unit solutions of a fixed
length homogeneous sum with no proper nonempty vanishing subsum.

The precise statement and its conventions are held at
[[../library/evertse_1984_sums_of_s_units/theorem_1|the exact published S-unit premise and its read scope]]. Its source is
[the published Numdam edition](https://www.numdam.org/item/CM_1984__53_2_225_0/). The source theorem is a
published premise, not re-proved here. The digest explicitly identifies
the print's v in S misprint in the definition; the transcription is left
as printed. No effective height bound or uniformity in the length is used.

## A local six-term equation

Put eta^2+eta+3=0, eta'=-1-eta, lambda=eta'/eta, and

    t_m=eta^(2m)+eta'^(2m),
    t_0=2, t_1=-5, t_(m+1)=-5t_m-9t_(m-1).

For m>=1, t_m is prime to three and |t_m|<2*3^m. At either prime above
three, lambda has valuation +1 or -1, so it is not a root of unity.
Consequently P=eta'^(2m) is nonreal, and P/Q, Q=eta^(2m), is not real.

Let r,m>=1, z=2^r, and let y be a positive integer with y>=2(z-1).
Define

    R=3^m[y^2+(z-1)^2]+t_m*y*(z-1)
      =Norm(alpha),  alpha=y*eta^m+(z-1)*eta'^m.
    U=alpha*eta'^m=3^m*y+(z-1)*P,
    V=alpha'*eta^m=3^m*y+(z-1)*Q.

There is the exact SIX-term relation

    U - V - z P + z Q + P - Q = 0.                  (1)

It is nondegenerate. Here is a full proper-subsum proof, not a census.
Write s=3^m*y. A subset containing neither U nor -V is a P,Q combination
whose P coefficient is a subset sum of {-z,1}, and Q coefficient a
subset sum of {z,-1}. Since P/Q is nonreal, both coefficients must be
zero. Since z>1, this forces the empty subset. A proper subset containing
both U and -V would have a nonempty complementary subset of that kind,
so cannot vanish either.

By taking a complement it remains to consider a subset containing U but
not -V. Its sum is s+aP+bQ, with

    a in {z-1,-1,z,0},  b in {0,z,-1,z-1}.

The imaginary part forces a=b; the real part then forces s+a*t_m=0.
For a=0 positivity rules this out. For a=-1 or a=z, the right hand
side would be prime to three, whereas 3 divides s. For a=z-1 it would
give y=-(z-1)t_m/3^m<2(z-1), contrary to the hypothesis. This covers
all proper subsets, including all pairings and partitions.

For an actual complete even block x -> x/2^r, take y=x+1. If the
following odd state is at least three, y>=3z+1>2(z-1), so (1) applies.
The terminal control x=4,r=2,m=1 really is degenerate: its vanishing
triples are {U,zQ,-Q} and {-V,-zP,P}. The statement does not erase it.

## Finiteness with bounded part coprime to six

Let

    Z(R)=R/(2^v2(R)*3^v3(R)).

For each fixed bound B, only finitely many triples (y,r,m) satisfying
the preceding hypotheses have Z(R)<=B. Indeed, choose S to include the
infinite places and all primes above 2,3 and the rational primes at most
B. Norm(alpha)=R has no prime outside S. Since alpha is integral, it
and its conjugate are S-units. Thus every term of (1) is an S-unit.
The nondegenerate six-term theorem gives finitely many projective
points. Their ratios recover z from (-zP)/P and m from P/(-Q), since
lambda has infinite order. Having fixed z and m, U/P fixes y. Therefore
each projective point gives at most one triple.

In particular Z(R) tends to infinity as y tends to infinity, UNIFORMLY
over all admissible r and all positive m. No bound on m, r, valuation
resonance, or source height is imposed. The conclusion is ineffective.

## The whole original primitive polynomial

At an actual even block let L be the number of earlier odd steps,
T=L+E its binary clock, a the ENTIRE earlier source prefix, and
b=2^T(2^r-1)/3^L the block deposit. The unchanged original source gives

    C+a=2^T*y/3^L.

For completeness, put z_t=x_t+1. An odd shortcut step sends z_t to
3z_t/2 and an even step sends it to(z_t+1)/2. After multiplication
by2^t/3^(number of earlier odd steps), the odd step leaves the
normalized coordinate unchanged, while an even step adds2^t/3^L.
The r successive even additions sum to2^T(2^r-1)/3^L. Induction
therefore gives the displayed identity with the entire earlier prefix.

Let D=3^h be the joint least denominator of a,b, and form, for every m>=1,

    H_m(X)=3^m[(D X+D a)^2+(D b)^2]+t_m*D b*(D X+D a).

Its whole content c is a power of three because its leading coefficient
is 3^m D^2. Set J_m=H_m/c. It is a positive definite quadratic.
Without dropping any earlier prefix or assuming h=L-q, the exact value is

    H_m(C)=2^(2T)*3^(2(h-L))*R.                       (2)

Consequently the part coprime to six of J_m(C) is Z(R). The positive
odd integer Q=J_m(C)/2^v2(J_m(C)) is therefore at least Z(R). Since
J_m(C)<=C^2*||J_m||_1, the COMPLETE gain satisfies

    g(J_m) <= log2 C - (1/2)log2 Z(R).                (3)

This includes every coefficient content and every resonant exponent.
It needs no positive-coefficient simplification and no denominator
asymptotic. On a divergent ordinary orbit y tends to infinity and the
following odd state is at least three. The finiteness result and (3)
therefore prove

    sup_(m>=1) g(J_m) -> minus infinity.              (4)

Thus the resonant exponents obey the same eventual counter-bound. The
C28 block3,m2 witness remains intact: complete content 3^8, coefficients
(2925200,7380360,4782969), source order26, and local Z=59. A finite
positive gain is compatible with the qualitative eventual statement.
The proof of (4) does not need H1 or reciprocal summability. It is a
barrier for this constructor on any divergent ordinary positive orbit.


## Verification and controls

This is a complete author-recorded deduction on the stated published
premise. Finite exact tests do not supply independent verification of
the infinite statement. One fixed positive ordinary C is used in the
integer bound; changing finite realizers cannot substitute for it.
The original source-seven guard9(M-7)/4096 still vanishes at seven.
No repeated signed cycle satisfies the divergent-source premise, and
no multiplier-five exclusion follows from these ternary field formulas.
