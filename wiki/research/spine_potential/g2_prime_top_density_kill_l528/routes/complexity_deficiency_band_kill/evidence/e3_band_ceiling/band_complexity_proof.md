---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e3_band_ceiling/band_complexity_proof
title: Cubic factor complexity of every logarithmic greedy band
desc: |
  Candidate proof, awaiting adversarial audit: for every fixed c > 0
  the gap-one greedy band's depth and parity words have factor
  complexity O_c(n^3), via the exact ceiling normal form for the
  greedy counter, an O_c(n^2) bound on circular-order changes of the
  thresholds, and at most n+1 phase words per order cell.
tags: []
sources: []
created: 2026-07-31T03:37:04Z
updated: 2026-07-31T03:37:04Z
---

# Cubic factor complexity of every logarithmic greedy band

***

## Precise statement

**Ladder label: candidate proof awaiting adversarial audit.**

Put

\[
\lambda=\log _2(3/2),\qquad \beta=1-\lambda=\log _2(4/3).
\]

Fix \(c>0\).  Consider the gap-one greedy band over depths
\(\{1,2\}\): after a finite all-depth-two prefix ending at the first
crossing, choose

\[
d_j=\begin{cases}
2,&\rho_j<c\log _2(j+2),\\
1,&\rho_j\ge c\log _2(j+2),
\end{cases}
\qquad
\rho_j=\lambda D_j-j,\quad
D_j=\sum_{i<j}d_i .
\tag{B}
\]

The prefix is chosen as in the band lemma, after the target increments
are smaller than the depth-two gain.  Let \(v_j=d_j\) be the depth word,
and let

\[
w=1^{d_0}0\,1^{d_1}0\,1^{d_2}0\cdots
\]

be its parity word.  Then

\[
p_v(n)=O_c(n^3),\qquad p_w(n)=O_c(n^3).
\tag{T}
\]

In particular every member of the logarithmic greedy band family has
subexponential parity-factor complexity.  This is the exact owed
complexity leg on the Lane A route.

## 1. Exact ceiling normal form

Let

\[
s_j=D_j-j=\#\{i<j:d_i=2\}.
\]

Then (B) chooses depth two exactly when

\[
s_j<f(j),\qquad
f(x):=\frac{\beta x+c\log _2(x+2)}{\lambda}
      =a x+b\log(x+2),
\tag{1}
\]

where \(a=\beta/\lambda\in(0,1)\) and
\(b=c/(\lambda\log 2)>0\).  Since

\[
f(x+1)-f(x)
=a+b\log\frac{x+3}{x+2}\longrightarrow a<1,
\]

there is \(J_0\) such that

\[
0<f(j+1)-f(j)<1\qquad(j\ge J_0). \tag{2}
\]

Let \(J\ge J_0\) be the first crossing in the all-depth-two prefix.
Immediately before it, \(s_{J-1}=J-1<f(J-1)\), while at the crossing
\(s_J=J\ge f(J)\).  Since \(f\) is increasing,

\[
J-1<f(J)\le J,
\]

and the depth-one choice at \(J\) gives
\(s_{J+1}=J=\lceil f(J)\rceil\).

We claim inductively that

\[
s_j=\lceil f(j-1)\rceil\quad(j\ge J+1),\qquad
d_j-1=\lceil f(j)\rceil-\lceil f(j-1)\rceil\quad(j\ge J+1).
\tag{3}
\]

Indeed, if \(s_j=A=\lceil f(j-1)\rceil\), then (2) puts
\(f(j)\) in \((A-1,A+1)\).  If \(f(j)\le A\), the greedy rule leaves
\(s\) fixed and \(\lceil f(j)\rceil=A\).  If \(f(j)>A\), it raises
\(s\) by one and \(\lceil f(j)\rceil=A+1\).  This proves (3), including
the possible equality case \(f(j)=A\).

Thus, up to a finite prefix, the depth word is the first-difference
coding of the ceiling of one fixed linear-plus-logarithmic function.

