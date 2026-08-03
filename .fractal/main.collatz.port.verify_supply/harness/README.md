# Independent supply-docket harness

This is the verifier's runnable, exact-arithmetic attack harness for docket
components D1--D4 at pin
`9818ec89463d2e2796cc35b5d878cdad6de4158e`.

## Re-run

From the repository root, create the required scratch-only environment and run
the single exit-bound entry point:

```sh
python3 -m venv .fractal/main.collatz.port.verify_supply/tmp/venv
.fractal/main.collatz.port.verify_supply/tmp/venv/bin/python -m pip install \
  'sympy==1.14.0' 'mpmath==1.3.0'
nice -n 15 .fractal/main.collatz.port.verify_supply/tmp/venv/bin/python \
  .fractal/main.collatz.port.verify_supply/harness/run_all.py
```

`run_all.py` prints `PASS` or `FAIL` for every docket component and exits zero
only when all four computational/audit legs pass.  It regenerates
`harness/last_results.json`; that committed-style output has no evidentiary
weight until the command above is rerun and its printed artifact inspected.

## Arithmetic discipline

Every decision is made with Python integers, exact modular arithmetic, or an
integer comparison.  Factorizations are certified by prime tests and
multiply-back.  No floating-point or `log2(3)` value decides a sign, threshold,
sheet, read, count, orbit, or verdict; sign sites compare `3**K` with `2**A`.
Every bounded routine raises on exhaustion rather than returning a cap artifact.

## Structurally disjoint reproduction legs

| subject | author's route | verifier's route | disjoint bug class |
|---|---|---|---|
| D1 carries/reads | iterated carry recurrence over exhaustive state sweeps | closed modular inverse `B_h = b*2**(-h) mod D`, plus a symbolic valuation derivation | no recurrence state or update parity is shared |
| D2 count 1968 | enumeration of all 12-bit heads | finite-state transfer DP with an absorbing low tail | automaton transition/counting primitive versus per-head classification |
| D2/D3 sheets | embedded factor tables and a bespoke Pohlig--Hellman/CRT implementation | fresh `factorint` certificates, SymPy prime-power `discrete_log`, and a separately coded generalized-CRT compatibility criterion | neither factor data nor discrete-log implementation is shared |
| D3 all visits | direct orbit walking | direct orbit walking is unavoidable because the claim quantifies over actual visits; every visit's read is nevertheless evaluated by the disjoint modular-inverse route | orbit traversal is shared in kind, but the read oracle is not |

Mutation inputs are executable: coefficient 128 kills the D1 boundary leg;
gap bound 7 and a gap-5 automaton kill D2; designated-only counting kills D3;
and omitting the all-zero cylinder leaves D4's power-of-two case uncovered.
