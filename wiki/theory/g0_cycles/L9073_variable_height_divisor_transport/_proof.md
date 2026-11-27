---
name: theory/g0_cycles/L9073_variable_height_divisor_transport/_proof
desc: "Variable-height carries transport the complete cyclic numerator divisor and have an exact converse."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9073_variable_height_divisor_transport/_proof

***

Write $S_i=\sum_{j<i}e_j$ and

\[
N(e)=\sum_{i=0}^{K-1}3^{K-1-i}2^{S_i},\qquad D=2^A-3^K.
\]

All exponents are positive integers. Thus $N,D,G,\delta$ are odd,
and $D$ is prime to three. The rotation identity

\[
2^{e_i}N(e^{(i+1)})=3N(e^{(i)})+D
\]

shows that the entire gcd with $D$ is invariant under rotation.
Consequently $X_i=N(e^{(i)})/G$ are positive odd integers and

\[
2^{e_i}X_{i+1}=3X_i+\delta.
\]

These are native $3X+\delta$ labels. They are ordinary positive
unit-forcing labels only when the source itself has $D\mid N$.

## Weighted numerator and every intermediate row

Let $F_i=\sum_{j<i}f_j$. Telescoping gives

\[
F_i=S_i+h_i-h_0,\qquad \sum_i f_i=A,\qquad
2^{h_0}N(f)=\sum_i2^{h_i}3^{K-1-i}2^{S_i}=M.
\]

Both accumulators are literal append recursions, starting at zero:

\[
N_{\rm new}=3N+2^S,\qquad
M_{\rm new}=3M+2^{S+h_i},\qquad S_{\rm new}=S+e_i.
\]

Because $G$ is odd and divides $N$, the three divisibilities in
the statement are equivalent. No separate divisibility of an unfinished
prefix accumulator is asserted. The rotation identity for the positive
target then makes every $Y_i=N(f^{(i)})/G$ odd integral. Subtracting
its complete orbit row, after multiplication by $2^{h_i}$, from
the source row multiplied by $q$ gives

\[
2^{e_i}C_{i+1}=3C_i+\delta(q-2^{h_i}),\qquad
2^{f_i}Y_{i+1}=3Y_i+\delta.
\]

At any rotated cut, the same weighted identity gives $GC_i$ as
a sum of positive weights times $q-2^{h_j}\ge0$. If some height is
below $L$, at least one summand is positive at every cut. Hence

\[
0<C_i=qX_i-2^{h_i}Y_i<qX_i.
\]

## Decoder and converse

If $h<L$, the difference $qX-2^hY$ of the indicated odd labels
has valuation exactly $h$. If $h=L$, it is $q(X-Y)$, divisible
by $2^{L+1}$, including zero. This proves the stated decoder.

Conversely, use the decoder and exact recurrence to define a closed
carry. Each $Y_i=(qX_i-C_i)/2^{h_i}$ is odd integral: below level
$L$ the quotient subtracts an odd number from an even one; at level
$L$ it subtracts an even number from $X_i$. The bound at the
initial cut gives $Y_0>0$. Positivity propagates because

\[
2^{e_i}(qX_{i+1}-C_{i+1})
=3(qX_i-C_i)+\delta2^{h_i}>0.
\]

The same subtraction now proves the target row. Closure of the carry
and decoder gives $h_K=h_0$, $Y_K=Y_0$, and the original $K,A,D$.
Closing all target rows yields $DY_0=\delta N(f)$, whence

\[
N(f)=GY_0,\qquad \gcd(N(f),D)=G\gcd(Y_0,\delta).
\]

This is the full divisor charge. Exact $G$ need not survive rational
transport, but it does survive actual ordinary forcing $\delta=1$.

## Level one and the rank limitation

At $L=1$, set $p_i=1-h_i\in\{0,1\}$. Then

\[
f_i=e_i+p_i-p_{i+1},\qquad
M=2N-\sum_i p_i r_i,\qquad
2^{e_i}C_{i+1}=3C_i+\delta p_i.
\]

Thus a legal pulse is admitted precisely when its weighted sum is
divisible by the complete $G$. A nonempty proper pulse has
$0<C_i<X_i$ at every cut by the rotated subset-sum expression.
The minimum-cut condition $p_0=0$ recovers
[[theory/g0_cycles/L9069_bounded_cyclic_carry_descent/_index|L9069's bounded carry supplier]].
The decoder forbids $C\equiv2\pmod4$. At level two its forcing
digits become $0,2,3$.

The theorem alone does not lower rank. Constant heights below $L$
give a positive carry for the identical target; rotations can also
occur. The separate block, primitive-root and actual-minimum tests
in [[theory/g0_cycles/L9074_complete_height_target_language/_index|the complete-language rank account]]
are essential. The generic algebra also works with an odd multiplier
and signed forcing in the corresponding native rows; positivity and
ordinary unit-three selection are extra hypotheses, not consequences
of the algebra.
