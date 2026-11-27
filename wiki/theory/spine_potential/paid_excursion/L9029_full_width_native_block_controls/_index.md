---
name: theory/spine_potential/paid_excursion/L9029_full_width_native_block_controls
desc: "Full finite carry admission realizes both sides of the two-over-p confinement arc in three native block languages."
tags: []
sources: []
id: L9029
statement: |
  Let p>q>=2 be coprime. Every finite binary carry word is realized
  by one positive integer v_0 under qv_(n+1)=pv_n+e_n, e_n in{0,1}.
  For an infinite integer orbit of this recurrence, put rho=p/q, d=p-q,
  S_n=(1/p)sum_(j>=0)e_(n+j)rho^(-j), xi=v_0+S_0 and eta=d xi/q.
  Then eta rho^n modulo1 has representative
  y_n=(d S_(n+1)-e_n)/p in[-1/p,1/p]. The finite word
  0 1^k 1 0^k forces y_0-y_(k+1)>=2(1-rho^(-k))/p for every
  restricted continuation. For p>=4 and rho^k>2, those two points
  cannot fit any torus arc of length1/p. These finite words have
  positive native realizations in the Collatz languages
  {110,101}, {11110111000,11110110100}, and, with reversed carry sign,
  {1101110,1110110}. A universal exclusion of the closed arc of
  length2/p is false: the positive integer ceiling orbit of3/2
  from v_0=1 gives eta>0 whose entire geometric sequence lies in
  [-1/3,1/3] modulo1.
status: proved
tier: 0
depends_on: [L9020]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:03:05Z
---

# theory/spine_potential/paid_excursion/L9029_full_width_native_block_controls

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9029_full_width_native_block_controls/_proof|_proof]]: Author proof of L9029 with its precise domain and controls.

[[theory/spine_potential/paid_excursion/L9029_full_width_native_block_controls/evidence/_index|evidence/]]: Exact finite tests supporting L9029, with the infinite scope left to its proof.

***

This result is author-recorded. It establishes only its stated
conditional conclusion or countermodel, with no independent verification
and no proof of L529. Read [the full argument](_proof.md).

**Dependency role.** [[theory/spine_potential/paid_excursion/L9020_ge_carry_and_complexity_dictionary/_index|L9020 supplies the GE carry dictionary with original admission]].

## Verification

From the repository root run
`uv run --no-sync python -O wiki/theory/spine_potential/paid_excursion/L9029_full_width_native_block_controls/evidence/main.py`.
The [evidence scope](evidence/_index.md) distinguishes the finite tests
from the all-horizon argument.

## Roadmap

The stated proposition has an author proof. The
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/_index|arithmetic continuation analysis retains the unresolved source price and ordinary tail]].
