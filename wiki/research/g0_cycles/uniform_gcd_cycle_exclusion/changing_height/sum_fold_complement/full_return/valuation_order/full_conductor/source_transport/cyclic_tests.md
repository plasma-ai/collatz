---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/cyclic_tests
desc: "Exact unequal-denominator, H31, H37 and mixed-walk fixtures; sign and raw-source transformation failures."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/cyclic_tests

***

[[theory/g0_cycles/L2345_cyclic_quotient_correction/_index|The cyclic correction theorem]] supplies the object tested here. [[theory/g0_cycles/L2340_rational_normalized_unit_ceiling/_index|The guarded H42 rational source]] supplies the broad sign counterexample, with both actual-plane failures retained.

## Construction tests

`evidence/util/cyclic.py` reconstructs the source phases, both planes, every
corrected recurrence and denominator, both odd grid congruences, the exact
unit K_i/Q, and all intermediate literal phases. The code reconstructs every signed correction from the retained exact inputs; no cached success file is a premise. The tests are:

* H5 unequal-q blocks: the three-block word and two cyclically inequivalent
  five-block orders. Their source residues and corrections depend on order.
  Every corrected sum kernel is negative; both actual planes are nonintegral.
* H37,k41,t4591,a7277: all original phases exceed 48, yet all 41 sum
  residues exceed their actual positive sums and all 41 difference residues
  reject their small rational W. The individual corrections have both signs
  (63 negative and 19 positive across the two planes). The sum denominator has
  7276 bits and the difference denominator 7278 bits. Actual d|B-1 fails.
* H31: the held long-return identity gives R=(2^a+3^t)/(B-1), W=1.
  For L=4B*3^9=169075682574336, e^+=51896089837569 and e^-=1.
  Since 3^t/2^a<2^-100, 1<S<2; the exact upper inequality is checked.
  Thus the difference quotient is zero while the sum quotient is negative and
  nonintegral. This is a modular consequence of the held return, not a
  replay of its 11,545,611 edges. The residual sum guard still fails.
* H1,d5: the word (1,3) has actual difference denominator 5, not dividing
  B-1. Both planes fail. The existing graph ceiling remains valid.
* H1,d31: the exact A^139 Q^99 word, r297,t2913,a4617, has every ordinary
  rational phase above 1311. Its sum residue test at this small L has no
  rejection, while its actual difference denominator 31 fails the height
  divisor. Mixed signs survive in the corrections. No contraction is inferred.
* All 118 retained literal changed-forcing cycles (odd f<=511) remain
  ordinary after the same construction with hR_i,cR_i replaced by
  f hR_i,f cR_i. There are no full-source or denominator false rejections.

The actual-height test on a normalized changed-forcing control uses
den(W/(f(B-1)))|B-1. None of the rescaled forcing-one controls passes it.
Therefore those controls do not enlarge the SC sample beyond the held H31
return. This lack of coverage is material.

## First attempted bound, exact failure, and missing transformation

At the fixed choice L=4B*3^min(9,min m_i), the assertion that every guarded
positive primitive rational source has a negative corrected sum kernel is
false. Apply the construction to the *same* H42 source of L2340. Its m_i
are 71 or 72 and every v_i>5. Therefore at every reversal cut

    sigma_i>2^71/7,   S_i>B*2^71/7,
    S_i/L > 2^69/(7*3^9) > 1.

Since e_i^+<L, every Z_i^+ is positive. This is a direct test of the corrected-kernel sign claim. It retains both coarse guards and original primitivity,
but fails the actual difference plane modulo 79. It therefore does not
refute an actual-difference-conditioned version. The latter remains
unknown, with only the held H31 fixture in this hard source class.

Allowing L to grow until it exceeds S does not repair the proof: for an
integral S the cyclic residue then equals S, and the corrected kernel is
zero. Proving a nonzero correction is again the complete conductor problem.
The construction has made that assertion executable, not proved it.

There is also no automatic ordinary-source transformation. The corrected
forcings C_i^+ and C_i^- need not be h and c times a common admissible block
numerator. Pair alignment would require

    c C_i^+ = h C_i^-    at every i,

followed by realizing the common quotient as the numerator of positive
literal letters with useful original-rank decrease. None follows from the
residue construction. Keeping the *same* word and forcing one cannot produce
a smaller source at all: its affine return has one fixed point. A successful
operation has to change the word and prove this alignment/reconstruction,
or derive a genuine bound on the signed cyclic correction. Both obligations
remain open, not supplied by the digit identity or a finite graph.

For odd multiplier p and forcing f, replace N_i by p^m_i, the ordinary
numerator by rho_p, and the offsets by f(B+1)R_i,f(B-1)R_i; use
L=2^u p^v. Positive returns require fD>0. The same denominator and grid
arguments work with |D| as appropriate. Thus the construction alone is not
a separation of 3x+1 from 3x-1, negative 3x+1, or 5x+1. Their literal controls have coprime primitive totals and remain outside the even-even source domain. The local transition has no closed-return premise.
