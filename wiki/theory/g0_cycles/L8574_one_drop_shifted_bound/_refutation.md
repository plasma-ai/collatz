---
name: theory/g0_cycles/L8574_one_drop_shifted_bound/_refutation
desc: "An exact positive rational source refutes the shifted ternary bound seven."
tags: []
sources: []
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# theory/g0_cycles/L8574_one_drop_shifted_bound/_refutation

***

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|source law, original members and recipe conventions]] apply throughout. Evidence filenames below are relative to [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|the shared evidence owner]]. All arithmetic and probability arguments have author standing only.

The deterministic UOD assertion v3(x_i+1)<=7 is false. The exact counterexample
is in evidence/assets/shifted_witness.json. It uses the upper convergent E/K at
continued-fraction index 339 (index zero is the initial integer part); K has
175 decimal digits, K=1 modulo four, and the resulting closing exponent is
k=1 modulo 486. Define M=(K-1)/4. The complete word is M-1 copies of 1113,
then 3111, then the closing exponent k. In particular its last two climb
blocks are 1113,3111, and its first three exponents are one.

The nine-row suffix consisting of those two blocks and the closing row sends
every 3-adic input to x0+1=243 modulo 729. Its dependence on that input has
valuation nine. More explicitly, for an incoming value y and Q=2^k,

    x0+1=(19683 y+54259+4096Q)/(4096Q).

Here Q=2 modulo 729 and 54259+8192=243*257, so the valuation is exactly five
independently of y. Thus v3(x0+1)=5 exactly. The initial three ones give
x3+1=(3/2)^3(x0+1), hence v3(x3+1)=8.

The period is not expanded. This is an explicitly specified finite word and
literal positive rational cycle, not a numerical limiting orbit. The verifier
evidence/util/shifted_value.py reads the full integers E,K from the witness,
proves gcd(E,K)=1, verifies that E/K is the claimed upper convergent, and
proves 0<E-K*log2(3)<1/K using exact rational enclosures. Those enclosures
sum 1024 terms of

    log((1+z)/(1-z))=2 sum_(j>=0) z^(2j+1)/(2j+1)

at z=1/3 and z=1/2, with the remaining geometric tail bounded explicitly.
It uses no floating arithmetic and no expansion of the astronomical orbit.
The modular suffix calculation is exact. Candidate generation by MPFR is
not the verification leg. The word has total exponent E and length K, so
the ordinary literal-source construction supplies its positive states and
primitive period.

The false bound does not refute UOD, the all-height supplier barrier, or LT.
LT3 pays for large shifted ternary valuations instead of bounding them by
seven. A uniform deterministic bound of some other size is not asserted or
refuted by this one witness.
