---
name: research/models_computation/source_arithmetic_tools/rigidity/type_refinements/lifts
title: "Integral split costs and their joint repair"
desc: "Exact finite source comparisons separate a costly sequential split from a much cheaper joint contact."
tags: []
sources: []
created: "2026-10-30T03:43:47Z"
updated: 2026-10-30T03:49:24Z
---

# Integral split costs and their joint repair

***

Use the native charts and complete prefixes in the
[[research/models_computation/source_arithmetic_tools/rigidity/type_refinements/_index|joint-refinement sketch]].
All displayed norms are attained upper bounds except the explicitly
one-dimensional minimum. No finite example asserts a cofinal rate.

## Exact local-word family

For N positions, let I_tau be the classes of forward words of length ell
and define M_(tau,i)=sum_(j in I_tau)e_(j+i), i<k. The row lambda_j=a_tau
is an exact contact precisely when a^t M=0. Row-Hermite reduction of
[M|I] gives its saturated integer kernel. Expanding to positions before
reducing preserves the actual norm sum_tau |I_tau||a_tau|.

The [[theory/models_computation/fixed_source_rigidity/L11321_integral_type_refinement/_index|one-class refinement theorem]]
gives d=min{b>=1:b v belongs to the old feature lattice}. Its explicit
lift has child difference d and may have zero source value. The entire
original pair, not just d, decides its usefulness and price.

For each integer contact use Phi=sum lambda_j y_j, W=sum |lambda_j|y_j,
alpha=sum lambda_j p^j q^(R-j), C_j=q^j y_j-p^j y0, and
Gamma=sum lambda_j C_j q^(R-j). At y0=(a n+b)/h,

    (A,B)=(a alpha,b alpha+h Gamma),
    A n+B=h q^R Phi.

The full gcd g divides the pair, value and price together. The guaranteed
conductor is K=(R+k)log2(q)+v2(h)-v2(g), and
P/2^K=odd(h)W/(odd(g)q^k). The actual valuation is checked separately.
A shifted contact keeps p^m and all the earlier carries as well.

## The norm26 fixture

The exact word and its unrestricted norm26 row are retained under
`rigidity/geometric_rows/evidence/assets/dense_direction.json`, relative
to `wiki/research/models_computation/source_arithmetic_tools/`.
At N=65,k=32 the local-type computations give:

| Type length | Types | Kernel dimension | Selected GE_1 norm at all three ratios |
| --- | --- | --- | --- |
| 4 | 16 | 0 | none |
| 5 | 26 | 0 | none |
| 6 | 38 | 6 | 1672 |
| 7 | 45 | 13 | 135 |
| 8 | 53 | 21 | 47 |
| 12 | 63 | 31 | 27 |

Full row rank modulo1000000007 proves the zero kernels at depths4,5.
At the other depths the exact integer kernel has the listed dimension.
The selected rows satisfy the retained geometric nonvanishing criterion
at all three ratios, and their actual values are checked on the complete
finite ordinary realizations. Since1672<2^32 and a nonzero integer row
has norm at least1, this row is within2^32 of the unrestricted least
useful norm, without assuming the known norm26 row is minimal.

Splits are processed in order of increasing depth, with each current
class replaced in place by its zero and one children. The first dependent
split occurs at depth6 with32 independent old feature rows and singleton
children at positions16 and12. Its order and primitive norm are

    d=592480440820,
    ||lambda||_1=8605823838261 > 26*2^32.

The new kernel is one-dimensional and the displayed lift is primitive.
Thus its norm is the exact least nonzero norm at this intermediate
partition. It is useful at each native ratio. This refutes a factor2^k
estimate for that sequential first-useful split. It does not refute a
joint or eventual same-source estimate.

Completing all depth6 splits gives six directions and the norm1672 row.
For each ratio compare the sequential row, this joint row, and the
unrestricted norm26 row at exactly the same finite original. Their full
gcds are respectively:

| Ratio | First split | Joint depth6 | Unrestricted norm26 |
| --- | --- | --- | --- |
| 9/8 | 3 | 8 | 8 |
| 243/128 | 135 | 896 | 14720 |
| 2187/2048 | 417 | 1992704 | 284672 |

The complete normalized prices strictly decrease in this order and all
remain above one. A small useful combination need not pay each new
basis direction separately.

## Other exact words

For the retained k=431 interleaved fixture, append one1 and429 zeros
to the word in `rigidity/useful_rows/evidence/assets/interleaved_word.json`.
At N=862, type lengths8,9,10 give169,234,288 independent rows and no
contact. At length12 there are393 types, rank372 and dimension21.
The type-constant row

    X^428+X^476+X^620-X^716-X^860

has norm5, is GE_1 at every native ratio, and is -X^428 times the
retained five-term row. Its coefficient constancy on the twelve-letter
classes is checked directly. The large nonmultiple primitive quotient
remains a valid spanning control; it need not be paid for this useful row.

The signed-quartic word supplies a separate calibration. At normal
N=35,k=17, lengths5,6 give useful norms335 and at most28. At N=65,k=32,
lengths6,7 give at most7056 and61; at N=128,k=64, lengths7,8 give7683
and150. Each row is checked at all three finite native lifts. These
bounds concern useful rows, whereas L11307 is a lower bound on spanning
height; the assertions do not contradict one another.

## One unchanged actual source

At9/8 fix y0=891711488, physical n=1783422971. Its exact 18-digit
prefix is000010001001010100, terminal7429674132, and next residue4.
At prefix lengths3,8,12,18 use respectively(N,k)=(3,1),(6,3),(9,4),(13,6).
No untested odd square normality is asserted for these truncated windows.

The first bank has the constant row(1,1,1). At length8, depth3 gives
(-1,-1,0,0,0,-1), with norm3 and Phi=-3501779968. At length12 the
new orders at depth4 are1,4; at length18 the orders through depths4,5
are2,10,1,2. Every constructed native row has nonzero value. The
corresponding construction at the actual infinite3/2 source1 also gives
useful rows, including floor cases.

A bounded search in reduced integral bases optimizes the entire original
price, rather than coefficient norm alone. On the fixed9/8 source, a
depth5 row found in the coefficient box[-3,3]^4 is

    (0,-1,1,-2,2,-1,1,0,0,0,1,-2,1).

Its norm is12, Phi=688914432, full gcd657, and primitive pair
(80808193,434654469). The guaranteed K is55 and
P/2^55=6004539391/43057152. Its actual primitive value is2^57, so the
price relative to the actual divisor is about34.86. This is an attained
finite-box value, not a global minimum. The
[[research/models_computation/source_arithmetic_tools/rigidity/type_refinements/quotients|fixed-conductor calculation]]
treats that different problem exhaustively.

The norm26 six-dimensional box[-2,2]^6 contributes7448 nonzero cases
per ratio. The fixed-source boxes contribute16,1120 native cases and
1104,7939 nonzero q=2 cases, with16 and222 source-zero cases. Altogether
32523 nonzero evaluations stay above their complete integer floor;
238 zero evaluations are retained as zeros. These are finite overlapping
cases, not independent samples or an asymptotic bound.
