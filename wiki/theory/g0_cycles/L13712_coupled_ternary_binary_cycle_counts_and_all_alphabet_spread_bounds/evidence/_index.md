---
name: theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/evidence
desc: |
  Exact integer, Fraction, and 150-dps mpmath.iv verification suite for L13712:
  exponent conversions, Kac return-tile identity, dyadic and ternary paired
  recurrences, all four Clause (f) obstructions, live depth-4 and depth-6 exact
  integer Collatz-Wielandt spectral certificates (Clauses (d1) and (e)), plus
  full replay mode (--all-heavy) covering all depth-8, Q = 3^9, and D = 14..17
  certificates in Clauses (a)-(d).
tags: []
sources: []
created: 2026-12-08T14:54:12Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/evidence

[[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_index|..]]

[[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/evidence/main.py|main.py]]: Exact-integer and flint.arb verification driver for L13712.

***

Run from the repository root:

```sh
uv run --no-sync python \
    wiki/theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/evidence/main.py --quick
```

Exit status 0 means every check passed. `--quick` finishes in under 2 seconds,
default mode live-verifies all depth-4 and depth-6 spectral certificates in
under 30 seconds, and `--all-heavy` additionally replays the depth-8 binary and
raw CRT spectral rows, the $Q = 3^9$ spread-256 return-tile operator bounds,
and the $D = 14\dots 17$ paired forward shortcut certificates in Clauses
(a)–(d).

**What is checked.**

1. **Clauses (a), (c), (d) exact rational and 150-dps exponent conversions.**
   Verifies $\mu \cdot 0.781801 - 1 = 2.9999324434851 < 3$,
   $\mu \cdot 0.586321 - 1 = 1.9997971225371 < 2$,
   $(31/6) \cdot 0.774047 - 1 < 3$, $(31/6) \cdot 0.580044 - 1 < 2$,
   $s A = 189524771751495/10^{14} < 19/10$,
   $s A / (1 + s A + s) = 37904954350299/67113444350299 = 0.564789286516...$,
   $s \cdot 25/6 = 920849/480000$, raw CRT charges ($J < 0$,
   $P/L = 0.4984465042714\dots < 0.498447$, failure branch
   $0.49751693\dots < 0.49752$), and
   $s + (s + \log_2(29/25))/36 = 0.479161980704\dots < 0.479162 < 12/25$.
2. **Clause (b) Kac return-tile identity and spread-256 wall crossing.**
   Verifies the five return-tile intervals of $z \mapsto \operatorname{fold}_2(3 z)$
   on $[6/5, 303/250)$ of lengths `(53, 147, 147, 147, 94)`, confirms Kac's
   identity $\sum_j n_j \log_2(b_j/a_j) = 1$ to $10^{-100}$, and checks the
   return-tile exponent at $h = 21/8$ is `< 0.446498 < 0.446889479201...`.
3. **Dyadic and ternary paired two-path recurrences (Clauses (a) and (b)).**
   Tests both the forward dyadic paired recurrence and the backward ternary
   paired recurrence $3 X_{\mathrm{next}} = 2^s X + 2^{-t} - 2^{-u}$ across
   actual valuation steps of exact rational periodic orbits (`1/1`, `23/5`,
   `319/13`, `5/-1`).
4. **Clause (f) all four zero-import structural obstructions.** Certifies the
   multi-list Young floors for $m = 2, 3, 4, 5$ (both binary and raw CRT),
   exact $\mathbb{Z}/3 \to \mathbb{Z}/9$ counterexample $f = (4, 1, 1)$,
   $g = (0, 3, 3)$ violating scalar $h = 3/2$ continuation, exact
   depth-independent binary two-tilt excess
   $(v H(a) + (1 - v) H(b) / 2)/L - s_0 = 1.31406457456795\dots \times 10^{-8} \in (131, 132) \times 10^{-10}$
   at $s_0 = 901191/2000000$, and the cap-3 homogeneous floor
   $d_3/(2 - d_3) = 0.783005081433\dots > 4/\mu = 0.781814204160733\dots$.
5. **Exact integer Collatz–Wielandt spectral certificates.** Always live-checks
   all four depth-4 `(d1)` failure-branch certificates; in default mode also
   live-checks both depth-6 `(d1)` high-tilt certificates and all eight depth-6
   Clause (e) certificates (caps 3, 4, 5, and infinite alphabet) together with
   their pressure and bad-piece freezing inequalities; under `--all-heavy`
   additionally replays all depth-8 binary/raw CRT rows, $Q = 3^9$ spread-256
   return-tile operator bounds, and $D = 14\dots 17$ forward paired shortcut
   certificates.

**What the run cannot show.** Unless `--all-heavy` is passed, the default run
does not re-execute the heavy depth-8 binary/raw spectral rows, the $Q = 3^9$
return-tile operator bounds, or the $D = 14\dots 17$ paired transfer matrices
(all archived in `main.py` and replayed under `--all-heavy`).
