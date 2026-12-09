---
name: theory/g0_cycles/L2051_constant_height_integer_difference_return
desc: "Positive normalized differences reconstruct the full ordinary source; their reduced denominators equal the source denominator."
tags: []
sources: []
id: L2051
statement: |
  For a positive-letter word w of length 2t and total 2a, with
  D=2^a-3^t>0, put h_i=sum_(j<t)e_(i+j)-a with cyclic indices,
  rho(v)=sum_(j<len(v))3^(len(v)-1-j)2^(sum_(l<j)v_l), and
  x_i=rho(rot_i w)/(2^(2a)-3^(2t)). If |h_i|=H>=1, normalize its letters by
  alpha_i=e_i+min(h_(i+1),0)-min(h_i,0). At its odd number k of
  reversal blocks let lengths, totals and actual numerators be n_i,A_i,R_i.
  Let B=2^H, M=2^a+3^t, g=gcd(D,B+1), p=gcd(M,B-1), G=gp,
  L=(B^2-1)/G and T_i=2^(A_i-H). At block start j_i, label (X_i,Y_i)
  as (x_(j_i),x_(j_i+t)) when h_(j_i)=H, and reverse the pair otherwise.
  Then zeta_i=(X_i-Y_i)/(L T_i)>0 satisfies
  2^(A_i+A_(i+1))zeta_(i+1)=3^(n_(i-1)+n_i)zeta_(i-1)+G R_i
  and Y_i=(3^n_(i-1)zeta_(i-1)+T_i zeta_i)/G. Every source phase
  and every zeta_i has the same reduced denominator. Thus one integral
  zeta is equivalent to a full positive odd integer source; in that case
  every zeta is a positive odd integer prime to 3. The denominator equality
  persists after multiplication by any integer forcing.
status: proved
tier: 0
lean: Collatz.L2051.claim
depends_on: []
created: 2026-10-26T07:00:00Z
updated: 2026-12-09T06:46:49Z
---

# theory/g0_cycles/L2051_constant_height_integer_difference_return

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2051_constant_height_integer_difference_return/_proof|_proof]]: Proof of L2051: Positive normalized differences reconstruct the full ordinary source; their reduced denominators equal the source denominator.

[[theory/g0_cycles/L2051_constant_height_integer_difference_return/evidence/_index|evidence/]]: Executable exact author evidence for L2051.

***

The [proof](_proof.md) derives the full affine return before using
integrality. It also proves that the apparent inverse congruence modulo
$G$ is automatic after one normalized difference is integral. Thus the
remaining arithmetic must exclude integral $\zeta$ itself.

[[theory/g0_cycles/L2054_constant_height_rational_size_obstruction/_index|An actual-word rational counterexample]] shows why positivity and large source values cannot replace integrality.

**Standing.** Author-recorded, tier 0. The proof and executable evidence
have not received independent adversarial verification. The declaration
named in the `lean:` field, `Collatz.L2051.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded. No whole-pillar conclusion or independently confirmed keystone strength is
claimed.

## Roadmap

The scoped statement has no open proof obligation beyond its stated premises.
The remaining constant-height source exclusion is open in
[[research/g0_cycles/global_large_reversal_returns/_index|the ordinary-return arithmetic sketch]].
