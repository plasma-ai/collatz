---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/uniform_closure
desc: |
  Author-recorded candidate closure of the one-defect family: the Wronskian
  and exact initial 2-adic depth, combined with L328 width control,
  exclude every m >= 92. Hercher's published m <= 91 theorem completes
  the target, with its source standing explicitly retained.
tags: []
sources: []
created: 2026-09-07T11:36:01Z
updated: 2026-12-24T11:34:59Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/uniform_closure

***

This is the complete candidate closure argument for the
[one-defect transfer sketch](wronskian_transfer.md). The argument is
author-recorded, tier 0, and has not received independent verification.
It consumes L328 at tier 1 and Hercher's published Theorem 23 at the
library's claims-checked standing. It proves the displayed family
exclusion on those inputs; it does not prove L526 or exclude general cycles.
The theorem is carded as
[[theory/g0_cycles/L717_one_defect_uck_exclusion/_index|L717]] (proved,
tier 0), which names this page as its canonical closure argument.

## Statement and inputs

Let `m >= 2`, `k,h,k',h' >= 1`, `(k,h) != (k',h')`, and `1 <= b0 <= m`.
For `C = (1^{k-1}, h+1)`, `C' = (1^{k'-1}, h'+1)`, put

    w = C^{b0-1} C' C^{m-b0},
    K = (m-1)k + k',   A = (m-1)(k+h) + k' + h',   Delta = 2^A - 3^K.

**Theorem.** If `Delta > 0`, then `Delta` does not divide `rho(w)`.
Thus `rho(w)/Delta` is never a positive integer, uniformly over all the
displayed parameters, with K unbounded.

The transfer sketch proves concatenation, rotation, nonvanishing of W,
Theorem A for two positive circuit conductors, and Theorem B restricting
the positive/negative stratum to its sign threshold. This page uses those
author-recorded arguments. Its external inputs are:

- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's explicit
  irrationality measure]], proved at tier 1: for all integers p and q >= 1,
  `|log2(3) - p/q| > 1/(360 q^{143/10})`.
