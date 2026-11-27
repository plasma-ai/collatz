---
name: theory/g0_cycles/L2914_unguarded_integral_return_fold/_proof
desc: "A residue-preserving fold removes the source order guard; sparse edits of the full mechanical language retain an effective period bound."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-31T21:28:12Z
---

# theory/g0_cycles/L2914_unguarded_integral_return_fold/_proof

Use the [claim's](_index.md) notation. Every integrality assertion below
concerns ordinary integers.

## The expanded source and its actual residue classes

Direct composition in w=(h+5)/8 gives

| Physical label | Row | Integral input |
| --- | --- | --- |
| P | 9w/8 | 0 modulo 8 |
| R | (27w+7)/32 | 27 modulo 32 |
| V | (81w+5)/64 | 11 modulo 64 |

Every source h is three modulo eight, so w is integral. A V row factors
as B composed with A, where A(w)=(9w+5)/8 and B(u)=(9u-5)/8.
For w=11+64q its inserted vertex is u=13+72q. It is five modulo
eight, distinct from all physical hole coordinates, which are zero or
three modulo eight. Also w<u<V(w). Thus the primitive source expands
to n distinct positive integer vertices, with the same minimum a and
maximum z as its physical hole coordinates.

All P,A,B rows increase their actual inputs, and R decreases its inputs.
A closed cycle therefore has an R. Its source h>=211 and h<2b imply
H>=7. In particular b modulo 48 is either 16 or 32. A hole coordinate
satisfies w>=b/6+7/12 and w<=b/4, and is zero or three modulo eight.
If b=48d+16 or 48d+32, its least possible such w is at least 8d+8.
Consequently

\[
                         a\ge b/6+8/3,\qquad z\le b/4.       \tag{1}
\]

The physical odd period and total exponent are

\[
                         K=2n+c,\qquad F=3n+2c.              \tag{2}
\]

## An integral fold of every upper vertex

Set T=(8z+5)/9. An up row has output at least (9w-5)/8, so every
up input is at most T. Every R output is at most (27z+7)/32<T.
Hence every vertex above T is an R input, and no R lands above T.
Nor can A land above T: its output is a B input. A vertex above T
therefore has predecessor P or B.

Replace just these high vertices by

\[
                              u=3(w+1)/4.                    \tag{3}
\]

For an R input w=27+32q this is u=21+24q: an integer five modulo
eight and zero modulo three. It cannot coincide with a retained physical
vertex, whose residue modulo eight is zero or three, or with an old
inserted B input 13+72q, which is one modulo three. The fold is injective
on its high domain. All n transformed vertices and all n successors
remain distinct.

The high R row becomes B. If its predecessor was P it becomes D;
if its predecessor was B it becomes E. The complete transformed rows are

| Label | Row | Necessary input residue |
| --- | --- | --- |
| P | 9w/8 | 0 modulo 8 |
| A | (9w+5)/8 | 3 modulo 8 |
| B | (9w-5)/8 | 5 modulo 8 |
| R | (27w+7)/32 | 27 modulo 32 |
| D | (27w+24)/32 | 24 modulo 32 |
| E | (27w+9)/32 | 21 modulo 32 |

These are exact conjugated rows, not formal changes to a physical word.
In particular PR becomes DB, and BR becomes EB. The latter B had
predecessor A, so its full tile becomes AEB. No high vertices are
adjacent, so these substitutions do not conflict. Each substitution
exchanges one up and one down row. The transformed word still has
n vertices, c down rows, and the totals (2).

## The narrow interval and integer order

Every folded vertex satisfies

\[
 u>3(T+1)/4=2z/3+7/6,\qquad
 u\le3(z+1)/4<T.
\]

By (1), every retained vertex is at least 2z/3+8/3. If a',z' are
the new minimum and maximum, then

\[
 a'>2z/3+7/6,\quad z'\le T,\quad
 \delta=4a'-3z'>3.
\]

Since delta is an integer, delta>=4. The new width satisfies

\[
                       \Delta'=z'-a'<(4z-11)/18.              \tag{4}
\]

All transformed up rows increase: B inputs are at least 13. All down
rows decrease: their least possible inputs are R>=27, D>=24 and
E>=21, respectively, and these exceed 7/5,24/5,9/5.
Within the up group the ordered inputs 8j,8j+3,8j+5 have outputs
9j,9j+4,9j+5. Within the down group, inputs 32j+21,32j+24,32j+27
have outputs 27j+18,27j+21,27j+23. Thus both groups preserve order.

Their separation follows from actual integer differences:

\[
 \min\text{down input}-\max\text{up input}
 \ge(32a'-24)/27-(8z'+5)/9=(8\delta-39)/27>-1,
\]

\[
 \min\text{up output}-\max\text{down output}
 \ge(9a'-5)/8-(27z'+24)/32=(9\delta-44)/32>-1.
\]

Both differences are integers and cannot be zero, since all inputs and
all outputs are distinct. They are strictly positive. Sorting the
vertices therefore makes the successor permutation j maps to j+c
modulo n. Primitivity gives gcd(n,c)=1, and since the coefficient
matrix of (2) has determinant one, gcd(F,K)=1 as well. This proves
rank rotation without a source-order hypothesis. The rounding of a
bound greater than minus one is an essential ordinary-integer step.

## Physical size and mechanical contexts

Let m be the least physical odd state. Directly from the three original
physical words, every state from coordinate w is at least (9w-5)/2.
The residue minima of P,R,V give m>=47. By (1),

\[
 m\ge(9a-5)/2\ge3z+19/2.
\]

Combining this with (4), and with Delta'>=n-1, gives

\[
                   \Delta'<2m/27,\qquad m>(54n+17)/4.         \tag{5}
\]

The positive unit-forcing product gives
log_2 3<F/K<=log_2(3+1/m). The exact comparisons
3^53>2^84 and 142^5<2^8*47^5, together with (2), yield

\[
                         9/22<\gamma=c/n<1/2.                \tag{6}
\]

The rank-rotation skeleton is mechanical: code every down row one and
every up row zero. Its length-l contexts number at most l+1, and
each contains at least floor(gamma*l) down rows. Equation (6) gives
isolated down rows and up runs of length one or two.

For n>=1024, (5) implies m>=27643/2. The exact inequality
(3*27643+2)^241<2^382*27643^241 gives F/K<382/241, hence
c/n<41/100 and K<(241/100)n.

Qualified L328 and positive unit forcing imply m<240K^(143/10).
Equation (5) therefore gives the deliberately weaker bound

\[
                          \Delta'<20K^{143/10}.               \tag{7}
\]

## Keep every new decoration

The transformed word is tiled by P,R,AB,DB,AEB. There are exactly
f tiles of type DB or AEB. Replace each DB by RP and each AEB by
PRP. This produces a word on P,R,A,B with the same mechanical
binary skeleton, differing at at most 3f positions. Every remaining
AB occupies a whole double-up run.

For a binary length-l window with r down rows, at most l-2r+1
double-up slots meet it, including slots crossing its boundary.
An extended binary window of length l+2 determines those slots
and has at most l+3 possibilities. Thus the comparison word's full
language has at most

\[
                        (l+3)2^{l-2\lfloor9l/22\rfloor+1}
\]

contexts. At most 3fl starting windows meet an edited position. The
original transformed language consequently satisfies

\[
 p(l)\le(l+3)2^{l-2\lfloor9l/22\rfloor+1}+3fl.                \tag{8}
\]

This counts the complete labels and their signed carries. If two
positions have the same context, subtract their affine equations.
For its numerator weight J and denominator exponent Q this gives
2^Q(y-y')=3^J(x-x'). Distinct integer terminal vertices force
3^J to divide a nonzero difference. By (6),

\[
             \Delta'\ge3^{2l+\lfloor9l/22\rfloor}.             \tag{9}
\]

## Effective bounded-fold consumer

Suppose f<=18000000 and n>=2^34. Choose s with 2^s<=n<2^(s+1).
For s=34,...,38 take l=137,142,145,150,153, respectively.
The retained exact evidence checks

\[
 (l+3)2^{l-2\lfloor9l/22\rfloor+1}+54000000l<2^s,
\]

\[
 100^{143}3^{10(2l+\lfloor9l/22\rfloor)}
 >20^{10}(241\,2^{s+1})^{143},\qquad l+2<2^s.                \tag{10}
\]

For each additional five in s, increase l by 22. The first summand
in (10) grows by 16(l+25)/(l+3)<32; the second grows by
(l+22)/l<32. The right side grows by 32. The spacing inequality
propagates because its left side grows by 3^530 and the right side
by 2^715, with 3^530>2^715. The length condition also propagates.

The first inequality forces repeated complete contexts. The second,
K<(241/100)n and (7) contradict their spacing (9). Therefore
n<2^34 and, by (6), K<(5/2)n<5*2^33. The separately qualified
published all-m period floor excludes this class.

## The exact remaining decoration problem

No uniform bound on f is proved. The six-row language is larger than
the four-row language before the fold. Its precise local tiling count
is useful for testing a proposed extension. Mark a down row by f_i=1
when it is D or E, and f_i=0 when it is R. Between two down rows an
up gap has length one or two. For a one-up gap, its allowed fillings
are B if f_i=1, otherwise P and, when f_(i+1)=1, also A. For a
two-up gap they are BP or BA when f_i=1, and PP,AB or PA when
f_i=0, with the options ending in A allowed only if f_(i+1)=1.
The corresponding matrices, with rows f_i and columns f_(i+1), are

\[
               M_1=\begin{pmatrix}1&2\\1&1\end{pmatrix},
               M_2=\begin{pmatrix}2&3\\1&2\end{pmatrix}.       \tag{11}
\]

For a specified cyclic gap list, the number of such abstract tilings
is the trace of its ordered matrix product. This is a formal language
count, not a claim that each tiling has ordinary integer realization.
Every entry of either matrix is at least one, so a list with c gaps
admits at least 2^c abstract tilings. Thus the fold by itself does not
recover the former low decoration complexity. Ordinary closure must
constrain their realization or provide a different arithmetic comparison.

The evidence reconstructs the ordinary unclosed PR path with expanded
vertices (24,27,23) at H=7 and the VR path
(5963,6709,7547,6368) at H=15. The latter has T=6709 exactly;
the vertex at T remains unchanged. They check the actual integral
DB and AEB substitutions, not an existence claim for integer cycles.
It also reconstructs the two rational P/R/V controls of L2913.
Their algebraic folds do not supply ordinary rounding or spacing.

For 3x-1 the positive unit logarithm defect changes sign; for 5x+1
the physical rows and residue tables change. The known positive cycles
of both maps are retained as literal controls in the evidence. No
target-equivalent whole-boundary supplier or strictly weaker keystone
is inferred from this restricted construction.
