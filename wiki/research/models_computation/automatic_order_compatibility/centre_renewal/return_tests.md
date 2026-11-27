---
name: research/models_computation/automatic_order_compatibility/centre_renewal/return_tests
title: "Return guards and finite ray calibrations"
desc: "Exact counterexamples correct centre-sign and patched-cycle shortcuts; bounded ray tests retain their all-depth scope and missing component lift."
tags: []
sources: []
created: "2026-10-28T04:00:00Z"
updated: "2026-10-28T04:00:00Z"
---

# Return guards and finite ray calibrations

***

[[theory/models_computation/L7727_literal_return_guards/_index|The exact return identity]]
does not say that every up-return is expanding. The actual path

```text
171,257,386,193,290,145,218,109,164,82,41,62,31,47,
71,107,161,242,121,182,91,137,206,103,155,233,350,175
```

has $L=27,K=17,a=129140163<134217728=d,c=1405134527$.
Its centre $1405134527/5077565$ lies above both endpoints. At width
two its low word is `11` and its top return is $42\to43$.
Expanding positive-offset branches raise every positive source;
contracting branches raise sources below their centre. Centre sign is
not a partition of low words: `00` supports both $60\to80$ along
`001111`, with centre $-260/17$, and $84\to4$ along `001000`,
with centre $4/61$. A self-return is a separate obstruction from
a nonconstant cycle's up and down steps.

The depth congruence has no extra $2^L$ factor. For word `1110`,
$a=27,d=16,c=19,A=1,B=2,m=9,W=231$, the literal path is
$743,1115,1673,2510,1255$. Its condition is
$5\cdot2^9\equiv19\pmod{11}$; replacing $2^9$ by $2^{13}$
fails. The gcd reduction in L7727 is needed for general top pairs.

An integral positive patched fixed point also fails to certify the
prescribed low residues. With width three, proposed residues
$W_1=5,W_2=0$, and shift $-5$, the patched path is

```text
87 -> 131 -> 197 -> 296, shift -5,
291 -> 437 -> 656 -> 328 -> 164 -> 82, shift +5 -> 87.
```

Its two branch words are `111` and `11000`. The affine fixed point is
the positive integer $87=1131/13$, but the starts have residues
$(7,3)$, and ends $(0,2)$, rather than the proposed $(5,0)$.
For branches $F_i=(a_ix+c_i)/d_i$ and shift $\delta=W_2-W_1$,
the fixed point of $F_2(F_1(x)+\delta)-\delta$ has numerator
$a_2c_1+d_1c_2+d_1(a_2-d_2)\delta$ and denominator
$d_1d_2-a_1a_2$. Integrality enforces native parities even across
integer shifts. It does not enforce return boundaries. Every branch
start and end must separately match its declared residue and positive
top; unequal widths retain their respective scalings.

The finite ray calibration enumerates every parity word of length at
most twenty in the two eventual bands from
[[theory/models_computation/L7729_finite_ray_catalogue_separation/_index|the fixed-catalogue theorem]],
at every depth $2\le m\le128$. There are 212853 eligible words,
282 retained up hits and 470 down hits, each replayed natively.
Equal depths give common high suffixes through length three, but none
of lengths four through sixteen in this search. Unequal depths give
length six. One exact pair is

\[
m=6,\ W=9,\quad73\to137,\quad u=101110011110101;
\]
\[
n=75,\ V=(278\cdot2^{75}+46448)/1909,\quad
2\cdot2^{75}+V\to2^{75}+V,\quad v=000011011111.
\]

Their low-first high suffix is `100100`. The down endpoints are
$81059457784532495737264\to43280525921575334027696$.
This refutes a diagonal machine depending only on its last six bits;
it says nothing against a machine that also remembers earlier digits.

There is an exact all-depth extension of the negative seven-bit test.
Among the selected length/count pairs the least limiting-fraction
separation is $311/9545$, at $(L,K)=(7,5),(12,7)$.
For every word with counts $L,K$,

\[
0\le c\le2^{L-K}(3^K-2^K).
\]

To prove the upper bound, move each odd letter rightwards: swapping
`10` for `01` increases its contribution, so all even letters first
maximize the carry, giving the displayed value. For each limiting
fraction and every carry in this range, the one-sided dyadic bin of
$W/2^m=\theta+\rho/2^m$ is stable once its bounded correction is
smaller than the distance to that bin boundary. For up rays use the
bin just below an exact boundary; for down rays use the bin at or
above it. Seven-bit bins are stable by depth seventeen. The checker
unites all possible stable bins with every observed transient bin and
finds disjoint up/down sets. It performs the same check through sixteen
bits. Hence no seven-bit common suffix exists at any depths in these
selected bands. Longer words and finite-depth hits outside the bands
are not covered.

The permutation obstruction does not imply that all remaining
diagonal automata forget their earlier input. A first-bit latch has
transitions `initial: 0->sink0, 1->sink1`, with both sinks absorbing.
Every nonempty transformation is idempotent, but no suffix merges the
sinks. The literal pair on `000`,`010` in L7721 refutes this particular
latch. A general component conflict must be lifted through a low
prefix: its actual first $m$ native steps map the free top to
$3^KA+b$. Ignoring this ternary progression is precisely the missing
guarded-lift step.

A parity-periodic rational centre has an eventually periodic binary
expansion; the two periods need not coincide. No probability model or
uniform equidistribution estimate for conflicts against arbitrary
regular partitions is established here. Such heuristic expectations
do not prove non-separability, its independence from Collatz, or a
barrier to all one-ray arguments.
