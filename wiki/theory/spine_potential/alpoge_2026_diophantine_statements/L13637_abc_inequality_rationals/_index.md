---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals
desc: |
  L13637 (provisional statements-only import from Alpöge
  AbcInequalityRationals.lean): effective abc inequality over Z with explicit
  triple-exponential constant tower(3, 12n + 90) at exponent 1 + 1/(n+1).
  Tier 0 conditional premise; proof unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (AbcInequalityRationals.lean), https://alpo.ge/statements_only.tar.gz"
id: L13637
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge AbcInequalityRationals.lean; proof unreleased, treated as proved for conditional research).
  For m in N, let rad(m) be the product of the distinct prime factors of m
  (with rad(0) = rad(1) = 1), and let tower(0, x) = x,
  tower(h+1, x) = 2^(tower(h, x)). Then for every integer n >= 0 and all
  positive integers a, b, c with gcd(a, b) = 1 and a + b = c,
      c <= tower(3, 12n + 90) * rad(a * b * c)^(1 + 1/(n+1)),
  where tower(3, 12n + 90) = 2^(2^(2^(12n + 90))).
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/evidence/_index|evidence/]]: Structural checks for L13637: exact radical and tower computations, classic
high-quality abc triples (including Reyssat's triple), and small Collatz
single-odd-run peak triples (1, 2^g w, 3^d m).

***

## Source specification and fidelity notes

Imported from `AbcInequalityRationals.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/abc_inequality_rationals|the library result page]] for the full transcription and header-only Lean signatures.

**Stage-1 audit verdict:** `CLEAN` (zero formalization quirks; `1 / (n + 1)` verified as real division, and $a, b > 0, \gcd(a, b) = 1, a + b = c$ ensure $c \ge 2$ and $\operatorname{rad}(abc) \ge 2$).

## Collatz scope

- **Targets:** Direct 3-term Collatz identities (`L527`, `L580`, `L526`): applying `L13637` to $(1, 2^g w, 3^d m)$ bounds $3^d m \le K(\varepsilon) (6 \operatorname{rad}(mw))^{1+\varepsilon}$, and applying it to $(3^K, 2^n - 3^K, 2^n)$ gives $\operatorname{rad}(2^n - 3^K) \gg_\varepsilon 2^{n/(1+\varepsilon)}$.
- **Obstacles:** Rhin's effective Baker bound (`L328`) already beats $abc$ on $|2^n - 3^K|$ alone; single-hop $abc$ only bites at checkpoint depth ratio above $1/\log_2 3$; and `tower(3, 90)` at $n = 0$ precludes any finite numerical use.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `AbcInequalityRationals.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13637` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Use `L13637` for conditional 3-term radical bounds where Baker's method does not apply.
