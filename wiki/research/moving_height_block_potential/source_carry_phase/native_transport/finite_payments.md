---
name: research/moving_height_block_potential/source_carry_phase/native_transport/finite_payments
desc: |
  Exact whole-core moment and carry flows, shared-capacity cuts, and high-height failures of pointwise zero-defect supplier sharing.
tags: []
sources: []
created: 2026-10-29T11:29:23Z
updated: 2026-10-29T11:29:23Z
---

# research/moving_height_block_potential/source_carry_phase/native_transport/finite_payments

***

All statements use the unchanged core, all-exchange graph and allowances of
[[research/moving_height_block_potential/source_carry_phase/native_transport/_index|the native transport construction]].
They are author-recorded finite certificates. The all-height inequalities
remain open.

## Complete native moment payments

Positive demand is rounded upward and negative supply downward at scale
2^32, using rational enclosures of the 64th roots in delta M. An exact
integer supplier-sharing pass offers floor(S_v D_u/L_v) on each edge,
then rounds recipient capping downward. Both supplier and recipient
conservation are checked. Repeating on the remaining capacities never
reuses spent supply. Ratios below are to L_p, not to a selected cell norm.

| h | sources | k=t / k=t-1 | one-pass upper | four-pass upper | optimal all-exchange residual interval |
|---|---:|---:|---:|---:|---:|
| 12 | 311 | 97 / 214 | 0.404997396 | 0.322477326 | (0.26177333,0.26177335) |
| 16 | 5118 | 1624 / 3494 | 0.388455243 | 0.234248096 | (0.1404478476,0.1404478516) |
| 20 | 56571 | 17674 / 38897 | 0.341793722 | 0.147716846 | (0.0518064741,0.0518064786) |

Fresh source enumeration checks the exact first-word, first-boundary and
full second-word affine identities. The 64-bit flow implementation uses
128-bit products, explicit total-capacity bounds and a matching cut
certificate. The enclosure-width sum bounds the difference between the
rounded optimum and the true optimum. At h20 that sum is 1239842 units
of 2^-32. A separate Python-integer implementation reconstructs and checks
all 54 depth/mode flows at h12; this is implementation diversity within
author evidence, not independent mathematical review.

The lexicographic greedy all-exchange allocation also pays complete cores:
at h20 its residual is 72357667491177 units of 2^-32, below
0.256290600 L_p; at h22 it is 284176270656040 units, below
0.288968649 L_p. The h22 core has 207193 sources, with families
66139 and 141054. These are separate feasible allocations; their order
is not presumed optimal.

## Exact failures of restricted allocation

At h16 the optimal adjacent-only exchange residual exceeds
1.0166092550 L_p. Thus no matching order on that graph fits its allowance
there. At h20 the corresponding optimum is below 0.963 L_p, so the
failure is not a monotonic assertion about height.

Alternatively restrict edges to equal pre-increment triples
(P,Q,K)=(t+w_(r-1),A+r-1,H-r+1). At h20 isolated positive vertices alone
cost more than 1.3676992131 L_p, and optimal flow leaves more than
1.5027162553 L_p. The same isolated-cost failure holds at h12 and h16.
Unequal native weights cannot be discarded in the successful finite
all-exchange certificates. These examples refute proposed certificates
asserted at all these heights; they do not refute a restriction stated
only for h>=71.

Individual coverability also does not imply simultaneous coverability.
At h12, depth 1, the retained `evidence/assets/shared_supply_cut.json`
lists 57 positive originals and all their 68 negative exchange neighbors.
Every positive has individual supply exceeding its demand by at least
1706542796 units of 2^-32. Their positive upper capacities total
92759334078 units, but their negative lower capacities total only
92487141560. Subtracting every relevant enclosure width still gives
a true shared-capacity deficit of at least 272192393 units of 2^-32.
The evidence recomputes the complete neighborhood from a fresh native
census; it does not trust a stored success summary.

## Full original-carry payment

At h20, exact intervals for M, R^(1/32), and Z^(1/32) give intervals
for every Y difference. Integer-root inequalities certify the enclosures
and the sign of each increment. The full original identity
2^AA n=3^T x+CC is checked at every active reveal for all 56571 sources.
The two raw first families are unchanged. With output scale 2^20,
the one-pass residual is at most

    115836788551725 * 2^-20 < 0.04667709510 L_Y.

