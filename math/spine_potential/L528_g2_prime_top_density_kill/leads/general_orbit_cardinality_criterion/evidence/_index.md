---
name: spine_potential/L528_g2_prime_top_density_kill/leads/general_orbit_cardinality_criterion/evidence
desc: |
  Two stdlib exact-integer gates: main.py (the census leg — closed
  forms, the reduced-denominator law and ⟨3⟩-coset clause, the
  criterion and integer tail through period 8, exact decisions inside
  the word fuse, three teeth; ~20 s) and extension_main.py (the
  extension leg — the float-free tail threshold, the period-11
  residual identified from scratch, bounded MITM decisions with zero
  survivors, four teeth, a 600-state bridge agreement; ~2 s); exit 0
  = green.
tags: []
sources: []
created: 2026-07-31T02:20:00Z
updated: 2026-07-31T02:20:00Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/general_orbit_cardinality_criterion/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/general_orbit_cardinality_criterion/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/general_orbit_cardinality_criterion/evidence/extension_main.py|extension_main.py]]: the extension leg — gates 1–5 as listed in its docstring, exit
0 = green (~2 s).

[[spine_potential/L528_g2_prime_top_density_kill/leads/general_orbit_cardinality_criterion/evidence/main.py|main.py]]: the census leg — every assertion in order, exit 0 = all green
(~20 s); legs (1)–(5) as listed in its docstring.

***

Two independent runnable legs, both standard library, exact integers
only, no third-party dependency.

`main.py` (~20 s): **(1)** the window closed forms — `|Q_π| = 2^Δ`
and `max Q_π = 2^{S-1} - (1 + Σ 2^{s_i})/2 < B/2` — plus
`θ = Δ/S ∈ [1/log_2 3, 2/3]`, on every pattern scanned; **(2)** the
reduced-denominator law (T1) and the ⟨3⟩-coset clause against honest
`Fraction` reduction on reachable plus-lane states; **(3)** the
criterion (T3) with the finite tail (T4) as a census over all
primitive supercritical patterns through period 8; **(4)** the exact
decision (T5) on every residual (pattern, r) pair inside the gate's
word fuse (`2^22` words), asserting no surviving orbit — pairs beyond
the fuse are recorded as fused, decided by the wider campaign sweeps,
not silently passed; **(5)** three teeth: freeing two separator bits
must break the criterion at `(1,2,2,2,2)` while freeing one must not,
the traveling identity must fail at the wrong exponent pair, and
honest shift-coordinate forward iteration must agree with the digit
prediction on 400 reachable states.

`extension_main.py` (~2 s): **(1)** the float-free integer tail
threshold `r_0` and its monotonicity engine; **(2)** the period-11
residual identified from scratch — the `K = 8` layer, all 165
rotations at `M_π = 88519643 = 193·458651` (primality by trial
division), `ω = 146768`, index 600, the complete (STAR) failing set
`r = 0..15`, (STAR) holding at `16..37`, integer tail from
`r_0 = 38` — plus the period-12/13 residual conductors and the
`gcd = 5` cancellation witness; **(3)** the meet-in-the-middle
two-digit decision (a pure-Python reimplementation of the compiled
sweep engine) killing all bounded rows with zero survivors; **(4)**
four teeth: MITM hit count equal to a direct two-digit enumeration at
`(1,2,2,2,2)`, `r = 0, 1, 2`; high-table truncation strictly dropping
the hit count; the separator-bit tooth (`2^9 < 2^10 < 1649 < 2^11`);
exact division and walk depth ≥ 2 asserted on every walked hit;
**(5)** a 600-state honest-forward-map bridge agreement at the
period-11 class.

Printed output of a green `main.py` run, whole:

```
general orbit-cardinality criterion: 76 primitive supercritical patterns through L=8; criterion killed 24, residual 51 (exact decisions 172, fused 272), degenerate M_pi=1 1; coset proper (1649 units outside); teeth fired (widened window, wrong exponent pair, bridge cross-check)
```

Printed output of a green `extension_main.py` run, whole:

```
gate 1+2: L=11 residual = K=8 layer, 165 rotations, M=88519643=193*458651, omega=146768, index=600, STAR fails exactly r=0..15, holds 16..37, integer tail from r0=38
gate 2b: L=12 conductor 14201190425, gcd-5 cancellation class exists; L=13 conductor 572410702499
gate 3: decisions KILLED on 8 L=6 pairs and L=11 r<=3 (hits {0: 15, 1: 54, 2: 189, 3: 589}); zero survivors
tooth a: MITM hit count == direct two-digit enumeration at (1,2,2,2,2) r=0,1,2
tooth b: high-table truncation drops hits (32 -> 18)
tooth c: window 2^9 < 2^10 < ord 1649 < 2^11 — criterion holds honestly and with one freed separator bit, breaks with two
gate 5: bridge forward-map agreement 600/600 at L=11
extension evidence: ALL GATES GREEN (5 gate groups)
```

Exit code 0 for both. The full decision sweeps behind the theorem's
§1 accounting (3084 + 901 + 168 pairs, 327,083,139,247 states, zero
survivors) are the campaign scratch records' and are not re-run by
these gates.
