---
name: theory/models_computation/L10953_correlated_joint_bank_certificates/_proof
title: "Joint domains, exact features and certificate reduction"
desc: "A complete finite specification and exact primal-dual reduction, with ordinary counterexamples and open scopes."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Joint domains, exact features and certificate reduction

***

Let S(n)=oddpart(3n+1), including S(1)=1 when evaluating features, and let
T(n)=(3n+1)/2 for odd n>1 and n/2 for even n. Every payment row (n,y,k)
below is a literal path S^k(n)=y with n>1, positive integer vertices, and
all odd sources prime to 3. Thus an all-unit payer must drop by at least k.
Each feature is zero at n=1. Indexed products mean q(n)r(S(n)) with the
image of this same n; their endpoint differences involve S(S(n)) as well.

## The unchanged joint domains

The 405-row domain consists, in order, of the following rows.

1. The 331 GE core rows. Take record zero of
   `L9501_gated_reader_cone_obstructions/evidence/assets/branching_cores.json`
   in this chapter. Of its 339 indexed sources nu, remove exactly
   {1,4,5,9,32,36,87,90}. For each retained nu, let s=1 when nu=1 modulo
   128 and s=-1 otherwise. Set

       G(nu)=(243nu-115s)/128,
       n=(18nu-269)/115,  y=(18G(nu)-269)/115,  k=5.

   The checker verifies nu>=98, nu=98 modulo 115, nu=+/-1 modulo 128,
   both integral endpoints and their paired image guards. The canonical
   source is n=13 modulo 18, and its literal seven-step shortcut tape is
   1101110 or 1110110. There are five odd steps, all on units.
2. The 65 odd-unit edges whose sources are the `edges` list in
   `L9496_reset_and_binary_affine_duals/evidence/assets/binary_dual.json`,
   in the order retained there; each has y=S(n), k=1.
3. The edge 17 ->13, followed by all eight successive odd edges starting
   at 51978239, each with margin one.

