---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/finite_tests
desc: Fully charged finite lattice, macroscopic-edge and joint-center tests retain changing-source and denominator-class restrictions.
tags: []
sources: []
created: 2026-10-28T11:10:47Z
updated: 2026-10-28T11:10:47Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/finite_tests

***

## Ordinary and directional lattice tests



`endpoint_centers.py` uses exact Gauss reduction of the congruence
lattice, reduced primitive combinations of its basis, and several
binary denominator valuations. It uses prefix and geometric q0's and
computes the actual P,Q,g and W. Its 45,370 nonzero evaluations include
the retained source-one generalized control, actual complete regular
ramps, and actual complete shallow-burst words. Minimum tested J/N:

| Family | Endpoint | Ordinary lattice |
| --- | ---: | ---: |
| source one | 8 | 1.047635 |
| source one | 16 | 1.469869 |
| source one | 32 | 1.500733 |
| source one | 64 | 1.474700 |
| regular actual | 8 | 2.033061 |
| regular actual | 16 | 2.263951 |
| regular actual | 32 | 2.383344 |
| burst actual | 8 | 2.041303 |
| burst actual | 16 | 2.155060 |
| burst actual | 32 | 2.228025 |

The best finite reductions against qj=0 were real (up to about 33
bits in this box), but no tested full price was below N in these
families. The actual-word realizers vary with the finite word and their
entire source height is included. Those rows cannot refute an
H1-conditional cofinal supplier.

The first repair was to reduce toward the actual real slope delta0,
not just minimize the congruence-vector norm. `endpoint_repairs.py`
uses exact weighted Gauss reduction of `(d,u-delta0*d)` with the
original integer vectors carried through each operation. The 14,815
evaluations retain the complete price. Minimum J/N was 1.064287,
1.469869 and 1.497644 at source-one endpoints 8,16,32. The tested
regular actual prefixes again remained above one. This weighted search
is finite and is not advertised as exhaustive over all rational centers.

The mandatory actual source-seven control remains admitted: after its
complete 1->7->1 bank prefix and actual 1->2->1 cycles, tested prices
are below N, including J/N=0.583103 at N=9. These finite or
bounded-clock examples do not satisfy K_i tending to infinity. Neither
the numerical test nor the uniqueness lemma incorrectly excludes them.

Post-mortem: ordinary Thue reduction does not price the real error.
Directional reduction repairs that omission and produces the exact
one-direction condition (D), but the strict floor has not been shown
to force an exceptionally useful direction. Conversely no theorem here
excludes all such directions on a hypothetical H1 path. The remaining
input is word-conditioned control of this exceptional direction,
including the source-center height and outside common factor, across
cofinal prefixes of the same integer. Separate lattice optima at
different endpoints are not that control.

## Macroscopic-edge centers: a proof, and a repaired finite test

For any nonzero geometric predictor

```text
A_e=U_e+t_e^2/(t_e-t_(e+1)),
```

the complete edge identities give the exact factorization

```text
A_e = 2^(N_e+K_e)
      *[3^D_(e+1) C_e m_(e+1)-3^D_e m_e C_(e+1)]
      /[3^(S_e+D_e)(3^D_(e+1) C_e-2^K_e C_(e+1))].
```

Its denominator is odd and the bracket is even. Therefore
`v2(A_e)>=N_(e+1)+1`. This is the already retained geometric valuation
fact applied to the macroscopic cut. If A_e>0 and e>=j-1,
(H) gives

```text
(M+1)H(A_e-M) >= 2^(N_j+1).
```

Thus this center cannot satisfy (C), irrespective of how large D_j
is or how small the following increment is. This resolves the specific
proposal that the macroscopic edge's own geometric center could be
cheap. It does not resolve earlier cuts or other centers.

The actual-word first test inserts one large depth d_j into an otherwise
regular g=1 word. Crucially its preceding K_(j-1)=d_j+1 is also large:
the joint clock is not prescribed inconsistently. At j=8,16,32 and
depths one, two, or four times the preceding accumulated clock, the
valuation bound holds exactly. Continued-fraction convergents to
`U_(j+1)-M` were also evaluated with their actual full primitive prices.
For the largest inserted jump their best J/N values were 1.406680,
1.357275 and 1.336921. Here log2 M/N already exceeds one. These
figures are therefore **not** evidence of an asymptotic obstruction to
continued-fraction centers; the changing source itself pays the clock.
The source-independent lower bounds can be well below one.

That weakness of the test was repaired rather than declared a failure
of the method. `fixed_source_macro.py` extends prefixes of the retained
generalized source-one path by a searched edge obeying the strict floor,
odd/unit tests and the same envelope constant 20. It then tests
continued-fraction centers from the new future prefix. The original
source is exactly one in every test:

