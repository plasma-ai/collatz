# L584 kill-audit harness

This standard-library-only exact-integer leg audits the displayed-window
consequence on L584's frozen card at pin
`bfee10d38d829b5326df0e757213070aea9bde8d`.

Exact rerun from the repository root:

```sh
python3 .fractal/main.collatz.verify_kill_spotaudit/harness/l584/kill_audit.py \
  --repo .
```

Named failing input:

```sh
python3 .fractal/main.collatz.verify_kill_spotaudit/harness/l584/kill_audit.py \
  --repo . --mutation repair-windows
```

`repair-windows` replaces the displayed numerators
`312/2672/126792` by the exact
\(\Lambda=230/2105/101013\) values and replaces the displayed baselines by
\(N=82/567/25779\). It must print failures at
`displayed_windows_are_lambda_plus_n`,
`displayed_windows_are_not_lambda`, and
`displayed_baselines_are_n_plus_one`, followed by `RESULT FAIL`.

A second named failing input changes the map/clock test input:

```sh
python3 .fractal/main.collatz.verify_kill_spotaudit/harness/l584/kill_audit.py \
  --repo . --mutation swap-clock
```

It must print `FAIL map_and_clock_fence` and `RESULT FAIL`.

The steward's carrier generates an exact mechanical word, enumerates complete
finite factor languages, checks every affine carry through its bounded domain,
and reverse-solves parity residues. This leg instead performs only direct
integer substitution into the frozen definitions of \(N\) and \(\Lambda\).
It therefore cannot share the steward route's word-generation,
factor-enumeration, carry, or reverse-residue bug classes.
