# Lot (a) independent audit harness

This harness audits the frozen bytes at
`d89c1ec9aba791c8e7fdc355204e46a030fc7fde`. Verdict-bearing arithmetic in
`independent_arithmetic.py` uses only Python integers and
`fractions.Fraction`; no floating-point value decides a check. Both programs
are standard-library-only and have explicit finite loop/timeout bounds.

Run from the repository root:

```sh
python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_a/independent_arithmetic.py
python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_a/evidence_gate_attack.py
```

The first leg is structurally disjoint from the author's arithmetic route.
The author finds the exponent boundary by direct giant-power comparisons and
computes the infinite ledger tail by a rational closed form (with a second
closed-form identity). This leg instead walks successive exact powers of the
Chernoff ratio and sums tail terms forward by a coefficient recurrence,
certifying the uncomputed remainder with a geometric ratio bound. Thus it
cannot share a closed-form transcription/subtraction error with the author.

Failing inputs are explicit:

- the exponent boundary leg goes red if `q=138` passes or `q=139` fails;
- the sharp tail leg goes red if its certified upper enclosure reaches
  `343000000`;
- the boundary sensitivity leg goes red if the looser `278/279` rational
  bracket still lies below `343000000` (it does not);
- the conservative-recomputation leg goes red if
  `2*277**140 < 278**140` or its resulting enclosure reaches the bound;
- the evidence-gate attack goes red unless the pinned driver both exits zero
  and prints its own `all_probes_agree: false` value.

The second program obtains the target script with `git show <pin>:<path>` and
runs that committed byte stream in a temporary directory. It never reads the
working-tree copy of the mathematical artifact.

