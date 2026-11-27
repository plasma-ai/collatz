---
name: research/record_depth_duality/band_state
desc: |
  Full endpoint-preserving crossing state, harmonic denominator clearing,
  and exact failures of per-crossing, per-excursion and lane-only charges.
tags: []
sources: []
created: 2026-10-27T13:35:37Z
updated: 2026-10-27T13:35:37Z
---

# research/record_depth_duality/band_state

***

Keep $a,c,L$ as in
[[research/record_depth_duality/languages|the endpoint language]]. Read the
native word backward, with inverse bits $b_s$ and $x_0=y$. Define

$$
K_s=\sum_{i\le s}b_i,\quad B_s=\lceil s/L\rceil,\quad B_0=0,
\quad J_s=K_s-B_s,\quad \sigma_s=B_s-B_{s-1}.
$$

The exact inverse is $x_s=(2x_{s-1}-cb_s)/a^{b_s}$. Retain positivity,
the odd inverse congruence, and the strict guard $x_s<y$. The index of
the pure suffix height's band of width $L$ is $J_s$, and a crossing
occurs precisely when $b_s\ne\sigma_s$.

## The additive state

Set

$$
E_s=y-c\sum_{i\le s}\frac{b_i a^{K_{i-1}}}{2^i},\qquad
q_s=\frac{2^s}{a^{B_s}},\qquad z_s=a^{J_s}x_s=q_sE_s.
$$

Direct substitution gives the full transition

$$
J_s=J_{s-1}+b_s-\sigma_s,\qquad
z_s=\frac{2z_{s-1}-cb_s a^{J_{s-1}}}{a^{\sigma_s}}.
$$

For pure suffix-positive words $J_s\ge0$, so $z_s$ is an integer.
For $c=1$, $E_s$ decreases and $0<z_s<y$ for $s>0$. An odd inverse
step spends between $a^{J_{s-1}}/2$ and $a^{J_{s-1}+1}/2$ from $E$.
This is a positive real budget, but its size is proportional to $y$;
it is not a logarithmic duration bound.

Literal plus paths may have $J_s<0$. The same formulas remain valid.
For a full word of length $m$, put $h=\max(0,-\min_s J_s)$. The
harmonic outer guard proves

$$
h\le\left\lceil G_a(K_m)/L\right\rceil,
\qquad Z_s=a^h z_s\in\mathbb Z,
\qquad 0<Z_s<a^h y\quad(s>0).
$$

Indeed $K_sL-s=J_sL+(B_sL-s)$ with $0<B_sL-s<L$ for $s>0$;
the outer guard bounds the negative integer $J_s$. Since $G_a=O(\log m)$,
denominator clearing costs only a polynomial factor in $m$. This avoids
assuming a large minimum of the original path. For $c=-1$, $E_s$
increases; the plus-sign budget inequality must not be transferred to it.

## Exact failures of local charges

The following witnesses all keep their original endpoint and native guards.
Their full words are checked by the
[[research/record_depth_duality/evidence/_index|evidence entry point]].

| Proposed supplier | Exact failure | Remaining possibility |
| --- | --- | --- |
| Positive least-residue charge at each crossing | $3x+1$, word 0111, path $14,7,11,17,26$: prepending zero to 111 crosses a band but keeps least endpoint 26. | A charge across many dependent excursions. |
| Positive charge at every complete excursion after modulus saturation | Word 0101110111 at endpoint 593: the final backward excursion has zero lift after the modulus already exceeds 593. | A global bound allowing individually free excursions. |
| Fixed fractional budget loss at each excursion | Endpoint $y=26+27t$, word 0111: one excursion loses only $9/8$ from an incoming budget $y-5/4$. | A history-dependent arithmetic charge. |
| Linear factor complexity for every wider strip | L7951 constructs exponentially many factors. | A bound using native arithmetic specifically at $q=\lceil\log_2 y\rceil$. |
| $m\le2B\lceil\log_2 y\rceil$ for every map, where the pure range is less than $B\log_2 a$ | $5x+1$: $y=26785808$, $m=355$, $B=7$, $q=25$, so $355>350$. | A coefficient-three version is open and still needs control of $B$. |

For the second witness, the forward path is

```text
274,137,206,103,155,233,350,175,263,395,593
```

Its backward band indices are $0,0,0,1,0,0,1,1,0,1,0$, and the least
endpoints of its successive suffixes are
$1,2,8,26,26,26,107,593,593,593,593$. At depth 8 the modulus is
$3^6=729>593$; depths 9 and 10 form a whole zero-lift excursion.
The lane-charge counterexample has another native witness at
$y=92495933,m=520,B=8,q=27$, giving $520>432$.
Neither finite example is a statement about divergence or an asymptotic
depth bound.

## Local-time alternative and its gap

A logarithmic visit bound in each size band $[A,2A)$ would yield only
$O((\log y)^2)$ total time below a record, so it would be an intermediate
tool rather than the needed depth theorem. Compressing all returns to one
word or one length/odd-count pair is unjustified. The native path from
11395926 to its record 228615128 in 151 steps visits $[2^{23},2^{24})$
50 times; its 49 successive returns use 10 distinct length/odd-count pairs
and 14 distinct words. The evidence reconstructs this path from its start.

For any actual return from $x$ to $x'$ in that band, the exact identity is

$$
\log_2(x'/x)=k\log_2 a-\ell+
\sum_{\text{odd steps }j}\log_2\left(1+\frac{c}{a x_j}\right).
$$

The additive correction cannot be discarded in asserting that the pure
increment lies in $(-1,1)$. Keeping the entire ordered return family
avoids false periodic compression, but does not itself prove sparsity.

The unresolved depth input is a total charge for long sequences of guarded
zero-lift excursions, including the negative-band outer relaxation. Cutting
into confined pieces is justified by L7950; turning the count of pieces
into a logarithmic total remains unproved. The
[[research/record_depth_duality/guarded_blocks|guarded mechanical family]]
isolates an explicit arithmetic test for that missing dependence.
