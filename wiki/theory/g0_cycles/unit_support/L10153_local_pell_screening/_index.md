---
name: theory/g0_cycles/unit_support/L10153_local_pell_screening
desc: |
  Fixed congruences and fixed relative-height precision admit unequal literal Pell junctions; a prime can be primitive at both full loss indices.
tags: []
sources: []
id: L10153
statement: |
  Let U_-1=0,U_0=1,U_(h+1)(X)=2XU_h(X)-U_(h-1)(X),
  and W_(2h+1)=U_h+U_(h-1), V_(2h+1)=U_h-U_(h-1).
  For every positive integer M and epsilon>0, there are arbitrarily large
  odd full indices j,J>1, each 1 modulo 6 and prime to 11, satisfying
  22 | j-(-1)^((J-1)/2)J, W_j(67)=V_J(43) modulo M,
  0<abs(log(W_j(67)/V_J(43)))<epsilon, and W_j(67)!=V_J(43).
  The two factors belong to actual ordinary positive unit-3 lifts of 11->17
  and 7->11, respectively, both of exponent 1. Their joining states differ.
  There is also a full-index primitive-prime overlap: g=7,s=3,r=1,
  j=13,J=91,a=4 gives W=W_13(2059), V=V_91(223), with
  v_7(W)=0,v_7(V)=1, and prime 181 dividing both exactly once and first
  appearing at their respective full positive odd indices 13 and 91.
  The retained-prime and endpoint congruence laws hold, but 7W=9 and V=7
  modulo 11. No simultaneous cyclic junction or source support is asserted.
status: proved
tier: 0
depends_on: [L7884]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T05:21:12Z
---

# theory/g0_cycles/unit_support/L10153_local_pell_screening

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L10153_local_pell_screening/_proof|_proof]]: Exact recurrence, matrix-period and irrational-rotation arguments delimit local junction screens.

[[theory/g0_cycles/unit_support/L10153_local_pell_screening/evidence/_index|evidence/]]: Exact local junction witnesses, rational quartic identities, mirror classifications and linked seed-defect controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact
checks are retained; no independent review or whole-cycle exclusion is claimed.

**Dependency roles.** [[theory/g0_cycles/unit_support/L7884_signed_pell_deflation/_index|L7884 supplies the literal odd-index factorization and the meaning of full fundamental indices]].

**How to verify.** Read the proof and run from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L10153_local_pell_screening/evidence/main.py

The shared entry point checks the literal witnesses and the finite domains
declared by its evidence page. It does not assume a complete S-unit list or
invoke an external integral-point theorem.

## Roadmap

These counterexamples delimit local screening only. Full factor equality, height-dependent precision and simultaneous cyclic compatibility remain open in [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_separation|the exact-junction analysis]].
