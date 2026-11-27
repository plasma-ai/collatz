---
name: theory/g1_tower/L3602_shared_exponent_price_obstruction/_proof
desc: Uniform higher bits over each complete dyadic multiplication period force an arbitrarily large mean longest-run energy.
tags: []
sources: []
created: 2026-10-26T22:35:29Z
updated: 2026-10-26T22:35:29Z
---

# theory/g1_tower/L3602_shared_exponent_price_obstruction/_proof

***

For L>=3, the order of 3 modulo 2^L is 2^(L-2). Indeed
v2(3^(2^n)-1)=n+2 for n>=1, by induction using that
3^(2^n)+1 has valuation one. The odd powers of 3 are 3 modulo 8
and the even powers are 1 modulo 8. Counting residues therefore shows
that the generated subgroup consists exactly of all residues congruent
to 1 or 3 modulo 8.

Multiplication by any fixed odd M permutes the odd residues. Over one
period, 3^a M modulo 2^L consequently visits each residue in its coset
once. For each allowed low three-bit word, its higher L-3 bits visit
every binary word of length L-3 exactly once. Subtracting one from an
odd integer changes only its last bit. Thus the bits in positions
3,...,L-1 of 3^a M-1 are jointly uniform over a complete period.

Let H_s(z)=(ell_1(z)-s)_+. Fix an integer R>=1 and put b=s+R.
Take m disjoint blocks of b bits, all above position two, and set
L=3+mb. Uniformity of the higher bits shows that the fraction of the
period for which at least one of these blocks is all ones is exactly

```text
1-(1-2^(-b))^m.
```

On that event H_s(3^a M-1)>=R. The event is periodic in a, so its
density over the first A exponents tends to that same fraction as
A tends to infinity. Since E_(w,s)>=H_s by nonnegativity and w_1=1,

```text
liminf_(A->infinity) (1/A) sum_(a<A) E_(w,s)(3^a M-1)
 >= R*(1-(1-2^(-b))^m).
```

For each fixed R choose m so that the right-hand factor is at least
one half. The limit inferior is then at least R/2 for every R. This
is exactly divergence of the temporal mean to positive infinity.
Subtracting any finite p times A cannot give a bounded supremum.

There is also an exact first-moment formula for the unweighted energy.
For L>=s+4, count just the all-one windows of width s+1 starting at
positions 3,...,L-s-1. Their mean over the period is

```text
(L-s-3)/2^(s+1).
```

They form a lower bound for the full energy of the positive integer;
zero padding above its leading bit creates no all-one window. The
executable check verifies this formula for L=20, s=8 and 12, at M=1
and M=7. At s=8 its mean 9/512 already exceeds 1/100. The proof for
arbitrary s uses arbitrarily large fixed L before letting A grow; it
never treats a numerical scan as an infinite-tail certificate.

The integer M stays fixed in every limit. The same periodic argument
works for powers of 5, whose subgroup modulo 2^L consists of residues
1 or 5 modulo 8. The result has no additive toll, so it distinguishes
neither 3x+1 from 3x-1 nor their orbit types. It is an obstruction to
the proposed resource, not an orbit-exclusion theorem. In particular
the positive seed-seven control remains in its domain.
