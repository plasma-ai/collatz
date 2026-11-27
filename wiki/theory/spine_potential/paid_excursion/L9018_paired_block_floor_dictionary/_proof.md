---
name: theory/spine_potential/paid_excursion/L9018_paired_block_floor_dictionary/_proof
desc: "Author proof of L9018 with its native admission hypotheses."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/paid_excursion/L9018_paired_block_floor_dictionary/_proof

***

For a pair indexed by c=2 or c=3, the native formulas are

    AB: t'= (27t+2)/16, t=10 mod16;
    BA: t'= (27t+3)/16, t=7 mod16.

Each pair contains one A and one B, but its carry depends on their
order. Write beta=27/16. On an infinite admitted path define

    delta_n = sum_(j>=0) c_(n+j) 16^j / 27^(j+1),
    tau=t_0+delta_0.

Then

    2/11 <= delta_n <= 3/11,
    delta_(n+1)=(27 delta_n-c_n)/16,
    t_n=floor(tau beta^n).

For a positive ordinary survivor both inequalities are strict. Equality
would make the carry tail constant, hence the native pair word eventually
periodic. The constant-pair centers are -2/11 and -3/11, not integers;
The closed interval is retained
for finite calculations and for the exact limiting real branches.

These are **proved identities**, not a bound on how long an ordinary
positive original can remain admitted.

### The real interval does not supply the native digit restriction

Suppose a real orbit has integer parts g_n and fractional parts in
I=[2/11,3/11]. Its integer carry d_n=16g_(n+1)-27g_n satisfies

    6/11 <= d_n=27 delta_n-16 delta_(n+1) <=49/11.

Hence d_n is one of 1,2,3,4, and

    g_(n+1)=ceil(27g_n/16).

This also proves uniqueness of a confined real starting point in any
given unit interval: its integer parts are determined by g_0, and two
possible starting points would have bounded difference after multiplication
by beta^n for every n, forcing their initial difference to vanish.

It does **not** prove that no such point exists. The location-sensitive
partial-decoupling hypothesis of Flatto--Lagarias--Pollington, Theorem
1.2, holds here: with s=2/11 and width w=1/11,

    w>=1/16,    16w-1=5/11 <= 11s=2 <=16-27w=149/11.

Its relevant conclusion is precisely uniqueness, re-derived above.
Theorem 1.1's stronger decoupling/counting interface fails its width
hypothesis w<=1/16. The [[../library/flatto_lagarias_pollington_1995_fractional_parts/theorem_1_2|source interface is a uniqueness conclusion]], not a price supplier.
The local derivation above does not rely on an external theorem.

The extra carries are realized even with positive integer parts in a
single band step:

    g=13, delta=3/16  -> g'=22, delta'=65/256, d=1;
    g=4,  delta=4/15 -> g'=7,  delta'=1/5,   d=4.

Neither initial g is admitted by AB or BA. Thus the proposed *one-step*
dictionary replacing native pair admission by the interval alone is
**false**. These are finite examples; no infinite positive band orbit
using an extra carry is asserted to exist.

The corrected exact interface is

    positive native pair survivor
      iff a positive real tau has all fractional parts in I,
          floor(tau)>=1, and all its carries d_n belong to {2,3}.

Equivalently, it is a positive integer orbit of ceil(27t/16) with every
state in {7,10} mod16. The additional carry condition is essential to
the proved correspondence, even though strict inclusion of the infinite
survivor sets has not been established. Proving avoidance for that
restricted rounding map remains **open here**. No equivalence with
Mahler's original 3/2 problem is claimed.

For the strict tail endpoints, a constant carry c repeated s times
forces 16^s to divide 11t+c. For a fixed ordinary integer and all s,
this gives t=-c/11, impossible for an integer when c=2 or 3.
The equivalence itself uses the closed interval and does not require
this strictness. The pair formulas follow by direct composition of A
and B; their residue classes follow by solving 27t+c=0 modulo 16.

For the converse, the integer carry equation and its residue class give
g_(n+1)=(27g_n+c_n)/16, exactly the admitted pair map. Positivity is
preserved, so every pair is literal on the same ordinary original.