- [[../library/hercher_2023_no_mcycles_91/_index|Hercher's exclusion of
  nontrivial positive cycles with at most 91 local minima]], Theorem 23
  (pages 15-16 of the held arXiv v3; published in *Journal of Integer
  Sequences* 26 (2023), Article 23.3.5, where it is on the same pages);
  Definition 5 (page 2 of v3, page 3 of the journal's text) specifies the
  count of local minima. The theorem
  statement and map/count conventions are checked against the arXiv v3
  text. The
  published theorem is consumed as published; this argument does not
  reverify its computation or upgrade the library's claims-checked standing.
  The small-m row inherits its computational verification floor X_0
  (Definition 4) and the Simons-de Weger bounds cited in its proof;
  the m >= 92 argument below uses neither of these small-m inputs.
  The library card records the printed Theorem 21 proof issue and the
  corpus's L183 repair. No proof-verified standing for the whole source is
  asserted here.

L587 has tier 0 and is unused here. No claim about novelty relative to the
literature is needed for the theorem.

## Width and the integer supplied by the transfer

Write

    s = m-1,   a = k+h,   N = 2^a,   T = 3^k,
    N' = 2^{k'+h'},   T' = 3^{k'},   D = N-T,   D' = N'-T',
    r = T-2^k,   r' = T'-2^{k'},   W = r'D-rD',
    alpha = log2(3),   B = 2^A/Delta,   L = 10 + 14 log2 K.

In this page B is the positive cell width and L is its logarithmic bound;
neither denotes a battery predicate or a claim ID. The exact comparisons
`3^2 > 2^3` and `3^5 < 2^8` give `3/2 < alpha < 8/5`.

**Width lemma.** `1 < B < 2^{10} K^{14} = 2^L` for every positive cell.
Indeed, let `d = A-alpha K > 0`. L328 gives
`d > 1/(360 K^{133/10})`. Since `ln 2 > 1/2` and `e^t-1 > t` for t > 0,

    B = 1 + 1/(2^d-1)
      < 1 + 1/(d ln 2)
      < 1 + 720 K^{133/10}
      <= 721 K^{14} < 1024 K^{14}.

This consumes the cell gap only as width control. The case split below is
by the two circuit conductor signs, and it also consumes the 2-adic depth.
Width control alone is not asserted to exclude a stratum.

Rotate to `C' C^s`. Suppose, more generally than a cycle hit, that
`Delta | W`. Then `j = W/Delta` is a nonzero integer. The transfer gives

    D x = r + T^s j,   x = rho(C' C^s)/Delta > 0,
    V := D(x+1) = N-2^k + T^s j in Z.

The block identity gives `v_2(rho+Delta) = k'`: the first block term has
valuation k', and each subsequent term has strictly greater valuation.
Both Delta and D are odd, so `v_2(V) = k'`, even if x is only rational.
Consequently

    2^{k'} <= |V|,   sign V = sign D,   |j| >= 1.                 (I)

These are the integer and depth inputs that prevent k' from escaping the
width estimate. Positivity of x holds because rho and Delta are positive;
ordinary integrality of x is not assumed at this stage.

## Positive repeated conductor, negative defect conductor

Suppose `D > 0 > D'` and `s >= 91`. Then W and j are positive. Since
`0 < r < T` and `0 < r' < T'`,

    0 < W = r'D + r|D'| < T'N-TN' < T'N,
    0 < j < N(B-1)/T^s,
    0 < V = N-2^k + T^s j < NB.

Together with (I) and the width lemma this gives

    alpha s k < a+L,   k' < a+L.                              (P1)

By Theorem B in the transfer sketch, `Delta > 0` and `Delta | W` force m
to be the first positive cell for this circuit pair: the proof of that theorem
excludes `Delta | W` itself above the threshold. Thus the preceding cell
is negative. In logarithmic form, using `h' >= 1`,

    (s-1)a + k'+h' < alpha((s-1)k+k'),
    (s-1)a < alpha(s-1)k + (alpha-1)k'.

Insert `k' < a+L`, enlarge alpha to 8/5, and divide by `s-8/5 > 0`:

    a < [(8/5)(s-1)/(s-8/5)] k + [(3/5)/(s-8/5)] L
      < 2k + L/100.                                          (P2)

The last comparisons hold throughout `s >= 91`: the first coefficient is
less than 2 whenever s > 4, and the second is less than 1/100 whenever
`s > 308/5`. From (P1), (P2), and alpha > 3/2,

    ((3/2)s-2) k < (101/100)L,
    K = sk+k' < (s+2)k+(101/100)L.

For s >= 91, `(s+2)/((3/2)s-2) < 7/10` (equivalent to s > 68), hence

    K < (1717/1000)L < 2L.                                   (P3)

For K >= 256 the function `K-2(10+14 log2 K)` is positive: at 256 it is
12, and its derivative is `1-28/(K ln 2) > 1-56/K > 0`. Therefore (P3)
forces K < 256 and L < 122. But k >= 1 and s >= 91 in the first inequality
above force `(269/2) < (101/100)L < 6161/50`, impossible since
`269/2 > 6161/50`. This excludes `Delta | W` for every s >= 91 in this
stratum.

## Negative repeated conductor, positive defect conductor

Suppose `D < 0 < D'` and `s >= 91`. Here W and j are negative. Now

    0 < |W| = rD'+r'|D| < TN'-T'N < TN',
    0 < |j| < TB/N^s,
    0 < |V| = T^s |j|-(N-2^k) < T^{s+1}B/N^s.

The sign and equality for |V| use x > 0 and D < 0. By (I),

    sa < alpha k+L,
    k' < alpha(s+1)k-sa+L.                                  (N1)

Since a = k+h and h >= 1, (N1) gives

    (s-8/5)k+s < L,   k < L/(s-8/5),
    K = sk+k' < (8/5)(s+1)k+L
      < [1+(8/5)(s+1)/(s-8/5)]L < 3L.                       (N2)

The last coefficient is less than 3 whenever s > 12. For K >= 512 the
function `K-3(10+14 log2 K)` is positive: at 512 it is 104, and its
derivative is `1-42/(K ln 2) > 1-84/K > 0`. Thus (N2) forces K < 512 and
L < 136. On the other hand k >= 1 and s >= 91 force
`L > 2s-8/5 >= 902/5 > 136`, a contradiction. This excludes `Delta | W`
for every s >= 91 in this stratum. The argument needs no sign-threshold
assumption in the negative repeated-conductor stratum.

## The cover and the published small-m step

The four sign possibilities give a uniform cover:

| Region | Exclusion | Scope |
| ------ | --------- | ----- |
| D < 0, D' < 0 | `N^s N' < T^s T'`, so Delta < 0 | Outside the target |
| D > 0, D' > 0 | Theorem A: Delta > abs(W) | Every m >= 2, K unbounded |
| D > 0 > D', m >= 92 | (P1)-(P3) and the width lemma | Every circuit pair |
| D < 0 < D', m >= 92 | (N1)-(N2) and the width lemma | Every circuit pair |
| Mixed signs, 2 <= m <= 91 | Hit-to-cycle bridge and Hercher Theorem 23 | K unbounded |

For completeness, the bridge in the last row is justified directly. A
positive integer `x = rho(w)/Delta` returns to itself under the affine
maps `(3t+1)/2^e`. Every iterate is a positive dyadic rational. If an iterate
first has negative 2-adic valuation, then at each later step `3t+1` has
the same negative valuation as t and division by `2^e` decreases it;
return to x is impossible. Thus all iterates are integers. An even iterate
would produce a noninteger at the next step, so all are odd and all
exponents are exact.

Under the shortcut map, a circuit `(1^{k-1},h+1)` is exactly k consecutive
odd steps followed by h consecutive even steps. Both are nonempty, so
each circuit supplies one local minimum. The resulting traversal has m
local minima. Its minimal cycle has at most m; therefore Hercher applies
when m <= 91 even without a primitivity argument. It is nontrivial:
the trivial odd cycle has exponent word consisting solely of 2's, whereas
distinct circuit pairs forbid that word. This proves the last row and the
stated theorem. Rotation invariance transports the exclusion from
`C' C^s` to every b0.

The intermediate necessary set
`E = {mixed signs, Delta > 0, Delta | W}` has no members with m >= 92 by
the arguments above. Hercher is applied to actual cycle hits in its
remaining range, not to every element of E: ordinary integrality still
requires `D | r+T^s(W/Delta)`. This distinction is preserved even though
the cycle-exclusion target is closed.

## Evidence and qualifications

`evidence/wronskian_transfer/main.py` checks the transfer identities,
valuation formula, conductor estimates, the rational constants in this
closure, the retained negative-sign cycle control, and the bounded cover
table from exact inputs. Finite samples do not prove the universal
inequalities: their derivations are given above. No larger census or
computed approximation to log2(3) is used in the closure.

The proof replaces the proposed L328 non-closure argument: a bound on
the cell width becomes effective after the integer V restricts the defect
length k'. Treating k' as free under `Delta | W` omits the exact-depth
condition (I), so it cannot establish an obstruction to this cover.
Dirichlet approximation by itself does not prohibit that
composition. Independent scrutiny of this new composition and of the
source interfaces remains outstanding; no verification tier is promoted.
