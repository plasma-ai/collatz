---
name: theory/g0_cycles/L9034_four_two_run_exclusion/_proof
desc: "Exclusion of binary ordinary cycles with at most four maximal runs of twos."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9034_four_two_run_exclusion/_proof

***

Write R,N for the numbers of ones and twos, K=R+N and A=R+2N.
Both letters occur in a nontrivial binary ordinary cycle. Rotate to
w=v2^n with n longest, so n>=ceil(N/4). Composition gives

    N(w)-D(w)=3^n(N(v)-D(v)),
    gcd(N(w),D(w))=gcd((N(v)-D(v))/2,D(w)).

The half-difference is integral and two and three are units modulo D(w).
For a binary word v containing a one, telescoping gives
N(v)-D(v)=2 sum_(v_i=1) 3^(length(v)-1-i)2^(sum_(j<i)v_j)>0.
Swapping 12 to 21 increases the numerator (local difference two) without
changing D. Sorting the remaining twos to the front therefore gives

    0<N(v)-D(v)<=2*4^(N-n)(3^R-2^R).

Ordinary closure requires the weaker inequality D<=U, where

    U=2*4^(N-ceil(N/4))(3^R-2^R).

All odd starts 3 through 31 fall below themselves; the fifteen paths are
replayed locally. Hence an ordinary nontrivial minimum is at least 33.
The product identity gives 3/2<A/K<8/5, using 100^5<2^8*33^5.
The coordinates n_sector=R,c_sector=N-R satisfy 0<c_sector<R/2.
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]] supplies
precisely the positive logarithm estimate

    Lambda=A log 2-K log 3>2^(-18433)R^(-14/3)
                               >2^(-18433)K^(-14/3).

No period or maximum bound is consumed. Since 3^12>2^19 and 3^5<2^8,
N>7K/12,R<5K/12 and log_2(3/2)<3/5. Consequently

    D/U>2^(K/24-1)(1-exp(-Lambda)).

If Lambda>=1, this exceeds 2^(K/24-2). For 0<Lambda<=1, it exceeds
2^(K/24-18435)K^(-14/3), using 1-exp(-Lambda)>Lambda/2.
At K=450000, log_2 K<19 and 18750-18435-266/3>0. The latter
bound increases thereafter: its logarithmic derivative in base two is
greater than 1/24-7/K>0, since log 2>2/3. Thus K>=450000 is excluded.

At fixed K, raising A by one multiplies D by more than two and changes
U by less than 4/3, or decreases it when ceil(N/4) jumps. The inequality
(3^(R-1)-2^(R-1))/(3^R-2^R)<1/3 proves the latter comparison.
Thus D/U increases. The least A with D>0 is the bit length of 3^K.
The exact checker visits every K<450000 at this endpoint and then every
successive A still satisfying D<=U. Its 449997 eligible endpoints leave
exactly the 31 retained cells, all with K<=94.

For each cell enumerate positive compositions of R,N into s paired runs,
1<=s<=4. Split w=UV after floor(s/2) runs. At each pair of half-totals,
ordinary closure is exactly

    N(V)=-3^length(V)2^(-sum(U))N(U) mod D.

Enumerating all half-words and retaining their residues preserves the
existence of a match. The full-conductor check finds none among all
429762721 presented compositions, using 8159821 residue computations.
The checker regenerates the exceptional cells and fails on any match
under python -O. The complete inputs and executable reduction are in the
[[research/g0_cycles/recursive_denominator_targets/evidence/_index|evidence]].

This closes the finite remainder. The infinite step inherits L2921's
author standing; the computation supplies no independent review. Positive
unit 3x+1 enters through both the complete D-divisibility and the ordinary
minimum/positive logarithm sector of the same cycle.
