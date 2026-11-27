---
name: theory/g2_divergence/L4866_finite_clock_bank_renewal
title: "A complete renewal bound for a finite bank of relative clocks"
desc: "Bounded actual differences selected among finitely many offsets transfer divergence and H2 under a complete renewal envelope; uniform same-cut supply still fails."
tags: []
sources: []
id: L4866
statement: |
  Let x_0,y_0 be positive ordinary shortcut 3x+1 originals.
  Fix B>=1 and a set S of m>=1 integer offsets. At increasing integer
  times t_i suppose delta_i in S has nonnegative t_i+delta_i and
  1<=abs(T^t_i(y_0)-T^(t_i+delta_i)(x_0))<=B.
  Set ell_i=t_(i+1)-t_i and E_i=sup_(j>=i)(7m ell_j-2(t_j-t_i)).
  If x_0 diverges and liminf_i E_i is finite, then y_0 diverges and
  has H2. More precisely, choose R>=1 with (3/2)^R>B and put
  rho=1+2/(7m), G_m=(3/2)(rho^(m+1)-1),
  H_m=3rho(rho^m-1)/(rho-1). After discarding finitely many cuts,
  D_y(t_i)<=G_m E_i+H_m R<=E_i+4mR, with G_m<1,H_m<4m.
  No cut or renewal supplier is asserted. Even a paid unit reset with full
  input D_n(0)=15 and a displayed forward floor admits arbitrarily long
  intervals with no bounded difference at any prescribed finite bank of clocks,
  as a family of varying convergent ordinary originals.
status: proved
tier: 0
depends_on: [L4506, L4861, L4862]
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:16:24Z
---

# A complete renewal bound for a finite bank of relative clocks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4866_finite_clock_bank_renewal/_proof|_proof]]: Complete argument, hypotheses and limitations.

[[theory/g2_divergence/L4866_finite_clock_bank_renewal/evidence/_index|evidence/]]: Re-runnable exact finite checks, with their mathematical scope and limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
establishes the stated implication at its explicit hypotheses. No independent
examination, formal verification or proof of L528 is claimed.

**Dependency roles.**
[[theory/g2_divergence/L4861_bounded_difference_renewal_transport/_index|L4861]]
supplies the same-offset odd-run separation, re-derived in the proof.
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506]]
identifies the complete envelope criterion with H2.
[[theory/g2_divergence/L4862_half_source_reset_depth_obstruction/_index|L4862]]
supplies the paid ordinary originals used in the uniform-supplier obstruction.

## Roadmap

The stated result is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|source-preserving sketch]] retains the separate original-price,
actual-occurrence and terminal obligations. Its hardest open supplier is not
claimed to be strictly weaker than L528.

## How to verify

Read the complete statement and [proof](_proof.md), including the controls
and the limits of its application.

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4866_finite_clock_bank_renewal/evidence/main.py
```

The [[theory/g2_divergence/L4866_finite_clock_bank_renewal/evidence/_index|evidence scope]] states the finite domains
and the infinite assertions that computation does not establish.
