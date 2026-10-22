---
name: theory/g0_cycles/L935_off_f_green_branch_obstruction
desc: |
  The complete positive inverse Green branch through 283763 owns more
  than 249999/250000 of the mass at the transient 425645 for every
  base exponent at least 5/2. This defeats the adequate uniform
  powered drift outside the verified interval through 200000.
tags: []
sources: []
id: L935
statement: |
  For s>1 on positive odd integers define
  T_s f(n)=sum_{a>=1: 3 divides 2^a n-1} (3/2^a)^s f((2^a n-1)/3)
  and V_s(n)=sum_{m>=0} T_s^m 1(n). The positive odd integer
  n=425645 reaches one under U(z)=(3z+1)/2^(v_2(3z+1)), and
  R_1(n)=283763. For every real s>=5/2,
  (3/2)^s V_s(283763)/V_s(425645)>249999/250000>exp(-s/600000).
  Consequently, for every real s>=5/2 and r>1,
  T_(rs)(V_s^r)(425645)/V_s(425645)^r
  >(249999/250000)^r>exp(-rs/600000).
  Thus for F={1,3,...,199999} neither a common bound M_s(n)<=kappa
  with kappa<exp(-s/600000), where M_s is the largest full incoming
  Green branch fraction, nor the corresponding adequate powered row
  bound can hold at every positive odd n outside F in this range of s.
status: proved
tier: 0
depends_on: [L902]
created: 2026-10-21T12:58:24Z
updated: 2026-10-21T12:58:24Z
---

# theory/g0_cycles/L935_off_f_green_branch_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L935_off_f_green_branch_obstruction/_proof|_proof]]: Thirty-three literal paths give a lower bound on one incoming
Green branch. A complete source census bounds the other branches,
and a summable height tail pays every omitted source and visit time.

[[theory/g0_cycles/L935_off_f_green_branch_obstruction/evidence/_index|evidence/]]: Exact first-arrival classification through 150000000, 86 retained
off-branch paths, 33 dominant paths, and rational bounds paying
the complete infinite source tail at the positive transient 425645.

***

**Standing.** Plasma AI author work at tier 0, without independent
verification. A complete finite first-arrival classification and exact
rational inequalities certify the witness. The infinite source and
time tails are bounded in the proof, rather than omitted by the census.

**Scope.** All actual integral positive odd inverse branches, all
positive exponents, and all visit times enter `V_s`. This is a
counterexample to the specified uniform local supplier outside the
specified `F`. It does not refute a fixed-root exponential bound with
an arbitrary root constant, an occupation estimate, `1<s<5/2`, or
an estimate outside a larger finite exceptional set. Enlarging that
set would still require a proof at every remaining root.

**Dependency role.**
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902
constructs the finite Green potential and its literal path identity]].
The proof uses its first-arrival specialization at the verified
transient and reproves the convergence of the powered sum from the
finite row mass. L904's transient at 3077 is contextual: it lies inside
`F` and is not the witness here.

**Role.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/_index|positive
inverse sketch]] tests a uniform branch bound as a sufficient input
to the full L526 consumer. This claim rejects that input for `s>=5/2`
even after its stated finite exceptions are removed. It does not
settle the consumer's strict inverse premise.

**How to verify.** Read the [proof](_proof.md), then run, from the
repository root,
`uv run --no-sync python wiki/theory/g0_cycles/L935_off_f_green_branch_obstruction/evidence/main.py`.
The default run classifies every positive odd start through
`150000000`. Its 86 off-branch paths and 33 selected dominant paths
are retained in the evidence asset. Quick mode checks the paths,
rational bounds and a smaller classification only; it does not
certify the full finite census.

## Roadmap

The stated supplier obstruction is proved at author standing. The
smaller base exponents and the strict fixed-root occupation estimate
remain open.
