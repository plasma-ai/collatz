---
name: theory/g0_cycles/L2827_minus_linked_period_minima/_proof
desc: "Literal witnesses and exact minimum budgets prove the five native least-period assertions."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L2827_minus_linked_period_minima/_proof

***

For a positive exponent word w=(e_0,...,e_(K-1)), let

    C(w)=sum_i 3^(K-1-i) 2^(e_0+...+e_(i-1)),
    D(w)=2^(sum w)-3^K.

The composed map at forcing d is (3^K x+dC(w))/2^(sum w).
Its fixed anchor is dC(w)/D(w). The evidence reconstructs this anchor,
checks every positive odd phase and literal valuation, returns to the
anchor, and checks that all K phases differ. It also verifies
D(w)/gcd(D(w),C(w))=d, so d is the reduced native conductor, not a
larger map forcing containing a scaled copy.

The exact words are the arrays in
[minus_sources.json](../../../research/g0_cycles/nonaffine_words/native_traces/evidence/assets/minus_sources.json).
The first four can also be written as strings of single-digit exponents:

| d | word | (K,A) | minimum |
|---|---|---|---|
| 59 | 111313 | (6,10) | 181 |
| 499 | 1111112224 | (10,16) | 5005 |
| 149 | 11121221113212111311221413 | (26,42) | 667 |
| 3607 | 1111312122122121132111221111211522 | (34,54) | 219913 |
| 1091 | the 82-entry array in the exact input | (82,130) | 77213 |

At every equal-count cut the evidence evaluates both half carries.
For the respective rows the minus-linked cut positions, indexed from
zero in the specified word, are

    (1,2,4,5),
    (4,9),
    (5,9,10,12,18,22,23,25),
    (1,6,7,8,15,18,23,24,25,32),
    (19,31,60,72).

No equal-count cut in any row has plus cancellation. Direct comparison
of each minimum with 3d proves the size condition.

## Complete shorter-period exclusion

For k>=1 put a_k=bit_length(3^k), the least a with 2^a>3^k,
and let beta_k be the least positive integer b for which

    (3b+1)^k < 2^(a_k) b^k.

All comparisons and searches for beta_k use integers. If an integer
cycle at forcing d has period k and minimum n, multiplication of its
literal rows gives

    2^A = product_i (3+d/x_i) <= (3+d/n)^k.

Since A>=a_k, the displayed strict inequality forces n<d beta_k.
Thus all cycles of period below K have minimum below the following
exact bounds:

| d | max_(k<K) beta_k | strict minimum bound |
|---|---:|---:|
| 59 | 32 | 1888 |
| 499 | 32 | 15968 |
| 149 | 147 | 21903 |
| 3607 | 387 | 1395909 |
| 1091 | 1193 | 1301563 |

Enumerate every odd n below the bound, omitting multiples of three.
A cycle has no phase divisible by three because 3 does not divide d.
Follow the exact map for at most K-1 odd steps; a drop below n proves
that n is not its minimum, and a return gives the primitive period.
The only returns of period below K are x=d with exponent 2.

The evidence accelerates this enumeration with an exact prefix sieve.
A shortcut prefix at unit forcing has state (3^j z+C)/2^s and one
initial parity residue modulo 2^(s+1). At forcing d its residue is
multiplied by d, which permutes odd residue classes. Whenever 3^j<2^s,
remaining above the proposed minimum n requires

    n <= dC/(2^s-3^j).

Each leaf uses the smallest of these prefix ceilings. A discarded n
has an actual prefix below n and cannot be a cycle minimum. Every
survivor is followed afresh with arbitrary-precision integers. A cycle
minimum cannot drop even at an intermediate even phase, since further
halving would give a smaller odd phase. This pays completeness of the
sieve; direct unsieved scans and the known forcing-251 period-40 cycle
are additional checks, not replacements for that argument.

There is no logarithmic-form hypothesis, probabilistic estimate, or
assumption of ordinary integrality in this finite proof.
