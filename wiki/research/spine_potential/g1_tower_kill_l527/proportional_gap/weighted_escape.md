---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/weighted_escape
desc: A weighted rank-55 descent lattice has a positive height budget; an explicit
  ordinary basis-deficit bound would supply integer escape.
tags: []
sources: []
created: '2026-10-27T16:00:00Z'
updated: '2026-10-27T16:00:00Z'
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/weighted_escape

***

The fixed word has $d_i=10+i$ and $g_i=\lceil3(11+i)/10\rceil$.
Its exclusion remains open. The source construction below is one
calibration of the $X_{1/10}$ leg, not all such words or all L527.
All closed deductions have author standing only.

## End-to-end sketch

1. **Proved:** L3650 forces the same original positive integer bank
   $M$ to equal the compatible dyadic bank $\rho$. The chart is
   $y=(a-2)x+\eta=2^dm$ and
   $2^{g_i+d_{i+1}}m_{i+1}=a^{d_i}m_i+\eta(2^{g_i}-1)$.
2. **Proved:**
   [[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|L3667 replaces nineteen rationality equations by five valid descent equations]].
   The degree-two field input has sixty integer coordinates, and its
   saturated constraint kernel $S_h$ has rank $55$.
3. **Proved:** the metric $E_h(U)=(2^{13h^2+80h}U,c_1(U))$ penalizes
   the input and linear output coefficient. A rational real-tail
   estimate bounds the full constant coefficient. Minkowski gives a
   nonzero input with raw value-height budget at least
   $(997/1100)h^2-O(h)$ if its output is nonzero. Integer escape
   is not implied by a nonzero input.
4. **Proved:**
   [[theory/g1_tower/L3668_proportional_gap_weighted_escape/_index|L3668 identifies the conservative bad sublattice and a sufficient escape criterion]].
   It is $B_h=\{U:c_0(U)\equiv0\pmod{3^{e_h}}\}$,
   $e_h=2h^2+29h+60$, and $[S_h:B_h]=3^{e_h}$. Every input
   outside it has primitive affine output nonzero at every integer.
5. **[GAP BASIS] Open:** obtain, cofinally, an integer basis of
   $E_h(B_h)$ whose least Gram--Schmidt length $\gamma_h$ satisfies
   $\delta_h\le h^2/20+O(h)$, where
   $\delta_h=\log_2\operatorname{covol}(E_h(B_h))/55-\log_2\gamma_h$.
   This sufficient assertion is not certified strictly weaker than
   the tape exclusion. Its relationship in strength is unknown.
6. **Proved conditional implication:** the deficit bound makes every
   nonzero bad vector longer than Minkowski's guaranteed full-lattice
   vector. That vector escapes and retains the complete height bound.
   A fixed integer $M=\rho$ would make $Q(M)$ a nonzero integer
   divisible by a power of two greater than its absolute value.

The real sum $\rho_{\mathbb R}$ is used only to bound coefficients.
It is never identified with the hypothesized integer. Full primitive
content is removed; its odd part improves the certified margin.

## Exact finite first tests

The saved witnesses are sixty integer coefficients, reconstructed
against the exact field formulas without HNF or LLL. The selected
weighted searches use only the input and linear coefficient as their
objective; compatible-bank digits are evaluated afterwards.
Here $H$ is the bit length of the full primitive coefficient norm,
and $V$ is a proved lower dyadic value.

| $h$ | input coefficient bits | $V$ | $H$ | $V-H$ | rational source-bound margin |
|---:|---:|---:|---:|---:|---:|
| 4 | 36 | 612 | 599 | 13 | -14 |
| 6 | 66 | 1082 | 1003 | 79 | 53 |
| 8 | 104 | 1670 | 1570 | 100 | 99 |

The selected search weights are $529,947,1474$ bits. They differ
slightly from the fixed formula used in the cofinal theorem.
Every listed primitive form escapes modulo three. The independently
observed values of the selected $h=6,8$ forms are $1084,1671$.
The second saved rows have actual margins $77,99$ and source-bound
margins $47,98$. The canonical field denominator of L3667 is safe;
the actual projected denominator at $h=6,8$ saves one dyadic power,
which is subtracted from $K$ before primitive division.

A different test certifies existence throughout a ball. For an actual
basis of $E_h(B_h)$, leading Gram determinants give exact squared
Gram--Schmidt lengths. Every nonzero bad vector has length at least
the least such length, independently of whether an LLL row is shortest.
The exact rational inequality

$$\gamma_h^{110}>55^{55}\det\operatorname{Gram}(E_h(S_h))$$

compares it with $R_h=\sqrt{55}\operatorname{covol}(E_h(S_h))^{1/55}$.
The following logarithms are approximate displays only; acceptance uses
integer and rational comparisons.

| $h$ | $\log_2R_h$ (approx.) | $\log_2\gamma_h$ (approx.) | $\delta_h$ (approx.) | exact separation |
|---:|---:|---:|---:|:---|
| 4 | 567.449763 | 566.103181 | 4.449943 | false |
| 6 | 1016.847295 | 1018.284725 | 4.490046 | true |
| 8 | 1578.523171 | 1583.647023 | 4.088818 | true |

Rounding $R_h$ upward to a power of two still proves separation
at $h=6,8$. Applying the rational source majorant to the entire ball gives:

| $h$ | radius exponent | raw $K$ | complete source height bound, bits | raw surplus |
|---:|---:|---:|---:|---:|
| 6 | 1017 | 1082 | 1043 | 39 |
| 8 | 1579 | 1670 | 1581 | 89 |

These finite existence certificates do not use bank evaluation or select
one favorable output after optimization. They do not prove the cofinal
deficit bound. Failure at $h=4$ does not refute it or the selected-row
construction, since the criterion is sufficient only.

## Structural continuation

[[theory/g1_tower/L3669_proportional_gap_source_connection/_index|L3669 gives the exact connection for the actual moving windows]],
and
[[theory/g1_tower/L3670_proportional_gap_source_local_divisors/_index|L3670 resolves its local source arithmetic at all primes]].
The next attack is ordinary reduction after this explicit local
integer saturation, retaining the congruence defining $B_h$.
The missing bound concerns basis shape after integral operations;
it is not the existence of the recurrence or a positive raw height rate.
The source recurrence and positive finite deficit tests are its first
tests. A generic $O(h)$-height connection and a large index are insufficient,
as L3668's diagonal counterexample proves.

The exact zero-output sublattice has rank $53$ in the finite tests
$h=2,4,6,8$. Its reported minimum reduced input bit lengths are
$7,39,72,113$; these are row lengths, not shortest-vector certificates.
Avoiding that kernel alone would still not ensure integer nonvanishing.

Changing $\eta$ reverses the constant coefficient, leaving the constraint
lattice, metric, bad sublattice and deficit test unchanged. This growing
$3x-1$ word can be excluded without excluding its constant-depth cycles.
The $5x+1$ source identities retain the chart requirement
$2^dM\equiv\eta\pmod3$, but the positive numerical budget here uses
$a=3$. Both actual constant-depth controls retain the bank root $1$.
Arbitrary depth increments, other $X_c$ words, $K_c$ and unrestricted H1
coverage remain separate obligations.

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The retained evidence specifies exact inputs, replay ranges and the selected command]].
The [[research/spine_potential/g1_tower_kill_l527/proportional_gap/residue_escape|centered lower-value residue construction]]
remains a parallel open height route; no automatic transfer of norms is claimed.
