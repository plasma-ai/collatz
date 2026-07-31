# Lot 6 independent verification

Run from the workspace root with the explicit frozen inputs:

```sh
.fractal/main.collatz.verify_repair_regrade/tmp/venv_py313/bin/python \
  .fractal/main.collatz.verify_repair_regrade/harness/lot6/verify.py \
  --frozen-firing-window \
  .fractal/main.collatz.verify_repair_regrade/tmp/frozen_87_3/math/spine_potential/L528_g2_prime_top_density_kill/leads/mechanism_reach_ceiling/evidence/firing_window.py

.fractal/main.collatz.verify_repair_regrade/tmp/venv_py313/bin/python \
  .fractal/main.collatz.verify_repair_regrade/harness/lot6/mutation_teeth.py \
  --evidence-dir \
  .fractal/main.collatz.verify_repair_regrade/tmp/frozen_87_3/math/spine_potential/L528_g2_prime_top_density_kill/leads/mechanism_reach_ceiling/evidence \
  --python \
  .fractal/main.collatz.verify_repair_regrade/tmp/venv_py313/bin/python
```

The core leg uses exact integers and `Fraction`; it never imports frozen code.
The mutation leg runs altered scratch copies of all three frozen executables.
