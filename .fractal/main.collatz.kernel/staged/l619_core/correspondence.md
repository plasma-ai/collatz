# L619 stage-1 statement correspondence (Tier-0 candidate)

Ground truth is the live L619 row in
`math/g0_cycles/L619_corner_prefix_budget_exclusion/_index.md`.  This note
maps that row to the seven plain modules under
`candidate/Collatz/G0Cycles/L619_CornerPrefixBudgetExclusion/`. This stage-1
candidate contains neither a `Collatz.L619` namespace, `statement`, `claim`,
`Fidelity`, pin, nor tier assertion.

## Vocabulary and representation

- The map is Core's natural-number shortcut map `collatzT`, whose odd branch
  is `(3*n+1)/2`; no charter-map, Syracuse-map, or twin-map substitution is
  present.
- `cornerK`, `cornerA`, `cornerT0`, `cornerXstar`, and `cornerD` are the exact
  row literals (`Constants.lean:14-36`).  `cornerD_eq_sub` proves the filed
  width equality.
- To avoid reducing an astronomical natural subtraction, `cornerDelta` is
  stored as the rational difference.  This does not change the statement:
  `corner_three_pow_lt_two_pow` proves the natural comparison and
  `cornerDelta_eq_natCast` proves that the rational value is exactly the cast
  of the filed natural `2^A-3^K` (`CornerFloorCertificate.lean:155-171`).
  The two `cornerNatDelta_mod_*` theorems likewise state the residues on the
  finite-ring image of that very natural subtraction.
- `cornerThreshold` is the row's `3^K/Delta`, renamed to avoid overloading the
  map symbol `T`.

## Row-to-declaration map

| Filed sentence or mechanism | Candidate declarations | Correspondence |
|---|---|---|
| `Delta>0`; CERT-HI; CERT-LO | `corner_three_pow_lt_two_pow`, `cornerDelta_pos`, `corner_cert_hi`, `corner_cert_lo` | Exact natural power inequalities; neither huge power is materialized as a numeral. |
| `t0=floor(T)` and strictness | `cornerT0_lt_threshold`, `threshold_lt_cornerT0_add_one`, `cornerT0_le_threshold` | The plan-requested rational rendering is the strict sandwich `t0<T<t0+1`. |
| `Delta == 2 mod 3`, `Delta == 7 mod 8` | `cornerNatDelta_mod_three`, `cornerNatDelta_mod_eight` | Computation-safe `ZMod` form of the filed natural delta. |
| Filed sum `B_k` | `prefixBudget` | The summand is exactly `2^i/3^(oddSteps x i)` iff `parityVec x i=0`. |
| Integer update `(f,b)` | `prefixState` | Odd: `(f+1,3*b)`; even at explicit time `k`: `(f,b+2^k)`. |
| `B_k=b/3^f`, `f=f_k` | `prefixState_budget_spec` | Connects both components of the recursive integer state to `oddSteps` and the filed sum, in the theorem surface. |
| Shared-prefix transfer | `SamePrefix`, `prefixState_eq_of_samePrefix`, `oddSteps_eq_of_samePrefix`, `prefixBudget_eq_of_samePrefix` | Quantifies both starts and every time `<k`; the whole `(f,b)` state and budget transfer. |
| Odd sign-site `x_(i+1)+1=3(x_i+1)/2` | `two_mul_collatzT_add_one_of_odd`, `normalizedY_succ_of_odd` | This is the unique load-bearing `+1` site.  No twin analogue is stated. |
| Even increment `2^i/3^f_i` | `normalizedY_succ_of_even` | Exact rational increment. |
| `Y_k=x+1+B_k` | `normalizedY_telescope` | Induction over shortcut time with the filed budget. |
| Closure `B_A=(x+1)Delta/3^K` | `closure_budget_identity` | Hypotheses are exactly `T^[A] x=x` and `oddSteps x A=K`; no minimality. |
| Local `EO -> OE` swap | `tailExitState_swap`, `tailBudget_swap_exact`, `tailBudget_swap_lt_under_prefix` | Same exit time/count and later suffix; the moved even contribution is multiplied by `2/3`, equivalently the old order exceeds it by one third of its contribution. |
| Termination of swaps | `tailInversions`, `tailInversions_swap` | Each adjacent swap lowers a natural inversion count by exactly one. |
| Sorted tail minimizes | `minimumWeight_le_tailWeight`, `tailBudget_sortedTail_le` | Independent structural induction audits the global conclusion of repeated swaps. |
| `R_min=(2^A-2^(k+K-f))/3^K` | `corner_sorted_tail_formula`, `corner_tail_minimum` | Every natural subtraction has explicit `f<=K` and `k+(K-f)<=A` side conditions. |
| Actual orbit completion has the required counts | `orbitTail`, `prefixBudget_add_eq_tailBudget`, `corner_orbitTail_counts` | Bridges the abstract Boolean tail back to the filed orbit sum and `(A,K)` closure. |
| First envelope inequality | `prefixBudget_le_corner_envelope` | Exactly `B_k <= x/T-1+2^(k-f)*(2/3)^K`, with `f=oddSteps x k`. |
| Safe decay for `k<=122` | `corner_decay_lt_inv_t0` | Uses `K>=592`, `592=3*197+1`, `(2/3)^3<1/2`, and the exact `t0<2^74` certificate; no floating point. |
| `x/T-1<D/t0` | `corner_value_term_lt_D_div_t0` | Uses only strict `t0<T` and `x<=Xstar`. |
| `B_k<(D+1)/t0` | `prefixBudget_lt_corner_cap` | The row's lower bound `2<=k`, oddness, lower window bound, and minimality are not needed, so omitting them strengthens rather than weakens this subtheorem. |
| Integer predicate | `prefixState_integer_cap` | Exact strict natural inequality `b*t0 < (D+1)*3^f`. |
| Whole shared-prefix class exclusion | `strict_prefix_predicate_excludes_corner_closure` | A strict `>` predicate on one representative contradicts the `<` cap for any sharing member that closes at `(A,K)`.  Minimality is absent, so the result excludes cycle elements, as filed. |

