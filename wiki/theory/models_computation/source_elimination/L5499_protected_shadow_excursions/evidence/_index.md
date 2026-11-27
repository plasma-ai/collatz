---
name: theory/models_computation/source_elimination/L5499_protected_shadow_excursions/evidence
desc: "Exact mixed words, original congruences, all nine companion formulas and the complete finite exceptions to the even-run comparison."
tags: []
sources: []
created: 2026-10-27T13:42:00Z
updated: 2026-10-27T13:56:27Z
---

# theory/models_computation/source_elimination/L5499_protected_shadow_excursions/evidence

[[theory/models_computation/source_elimination/L5499_protected_shadow_excursions/_index|..]]

[[theory/models_computation/source_elimination/L5499_protected_shadow_excursions/evidence/main.py|main.py]]: ...

***

The [entry point](main.py) uses Python integers and exact fractions.
It imports the retained L5498 phase helper by repository-relative path.
From the repository root, run:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5499_protected_shadow_excursions/evidence/main.py

The full deterministic check takes seconds and less than1 GiB. It
checks the whole q=6 word identity and native guard, positive integral
calibrations and an actual exponent lift; the two return identities,
four valuation-reset lengths and all eleven maximal X exits; every
mixed word of length at most five and four twenty-letter macro words;
their positive full-prefix mergers and actual original congruences;
and the old companion at all nine exits for q=3,4,5,6,12 and
three shadow lengths in each case.

For the unbounded even-run comparison it checks the nine analytic
base inequalities, all short source-center prefixes, and every one
of the21 exceptional words at q=4,r=5..11. The latter checks
include every prefix inequality and the final two-cycle continuation.
It also runs positive even-run calibrations at four r values per
mode, h=0,1,2,6,7,10,19,53,140 and three candidate odd residuals,
keeping only integral source inputs. Three additional guards verify
actual original lifts of the even-run construction. The successive
switch to (V+1,V,6561V+1) has full native prefixes, three positive
calibrations and an actual original lift. All four complete native
control cycles are retained.

[The exact inputs](assets/excursions.json) contain the q=6 word,
three mixed original guards, three even-run original guards, all21
exceptional old-center words, the successive-switch words and guard,
and the complete controls. A cached successful run is not evidence;
run the entry point to check them.

The [owning proof](../_proof.md) supplies the universal cylinder
arguments, induction in r and positivity estimate for every even-run
length. Finite calibrations are not extrapolated to arbitrary h or
to a global source selector. No independent verification tier is
asserted, and no original mass is removed by a protected checkpoint.
