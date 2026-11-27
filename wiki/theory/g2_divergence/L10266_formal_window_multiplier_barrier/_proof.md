---
name: theory/g2_divergence/L10266_formal_window_multiplier_barrier/_proof
title: Proof of L10266
desc: |
  Complete author argument, original-source accounting and scope limits.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of L10266

***

**Standing.** Author-recorded proof, without independent review or Lean
verification. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/evidence/_index|The finite checks]] support the
stated identities and examples, not an infinite exclusion.


Use [[theory/g2_divergence/L10265_ordinary_rational_power_bridge/_index|L10265's recurrence and its ordinary cosets]]
when interpreting these formal calculations. The first calculation itself
needs only the displayed recurrence and the intervals in the statement.

## The future transports exactly to the past

For b future steps put k_i=e_(i+1)-e_i and
K=sum_(j=0..b-1)k_(n+j)p^(b-1-j)q^j. Then

    q^b s_(n+b)=p^b s_n+K,
    phi_n=K/p^b+(q/p)^b phi_(n+b),
    [m/(p^a q^b)](s_n+phi_n)
      =[m/p^(a+b)](s_(n+b)+phi_(n+b)).               (1)

This retains the whole conditioned real interval and every local residue.
It reduces the problem to a past-only window of length d=a+b.
For a word e_0,...,e_d write

    K_e=sum_(j=0..d-1)(e_(j+1)-e_j)p^(d-1-j)q^j,
    R_e=q^(-d)K_e modulo p^d.

The union to cover consists of

    (m/p^d)(R_e+I_(e_d)) modulo1.                    (2)

## The exact lower bound for all lengths

Reflection permits m>0. If d>0 and p divides m, divide m by p and delete
the oldest digit: reduction of R_e modulo p^(d-1) is exactly the residue
for the shortened word. Thus (2) is unchanged. Repeat until d=0 or p does
not divide m. For d=0 the union is the projection of [-m/p,m/p], whose
minimum covering length is min(1,2m/p)>=2/p.

For d>=1 and p not dividing m, the constant words give the point 0.
The word e_0=1,e_1=...=e_d=0 and its complement give
-m q^(-d)/p and its negative modulo1. If j is the nonzero residue
m q^(-d) modulo p, the union contains {0,j/p,-j/p}. Replacing j by
p-j permits 1<=j<=p/2. The least circle arc containing these points has
length min(2j/p,1-j/p). Both terms are at least 2/p for odd p>=3.
This proves the bound, including composite p.

It is sharp: m=q^d transports the interval to its original clock by (1).
The original sign intervals lie in [-1/p,1/p]. All constant-tail limits are
allowed in the formal closed union, so the endpoints belong to its closure;
its covering length is 2/p. Thus the minimum over all nonzero multipliers
at every d is exactly 2/p.

This uses all formal words. A nonzero infinite integral power orbit cannot
hit zero or the endpoints, but that does not shrink the closure of the
formal union. Conversely nothing here proves that a particular ordinary
source visits the words used to force the lower bound.

## Restoring the ordinary cosets

For the two larger ratios put h=p-q, r_e=r_0+u e modulo h, where
u=q^(-1) modulo h. In both cases the coset is invariant under transport.
Allow the stronger multiplier m/(h p^a q^b). If h divides m, the preceding
argument applies. Otherwise the two constant past words have residues 0
modulo p^d and r_0,r_1 modulo h. Their lifted integer representatives
differ by p^d times a unit modulo h. After multiplication their centers
therefore differ by a nonzero fraction with denominator h. Their circular
distance is at least 1/h. Since p<2q for the stated ratios, 1/h>2/p.
Thus this additional class cannot lower the covering length either. For
d>=1, m=h q^d attains 2/p. At d=0 the retained cosets can increase the
minimum; the lower bound remains valid.

## Exact repetition clocks

On an integral source, matching increment words of length m at i<j give

    q^m(s_(j+m)-s_(i+m))=p^m(s_j-s_i),
    q^m divides s_j-s_i.                             (3)

If the source has positive shadow xi, then s_n=xi(p/q)^n+O(1) is
eventually strictly increasing. For sufficiently late occurrences (3)
implies q^m<=C_xi(p/q)^j. Matching two-sided digit windows
[i-a,i+b] and [j-a,j+b] also give

    s_j-s_i=(p/q)^a(s_(j-a)-s_(i-a)).

Together with coprimality, this shows exactly

    p^a q^b | (s_j-s_i)
      iff q^(a+b) | (s_(j-a)-s_(i-a)).                (4)

The apparent extra p^a modulus is consumed by its earlier clock. The
resulting necessary inequality is q^(a+b)<=C_xi(p/q)^(j-a), the same
one-sided condition. A short gap j-i at an arbitrarily late j is
insufficient. The second occurrence must be early relative to its length,
with the constant from the same fixed original source.

For example arbitrarily long prefixes U V^w contradict (3) if, with a fixed
strict margin,

    w > ell+(ell-1)|U|/|V|, ell=log(p)/log(q).

Likewise liminf factor_complexity(m)/m < log(q)/log(p/q) is a sufficient
extra condition, by pigeonhole among early starts. Neither such condition is
proved from ordinary infinite compatibility. A retained 791-bit positive
ordinary source begins with 263 macros of 110/101 whose first 256 length-8
factors are distinct (a linearized de Bruijn word). It refutes the corresponding
uniform finite recurrence bound, not an eventual condition on one infinite
source. The exact source and literal replay are retained with the evidence.
