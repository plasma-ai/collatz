---
name: theory/g0_cycles/L2881_cancelled_cut_nonclosure_witnesses
desc: |
  Common-gcd cancellation strengthens the necessary segment-cut test,
  but two explicit prime-conductor nonintegral words pass every cut,
  including a one-defect circuit word inside L717.
tags: []
sources: []
id: L2881
statement: |
  For positive exponent words, let rho and Delta be the numerator and
  conductor defined in L2880. At each cyclic cut w=uv, the original
  ordinary-closure test compares gcd(rho(u),|Delta|) with
  gcd(rho(v),|Delta|), rejecting unequal gcds; if both are 1 it
  compares (rho(u)*rho(v)||Delta|) with
  (-3^{K(v)}*2^{A(u)}||Delta|), rejecting unequal Jacobi symbols.
  When both gcds equal g>1, cancelling g from both segment numerators
  and replacing the modulus by |Delta|/g gives another necessary
  unit-symbol test. This strengthened test rejects the ordinary word
  (1,1,2,4,3), with rho=475 and Delta=1805, although all ten original
  cuts pass. It is still not sufficient for ordinary integrality:
  (1,3,1,4,3), rho=887, Delta=3853, and (1,1,1,8,10), rho=2243,
  Delta=2096909, have prime positive conductors, pass all ten cyclic
  cuts with both segment gcds equal to 1, and satisfy Delta not
  dividing rho. Thus cancellation leaves both passing words unchanged.
status: proved
tier: 0
depends_on: [L2880]
created: 2026-10-27T15:08:20Z
updated: 2026-10-27T15:08:20Z
---

# theory/g0_cycles/L2881_cancelled_cut_nonclosure_witnesses

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2881_cancelled_cut_nonclosure_witnesses/_proof|_proof]]: Soundness of common-gcd cancellation, a strict improvement at conductor
1805, and two prime-conductor counterexamples to cut characterization.

[[theory/g0_cycles/L2881_cancelled_cut_nonclosure_witnesses/evidence/_index|evidence/]]: Exact witness replay, trial-division primality, all ten chords, the
saturation repair, and native-forcing controls.

***

**Statement.** Cancelling equal nonunit segment gcds is a sound
strengthening of the cut test. The three words in the statement show
both a strict improvement and its exact failure to characterize closure.
The [proof](_proof.md) explains the cancellation and the finite witnesses.

**Dependency role.** [[theory/g0_cycles/L2880_fixed_block_cut_compression/_index|L2880
supplies the segment-cut congruence and its unit Jacobi consequence]].
Its fixed-block compression is not needed for these finite witnesses.

**Standing.** Proved, tier 0: author-recorded argument and direct exact
checks, without independent verification or Lean. The conductors 3853
and 2096909 are checked prime by trial division. Every unordered pair
of distinct vertices is tested, including both segment gcds. There is
no inference from an incomplete chord sample.

**Integrality.** Full conductor divisibility is necessary for a cycle of
one ordinary positive integer. The two witnesses satisfy the symbol
conditions and fail that divisibility. They are not ordinary cycles.
For native forcing c, the necessary modulus is
|Delta|/gcd(c,Delta): the word (1,1,2,4,3) remains the genuine positive
3x+19 cycle through 5 under that modulus, including cancellation.

The second prime-conductor witness is in the parameter domain of
[[theory/g0_cycles/L717_one_defect_uck_exclusion/_index|L717's one-defect
circuit family]], with m=2,k=1,h=9,k'=4,h'=7 and C' first.
It therefore refutes the stronger demand that every nonintegral word
in that family have a rejecting original or cancelled-gcd chord.
It does not refute ordinary-cycle exclusion, an additional
ordinary-source restriction, or a different cut observable.

The supporting calculation also separates odd-exponent-radical
saturation from the full test. The word (1,2,3,2) has Delta=175,
rho=133, and odd-exponent radical 7 dividing rho. Its unit cuts obey
the symbol law, but one degenerate cut has unequal gcds 1 and 5.
Radical saturation alone guarantees unit bits, not every gcd test.

**How to verify.** From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2881_cancelled_cut_nonclosure_witnesses/evidence/main.py
```

The [evidence index](evidence/_index.md) describes this short witness
check and the shared implementation. The broader bounded searches
remain with L2880 and are not necessary for these counterexamples.

## Roadmap

The finite witnesses and cancellation implication have no remaining
gap at author-recorded standing. Any general supplier of rejecting
cuts needs an additional condition or observable that addresses the
prime-conductor passes; cancellation alone cannot do so.
