---
name: theory/g2_divergence/L13746_finite_signed_recurrence_dubickas_and_two_word_exclusion/evidence
desc: |
  Zero-assert exact int, Fraction, and 256-bit flint.arb verification suite for
  L13746 covering Hankel divisibility and rank controls, the N = 65,536 window
  and B_D enclosure, all 2,588 admissible length-20 sign strings, exact macro
  word tolls for M <= 8, evasion exponents, and centered 3/2 endpoint-flip
  controls.
tags: []
sources: []
created: 2026-12-10T00:53:44Z
updated: 2026-12-10T00:53:44Z
---

# theory/g2_divergence/L13746_finite_signed_recurrence_dubickas_and_two_word_exclusion/evidence

[[theory/g2_divergence/L13746_finite_signed_recurrence_dubickas_and_two_word_exclusion/_index|..]]

[[theory/g2_divergence/L13746_finite_signed_recurrence_dubickas_and_two_word_exclusion/evidence/main.py|main.py]]: Exact int, Fraction, and flint.arb verification driver for L13746.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g2_divergence/L13746_finite_signed_recurrence_dubickas_and_two_word_exclusion/evidence/main.py
```

Exit status 0 means every check passed. Both default (full) and `--quick` modes
finish in under two seconds using exact Python `int`/`Fraction` arithmetic and
256-bit `flint.arb` ball arithmetic (zero bare `assert`s, zero uncertified
float comparisons).

**What is checked.**

1. **Clause `(a)` — Hankel divisibility, delayed-rank, and zero-amplitude controls.**
   Constructs exact modular recurrences $Q H_{j + 1} = L H_j + C b_j$ for
   $(Q, L) \in \{(8, 9), (64, 81)\}$ and $C \in \{-15, 1, 7\}$ and checks exact
   divisibility $|C|^{d - 1} \mid A_d$ for $1 \le d \le 5$; checks the
   delayed-discrepancy rank jump ($A_2 = \dots = A_5 = 0$, $A_6 \ne 0$);
   verifies the necessity of $Z \ge 1$ ($Q = 8^5, L = 9^5, C = Q - L$); and
   verifies $9^8 > 2 \cdot 8^8$, $9^4 < 2 \cdot 8^4$, and $9^5 < 2 \cdot 8^5$.
2. **Clause `(b)` — Window arithmetic, $B_D$ enclosure, witnesses, and forbidden-pattern parity.**
   Verifies the exact $N = 65{,}536$ window parameters
   $(M, k, B, U, T(B)) = (32, 5, 141820, 36338688, 283776)$ and all slack
   inequalities ($2 T M \le 128(B + 3 M) \le U - 10 M - B$, $T \le 2^{2M}$,
   $N \ge 4 M$); verifies $7^{1000} < 2^{223} 6^{1000}$; encloses
   $B_D = (9 - P(8/9))/144 \in (0.06246925, 0.06246926)$ by both exact rational
   tail bounds and 256-bit `flint.arb`; verifies explicit exceedance witnesses
   at $\theta = (8/9)^N / 3$ and $\theta = 1$; and exhaustively enumerates all
   $2{,}588$ admissible length-$20$ sign strings avoiding
   $\{+---, +--+--, +--+-+-\}$ and their complements, confirming unique
   equal-pair starting parity after the initial run and before the final $8$
   letters.
3. **Clause `(c)` — Macro word tolls, `L9971` evasion exponent, and centered $3/2$ bound.**
   Exhaustively checks $0 \le c_u \le L - Q < 2^{4M}$ and
   $c_u \equiv u_0 \pmod 2$ over all binary words of length $1 \le M \le 8$
   ($1 \le M \le 6$ in `--quick`); checks $(9/8)^{20} > 8$; and verifies the
   centered $3/2$ radius-$1/5$ endpoint-flip examples ($4/5 \mapsto 6/5$ and
   $6/5 \mapsto 9/5$) alongside the Clause `(c3)` bound.

**What the run cannot show.** Universal statements over all real $\theta > 0$,
all $M, s$, all orbits, and almost-sure Borel–Cantelli statements rest on
[the proof page](../_proof.md).