## 2. Cubic complexity of the depth word

Fix \(n\ge1\).  For a real start \(x\ge J\), put

\[
A_t(x)=f(x+t)-f(x),\qquad 0\le t\le n.
\]

For fixed \(x\), allow the initial phase \(y\) in
\(\lceil y+A_t(x)\rceil\) to range over one circle.  The resulting
length-\(n\) first-difference word changes only when
\(y+A_t(x)\) is an integer.  There are at most \(n+1\) such thresholds,
so fixed \(x\) permits at most \(n+1\) words.

As \(x\) varies, this set of words can change only when two thresholds
exchange circular order, i.e. when

\[
A_t(x)-A_s(x)\in\mathbb Z,\qquad 0\le s<t\le n. \tag{4}
\]

For a fixed pair \(s<t\),

\[
A_t(x)-A_s(x)
=a(t-s)+b\log\frac{x+t+2}{x+s+2}. \tag{5}
\]

This is strictly decreasing in \(x\), with total range on
\([J,\infty)\)

\[
b\log\frac{C+t}{C+s},\qquad C=J+2.
\]

Consequently (4) has at most
\[
1+b\log\frac{C+t}{C+s}
\]
solutions.  If \(K_n\) is the total number of all such crossing
points, counted with multiplicity, then

\[
K_n\le {n+1\choose2}
+b\sum_{0\le s<t\le n}\log\frac{C+t}{C+s}. \tag{6}
\]

The logarithmic sum is quadratic.  Indeed,

\[
\begin{aligned}
\sum_{s<t}\log\frac{C+t}{C+s}
&\le n\sum_{s=0}^{n-1}\log\frac{C+n}{C+s}\\
&\le n\left(
   \log(1+n/C)+
   \int_0^n\log\frac{C+n}{C+x}\,dx\right)\\
&=n\left(\log(1+n/C)+n-C\log(1+n/C)\right)\\
&\le n\bigl(n+\log(1+n/C)\bigr)
=O(n^2).
\end{aligned}
\tag{7}
\]

Hence \(K_n=O_c(n^2)\).  The crossing points cut
\([J,\infty)\) into at most \(K_n+1\) cells.  Within each cell the
integer parts and circular order of all \(A_t\) are fixed, so the
at-most-\(n+1\) phase words above are the only possibilities.  At a
crossing point itself, allowing all phases again contributes at most
\(n+1\) further words.  Therefore the tail has at most

\[
(2K_n+1)(n+1)=O_c(n^3)
\]

length-\(n\) factors.  The finite prefix contributes only \(O_c(1)\)
more.  This proves \(p_v(n)=O_c(n^3)\).

The use of all real \(x\) and all phases \(y\) is an upper-bound
relaxation: every integer start and its actual phase are included.
No equidistribution or Diophantine separation is assumed.

## 3. Transfer to the parity word

The morphism \(d\mapsto1^d0\) has block lengths two and three.  A
length-\(N\) parity factor is determined by

1. the depth block containing its first symbol;
2. one of at most three offsets inside that block; and
3. the next \(N+1\) depth symbols.

Those \(N+1\) symbols emit more than enough parity symbols because
every block has length at least two.  Thus

\[
p_w(N)\le3p_v(N+1)+O_c(1)=O_c(N^3),
\]

which proves (T).

## Route consequence and scope

The route already supplies the plus-lane FLOOR value pin and the
escape-time complexity lower bound.  Combining those cited legs with
(T) gives its stated candidate kill: no divergent positive plus-lane
orbit realizes a logarithmic greedy-band word.  The `+1` is spent in
the FLOOR bank/value pin; the complexity lemma itself is a
sign-independent word theorem and does not pretend to transport that
pin to the \(3x-1\) twin.  The conclusion kills this designed band
family as orbit words, not the whole corner and not arbitrary
log-bounded words.

No external theorem is used in this proof.
