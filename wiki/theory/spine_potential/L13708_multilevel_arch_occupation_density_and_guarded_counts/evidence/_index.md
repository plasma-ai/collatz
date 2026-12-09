---
name: theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/evidence
desc: |
  Exact rational and 110-dps mpmath.iv verification suite for L13708 checking
  Group-1/2 marginal retention and budget inequalities, signed/translated
  parity lift for d in {-1, 1, 5}, L13632-backed B^(-0.0781) tilted-head
  margin and Nashida ratio (> 22,275x), exact 14-state guarded clock
  recurrence (< 15.513 < 16, s = 0 bound <= 13.225748), two-window stopping
  inequalities (K = 42, 224), 697/2304 chord bound, and single-peak
  obstruction.
tags: []
sources: []
created: 2026-12-08T15:05:00Z
updated: 2026-12-08T21:40:00Z
---

# theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/evidence

[[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_index|..]]

[[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/evidence/main.py|main.py]]: Verification driver for L13708.

***

The verification driver [main.py](main.py) uses exact `int`/`Fraction`
arithmetic and 110-dps `mpmath.iv` interval arithmetic to verify:

1. **Clause (a):** Exact verification of the signed/translated parity lift
   $T_d(d u) = d T_1(u)$ across all $d \in \{-1, 1, 5\}$, $1 \le n \le 8$, and
   translated blocks (`3,060` exact identities + bijections); Group-1/2
   conditional probability range & budget bounds (`b1_lo, b2_lo, b3_lo`); and
   `L13632`-backed `B^(-0.0781)` tilted-head margin
   $c = 2^{-18} < (1 - \alpha \cdot 15773/25000)/2$,
   $\nu = 5761472256199/6250000000000 < 9219/10000$, and Nashida ratio
   $0.0781 / (3.5061397668 \times 10^{-6}) > 22{,}275$.
2. **Clause (b):** Exact integer entropy certificate
   $(29^{29} 21^{21})^{500} 2^{24550} > 50^{25000}$ ($1 - H_2(0.58) > 0.018$),
   exact rational $(X, z)$ light-drop-monotone clock recurrence AND exact
   upward-rounded integer recurrence
   $X_0 = 10^9$, $X_{j+1} = \max(0, \lceil (522494 X_j - 18000 \cdot 10^9)/587000 \rceil)$
   (verifying $n = 14$, sum $= 5451578319$, exact sum $< 5451578319/10^9$,
   $c_{\mathrm{long}} = 1.756 \cdot 0.631$, $s = 1 \implies 15.512504$,
   $s = 0 \implies 13.2257470858\dots < 13.225748$, both $< 15.513 < 16$).
3. **Clause (c):** Exact rational two-window negative-variation minimum
   location $m/q < C_0/M_0$, lower bound $> 1/K$, and total duration $< 4$ for
   both `(K = 42, T = 0.9159799)` (Schedule I + II) and `(K = 224, T = 0.9099999)`
   (Schedule II twice).
4. **Clause (d):** Exact chord identity $1/4 + (11/24)^2/4 = 697/2304$,
   $b_0 = \frac{24}{13}(0.491970) < 0.908253$, pullback $< 0.955$ at
   $m = 1/175$, and explicit verification of the single-peak obstruction
   $\sum |\Delta_j| \ge (u - w)/4$ on $B(t) = \min(t, L - t)/4$.

## What the run cannot show

The asymptotic Subspace-Theorem separation steps in `L13533`, the `L13632`
dual-spectral certificate, and `L13707(a)`'s density equivalence are verified
in their own cards; Clauses (b) and (c) are proved as conditional transfers
whose algebraic clock and two-window inequalities are checked directly here.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/evidence/main.py
```
