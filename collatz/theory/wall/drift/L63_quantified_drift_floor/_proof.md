---
name: theory/wall/drift/L63_quantified_drift_floor/_proof
desc: |
  Proof of L63 (quantified drift floor): (i) by telescoping the
  per-step identities; (ii) by distinctness and the monotone
  packing majorization, with the odd-harmonic rational reduction;
  (iii)-(iv) by rearranging (i) + (ii); (v) by running the same
  telescope on the 3n-1 mirror, where the per-odd-step factor
  flips below 1.
tags: []
sources: []
created: 2026-07-23T20:10:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/drift/L63_quantified_drift_floor/_proof

[[theory/wall/drift/L63_quantified_drift_floor/_index|..]]

***

Notation as in the statement: (n_j) a positive C-orbit, cut p,
counts k_p / e_p, alpha = log 2 / log 6, D_p = k_p - alpha p,
M_p = 3^{k_p}/2^{e_p} = 6^{D_p}, P_p the product of
(1 + 1/(3 n_j)) over odd steps j < p, E_p = log P_p.

## (i) Exact floor

Each step of C is an exact rational identity on the orbit value: an
odd step is n_{j+1} = 3 n_j + 1 = 3 n_j (1 + 1/(3 n_j)), an even
step is n_{j+1} = n_j / 2. Multiplying the p per-step identities
telescopes to

n_p = n_0 * 3^{k_p} 2^{-e_p} * P_p = n_0 M_p P_p,

all factors positive rationals, the identity exact. Since n_p is a
positive integer, n_p >= 1, so M_p >= 1/(n_0 P_p). Taking logs base
6 and using M_p = 6^{D_p} (the dimensionless window-multiplier
identity, L44 terrain) gives D_p >= -(log n_0 + E_p)/log 6. QED (i).

## (ii) Unconditional packing cap

The hypothesis is per-window: all the proof consumes is that the
odd-step values among the first p steps are pairwise distinct. (A
positive orbit that repeats a value is eventually periodic, so a
non-eventually-periodic orbit -- in particular a divergent one --
repeats no value (L29 terrain) and supplies the hypothesis at every
p; an eventually periodic orbit supplies it on every window that
stops before the first repeat.) The window's odd-step values are
k_p pairwise distinct odd positive integers. Sorted
increasingly as m_1 < ... < m_{k_p}, they satisfy m_i >= 2i - 1
(among m_1, ..., m_i there are i distinct odd positives, so the
largest is at least the i-th odd number). The map
m -> 1 + 1/(3m) is strictly decreasing on m > 0, so

P_p = prod_i (1 + 1/(3 m_i)) <= prod_{i=1..k_p} (1 + 1/(3(2i-1)))
= C(k_p),

an exact rational bound, with equality exactly when the odd values
are the k_p smallest odd integers (attained: the orbit of 3, odd
values {3, 5, 1}, P = C(3) = 128/81).

For the log form: log(1 + x) <= x termwise gives
E_p <= (1/3) S_{k_p} with S_a := sum_{i=1..a} 1/(2i - 1). The
odd-harmonic reduction: the i = 1 term is 1, and for i >= 2,
1/(2i - 1) <= 1/(2(i - 1)), so S_a <= 1 + (1/2) H_{a-1} -- an exact
rational inequality, machine-checked termwise (see the evidence).
The classical harmonic-integral bound H_m <= 1 + log m (cited, not
re-derived) then gives S_a <= 3/2 + (1/2) log(a - 1) for a >= 2,
hence E_p <= 1/2 + (1/6) log(k_p - 1) <= 1/2 + (1/6) log k_p for
k_p >= 2; at k_p = 1, E_p <= (1/3) S_1 = 1/3 <= 1/2. Every
downstream use consumes exactly the headline shape
E_p <= 1/2 + (1/6) log k_p (k_p >= 1) and nothing finer. QED (ii).

## (iii) Density edge at every p

From (i), D_p log 6 = log M_p >= -log n_0 - E_p, and
D_p = k_p - alpha p rearranges to
k_p >= alpha p - (log n_0 + E_p)/log 6; insert (ii). Dividing by p:
since k_p <= p, the error term (log n_0 + 1/2 + (1/6) log k_p)/
(p log 6) is O(log p / p) with the constants displayed, so
k_p / p >= alpha - O(log p / p) at every p, and letting p -> inf
recovers the liminf density edge (L31 terrain) as a corollary.
QED (iii).

## (iv) Crash-stratum squeeze

The display is (i) + (ii) verbatim; at k_p = 0 the product is empty
(E_p = 0) and (i) alone gives D_p >= -(log n_0)/log 6. So along any
divergent positive orbit, prefix discrepancy decays at most
logarithmically in p.

For (100)^inf: its prefixes of length 3m have k = m odd symbols, so
D_{3m} = m - 3 alpha m = m(1 - 3 alpha), and 1 - 3 alpha < 0
exactly, by the integer certificate 3 alpha > 1 iff 2^3 = 8 > 6.
Prefix discrepancy on the word thus decays linearly at rate
(1 - 3 alpha)/3 per step; a divergent realization would contradict
the logarithmic floor at large p. Words with eventually-linear
prefix-discrepancy decay die the same way.

Germ-level realizability at every finite depth is not contradicted
and is real: generically a finite-prefix realizer later leaves the
word; for (100)^inf specifically the simplest realizer n_0 = 1
never leaves it, which is consistent -- the 1-4-2 cycle is not
divergent, and its P_p grows as (4/3)^m, exactly offsetting
M_p = (3/4)^m in the identity (i). Nothing caps P_p there: the cap
(ii) needs distinct values, and the cycle repeats them. Nontrivial
positive realizers of the finite germs exist at every depth (e.g.
n_0 = 2^25 + 1 rides (100)^12 with all odd values distinct, so the
cap applies on its window while the floor holds at every cut -- see
the evidence). The crash stratum for realized divergent orbits is
thereby squeezed into: window discrepancy bounded above (its
defining condition) AND prefix D_p >= -C(n_0) - c log p with
c = 1/(6 log 6) + o(1) explicit from the display. QED (iv).

## (v) Sign direction (3n-1 mirror)

The mirror odd step is m -> 3m - 1 = 3m (1 - 1/(3m)), so the same
telescope gives n_p = n_0 M_p P_p^- with
P_p^- = prod (1 - 1/(3 n_j)) over odd steps. Every factor is in
(0, 1), so P_p^- <= 1 always, with P_p^- < 1 exactly when at least
one odd step has occurred (k_p >= 1); at a pure-halving cut
(k_p = 0) the product is empty and equals 1. Hence
M_p >= 1/(n_0 P_p^-) >= 1/n_0, strict once k_p >= 1, with the
boundary attained at pure-halving cuts: under 3n-1 the orbit of 8
runs 8 -> 4 -> 2 -> 1 with M_3 = 1/8 = 1/n_0 exactly.

The comparison with (i)-(ii) is the sign-directional point: for
3n+1, P_p > 1 (once k_p >= 1) lets the multiplier floor
1/(n_0 P_p) sit BELOW 1/n_0, and the cap (ii) bounds that dip by a
logarithmic budget on divergent orbits; for 3n-1, P_p^- < 1 pushes
the floor ABOVE 1/n_0 unconditionally -- the mirror cannot dip at
all. The decay budget's direction consumes the sign of the additive
constant. (This clause is calibration of the sign's role; the
load-bearing content of the page is (i)-(iv) for 3n+1.) QED (v).
