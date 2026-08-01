# Lot (b) independent boundary harness

This verifier leg uses exact `int` and `fractions.Fraction` arithmetic only.
It is structurally disjoint from the frozen author gates: those enumerate
heads forward beginning at bit length 3, whereas this leg follows the omitted
closed-form boundary trace `h=1`, `ell=1` and represents the cut at
`beta=1` rationally.  It does not import or line-port author code.

Rerun from the repository root:

```sh
python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_b/beta_one_counterexample.py
```

Exit 0 means that the exact legal trace was reconstructed and independently
refuted the named frozen clauses.  Any missing equality or counterexample
condition exits nonzero.  The leg's explicit discrimination tooth is:

```sh
python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_b/beta_one_counterexample.py --tamper-y2 11
```

That named false event state must exit 1 because the exact companion backstep
gives `y_2=13`; a gate that still passed would be decorative.
