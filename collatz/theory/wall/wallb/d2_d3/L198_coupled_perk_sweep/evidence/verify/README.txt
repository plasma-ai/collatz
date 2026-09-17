# verify_l198 attack harness

Independent attack and verification harness for the whole-row
verification of L198 at pin `9c3fef71fe7d43a7af769ad3548a15c6e2575d9d`
(branch `presail.collatz.wallb`, claim directory
`math/wall/wallb/d2_d3/L198_coupled_perk_sweep/`).

Rerun everything from a clean clone of this repo:

```sh
bash collatz/theory/wall/wallb/d2_d3/L198_coupled_perk_sweep/evidence/verify/run_all.sh
```

Exit 0 iff every leg passes. Requires `python3` and `tar` on PATH. The
retained pip-install step needs its declared dependencies and build
backend available from an index, cache or offline wheelhouse. Individual
legs run directly (`python3 legN_*.py`); each leg
prints per-check PASS/FAIL lines and exits nonzero on any failure.

**Exact-arithmetic discipline.** Every leg is Python
arbitrary-precision integer arithmetic only — no floats on any
claim-bearing path; logarithmic comparisons are integer power
comparisons (e.g. the bound v <= 2 + log2(K+1) is checked as
2^v <= 4(K+1)); 2-adic valuations are computed by repeated division.

**Legs.**

- `leg1_closedform_by_K.py` — the structurally disjoint reproduction.
  Enumerates BY K (the author scans t), derives traversing anchors
  from the definitional fiber inequalities solved at the boundaries
  (the author searches k(x) by a while loop), and generates every
  window quantity from the closed form x_j = 3^j 2^(t-j) - 1 with the
  per-step integer identity multiplied out (the author iterates the
  map). Different enumeration direction AND different generation
  primitive: no shared bug class with the author's route.
- `leg2_simulation_scan.py` — exhaustive t-scan (t <= 60) with direct
  orbit simulation and a third schedule primitive
  (bit_length + integer division). Cross-checks leg 1's route; the
  two agree with the statement independently.
- `leg3_lte_firstprinciples.py` — LTE closed forms by direct valuation
  to j = 3000 (author: 200) and the statement's symbolic-beyond bound
  in exact integer form, with the tight cases K+1 = 2^s confirmed to
  bite.
- `leg4_survival_cone.py` — the c = 1 survival clause: both interior
  points checked against every constraint of the L301(ii) cone
  (alpha = 0, B1 >= 0, B0 >= 0; given B1 = 0 also beta_{x-1} <= 0,
  beta_{3x+1} <= 0), Delta R <= -1 along the coupled sequence to
  K = 2000, and the domination clause on adversarial weight families
  (B1 in {1,2,5}, other betas at the worst admissible sign +1, gamma
  budget 8) with the explicit n0 computed and asserted.
- leg 5 (inside `run_all.sh`) — the author's evidence rerun VERBATIM
  from committed bytes preserved in `../assets/frozen_author_rerun/`
  (author program + tools import closure and installation metadata)
  into an isolated venv. The manifest records the original paths and
  Git blobs at the pin; the old Git object is not needed.

**No leg is decoration.** `run_all.sh` re-runs legs 1-4 under
`MUTATE=1`, which flips one expected constant per leg (wrong traversal
set; wrong endpoint depth; tightened LTE bound; sign-flipped interior
point); each mutated leg must exit nonzero or run_all fails. Each
leg's docstring names the concrete failing inputs it would catch.
