---
name: theory/g2_divergence/L4524_weighted_original_source_pullbacks/_proof
title: "Proof of the weighted original-source pullbacks"
desc: "Exact word identities and odd-part inequalities give two uniform source-height descents on original arithmetic cylinders."
tags: []
sources: []
created: 2026-10-27T08:00:00Z
updated: 2026-12-09T08:21:53Z
---

# Proof of the weighted original-source pullbacks

***

For a binary word $w$ of length $L$ and weight $a$, put

\[
c(w)=\sum_{i:w_i=1}2^i3^{\#\{j>i:w_j=1\}}.
\]

Its affine branch is $(3^a x+c(w))/2^L$. The word is literal on
exactly one residue class modulo $2^L$, namely
$x\equiv-3^{-a}c(w)\pmod{2^L}$. This follows by induction on
the word length. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) In particular an integer input with an integral affine
endpoint has the stated word. Every literal step from a positive input
stays positive.

## The fifteen-step row

The original dyadic guard gives the literal prefix $11111011011$,
of initial depth five followed by depth two and two further odd steps.
At $x=T^6(n)=(243n+211)/64$, the definition of $B$ therefore gives

\[
B(x)=\frac{17x-75}{32}
    =\frac{4131n-1213}{2048}=y.
\]

The ternary guard makes $m=(272n-419)/243$ integral, because
$29\cdot115\equiv176\pmod{243}$. For
$w=111111010100110$ one has $L=15$, $a=10$, $c(w)=82409$,
and the exact identity

\[
\frac{3^{10}m+82409}{2^{15}}
 =\frac{4131n-1213}{2048}=y.
\]

The right side is an integer from the literal input iterates. The
unique-residue property proves that $w$ is literal from $m$.
The dyadic guard gives $n\ge1439$, so
$m-n=(29n-419)/243>0$.

Write $n+1=32u$. Then $u$ is odd and

\[
m+1=\frac{16(17n-11)}{243}.
\]

On the original dyadic cylinder, $v_2(17n-11)=2$. Hence $d(m)=6$,
$d(n)=5$, and, writing $m+1=64v$,

\[
\frac vu=\frac{8(17n-11)}{243(n+1)}<\frac{136}{243}.
\]

It follows that

\[
\frac{J(m)}{J(n)}=2(v/u)^9
 <2(136/243)^9<\frac1{64},
\]

where the last inequality is the exact integer comparison
$128\cdot136^9<243^9$. The first positive pair on the joint
guard is $n=71071$, $m=79551$, with $y=143356$.

## The sixty-five-step row

Put

\[
n=15775+2^{14}3^{30}k,\qquad
m=2932735+17\cdot2^{65}k,\qquad k\ge0.
\]

The original dyadic guard has initial returns of depths five and two,
followed by depth two and at least two further odd steps. Therefore

\[
B(T^9(n))=\frac{37179n-677}{16384}=y.
\]

For the word

```text
11111111111111010010010001010000001110100110010101111010100110110
```

the length is $65$, the odd count is $37$, and the carry is
$112824469927487018099$. Substitution of $n$ and $m$ proves

\[
\frac{3^{37}m+112824469927487018099}{2^{65}}
 =\frac{37179n-677}{16384}.
\]

The integral right side again proves literalness. Positivity and $m>n$
hold both for the constant terms and for the coefficients of $k$.
The exact depth decompositions are

\[
n+1=2^5(493+2^9 3^{30}k),\qquad
m+1=2^{14}(179+17\cdot2^{51}k).
\]

Both parenthesized terms are odd. The two integer inequalities

\[
30\cdot179<11\cdot493,\qquad
30\cdot17\cdot2^{42}<11\cdot3^{30}
\]

give $u(m)/u(n)<11/30$. Thus

\[
\frac{J(m)}{J(n)}<2^9(11/30)^9<\frac1{16},
\]

the last comparison being $2^{13}11^9<30^9$. At $k=0$ this
is the literal repair $15775\mapsto2932735\mapsto35797$, where
the second arrow denotes sixty-five shortcut steps. The first arrow is
the constructed source operation, not an orbit step.

## Infinite-future consequence and its limits

If the designated input tail has an entire unit-gap depth-$\{2,3\}$
future, [[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|L4500]]
makes the corresponding $B$ output a divergent positive integer orbit
of depth at most five. Each constructed $m$ reaches that output by its
proved literal finite word. Divergence and H2 are unchanged by this
finite prefix. Its smaller $J$ then contradicts
[[theory/g2_divergence/L4523_depth_weighted_source_minimum/_index|a J-minimum of the divergent H2 set]].
No finite example above is claimed to have the required infinite future.

The fifteen-step word can be derived by first setting $z=(17n-14)/3$,
which follows the eleven-bit word $11010100110$ to $B(T^6n)$,
and adjoining four odd steps. More generally an additional $h$ odd
steps gives

\[
m_h+1=\frac{2^h(17n-11)}{3^{h+1}},\qquad
17n\equiv11\pmod{3^{h+1}}.
\]

At $h=5$ this is L4501's ordinary-size descent on
$n\equiv601\pmod{729}$. The new row uses $h=4$ and the weaker
guard $n\equiv115\pmod{243}$. For one fixed positive integer
$n$, the valuation $v_3(17n-11)$ is finite. The formula cannot
increase $h$ indefinitely at that same source. Changing the input by
successive congruence lifts would not establish original-source descent.

The signed $3x-1$ recipe $B$ is the identity on $5,7,10$, so it
does not decrease $J$ there. The quinary recipe on the corresponding
depth phase has leading coefficient $-563/32$, and loses positivity.
The literal words, positive carries, original integer congruences and
controlled whole future are all used; the height order alone supplies
none of those hypotheses.