## Sign-site audit

The `+1` appears at `BudgetIdentity.lean:32-37` as

```text
2 * (collatzT n + 1) = 3 * (n + 1)
```

on an odd natural shortcut step.  `normalizedY_succ_of_odd` consumes that
identity directly.  The even branch consumes its distinct identity
`2*(collatzT n+1)=n+2`, producing the positive carry.  Every later envelope
and class theorem depends on `normalizedY_telescope` through
`closure_budget_identity`, so the dependency path is sign-aware.

## Verification and reproducibility

- Exact-rational route demo: `l619_cert_route_demo.py`; output:
  `l619_cert_route_demo.log`; custody hash:
  `l619_cert_route_demo.sha256`.  Re-run:

  ```sh
  python3 .fractal/main.collatz.kernel/tmp/attack/l619_cert_route_demo.py \
    > .fractal/main.collatz.kernel/tmp/attack/l619_cert_route_demo.recheck.log
  ```

- Clean-tree driver: `verify_l619_stage1.sh`.  It takes its output path as
  argument, creates a separate `git archive HEAD` worktree, installs only the
  candidate `.lean` sources, runs `lake exe cache get`, full `lake build`,
  `lake exe audit --emit`, `lake exe audit --check`, checks the claim count,
  and prints selected axiom closures.  Re-run without touching the recorded
  artifacts:

  ```sh
  bash .fractal/main.collatz.kernel/tmp/attack/verify_l619_stage1.sh \
    .fractal/main.collatz.kernel/tmp/attack/purged_gate_recheck.log
  ```

## Deliberate stage fence / remaining statement work

Stage 1 provides plain reusable kernel content only.  It does **not** yet
provide the rigid L619 `Statement/Proof/Fidelity` triple, a manifest claim
entry, a pin, or a verification tier.  The row's separate mod-4 minimum
residue is also not in these modules; it belongs to stage 2's complete claim
surface.  No result here concerns another corner cell, `k>122`, L588's word
descent branch, arbitrary parity-word realizability, or a `3n-1` twin.
Equality `b*t0=(D+1)*3^f` is deliberately not excluded: the only class-kill
declaration assumes the strict opposite inequality.
