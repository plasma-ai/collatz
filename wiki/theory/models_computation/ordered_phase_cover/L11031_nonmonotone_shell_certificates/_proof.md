---
name: theory/models_computation/ordered_phase_cover/L11031_nonmonotone_shell_certificates/_proof
desc: Reproducible exact shell sums and outward logarithm bounds certify the finite counterexample.
tags: []
sources: []
created: 2026-10-29T14:25:53Z
updated: 2026-10-29T14:25:53Z
---

# theory/models_computation/ordered_phase_cover/L11031_nonmonotone_shell_certificates/_proof

***

The inputs are the two complete cells (15601,24727) and (79335,125743),
with the original positive-three common-J numerator bounds and the
shell convention of
[[theory/models_computation/ordered_phase_cover/L11027_positive_crt_majorant/_index|L11027]].
No floating height, modified anchor, conductor factor, or truncated
set of common classes is substituted.

The helper `joint_majorant.py` reconstructs C_*, the complete
eligible-bit numerator sum, D, h_lo,h_hi and B. At the first native
powers above B it enumerates each distinct signed-time rank signature
and its permitted s_0. The two cubes keep their literal pure-prime
coefficients and the same class. Sorted CRT intervals give every
integer shell count. The shell weights are fractions.

The resulting exact rational U values satisfy

    37719/10^6 < U(15601,24727) < 37720/10^6,
    50383/10^6 < U(79335,125743) < 50384/10^6.

These are integer comparisons of the recomputed fractions, not
comparisons of rounded displays or a cached success record. The
checker fails if either strict bracket fails.

For the convergent identification, `band_language.py` encloses ln 3
and ln 2 using the positive series for 2 atanh(1/2) and
2 atanh(1/3), with outward integer truncation errors. Their ratio
encloses log_2(3) at 256-bit scale. Applying the Euclidean continued
fraction algorithm to both rational endpoints gives the same first
16 partial quotients. With zero-based indexing, the consecutive
entries at indices 9,10,11 are

    24727/15601, 50508/31867, 125743/79335.

The first and third are above the upper enclosure endpoint, and the
middle is the intervening lower convergent. Thus the two tested
fractions are consecutive upper convergents. The rational brackets
give a strict increase in U.

The full executable entry point is `shell_envelope.py` under the
[[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]],
using `util/shell_envelope.py`, `util/joint_majorant.py`,
`util/residue_cubes.py`, `util/band_language.py` and
`util/band_audit.py`. Its default recomputes all required arithmetic
and fails on an uncertified comparison. Its quick mode does not
establish these large-cell brackets.

The two U values are below one and their joins are empty. These
cells already belong to the retained finite exclusion range.
The counterexample therefore concerns a proposed induction law,
not the cycle target. In particular it also refutes a law
U_next<=U_current^alpha*f with alpha>1 and f<=1 on every consecutive
upper-convergent pair; it does not refute an unspecified larger f.
