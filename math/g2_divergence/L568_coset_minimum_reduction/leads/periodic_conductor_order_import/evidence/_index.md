---
name: g2_divergence/L568_coset_minimum_reduction/leads/periodic_conductor_order_import/evidence
desc: |
  One stdlib exact-integer gate, main.py: the display-repair
  inequality 2^(Delta*S) > M_pi^L over every primitive supercritical
  pattern of periods 2..12 (the power form is unsatisfiable); the
  14-row calibration table re-certified from scratch (multiply-back +
  Miller-Rabin factorizations, power-check + minimality orders,
  indices, coarse minima + criterion flags, all-r phase flags); the
  min_k = 2^Delta*ceil(M/2^S) closed form on every row; the 46075
  datum |V_1| = 719, |V_2| = 10 by direct enumeration and the
  m-dual, agreeing. ~0.4 s; exit 0 = green.
tags: []
sources: []
created: 2026-07-31T09:15:00Z
updated: 2026-07-31T09:15:00Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/periodic_conductor_order_import/evidence

[[g2_divergence/L568_coset_minimum_reduction/leads/periodic_conductor_order_import/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/periodic_conductor_order_import/evidence/main.py|main.py]]: the whole gate — legs (1)–(4) as listed in its docstring, exit
0 = green (~0.4 s).

***

One runnable leg, standard library, exact integers only, no
third-party dependency.

`main.py` (~0.4 s): **(1)** the display repair — for every primitive
supercritical pattern of periods 2–12 with `M_π > 1` (689 patterns),
the exact-integer inequality `2^{Δ·S} > M_π^L`, which is equivalent
to the power form's right side `2^Δ·M_π^{Δ/S}` exceeding `M_π`, hence
exceeding `φ(M_π) ≥ ord_{M_π}(2^S)` — the power-form demand is
unsatisfiable; **(2)** the 14-row calibration table re-certified from
scratch: pattern geometry (`Δ`, `S`, `F`, `C_π`, `G`, `M_π`,
`h = gcd(Δ,S)`) recomputed from the pattern; each row's factorization
verified by multiply-back and deterministic Miller–Rabin primality;
`ord_M(2^S)` certified by power-check plus prime-divisor minimality;
`index = φ(M)/ord` from the verified factorization; the coarse
minimum `min_k 2^{kΔ}·⌈M/2^{kS}⌉` recomputed with its criterion flag
(T iff coarse < ord); the all-`r` phase-cover flag recomputed
(`r ≤ 1 + v_3(S)` decides every `r`, since `ord_{M·3^r}(2)`
stabilizes there); **(3)** the closed form
`min_k 2^{kΔ}·⌈M/2^{kS}⌉ = 2^Δ·⌈M/2^S⌉` asserted on every row;
**(4)** the 46075 calibration datum —
`coarse 2048 > ord 720 > |V_1| = 719` and `|V_2| = 10` — with each
count computed two ways, direct word enumeration and the m-dual
`#{m ≥ 1 : ⌊m·2^{kS}/q⌋ allowed}`, asserted equal.

Printed output of a green run, whole:

```
PASS leg 1 (display repair): 2^(Delta*S) > M_pi^L at all 689 primitive supercritical patterns of periods 2..12 with M_pi > 1 -- the power-form right side exceeds M_pi > phi(M_pi) >= ord everywhere
PASS leg 2 (calibration table): 14 rows -- factorizations (multiply-back + Miller-Rabin), orders (power check + prime-divisor minimality), indices, coarse minima + flags, all-r phase flags all certified
PASS leg 3 (closed form): min_k 2^(k*Delta)*ceil(M/2^(k*S)) = 2^Delta*ceil(M/2^S) on every row
PASS leg 4 (46075 datum): coarse 2048 > ord 720 > |V_1| = 719, |V_2| = 10; direct enumeration == m-dual at k = 1 and k = 2
periodic-conductor order import evidence: ALL LEGS GREEN
```

Exit code 0. The wider sweeps quoted by the lead — the
61,003-pattern defect sweep through period 20, the period-15–31
phase census, and the period-20 projection-capacity tables — exceed
this bounded gate; their definitions on the lead are exact and
re-runnable, and their totals are recorded there as computational
evidence, not re-run here.
