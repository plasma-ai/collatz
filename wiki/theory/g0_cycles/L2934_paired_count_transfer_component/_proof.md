---
name: theory/g0_cycles/L2934_paired_count_transfer_component/_proof
desc: "Complete phase-edge algebra, denominator containment and strict one-lap block rank."
tags: []
sources: []
created: 2026-10-27T20:14:54Z
updated: 2026-10-27T20:14:54Z
---

# theory/g0_cycles/L2934_paired_count_transfer_component/_proof

***

Write $\rho(v)=\sum_{r=0}^{k-1}3^{k-1-r}2^{v_0+\cdots+v_{r-1}}$
for a positive exponent word of length $k$ and sum $a$.
At the paired source boundaries, $x=18w+1$ and

$$
2^{s+4}w'=3^{s+2}w+d_s,\qquad (d_0,d_1,d_2)=(0,1,5).
$$

The two preceding exponent-two steps give $x=1\pmod {18}$ on an
ordinary source. Positive rational closure with a nonzero label gives
$w>0$ at all boundaries, because the complete return has positive
constant term and multiplier below one.

## The declared graph

For a state $u=(h,j,b)$ set $Z_u(w)=14\,2^h3^j w+b$. Its eight states are:

| Name | State |
|---|---|
| A | $(-1,1,1)$ |
| B | $(-1,1,2)$ |
| C | $(0,0,1)$ |
| D | $(0,1,5)$ |
| E | $(1,0,1)$ |
| F | $(1,0,3)$ |
| G | $(1,1,7)$ |
| H | $(2,-1,1)$ |

An edge $u\xrightarrow{s,v}u'$ is present exactly when $v$ is a
positive composition with

$$
\begin{aligned}
k&=s+2+j'-j\ge1, &a&=s+4+h-h'\ge k,\\
\rho(v)&=2^a b'-3^k b+14\,2^h3^{j'}d_s.
\end{aligned}
$$

This is a finite definition: the two counters are fixed by the states
and label. Matching the slope and constant term proves the affine identity
$F_v Z_u=Z_{u'} F_s$ in the coordinate $w$. The exact enumeration has
37 edges. No assertion that this is a maximal component of an infinite
graph is needed.

On a closed path, the changes in $j$ and $h$ telescope, so the output
has the source's presented $K,A$. The endpoint identities give actual
closure. All displayed slopes and intercepts are positive, so the
boundaries and all positive-forcing intermediate values are positive.

## The entire denominator and original rank

Let $q$ be the reduced denominator of the rational source. Every source
boundary has denominator dividing $q$, and every target boundary lies in
$(1/q)\mathbb Z[1/6]$. Closed-word reconstruction gives its denominator
dividing $\Delta=2^A-3^K$, which is prime to six. Consequently its
denominator divides $q$. In particular an ordinary source gives integer
boundaries. Forward dyadic transport together with each rotated odd
denominator makes every intermediate value an integer. Each rotated
numerator is odd, so all values are odd and the prescribed valuations
are exact. This is one full-conductor argument, not separate local lifts.

If there are $n$ source labels, its number of exponents above one is
$2n=A-K$. For every positive target word with these same totals,

$$
b_{\rm target}=A-K-\sum_{e\in v}\max(e-2,0).
$$

A target exponent at least three strictly reduces this block count.
If its presentation repeats a primitive word $r>1$ times, the primitive
excess is $(A-K)/r<A-K$ instead. Thus the lexicographic primitive rank
decreases in both cases. A nonzero source label gives $A<2K$, so the
ordinary target is not a repetition of the odd fixed point one. The
argument requires one source lap; multiplying the source totals does not
preserve this comparison automatically.

## Uniform paths and the calibration word

The following C-to-C paths establish the stated arbitrary-concatenation
language. Repeated labels traverse the indicated loops.

| Source labels | State path | Output words along the path |
|---|---|---|
| $0$ | C,C | 22 |
| $1$ | C,C | 113 |
| $2^a0$ | C,D, repeated D, C | $12111,(1311)^{a-1},4$ |
| $2^a12$ | C,D, repeated D, G,C | $12111,(1311)^{a-1},112,151$ |
| $2^a110^b1$ | C,D, repeated D, G,A, repeated A, E,C | $12111,(1311)^{a-1},112,124,(22)^{b-1},2,321$ |

Every nonzero generator has an exponent at least three. These are
literal affine identities for all $a,b\ge1$, not a census of lengths.

The label word

$$
S_2=(0,1,0,2,1,2,1,2,2,2,2,2,1,2,2,1,1)
$$

has the closed state path

$$
A,E,C,B,D,G,B,B,D,D,D,D,D,G,B,D,G,A.
$$

Its output chunks are

$$
2\mid321\mid221\mid2111\mid112\mid1511\mid131
\mid2111\mid1311\mid1311\mid1311\mid1311\mid112
\mid1511\mid2111\mid112\mid124.
$$

They have total counts $(58,92)$, the same as the source, and a strict
block loss. This is a rational calibration of the construction; it is
not an exhibited ordinary nontrivial cycle.

## Controls and missing coverage

The native $3x-1$ cycles have different forcing; the multiplier-five
cycles have different slopes and constants. Negative $3x+1$ cycles fail
positive source closure. The odd fixed point one has no nonzero label.
The executable checks reconstruct all seven native signed, multiplier-five
and negative controls without excluding any of them.

The proof constructs a target when the finite path exists. It supplies
no path for every ordinary source. The count-transfer research account
retains a positive seven-residual word rejected by this graph and the
L2930 graph, and the exact scope of the remaining repairs.
