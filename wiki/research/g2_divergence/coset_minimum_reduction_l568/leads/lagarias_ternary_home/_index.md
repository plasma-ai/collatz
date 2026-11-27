---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/lagarias_ternary_home
desc: |-
  Open lead: Lagarias 2009 (Ternary expansions of powers of 2) is
  the published home of the question shared by L548's F1
  minimand, L379's break targets, and this claim's windowed minima
  with their 3^tau analog -- powers of 2 entering shallow 3-adic
  neighborhoods of small integers -- framed 3-adically like the
  coset families, where the Stewart entry is framed by digit sums.
  No shelf card, cited by no other lead on the sheet; L9's
  Erdos-ternary lead records a different connection. Tier-0 lead
  material.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-11-25T08:44:18Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/lagarias_ternary_home

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

***

**Status: open.** One question, three corpus windows.
[[theory/g2_divergence/L548_pointwise_strata_floor_repair/_index|L548's F1
identity weld, whose minimand M = rep_{3^{2k_1}}(2^{-(3k_2+1)}) is a
least representative of a power of 2 (the coset 4<8>) at the
power-of-three ladder conductor 3^{2k_1}]];
[[research/g1_tower/break_rewrite_dissolved_l379/doors/break_ledger/_index|L379's
break-ledger door, whose coset-minima currency is break targets
x' == -2^{-v} (mod 3^d) -- small elements of -1's <2>-coset, i.e.
small integers a signed power of 2 reaches in a shallow 3-adic
neighborhood]]; and this claim's own windowed coset minima at S-unit
conductors D = |2^A - 3^K|, where
[[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|the
windowed_minimum_bound door names the prime-power analog at 3^tau
as the mechanical opener that unblocks the kernel side]]. All three
windows ask the same thing: when, and how often, does a power of 2
enter a shallow 3-adic neighborhood of a small integer.

**The published home.** J. C. Lagarias, *Ternary expansions of
powers of 2*, Journal of the London Mathematical Society (2) 79
(2009), no. 3, 562-588 (DOI 10.1112/jlms/jdn080;
arXiv:math/0512006) is the published home of exactly that intersection
problem: the orbit closure of {2^k} in Z_3 read against
digit-restricted and small targets, Erdos's omitted-digit
conjecture (2^n has a ternary digit 2 for every n > 8), counting
bounds for the exceptional exponents, and the recorded obstructions
to pushing further -- all framed 3-adically, the same frame as the
corpus's coset families. The contrast on the lead sheet is exact:
[[research/g2_divergence/coset_minimum_reduction_l568/leads/stewart_two_base_engine/_index|the
Stewart two-base entry, the sheet's one unconditional published
repulsion, works the same arithmetic framed by digit sums]];
Lagarias is the 3-adic-geometry sibling of that engine. Tier-0
context: a published counting bound or obstruction calibrates the
corpus's windows, it verifies nothing.

**Fence, carried.**
[[theory/g2_divergence/L548_pointwise_strata_floor_repair/_index|L548's
conductor fence -- 3^{2k_1} is never |2^A - 3^K|, and <8> has index
3 in <2>]] and
[[theory/g2_divergence/L557_any_defect_pointwise_identity/_index|L557's
clause (c) -- among positive powers of 3 the only S-unit conductor
is 3^1]] stand: powers of 3 with exponent >= 2 are never S-unit
conductors, and no weld between the two conductor families is
asserted. This context therefore splits across the tower end and
the S-unit end of the family rather than covering one object.

