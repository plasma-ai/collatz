# Lot 3: independent M2 margin-bound attack harness

This harness grades clause (M2) of `all_odd_archimedean_budget`, frozen at
`2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50`.  It imports and executes no
author module.

## Exact rerun

From the worktree root:

```sh
python3 -m venv .fractal/main.collatz.g2p.verify_g2p_pool6/tmp/venv
PYTHON=.fractal/main.collatz.g2p.verify_g2p_pool6/tmp/venv/bin/python \
  bash .fractal/main.collatz.g2p.verify_g2p_pool6/harness/lot3_m2_margin_bound/run_all.sh
```

The exhaustive command-line bounds are `n <= 14`, `D_0 <= 24`, and
`0 <= m_0 <= 8`.  There are no third-party dependencies.  Every
load-bearing comparison uses arbitrary-precision integers or `Fraction`.
Decimal text is rendered only from certified rational endpoints and is
non-load-bearing.

## Structurally disjoint reproduction

The author's gate follows one pinned onset's all-odd tree and evaluates its
floor using hard-coded decimal rational endpoints.  This harness instead:

1. certifies two continued-fraction bounds for `log_2 3` by the exact integer
   comparisons `3^q` versus `2^p`;
2. enumerates the complete abstract depth-word space `{1,2}^{n+1}` for every
   stated command-line bound and a grid of exact integer anchors;
3. checks endpoint supercriticality as `3^D > 2^H`; and
4. checks the displayed density inequality in the exactly equivalent integer
   form `3^S > 2^(S+n-m_0-2)`.

The search deliberately ignores all-odd admissibility, so it attacks a strict
superset of the words to which M2 is applied.  A separate true-recurrence leg
recomputes an actual all-odd supercritical segment and checks the shifted
`H` bookkeeping on every prefix.

## Discriminating inputs

- `constant-minus-one` changes `(m_0+2)` to `(m_0+1)`.  The actual all-odd
  supercritical segment anchored at
  `(D,H,C,d,b)=(14,22,4483901,2,4691627)` and followed by depths
  `(1,1,1,1)` has `m_0=0`, `n=4`, `S=5`; its endpoint is
  `3^19 > 2^30`, but the mutation demands the false inequality
  `3^5 > 2^8`.
- `drop-endpoint-shift` replaces
  `H_end=H_0+n+S-d_start+d_end` by `H_0+n+S`.  The same segment has
  `d_start=2`, `d_end=1`, so the mutated expression is 31 while the true
  recurrence gives 30.

`run_all.sh` first requires the unmutated run to pass, then requires both
mutations to exit nonzero.
