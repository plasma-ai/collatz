---
name: theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/evidence
desc: |
  Exact rational and 110-dps mpmath interval verification for L13708:
  depth-14 Base-2 saving to 0.917494, Nashida ratio (> 23,531x),
  14-state unrestricted guarded clock (< 15.513 < 16), protected
  E_(2, 3) clocks (< 3) and ordered first-exit pullback (< 0.955),
  two-window stopping (K = 42, 224), and 697/2304 chord bound.
tags: []
sources: []
created: 2026-12-08T15:05:00Z
updated: 2026-12-08T15:05:00Z
---

# theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/evidence

[[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_index|..]]

[[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/evidence/main.py|main.py]]: Verification driver for L13708.

***

The verification driver [main.py](main.py) uses exact `int`/`Fraction`
arithmetic and 110-dps `mpmath.iv` interval arithmetic to verify:

1. **Clause (a):** Depth-14 Base-2 saving
   $0.204999(0.491970 - 0.4919455) > 0.000005$ (driving `0.917499` to
   `0.917494`), drift excess coefficient `< 0.587`, and Nashida ratio
   $0.082506 / (3.5061397668 \times 10^{-6}) > 23{,}531$.
2. **Clause (b):** Exact integer entropy certificate
   $(29^{29} 21^{21})^{500} 2^{24550} > 50^{25000}$ ($1 - H_2(0.58) > 0.018$)
   and exact 14-state guarded clock bound `< 15.513 < 16` at both
   endpoints $s \in \{0, 1\}$.
3. **Clause (c):** Exact protected $E_{2, 3}$ branch clocks (`< 3`)
   and ordered first-exit pullback `763971043 / 800000000 < 0.955`.
4. **Clause (d):** Two-window negative-variation bounds at `K = 42`
   and `K = 224`, exact balanced-batch chord bound
   $1/4 + (11/24)^2 / 4 = 697/2304$, and single-peak obstruction check.

## What the run cannot show

To keep default evidence replay under five seconds, this driver does
not compile or execute the standalone zero-float GMP+pthreads C
certifier (`27,190` crossing + `23` single-density exact dual-simplex
boxes, `1 GiB` depth-14 Base-2 order-12 DP `3692184807 / 10^9`, and
1,600-cell scalar projection hull). That C certifier was compiled fresh
with `cc -O3 -Wall -Wextra` (`0` warnings) and replayed live to `PASS`
during development.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/evidence/main.py
```
