# Lot 2 disjoint reproduction

Run from the repository root:

```sh
.fractal/main.collatz.verify_df_bridge2/tmp/venv/bin/python \
  .fractal/main.collatz.verify_df_bridge2/harness/lot2/reproduce.py \
  --kmax 512 --cycle-windows 64
```

The author's bounded seed sweep uses the carry/prefix machinery on seeds
`1..128`.  This leg uses direct integer dynamics on the parameterized family
`M=2^k`, up to 513-bit seeds, and the cylinder-bijection consequence that an
honest representative below `2^t` is already the least representative.  It
does not evolve `C_n`, invert `3^O` modulo `2^n`, or reuse either author engine.

Failing input: add `--perturb-representative`; the deliberately wrong next
representative creates nonzero packets and must make the zero-lift predicates
disagree.

