# Ratio-corridor independent audit harness

Run from the worktree root:

```sh
python3 -m venv \
  .fractal/main.collatz.verify_ratio_corridor2/tmp/venv
PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 timeout 90s \
  "$PWD/.fractal/main.collatz.verify_ratio_corridor2/tmp/venv/bin/python" \
  .fractal/main.collatz.verify_ratio_corridor2/harness/ratio_corridor_audit.py
```

The script uses only Python integers and `fractions.Fraction`. It has six
assertion-bearing legs. Each leg's docstring names the input that would make
it fail, and `main()` refuses a leg without that contract.

The recorded run used Python 3.13.12. There are no third-party dependencies;
the scratch virtual environment isolates the standard-library interpreter and
is intentionally not part of the keeper artifact.

The route is structurally disjoint from the frozen checker in the
verdict-bearing components: it constructs the cylinder residue one parity bit
at a time and compares that with block compression only afterward; enumerates
finite corridor schedules backward from their terminal depth; computes the H1
predicate by suffix maxima at every word position; performs bounded-height
rational reconstruction; and constructs the two endpoint failures directly.
The frozen checker instead uses forward Fibonacci and rounded rational-power
tables together with the already-compressed formulas. The two scripts do share
ordinary exact integer/Fraction primitives; agreement is not claimed to make
either script a proof of the quantified theorem.

Bounds printed by the script are part of its scope. In particular, the
rational hunt excludes only numerators of absolute value at most 4096 and odd
denominators at most 31 at 192-bit precision. The quantified warrant is the
human derivation in `REPORT.md`, not this finite hunt.
