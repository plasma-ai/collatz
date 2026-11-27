---
name: theory/g2_divergence/L4861_bounded_difference_renewal_transport
title: A renewal envelope for actual bounded-difference returns
desc: A complete envelope of return gaps transfers divergence and H2 without bounding the intermediate affine states.
tags: []
sources: []
id: L4861
statement: |
  Let x_t,y_t be two positive ordinary shortcut 3x+1 orbits with
  a fixed relative clock. Let t_i be strictly increasing integer cuts
  with 1<=abs(y_(t_i)-x_(t_i))<=B for one integer B>=1. Choose
  R>=1 with 3^R>B*2^R, and suppose x_(t_i)>=3B at every cut.
  Write ell_i=t_(i+1)-t_i and E_i=sup_(j>=i)(7ell_j-2(t_j-t_i)).
  With D_y(t)=sup_(s>=0)(3v2(y_(t+s)+1)-2s), one has
  D_y(t_i)<=48E_i/49+27R/7<=E_i+4R.
  If x_t diverges and liminf_i E_i is finite, then y_t diverges
  and has H2. In this implication the floor x_(t_i)>=3B can be
  obtained by discarding finitely many cuts. If all differences
  at cuts are positive, the quantitative inequality needs no
  floor beyond positivity. Uniform cut gaps ell_i<=L also give
  output odd-run lengths at most 2L+R after t_0.
  No occurrence or renewal-envelope bound is asserted from H2 of x alone.
status: proved
tier: 0
depends_on: [L4506]
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T14:42:01Z
---

# A renewal envelope for actual bounded-difference returns

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4861_bounded_difference_renewal_transport/_proof|_proof]]: Complete argument, hypotheses and limitations of the claim.

[[theory/g2_divergence/L4861_bounded_difference_renewal_transport/evidence/_index|evidence/]]: Exact arithmetic checks and their finite mathematical scope.

***

**Standing.** Author-recorded, tier 0. The complete
[proof](_proof.md) establishes the stated conditional result or obstruction.
No independent examination, formal verification or whole-L528 proof is claimed.

**Dependency roles.**
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506]]
converts a cofinal bound on the complete output depth envelope into H2.
The return separation and quantitative renewal inequality are proved here.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|actual-return sketch]] explains the
role of this result and retains the source-wide occurrence and terminal gaps.
The stated result is complete at author standing; it does not supply a
return sequence on an arbitrary hypothetical divergent H2 original.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4861_bounded_difference_renewal_transport/evidence/main.py
```

The [[theory/g2_divergence/L4861_bounded_difference_renewal_transport/evidence/_index|evidence scope]] separates
exact finite checks from the universal deductions in the written proof.
