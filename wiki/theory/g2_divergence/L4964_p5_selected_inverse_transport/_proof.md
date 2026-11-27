---
name: theory/g2_divergence/L4964_p5_selected_inverse_transport/_proof
title: "Proof: integral inverse transport with all guards"
desc: |
  L4964: The continuing ternary branch is unique and its affine action
  preserves both coordinate exclusions and the selected translation quotient.
tags: []
sources: []
created: 2026-10-27T14:40:00Z
updated: 2026-10-27T14:40:00Z
---

# Proof: integral inverse transport with all guards

***

Use the definitions in
[[theory/g2_divergence/L4964_p5_selected_inverse_transport/_index|the statement]].
Since b>=5, the full past target K_b exceeds three.

If v3(2p-1)=2, only g_2(p) is integral. If v3(2p-1)>=3, both
inverse branches are integral but g_2(p)=(3/2)g_3(p) is divisible by
three, so it has no further P5 predecessor. A complete past of odd
cost greater than three must therefore choose g_3. Its image cannot
be divisible by three either, since another past block is needed.
Consequently v3(2p-1) is exactly two or three, and the first continuing
depth d is uniquely determined by p modulo 27.

The selected congruence gives 3^ell dividing a-p, with ell>=3.
Thus d is also determined by a modulo 27 on every edge on which a
occurs, and 3^d divides 2a-1. This makes the proposed map on future
vertices independent of which past endpoint is attached to them.
The inverse values are positive and at least four: for z>=2^5,
both increasing real functions g_2(z),g_3(z) exceed four. Their
quotients by 2^d are odd, so their exact two-adic depths are d.

Applying f_d to a' returns a, so the complete future of a supplies
the future target L_b+d+1 of a', with the same final depth guard.
Removing the first past block of p leaves a positive past of cost
at least K_b-d for p'. Both endpoints lie in g_d(I_b), since g_d
is increasing. These are literal affine intervals, not rounded bands.

For either role, g_d is injective at a fixed d. Images at different
values of d have different exact two-adic valuations. Thus both role
maps are globally injective on their selected vertices. Their image
graph has exactly the same ordered matchings, allowing cross-role
equalities as before.

Finally the affine constants cancel in a difference:

```text
a'-p'=2^(d+1)(a-p)/3^d,
m'=2^(d+1)m/3^d,
(a'-p')/(4m')=(a-p)/(4m).
```

Every matching polynomial built from those quotients is unchanged.
The image modulus may depend on the branch; this is not an assertion
that a single original nu_B(m) at new parameters equals the count.

For the continuous interval width,
W'=2^(d+1)W/3^d, so m'/W'=m/W. Substituting
L'=L+d+1 and K'=K-d proves the other claimed logarithmic identity.
No increase of CRT resolution or signed-phase saving follows from these
equalities alone.

For a concrete failure of closing on the original family, the selected
edge b=27, m=108, a=245938856, p=191097320 has d=3 and maps to
a'=145741544, p'=113242856, m'=64. The new bands are 27 and 26,
the supplied future target is 32, and the remaining past target is 15.
The past value does not satisfy the original target in its new band.
The edge b=28, a=349121192, p=354369992 gives both new points in
band 27, but again fails that band's original past target. The retained
evidence reconstructs the complete original memberships and these failures.

For 3x-1 the affine inverse has +1 in 2z+1, and the positive fixed
anchor four remains fixed. For 5x+1 the inverse denominator is 5^d;
ternary congruence cannot replace that integrality hypothesis. Neither
control is excluded by the proved identity. ∎
