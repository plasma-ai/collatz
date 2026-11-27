---
name: theory/g1_tower/L3487_integer_root_free_envelope/_proof
title: Proof of the integer-root-free envelope
desc: |
  Complete author-recorded argument with its hypotheses and scope.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# Proof of the integer-root-free envelope

***

Let m=2^nu and Lambda_nu(alpha)={(a,b):a alpha+b=0 mod m}.
Call a nonzero vector allowed when aZ+b has no positive integer root:
it is forbidden exactly when a!=0, a divides -b, and -b/a>=1. Define

    eta_nu=min{|a|+|b|:(a,b) in Lambda_nu(alpha), allowed},
    C_nu=m/eta_nu.

The minimum exists because (0,m) is allowed. Doubling an allowed vector
shows C_(nu+1)>=C_nu. A minimizing vector has no odd common factor,
since division by such a factor preserves the lattice and the root test.
Thus C_nu also equals the optimized fully primitive ratio
m*gcd(a,b)_odd/(|a|+|b|). The
[[theory/g1_tower/L3483_evaluation_fiber_quotient/_index|odd-saturation argument]] applies unchanged to these allowed directions: every odd factor
needed for an actual integer coefficient lift is restored before its
cancellation in that ratio.

## The integer-specific limit

If alpha=N>=1 is an integer, every allowed vector has aN+b!=0. Thus

    m <= |aN+b| <= N(|a|+|b|),

so C_nu<=N. Nonnegative vectors are allowed, and hence C_nu>=B_nu.
The [[theory/g1_tower/L3486_positive_cone_limit/_index|cone limit]] gives C_nu->N.
If alpha=p/q>0 is reduced and nonintegral, (q,-p) is allowed and
C_nu>=m/(p+q)->infinity. Every other alpha is outside the positive
rationals, so B_nu->infinity and C_nu does too.

This is exactly an integrality-sensitive comparator. Showing that it
is unbounded on every H1 word remains a value-exclusion problem; the
limit theorem alone does not show that any particular word escapes
an integer value.

## Finite integer trap

Suppose C_nu<=H and m>4H^3. Since C_nu>=1, H>=1. The cone inverse
estimate applies to B_nu<=H<sqrt(m)/2. Its shortest mixed primitive
vector u=(a,-b) satisfies

    min(a,b)<=H, max(a,b)<2H^2, a alpha=b mod m.

If u were allowed, then a+b<4H^2 would imply C_nu>m/(4H^2)>H.
Therefore b=aN with N>=1. Primitivity in Lambda forces a=2^k:
any odd common factor could otherwise be divided out in the lattice.
Now a=min(a,b)<=H, N=b/a<2H^2, and division of the congruence gives

    2^k<=H, 1<=N<2H^2, alpha=N mod 2^(nu-k).

This recovers a positive-integer trap, not a positive-rational one.

## Exact optimization by floor sums

Normalize a>0 by simultaneous sign; a=0 first gives a vector at radius m.
For radius s<m and residue r=alpha mod m, all vectors with a>0 and
a+|b|<=s are counted by

    A(s)=sum_(a=1)^s [floor(((r-1)a+s)/m)
                      -floor(((r+1)a-s-1)/m)].

For a forbidden vector write a=2^k u with u positive odd, b=-a n.
Then n is congruent to r modulo m/2^k. Let n_k be the least positive
representative. Only n_k can fit when s<m: increasing it by m/2^k
increases a(n+1) by at least m. The forbidden count is

    F(s)=sum_(0<=k<nu) floor((floor(s/[2^k(n_k+1)])+1)/2).

Terms with 2^k>s vanish. Therefore A(s)-F(s) is the exact allowed count.
Euclidean floor sums evaluate A(s). Binary search finds its first
positive allowed count, or returns radius m and (0,m). To recover a
witness, restrict a<=a_max in A and restrict odd u by u<=a_max/2^k
in F, then binary-search a_max. The zero count at the previous radius
certifies global optimality, without a finite search over candidate rays.

The checker independently enumerates all 510 residues through nu=8,
including counts on both sides of each minimum. It also tests the finite
integer trap at all residues through nu=12, integer/rational controls,
and monotonicity on the two displayed word families through nu=256.
Both offset signs and multiplier five retain their actual integer
ceilings. No finite table supplies an asymptotic H1 estimate.
