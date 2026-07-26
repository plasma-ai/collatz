---
name: g2_divergence/b1/L81_power_law_size_floor/evidence
desc: |
  Machine evidence for L81: exhaustive bridge arithmetic
  (S_V-oddness forcing, mod-3 fertility of 3m+1, the trivial cycle
  1 -> 4 -> 2 -> 1), the consumed L40 integer certificates, and the
  end-to-end floor inequality at concrete shifted roots over all
  real x by exact integer comparisons. Documents the
  not-machine-checkable conditional B-side split.
tags: []
sources: []
created: 2026-07-23T20:57:32Z
updated: 2026-07-24T02:37:31Z
---

# g2_divergence/b1/L81_power_law_size_floor/evidence

[[g2_divergence/b1/L81_power_law_size_floor/_index|..]]

[[g2_divergence/b1/L81_power_law_size_floor/evidence/main.py|main.py]]:
Exact-integer verification of the three bridge steps, the consumed L40
power-comparison certificates, and inequality (iii)'s right half at real-x
resolution over a battery of shifted roots.

[[g2_divergence/b1/L81_power_law_size_floor/evidence/verify/_index|verify/]]:
Second-route check for L81, preserved from the fresh-context adversarial
verification round: a sterile-root NEGATIVE control (Pred(y) = the bare ray
exactly for 3 | y, so the L81 floor shape fails at sterile roots at t = 2^40 —
the discriminator the primary evidence lacks), fertility of the bridge root
exhaustive to 10^7, a 201-root wide battery (every odd m <= 401) to X = 2^16,
the L40 interface echo, and trivial-cycle/composition-law probes. Exit 0 = all
attacks survived.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.2 s, full ~2 s) checks, in order: Step 1's oddness
forcing (every even m has T(m) = m/2 < m, so sigma_T(m) = 1),
Step 2's fertility (odd m gives 3m + 1 == 1 mod 3, even, > 3m,
exhaustively), Step 3's load-bearing trivial-cycle computation
(the forward C-orbit of 1 is exactly 1 -> 4 -> 2 -> 1), the two
consumed L40 integer certificates, and inequality (iii)'s right half
end-to-end at real-x resolution for a battery of shifted roots
3m + 1 (arrival-point reduction; pure-integer comparisons
(4i)^40 (3m+1)^9 >= p^9). The B-side inequality N_B >= P_{m'} is
conditional on a hypothetical bad element and is not
machine-checkable -- that split is documented in the script header.
