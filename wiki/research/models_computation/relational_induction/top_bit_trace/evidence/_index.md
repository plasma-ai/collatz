---
name: research/models_computation/relational_induction/top_bit_trace/evidence
desc: "Rerunnable exact top-bit identities, complete finite B2 domains, full original-source fixtures, native controls and post-prefix rank counterexamples."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:41:11Z
---

# research/models_computation/relational_induction/top_bit_trace/evidence

[[research/models_computation/relational_induction/top_bit_trace/_index|..]]

[[research/models_computation/relational_induction/top_bit_trace/evidence/main.py|main.py]]: ...

***

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/top_bit_trace/evidence/main.py
```

The default is the complete finite domain below. It uses standard-library
integer arithmetic and compact arrays, tools.Checker and evidence_parser.
All inputs are exact formulas and small parameter tuples in util/;
there are no scratch imports, success caches, downloaded data, or output
files. Every failed check exits nonzero, including under Python -O.
Allow several minutes on one CPU and less than 4 GiB of memory.

## Complete default domain

- Every odd 3<=n<2^14: literal three-path prefix, signs, carry
  difference, descent transfer, and independent literal versus accelerated
  first descent. Head-one formulas are checked through b=256. Mersenne
  merger fixtures use L=2*3^(j-1), j=1,...,8.
- Every O/E word of lengths one through seven and every start 1<=x<=256:
  the displacement formula, all claimed native copies and the first
  failed copy. Zero displacement is retained as a native cycle.
- Every odd source n<2^24, with n=3 separated: exact first-descent
  runs and first-arrival head times are computed in increasing integer
  order. There are 367697 hard calls; all physically descend within
  two runs per original-head letter. The largest ratio is 15/9 at 27.
- Every odd head 3<=h<2^20 and every b(h)<b<sigma(h): 415473
  eligible children, up to 183 source bits, all passing physical descent
  within the budget. The observed hardness of all these children is not
  treated as a converse theorem.
- Every first-arrival certificate to 2 of length at most 60: enumerate
  the exact inverse tree, retaining even predecessor 2y and odd predecessor
  (2y-1)/3 when integral and greater than 2. Excluding 1 removes the
  base-cycle repetition. Determinism gives unique first-arrival depths.
  There are 6890 eligible children; all pass. The final level has
  28067940 heads, stored as unsigned 64-bit integers; every level-t
  head is at most 2^(t+1), so storage is exact in this domain.
- Each of E3, E11 and GE_bin: lengths 1,2,4,8,16,32 blocks, with all-zero,
  all-one and both alternating choice strings, deduplicated. This gives
  22 inputs per family. Each input is the least positive native residue,
  raised by one modulus when at most 1. All literal guards and the
  base/prefix/B2 closing test are checked. Maximum source lengths are
  96,352,224 bits respectively.
- Three full native source histories use V=OOOOEOOOEEE,
  B=EO V^5, P=OOEOOEEEOOEOEEEO and source word
  OOE V^r B^7 P O^s EOEE EE O^(next_s-2) E, with
  (r,s,next_s)=(37,10,100),(80,20,200),(150,100,500), and the native
  residue refined by n=0 modulo 9. Their true top-bit head clocks are
  5307,9963,17189. Every original source word, repeated-word count,
  source first descent, and full original-head carry identity is checked.
  No earlier companion is silently substituted for the top-bit head.
- All four post-prefix recharge instances in
  [[theory/models_computation/relational_induction/L8265_postprefix_center_recharge/evidence/_index|the exact witness table]]:
  the full native source prefix and complete original-head certificate
  are replayed, with exhaustive intersection checks. This includes the
  certified r=2 scalar-rank counterexample.
- Exact failed schedules at 7 and 27, the generic-head pair (27,5),
  reset-price head 57, compressed budgets and both moving-head scalar
  ranks; the first nine fixed-center pullbacks; control cycles for
  3x-1 and 5x+1, including the noncanonical but co-orbiting pair (13,5).
- Two hundred local backward terminals: s=2,...,6, with the first forty
  positive odd m of valuation v3(m)=s-1 satisfying the actual local
  guard k=2 modulo 9. The full source and companion terminal words,
  exact predecessor valuation and every admitted preceding local return
  are replayed. The discrete logarithm is computed modulo 3^40 and
  used only when the tested valuation is strictly below its precision.
  The largest tested backward chain has length two. These are local
  parameters without asserted earlier r,t provenance; payment below
  admitted preceding return parameters does not imply payment below
  an unknown earlier original. A terminal parameter itself need not pay:
  k=11 gives source endpoint 20 while its companion 32 reaches 2.

The first-descent accelerator skips increasing odd segments and computes
the first paying exponent inside a decreasing even segment exactly.
An exhausted finite cap or an unpaid budget is a failure. The default
tests the stronger physical-descent form on its three complete finite
domains; a failure would not by itself refute merger-allowing B2.

## Reduced and selected runs

`--quick` reduces the three census domains to sources below 2^16,
heads below 2^12, and certificate depth 30. It retains recharge r=1,2,
including the rank counterexample; all other checks are unchanged.
`--section prefix`, `recharge`, `fixtures`, or `census` selects that
documented part, with native controls always included. The default
`--section all` runs everything.

The two proved claim entry points delegate to their own prefix or
recharge section by paths resolved from __file__. No finite passing
domain proves B2, an infinite block exclusion, or Collatz convergence.
