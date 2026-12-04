---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/carry_rows
desc: "Structured Thue exclusion and charged quotient transport isolate the nonzero signed-row supplier."
tags: []
sources: []
created: 2026-10-29T04:16:06Z
updated: 2026-10-29T06:55:25Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/carry_rows

***

## Target and complete route

The target is L529, no divergent positive integer shortcut orbit.
The [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/_index|finite-cut argument]]
retains the following end-to-end route at its individual standings.
L6000 gives a finite center and growing coefficient on a hypothetical
divergent source. L10706 identifies boundedness of every fixed-cut mass
with L529 and gives its full discounted current, including exits.
L10707 pays selected endpoint-window regions but leaves all banks inactive
at a cut above a divergent source's center. L10709 reduces the least finite
center to a finite set of divergent ties; it does not reduce that set to
one source. The unpaid signed current on these histories remains open.

An arithmetic subroute seeks actual carry-kernel relations before taking
absolute values. For a common-ratio block history
$Qx_{i+1}=Px_i+C_i$, with coprime $P>Q\geq2$ and positive bounded carries,
let $A=P/Q$ and $S=C_{\max}/(P-Q)$. A coefficient row
$f=(f_0,\ldots,f_h)$ killing $M$ successive shifted carry rows gives

$$
V_i=\sum_j f_jx_{k+i+j},\quad QV_{i+1}=PV_i,\quad Q^M\mid V_0.
$$

A useful contradiction requires $V_0\ne0$ and a source price below $Q^M$.
The elementary bound is
$|V_0|\leq(m+S)A^{k+h}\|f\|_1$; a signed bound could be sharper.
For square carry matrices the signed cofactor row evaluates to
$Q^M\det(x_{k+i+j})_{0\leq i,j\leq M}$.
Descending row operations $Qr_i-Pr_{i-1}$ prove this identity.
After removing row content, prove divisibility again from the integer
recurrence. Full source-pair content is a separate quantity and must also
be retained.

## Which links are established

| Link | Standing and consequence |
| --- | --- |
| Repeated positive words | L10710 pays growing literal repetitions; unrestricted binary combinatorics does not supply their occurrence. |
| Consecutive singular windows | L10713 proves a proper recurrence on a specified inner frame; the entire old interval need not satisfy it. |
| Fixed-order framed recurrence | A two-letter state count gives periodicity after $2^r+r$ carry entries and a source-priced length bound. Growing order can exceed that threshold. |
| Thue carry relation | L10712 constructs subexponential primitive rows and proves eventual nonzero evaluation when $Q^2>P$. |
| Shifted or unequal-length Thue encodings | L10712 pays every fixed shift and pairs `uv` with `vu`; any two fixed nonempty shortcut words are covered for exclusion of divergence. |
| Arbitrary variable parity | L10714 proves the exact phase-weighted integer relation and quotient transport. |
| Positive ordered rows | L10715 gives nonvanishing and a normalized center at most Z under the divergence-side hypotheses; the primitive arithmetic price is still unpaid. |
| Native source saturation | L10716-L10718 retain odd content and attain a unit value below Z in the stated conditional native class; its price approaches one from above. |
| Useful nonzero row for every divergent source | Open: neither low rank, small row height nor the quotient image alone pays the full source-weighted representative. |

The three precise claims and their proofs are
[[theory/models_computation/pair_trace/L10712_shifted_morphic_thue_exclusion/_index|the shifted morphic Thue exclusion]],
[[theory/models_computation/pair_trace/L10713_framed_hankel_recurrence/_index|the framed recurrence theorem]], and
[[theory/models_computation/pair_trace/L10714_phase_weighted_quotient_transport/_index|phase-weighted quotient transport]].
All are author-recorded tier 0. No general automatic-tape exclusion,
independent verification or solution of L529 is asserted.

## Exact failures and their repairs

A native 9/8 carry word $5,5,5,5,5,5,7$, realized at source 1572859,
has two consecutive zero order-four endpoint minors but no proper order
at most three recurrence on all eight endpoints. L10713 retains the omitted
terminal endpoint explicitly and gives order two on the inner six entries.
This repairs the singular-window step, while leaving intermediate growing
orders open.

For variable parities, killing the unweighted parity matrix is insufficient:
source 27 with row $(0,0,1)$ gives recurrence defect $-124$.
L10714 repairs the identity using nonnegative powers of three in both the
carry matrix and endpoint weights. Removing those weights would reintroduce
the false common-ratio inference.

The shortest rows may all evaluate to zero. At the fixed sources 27 and 31,
rectangular kernels contain many primitive source forms proportional to
$m-27$ or $m-31$. Whole coefficient gcds do not change their zero values.
Saturated-kernel LLL tests give the following finite outcomes; these are
chosen-basis observations, not optimum lower bounds.

| Source | Horizon | $(M,h)$ | Basis rows with price below $2^M$ | Nonzero basis evaluations |
| --- | --- | --- | --- | --- |
| 27 | 22 | (8,14) | 0 | 4 |
| 31 | 22 | (8,14) | 0 | 4 |
| 27 | 55 | (22,33) | 10 | 2 |
| 31 | 55 | (22,33) | 10 | 2 |
| 27 | 100 | (40,60) | 19 | 2 |
| 31 | 100 | (40,60) | 19 | 2 |
| 27 | 200 | (80,120) | 50 | 0 |
| 31 | 200 | (80,120) | 53 | 0 |

Every short row in this table has zero value. The same original sources are
used throughout. These convergent samples diagnose a proposed norm; they
do not refute an estimate restricted to divergent histories.

