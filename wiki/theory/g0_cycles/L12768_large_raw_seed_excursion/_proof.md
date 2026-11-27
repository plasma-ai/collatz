---
name: theory/g0_cycles/L12768_large_raw_seed_excursion/_proof
desc: "A complete binary source has all raw pair seeds above 35c and an actual strict subunit excursion."
tags: []
sources: []
created: 2026-10-29T17:29:38Z
updated: 2026-10-29T17:29:38Z
---

# theory/g0_cycles/L12768_large_raw_seed_excursion/_proof

***

The literal input is
`research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence/assets/mod12_word.json`, under the mathematics wiki.
Interchange the two specified letters before forming any cyclic numerator.
The exact replay reconstructs the full divisor, all numerators, their gcd,
and distinct native phases. It checks the stated counts and positivity.

Here is the finite reduction that makes the all-pairs assertion complete.
For two distinct cuts of a primitive binary word, let $f,p$ be their
maximal common future and past lengths, and let $s$ be the common future
sum. At the first unequal future letters the exact exponents are one and
two, so the odd states differ with 2-adic valuation one. Transport through
the shared future gives $v_2(N_j-N_i)=s+1$. At the first unequal past
letters the endpoints have different nonzero residues modulo three;
transport through the common past gives $v_3(N_j-N_i)=p$.
These facts use that $D,G,c$ are prime to six. The contiguous repeated
past and future give $f+p\le R$, where $R$ is the longest repeated cyclic
factor. Since $s\le2f$,

$$Q=2^{s+1}3^p\le2\cdot4^R.$$

The replay determines $R=46$. It sorts the exact numerator values and
checks all 418443 pairs whose numerical distance is below
$192D(2\cdot4^{46})$. Every omitted pair consequently has
$U_{ij}\ge192D$. The computed minimum is less than $36D$, so the
checked minimum is global over all 121687800 unordered pairs.
The two explicit differences and both rational endpoints are checked by
integer multiplication. No floating-point estimate decides an inequality.

Iterate the minimizing integer seed at its unchanged forcing $c=D$,
using the exact valuation of $3Y+c$ each time. The replay checks the
eleven exponents, each earlier state greater than $c$, the strict endpoint
interval, and the complete prefix identity

$$2^{23}Y_{11}=3^{11}Y_0+1860191c.$$

The composed word $131$ has numerator31 and divisor5. Its exact three-step
identity at $Y_5$ is therefore $5Y_5=31c-32(Y_8-Y_5)$.
All states are odd, so the difference is even; the asserted bounds are
checked on these exact states. This establishes a finite native example,
not a uniform selector. In an ordinary application a positive integer
cannot be below one, and an even integer of magnitude below two must
vanish. Those conditional consumers do not supply this excursion on
every hypothetical ordinary source.
