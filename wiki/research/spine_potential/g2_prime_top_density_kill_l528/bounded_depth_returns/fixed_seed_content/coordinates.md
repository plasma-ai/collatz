---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/coordinates
title: Coordinates and the occurrence obligation
desc: |
  Fixed seed, exact mismatch, height and formal H2 conventions used by the supply results.
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:00:00Z
---

# Coordinates and the occurrence obligation

***

Use the shortcut map T(x)=(3x+1)/2 for odd x and x/2 for even x.
In the shifted coordinate z=x+1 a parity bit 1 sends z to 3z/2 and a
bit 0 sends z to (z+1)/2. A depth d means the binary block 1^d0;
zero runs outside such blocks are allowed. Word order is chronological.
Write beta=log2(3). All times t are shortcut times, whereas j denotes
a stage index. A period's number of stages is k, and its binary length
is L. Confusing these clocks would invalidate the height estimates.

For a prefix of length t and odd count O_t define its deposit E_t by
2^t z_t=3^O_t z_0+E_t. The full-prefix multipliers are
P_t=3^O_t/2^t and Y_t=(3^O_t+E_t)/2^t. A form (a,b) is primitive
when gcd(a,b)=1 and has height h=abs(a)+abs(b). Its surplus at the
same two-adic seed nu_z is v2(a nu_z+b)-log2(h), provided the
evaluation is nonzero. A formal tape determines one seed; its finite
residues are used only to check valuations of forms at that seed.

[[theory/g2_divergence/L4000_complete_seed_pullback/_index|The complete pullback law]] preserves all ancestors.
[[theory/g2_divergence/L1019_original_seed_periodic_certificates/_index|L1019 supplies the exact first-mismatch precision]].
Translating x to z changes an integral coefficient pair (A,B) to
(A,B-A), preserving its gcd and evaluation. For all-odd continuation
the local form is z; for all-zero continuation it is z-1.

For a formal tape let d_t be its number of consecutive ones from time t.
A pd time k satisfies 3d_t-2(t-k)<=3d_k for every t>=k.
H2 means that cofinally many such k have uniformly bounded d_k.
DIV* here means P_t tends to infinity at all shortcut times. Together
with the positive deposits this forces divergent real trajectories for
any positive realization. This formal condition is used to build hard
fixtures; it is not asserted for every H2 tape or every divergent orbit.

The elementary consumer is exact: at a fixed positive integer z_0,
2^M dividing a nonzero a z_0+b implies 2^M<=z_0 h. For a fixed
rational nu_z=p/q with odd q the analogous bound is
2^M<=(abs(p)+abs(q))h, after clearing q. A divergent positive orbit
cannot have two equal endpoints, so its occurring period forms are
nonzero. The constructions prove nonvanishing more explicitly by their
first mismatches.

The unrestricted positive-integer supplier is equivalent to L528:
it excludes every hypothetical divergent positive H2 realization by the
consumer, and L528 makes its integer quantification empty. This is the
vacuity direction of
[[theory/g2_divergence/L1014_seed_certificate_characterization/_index|L1014's certificate characterization]].
It is not a strictly weaker keystone. Formal-tape supply is a different
assertion and is not obtained by changing lifts or parameters.
