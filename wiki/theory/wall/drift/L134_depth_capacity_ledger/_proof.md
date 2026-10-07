---
name: theory/wall/drift/L134_depth_capacity_ledger/_proof
desc: |
  Proof of L134 (span depth-capacity ledger): (i) by telescoping
  the per-step identities over the span; (ii) by the valuation
  bound 2^{d} <= |q n - r| and substitution of (i); (iii) by the
  distinct-odd majorization and the termwise floor bound; (iv) by
  exact integer and rational certificates, each named; (v) is
  scope prose.
tags: []
sources: []
created: 2026-07-23T20:45:00Z
updated: 2026-10-07T20:03:03Z
---

# theory/wall/drift/L134_depth_capacity_ledger/_proof

[[theory/wall/drift/L134_depth_capacity_ledger/_index|..]]

***

Notation as in the statement: span [t1, t2), counts a_S, e_S,
funding mass P_S, germ (q, r), arrival depth d = v_2(q n - r).

## (i) Span transport identity

Per step: odd n_j gives n_{j+1} = 3 n_j + 1 = 3 n_j (1 + 1/(3 n_j));
even n_j gives n_{j+1} = n_j / 2. Multiplying the per-step
identities over j in [t1, t2) telescopes to n_{t2} = n_{t1} 3^{a_S}
2^{-e_S} P_S; multiply through by 2^{e_S}. All factors are positive
rationals and the manipulation is exact. (Equivalently: divide the
prefix identity of [[theory/wall/drift/L63_quantified_drift_floor/_index|L63]](i)
at t2 by the one at t1.) QED (i).

## (ii) Ledger

q n_{t2} - r is a nonzero integer, so 2^{d2} <= |q n_{t2} - r| by
definition of the 2-adic valuation, and |q n_{t2} - r| <=
q n_{t2} + |r| since q n_{t2} > 0. Multiply by 2^{e_S} > 0 and
substitute (i):

2^{d2 + e_S} <= q 2^{e_S} n_{t2} + 2^{e_S} |r| = q 3^{a_S} P_S
n_{t1} + 2^{e_S} |r|. QED (ii).

## (iii) Funding cap under distinctness

Sorted increasingly, k_S pairwise-distinct odd positive integers
m_1 < ... < m_{k_S} satisfy m_i >= 2i - 1 (among m_1, ..., m_i
there are i distinct odd positives, so the largest is at least the
i-th odd number). The map m -> 1 + 1/(3m) is strictly decreasing on
m > 0, so P_S = prod (1 + 1/(3 m_i)) <= prod (1 + 1/(3(2i - 1))) =
C(k_S); and each factor is <= 1 + 1/(3 V_S), giving the second
bound. The log shape is L63(ii)'s reduction applied to C(k_S),
consuming exactly that certificate chain: termwise log(1 + x) <= x
gives log C(k_S) <= (1/3) S_{k_S} with S_a = sum_{i<=a} 1/(2i - 1);
the odd-harmonic reduction S_a <= 1 + (1/2) H_{a-1} (termwise
1/(2i - 1) <= 1/(2(i - 1)) for i >= 2) and the classical
H_m <= 1 + log m compose to S_a <= 3/2 + (1/2) log(a - 1) for
a >= 2, hence log P_S <= 1/2 + (1/6) log k_S there; the k_S = 1
case is direct (1/3 <= 1/2).

Sufficient conditions for distinctness: a repeated value makes the
orbit eventually periodic (L29 terrain; the elementary direction —
if n_{j1} = n_{j2} with j1 < j2 the orbit repeats with period
j2 - j1 from j1 on — suffices and is one line), so a
non-eventually-periodic orbit repeats no value and every span's odd
values are distinct; and on the pre-periodic part of any orbit
(indices before the first repeated value) distinctness is
definitional. QED (iii).

## (iv) Certificates

(a) At e_S = 2 a_S the P_S-free ratio is 3^{a_S}/2^{2 a_S} =
(3/4)^{a_S}: a_S (2 - log2 3) bits lost over 3 a_S steps. The rate
comparison (2 - log2 3)/3 > 1/8 rearranges to 8 log2 3 < 13, i.e.
3^8 < 2^13, checked as integers: 6561 < 8192.

(b) The C-orbit of 1 is 1 -> 4 -> 2 -> 1. On the span [0, 3) there
is one odd step (at value 1, factor 1 + 1/3 = 4/3) and two even
steps: a_S = 1, e_S = 2, P_S = 4/3, and the full ledger factor is
3^{a_S} P_S / 2^{e_S} = 3 (4/3) / 4 = 1, an exact rational
identity. The natural-rate span at the base is capacity-neutral: a
deficit reading of (a) is a statement about a coefficient, and it
becomes a statement about an orbit only with an off-base floor as
in (c).

(c) Each factor of P_S is at most 1 + 1/(3 V_S) (the termwise floor
bound of (iii), which needs no distinctness), so V_S >= 3 gives
P_S <= (10/9)^{a_S}; then 3^{a_S} P_S / 2^{2 a_S} <=
(3 (10/9) / 4)^{a_S} with 3 (10/9) / 4 = 30/36 = 5/6 exactly, and
5/6 < 1 iff 10 < 12.
Rate: capacity loss per odd step >= log2(6/5); per step (three
steps per odd step at this composition) > 1/12 iff 4 log2(6/5) > 1
iff (6/5)^4 > 2 iff 6^4 > 2 * 5^4, checked as integers:
1296 > 1250.

(d) The per-step identities for the 5x+1 mirror are odd m ->
5m + 1 = 5m (1 + 1/(5m)) and even m -> m/2, so (i) holds verbatim
with 3 -> 5 and P_S -> P5_S. At e_S = 2 a_S the P5-free ratio is
(5/4)^{a_S} > 1, and the rate (log2 5 - 2)/3 > 1/16 rearranges to
16 log2 5 > 35, i.e. 5^16 > 2^35, checked as integers:
152587890625 > 34359738368. P5_S > 1 for a_S >= 1 strengthens the
gain. QED (iv).

## (v) Scope

Prose scope notes; nothing to prove. The ledger is an inequality
consumed span-locally: it forces no repayment and excludes no
schedule, because a schedule may keep a_S large relative to e_S and
the display then binds nothing — whether real orbits realize such
spans is the entry-tracking question (L65, L94 terrain), outside
this claim. QED (v).
