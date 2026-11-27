---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/return_minors
title: Return-supported minors and complete border content
desc: "Separated row and column normalization, exact integral lifts, and border identities retain all scalar content. Finite joint gains leave aligned height open."
tags: []
sources: []
created: 2026-10-24T23:20:58Z
updated: 2026-10-24T23:20:58Z
---

# Return-supported minors and complete border content

***

**Standing.** Complete algebraic identities and finite witnesses at
author standing. No eventual height, rank-two or nonvanishing statement
for the separated family is proved.

## General normalization

Use the full tape and h_t(Z), b_t, c_t of
[[theory/g2_divergence/L1011_full_tape_primitive_seed_hankel/_index|L1011's original-seed construction]].
For increasing row and column sets R,C of equal size s, let
`T=R[-1]+C[-1]`, `D=3^O_T`, and
`F=sum(R[:-1])+sum(C[:-1])`. In the matrix h_(r_i+c_j), subtract
each previous column and row in descending order, and factor
2^(c_(j-1)) and 2^(r_(i-1)) from the resulting columns and rows.
Here c_j in the exponent denotes the column index, not the tape
coefficient c_t. The reduced entries are

```text
N[0,0]=h_(r_0+c_0),
N[0,j]=(h_(r_0+c_j)-h_(r_0+c_(j-1)))/2^c_(j-1),
N[i,0]=(h_(r_i+c_0)-h_(r_(i-1)+c_0))/2^r_(i-1),
N[i,j]=(h_(r_i+c_j)-h_(r_(i-1)+c_j)
         -h_(r_i+c_(j-1))+h_(r_(i-1)+c_(j-1)))
        /2^(r_(i-1)+c_(j-1)).
```

These are integral after multiplying by D, since every difference
is a sum of increments 2^t c_t from the indicated starting index.
Only N[0,0] depends on Z. For a nontrivial determinant polynomial write
`det(DN(Z))=alpha Z+beta`, `g=gcd(alpha,beta)>0`,
`A=alpha/g`, `B=(alpha+beta)/g`. The exact identities are

```text
H_RC(Z)=2^F det N(Z),
g(An+B)=D^s 2^(-F) H_RC(n+1),
v_2(An+B)>=M=T+mu-v_2(g),
mu=min_pi sum_i d_(r_i+c_pi(i)).                       (1)
```

Indeed `h_t(n+1)=2^t 3^(-O_t)(x_t+1)`. Each determinant term
has valuation `sum R+sum C+sum d`, and
`sum R+sum C-F=T`. The apparent quadratic gain is spent on row and
column factors; all remaining even content is charged once.

A seed residue R_Q can supply extra precision. If
`ell=v_2(A R_Q+B)<Q+v_2(A)`, this is the exact valuation at the
infinite seed. Otherwise only the corresponding lower bound is
certified. A zero value at the residue gives the lower bound
Q+v_2(A). Constant forms are treated directly. No finite residue
calculation supplies an asymptotic theorem.

For the control `(a x+b)/2`, replace h_t by
`Z+b sum_(even j<t)2^j a^(-O_j)` and Z by `(a-2)n+b`.
The primitive numerator pair is
`((a-2)alpha,b alpha+beta)`, with its full gcd. Assignment costs
use literal `v_2((a-2)x_t+b)`. The control cycles satisfy the same
algebra and can have zero evaluated forms.

## Return support and retained finite witnesses

For shallow pd anchors p<q and u+v=p, u,v>=s-2, use

```text
R=(0,...,s-3,u,u+q-p),
C=(0,...,s-3,v,v+delta), delta in {1,2,3}.
```

These sample both anchors and keep the full intervening prefix.
At a common precision M multiply an input pair of precision m_i by
2^max(0,M-m_i). Integer gcd operations give its full Z-span. A
reduced-basis search supplies witnesses; it is not an optimum claim.
Every resulting vector is divided by its complete scalar content,
losing that content's two-adic valuation.

[return_minor_lifts.json](evidence/assets/return_minor_lifts.json)
retains 53 exact integer lifts from these and bordered families. The
checker recomputes each input minor, its primitive pair and certified
precision, then checks every coefficient of the literal combination.
The table lists attained scores `M-bit_length(|A|+|B|)`, not upper
bounds on what the family can attain.

| Source | Construction/order | Score | Precision |
|---|---|---:|---:|
| Fixed P5 | return, s=24 | 25 | 48 |
| Fixed P5 | return, s=48 | 51 | 99 |
| Quadratic drift | return, s=48 | 49 | 93 |
| One depth-14 excursion, periodic tail | return, s=32 | 34 | 68 |
| Unbounded excursions, stage anchors | return, s=48 | 95 | 189 |
| Unbounded excursions, complete shallow-pd set | return, s=48 | 52 | 100 |
| Fixed P5 | bordered base m=48 | 98 | 196 |
| Sparse P5 | bordered base m=48 | 175 | 230 |
| Unbounded excursions, complete shallow-pd set | bordered base m=52 | 115 | 226 |

The fixed P5 return at s=48 gives
`A=-190831229835895, B=-68466168451231, M=99`, with no positive
root. Its lift has coefficients up to 242 bits and removes content
3. The stage-excursion return at s=48 uses coefficients up to 870
bits. An unproved small coefficient restriction would miss these
normalization effects.

Bordered order m means matrices through m+2 and can use prefix
indices near 4m; return order s uses indices near 2s. The larger
scores do not establish improvement at equal prefix information.
Positive seeds 1,27,101 and both control cycles are included in the
checks. At any nonzero actual value the integer consumer still holds.
Vanishing forms do occur; L1011's leading-family nonvanishing does
not automatically pass to this family.

## Sources and complete pd labels

The fixed P5 source uses 80 depths from `random.Random(5281010)`,
then the fixed sequence `2+(popcount(k) mod 2)`, k>=0. The latter
is not eventually periodic: an eventual period p would make
popcount(2^j-p) have parity one for all large j, whereas its parity
is `j-popcount(p-1) mod 2`, which alternates. Complete blocks
multiply P by at least 9/8. Every depth-three start is pd.
The quadratic source is the explicit tape of
[[theory/g2_divergence/L1010_quadratic_drift_unbounded_shadows/_index|L1010's formal shadow obstruction]].

The unbounded-excursion source is

```text
W=product_(k>=1) (110)^k 1^k 0,
a_k=2k^2-k-1, D_k=2k^2+2k-1.
```

Here a_k is a stage start and D_k the start of its depth-k run.
The stage multiplier is `(27/16)^k/2`; their product tends to
infinity, with partial-stage multipliers bounded below by a fixed
multiple of the stage-start multiplier. Thus P_t tends to infinity.
Each a_k has depth two and is pd: later flat runs have depth at
most two, and a later deep run of depth j starts at offset at least
3j from a_k, so its score is at most 3j-6j; later positions in the
run have smaller scores. This proves H2 with unbounded excursions.

For complete pd labels, `d_t<=sqrt(t+4)`. Given t<=U, absolute
future positions v>=2U+100 satisfy `3d_v<=v` and
`3d_v-2(v-t)<=2U-v<0`. Suffix maxima up to 2U+100 therefore
certify all pd labels through U. Stage anchors alone form a cofinal
subset; their return table is not the complete shallow-pd table.
None of these formal sources is asserted to be a positive integer orbit.

## Exact bordering and its content obstruction

Take base rows and columns 0,...,m-1, appended rows r_1<r_2 and
columns c_1<c_2, all at least m. Use common denominator D for all
six matrices. Their raw affine determinants satisfy

```text
f_0 f_2=f_11 f_22-f_12 f_21.                           (2)
```

For nonzero f_0 this follows from the Schur complement over Q(n),
then clearing denominators. In particular it remains a polynomial
identity at a zero of f_0; division by that value is not authorized.
The identity also holds for an identically zero base by specializing
the polynomial identity for a matrix of independent entries.
The row/column powers are
`F_0=(m-1)(m-2)`, `F_ij=m(m-1)`,
`F_2=m(m-1)+r_1+c_1`. Put `delta=r_1+c_1-2(m-1)>=2`.
Writing `f_i/2^F_i=g_i L_i` with signed scalar contents gives

```text
2^delta g_0 g_2 L_0 L_2
 =g_11 g_22 L_11 L_22-g_12 g_21 L_12 L_21.             (3)
```

The affine resultants satisfy
`res(f_0,f_11)res(f_0,f_22)=res(f_0,f_12)res(f_0,f_21)`.
For a nonconstant f_0 evaluate (2) at its rational root; for a
nonzero constant f_0 compare quadratic coefficients. After separate
primitive divisions this rank-one relation carries content weights.

On the fixed P5 prefix (1110)^3, take m=1, rows 2,5, columns 3,6.
The primitive forms in order 0,11,12,21,22,2 are
`n+1,n+1,n+1,n+1,11n+19,553n+769`. With common D=3^9,
their reduced signed contents are
`3^9, 2^3*3^15, 2^7*3^12, 2^7*3^12, -2^3*3^12, -2*3^15`.
Equation (3) becomes exactly
`553n+769=27(11n+19)+256(n+1)`.
Dropping the contents gives a false identity. On this source the
single form 11n+19 has valuation 18, whereas the double form has
valuation 11, so adjoining a border is not a monotone improvement
of individual forms. An enlarged span must retain already found
witnesses when comparisons are made.

## The unresolved implication

[[theory/g2_divergence/L1017_quantitative_integer_hankel_nonvanishing/_index|L1017 supplies quantitative leading nonvanishing]]
at the same positive divergent seed. It does not bound these
contents or transfer nonvanishing to separated forms. A lattice
index, even one, gives no small-vector estimate outside the
positive-root line. If an actual n realizes every prefix, every
nonzero selected form still satisfies `2^M<=|An+B|<=n(|A|+|B|)`.
This is the intended contradiction consumer for a growing structural
surplus, not a proof that no such supplier can be established.

The missing input is a pointwise bound on complete primitive height
and precision on the same nonzero indices, for arbitrary H2 returns.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/periodic_continuations|Periodic continuations explain one sparse success]];
their raw repetition supplier fails on the formal class of L1018.
Neither failure retires all joint minor constructions.
