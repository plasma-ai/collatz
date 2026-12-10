---
name: theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/evidence
desc: |
  Zero-assert 256-bit flint.arb and exact int/Fraction verification for L13769
  certifying ballot constants, stopped-martingale identities, W_m DP through
  m=1500, V_m=W_m at m=16,24,32,48, doubling-jump non-convergence, Table 1
  census, AP/dyadic shells, contracting caps, ternary digit basis and 19-modulus
  replays (even final step and boxed heights), even-modulus annular padding,
  mirror controls, and quinary transport clocks.
tags: []
sources: []
created: 2026-12-10T07:16:00Z
updated: 2026-12-10T07:16:00Z
---

# theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/evidence

[[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_index|..]]

[[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/evidence/main.py|main.py]]: Zero-assert 256-bit `flint.arb` and exact `int`/`Fraction` verification driver for L13769 Clauses (a)–(b).

***

The verification driver [main.py](main.py) uses 80-digit (> 260-bit) `flint.arb`
ball arithmetic and exact Python `int`/`Fraction` arithmetic (zero bare
`assert`s, zero uncertified floats) to check:

1. **Ballot constants & stopped martingale (Clause (a1)–(a2)):** certified
   `flint.arb` enclosures for $\alpha = H_2(\log_3 2) = 0.9499555271883306348...$,
   $p = \log_3 2$, $r = (1 - p)/p$, $1/(6\ln 3) < 0.152$, one-sided stopping
   constant $C_1 = 1 + 2/\sigma^2 = 9.5889475841...$, exact `Fraction`
   stopped-martingale identities $\mathbb{E}[Y_\tau + 1] = x + 1$ and
   $\mathbb{E}[f(Y_\tau)] = f(x) - \sigma^2 \mathbb{E}[\tau]$, Robbins/Gibbs
   binomial mode constant $C_{\mathrm{mode}} = 0.8329046169...$, universal
   constants $c_W^{\mathrm{lo}} = 0.37895$ ($0.46439$ for $m \ge 501$),
   $C_W^{\mathrm{up}} = 5448.31$, and $C_V^{\mathrm{up}} = 18627.87$; exact
   integer DP for $W_m$ through $m = 1500$ ($m = 300$ in `--quick`), exact
   proof of $V_m = W_m$ at $m \in \{16, 24, 32, 48\}$, and doubling-jump
   non-convergence ($W_{m + 1} = 2 W_m$ forcing jumps $> 2^{\eta^*} = 1.0352968376...$).
2. **Table 1 census, constructive AP/dyadic shells, contracting caps, and
   mirrors (Clause (a3)):** exact shell census $(V_m, Q_m, R_m)$ through
   $m = 20$ ($m = 16$ in `--quick`), constructive Raney + CRT live integers in
   5 test APs and their prescribed dyadic shells, exact caps on 7 contracting
   APs (zero live starts above cap), cumulative counts $A_{q, N}(2^{18})$
   ($2^{16}$ in `--quick`), and mirror relaxed-ballot shells on $d \in \{1, -1, 5\}$.
3. **Quantitative all-moduli ternary transport & annular padding (Clause (b1)–(b2)):**
   exact 216-triple verification of the base-$3$ digit basis
   $\mathcal{D} = \{1, 2, 4, 8, 16, 32\}$ on $[12, 94]$, exhaustive modular
   pair and $3$-adic lift transitions on $B \in \{5, 7, 11, 13, 25, 35, 77\}$,
   forward replay of all residues across 19 moduli (including $90, 108, 308$)
   confirming $n \equiv A \pmod B$, $j \le T_*$, every intermediate state
   $\le 2^{T_*} x$, and even final step (`prev == 2 * x`), independent small-target
   BFS controls, $3x + 5$ mod-$5$ invariance obstruction and mirror cycles,
   odd-modulus and even-modulus ($a \ge 1, w \ge 1$,
   $B \in \{6, 10, 12, 14, 18, 20, 24, 28, 30\}$) annular padding, and 18
   prescribed physical half-bands.
4. **All-moduli quinary transport (Clause (b3)):** independent forward replay
   across 12 moduli (including $3 \mid B$, $5 \mid B$, and mixed factors
   $B \in \{1, 5, 7, 9, 11, 13, 15, 25, 30, 35, 77, 100\}$) verifying
   $n \equiv A \pmod B$, exact claimed clock bound
   $j \le I + 4 \cdot 5^{s - 1} - 1 + (s + m - 1)(5 L + 3) + (m - 1) + a$,
   every intermediate state $\le 2^{T_*^{(5)}} x$, and even final step
   (`prev == 2 * x`).

## What the run cannot show

The driver certifies all finite constants, martingale DP identities, digit
bases, finite-modulus replays, and shell censuses; the all-$m$ asymptotic
ballot inequalities, non-convergence density, and all-moduli/all-$x$ transport
theorems are proved on [the proof page](../_proof.md).

## Commands and runtime

Run from the repository root (default full mode takes under five seconds;
`--quick` takes under one second):

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/evidence/main.py
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/evidence/main.py --quick
```