Four passes cost less than 0.01869797916 L_Y. The optimal all-exchange
residual lies in (0.00621942265,0.00621942660)L_Y. This pays the actual
carry together with the moment at this finite height. It is not a
uniform extension of the
[[research/moving_height_block_potential/source_carry_phase/native_transport/paired_sources|sparse infinite pair theorem]].

## High-height competition, with all suppliers' demands retained

For a selected positive source, enumerate every admitted negative
one-exchange neighbor. For each donor enumerate all its admitted positive
neighbors, including those outside the selected four-source cell. This
computes the actual denominator L_v and hence the globally defined rho_u
of supplier sharing, using only neighborhoods of radius two.

The exact source-word inversion and exchange carry formulas keep all
native height and power guards. The retained type histograms enclose every
L_v; rational division is rounded outward at scale 2^40. The following
intervals therefore include full competition for each donor:

| h | r | original x | interval containing rho_u |
|---|---|---:|---|
| 75 | 72 | 50781706253437442251879 | (1.0107786968,1.0107787069) |
| 75 | 72 | 60226439219176732679271 | (0.7381461720,0.7381461809) |
| 75 | 72 | 69671172184916023106663 | (0.7256782487,0.7256782620) |
| 90 | 83 | 1246201574395779596013403703 | (0.8955026585,0.8955026776) |
| 90 | 83 | 1865171594038469733462965815 | (0.6314491773,0.6314492009) |

Thus the stronger assertion rho_u>=1 for every active positive source
is false even for h>=71. This refutes zero residual for the specified
allocation rule, not existence of some other flow paying these sources.
The h75 computation examines 946498 word profiles and 1669 donors;
the h90 computation examines 1352207 profiles and 1463 donors. Every
profile's source congruence and first full carry are checked exactly;
89 and 110 spaced admitted profiles additionally undergo direct native
word and proper-prefix replay.

The positive-part price remains viable on these tests. At those selected
depths, the total residual of the displayed positives is below
2.09e-21 L_p and 1.96e-27 L_p, respectively. No other source or depth
is paid by those two numbers. The unknown global input is the total
weighted population of deficient neighborhoods.

The selected originals come from the cells

    h=75: x=3558041424740990114919+2^73 q, q=4,5,6,7;
    h=90: x=8261535110399321114279479+2^88 q, q=4,5,6,7.

If only these four positive demands request supply, their complete local
Hall tests have zero deficiency at every proper depth. The union of
admitted originals has size 4515 at h75 and 6232 at h90; the smallest
tested nonempty Hall slack is respectively 52263116138 and 29015163987
units of 2^-32. There are respectively 77 and 89 positive-demand depths.
This does not contradict the global rho failures: other sources compete
for the same donors. No local Hall certificate permits reusing a donor's
capacity for every other selected cell.

## Edge-energy first tests and a precise failed simplification

For (HE) applied to the rational-outward capacity model, integer
square-root enclosures give whole-core bounds below 0.552458326 L_p at
h12 and 0.586506578 L_p at h16. They certify feasible finite payments
of the true capacities as well. They are larger than the direct sharing
upper bounds in those examples. No monotonicity of the expression (HE)
under outward rounding is needed. Its uniform sum remains open.

One valid but weaker estimate uses |A-B|<=sum|mu-nu|, bounds that sum
by the radical in (HE), then applies Cauchy-Schwarz across depths.
It has the scalar form

    U=sum_r I_r+sqrt([sum_r(A_r+B_r)]^2-4[sum_r J_r]^2).

Exact enclosures of the actual capacities give U>1.0511255634 L_p
at h12 and U>1.2933233138 L_p at h16. This particular upper expression
fails the finite construction test. It is not a lower bound on the
actual signed debt and does not refute other energy bounds. Assuming
a small native signed imbalance without proof would import unresolved
terminal moment payment.

## Evidence contract

Run the full
[[research/moving_height_block_potential/source_carry_phase/native_transport/evidence/_index|native transport evidence entry point]].
It regenerates populations and flows, replays the retained cut, checks
all displayed exact comparisons, and preserves the original and native
control panels. Generated flow inputs, donor histograms, binaries and
diagnostic output are disposable. The exact shared cut is retained as
an input; high-cell sources and complete finite domains are specified
above and in the checker. Finite successes provide no all-height bound
and raise no verification tier.
