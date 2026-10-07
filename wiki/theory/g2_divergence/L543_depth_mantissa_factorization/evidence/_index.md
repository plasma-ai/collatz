---
name: theory/g2_divergence/L543_depth_mantissa_factorization/evidence
desc: |
  Exact-integer checks for L543: depth--mantissa factorization,
  high-scale expulsion, in-block supply death, Syracuse-word
  realizer classes with the modulus-2^E off-by-one control, and
  the per-block realizer supply ceiling max(1, 2^(j-E-l)).
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-10-07T22:39:47Z
---

# theory/g2_divergence/L543_depth_mantissa_factorization/evidence

[[theory/g2_divergence/L543_depth_mantissa_factorization/_index|..]]

[[theory/g2_divergence/L543_depth_mantissa_factorization/evidence/main.py|main.py]]: ...

***

`main.py` uses Python integers and the shared `tools` evidence harness.
`--quick` checks every distinct pair of positive odd integers below \(2^{11}\)
and every in-block odd pair through \(B_{10}\); the default extends those
bounds to \(2^{13}\) and \(B_{12}\).  Both modes enumerate all 1,023 positive
Syracuse-letter words of total budget at most 10 and every odd arrival class
modulo \(2^l\), \(1\le l\le4\), and both check the per-block realizer supply
bound \(\max(1,2^{j-E-l})\) for every word through \(E=8\), every arrival
class through scale \(3\), and every block through \(B_{13}\), with the count
of rows that attain the bound printed so the fence is visibly tight.

```sh
python evidence/main.py --quick
python evidence/main.py
```

Expected runtime is seconds.  Exit 0 means the stated finite checks pass.  A
negative control records that “fills one class modulo \(2^E\)” is false for
the word \((1)\); the script verifies the precise equality modulo
\(2^{E+1}\) and the quoted containment modulo \(2^E\).  The executable, not
saved output, is the evidence, and no finite run warrants the recorded
germ-schedule bookkeeping beyond the card's clauses.
