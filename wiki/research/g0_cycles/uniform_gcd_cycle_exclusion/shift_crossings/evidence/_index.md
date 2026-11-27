---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/shift_crossings/evidence
desc: "Exact coprime quadratic crossings, the four-point fixture certificate, and positive affine-return and Pell-reduction tests."
tags: []
sources: []
created: 2026-10-24T21:48:31Z
updated: 2026-10-24T22:37:15Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/shift_crossings/evidence

[[research/g0_cycles/uniform_gcd_cycle_exclusion/shift_crossings/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/shift_crossings/evidence/main.py|main.py]]: ...

[[research/g0_cycles/uniform_gcd_cycle_exclusion/shift_crossings/evidence/wider_three.py|wider_three.py]]: ...

***

Run `main.py` from the repository root using `uv run --no-sync python`
and its repository-relative path. The entry point documents its exact
coverage and uses integer and rational arithmetic. The full run takes
a few seconds. These are author checks, not independent review.

`wider_three.py`, called by the entry point, checks the complete
three-point window stated on the owning research page. The exact
arc-correction filter admits 2,521 candidates; their 1,764 strict
crossings contain no odd forcing of absolute value at most three.
The fixed window gives no unrestricted support-size conclusion.