## Charged ordered quotient as the live repair

For fixed source and cut, let $L$ be the saturated integer carry kernel,
let $b_j=3^{s_j}x_{k+j}$, and write $b\cdot L=g\mathbb Z$.
Row insertion first pulls back along a diagonal matrix with entries one or
three. In the pulled-back lattice choose a value generator $q$ and let
$Z$ be the zero-value sublattice. If the new row is $\ell$, set
$a=\ell(q)$ and $\ell(Z)=d\mathbb Z$. When $d>0$, the value generator
is multiplied by $d/\gcd(d,a)$, but its representative needs a lift
$z_*\in Z$ with $\ell(z_*)=d$:

$$
f_{\rm new}=\frac d{\gcd(d,a)}q-
             \frac a{\gcd(d,a)}z_*.
$$

Thus signed overlap between the representative and the zero-value lift is
the possible gain. The gcd formula alone supplies none.
At source six, with unchanged phase weights $(6,9,15)$, the image generator
doubles from six to twelve while the exact minimum generator price rises
from six to thirty. Free price doubling is false. The actual correction
is $(1,-1,1)=2(1,0,0)-(1,1,-1)$, with source pair $(7,6)$.

Column insertion has a different boundary. If the last coefficient projects
to $t\mathbb Z$ and $q_{\rm col}=(z,t)$ is a chosen lift, set
$r=b_{\rm old}\cdot z+tb_h$. Then the new image is
$\gcd(g_{\rm old},r)\mathbb Z$. Both the terminal term $tb_h$ and the
coefficient-space Bezout lift must remain. Removing the terminal term in
the source-six example changes twelve to minus three, destroying divisibility.

The first row-update tests include 27/31 at $h=33$ and
$M=20,21,22,23,24,30,40$. The nonzero images at successive rows are
$2^M\mathbb Z$ and $2^{M+1}\mathbb Z$; at $M=40,h=33$ they vanish.
For 27 at $M=21$, $d=6$ and $\gcd(d,a)=3$, so even a larger innovation
gcd need not improve the multiplier. The first column tests are:

| Source | $(M,h)$ | Last-coefficient generator $t$ | Chosen value $r$ | Chosen lift price | Terminal charge |
| --- | --- | --- | --- | --- | --- |
| 6 | (2,2) | 1 | 12 | 30 | 15 |
| 27 | (8,14) | 1 | 256 | 1064 | 309 |
| 31 | (8,14) | 1 | 0 | 1366 | 350 |
| 27 | (22,33) | 1 | 0 | 23780 | 957 |
| 31 | (22,33) | 3 | 0 | 77438 | 3237 |
| 27 | (40,60) | 1 | 0 | 1258187010 | 35 |
| 31 | (40,60) | 1 | 0 | 1582918330 | 40 |

These representatives use exact weighted nearest-plane and median reduction
in the old-kernel coset; their prices are upper bounds. Large arbitrary
Hermite coordinates are not used as lower bounds. Cheap new columns often
add zero-value relations without paying the nonzero direction.
All inputs and checks for both tables are in
[[theory/models_computation/pair_trace/L10714_phase_weighted_quotient_transport/evidence/_index|the quotient evidence]].

## Exact remaining estimate and next test

For every hypothetical divergent ordinary positive source $m$, produce
some finite ordered window $(k,M,h)$ and an actual integer carry-kernel row
$f$ such that

$$
W_0\ne0,\qquad \sum_{j=0}^h|f_j|3^{s_j}x_{k+j}<2^M,
\tag{*}
$$

or a proved signed upper bound $|W_0|<2^M$ retaining the same data.
All phase factors, zero-value carry-innovation lifts, terminal columns,
original-source coefficients and their whole gcds must be charged.
L10714 then gives a contradiction. This universal conditional supplier is
equivalent to L529 by its implication and the converse vacuity; no strictly
weaker keystone classification is made.

The live next attempt propagates an actual representative jointly with its
zero-value lift under overlapping row and column updates. Seek a signed
amortized price that pays both corrections rather than estimating each
independently. Its first test is already the explicit transition and column
family above: it must reproduce the source-six price rise, account for the
zero-valued additions at 27/31, and preserve every original-source term.
An uncharged gcd contraction is ruled out; a source-conditioned signed
cancellation bound on these exact updates remains unproved. Simply enlarging
a rank census or assuming a useful row from lattice volume does not supply it.

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/ordered_cones/_index|The positive-cone construction supplies rows for this transport with a paid real center]].
It also solves their two-dimensional source lattice and retains the exact
31-at-horizon-22 exchange outside the smaller graph-flow class. Projected
unit certificates telescope to zero at the original source, so the remaining
attempt must carry the full phase rows together with the cut current.
The strict source-price inequality remains open; positivity alone is supplied
by L10715, and is not the missing input.

## Controls and integrality

All characters, carries and row weights refer to one fixed ordinary integer
at every horizon. Finite residue realizers validate structured identities;
they never replace that integer in an infinite argument.
For the minus cycle 5,7,10 the positive pole and positive-center payments
fail, and the tested homogeneous supplier is defeated. For 5x+1 the fair
quarter-power factor exceeds one; dense morphic words also lose $Q^2>P$.
Neither control assumes a divergent five-map orbit.
Translated all-odd sources $2^H-1$ pay their growing source factor and test
only the forbidden translation-uniform estimate. The native original
27/31 windows retain the interval $I_{16}$ endpoints and, where canonical
comparison is used, depth $H-1$, scaled cutoff and original weight.
