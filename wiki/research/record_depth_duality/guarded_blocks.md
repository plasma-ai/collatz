---
name: research/record_depth_duality/guarded_blocks
desc: |
  Least-input growth for full guarded mechanical block maps is the
  restricted arithmetic test for dense crossings. Exact finite minima,
  zero-growth plateaus and the remaining renormalization inequality.
tags: []
sources: []
created: 2026-10-27T13:35:37Z
updated: 2026-10-27T16:36:33Z
---

# research/record_depth_duality/guarded_blocks

***

[[theory/models_computation/L7952_guarded_mechanical_blocks/_index|L7952]]
gives a suffix-positive family beginning with two odd inverse steps, then
one odd bit in each block of length
$e_i=\lfloor i\log_2 a\rfloor-\lfloor(i-1)\log_2 a\rfloor$.
It is a restricted hard instance; no assertion reduces every dense-crossing
word to this family.

For $a=3,c=1$ the block entrance is updated by the fixed mechanical
sequence of guarded operators

$$
A(z)=(2z-1)/3\ (z\equiv2\pmod3),\qquad
B(z)=\lfloor4z/3\rfloor\ (z\not\equiv0\pmod3).
$$

Real slope products are bounded above and below, because the accumulated
block length differs from $q\log_2 3$ by less than one. A real rounding
budget spends only a bounded amount per block and gives at most a
linear-size duration estimate. The needed improvement must use the
dependence between successive residue guards of the same integer.

## A precise supplier to test

Let $M_a^c(q)$ be the least original endpoint admitting a literal path
in this $q$-block family, including the two initial odd inverses. An
eventual estimate

$$
M_3^+(q)\ge c_0 2^{\eta q},\qquad c_0,\eta>0,
$$

would give a logarithmic duration bound for this family. It would not by
itself prove the unrestricted depth estimate. The exact density
$2^{-q-\{q\log_2 3\}}/9$ proves no such bound on the least endpoint.

The [[research/record_depth_duality/guarded_maps|full guarded construction]]
groups the driver at continued-fraction lengths, keeping its phase,
admissible input sets and every correction. Exact CRT concatenation and
ordered intersection queries are available. Resetting the phase and
exact supermultiplicativity of scalar minima are false. An eventual
lower bound permitting plateaus remains open.

[[theory/models_computation/L7955_mechanical_window_depth/_index|L7955]]
proves $q=O(y^{1-1/\log_2 3}\log(y+1))$ at multiplier three.
It gives a polynomial endpoint lower bound and a large-minimum
consequence for this restricted plus family. It is not the exponential
estimate above. The open
[[theory/models_computation/L7957_mechanical_gap_survival/_index|uniform gap-survival bound]]
would supply that improvement through the proved single-path bridge in
[[theory/models_computation/L7956_native_gap_duality/_index|L7956]].
All-wide coverage and the independent FAST assertion remain unproved.

## Complete finite tests

The [[research/record_depth_duality/evidence/_index|evidence]] enumerates
all classes through $q=30$ for $a=3$ and $q=12$ for $a=5$.
Distinctness is checked at each level. For the minus sign, it moves the
least class representative above the exact threshold
$\max_s R_s/(a^{K_s}-2^s)$ before comparing literal minima. Thus cycle
words remain native classes without being counted as strict record paths.

| Map | Blocks $q$ | Length | Classes | Least literal endpoint |
| --- | ---: | ---: | ---: | ---: |
| $3x+1$ | 12 | 21 | 128 | 67715 |
| $3x+1$ | 20 | 33 | 2048 | 2318813 |
| $3x+1$ | 30 | 49 | 131072 | 27702048275 |
| $3x-1$ | 20 | 33 | 2048 | 1382266 |
| $3x-1$ | 30 | 49 | 131072 | 10169698123 |
| $5x+1$ | 12 | 29 | 13824 | 8583 |

For $3x+1$, the minimum is 593 throughout $q=5,\ldots,9$; for
$5x+1$ it is 8583 throughout $q=6,\ldots,12$. These refute a positive
charge at every macro extension. They do not refute an eventual
exponential lower bound with constants and an unspecified threshold.

The full finite maps at $q=5$ and $q=12$ have respectively 4 and 128
different affine corrections for $a=3$. Replacing one of those driver
blocks by a single affine word loses native branches. Their complete
guarded maps have been explicitly constructed. The phase-preserving
ordered query also reproduces the 30-block minimum from 1152 component
branches, without expanding all 131072 combined branches. Its running
time has no proved asymptotic bound. The
[[research/record_depth_duality/gap_survival|gap-survival continuation]]
has an all-phase first test and a specific unproved global reset estimate.