**The exact local form (the corpus's own derivation).** Let plog_3
be the 3-adic discrete logarithm, the continuous homomorphism from
the units of Z_3 onto Z_3 with plog_3(2) = 1 and plog_3(-1) = 0. For
integers n >= 0 and a prime to 3 with 2^n == a (mod 3),

  v_3(2^n - a) = 1 + v_3(n - plog_3(a)).

Proof: 2^n/a lies in 1 + 3Z_3, which -2 generates topologically, so
2^n/a = (-2)^t with t = n - plog_3(a), and v_3((-2)^t - 1) =
1 + v_3(t) by lifting the exponent. So 2^n enters the 3-adic ball of
radius 3^(-j) around a, for j >= 1, exactly when n lies in one class
mod 2*3^(j-1): n == plog_3(a) (mod 3^(j-1)), with the parity that
2^n == a (mod 3) fixes. The depth of each entry is one more than the
number of base-3 digits, read up from the units digit, that n and
plog_3(a) share before their first difference. The question above,
when and how often a power of 2 enters a shallow 3-adic neighborhood
of a small integer, becomes how closely the 3-adic numbers plog_3(a),
for small a, approach small natural numbers. This is the 3-adic
mirror of
[[research/g1_tower/shared_break_ledger_l428/routes/depth_dlog_ruler/_index|the
depth–dlog ruler's dictionary v_2(3^d m + 1) = 2 + v_2(d - s(m)) on
the 2-adic side]]. The identity is elementary. Its finite form, that
2 is a primitive root modulo every power of 3, is the first step of
the proof of Theorem 1.4 in
[[../library/lagarias_2009_ternary_expansions_powers_2/_index|Lagarias's
paper, whose card on the p-adic dynamics shelf carries that theorem]]
(read in arXiv:math/0512006v4); the exact valuation is not taken from
the paper and has not been independently reviewed. It changes no
standing. The
[[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|Lean
development that proves the Riemann hypothesis and the Riemann
hypothesis for Dirichlet L-functions, whose source defines the
discrete logarithm]] has plog_3 as the case l = 3 of
`GroundTheory.Global.Cyclotomic.padicUnitsLog`, which it normalizes by
sending 4 to 2:
`GroundTheory.Global.Cyclotomic.padicUnitsLog_genPadicUnit`, stated and
proved in the development at the cleanup commit its card names
(statement read, proof not read, nothing built here; it lies outside
the five theorems the card accepts, and no record cited there covers
it), states that the logarithm sends l + 1 to l - 1 at every odd prime
l and 3 to 1 at l = 2. It does not state this identity, and
nothing from it is imported.

**What the record lacks.** The
[[../library/diophantine|diophantine shelves -- linear forms,
rational approximation, S-unit -- hold no ternary-expansion card]];
the other published-engine entries on this claim's lead sheet
(Stewart two-base, subgroup-interval counts, number walls, BLMV
effective x2x3) do not cite the paper;
and the corpus's Erdos-ternary presences record different
connections, none citing Lagarias:
[[research/g2_divergence/b1/bad_set_structure_l9/leads/erdos_ternary_pretest/_index|the
erdos_ternary_pretest lead under L9, which reaches the conjecture
via the Sterin-Woods halting machine]] is a decidability pre-test
for the never-dip class, calibrated by the area chapter's banked
certified ternary-digit table, and
[[research/g2_divergence/b1/bad_set_structure_l9/leads/furstenberg_slicing_import/_index|the
furstenberg_slicing_import lead under L9 names Erdos-ternary as an
open flagship pointwise instance of the slicing technology]].

**Chains toward.** Tier-0 context and calibration for the two
consumers of any power-of-three-conductor repulsion: the
windowed_minimum_bound door's 3^tau opener, routed on the spine by
[[research/spine_potential/g2_prime_top_density_kill_l528/doors/coset_minimum_gate/_index|L528's
coset-minimum center gate, where one repulsion increment would pay
three programs at once only together with the unproved inventory
theorem L568's re-scope requires]], and L379's break-ledger door, whose
divergent-side face is
[[research/g1_tower/shared_break_ledger_l428/doors/demand_rate_law/_index|L428's
demand-rate-law door -- the divergent-side rate statement that
consumes coset-minimum increments through the shared currency]],
routed on the spine by
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|L527's
break-ledger-rate door]]. Navigation only, with the conductor-family
fence carried above.

**Upgrade.** Acquire the paper onto the diophantine shelf and read
it against this claim's windowed family and L379's break-target
windows. Either it yields an effective repulsion or obstruction for
the power-of-three windows worth its own lead directory, or it
reduces to the Stewart engine already on the lead sheet -- in which
case record the reduction here and grave the entry citing it.
