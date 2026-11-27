---
name: theory/g2_divergence/pole_excursions/L8394_changing_word_core_payment/_proof
title: "Fixed-word core payment does not bound recharge at a switch: proof"
desc: "Exact argument with ordinary guards, controls, and limitations."
tags: []
sources: []
created: 2026-10-27T21:49:07Z
updated: 2026-10-27T21:49:07Z
---

# Fixed-word core payment does not bound recharge at a switch: proof

***

The words A, B, C are explicitly defined in L8391 and the retained
cycle recipe. Direct substitution proves

    2^L delta_W(F_W(x))=3^a delta_W(x).

For a positive expanding word, delta_W(x)>0 at every positive x.
Each literal repeat therefore spends exactly L binary factors of this
nonzero integer, forbidding infinite fixed-word repetition on one
ordinary positive source. This statement does not control a word change.

For A and B, let alpha_A=3^1482-2^2135 and
alpha_B=3^2862-2^3906. Their cross determinant
alpha_A C_B-alpha_B C_A has exact binary valuation 121.
The paired output words first differ after 120 common ones, and their
input words first differ after 121 common bits. Both delta coefficients
are odd, so this is the exact distance between their binary roots.

Prescribe A B^r A and one extra input bit for the 206 guard. Its binary
cylinder has an odd local source x; a mod103 lift imposes x=3 mod206
and x>3, hence y=(x-3)/206>0. The extra input bit makes the terminal
input odd. The closed affine identity gives its residue 3 modulo 103,
so the terminal output (x_end-3)/206 is an integer. A nonintegral
intermediate output would have a power of 2 in its reduced denominator;
neither forward branch could remove it. Hence all intermediate outputs
are integers, and their next-step integrality forces the prescribed
parities. Starting positive, these literal steps remain positive.
Thus the deterministic residual law gives the claimed paired history.
At the start of the final A, the B core has valuation exactly 121.
The fixed-word identity propagated backward through the r B copies
gives 3906r+121 at their start. The distinct A root then has valuation
121 there, and propagating backward through the first A gives 2256.
This proves all three valuations for every r>=1. A bounded recharge
depending only on the fixed pair and the old core is impossible.

Four full-original witnesses prepend whole(808) and the two bursts
E(-208,134), E(-44,200), using the original CRT construction of L8391
without its additional mod3 lift. Their exact source bit lengths are
18658,22562,30375,46000 for r=1,2,4,8. Each retains one unchanged
ordinary m, every displayed P_n>=1, endpoint K_m<(n+1)/10, and full
endpoint depths (3,360) then (3,600). The first A has minimum companion
depth 100, certified by backward propagation from its full terminal
depth. These are finite ordinary results; their stronger minimum-source
failure is explained in L8391.

## Complete primitive-center accounting

For a periodic center z_V=-C_V/(3^{a_V}-2^{L_V})<0 and a complete
input prefix P of length t, pull back

    rho=(2^t z_V-C_P)/3^{O_P}=u/v,

in lowest terms, v>0. The denominator is odd and rho<0. Actual binary
admissibility of P followed by V implies

    2^{t+L_V} divides vn-u,
    0<vn-u<=(n+1)(v+|u|).

Thus a sufficient contradiction for one fixed ordinary n would be
unbounded t+L_V-log2(v+|u|). Positivity gives nonvanishing, but an
actual-source height supplier remains unproved.

For b=3-206/2^31 the exact contacts are v3(z_A-b)=701,
v3(z_B-b)=1401, v3(z_C-b)=2800. Pulling z_B through A cancels 701
ternary powers; pulling z_C through B cancels 1401. Pulling z_C
through the complete AB cancels only 1401, not their sum. These
cancellations follow from exact numerator valuations; the already
primitive center denominator is coprime to 3, so no further hidden
factor from it can cancel under the binary multiplication.

Let P0=whole(808) followed by E(-208,134),E(-44,200).
The exact primitive heights lie in the following open intervals for
Q=t+L_V-log2(v+|u|):

| prefix | terminal word | canceled ternary powers | precision t+L_V | Q |
|---|---|---:|---:|---:|
| A | B | 701 | 6041 | (99,100) |
| B | C | 1401 | 11603 | (225,226) |
| AB | C | 1401 | 13738 | (4,5) |
| P0 A | B | 701 | 16515 | (95,96) |
| P0 AB | C | 1401 | 24212 | (0,1) |

All interval comparisons use integers, not rounded logarithms. The
cylinders are distinct; an AA witness is not asserted to realize ABC.

## Two-row bank and scope of its obstruction

Pull z_A through P0 and z_B through P0 A, obtaining positive rows
(q_A,p_A), (q_B,p_B), for forms q n+p. Their determinant has
binary valuation 12730. On A B^r A, align the first row by multiplying
it by 2^{3906r}. The determinant valuation becomes M=12730+3906r.
Since q_B is odd, the odd saturation is precisely

    {(a,b) in Z^2: aR+b=0 mod2^M}, R=-p_B/q_B=n mod2^M.

Both rows belong to that kernel; odd saturation preserves membership.
Removing all odd factors from the determinant gives index 2^M, equal
to the kernel's index, proving equality. A canonical positive row can
have poor height; it does not represent the optimal positive cone.
Four retained alternative rows have precision-minus-height approximately
9625.99,10269.61,14177.71,27558.90. Their congruence and positivity
are checked directly; no optimizer-completeness theorem is needed.
L8393 proves the exact eventual plateau for the whole positive cone
of a fixed ordinary source. Additional literal word restrictions lie
outside that obstruction.

The closed paired A B affine identity has a nonzero constant residual
for each unchanged 3x-1 and 5x+1 comparison. The core and lattice
identities themselves have cousins and cannot prove global source
coverage. No infinite ordinary counterexample or all-bank impossibility
is claimed.