| Endpoint j | N_j | Added (D,K) | (aD-log2 C)/N_j | Best tested J/N_j |
| --- | ---: | --- | ---: | ---: |
| 8 | 223 | (85,27) | .501830 | 1.195543 |
| 16 | 490 | (79,61) | .142966 | 1.517714 |
| 32 | 1058 | (166,132) | .131401 | 1.522357 |
| 64 | 2315 | (204,72) | .110618 | 1.492678 |

The explicit search found no allowed extension in its box at j=128;
that is not a nonexistence assertion. The successful extensions are
independent finite extensions of compatible prefixes, not one infinite
path, and not claimed to be complete Collatz words. The macro allowance
is real, yet these particular rational approximants still provide no
primitive upper saving. The exact missing input is exceptional
approximation together with favorable primitive content at the same
cofinal indices. Macroscopic edges alone do not supply it.

Standing: the local geometric-center exclusion is proved; the
continued-fraction supplier remains open after both tests. The tests
refute no universal or eventual H1 statement.

## Refresh first tests: exact denominator optimization and joint centers

For M=1,q0=0 there is a fast exact optimization at each prescribed
outside denominator part. Write

```text
d=2^s r, gcd(r,6)=1, 0<=s<N,
m d+u=3^w b, 0<=w<S,
gcd(b,3r)=1, and b odd when s>0.
```

Then u/d is reduced, B>0 when b>0, and the primitive pair is exactly

```text
P=3^(S-w)r,
Q=2^(N-s)b-3^(S-w)r,
W=2 max(|3^w b-2^s r m|,2^s r) |Q|.                 (P11)
```

The residual Q is prime to six; there is no further unpriced smooth
part. For fixed s,w,r, the positive integer b can be optimized without
a height cutoff. The three breakpoints of the product in (P11) are

```text
2^s r(m-1)/3^w,   2^s r(m+1)/3^w,
3^(S-w)r/2^(N-s).
```

Between consecutive breakpoints the product is monotone, concave, or
a positive constant times the absolute value of a linear function.
Its minimum on the allowed integers occurs immediately next to a
breakpoint (or at the first positive allowed integer). Thus checking
the nearest allowed integer on each side gives the exact minimum for
that (s,w,r), not just a short-vector heuristic. This assertion includes
arbitrarily large b. The allowed residue classes retain gcd(b,3r)=1
and the parity restriction; replacing them by all integers would lose
primitivity.

`endpoint_denominator_opt.py` first checked this reduction against
15,773 direct integer candidates in 600 small cells. It then optimized
3,000,287 cells and evaluated 12,944,670 exact breakpoint candidates on
the retained source-one path. For j=8,16 it tested every s<N,w<S and
r in {1,5,7,11,13,25,35}; for j=32 it tested every s,w with r=1.
All reported minima occur at r=1:

| j | N | S | (s,w) at the minimum | Minimum J/N |
| --- | ---: | ---: | --- | ---: |
| 8 | 223 | 177 | (32,41) | 1.047635 |
| 16 | 490 | 478 | (68,101) | 1.361559 |
| 32 | 1058 | 1025 | (248,277) | 1.444861 |

The denominator refresh gives a better finite price at j=16 and j=32
than the sparse searches. These are exact optima only for the displayed
denominator parts and the main valuation case with q0=0. No claim of
exhaustion of all rational centers follows. On a hypothetical path,
the other valuation cases already have lower price N-o(N), but that
does not extend this finite optimizer to arbitrary source centers or
arbitrary outside denominator parts.

The next repair chooses the source center from the **current** complete
prefix. `endpoint_joint_cf.py` takes rational convergents of U_j-M with
height at most 2^N, then applies the directional endpoint lattice while
charging both H(q0) and H(qj). It also retains the one-sided choices.
All zero residuals are excluded explicitly. Its 316,348 nonzero
endpoint evaluations gave minimum J/N of 1.144057, 1.494140 and 1.507617
at source-one endpoints 8,16,32. The corresponding actual regular and
burst controls at endpoint 8 gave 2.060386 and 2.127487. The bounded
cycle controls and actual seed-seven controls remained admitted; their
finite prices can be below N.

This is a tested nonlocal source choice, rather than another geometric
extrapolation. It gives no cofinal upper bound. The joint minimum includes the separately computed one-sided winners; `projective_cycle_checks.py` re-evaluated all 26 retained winners
from their rational centers and verified their exact P,Q,W. The search includes those choices directly. No cached success flag is
used as arithmetic evidence.
