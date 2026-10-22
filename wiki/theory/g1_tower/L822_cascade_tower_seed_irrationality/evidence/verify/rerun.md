---
name: theory/g1_tower/L822_cascade_tower_seed_irrationality/evidence/verify/rerun
desc: |
  Ordinary-clone finite replay and independent failure controls for the exact reviewed L822 evidence.
tags: []
sources: []
created: 2026-10-20T17:07:55Z
updated: 2026-10-20T17:44:40Z
---

# theory/g1_tower/L822_cascade_tower_seed_irrationality/evidence/verify/rerun

Use the clone's already prepared interpreter. Set `review` to the retained
directory below and run from that directory:

```sh
review=wiki/theory/g1_tower/L822_cascade_tower_seed_irrationality/evidence/assets/verification_2026_10_20/review
```

Set `PYTHON` to the clone's interpreter and change into that directory:

```sh
PYTHON="$PWD/.venv/bin/python"
cd "$review"
```

The [retained rerun document](../assets/verification_2026_10_20/review/RERUN.md)
gives the complete portable recipe. Its cold-import controls are:

```sh
"$PYTHON" -I checks/harness_control.py --pass
"$PYTHON" -I checks/harness_control.py
"$PYTHON" -I -O checks/harness_control.py
```

Expected exit codes are respectively **0, 1, 1**. The control imports only
the retained frozen runtime and tests Boolean failure signaling, not a
mutated cascade. Set `PYTHON` to the prepared interpreter before changing
directory; it must continue to resolve from the retained review directory.

For the exact author entry, run from that review directory:

```sh
"$PYTHON" -I - <<'PY'
from pathlib import Path
import runpy
import sys
review = Path.cwd().resolve()
helper = runpy.run_path(str(review / "checks/harness_control.py"))
entry = review / "assets/subject/evidence/main.py"
helper["isolate"](
    review / "assets/runtime",
    review / "assets/runtime_manifest.json",
    (entry,),
)
sys.argv = [str(entry)]
runpy.run_path(str(entry), run_name="__main__")
PY
```

Expected finite result: exit zero and the same 15 check labels.
Appending `"--quick"` to `sys.argv` selects the identical domain; adding
`-O` to the interpreter tests optimized execution. The domain is 128
compressed blocks, nine literal blocks with 40302 letters and 55 runs,
and telescope precision 16384 bits. The retained finite-controls account
distinguishes executed mutations from inspected counterconditions and
denies independent proof weight to redundant ordering predicates.

The portable recipe was not executed verbatim during the sealed review or
grade. Those examinations ran the exact entry and runtime through their
then-authorized frozen launchers. Their observed outcomes do not turn this
relocated recipe into a historical execution; a later integrator records
its own result. The infinite conclusion rests on the mathematical argument
and published theorem, not the finite count or any stored PASS string.
