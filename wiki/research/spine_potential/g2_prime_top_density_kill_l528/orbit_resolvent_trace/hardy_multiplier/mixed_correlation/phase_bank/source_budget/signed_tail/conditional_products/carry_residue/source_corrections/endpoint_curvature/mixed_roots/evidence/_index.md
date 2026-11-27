---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/evidence
title: "Evidence for endpoint, root and anchored source claims"
desc: "Portable exact relation, forcing, telescope, block-moment and certified quadrature checks for L10285-L10288; no cache, private input or independent tier."
tags: []
sources: []
created: 2026-10-28T06:54:34Z
updated: 2026-10-28T09:20:54Z
---

# Evidence for endpoint, root and anchored source claims

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/evidence/main.py
```

The default and --quick both run every retained check. Typical runtime is
under a minute. Dependencies are Python, NumPy, repository tools and the
phase, finite-logarithm, orbit and exact-field helpers in the sibling
endpoint_curvature/evidence/util directory. All paths resolve relative
to the entry point. Optional --outdir writes disposable checks.json;
no output is read as evidence. Exact inputs are explicit in util/.

The checks recompute the four-row relations, source72 background reversal,
source3 OOE sign, source27 diagonal-final coincidence, dyadic packet
identities, full-pd controls, and the original-source two-root telescopes.
The exact-field dyadic checks use the rational potential w(y)=y/(1+y)
to test the same row and scalar algebra; the general Phi identity is
proved from its own scalar formula, not inferred from that finite check.
They certify every stated Haar sign with the bounds in
[[theory/g2_divergence/L10285_higher_order_endpoint_relations/_proof|the endpoint relation proof]] and
[[theory/g2_divergence/L10286_mixed_root_curvature_banks/_proof|the root-bank proof]]. Mathematical obligations use explicit
failure branches and the shared Checker, including under python -O.

The original source checks also cover 132 successor-density levels,
the exact weak anchor signs, and the linear/quadratic block moments of
[[theory/g2_divergence/L10288_collisions_with_divergent_log_mass/_index|L10288's fixed collision tape]].
The anchor checks recompute 288 density and reset-row levels on twelve
actual sources, together with five useful-scale certificates from
[[theory/g2_divergence/L10287_anchored_source_transport/_proof|L10287's proof]].
Their Fourier-polynomial strip widths are derived for each density;
no small-polynomial error constant is applied outside its stated scope.

The arithmetic model combines exact integers/rationals with binary64
round-to-nearest, including square root, for the enclosed grid values.
All-parameter identities and infinite cycle bounds are separate proofs;
finite point checks do not establish their universal quantifiers.
This is author evidence only. The permanent logarithmic supplier and
L528 are not checked or proved by this executable.
