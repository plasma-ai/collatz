---
name: theory/g0_cycles/L2338_reversal_unit_conductor_criterion
desc: "A closed odd-reversal pattern has one positive unit kernel and one propagated grid congruence for ordinary paired integrality."
tags: []
sources: []
id: L2338
statement: |
  Fix an integer H>=1 and a positive odd number r of cyclic blocks,
  each consisting of a possibly empty list of positive integer normal
  exponents followed by an integer ell_i>H. Let m_i be its length,
  A_i its exponent total, T_i=A_i-H, R_i its ordinary affine numerator,
  a=sum A_i, t=sum m_i, and assume 2^a>3^t. Put B=2^H,
  rho=v3(B^2-1)=1+v3(H), C=(B^2-1)/3^rho. The cyclic equations
  B^2*2^(T_i+T_(i+1))*u_(i+1)=3^(m_i+m_(i-1))*u_(i-1)+C*R_i
  have a unique positive rational solution. All its u_i have valuations
  zero at 2 and 3 and a common denominator. With the positive kernel K
  defined by the skip-two composition in the proof, u_0=C*K/(D*M),
  D=2^a-3^t, M=2^a+3^t, so that denominator is D*M/gcd(D*M,C*K).
  The pattern admits a closed positive odd integer paired return with
  equal normal exponents and terminal exponents ell_i+H,ell_i-H,
  followed by a swap, if and only if D*M divides C*K and
  2^T_i*u_i+3^m_(i-1)*u_(i-1)=0 modulo C at one index i.
  This congruence then holds at every index. The reconstructed phases
  are sigma_i=(2^T_i*u_i+3^m_(i-1)*u_(i-1))/C and
  l_i=sigma_i+3^rho*2^T_i*u_i. No primitive-rank or minimality
  conclusion is included.
status: proved
tier: 0
lean: Collatz.L2338.claim
depends_on: []
created: 2026-10-26T23:00:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/g0_cycles/L2338_reversal_unit_conductor_criterion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2338_reversal_unit_conductor_criterion/_proof|_proof]]: Closed three-adic reset, exact binary clocks, the positive skip-two kernel, and reconstruction of every ordinary phase.

***

**Conventions.** The normal part of a block may be empty. For a block
$\beta_i=(\alpha_1,\ldots,\alpha_{m_i})$, its numerator is
$R_i=\sum_{j=0}^{m_i-1}3^{m_i-1-j}2^{\alpha_1+\cdots+\alpha_j}$;
the last exponent does not enter this sum. All indices are modulo the
odd integer $r$. A paired return follows both ordinary trajectories,
swapping their labels after each unequal terminal step. It need not have
primitive period $2t$.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is an
exact integrality criterion, not an exclusion. It preserves the one full
return; it does not select unrelated local lifts. It supplies an arithmetic
interface for
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/_index|the open full-conductor cancellation problem]].
The actual-source use of this interface retains the original primitive
word, all inverse phases, both ordinary conductors, and both residual guards.
The declaration named in
the `lean:` field, `Collatz.L2338.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide); no `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and the
tier stays as recorded.

**How to verify.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/evidence/main.py`.
The driver constructs and replays closed rational paired returns, checks
the full kernel and grid transport, and preserves controls refuting two
real-valued substitute bounds. The proof supplies the universal criterion.

[[theory/g0_cycles/L2339_full_ordinary_kernel_conductor/_index|The full ordinary conductor refinement]]
combines the two proved conditions without dropping the grid and identifies
the actual denominators of the complete original phases and both planes.

## Roadmap

The criterion is proved. Whether its two arithmetic conditions can coexist
on a nontrivial primitive ordinary source in the guarded residual remains
open. No claim that this gap is strictly weaker than the target is made.
