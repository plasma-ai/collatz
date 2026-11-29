---
name: theory/g0_cycles/L10595_rotation_minimum_return
desc: "Minima of shifted source-rotation heights give literal rational returns with automatic strict maximum descent, plus an exact membership test."
id: L10595
statement: |
  Let m>=3 and b be odd integers and let one positive odd rational
  cycle x satisfy 2^e_i x_(i+1)=m x_i+b, with positive cyclic word e
  of length K and sum A. Put S(i)=sum_(l<i)e_l for 0<=i<=K,
  extend S by S(i+K)=S(i)+A, and put
  H^j_i=S(i+j)-S(i)-floor(jA/K). For a nonempty set J of rotations
  and integers c_j, put h_i=min_(j in J)(H^j_i+c_j). The word
  v_i=e_i+h_(i+1)-h_i is positive and has a positive literal rational
  cycle y of total exponent A and presented length K. If h differs
  from every selected shifted profile, max y<max x; otherwise y is
  the corresponding source rotation. Admission with conductor dividing
  a positive odd Q remains exactly D | b Q C_h after a common height shift
  to nonnegative entries, where D=2^A-m^K and
  C_h=sum_i m^(K-1-i)2^(S(i)+h_i). For arbitrary integer h, membership
  in the class of all such minima is equivalent to h_i=min_j(H^j_i+c_j*)
  for every i, where c_j*=max_l(h_l-H^j_l). If K=d t and A=d a
  for positive integers d,t,a,
  the choice J={0,t,...,(d-1)t}, c_j=0 yields a word of period
  dividing t and t-step total a, without asserting its integrality.
status: proved
tier: 0
lean: Collatz.L10595.claim
depends_on: []
created: 2026-10-28T21:01:12Z
updated: 2026-11-25T01:24:40Z
---

# theory/g0_cycles/L10595_rotation_minimum_return

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10595_rotation_minimum_return/_proof|_proof]]: Minima of shifted source-rotation heights give literal rational returns with automatic strict maximum descent, plus an exact membership test.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has
not received independent whole-statement review. Its scope is the statement
above; no ordinary unit-source supplier or solution of L526 is asserted.
The declaration named in the `lean:` field, `Collatz.L10595.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
so the tier stays as recorded.

The argument supplies a rational rank bound from actual source
phases before target values are decoded. It applies to positive 3x-1 and
5x+1 controls as well; full ordinary admission is the unresolved discriminator.

The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/_index|height-selection sketch]] explains the role
of this result in the proposed ordinary-source descent and states the missing
input. Its [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/evidence/_index|evidence contract]] gives
the exact finite inputs and replay limits. From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/evidence/main.py`. The checker uses exact arithmetic and remains active under
Python optimization; a finite check does not certify an infinite theorem.

## Roadmap

The stated result has no open clause. The positive ordinary unit-source
existence step remains open in the linked sketch.
