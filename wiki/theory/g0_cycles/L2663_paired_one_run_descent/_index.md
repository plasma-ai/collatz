---
name: theory/g0_cycles/L2663_paired_one_run_descent
desc: "Paired one-runs have a supported rational smoothing with strict maximum contraction and exactly one possible missing fifth."
tags: []
sources: []
id: L2663
statement: |
  Let b>0 be odd and let 3*x_i+b=2^e_i*x_(i+1) be a positive odd integer
  cycle of primitive period K, with cyclic exponent blocks 11 2^t, t>=2.
  Put A=sum e_i, D=2^A-3^K>0, E=D/gcd(D,b), S_i=sum_(k<i)e_k,
  c_i=3^(K-1-i)*2^S_i, and let J be the first 1-position of each block.
  Raise S_i by one at i=j+1,j+2,j+3 for every j in J. The resulting
  positive word v replaces each block by 21 21 2^(t-2), has the same
  primitive period K, and its unique rational 3x+b cycle y is positive.
  In the full cyclic algebra with Y^K=2^A, its forcing and cofactor are
  Gamma times the source forcing and actual cofactor, where
  Gamma=4*(Y^2+8)/(Y^2*(Y+2)); no source mode is inverted or discarded.
  With M=max_i x_i, max_i y_i <= b+(17/20)*(M-b)<M.
  Writing R_J=sum_(j in J)c_j, source integrality forces E|5*R_J, and
  every y_i is an odd integer exactly when E|R_J, equivalently when
  x_j=b modulo 5 at one (hence every) j in J. At such a j,
  y_j=b+(68/45)*(x_j-b). In particular the target is integral if 5 does
  not divide E. When integral it has strictly smaller original rank
  (primitive odd period, maximum).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:29:46Z
---

# theory/g0_cycles/L2663_paired_one_run_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2663_paired_one_run_descent/_proof|_proof]]: A full cyclic multiplier, an actual-state fifth and a centered maximum bound prove the conditional paired-run descent.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
verification or Lean warrant is claimed. The argument is in
[_proof.md](_proof.md).

**Conventions.** Indices are cyclic. A cyclic block may be chosen as the
initial block when defining S. The cyclic operator is
(YH)_i=H_(i+1), with H_K=2^A H_0. The forcing vector is W_i=2^S_i
and the actual source cofactor is C_i=W_i*x_i, so (Y-3)C=bW.
The target forcing is V_i=2^(S_i+p_i), with the indicated mask p.
The multiplier assertion is an identity of full vectors in this algebra,
including singular source support and every count gcd.

**Scope.** The hypothesis restricts the source shape. It does not say
that every ordinary cycle has paired one-runs, or that the missing
state residue is always zero. A least nontrivial ordinary cycle cannot
belong to the covered integral class. An arbitrary cycle in that class
would merely descend to another cycle.

The [[research/g0_cycles/trace_integrality/cofactor_slices/paired_runs|paired-run construction and its repair tests]]
retain a full-square obstruction and the remaining ordinary-source gap.
The [[research/g0_cycles/trace_integrality/cofactor_slices/evidence/_index|evidence contract]]
separates the written theorem from its seven fixed algebraic fixtures.
Run the complete author replay with:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/cofactor_slices/evidence/main.py
```

## Roadmap

The conditional theorem is complete at author standing. Source-shape
coverage and the missing fifth for an arbitrary ordinary source remain
open in the linked research. The
[[theory/g0_cycles/L2669_balanced_zero_binomial/_index|balanced-window construction]]
removes the fifth for tails two through four, and the
[[theory/g0_cycles/L2671_two_tail_fifth_absorption/_index|two-tail composition]]
gives a separate explicit contraction. Their restricted source shapes
do not supply arbitrary ordinary coverage.
