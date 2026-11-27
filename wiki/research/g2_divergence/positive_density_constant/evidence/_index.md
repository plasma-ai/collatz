---
name: research/g2_divergence/positive_density_constant/evidence
desc: |
  Three programs. The entry point checks exhaustively that the backward
  tree with letters at most 6 reaches every unit class mod 3^K at the
  minimal depths 1, 7, 8 and 11 for K = 1 to 4, plus the target-side
  growth identity. One probe tabulates the offset law's Fourier decay
  and pointwise minima up to level 15. The other checks the partner
  cycle and its singular values and measures the coverage recursion
  against the independent model and against dilated intervals.
tags: []
sources: []
created: 2026-11-03T17:44:56Z
updated: 2026-11-10T22:34:55Z
---

# research/g2_divergence/positive_density_constant/evidence

[[research/g2_divergence/positive_density_constant/_index|..]]

[[research/g2_divergence/positive_density_constant/evidence/coverage_dynamics_probe.py|coverage_dynamics_probe.py]]: ...

[[research/g2_divergence/positive_density_constant/evidence/main.py|main.py]]: ...

[[research/g2_divergence/positive_density_constant/evidence/residue_density_probe.py|residue_density_probe.py]]: ...

***

This folder supports the
[[research/g2_divergence/positive_density_constant/seed_coverage|seed and
coverage page]]. All three programs run from the repository root with the
repository's environment, use numpy (the third also scipy) and the shared
`tools.Checker`, and exit nonzero on any failed check, also under
`python -O`.

[main.py](main.py) is the entry point. It checks the finite cases of the
uniform coverage statement UCC(K, L) over every unit residue t mod 3^(K+L),
which covers every 3-adic unit target. It also checks their minimality and the
growth identity of Lemma B(ii) with its target-side form of the same depths.
The default run takes under ten seconds and under 2 GB of memory; `--quick`
stops at K = 3 and takes under a second. It proves those finite cases and
nothing for larger K.

[residue_density_probe.py](residue_density_probe.py) is declared as an
additional entry. It computes the offset law μ_n up to n = 15 in floating point
(`--quick`: n = 12), checks that each computed law is consistent, and prints
the observations the post-mortems cite. The checks cover mass, support on the
units, projectivity and positivity. The observations are the largest Fourier
coefficient at frequencies prime to 3, the minimum of the residue density over
unit residues, its value at 1, and the one-level mixing mean. The printed
values are exploratory and claim nothing asymptotic. The default run takes
under ten seconds and under 3 GB of memory.

[coverage_dynamics_probe.py](coverage_dynamics_probe.py) is declared as an
additional entry. It checks two facts for each level M from 3 to 9
(`--quick`: 3 to 6): the partner graph of Lemma B(iii) is one cycle through
all alive classes, and, for M ≤ 7, the one-step pre-image operator's second
singular value matches the closed form of attempt 5, to within 1e-9 in floating
point. It prints the two-step singular values. For every unit class at K = 4
(`--quick`: K = 3) it prints the growth of the recursion against the independent
model, the ratio u_L/u_(L−1)^2, and the uncovered sets' Fourier energy on two
bands of small frequencies prime to 3, the low band 1 to 30 and the small dyadic
chains, relative to a random subset of the units. For the dilated-interval sets
of attempt 5 at m = 10, 12 and 14 (`--quick`: 8 and 10) it prints density, the
two conditional probabilities and the same energies. The printed values are
exploratory and claim nothing asymptotic. The default run takes about five
seconds and under 1 GB of memory.
