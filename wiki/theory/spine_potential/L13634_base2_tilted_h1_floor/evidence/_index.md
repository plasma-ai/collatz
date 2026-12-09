---
name: theory/spine_potential/L13634_base2_tilted_h1_floor/evidence
desc: |
  Exact Python and continuous 256-bit flint.arb verification for L13634:
  direct checks of F_(k,b)(z) >= F^(lb)(z; w) for b <= 4, numerical
  cross-checks of Phi(q_0; w), and adaptive dyadic 256-bit arb certifications
  over all w in [0, 1] at a_0 in {2/5, 173/400, 43250004/10^8, 43250005/10^8, 89/200}.
tags: []
sources: []
created: 2026-12-07T12:19:40Z
updated: 2026-12-09T08:21:24Z
---

# theory/spine_potential/L13634_base2_tilted_h1_floor/evidence

[[theory/spine_potential/L13634_base2_tilted_h1_floor/_index|..]]

[[theory/spine_potential/L13634_base2_tilted_h1_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python \
    wiki/theory/spine_potential/L13634_base2_tilted_h1_floor/evidence/main.py
```

Exit status 0 means every check passed. Both default and `--quick` runs
finish in under three seconds and execute the full continuous 256-bit
`flint.arb` certifications of clause (c).

**What is checked.**

1. **Direct finite-$b$ lower bound checks (clause (a)).** Computes exact
   $A_{k,b}(z)$ for $b \in \{1, 2, 3, 4\}$, $k \in \{1, 2, 3, 4\}$, and
   $z \in \{1/2, 3/4, 1, 3/2\}$ in exact `Fraction` arithmetic and verifies
   both polynomial equivalents $A_{k,b}(z) > (1 + z^2)^{k b}$ and
   $2^{b(k - 1)} A_{k,b}(z) \ge (1 + z)^{2 k b}$ with zero tolerance.
2. **Legendre transform and strict gap checks (clauses (a)–(b)).** Cross-checks
   the closed-form $\Phi(q_0; w)$ at $a_0 = 2/5$ against independent scalar
   minimization over $z > 0$ on ten rational grid points
   $w \in \{0, 0.2, 0.5, 0.8, 0.9, 0.93, 0.95, 0.97, 0.99, 1\}$ hitting all
   three interior regimes ($z_c \le z_1$, $z_1 < z_c < z_2$, and interior
   $z_c \ge z_2$), verifies two-sided straddling-ball enclosure soundness and
   out-of-domain failure in `phi_tilted_arb`, verifies strict interior
   convexity chord inequality $\Phi(q_0; w) < (1 - w/2) H_2(q_0)$ and middle-branch
   strict gap, and certifies $\mathrm{Floor}_2(2/5) \in (0.55542130, 0.55542131)$.
3. **Continuous 256-bit `flint.arb` certifications across all $w \in [0, 1]$ (clause (c)).**
   Executes the adaptive dyadic covers and rational witness evaluations for
   $a_0 = 2/5$, $a_0 = 173/400$, $a_0 = 43250004/10^8$ ($> 1/2$),
   $a_0 = 43250005/10^8$ ($< 1/2$), and $a_0 = 89/200$, certifying every
   enclosure in clause (c).

**What the run cannot show.** The finite-$b$ tests in item 1 illustrate
clause (a) on $b \le 4$; the universal quantifiers over all $b \ge 1$ and
all $L > 1$ are proved analytically in [_proof.md](../_proof.md).
