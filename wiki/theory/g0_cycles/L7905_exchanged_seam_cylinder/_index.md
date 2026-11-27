---
name: theory/g0_cycles/L7905_exchanged_seam_cylinder
desc: "A returned sum with exchanged valuations has an exact binary cylinder; its reversing interval contains at most one allowed ordinary pair."
tags: []
sources: []
id: L7905
statement: |
  Let a,H,t be positive integers and let u,v be positive integer
  words of length t and respective totals a+H and a-H, with
  D=2^a-3^t>0. Put
  L=2^H, c=3^t, S=(rho(u)+L*rho(v))/D,
  g=L*rho(v)-rho(u), B=2^(a+H+1), and let r be the least residue
  of (2^(a+H)-rho(u))*c^(-1) modulo B. Positive ordinary odd
  unit paths x to x_t with exact word u and y to y_t with exact
  word v, for which x+L*y=L*x_t+y_t, exist precisely when S is
  integral and x=r+B*k lies in (0,S), with y=(S-x)/L.
  Their normalized endpoints (x,L*y) and (L*x_t,y_t) reverse
  order precisely when x lies in the open interval between
  S/2 and S/2+g/(2c). The intersection J of that interval with
  (0,S) has length less than B/2^(t+2), so at most one such
  ordinary pair reverses order for the fixed words u,v.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:05:14Z
updated: 2026-10-27T12:05:14Z
---

# theory/g0_cycles/L7905_exchanged_seam_cylinder

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7905_exchanged_seam_cylinder/_proof|_proof]]: The two affine word equations reduce ordinary paired paths to one residue class and reversal to an explicit interval.

***

For a positive word w, the cyclic numerator used here is
$$\rho(w)=\sum_{j=0}^{t-1}3^{t-1-j}2^{\sum_{i<j}w_i}.$$
An odd unit path has edges 2^w_i z_(i+1)=3z_i+1, with the
displayed exponent its exact 2-adic valuation.

The [proof](_proof.md) is an exact finite-path calculation. It does
not assume a source cycle, odd t, or ordinary U alone. It retains
the ordinary sum condition before constructing the companion path.

**Standing.** Author-recorded proof, tier 0. Uniqueness of a possible
reversing pair is not its exclusion. No independent verification is
asserted.

**How to verify.** Read the algebra and run the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|finite-path and cylinder checks]].
They reconstruct ordinary witnesses and enumerate nine complete
word cells without a starting-value cutoff.

## Roadmap

The exact criterion and uniqueness bound are complete.
[[theory/g0_cycles/L7906_ordinary_unit_seam_nonreversal/_index|L7906 asks whether the one possible point is excluded]]
for positive unit paths avoiding 1 and odd t.
