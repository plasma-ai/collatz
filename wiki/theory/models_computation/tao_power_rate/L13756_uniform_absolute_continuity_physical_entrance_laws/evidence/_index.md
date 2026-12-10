---
name: theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/evidence
desc: |
  Zero-assert flint.arb and exact int/Fraction verification suite for L13756
  checking all analytic thresholds, Z/3Z digit-information convolution, 4-map
  affine parity bijections, odd-part bijection, hand k=4 census, all 96 rows
  of the 4-map census (max ternary collision 96872697/33554432), and live
  k=14, M=196 full-orbit and exact rational reciprocal-sum replay.
tags: []
sources: []
created: 2026-12-10T01:17:45Z
updated: 2026-12-10T01:17:45Z
---

# theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/evidence

[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|..]]

[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/evidence/main.py|main.py]]: Zero-assert `flint.arb` and exact `int`/`Fraction` verification driver for L13756 Clauses (a)–(c).

***

The verification driver [main.py](main.py) uses 60-digit `flint.arb` ball
arithmetic and exact Python `int`/`Fraction` arithmetic (zero bare `assert`s,
zero uncertified floats) to check:

1. **Analytic thresholds (Clauses (a)–(c)):** certified `flint.arb` inequalities
   $\sqrt{3}/(2\sqrt{2} - 1) < 1$, $12\log_2 3 < 20$, $1 - \frac{3}{5}\log_2 3 > 0$,
   $40(1 - \frac{1}{2}\log_2 3) > 4$, $1/\log_2 5 < 1/2$, and Tao Proposition 1.11
   timed-converse margins ($1 - 0.505\log_2 3 > 0.199$, $5.3 \cdot 0.199 > 1$,
   $5.5 + 21(0.001) = 5.521 < 5.6$).
2. **Exact algebraic identities:** `Fraction` proof of
   $J(p * p') = \frac{1}{2} J(p) J(p')$ on 25 law pairs on $\mathbb{Z}/3\mathbb{Z}$;
   exhaustive parity-word bijection and exact affine formula
   $T^t(x) = a^j 2^{-t} x + c Y_j$ across all four maps ($t \le 8$ full,
   $t \le 6$ `--quick`); exact odd-part bijection $b_M(u)$ and elapsed-time
   shift $t = s - v_2(b_M(u))$.
3. **Exact finite censuses:** live replay of $k = 4, M = 8$ (all four maps);
   exhaustive audit of all 96 distinct rows in
   [assets/census_summary.json](assets/census_summary.json) verifying
   $E + M + N = 2^k - 1$, mod-$3/9/27$ bin sums, exact zero-residue formula on
   all 72 ternary rows, max ternary collision ratio $96872697/33554432 < 2.888$
   at $(3x-1, k = 16, M = 256)$, and the $(3x+1, k = 22, M = 10648)$ witness
   pin; live exact Python replay of all four maps at $k = 14, M = 196$
   matching every field of `census_summary.json` plus exact rational
   reciprocal-sum counts ($U > 4, 8, 16, \lceil \max U \rceil$). In `--quick`
   mode the live replay runs at $k = 10, M = 64$ without reciprocal sums.

## What the run cannot show

The driver certifies all finite census rows, algebraic identities, live
$k = 14$ orbit and reciprocal-sum replays, and every numerical inequality
in the proof; the asymptotic limits (`(E1)`–`(E13)`, `(1)`–`(10)`) are proved
on [the proof page](../_proof.md).

## Commands and runtime

Run from the repository root (default full mode takes under 5 seconds;
`--quick` takes under 1 second):

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/evidence/main.py
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/evidence/main.py --quick
```
