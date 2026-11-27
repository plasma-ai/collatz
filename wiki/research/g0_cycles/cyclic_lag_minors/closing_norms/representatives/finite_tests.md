---
name: research/g0_cycles/cyclic_lag_minors/closing_norms/representatives/finite_tests
desc: "Exact finite representative, carry and compensated-word tests, with scope and native-prime charges."
tags: []
sources: []
created: 2026-10-29T09:30:00Z
updated: 2026-10-29T09:30:00Z
---

# research/g0_cycles/cyclic_lag_minors/closing_norms/representatives/finite_tests

***

All numbers below are recomputed from retained exact inputs by
[[research/g0_cycles/cyclic_lag_minors/closing_norms/representatives/evidence/_index|the evidence entry point]].
They test particular constructions; none proves a uniform selector.
A bin means floor(log2(N_{2,mu}(F)/|D|)), after both native primes are
removed. Every beta division and literal degree-K clearing is charged.

## Native and embedding selectors

A sparse jump-energy selector with at most 12000 moves leaves the 94-state
word at bin +11 and the modified 306-state word at +7126. A normalized
800-move greedy carry gives +4634 on the latter, with total beta exponent
2491 and maximum Q coefficient length 31 bits. These exact selected outputs
are failures of these rules, not a proof of lattice optimality. Signed
beam proposals of width 24 and depth at most min(4K,800) recover 1/5 on
19/5 but leave the long baselines above one. On the modified 306-state
source the beta-only bin is +675; removing its additional 3^2 factor
makes the two-prime bin +672. Raw 19/5 already has native-free norm 1,
since its unmodified beta norm is 9; one-prime and two-prime success
must not be conflated.

Scalar mu-adic representative precision h=0,1,2,4 gives these bins:

| Source and extra beta exponent | h=0 | h=1 | h=2 | h=4 |
| --- | ---: | ---: | ---: | ---: |
| 94, E=0 | 11 | 169 | 83 | 124 |
| 94, E=K | 83 | 105 | 121 | 110 |
| Modified 306, E=0 | 672 | 785 | 749 | 770 |
| Modified 306, E=K | 775 | 797 | 780 | 756 |

The 19/5 selections have bin -3. The nonzero integer vectors for these
and the carry constructions are retained as 119 charged identities.
An identity, rather than a cached norm, is the replay input.

The embedding proposal starts from beta^E F_base=cf-gamma Q_base and
chooses an integer vector q using an embedding of gamma O:

    F_new=F_base-gamma q,
    Q_total=Q_base+beta^E q.

The source coefficient is exactly one. Multiplying the source polynomial
by an arbitrary integer would solve a different ideal-membership problem.
An integer embedding matrix rounded at precision 2^100, LLL with its
integer row transformation and a floating nearest-plane calculation only
proposed q; none is used to verify the resulting identity or norm. No
closest-vector optimality is claimed. The six fixed weighting rules were
uniform, inverse |gamma|, inverse max(|F_base|,0.01), principal-real weight
2^12, principal-real weight 2^32, and first-complex-pair weight 2^12.

| Source | Uniform | Quotient | Adaptive | Real 12 | Real 32 | Pair 12 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 19/5 | -3 | -3 | -3 | -3 | -3 | -3 |
| 94 | 155 | 157 | 11 | 145 | 164 | 158 |
| Modified 306 | 728 | 740 | 756 | 707 | 717 | 713 |

All 18 nonzero choices are replayed exactly. Two policies on each of
17 coprime ordinary controls returned zero: all 34 are explicitly rejected.
Separately the exact nonzero terminal F=gamma has normalized norm one on
all 17 controls and its signed carry self-loop is checked. The other
14 native controls are outside this coprime field construction; the full
matched test retains them.

## Closed-word selectors

The local dyadic-invariant test uses mu=3,5, a=1,...,12 and nu=-12,...,12:
600 pairs. The first word domain is 2<=K<=8, K<A<=2K+1, gcd(A,K)=1,
D>0, with minimum-depth rotations identified. It contains 2850 words
and two same-class pairs. The fixed triples
(K,A,mu)=(11,18,3),(13,21,3),(5,12,5),(7,17,5) add 12668 words and
71 pairs. All 73 pairs have full carry support. L12277 proves the
general statement without relying on this enumeration.

The replay reconstructs the rational and c=13 ordinary minimum-counterexample
pair, eight ordinary cleared mixed-sign pairs with their native multiplier,
and the K=13 positive compensated pair from L12277. In particular it checks
that changes in depth divisors can reverse the direction of the orbit minimum.

Complete one- and two-coordinate lowerings have respectively 1,19,3903,3905,
2464 individual lowering options on the five stress sources and find no
valid same-class target. The 94-state word has exactly nineteen depth-one
coefficients and all others depth zero. All 2^19-1=524287 strict downward
vectors, including inadmissible words, fail the class congruence. This is
a complete result for that box, not for all representatives.

Allowing one lowered and a different raised depth uses the necessary bound

    2^nu'_i < |D| Theta_i/(|c| mu^(K-1)).

The bound is paid by the actual source, so the following searches exhaust
the positive-carry two-site class, not an arbitrary cutoff:

| Source | Lower choices | Raise choices | Congruent pairs | Valid words |
| --- | ---: | ---: | ---: | ---: |
| 19/5 | 1 | 2 | 0 | 0 |
| 94 | 19 | 567 | 0 | 0 |
| Original 306 | 3903 | 5931 | 72 | 0 |
| Modified 306 | 3905 | 5944 | 73 | 0 |
| Third 306 | 2464 | 3092 | 108 | 0 |

All 253 congruent long-source pairs fail the recovered ordered rows,
including the closing row. All 17 coprime controls enter both tests; two
negative sources are explicitly outside the positive-mass test. The native
5x+1 cycle through 13 has a downward target through 17, but the latter has
none: its depth coefficient vector (1,2,1) can only lower to (1,1,1),
which fails the class congruence modulo 3. The K=13 compensated witness
changes more than two coefficients and remains outside these obstructions.

## Free divisibility and largest-prime tests

Constructive CRT tests cover 42 matched cases: eight aggregate failures,
5/7, the zero-resultant word, the repeated overlap example, and all 31
ordinary native/cleared controls. Twenty coprime pure-pair cases include
the p=73 different-place collision and a p=5 ramified beta case repaired
by the alpha field. All verify the exact existential criteria of L12275.

A separate largest-closing-prime test uses 2<=K<=12, K<A<=2K+6,
gcd(A,K)=1, D>0 and largest prime of D below 3000. For each total pair,
all compositions are used when their count is at most 20000; otherwise
10000 reproducibly seeded compositions are sampled and canonicalized.
The domain has 29 total pairs and 38259 distinct tested words. It finds
no nonclosing collision at that largest prime. The known nonlargest
p=73 collision is detected by the same code. This is a finite test only;
it proves neither the fixed all-rational-word criterion nor its converse
from L526. It does not replace the ordinary-source quantitative obligation.
