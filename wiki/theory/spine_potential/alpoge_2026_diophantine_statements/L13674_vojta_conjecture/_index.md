---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13674_vojta_conjecture
desc: |
  L13674 (provisional statements-only import from Alpöge VojtaConjecture.lean):
  effective 1-truncated Vojta conjecture with elementary tower-5 / tower-3
  bounds (no Ackermann functions), sharp coefficient 1 on d(F) for bounded
  degree, and all-degree uniformity. Tier 0 conditional premise; proof
  unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (VojtaConjecture.lean), https://alpo.ge/statements_only.tar.gz"
id: L13674
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge VojtaConjecture.lean; proof unreleased, treated as proved for conditional research).
  Define G(b) = tower(5, 10^16 * (b+1)^5) and
  T(b, j) = tower(3, (j+2)^(2^(2 * 10^15 * (b+1)^5))).
  For a smooth proper integral variety V over a number field k, canonical
  divisor K, effective reduced normal-crossings divisor D, big divisor A,
  Weil functions l_K, l_D, l_A, finite place set S subseteq Place(k), and
  P in V(F), let h_K(P), h_D(P), h_A(P) be the normalized absolute heights,
  N_S^(1)(D, P) the normalized 1-truncated counting function off S,
  d(F) = log(|D_F|) / deg(F/Q), and
  weilTerm(S, eps, N) = (8 + eps)*log N + 2*(log 2 + sum_{v in S} v.logNorm).
  Then both vojtaExplicit and vojtaBothDegrees hold:
  (1) vojtaExplicit: there exist g in N and explicit atlas/divisor data
  Delta : Data K D A g; for every Delta, every e gives a proper closed
  exceptional set Delta.exceptional(e), every eps > 0 and l_K, l_D, l_A admit
  a modulus N >= 1, and for every S, F/k, and P in V(F) outside
  Delta.exceptional(max(G(g), B)):
    - Bounded degree (deg(F/k) <= r, B = T(g + r*deg(k/Q), floor(1/eps))):
        h_K(P) + h_D(P) <= N_S^(1)(D, P) + eps*h_A(P) + d(F) + B + weilTerm(S, eps, N).
    - All degrees (B = T(g, floor(1/eps)), independent of F):
        h_K(P) + h_D(P) <= N_S^(1)(D, P) + eps*h_A(P)
                           + 2^B * (B + weilTerm(S, eps, N)) * (log(2*deg(F/Q)))^B * (1 + d(F)).
  (2) vojtaBothDegrees: qualitative form of both the bounded-degree (sharp
  coefficient 1 on d(F)) and all-degree inequalities.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13674_vojta_conjecture

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13674_vojta_conjecture/evidence/_index|evidence/]]: Structural checks for L13674: exact P^1 Weil-function sign check (h_K + h_D
= h(P) for D = [0]+[1]+[inf]), P^(n-1) hyperplane-complement canonical sum
deg(K + D) = 1, and weilTerm / tower parameter checks.

***

## Source specification and fidelity notes

Imported from `VojtaConjecture.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/vojta_conjecture|the library result page]] for the full transcription and header-only Lean signatures.

**Stage-1 audit verdict:** `CLEAN` (zero formalization quirks; infinite places outside $S$, Weil-function signs on $\mathbb{P}^1$, finite support of `∑ᶠ`, reduced normal crossings, and $\dim V = 0$ all verified clean).

## Collatz scope

- **#1 Shard-2 lever:** Elementary `tower 3` / `tower 5` bounds (no Ackermann functions), sharp coefficient `1` on $N_S^{(1)}(D, P)$ and $d(F)$, plus all-degree uniformity. Applying `vojtaExplicit` to $\mathbb{P}^{n-1}_\mathbb{Q}$ with $D = \sum_{i=0}^{n-1}\{X_i = 0\} + \{\sum X_i = 0\}$ ($K + D = H$, reduced normal crossings) yields elementary-tower bounds on fixed-dimension $S$-unit equations (`L580`, fixed-$r$ `L13499`, fixed-dim `L13503`/`L13512`).
- **Structural caveat and obstacle:** `Δ.exceptional` is a bounded-degree hypersurface (not a finite union of linear subspaces, so linear-subspace applications should pair with `L13653` or descend via `L13647`), and height-5 tower growth in ambient dimension $g \ge \dim V$ blocks unbounded-length Collatz targets.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13674_vojta_conjecture/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `VojtaConjecture.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13674` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Use `vojtaExplicit` for fixed-dimension elementary-tower $S$-integral bounds or high-degree Kummer/cyclotomic reductions via the all-degree clause.