The 1294-row domain appends the run-swap rows of
[[theory/models_computation/L10952_literal_run_swap_constraints/_index|L10952's literal family]]
for j=1 through 30 and then R=1 through 30. Take the least positive odd
psi satisfying 2^(R+1)psi=1 modulo 3^j, and set

    theta=(2^(R+1)psi-1)/3^j,
    n=2^j theta-1,  y=2^R psi-1,  k=j.

Omit n<=1. If n is divisible by 3 replace it by S(n) and k by j-1; omit
zero margins or a resulting n<=1. This yields exactly 889 appended rows.
There are 1181 distinct endpoint pairs in the full list, a maximum source
length of 61 bits, and a maximum endpoint length of 77 bits. The retained
`joint_rows.json` is checked for equality with a fresh reconstruction, not
merely for the literal validity of whichever rows it contains. Duplicate
rows remain in every full replay.

The cited older files specify exact finite input lists. No mathematical
infeasibility assertion from those claims is assumed here.

## The length-dominated signed-statistic cone

Let L_b(n) be canonical base-b word length. Count overlapping patterns in
LSB reading order, including patterns meeting either end but not crossing
an end. The 68 base generators, all halted to zero at 1, are ordered as:

- The constant one and L_2(n)+1.
- Every binary pattern of lengths 1,2,3, in length order and lexicographic
  order within each length, then every ternary pattern of lengths 1,2.
- v_2(n-1),v_2(n+1),v_3(n+1),v_3(2n+1),v_3(n-1),v_3(2n-1), then L_3(n).
- For each preceding generator after the first two, its complement
  L_2(n)+1 minus that generator, in the same order.

For n>1 each subtracted statistic is at most L_2(n)+1. Pattern counts are
at most the relevant word length, and L_3(n)<=L_2(n). The valuation bounds
follow from p^v<=2n+1 and n<2^L_2(n); for p=2 only n+/-1 occurs, giving
v<=L_2(n). Thus every generator is a nonnegative integer on every positive
input. These complements give a specified sufficient domination condition
for signed statistics; they do not parameterize every nonnegative signed
function.

The binary sublist retains the first two generators and every binary
pattern, binary valuation and its complement, giving 34 generators.
For either base list, append all ordered products q(n)r(S(n)) after the
base features, with q outermost and r innermost. There are 34+34^2=1190
binary columns and 68+68^2=4692 two-radix columns. Ternary features are
not asserted to be finite binary readers.

The exact certificate conclusions are:

| Bank | Domain rows | Positive dual support | Zero column prices |
| --- | ---: | ---: | ---: |
| 68 generators | 405 | 363 | 12 |
| 68 generators | 1294 | 434 | 15 |
| 1190 binary columns | 405 | 375 | 19 |
| 1190 binary columns | 1294 | 1240 | 6 |
| 4692 two-radix columns | 405 | 352 | 59 |
| 4692 two-radix columns | 1294 | 419 | 64 |

All six maximum column prices are exactly zero, and all six weighted
required margins are positive. In contrast a retained 14-term natural
combination of the 68 generators has positive drop on all 889 swap rows;
one common positive integer scaling makes each drop at least its required
margin. Thus that swap-only test does not decide the joint domain.

## The 511-body branching pool

Start with the 528 body descriptors in
`L10949_coupled_reader_bank_separators/evidence/assets/return_data.json`.
Ungate F1 codes modulo 8196, and each L or M code modulo 2*729^2; ungate
both component codes of an LM or MM descriptor in the same way. Remove
duplicate resulting descriptors, retaining their first occurrence. This
defines an ordered pool of 511 descriptors, whose equality to the retained
pool is checked. These are indexed functions; distinct descriptors need
not denote distinct scalar functions.

Here are the complete scalar conventions. Each body vanishes at 1. For
other n, F1(0) is L_2(n), and F1(k) with k>=8193 is one. For
1<=k<=8192, divide k-1 into quotient pair and remainder out modulo 2,
then divide pair into quotient c0 and remainder c1 modulo 64. Decode each
cd into six base-2 digits (a,b,c,d,e,f), least significant digit first.
Start (x,y)=(1,0), read canonical binary digits LSB first, and on digit d
apply its decoded map

    (x,y) -> (a*x+b*y+e, c*x+d*y+f).

Return x for out=0 and y for out=1. For L(k) and M(k), divide k into
quotient out and remainder pair modulo 729^2, then pair into quotient c0
and remainder c1 modulo 729. Decode the two maps into six base-3 digits,
now allowing coefficients 0,1,2. L reads LSB first; M reads MSB first;
the seed and output convention are the same. LM(i,j)=L(i)M(j) and
MM(i,j)=M(i)M(j), products on the same input.

The full indexed bank consists of these 511 base bodies and all 511^2=
261121 ordered products q(n)r(S(n)). Its total indexed size is 261632.
All coefficients are natural. The finite binary closure of these arithmetic
products is supplied by
[[theory/models_computation/L10951_complete_double_odd_product/_index|L10951's complete source and double-image relation]],
including the halt gate. No cone follows from that closure.

The retained 264-term positive-integer combination has positive drop on
all 405 calibration rows. Its exact minimum drop-to-margin ratio is checked
from the stored weights; common scaling if needed gives the required
integer margins. This particular function is false as a universal payer.
On the 889 swap rows it fails 458 times. On every odd unit 3<=n<4096
whose source is not already in the calibration it fails 591 of the 1298
edges. Thus there are 1049 failures among 2187 fresh rows, with the first
three swap failures

    425 ->319,  1705 ->1279,  27305 ->20479.

Their signed drops, and those of the next five failures, are retained and
recomputed exactly. The actual function is specified by `pool`, `features`
and integer `weights` in `branching_GE_units.json`, rather than a numerical
fit or a success record. The failure counts are also recomputed over the
entire fresh domain.

For comparison, the fixed 41-term halted function retained with
L10950 fails 613 of these same 889 swap rows, including 2729 ->2047.
There are 278 failures with j>R and 335 with j<=R. The checker evaluates
that exact older function, whose image-body convention at 1 is kept
unchanged. It is not substituted for the 264-term function above.

## Partial fits, selected duals and the undecided finite problem

The three additional exact primals pay every distinct retained endpoint
pair whose source and target lengths are at most the stated height.
Their full-list failures are exact failures of the particular functions,
not exclusions of the full bank.

| Maximum endpoint bits | Distinct rows paid | Nonzero terms | Failures on all 1294 rows |
| ---: | ---: | ---: | ---: |
| 30 | 295 | 104 | 550 |
| 36 | 400 | 136 | 438 |
| 42 | 500 | 167 | 440 |

Two exact selected-bank separators are also retained:

| Selected columns | Positive row support | Positive prices among all 261121 products |
| ---: | ---: | ---: |
| 726 | 103 | 19650 |
| 1026 | 153 | 19316 |

The selected columns are the corresponding prefixes of the feature arrays
in `selected_30.json` and `selected_80.json`. All selected prices are
nonpositive. Each dual's weights index its retained `active_indices`, which
in turn index the unchanged full `joint_rows.json`. The full product price
is recomputed by exact integer matrix multiplication, not sampled. Hence
these duals explicitly leave the complementary positive-price products
outside their obstruction.

The exact feasibility question for all 1294 rows and the full 261632-column
bank is open. The two explicit selected subproblems with 4289 and 2926
columns are retained in `open_subjects.json`; their sizes and descriptor
domains are validated, but no feasibility or infeasibility is asserted.
They are finite subjects for continuation, not certificates. A successful
finite fit would still owe all-source payment and complete terminal cones.

## Why the exact certificates prove precisely these statements

For rows i and feature columns j, let

    A_ij=F_j(source_i)-F_j(target_i),  margin_i>0.

A primal consists of natural weights w_j and exact positive drops Aw.
The finite minimum of (Aw)_i/margin_i is a positive rational; multiply
by any integer at least its reciprocal to obtain all required margins.
The checker reconstructs every feature and every row before testing these
inequalities. A nonpositive fresh drop is an unconditional counterexample
to every positive scaling of that fixed function.

A dual consists of nonnegative row weights lambda_i, with positive
weighted required margin and lambda^T A<=0 in every named column. No
nonnegative feature combination can then have the required positive
drop on every supported row, by summing its inequalities. To compute these
prices, form the exact endpoint charge

    e(n)=sum_{source_i=n}lambda_i-sum_{target_i=n}lambda_i.

The product price is sum_n e(n)q(n)r(S(n)), which the checker evaluates
from integer scalar recurrences. This retains source/image correlation.
For finite lexicographic tuples from the same cone, the first coordinate
has nonnegative differences on all rows. The dual forces those differences
to vanish on its positive support. Repeating coordinate by coordinate leaves
zero difference on that nonempty support, contrary to strict lexicographic
descent. The dual therefore excludes those tuples too, within the same bank.

## Controls and limits

Every row is a finite path of one ordinary positive integer, and no
independent CRT pairing or infinite rational orbit is substituted. All
binary products retain the literal source and successive images. Passing
any finite domain does not prove the whole-C consumer, any of the three
ordinary infinite-survivor exclusions, or finite-cone completeness.

The complete native 3x-1 cycles through 5,17 and 5x+1 cycles through 13,17
are replayed with L10952 and L10950. Their positive required odd margins
2,7,3,3 telescope against zero scalar balance. Thus they would obstruct
an asserted full natural payer regardless of a partial block test. The
finite certificates here make no such assertion.
