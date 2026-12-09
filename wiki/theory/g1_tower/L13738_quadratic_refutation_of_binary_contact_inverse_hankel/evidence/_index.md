---
name: theory/g1_tower/L13738_quadratic_refutation_of_binary_contact_inverse_hankel/evidence
desc: |
  Zero-assert exact integer, Fraction, flint.fmpz_mat, and 256-bit flint.arb
  verification for L13738 covering det(A) and closed-form A^(-1) e_(h-1) for
  odd m = 3..40 and even m = 4..12, plus full 920-step exact big-integer
  replay of the 20-anchor (floor log_2 x_0 = 1001) Collatz prefix.
tags: []
sources: []
created: 2026-12-09T02:30:00Z
updated: 2026-12-09T02:30:00Z
---

# theory/g1_tower/L13738_quadratic_refutation_of_binary_contact_inverse_hankel/evidence

[[theory/g1_tower/L13738_quadratic_refutation_of_binary_contact_inverse_hankel/_index|..]]

[[theory/g1_tower/L13738_quadratic_refutation_of_binary_contact_inverse_hankel/evidence/main.py|main.py]]: Verification driver for L13738.

***

The verification driver [main.py](main.py) runs exact integer, `Fraction`,
`flint.fmpz_mat`, and 256-bit `flint.arb` checks to verify:

1. **Clause (a1) — Odd staircase $w_m = 1^{m-3}\, 0\, 1^m\, 0^{m+1}\, 1^{m+1}$:**
   computes exact $\det(A) = (-1)^{m+1} 2^{m^2 - 1}$ via `flint.fmpz_mat` for
   $m = 3, \dots, 14$, checks exact matrix-vector identity $A x = \mathbf{e}_{2m}$
   and $S_{2m+1} > 3 \cdot 2^{m^2 - m}$ for $m = 3, \dots, 40$ ($h = 7, \dots, 81$;
   $m = 3, \dots, 20$ in `--quick`), and verifies asymptotic convergence of
   $\log_2 S_h - (\frac{1}{4} h^2 - h + \frac{3}{4} + \log_2 3)$ to $0$.
2. **Clause (a2) — Even companion $w_m^{\mathrm{even}} = 1^{m-4}\, 0\, 1^m\, 0^{m+1}\, 1^m$:**
   computes exact $\det(A) = (-1)^{m+1} 2^{m^2}$ via `flint.fmpz_mat` and
   checks exact `Fraction` identity $A x = \mathbf{e}_{2m-1}$ and
   $S_{2m} > 3 \cdot 2^{m^2 - 2m - 1}$ for $m = 4, \dots, 12$ ($m = 4, \dots, 9$
   in `--quick`).
3. **Clause (b1) — Decoupling constants:** verifies in 256-bit `flint.arb`
   that $\alpha - 1 < 192/287$ (margin $> 0.0840$) and
   $C_{\mathrm{rig}}(2/5) = 49.8235426128...$.
4. **Clause (b2) — Exact `20`-anchor (`920`-step, $\lfloor \log_2 x_0 \rfloor = 1001$, `1002`-bit) Collatz prefix:**
   constructs $x_0$ live via `L13725(a)` $2$-adic lifting ($d_r = 20 + r$,
   $g_r = \lfloor d_r / 2 \rfloor$, $A = 900$, $t = 2^{80}$), replays all `920`
   exact shortcut Collatz steps, extends the orbit through its first visit to
   $1$ (step $6398$), and verifies on the anchor horizon
   $K = k_{\mathrm{peak}} = 880$ (with present-domination read against that
   full future) all `21` $\Phi$-anchors, all `19`
   hops of `AW(i)`–`(ii)`, `DL-0`–`DL-5`, strict `UC-0`, `UC-2` (minimum
   integer slack $+3{,}648$), `UC-4`, every interior `+7` read $= 1$ on all
   `21` runs, cash-step `+7` read $= 2$ on the `20` runs with prescribed
   following gaps (and $v_2(x_{919} + 7) = 3$ on the last run), and
   `L13725(c)` ratios ($0.0931$ at $k = 1$,
   $0.9191$ full window).

## What the run cannot show

Finite verifications of $w_m$ ($m \le 40$) and the $20$-anchor integer prefix
confirm the closed-form identities and live Collatz realization; the all-$m$
and asymptotic stream statements are proved algebraically on
[the proof page](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13738_quadratic_refutation_of_binary_contact_inverse_hankel/evidence/main.py
```
