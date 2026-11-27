---
name: research/g0_cycles/paired_input_cylinders/window_lifts/finite_windows
desc: "A retained cyclic word supports distinct positive integer windows and every common-window congruence below B^15, while almost all adjacent states fail to glue."
tags: []
sources: []
created: 2026-10-30T12:55:00Z
updated: 2026-10-30T12:55:00Z
---

# research/g0_cycles/paired_input_cylinders/window_lifts/finite_windows

This finite author-recorded control isolates what separate integer
windows omit. It is not an ordinary or rational periodic source, does
not satisfy the cycle product identity, and does not establish an
asymptotic separation ceiling.

The exact symbolic word is retained as
`evidence/assets/window_word.txt`. A greedy confined-word search selected
it; the checker reads the word itself and certifies all the properties
used below, without treating the search or a success log as evidence.
Its parameters are

$$B=193361,\qquad L=22,\qquad K=661104,\qquad A=1047826.$$

Exact powers give $2^A>3^K$. Every cyclic length-22 factor is distinct,
so the word is primitive. Rational logarithm enclosures place its
origin-based homogeneous prefix drift between -0.998547 and 0.999827.
A rotated interval can be wider; no width-two statement for every
cyclic cut is inferred.

At each position $i$, let $f_i,b_i$ be the length-$L$ future and past.
Their exact CRT class is

$$X_i\equiv-\tau_{f_i}Q_{f_i}^{-1}\pmod{P_{f_i}},\qquad
X_i\equiv\tau_{b_i}P_{b_i}^{-1}\pmod{Q_{b_i}}.$$

Put $h_i=P_{f_i}Q_{b_i}$ and $H=\max_i h_i$. Choose the class member
in $[H,H+h_i)$. The checker reconstructs these integers from the word
and proves

$$H\le X_i<2H<B^{15}.$$

Here $H$ has 243 bits. Every assigned past and future is replayed as
an actual ordinary block path, with every value greater than eleven:
8,507,884 exact block divisions in total. The roots $X_i$ are distinct;
equal roots would force identical length-$L$ futures.

All pairwise common-past and common-future congruences of the cyclic
word hold for these chosen roots. A common two-sided window of total
length at least $L$ at two distinct positions would duplicate a cyclic
length-$L$ factor. Hence every shared past or future has length less
than $L$, and the chosen CRT classes supply both its ternary and dyadic
divisibilities. Their coprimality supplies the combined divisibility.

Nevertheless 193310 of the adjacent recurrence equations fail:

$$G_i=p_iX_{i+1}-q_iX_i-t_i\ne0.$$

Every $G_i$ is divisible by the exact overlap modulus
$M_i=P_{f_i}Q_{b_{i+1}}$. Its integer quotients range from -2806
to 3451 and include a nonzero quotient of absolute value one. Separate
window admission and all the shared-window congruences therefore do not
recover one ordinary trajectory. The [window graphs](_index.md) retain
$G_i=0$ rather than discarding this condition.

This control uses the product of past and future moduli. Counting only
one direction would not construct the stated integers. It leaves open
any argument that retains the actual recurrence, the minimum-rooted
return, the cycle product, or more exact word-dependent arithmetic.
