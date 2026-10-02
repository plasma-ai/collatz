---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/shift_coordinate_constant2_kill/evidence
desc: |
  One stdlib exact-integer gate: the shift coordinate against the
  carry recurrence ((U0)-(U3), 298 hops at 1536-bit precision), the
  reverse construction, the traveling fixed point, the capital
  formula, the theorem's group and digit-window legs (v = 2..9), the
  ledger refutation datum, and the (2,2,2,1) bridge probe; exit 0 =
  green in the default interpreter mode.
tags: []
sources: []
created: 2026-07-30T22:00:59Z
updated: 2026-10-02T20:14:43Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/shift_coordinate_constant2_kill/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/shift_coordinate_constant2_kill/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/shift_coordinate_constant2_kill/evidence/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/shift_coordinate_constant2_kill/evidence/verify/_index|verify/]]: The blind re-review of this lead as it stood on 2026-10-02 and the
distinct grade that decided its corrections and outcome.

***

Seven asserted legs, all Python integers at 1536-bit 2-adic working
precision: **U** — (U0)–(U3) checked against the definitional carry
recurrence on a fresh 300-letter word (298 hops; the coordinate
reproduces `j`, the canonical `b`, the parity read, and the renewal);
**C1** — 12 random constructed elements of `C(M) = 8·3^{-M} + 2K`
each sustain 240 pure-depth-2 all-odd hops; **C2** — the traveling
fixed point `8·3^{-M}` is self-similar for 300 hops; **C3** — the
capital digit formula equals honest iteration on 300 random even
states and the test word's 144 orbit states; **T** — the theorem
legs: `-1 = 8^{3^{v-2}} mod 3^v`, coset symmetry plus half-interval
exclusion for `v = 2..9`, tail numerators tracing the `⟨8⟩`-coset,
and the `v = 0` negative-integer tails failing the digit window;
**F** — the §4 refutation datum: some depth-1 move gains `κ ≥ 3`
(the `γ ≤ 2` ledger is dead) while every depth-2 move spends exactly
1; **G** — the §5 bridge probe: `3^7 - 2^11 = 139` and
`-1 ∈ ⟨2^{11}⟩` mod 139 and mod `139·3^4`.

Printed output of a green run, whole:

```
U: 298 hops, (U0)-(U3) all held; 144 odd states
C1: 12/12 constructed C(M) elements sustained 240 pure-2 hops
C2: fixed point 8*3^-M self-similar for 300 hops
C3: capital formula == iteration (300 random + 144 orbit states; orbit kappa max 6)
T: -1 in <8> mod 3^v, coset symmetry+exclusion (v=2..9), tail coset, negative-integer tail digits > 3
F: depth-2 spend exactly -1 on 71 states; depth-1 kappa jumps >= +3 observed on 5 states (gamma<=2 ledger refuted)
G: -1 in <2^11> mod 139 and mod 139*3^4 (the (2,2,2,1) bridge probe)
EVIDENCE PASS: all assertions held
```

Exit code 0 in the default interpreter mode. Every check is a bare
`assert`, so a run under `python -O` prints the same lines and exits 0 with
no check performed; the program does not meet the evidence contract's
nonzero-exit requirement under `python -O` until its checks move to the
shared `tools.Checker`. No third-party dependency (stdlib only, Python
3.13).
