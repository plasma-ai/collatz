---
name: theory/models_computation/L5870_negative_fixed_block_deletion/_proof
title: "Proof of L5870"
desc: "An exact cofactor criterion for integer cycle deletion, with terminal recovery for three primitive negative-cycle blocks."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# Proof of L5870

***

For a word \(V\) of length \(s\) with \(j\) ones, define

\[
 F_V(t)=\frac{3^j t+B(V)}{2^s},\qquad
 B(V)=\sum_{i=1}^j3^{j-i}2^{p_i},\qquad D(V)=2^s-3^j,
\]

where \(p_i\) are its zero-based one positions. The unique periodic
point is \(B(V)/D(V)\). Its denominator is odd, and it has exactly
the stated branch parities: reducing the affine composition modulo
\(2^s\) gives the unique parity cylinder of \(V\). Conversely an
integer lies in that cylinder exactly when it has those first \(s\)
parities. This also follows by successively solving each branch modulo 2. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

Both \(x\) and the integer \(h\) have prefix \(X\), so
\(x-h\) is divisible by \(2^a\). Since \(x>0>h\), \(u\) is positive.
Write \(F_X(t)=\alpha t+(1-\alpha)h\) and
\(F_Y(t)=\beta t+\gamma\). Subtract \(F_Y(z)=z\) from
\(F_Y(F_X(x))=x\). Equivalently, eliminate \(\gamma\). The result is

\[
 (1-\beta)(z-h)=(1-\alpha\beta)(x-h),\qquad
 z-h=\frac{D(x-h)}{2^aD'}=\frac{Du}{D'}.
\]

The identity
\(D=2^aD'+3^{k-b}(2^a-3^b)\), together with
\(\gcd(D',3)=1\), gives the stated gcd. Reducing \(D/D'\) proves the
integer criterion and \(z=h+qD/g\). All these conditions use the literal
integer source; multiplying a rational source by its denominator changes
the offset and proves none of them for the original map.

To prove the terminal clause, a word for the terminal orbit is
\(Y=(10)^t\) or \((01)^t\), \(t\ge1\), starting at \(r=1\) or 2.
The source conductor is

\[
 D_t=2^{a+2t}-3^{b+t},\quad
 g_t=\gcd(D_t,4^t-3^t)\le3^b-2^a.
\]

If \(D_t>0\), source integrality requires
\(D_t/g_t\mid r-h\), by the already proved identity. Once
\(D_t>(3^b-2^a)(r-h)\), this is impossible. Moreover
\(D_{t+1}=4D_t+3^{b+t}\), so the strict bound persists.

The remaining cases are as follows, with every cyclic rotation included.

| X family | negative fixed points | initial positive conductors | final bound |
| --- | --- | --- | --- |
| 1 | -1 | \(D_2=5\) | \(5>r+1\); \(D_1<0\) |
| 110 | -5,-7,-10 | \(D_1=5,g_1=1\) | \(r-h\in\{6,7,8,9,11,12\}\); \(D_2=47>12\) |
| 11110111000 | rotations of the negative 17-cycle | \((D_1,g_1)=(1631,1)\), \((D_2,g_2)=(13085,1)\) | \(-h\le136\); \(D_3=72023>139\cdot138\) |

The last negative cycle has absolute values
17,25,37,55,82,41,61,91,136,68,34 in order. The stated finite values
follow directly from the branches and are recomputed exactly by the
evidence entry point. Thus every possible positive \(D_t\) is excluded.

For the one-letter block this specializes to
\(z+1=D(x+1)/(2D')\) and \(\gcd(D,D')=1\). If the source is nonterminal,
\(D>1\), hence \(D\ge5\), so any integral output is \(qD-1\ge4\).
Here \(D=1\) has only the positive one-containing cell \((n,k)=(2,1)\):
modulo 3 makes \(n\) even and
\((2^{n/2}-1)(2^{n/2}+1)=3^k\) forces the two odd factors to be 1 and 3.

The required occurrence of 110 is automatic in a nonterminal integer cycle.
Multiplying its branch equations gives

\[
 \frac{2^n}{3^k}=\prod_{\text{odd states }y}\left(1+\frac1{3y}\right)
 \le(4/3)^k.
\]

Equality forces every odd state to be 1. Thus a nonterminal cycle has
\(n<2k\), contains a zero, and has a run of at least two ones ending at a
zero. Occurrence does not imply the cofactor divisibility criterion.

**Controls and limitations.** The algebraic identity has analogues with
the native multiplier and offset, but the integer negative fixed points,
unit shift, gcd, and terminal set in this statement use \(3x+1\).
For \(3x-1\), all-odd deletion can fail positivity; for \(5x+1\) the
native terminal orbit is \(1,3,8,4,2\). The evidence replays the complete
cycles through 5 and 17 for the former and 13 and 17 for the latter.
The criterion supplies no source phase satisfying its congruence.
