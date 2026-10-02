---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/evidence
desc: |
  Three stdlib gates: main.py (census through period 8: closed forms,
  denominator law, coset clause, criterion, tail, word-fuse decisions,
  three teeth), extension_main.py (integer tail threshold, period-11
  residual, bounded MITM, four teeth, bridge) and t7_main.py
  ((T7) census at periods 15–16, Lemma P1, the full period-15 row);
  exit 0 = green when run without `-O`; every check is a bare `assert`
  and `extension_main.py` exits 0 unconditionally, so a `python -O` run
  certifies nothing.
tags: []
sources: []
created: 2026-07-31T02:20:00Z
updated: 2026-10-02T21:07:05Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/evidence/extension_main.py|extension_main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/evidence/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/evidence/t7_main.py|t7_main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/evidence/verify/_index|verify/]]: The blind re-review of this lead as it stood on 2026-10-02 and the
distinct grade that decided its corrections and outcome.

***

Three independent runnable legs, all standard library, exact integers,
except that the census leg's `θ`-interval test and tail threshold use
floating-point logarithms (the extension gate carries the exact-integer
forms), no third-party dependency.

`main.py` (~20 s): **(1)** the window closed forms — `|Q_π| = 2^Δ`
and `max Q_π = 2^{S-1} - (1 + Σ 2^{s_i})/2 < B/2` — plus
`θ = Δ/S ∈ [1/log_2 3, 2/3]`, on every pattern scanned; **(2)** the
reduced-denominator law (T1) and the ⟨3⟩-coset clause against honest
`Fraction` reduction on reachable plus-lane states; **(3)** the
criterion (T3) with the finite tail (T4) as a census over all
primitive supercritical patterns through period 8; **(4)** the exact
decision (T5) on every residual (pattern, r) pair inside the gate's
word fuse (`2^22` words), asserting no surviving orbit — pairs beyond
the fuse are recorded as fused, decided by the wider author-recorded
sweeps, not silently passed; **(5)** three teeth: freeing two separator bits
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

`t7_main.py` (<1 s): **(1)** the (T7) phase-cover census at periods
15 and 16, re-derived from scratch — necklace enumeration of the
primitive supercritical cyclic classes (depth-2 position
combinations, cross-checked against the Möbius primitive-necklace
formula), `C_π/G/M_π` from the standing closed forms, certified
multiplicative orders (factorization by trial division plus
deterministic Miller–Rabin, verified by multiply-back; each order
certified by pow-check plus prime-divisor minimality), the
stabilized-`r` covering check at every `0 ≤ r ≤ 1 + v_3(S)` —
asserting 129 classes/116 phase-killed at L = 15 and 155/19 at
L = 16; **(2)** Lemma P1 on three recorded instances (every
hypothesis re-verified, then the conclusion
`3^((p-1)/ℓ^e) ≡ 1 (mod p)`) plus the T7-prime hypothesis on the
full prime-`S` layer L = 15, K = 11 (`S = 41`, 91 classes: no
`p ≡ 1 (mod 41)` divides any `M_π`, `41²` divides none,
`gcd(41, ord_{M_π}(2)) = 1` on all); **(3)** the period-15 boundary
row in full — the three-branch decision procedure over all 129
classes, asserting patterns=1935, classes=129, phase=116,
finite-r=756, criterion=506, exact=250, orbits=4176, the HNF index
identity at every exact pair, every orbit walked to escape and
re-walked from a second anchor, zero survivors, zero unresolved.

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

Printed output of a green `t7_main.py` run, whole:

```
PASS leg 1: (T7) census L=15: classes=129 phase_killed=116 (patterns=1935, Moebius cross-check OK)
PASS leg 1: (T7) census L=16: classes=155 phase_killed=19 (patterns=2480, Moebius cross-check OK)
PASS leg 2: Lemma P1 at p=1971023 l^e=19 S=38 Delta=25: hypotheses re-verified, 3^((p-1)/19) == 1 (mod p)
PASS leg 2: Lemma P1 at p=458651 l^e=5 S=30 Delta=19: hypotheses re-verified, 3^((p-1)/5) == 1 (mod p)
PASS leg 2: Lemma P1 at p=59783440459 l^e=7 S=35 Delta=23: hypotheses re-verified, 3^((p-1)/7) == 1 (mod p)
PASS leg 2: T7-prime layer L=15 K=11 S=41: 91 classes, no p == 1 (mod 41) in any M_pi, 41^2 in none, gcd(41, ord_M(2)) = 1 on all -- g_r = 1 at every r
PASS leg 3: period-15 boundary row: patterns=1935 classes=129 phase=116 finite_r=756 criterion=506 exact=250 orbits=4176 max_escape_depth=1 second_anchor_rechecks=4176 survivors=0 unresolved=0
t7 evidence: ALL GATES GREEN (3 legs)
```

Exit code 0 for all three when run without `-O`; every check is a bare
`assert` and `extension_main.py` exits 0 unconditionally, so a
`python -O` run certifies nothing. The full decision sweeps behind the
theorem's §1 accounting (3084 + 901 + 168 pairs and 327,083,139,247
states for periods ≤ 14; the period-15–32 table and the twin-coset
re-runs) are author-recorded computations not retained in this tree —
heavy computations awaiting independent verification — and are
not re-run by these gates.
