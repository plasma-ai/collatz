---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/coverage/evidence
title: "Exact coverage evidence"
desc: "Optimization-safe exact cylinder checks, literal CRT joins, inverse barriers, Mersenne lifts and original shadow prices."
tags: []
sources: []
created: 2026-10-28T04:07:56Z
updated: 2026-10-28T04:20:01Z
---

# Exact coverage evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/coverage/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/coverage/evidence/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/coverage/evidence/produce.py|produce.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/coverage/evidence/main.py
```

The default and `--quick` perform the same checks. The entry point uses
integer and Fraction arithmetic, the standard library and the shared
`tools.Checker`; every failed obligation remains nonzero under `python -O`.
It normally takes under two minutes and 1 GiB. It checks:

- the six displayed inverse-cover rows through precision twelve, with a
  separate literal algorithm for every residue at precision at most six;
- complete leading trees for the sixteen $(D,\lambda)$ tests with
  $D=1,2,3,4$ and $\lambda=1,4,16,64$, replayed at one integer per tree;
- the two finite proper-price banks and their full trajectories to 1;
- the 318 retained mixed guards uniformly, plus 636 literal CRT joins;
- the shadow price identities at $N=3,7,23,25,101$ and a native word
  failure for both control maps;
- the two paired negative cycles, exact finite positive exponent lifts,
  finite exponent distributions, and the deterministic 1000-pair convergent
  envelope comparison;
- the affine all-parameter five/thirty join and its exact peak.

`assets/mixed_shadow_certificates.json` contains mathematical witness
inputs: original guards and finite edge paths, obtained by bounded search.
No search log or cached success is read. The residue/exponent coverage is
derived afresh from these inputs. The search that discovered a witness is
not required to verify it.

The optional `produce.py` continues the mixed search on a chosen ternary
cylinder while carrying its original binary demand. It writes proposed
paths only to ignored `output/` or an explicit output directory. For the
successful precision repair, pass
`--K 12 --r 2 --cap 262144 --budget 250000 --steps 160`.
Its bounded misses are not proof obligations discharged.

The written proofs of L8778–L8784 supply the quantified mathematical
bridges. These author checks do not constitute independent review or a
proof of the open original-minimum supplier. Finite convergence samples
assert nothing about a hypothetical divergent H2 integer.
