---
name: research/g2_divergence/positive_density_constant/entropy_route/evidence
desc: |
  The finite certificates of the entropy route: an entry point, eight
  certificate modules and two integer kernels in C++. They check the
  enclosures of J_1 to J_17, the profiles behind E(m) <= 2^96 m^-6, the
  depth-22 mass above 89/50, the startup at d = 385000, the conductor
  intervals of Theorem 9.1 and the terminal, clock and tower gates. They
  check no proof.
tags: []
sources: []
created: 2026-12-02T22:41:52Z
updated: 2026-12-03T04:29:09Z
---

# research/g2_divergence/positive_density_constant/entropy_route/evidence

[[research/g2_divergence/positive_density_constant/entropy_route/_index|..]]

[[research/g2_divergence/positive_density_constant/entropy_route/evidence/main.py|main.py]]: ...

***

This folder supports
[[research/g2_divergence/positive_density_constant/entropy_route/_index|the
entropy route to an explicit density constant]]. Run the entry point from the
repository root with the repository's environment:

```sh
uv run --no-sync python wiki/research/g2_divergence/positive_density_constant/entropy_route/evidence/main.py
```

The default run needs a C++17 compiler with `unsigned __int128`, the one that
`CXX` names or else `c++`. It rebuilds both kernels, compares their output
with the records under `assets/`, and runs every certificate; it takes under
a minute and under 2 GB of memory. `--quick` skips the level-17 kernel, reads
its retained record, and takes a few seconds. The program exits nonzero on
any failed check, also under `python -O`.

[main.py](main.py) records each certificate as one check and pins the figures
the pages quote. Its docstring lists the clauses (a) to (g) by section:

- (a) the two kernels reproduce their retained records;
- (b) the 1760 comparisons behind J_h ≤ 6·2^128 h^(−7) (Section 4);
- (c) the bounds J_h < 2/p_h for 3 ≤ h ≤ 17 from the kernel, the harmonic
  profile on 1683 bins and the induction past 2^30 (Section 5);
- (d) the continuous-reference profile with 1729349 candidate rows, hence
  J_h ≤ 6·2^96 h^(−7) (Section 6);
- (e) the startup at d = 385000, with least packing margin 3233.25 and
  propagation sum below 13/10 (Section 8);
- (f) the conductor intervals of Theorem 9.1 through 4055466 with Fourier
  margin 2212347/20, by two implementations of the same closed-form bounds
  that share only `util/require.py` (Section 9);
- (g) the terminal, census, clock, seed and tower gates (Sections 10 to 14).

The modules under `util/` are the certificates as the derivation's author
wrote them, with three mechanical changes. Every `assert` is a call of
`require`, which raises under `python -O` too. Imports name the `util`
package. Blocks that these pages do not use are removed: an earlier, weaker
entropy envelope, an earlier startup at d = 560000, and a second parameter
set for the routing theorem. The two C++ kernels are unchanged; each refuses
to compile with assertions disabled. `assets/` holds the kernels' output
records, which the default run reproduces line for line, apart from the
floating-point rendering of the mass on the last line of the depth-22
record.

Arithmetic is exact: integers and `Fraction` in Python, fixed-point integers
with explicit error bounds in the kernels. Floating point is used only to
print.

**Limits.** The programs check finite inequalities and enclosures. They do
not check the entropy inequalities, the transport and census lemmas, the
routing construction, the local-limit count, or the theorem of Vandehey that
Section 9 imports. A passing run is not a review of the argument.
