---
name: theory/models_computation/annular_gluing/L5011_shifted_window_descent_sixteen
title: "Rank descent with horizon coefficient sixteen"
desc: "An open integer rank supplier with a complete conditional Collatz consumer and an exact least-residue formulation."
tags: []
sources: []
id: L5011
statement: "For every positive odd integer m>1, use c=16 in L5007 and put lambda(n)=10 Lambda_16(n), R(n)=n^10 2^lambda(n), and T=1+J_16(Sm). Some integer t with 1<=t<=T satisfies R(S^t m)<R(m). Each rank uses its own complete finite horizon."
status: open
depends_on: [L5007]
created: 2026-10-26T15:00:00Z
updated: 2026-10-26T15:25:39Z
---

# Rank descent with horizon coefficient sixteen

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5011_shifted_window_descent_sixteen/evidence/_index|evidence/]]: Finite checks of the open coefficient-sixteen rank predicate; no universal rank assertion is certified.

***

Write \(P_{16}\) for the statement. The definitions and the implication
\(X_{16}(m)=0\Rightarrow R(Sm)<R(m)\) come from
[[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_index|L5007's exact finite-horizon accounting]].
Every future rank includes its own horizon; the later exits are part of
the question. This assertion is open on positive integers, with no tier.

## Consequence and exact gap

The [[theory/models_computation/annular_gluing/L5008_shifted_window_descent/conditional_bound|general conditional rank-jump argument]]
applies at \(c=16\). For an original odd integer \(m\), set

\[
N=m2^{\lceil\lambda(m)/10\rceil},\qquad
L=1+16(\operatorname{bitlength}(N)+1),\qquad
q=\lfloor(N-1)/2\rfloor.
\]

If \(P_{16}\) holds at every nonterminal integer, then

\[
\tau(m)\le qL,\qquad \sum_{t\ge0}X_{16}(S^tm)\le\frac{153}{10}qL,
\qquad N\le2m^{77/5}.
\]

Strictly decreasing jump ranks bound the distinct integer jump starts
and exclude an infinite sequence of jumps. There is no extra
infinite-climb assumption. Adding the remaining cost tail to the base
potential gives a nonnegative unit-descent potential, proving Collatz.
Neither a converse from Collatz to this supplier nor strict weakening
has been established.

The [[research/models_computation/annular_gluing/finite_horizon/unit_carry/_index|unit-carry sketch]]
states the exact remaining least-positive-residue exclusion. Its word
information bounds are necessary conditions on failures, not integer
exclusion theorems. The failed rate-three assertion L5009 does not refute
this different statement, nor the coefficient-eight assertion L5008.

## Finite checks and controls

[[theory/models_computation/annular_gluing/L5014_finite_rank_cutoff/_index|L5014 proves immediate descent below the core-rank cutoff]].
Full finite windows also pass at the named return, renewal, delay and
growing-chain examples in the evidence. These do not prove a uniform
statement. On each of the four \(3x-1\) and \(5x+1\) control cycles,
a minimum-rank state has no strictly smaller future rank. Positivity
and the finite horizon alone cannot supply the desired inequality.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5011_shifted_window_descent_sixteen/evidence/main.py
```

This runs finite checks only. The open universal assertion has no proof.

## Roadmap

- [ ] Prove or refute the literal integer predicate \(P_{16}\).
- [ ] Supply an arithmetic bound for its coherent source residues, or
  replace it by a valid bound on the entire positive-defect series.
