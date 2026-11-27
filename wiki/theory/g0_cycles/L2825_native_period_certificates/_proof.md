---
name: theory/g0_cycles/L2825_native_period_certificates/_proof
desc: "Three explicit primitive native cycles admit no shorter nonconstant cycle at their forcing, with a bounded prime-power extension for the period-41 example."
tags: []
sources: []
created: 2026-10-28T23:34:10Z
updated: 2026-10-28T23:34:10Z
---

# theory/g0_cycles/L2825_native_period_certificates/_proof

***

## Three exact period-minimal native witnesses

For a positive word w of counts (K,A), put

    C(w)=sum_i 3^(K-1-i)2^(sum_(j<i)w_j),
    D(w)=2^A-3^K, q(w)=D(w)/gcd(D(w),C(w)).

The full words are exact inputs at
`wiki/research/g0_cycles/nonaffine_words/source_constraints/evidence/assets/native_words.json`.
Each is a primitive word on {1,2,3}, with coprime counts. The checker
reconstructs q, every positive native integer phase, the exact odd
valuations and the return, rather than accepting the saved extrema.

| (K,A) | Full native conductor | Strict ordinary minimum bound for k<K | Determinant comparisons |
|---|---|---:|---:|
| (41,65) | 44835377399 | 387 | 28166 |
| (94,149) | 630121176195933246186135728118960889 | 1193 | 513057 |
| (306,485) | the 439-bit integer in the exact input | 27114 | 20411383 |

The 41-letter word is

    21121312122121113211222111312122113121212.

Its normalized minimum is 34474364567693/44835377399 and maximum
131095911613483/44835377399. The other exact extrema are checked
from their inputs. Their minima exceed 2181 and 56954, respectively.
No decimal or numerical logarithm enters an acceptance predicate.

Fix one of these q and suppose there were a positive nonconstant
integer cycle for 3x+q of primitive odd period 2<=k<K and clock a.
Its minimum is at least 1, so multiplying its k odd-edge equations gives

    3^k < 2^a <= (q+3)^k < 2^(k h), h=bit_length(q+3).

Thus bit_length(3^k)<=a<k h. The checker enumerates this entire
integer range. It multiplies 2^a-3^k modulo q in batches and checks
that each product has gcd 1 with q. Therefore every determinant in the
range is coprime to q, including every prime power of q.

The reduced unit denominator of a cycle divides both its determinant
and q. It must consequently be 1. Such a cycle would be ordinary.
For each 2<=k<K take a_min=bit_length(3^k). For the table's integer B,

    (3B+1)^k < 2^a_min B^k

is checked exactly for the entire period range. The product formula
then forces the ordinary minimum below B. Every odd start below B
is followed to 1. There is no such nonconstant ordinary cycle, and
hence no smaller nonconstant native cycle. Period one is constant
and is intentionally excluded. No same-period maximum exclusion follows.

## Prime-power extension and its exact boundary

For p=44835377399, exact trial division proves primality. The certificate is

    ord_p(2)=22417688699=7^3*953*68581,
    2^19137051330 = 3 (mod p).

The order factors are verified prime, the full order power equals 1,
and dividing the order by each prime factor gives a power different
from 1. Therefore p|2^a-3^k is equivalent to

    a = 19137051330*k (mod 22417688699).

For every 1<=k<41 let a_k be this residue in [0,ord_p(2)). Exact
integer arithmetic gives a_k>=36*446709*k, with the limiting ratio
at k=34, a_k=546772949.

Suppose a positive unit rational cycle has reduced denominator dividing
p^j, 1<=j<=446709, and primitive odd period k<41. If its denominator
contains p, its minimum is at least 1/p^j and its determinant must be
divisible by p. But

    2^a <= (3+p^j)^k < 2^(36 j k),

because p+3<2^36 and p^j+3<=(p+3)^j. This is incompatible with the
least positive residue a_k. If the denominator is 1, the ordinary
minimum certificate B=387 excludes every nonconstant period below 41.
This proves the bounded-power assertion, equivalently at forcing p^j.

The proposed extension to all clock exponents is false: p divides
2^15856413961-3^2. This is only a determinant congruence, not an
admitted two-cycle. The existence of a smaller nonconstant cycle at
some larger prime-power forcing remains open here; failure of this
certificate is not existence. No unbounded prime-power assertion is made.

## Scope and controls

The three native examples show that coprime counts and large normalized
minimum cannot by themselves guarantee a period decrease at unchanged
forcing. They are not half sources and do not refute the flexible
half-source question. The determinant and minimum-budget reasoning
retains the specific positive multiplier-three forcing. Applying an
ordinary lower bound to a changed-forcing or negative integer orbit
would be invalid. Literal 3x-1, 5x+1, negative unit and changed-forcing
controls are replayed in the shared evidence's source-map tests.

No established implication of these native examples to a recognized
published open problem is known. In particular this finite and bounded prime-power
result does not settle the rational-cycle conjectures.
