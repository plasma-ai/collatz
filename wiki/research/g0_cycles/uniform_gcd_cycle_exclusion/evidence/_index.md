---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/evidence
desc: "Exact density, fixed-norm, equal-window and raw-triple limitations, signed certificates, and literal coprime carry fixtures."
tags: []
sources: []
created: 2026-10-24T12:57:39Z
updated: 2026-10-24T20:36:42Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/evidence

[[research/g0_cycles/uniform_gcd_cycle_exclusion/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/evidence/main.py
```

The checker reads L1057's retained word by its repository path, reconstructs
its numerators, and counts every unordered pair below each modulus's real
half-threshold. It checks all 112 possible 6-smooth moduli up to
$2K(K+1)$ and the exact largest capacity ratio $391/20736$ in that range.
The proof excludes larger moduli by the total pair count. It also checks
the known four-sum certificate on the same word, so failure of this density
criterion is not confused with absence of a four-sum.

The driver also reconstructs the two-prefix $(41,65)$ word, computes its
fixed sparse norm by the exact multiplication matrix implementation in
L1064, and checks the stated inequality against the whole conductor.
An explicit length-14 word supplies the even-support vanishing relation.
Finally, it constructs three coprime fixtures from L1057's word using
independent zero-based swaps $(195,264)$ and $(155,147)$, and checks
their literal totals and rotation values. It does not infer weighted-pair
absence or positive-four-sum coverage from those checks.

It also retains four exact signed certificates on the displayed L1057
and L1058 counterwords. Deterministic largest differencing records the
leaf signs, and the final odd numerator is recomputed directly against
the full conductor. This finite success is not a uniform supplier theorem.

The computation is exact, author-recorded, and runs under optimized Python.
Each failure is restricted to the specific rule its witness contradicts.

The sparse-selector tests additionally retain the double swap
$(155,147),(149,145)$ and triple swap adding $(185,135)$, each
applied in order to a fresh copy of L1057's word. The first four
fixtures admit the exact residual $x_{159}-x_{187}+x_{167}\in(-1,0)$.
On the triple-swap word, a complete nearest-term search over every pair
of positive terms, including repeated indices, proves that every mixed
raw signed triple has absolute value greater than 20. Negation covers
the opposite mixed sign; all-same-sign triples exceed three because
every coordinate exceeds one. The minimum is attained by
$x_{147}-x_{183}+x_{196}$.

For all five fixtures it exhausts the selector
$(x_{p+L}-x_p)-(2x_{q+L}-x_q)$ over every cyclic length
$1\le L<K$ and pairs of windows with equal exponent sum. Sorted
nearest-term searches are complete, and every minimum exceeds one.
It also checks the canonical literal-offset certificate
$x_{129}-8x_{182}-1$ after removal of its exact factors $2^7 3^4$.
These finite results distinguish failures of particular selectors from
an unsupported lower bound on all signed certificate supports.
