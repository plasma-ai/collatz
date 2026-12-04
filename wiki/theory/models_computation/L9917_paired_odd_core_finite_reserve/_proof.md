---
name: theory/models_computation/L9917_paired_odd_core_finite_reserve/_proof
title: "Proof: A total paired-profile reserve with an exact finite test"
desc: "A 149-term signed rational profile formula is natural with quadratic floor and passes 334 declared odd-core inequalities; the specified list fails globally at 541 to 203."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T02:54:22Z
---

# Proof: A total paired-profile reserve with an exact finite test

***

All data below come from the one integer 2m and its actual successor
core 2U(m). Use the complete terminal-state machine retained with
L9883. Its two input transition tables, initial state and breadth-first
product numbering fix q(n) unambiguously; the result of L9883 is not a
premise here. For each integer floor(n/3^j)>0, align its binary word
at the most significant end. Let P_h(n) count zero digits minus one
digits at position h, using only present positions, and define

```text
Q_d(n)=sum_(h>=2) h^d P_h(n)^2,    d=0,1,2.
H=bitlen(2m),   q=q(2m),
V=(H^2 Q_0(2m), H Q_1(2m), Q_2(2m), H^4),
W=V(U(m)) if U(m)>1, and W=(0,0,0,0) otherwise.
```

The V on the right is recomputed with the image's own height. Let the
unscaled local vector be

```text
(H,H^2,H^3,H^2 k,H k^2,k^3,H^2 v2(2m+10),H^2 v2(m-1)).
```

The coefficient list in `candidate.json` uses the following keys. All
indices are zero based; s is a sign and v,a,b are the exact integers in
the list. The internal guard slot of local, mix, pair and wedge keys is
null. A wrapper
`["guard",q_i,key]` multiplies the indicated feature by [q=q_i].

| Key type | Feature psi |
| --- | --- |
| local, index 0 | H times local entry 0 |
| local, index 1 | local entry 1 |
| local, index 2 through 7 | local entry divided by H |
| mix, vector v | [v dot V]_+/H^3 |
| pair, i,a,b,s | [s(a V_i-b W_i)]_+/H^3 |
| wedge, i,j,s | [s(V_i W_j-V_j W_i)]_+/H^8 |
| prod, i,j | Z_i Z_j/H^8, with Z=(V,W) |

Here [x]_+=max(0,x). The retained 149 rational coefficients define

```text
F(1)=0,
F(m)=H^2+ceil([sum_i c_i psi_i(m)]_+),   m>1 odd.
```

There are 12 global and 137 state-guarded terms: 35 local, 38 mixed,
25 pair, 16 product and 35 wedge terms. Rational arithmetic and an
integer ceiling define F for every positive odd m, with the halt
override applied first. Consequently F is natural and F(m)>=H^2
unconditionally. Signed coefficients cannot invalidate this lower bound.
There is no height cutoff, future stopping-time query, or independently
chosen image profile. Payment at m reads the actual triple
m,U(m),U(U(m)), with each halt case handled before taking U.

For growth, the number of ternary truncations is at most H, so
|P_h|<=H and Q_d<=H^(d+3). Moreover bitlen(2U(m))<=2H: if
m+1=2^k u then U(m)<=3^k u/2 and
2U(m)<3^k u<2^(2k)u<=2^(2H-1) for m>1, with ample slack.
All local features have size O(H^2); V and W have size O(H^5).
The mixed and pair denominators reduce their bound to O(H^2), and
the wedge and product denominators do likewise. The finite rational
coefficient list therefore gives F(m)=O(H^2).

The exact executable proof of the finite clause reads
`evidence/assets/candidate.json`, `tests.json` and `prototypes.json`
under the odd-core research owner. It evaluates every retained coefficient
with Fraction arithmetic and literal full-run replay; no numerical
optimization result is a proof premise. The 334 distinct odd-core edges
have minimum integer margin F(m)-F(U(m))-w(m)=2. These include every
odd ternary unit 5 through 511, the cores required by the 191 packet
sources, and the stated creation and failed-prototype fixtures. The
216 native source tests include all 191 packet edges. The inputs were
used in construction; this is not an independent validation sample.

| Literal edge | R(source), R(target) |
| --- | --- |
| 2 to 1 | 1, 0 |
| 14 to 7 | 677, 656 |
| 16 to 8 | 4, 3 |
| 20 to 10 | 648, 647 |
| 178 to 89 | 731, 678 |
| 514 to 257 | 764, 751 |
| 560 to 280 | 704, 703 |
| 517 to 776 | 751, 750 |
| 523 to 785 | 751, 750 |
| 2^128 to 2^127 | 128, 127 |

The creation fixtures include 7*2^(k+1)-2 at k=95,127 and cores up to
261 binary digits. No infinite creation family is certified by this
finite list. The signed 3x-1 cycles through 5 and 17 and the 5x+1 cycles
through 13 and 17 are replayed. The same numeric state readout, extended
off its proving domain, telescopes to zero on each cycle and has an
unpaid edge. No control-map descent is inferred.

Along even sources of valuation one, the unconditional quadratic floor
grows faster than the O(H) outputs of a fixed rational additive tuple
with finitely many finite-centre valuations: the canonical ternary word
has O(H) letters, finite additive weights sum to O(H), and valuations
at fixed centres are O(H) away from their finitely many undefined
zero inputs. This is an explicit escape
from that output bound, not merely a feature name. A global proof for
this particular O(H^2) construction would also give a quantitative
stopping bound. Its necessity is unknown: the lossless normalization
does not make the selected quadratic algebra necessary. The all-input payment inequality for this coefficient list is false at
541->203, as [[theory/models_computation/L9924_paired_reserve_counterexample/_index|the exact native counterexample]] proves. General paired-profile construction remains open.


## Verification record

Author-recorded argument. The [[research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/evidence/_index|exact evidence]]
checks only its stated finite inputs and arithmetic reductions. No independent
review or formal verification is asserted.
