# Saturation-ledger v1 semantic correction

The first side-leg run reported 122 apparent failures of

```
hops <= (1.585 D-K)/3+4.
```

They do **not** falsify the registered saturation bound.  The v1 code counted
all depth-2 rail hops until the later fire/rail termination, whereas the
operator definition deletes only the class `phi>=K`: “exit” means the first
child with `phi<K`.  Subtracting K in the displayed bound makes this semantic
distinction explicit.

Example v1 witness: `K=16,D=19,phi=29` took nine hops to the rail end but
only five hops to leave `phi>=16`.  The registered bound is 8.705.

The v1 artifacts are retained as
`v1_saturation_ledger_wrong_exit.json`,
`v1_side_legs_verdict_wrong_exit.json`, and
`v1_side_legs_wrong_exit.{out,time}`.  The corrected code separately checks
the full-ride formula and the saturation-exit formula, applying the
registered bound only to the latter.

