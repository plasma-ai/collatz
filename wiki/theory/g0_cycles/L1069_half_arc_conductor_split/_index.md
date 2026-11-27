---
name: theory/g0_cycles/L1069_half_arc_conductor_split
desc: "Half-arc sum and difference coordinates split the two coprime conductor factors and reconstruct a twisted affine return."
tags: []
sources: []
id: L1069
statement: |
  Let w=(e_0,...,e_(2t-1)) be a word of positive integers of total 2a,
  with cyclic indices. For a word u=(u_0,...,u_(l-1)) put
  rho(u)=sum_(j<l)3^(l-1-j)2^(u_0+...+u_(j-1)), and let T^u apply the
  odd-step branches x->(3x+1)/2^(u_j) for j=0,1,...,l-1 in turn.
  Put D=2^a-3^t, M=2^a+3^t, Delta=DM, rho_k=rho(e_k,...,e_(k+2t-1))
  and x_k=rho_k/Delta, so that x_(k+1)=(3x_k+1)/2^(e_k): the x_k are
  the rational odd-step cycle values of w, the original cycle.
  Let S_k=e_k+...+e_(k+t-1), h_k=S_k-a,
  R_k=x_k-2^h_k*x_(k+t), and s_k=x_k+2^h_k*x_(k+t).
  Then 2^e_k*R_(k+1)=3R_k+1-2^h_k and
  2^e_k*s_(k+1)=3s_k+1+2^h_k, while
  R_(k+t)=-2^(-h_k)*R_k and s_(k+t)=2^(-h_k)*s_k.
  At a cut with h_0>=0, put P=(e_0,...,e_(t-1)), Q=(e_t,...,e_(2t-1)),
  p=rho(P) and q=rho(Q). Then R_0=(2^h_0*q-p)/M and
  s_0=(p+2^h_0*q)/D. Since gcd(D,M)=1, the original cycle is
  integral exactly when both M divides p-2^h_0*q and
  D divides p+2^h_0*q. Moreover M divides rho(w) exactly when
  every 2^max(0,-h_k)*R_k is integral. The original coordinates
  are x_k=(s_k+R_k)/2 and x_(k+t)=(s_k-R_k)/2^(h_k+1).
  For y=x_t the literal half word Q has affine return
  T^Q(y)=2^h_0*y+R_0 and y=(q-2^(a-h_0)*R_0)/D.
status: proved
tier: 0
lean: Collatz.L1069.claim
depends_on: []
created: 2026-10-24T21:48:31Z
updated: 2026-11-10T01:57:08Z
---

# theory/g0_cycles/L1069_half_arc_conductor_split

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1069_half_arc_conductor_split/_proof|_proof]]: Exact half-word equations, the coprime split, normalized integrality, and the affine return boundary.

[[theory/g0_cycles/L1069_half_arc_conductor_split/evidence/_index|evidence/]]: Exact half-arc factor, normalized-integrality and inverse-coordinate checks, with both literal unit witnesses.

***

Here $T^Q$ means the composition of the odd-step branches
$x\mapsto(3x+1)/2^e$ specified by $Q$, rather than a count of
shortcut steps. The [proof](_proof.md) is algebraic and applies to
both signs of the conductor.

**Standing.** Author-recorded proof, tier 0. The declaration named in
the `lean:` field, `Collatz.L1069.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
card stays author-recorded (tier 0). This is exact
reconstruction in sum and difference coordinates. The sum sequence has
boundary $s_t=2^{-h_0}s_0$ and variable forcing. It is not asserted to
be a shorter Collatz cycle. Cancelling $M$ alone does not give integer
closure or a well-founded descent in the original class.

**Evidence.** From the repository root, run
`uv run --no-sync python wiki/theory/g0_cycles/L1069_half_arc_conductor_split/evidence/main.py`.
Finite exact checks cover the formulas and equivalences, both unit
witnesses recorded with L1067, and the known shorter-word calibration.

## Roadmap

The identities have no remaining proof obligation.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/shift_crossings/_index|Literal
reconstruction after the split]] still needs positivity, exact
valuations, a closed target class, inverse congruences, and a strict
decrease. These are not consequences of a smaller denominator alone.
