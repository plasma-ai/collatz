---
name: theory/g2_divergence/L4580_ternary_fourier_moments_and_relation_tori
title: "Ternary Fourier moments and affine one-relation bounds"
desc: "A complete fourth-moment carry formula bounds every six-digit parity atom on an affine torus with one primitive relation."
tags: []
sources: []
id: L4580
statement: |
  For d>=1 let c_d(t) be the first d ternary digit parities of frac(t),
  W_v=(-1)^(v.c_d), and a_v(k) its Fourier coefficients on R/Z.
  Then 2^(-d) sum_v sum_k |a_v(k)|^4
  =(2/3)(19/27)^d+(1/3)(11/27)^d.
  For r>=3, primitive b in Z^r with every b_i nonzero, and every delta,
  the Haar probability on sum_i b_i x_i=delta mod1 of
  XOR_i c_6(x_i)=e is below 11/40 for every e in F_2^6.
  For r>=4 it is at most 31954441/387420489<1/12.
  For every primitive direction with at least four nonzero entries,
  the sum of the absolute Fourier product weights of its nonzero multiples,
  averaged over the 64 Walsh characters, is at most
  18544683248/282429536481, including arbitrary additional zero entries.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T14:45:00Z
updated: 2026-10-28T14:53:02Z
---

# Ternary Fourier moments and affine one-relation bounds

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4580_ternary_fourier_moments_and_relation_tori/_proof|_proof]]: A complete fourth-moment carry formula bounds every six-digit parity atom on an affine torus with one primitive relation.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean warrant is asserted. The [complete argument](_proof.md) proves the stated
scope; the actual growing-support clock estimate and the original integer
certificate supplier remain open.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/resonance_components|The resonance account explains the application and its missing comparison]].

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/evidence/main.py
```

The deterministic evidence recomputes the finite carry counts, correlation
integrals, model fibers and original-source controls. Infinite implications
are the written arguments; finite tests do not supply their open hypotheses.

## Roadmap

The displayed statement is proved at author standing; nothing in it is open. The actual growing-support clock estimate and the original integer certificate supplier remain open in the linked resonance account.
