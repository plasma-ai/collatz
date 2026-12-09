---
name: theory/spine_potential/L10866_exact_inherited_image_transfer/_proof
desc: "Author argument for L10866 at its stated scope."
tags: []
sources: []
created: 2026-10-29T04:27:30Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L10866_exact_inherited_image_transfer/_proof

***

For every fixed H-step parity word, its affine map has slope 3^o/2^H.
The two lifts a and a+2^H therefore give endpoints b and b+3^o before
the next step. They have opposite parity, since 3^o is odd. Applying T
proves the two-lift recurrence, with the source label changing from a to
a+t2^H if it is retained explicitly. Thus original valuations and
thresholds can also be carried without an endpoint reset.

Each parity word has exactly one residue modulo 2^H, by this successive
opposite-parity lifting. (This parity-vector residue bijection and affine iterate law along residue classes are [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], and [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Hence sum_b f_(H,o)(b)=binom(H,o).
Nonnegative starting values remain nonnegative. Applying the same H-step
word to the negative integer a-2^H gives b-3^o; every negative integer
remains negative under the shortcut map. Thus 0<=b<3^o. The affine
formula also yields T^H(2^H+a)=3^o+b.

To invert an even extension, its pre-step value must be 2b, and its
previous b is 2b modulo 3^o. To invert an odd extension, its pre-step
value is (2b-1)/3, requiring b=2 mod 3; its previous b is this number
modulo 3^(o-1). Both lifts fall in the corresponding two-copy interval,
so the inverse formula counts each valid predecessor once.

The parity bijection is also valid 2-adically. The integer-specific input
in subsequent consumers is the archimedean representative and endpoint
interval, not an alleged failure of the parity bijection for 2-adic inputs.

**Verification record.** Complete author proof, tier 0. Exact recurrence
and direct trajectory counts agree for every H=1 through 12; at H=12
there are 1535 states, 4096 sources and maximum multiplicity 18.
