---
name: theory/g0_cycles/nonlinear_supported_generation/L9105_accepted_nonlinear_row_packets/_proof
desc: "Exact supported recipes, quadratic-span certificates, native conductors and the separation of formal and accepted quotient closure."
tags: []
sources: []
created: 2026-10-28T11:51:57Z
updated: 2026-10-28T11:51:57Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9105_accepted_nonlinear_row_packets/_proof

***

Write P_d(n)=3n+d, Q_d(n,m;k)=(P_d(n)P_d(m)/P_d(k)-d)/3 and
B_d(n,m)=(P_d(n)P_d(m)-d)/3. An accepted row is a positive odd input
and its actual positive odd successor on the already frozen source
prime support. Endpoint completion adjoins the actual row at a known
successor only after its own successor is checked on that support.

All cyclic sources below are fixed exact lists in
`wiki/research/g0_cycles/nonlinear_supported_generation/row_operations/evidence/assets/cyclic_sources.json`.
The evidence checks every cyclic row, distinctness of states, canonical
minimum and the clocks. Recipes contain only explicit operations on those
sources and already accepted rows. They do not use a cached search verdict.

## An ordinary unit row from one positive path

Follow the positive ordinary shortcut path from 2639 to its first visit
to 5. Freeze all those states as support donors; take the original row
inputs to be the path excluding its last state 5. Among the row inputs
are 593,23,233, and

    (3*593+1)*(3*23+1)/(3*233+1)=1780*70/700=178,
    Q_1(593,23;233)=59,    T_1(59)=89,    a(59)=1.

Both 59 and 89 divide source-state products. The exact GF(2) calculation in
the evidence forms all source row classes 3n(3n+1), and verifies that
3*59*178 lies outside their span. The ratio correction is 13639/13747;
it is supported and has zero 2- and 3-valuations. This is a literal
ordinary integer unit row from one positive integer path, but the path
is not periodic and no new cycle is asserted.

## Quotients and endpoint completion at offset 137

Freeze the native source at 41, of primitive period 40 and exponent sum 72.
The following five quotients and four endpoint completions are accepted:

    Q_137(173,673;337)=365,       T_137(365)=77,
    Q_137(77,337;173)=169,
    Q_137(41,727;119)=361,
    Q_137(727,1273;499)=1825,
    Q_137(169,361;1825)=1,
    1 -> 35 -> 121 -> 125 -> 1.

Every unchanged argument is an actual source state. The new rows are

| input | output | exponent |
| ---: | ---: | ---: |
| 365 | 77 | 4 |
| 77 | 23 | 4 |
| 169 | 161 | 2 |
| 361 | 305 | 2 |
| 1825 | 1403 | 2 |
| 1 | 35 | 2 |
| 35 | 121 | 1 |
| 121 | 125 | 2 |
| 125 | 1 | 9 |

Their inputs and outputs factor over {5,7,11,13,19,23,61,73}, all paid by
the source states 65,287,803,817,989,1525. For every quotient the retained
ratio correction is nm/(kQ); its dyadic and 3-adic valuations are zero.
Thus the new literal ratio has characters a and -1, respectively.

For the source row classes 3n(3n+137), the parity functional summing
valuations at

    2,5,19,31,41,61,67,73,83,97,103,107,139,173,337,647,727,787,877,1627

vanishes on all original source classes and is one on the new rows at 1
and 121. This explicit dual certificate proves their span escape; the
evidence checks it and independently performs GF(2) elimination.

The target has exponents (2,1,2,9), conductor
D=2^14-3^4=16303=137*119, and carry 119 at input 1. Its occupation is one
on each of its four distinct rows, and all endpoints match. The native
initial state is 137*119/D=1, whereas the ordinary unit initial state
is 119/D=1/137. The decrease in native minimum 41 to 1 and period 40 to 4
therefore gives no ordinary cycle or ordinary primitive-rank descent.

## Accepted binary closure versus a formal Laurent formula

For this source, degree-one membership of a target top P_d(x) is exactly
integer multiplicative membership of 3P_d(x) in the generators 3P_d(n_i):
the 3-adic coordinate of that identity forces total coefficient one.
Integral lattice elimination retains explicit signed coefficient vectors,
and exact numerator/denominator multiplication verifies every successful
certificate. All four target tops above have such certificates.

Accepted binary derivations are stricter. Starting with the 40 source
inputs, exhaustive accepted quotient closure adds respectively

    19,10,11,18,37,51,30,17,4,0

new inputs. The resulting 237-element set contains 1 but excludes 35,121,125.
Each row has a derivation from earlier rows. The evidence then independently
tests every ordered denominator and unordered numerator pair from the final
set, with repeated numerators allowed, and checks that every accepted
result is already present. There is no height cutoff. Induction on a
binary expression proves that this is the complete accepted closure.
Consequently the formal degree-one target top at 35 has no accepted binary
derivation in this grammar. Endpoint completion is an actual additional
operation, not an implicit consequence of a group identity.

## A mixed accepted construction at offset 313

Freeze the source at 47 of period 49 and exponent sum 92. The following
fourteen new rows are obtained with accepted operations:

    Q_313(179,433;929)=43,
    T_313(43)=221,                 T_313(221)=61,
    Q_313(397,433;61)=1525,
    Q_313(433,497;251)=805,
    Q_313(1361,7949;419)=22445,     T_313(22445)=1057,
    Q_313(805,1057;61)=6283,        T_313(6283)=9581,
    B_313(43,67)=75625,            T_313(75625)=56797,
    Q_313(1525,9581;56797)=173,
    T_313(173)=13,                 T_313(13)=11.

The final row 11->173 closes the target. Every original argument occurs
in the frozen source, and the evidence factors every new input and actual
output over that source support. It also checks exact top identities.
No prime is added to the support.

Modulo 313, source states are quadratic nonresidues; 2 and 3 are residues.
The product step crosses to the residue class. Its ratio correction
3nm/B has valuations v2=0 and v3=1, restoring the product's 3-adic
character from -2 to the literal row's required -1. Quotient corrections
have both valuations zero. The general invariant that explains this
choice of repair is proved separately in
[[theory/g0_cycles/nonlinear_supported_generation/L9106_source_characters_and_phase_obstructions/_index|L9106's source-character lemma]];
the finite recipe is verified directly and does not assume that lemma.

The target (11,173,13) has exponents (1,6,5), occupation one on each row,
conductor 4069=313*13 and carry 143 at input 11. Its unit-normalized initial
state is 143/4069=11/313, nonintegral. This proves the stated native
construction and precisely identifies the missing ordinary obligation.

## Partial factors at offset 5

The frozen source at 347 has period 17 and clock (17,27). Its state-divisor
graph contains the distinct cycle (23,37,29). All three states are positive
divisors of source states: 23 and 29 divide 667, and 37 divides 407. Its row
tops can be obtained with repeated donors as

    (3*541+5)/22=74=3*23+5,
    (3*1777+5)/46=116=3*37+5,
    (3*1777+5)/58=92=3*29+5.

The target exponents are (1,2,2), so D=5 and carry 23. Its states are all
above the offset 5, but unit normalization still gives 23/5. The donor 1777
is used twice; no one-to-one divisor comparison applies. The state-group
constraint v23=v29 in the source prevents separating those factors inside
that group, while the literal divisor operation does separate them.

**Verification.** All statements are author-recorded. The local evidence
rebuilds every source and row, checks integer occupation and endpoint
matching, and fails on any obligation even under Python optimization.
The conductor checks never replace native integrality by ordinary
integrality. No proof of an ordinary cycle supplier is claimed.
