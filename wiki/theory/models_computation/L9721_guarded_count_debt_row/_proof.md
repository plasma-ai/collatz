---
name: theory/models_computation/L9721_guarded_count_debt_row/_proof
title: "Proof of the guarded transient row"
desc: "The actual following P fixes eight more source bits, forces all seventeen native exponents and leaves a strictly quantified even-count debt."
tags: []
sources: []
created: 2026-10-29T10:39:07Z
updated: 2026-10-29T10:39:07Z
---

# Proof of the guarded transient row

***

Use the positive integral normalized coordinate from
[[theory/models_computation/L9718_integer_grouped_selector/_index|L9718]].
For $R_m=P^mQ$,

$$
F_m(z)=\frac{3^{5m+7}z+2^{8m}}{2^{8m+11}}.
$$

A followed by B and then P implies $256\mid F_1F_2(z)$.
The two-return numerator is $3^{29}z+C$, where
$C=3^{12}2^{16}+2^{27}2^8$. Consequently

$$
z\equiv-C3^{-29}\equiv7143206753206272\pmod{2^{54}}.
$$

The weaker AB-only guard is $z=35963591262208+2^{46}k$; the
following P forces $k\equiv101\pmod{256}$. Thus an arbitrary valuation
choice from the weaker cylinder is not an admitted recurring-source choice.

Starting from $y_0=z/128+1$, form $p_i=3y_{i-1}+1$ and
$y_i=p_i/2^{e_i}$ for the tuple in the statement. Each $p_i$ is affine
in z. On the stated cylinder its constant has valuation $e_i$ and its
varying term has larger valuation. This gives integral odd positive
$y_i$ and the exact native word. The following table supplies every
unhalved production $p_i=a_i z+b_i$; it also makes the finite height
comparisons independently reproducible.

| i | e_i | a_i | b_i |
|---|---|---|---|
| 1 | 2 | 3/128 | 4 |
| 2 | 2 | 9/512 | 4 |
| 3 | 2 | 27/2048 | 4 |
| 4 | 2 | 81/8192 | 4 |
| 5 | 1 | 243/32768 | 4 |
| 6 | 2 | 729/65536 | 7 |
| 7 | 5 | 2187/262144 | 25/4 |
| 8 | 4 | 6561/8388608 | 203/128 |
| 9 | 6 | 19683/134217728 | 2657/2048 |
| 10 | 2 | 59049/8589934592 | 139043/131072 |
| 11 | 2 | 177147/34359738368 | 941417/524288 |
| 12 | 1 | 531441/137438953472 | 4921403/2097152 |
| 13 | 2 | 1594323/274877906944 | 18958513/4194304 |
| 14 | 1 | 4782969/1099511627776 | 73652755/16777216 |
| 15 | 4 | 14348907/2199023255552 | 254512697/33554432 |
| 16 | 1 | 43046721/35184372088832 | 1300409003/536870912 |
| 17 | 1 | 129140163/70368744177664 | 4974968833/1073741824 |

The endpoint is $2^{-20}F_2(z)+9489/4096$ by substitution.
The target tuple has length 17 and exponent sum 40, whereas A has
type (17,27). The state scale therefore changes from -7 to -20.

Every positive z in this residue class exceeds 759037952. The table
gives $a_i\leq3/128$ and
$(3/128-a_i)759037952+4-b_i\geq0$, so the complete target row
maximum is the first production $3z/128+4$. If Z is the greatest
normalized macro cut, $z\leq Z$ and the source complete maximum is
$(497664Z+1684)/13$. The difference from $3Z/128+4$ has positive
slope and positive value at 759037952, proving strict decrease for
the whole row.

For completeness, the source height formula follows directly from P
and Q: in either macro the last unhalved production is $T(x')$, where
$T(u)=(16u-4)/3$ and $x'$ is the ending original cut. All earlier
productions are smaller on the ordinary cut domain. Taking the greatest
ending cut gives $M=T(X)=(497664Z+1684)/13$.

This proves only a transient row. No cyclic scale return, equality of
the total even counts, or nonterminal target closure follows from its
positive height margin.
