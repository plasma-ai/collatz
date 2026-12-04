---
name: theory/g1_tower/L8483_bounded_toll_radix_cycles/_proof
desc: An explicit integral family reduces unbounded mean loss to sublinear radix length.
tags: []
sources: []
created: 2026-10-27T23:44:25Z
updated: 2026-10-27T23:44:25Z
---

# theory/g1_tower/L8483_bounded_toll_radix_cycles/_proof

***

A nonzero residue modulo the odd number $a=q^h$ has exactly one odd
representative in $(0,2a)$. Every input to this residue selection is
prime to $q$, so the selected $c$ is also prime to $q$.

The closing numerator $2^K-c_{\rm end}$ is positive by the stated
threshold. It is odd, divisible by $q^h$, and its quotient after
removing the full $q$-valuation is an odd positive integer prime to $q$.
This proves the closing edge and $d_{\rm end}\ge h$.

For a subsequent bank $n>T$, one has $bn>2a>c$. Therefore
$$
R_h(n)=\frac{bn-c}{q^{v_q(bn-c)}}>0,\qquad
R_h(n)<\frac ba n<n.
$$
The numerator is odd and divisible by $a$, so $R_h(n)$ is again a
positive unit modulo $2q$ and the removed valuation is at least $h$.
Strict descent proves termination on positive integers.

For the entry edge, the least allowed $k$ exists and satisfies
$h\le k\le\lceil h\log_2q\rceil$. Its toll $2^kn_*-a$ is positive
and less than $a$: when $k>h$, minimality gives $2^kn_*\le2a$;
when $k=h$, use $n_*\le T$. Equality with $a$ is impossible for an
odd unit bank and $k\ge1$. The toll is odd and prime to $q$.
All reversed updates and both boundary edges now satisfy exactly
$2^{K_i}m_{i+1}=q^{D_i}m_i+C_i$.

Let $r=t-2$ be the number of updates and $k=k_{\rm start}$. Then
$$
N=K+hr+k,\qquad
0\le\tau=\sum_i\log_2C_i<t(1+h\log_2q).
$$
Consequently the lower bound in the statement follows from $N\ge K$.
For the upper bound, $\tau\ge0$ and
$hr+k\le(r+1)\lceil h\log_2q\rceil\le t\lceil h\log_2q\rceil$.
This proves the two inequalities.

For fixed $h$, the additive constants are fixed, so $\mu$ is unbounded
if and only if $K/t$ is. An unbounded ratio has a subsequence tending
to infinity, which is the asserted $t=o(K)$ formulation.

## What remains open

For the native multiplier, obtaining this compression for every fixed
$h$ would refute the uniform generalized-cycle supplier L3789. No
such sequence is proved. Termination gives an upper bound on the
update count in terms of input height, not the needed lower bound or
the desired sublinear subsequence. A linear lower bound within this
family would not bound all generalized cycles.

## Negative control

For $3x-1$, choose the odd residue $c\equiv-bn\pmod a$ and set
$R(n)=(bn+c)/q^{v_q(bn+c)}$. Now $R(n)<(b/a)n+2$, so descent
holds above $T_-=\lceil2a/(a-b)\rceil$. Close using
$n_0=(2^K+c_{\rm end})/q^{v_q(2^K+c_{\rm end})}$ with
$c_{\rm end}\equiv-2^K\pmod a$. Prepend an edge with $k=h$
and the least $d\ge h$ for which $q^d>bn_*$. Its toll is bounded
in terms of $h$ alone. The same integrality argument and the same
unboundedness/compression equivalence follow, with different
bounded constants. The natural-five positive construction is
already included in the statement, with units modulo $10$.

Thus the construction is not an actual-orbit or sign-separation argument.
Its exact controls are retained with the finite first tests.
