---
name: theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/evidence
desc: |
  Zero-assert exact integer, Fraction, 256-bit/1000-bit flint.arb, and C11
  verification suite for L13749 covering the 11 two-run cutoffs (409,346,813
  pairs), bounded-descent < 26.4% and F_1 > (2n)^802 / (2n)^726 scans,
  nonbase stratum maxima up to (260, 164) and global q = 5 scan (22,369,622
  seeds), DEN > 850 (L328 alone), and homogeneous phase-block integrals.
tags: []
sources: []
created: 2026-12-10T01:14:03Z
updated: 2026-12-10T01:14:03Z
---

# theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/evidence

[[theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/_index|..]]

[[theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/evidence/main.py|main.py]]: Zero-assert exact integer, Fraction, flint.arb, and C11 verification driver for L13749.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/evidence/main.py
```

Exit status 0 means every check passed. Default (full) mode finishes in about
thirty seconds, and `--quick` finishes in under two seconds, using exact
Python integers, `Fraction`, `flint.arb` (120 decimal digits to 1000 bits), and
the three C11 assets in `assets/` compiled in a temporary directory.

**What is checked.**

1. **Effective circuit-count floor $m > (21/10)\ln K$ (Clause `(a)`).** Checks
   exact integer power bounds for $\log_2 3$, six-term Taylor bounds for
   $e^{97/210}$ and $e^{10/21}$, the finite range $K < 2^{460}$ ($m \le 669$),
   the certified 274-term continued-fraction expansion of $\log_2 3$ crossing
   $2^{460}$ ($\max_{1 \le j \le 273} a_j = 964 \le 8228$), the eleven cutoff
   recurrences $104 \dots 12832 \to 20353$, budget sum $34606 < 35000$, both
   exact rational endpoint inequalities, and independent C11 + full-modulus
   Python verification via `assets/pair_sieve.c` across all $11$ cutoffs
   (`409,346,813` pairs, `25,808` full checks in full mode; first $5$ cutoffs,
   `1,480,866` pairs in `--quick` mode).
2. **Subset concentration, bounded-descent `< 26.4%`, entropy limit, and conductor floor (Clause `(b)`).**
   Verifies exact rational bounded-descent ceilings `259866256/986385125`
   ($K \ge 12{,}276$) and `7242108549/27520434250` ($K \ge 14{,}271$), 256-bit
   `flint.arb` enclosure of the geometric entropy limit $2.573915...$, hostile
   rational and signed cycle controls for `(1)`, `(2)`, and majorization, and
   the full $1 \le k \le 2^{18}$ exact scan certifying $F_1 > (2 n)^{802}$ for
   $p \ge 22{,}619$ (exact greatest exponents $803, 816, 802$) and
   $F_1 > (2 n)^{726}$ for $p \ge 19{,}457$ (exact greatest exponent $726$),
   plus the `L328` tail inequality at $p \ge 2^{18}$.
3. **Nonbase-cancellation stratum maxima and global $q = 5$ scan (Clause `(c)`).**
   Verifies primality of all factors of $2^{27} - 3^{17}$ and $2^{65} - 3^{41}$,
   replays all ten primitive/saturated-`(V2)` witnesses across $(81, 51)$,
   $(108, 68)$, $(135, 85)$, $(130, 82)$, and $(260, 164)$ confirming
   $3^E \rho = \sum f_t X^t Y^{g - 1 - t}$, $d = F_1 \gcd(q, g) / q$, and
   $g < X(p + k + 2)$, runs the exact $(27, 17)$ ray scan for $q \in \{1, 5\}$,
   executes `assets/five_scan.c` across all `22,369,622` odd $a \le 5 \cdot 2^{24}$
   coprime to $15$ (with exact arbitrary-precision discharge of `7, 11, 259`),
   and executes `assets/scan.c` exhaustively over all five composite cells in
   full mode (and over $(130, 82)$ in `--quick` mode).
4. **Unconditional `DEN > 850`, multiplicity exclusions, and homogeneous phase-block integrals (Clause `(d)`).**
   Verifies donor-fill inequalities for $W = 24{,}117{,}248$, unit-packing
   $U(k_0 G) < R(p_0, k_0)$ and unimodular neighbor identities for rows 1–3,
   the $16$-step parity word count sharpening row 3 to $g < 11000$, all five
   ranges of `DEN > 850` including the `L328`-only tail $1157.227... > 850$ at
   $p \ge 301{,}994$, exact rational homogeneous integrals `(1)` for
   $m \in \{1, 2, 3, 4, 6, 8, 12, 16\}$ across five hole sets, finite-$Z$ drift
   bounds, $H_*$ optimality and cyclic cap $< 0.371525 < 0.372092$, and exact
   $r$-edge progression counts `(3)` ($1 \le r \le 15$) on six rational and
   signed controls.

**What the run cannot show.** In `--quick` mode, `pair_sieve.c` runs on cutoffs
`104..786` (5 of 11) and `scan.c` runs on `(130, 82)` only (1 of 5 cells); run
default (full) mode for all 11 cutoffs and all 5 composite stratum cells.
Universal quantifiers over all cycles and the cited dependencies (`L3`, `L328`,
`L13510`, `L13578`, `L13628`, `L13740`, `L13745`, and conditional Hercher
Theorem 23) rest on [the proof page](../_proof.md) and the cited claims.
