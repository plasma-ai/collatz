# Lot 7 independent remint-pair audit

From the repository root, after extracting pinned commit `e6870cdc` into the
node-local `tmp/frozen_87_3` tree:

```sh
.fractal/main.collatz.verify_repair_regrade/tmp/venv_py313/bin/python \
  .fractal/main.collatz.verify_repair_regrade/harness/lot7/verify.py \
  --l583 .fractal/main.collatz.verify_repair_regrade/tmp/frozen_87_3/math/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index.md \
  --l584 .fractal/main.collatz.verify_repair_regrade/tmp/frozen_87_3/math/g2_divergence/z/L584_canonical_word_values_form_all_scale/_index.md \
  --evidence .fractal/main.collatz.verify_repair_regrade/tmp/frozen_87_3/math/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence \
  --ledger .fractal/main.collatz.verify_repair_regrade/tmp/frozen_87_3/math/lemmas.md
```

The four printed red inputs are deliberately false acceptance requirements;
append each one separately and require exit 1.

Fresh mutation audit:

```sh
.fractal/main.collatz.verify_repair_regrade/tmp/venv_py313/bin/python \
  .fractal/main.collatz.verify_repair_regrade/harness/lot7/mutation_teeth.py \
  --python .fractal/main.collatz.verify_repair_regrade/tmp/venv_py313/bin/python \
  --evidence .fractal/main.collatz.verify_repair_regrade/tmp/frozen_87_3/math/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence
```
