---
name: theory/g0_cycles/L8613_noncontracting_minimum_reset/_proof
desc: "One ordinary source cylinder, its minimum guard, a completed native reset, and the surviving zero-run invariant."
tags: []
sources: []
created: 2026-10-28T00:32:22Z
updated: 2026-10-28T00:32:22Z
---

# theory/g0_cycles/L8613_noncontracting_minimum_reset/_proof

***

For source labels $s\in\{0,1,2\}$ use $R_s=(1^s,2,2)$ and

$$
2^{s+4}w'=3^{s+2}w+d_s,\qquad(d_0,d_1,d_2)=(0,1,5).
$$

For any finite label word, compose its counts $K,A$ and offset $D$
by starting from zero and applying

$$
D\leftarrow3^{s+2}D+2^A d_s,\qquad
K\leftarrow K+s+2,\qquad A\leftarrow A+s+4.
$$

With $M=2^A$, the single integer

$$
w_0=(-D\,(3^K)^{-1}\bmod M)+M
$$

is positive and makes the final $w$ an integer. Every intermediate
boundary is an integer: reduction of the complete numerator modulo the
corresponding prefix power of two gives the prefix numerator multiplied
by an odd power of three. Positivity follows directly from the source
affine maps. Original values $x=18w+1$ are odd at each boundary.
Their internal values are also odd integers, as forward denominators
divide powers of two and backwards denominators from the next boundary
divide powers of three. Thus all the specified source exponents are
native, and this construction uses one ordinary source throughout.

## A completely specified ordinary minimum witness

Take

$$
S=2^{64}\,0\,2^5\,0^{24},\qquad (K,A)=(326,514),
$$

and use the above $w_0$ with this very word. Start the target at
$Y_0=34w_0+3$. The complete target word is

$$
(2121)^{64}\mid16111\mid1^{16}\mid1^8 3\mid v_{8201},
$$

where $v_{8201}$ is the native positive $3x+1$ exponent word from
8201 to its first visit to one. Exact native iteration gives
$|v_{8201}|=39$, $\sum v_{8201}=75$; the retained entry point
reconstructs it from the integer 8201 and checks each exponent on
the actual target as well.

The elementary prefix identities are

$$
U\xrightarrow{2/2121}U,\qquad
U\xrightarrow{02/16111}W_0,
$$

$$
W_t(w)+1=\frac23\,4^t(17w+5),\qquad
17w'+5=\frac{81}{64}(17w+5)\quad\text{on source two}.
$$

Thus every further source two emits 1111 and reaches $W_{t+1}$.
After $2^{64}02^5$ the target is at

$$
W_4=(h,j,b)=(9,-1,2557/3).
$$

On the subsequent zeros its first complete non-one chunk is $1^8 3$.
When source and target odd positions are aligned, this has $(k,a)=(9,11)$,
so $h$ changes from 9 to $9+18-11=16$, while $j=-1$.
The new intercept is 8201. The further 39 target steps use 75 divisions
while the aligned source uses 78. They end at $h=16+78-75=19$,
$j=-1$, $b=1$. These 48 source odd steps are precisely the 24
zero labels. The evidence checks the complete endpoint

$$
Y_{\rm end}=\frac{17\,2^{19}}3w_{\rm end}+1
$$

and every native target valuation on the constructed ordinary source.
The incoming phase 9 has increased to 19 after a completed reset.

It remains to verify the minimum guard. At each nonempty individual
prefix of a label-two run, the smallest homogeneous multiplier is
its first completed block's $81/64>1$. Each intervening label zero
multiplies it by $9/16$; within that zero block both individual
multipliers decrease. The only additional possible minima are therefore
after the isolated zero and after the last zero. Exact integer comparison
gives

$$
(81/64)^{64}(9/16)>81/64,\qquad
(81/64)^{69}(9/16)^{25}>81/64.
$$

Hence every nonempty individual prefix has multiplier at least $81/64$.
The accumulated original $3x+1$ forcing is strictly positive, so every
later source value is strictly greater than $x_0$. The replayer also
checks this guard directly at all 326 individual source steps.

## Intercept convergence does not repay the zero-run clock

For $t\ge1$ at $W_t$, the first complete non-one chunk on zeros is
$1^{2t},3$. Substitution into the affine target equation gives

$$
N_t=\frac{5\,9^t-1}{4},\qquad h=4t,\qquad j=-1.
$$

If the subsequent ordinary intercept orbit reaches one in $k$ steps
and $a$ divisions while still shadowed by the actual target, the
aligned phase is $h=4t+2k-a$. Its invariant is

$$
I=h+2j=4t-2-(a-2k).
$$

At a reallocation by $L$ exponent-two source steps and $k'$ target
steps at the intercept fixed point, $h$ changes by $2L-2k'$ and
$j$ by $k'-L$. Thus $I$ is unchanged, including across zero blocks.

Every intercept value before its first visit to one is a positive odd
integer greater than one. Multiplying its native equations gives

$$
2^a=N_t\prod_{i=0}^{k-1}(3+1/N_i)<N_t4^k,
\qquad 2^{a-2k}<N_t.
$$

For $t\ge3$,

$$
N_t<2^{4t-2},
$$

equivalently $5\,9^t-1<16^t$. This holds at $t=3$ and the
ratio strengthens thereafter. Therefore $a-2k<4t-2$ and $I>0$.
The desired reset $H_2=(2,-1,1)$ has $I=0$, so convergence of the
intercept and further zero waiting cannot reach it. The premise of
convergence is conditional; there is no proof here that every $N_t$
converges. The small values $t=1,2$ give respectively
$(N_t,k,a)=(11,4,10),(101,7,18)$ and $I=0,2$.

## Controls and remaining scope

The witness uses the actual positive unit forcing in $d=(0,1,5)$,
and positivity is what turns the homogeneous multiplier guard into
a strict minimum. The inequality $3+1/N_i<4$ uses a positive
intercept greater than one. These hypotheses are not asserted for
negative $3x+1$ or the other control maps. The evidence reconstructs
all seven standard signed and multiplier-five control cycles.

This refutes prefix-minimum phase contraction and the specified
zero-only fixed-intercept repair. It does not supply a closed ordinary
source, change its primitive rank, or exclude a mixed-source repayment
using the actual later residue.
