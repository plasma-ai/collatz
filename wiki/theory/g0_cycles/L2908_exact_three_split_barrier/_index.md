---
name: theory/g0_cycles/L2908_exact_three_split_barrier
desc: "A complete all-splits counterword to the exact-three seed certificate, with an unconditional interval repair for its whole contracting-token family."
tags: []
sources: []
id: L2908
statement: |
  Put A(Y)=(531441Y+607537)/131072 and
  B(Y)=(59049Y+70025)/65536. There is a primitive mixed cyclic
  A/B word W with physical counts (v,a)=(1777664,2826240)
  and D=2^a-3^v>2^(a-1), such that every split of every cyclic
  rotation into nonempty P=(pY+c)/q and Q=(sY+b)/r has
  nonzero kappa=c*(r-s)-b*(q-p). Its full 2/3-free core K
  satisfies K>2^2821260>3^v, and therefore fails
  3^(2*v)>720^2*K^2*v^30. An explicit word is the order-13
  binary de Bruijn word, as constructed in the evidence, with
  tokens F=AB^20 and G=AB^21. Nevertheless every nonempty
  word over these two tokens has no positive integer fixed point.
status: proved
tier: 0
depends_on: [L2270]
created: 2026-10-26T13:47:01Z
updated: 2026-10-26T13:47:01Z
---

# theory/g0_cycles/L2908_exact_three_split_barrier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2908_exact_three_split_barrier/_proof|_proof]]: A contracting de Bruijn token word defeats every exact-three split, while its entire token family has an elementary integer interval exclusion.

[[theory/g0_cycles/L2908_exact_three_split_barrier/evidence/_index|evidence/]]: Complete token input, exact all-phase enclosures and context bounds, interval repair constants, and a delayed-tail split.

***

The [proof](_proof.md) retains the full small-prime valuations of each
actual split. Exact context uniqueness and dyadic phase separation cover
all pairs. The [evidence](evidence/_index.md) retains the complete token word
and recomputes every required finite premise.

**Dependency role.** [[theory/g0_cycles/L2270_no_uniform_split_core_certificate/_index|L2270 supplies the exact common-context valuation identities]]
for the same A/B alphabet. The argument here uses a different token pair
and a different numerical certificate. Neither this barrier nor its interval
repair uses the logarithm estimate L328.

**Scope.** The [[theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality/_index|exact-three fixed-pair consumer remains valid]].
This result refutes an unrestricted supplier of that certificate from every
positive-conductor macro word. It does not refute selection restricted to
near cells, selection using full ordinary source integrality, or a reduction
to shorter certified seeds. Every word in this counterexample's token family
is excluded directly by its interval of possible integer seed phases.

**Standing.** Author-recorded, tier 0, with a required finite exact check and
no independent audit. No K strength, change to L526, or integer countercycle
is asserted.

## Roadmap

The [[research/g0_cycles/small_seed_return_composition/unequal_regrouping|whole-target route]]
still needs an integer-sensitive selection or reduction and a bridge from
arbitrary original cycles to its macro alphabet. Separating the initial word
from its recursive tail is a valid repair only when that initial word's
nonintegrality is established, not assumed.

Run `uv run --no-sync python -O wiki/theory/g0_cycles/L2908_exact_three_split_barrier/evidence/main.py`.
