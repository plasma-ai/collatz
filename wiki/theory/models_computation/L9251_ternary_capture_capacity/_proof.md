---
name: theory/models_computation/L9251_ternary_capture_capacity/_proof
title: "Proof: Ternary capacity of finite capture catalogues"
desc: "Prefix-free word weights, a finite ternary transfer calculation, and a geometric bound for all negative-shadow heads."
tags: []
sources: []
created: 2026-10-28T13:12:00Z
updated: 2026-10-28T13:12:00Z
---

# Proof: Ternary capacity of finite capture catalogues

***

Words act left to right. Forward letters \(o,u,p\) have counts
\((a,b)=(1,1),(1,2),(0,2)\), and inverse letters \(V,U,P\) have the
corresponding counts. An inverse word has slope \(\alpha=2^b/3^a\).

## Guard cylinders and prefix weights

An inverse word has form \((2^b x+C)/3^a\). Final integrality defines
one residue class modulo \(3^a\), of Haar measure \(3^{-a}\), and
implies all preceding guards: once a rational intermediate has negative
3-adic valuation, none of \(P,U,V\) can restore integrality.

Give letters weights

\[
w(P)=1/16,\qquad w(U)=3/16,\qquad w(V)=3/4.
\]

Their sum is one, and \(w(W)=3^a/4^b\). A prefix-free collection of
finite words has summed weight at most one: replace children by parents
in finite trees, then take increasing finite subcollections.

Starting at \(x=Kn+D\), with \(K\) a positive power of two, stop when
the total slope \(\beta=K2^b/3^a\) first falls below one. Each terminal
guard cylinder has measure

\[
3^{-a}=\beta^2 K^{-2}w(W)<K^{-2}w(W).
\]

These first-crossing words are prefix-free. Every contracting word has
such a prefix. Overlaps between distinct guard cylinders cause no problem:
we use an upper bound by their summed measures, not independence.

## Four retained ternary digits

Let \(B_j(x)\) sum \(\alpha^{-2}\) over all guarded words first
reaching \(j\) ternary divisions, with arbitrarily many intervening
\(P\)'s. The input is \(x\bmod3^j\). Put \(B_0=1\), \(p=1/16\),
and, with arguments on the right reduced modulo \(3^{j-1}\),

\[
g_j(x)=\begin{cases}
\frac9{16}B_{j-1}(4x/3),&x=0\pmod3,\\
\frac94B_{j-1}((2x-1)/3),&x=2\pmod3,\\
0,&x=1\pmod3.
\end{cases}
\]

Then \(B_j(x)=pB_j(4x+2)+g_j(x)\). The permutation
\(P:x\mapsto4x+2\) is one cycle modulo \(3^j\), since
\(P^t(x)-x=(4^t-1)(3x+2)/3\) has valuation \(v_3(t)\).
Thus the exact finite formula is

\[
B_j(x)=\frac{\sum_{t=0}^{3^j-1}p^t g_j(P^t x)}{1-p^{3^j}}.
\tag{1}
\]

These positive sums converge; also \(\max B_j\le(12/5)^j\).
Suppose no word starting from \(Kn+D\), for \(n=-15\pmod{81}\),
crosses slope one before four ternary divisions. Cut every path at four
divisions and bound all its later first-crossing continuations by their
prefix weights. The relative measure of all contracting guard cylinders
in this original ball is at most

\[
K^{-2}B_4(-15K+D).
\tag{2}
\]

Indeed the weight at the cut is \(3^{-4}B_4(-15K+D)\); conditioning
on the ball cancels \(3^{-4}\). The unit \(K\) preserves ternary measure.

## Packet shadows and original price

For integers \(q\ge8,r\ge0\), the actual packet \((ou)^r\) sends
\(n=q8^r-3\) to \(z=q9^r-3\). An inverse word with at most
\(2r\) ternary divisions is also legal from the shadow \(-3\).
After \(a\) divisions the difference is \(q3^{2r-a}2^b\), still
divisible by three whenever another shared division is required.

Write the shadow as \(-v-1\), and put \(d=2b-3a\). Inverse updates are

\[
\begin{array}{c|c|c}
&v\text{ update}&d\text{ increment}\\ \hline
V&2v/3&-1\\ U&(4v+1)/3&1\\ P&4v+1&4
\end{array}
\]

All legal states have \(v\ge2\). Each multiplicative factor is at
most \((3/2)^{\Delta d}\), so

\[
2\le v\le2(3/2)^d,\qquad d\ge0.
\tag{3}
\]

If \(d=0\), equality throughout forces a word of \(UV\) pairs.
Moreover \(v/2^b\le7/3\): \(U,V\) decrease this ratio, while the
\(P\) additions total at most \(1/4+1/16+\cdots=1/3\), above its
initial value two. For \(t=2r-a\ge0\), \(d\ge1\), the ordinary
endpoint therefore satisfies

\[
\frac{m+1}{q8^r}
\ge2^{d/2}(3/\sqrt8)^t\left(1-\frac7{3q3^t}\right)
\ge\frac{17\sqrt2}{24}>1.
\]

For \(d=0\), the endpoint is
\(m=q8^{a/2}9^{r-a/2}-3\ge n\). No inverse word with at most
\(2r\) divisions pays this original.

At exactly \(a=2r\), \(d\) is even and the actual endpoint is

\[
X=K(n+3)-v-1=Kn+D,\quad K=2^{d/2},\quad D=3K-v-1.
\tag{4}
\]

Each such shadow has a unique first forward path to \(-3\). Any
inverse path from \(-3\) to it consists of \(UV\) cycle padding and
the reversal of that first path. The first-hit count \(a_J\) is even
and at most \(2r\); removing the padding leaves \(d\) unchanged.
Thus the statement's heads contain every head at the cut, and possibly
additional heads unavailable at a small \(r\).

The only heads with \(d<6\) are

\[
(v,d,K,D)=(2,0,1,0),\ (4,2,2,1),\ (9,4,4,2).
\tag{5}
\]

The finite paths for \(2\le v\le10\) verify this, as included in the
certificate. None crosses slope one through four divisions on the original
ball. For \(K=1\), its center is \(-15\). With at most three divisions
a contraction permits no \(P\); the initial \(U\) then reaches
\(-20=1\pmod3\), forcing a \(P\). With four divisions contraction
requires \(b\le6\). An initial \(U\) followed by a forced \(P\)
already makes the total minimum \(b=7\). An initial \(P\) would require
four \(V\)'s, but the first reaches \(-39=0\pmod3\), forbidding the
second. For \(K=2\), the center \(-29=1\pmod3\) forces an initial
\(P\), and \(2\cdot4(2/3)^4>1\). For \(K=4\), only four \(V\)'s
could contract; the center \(-58\) again reaches \(-39\) after the
first. Finally \(d\ge6\) gives \(K\ge8\), and \(8(2/3)^4>1\)
excludes early crossing without any residue condition. Hence (2) applies
to every head.

## Finite certificate and infinite tail

Formula (1) for \(j=1,2,3,4\), and all first-hit paths for
\(2\le v\le6650\), give exact rational inequalities

\[
B_4(-15)<1/20,\qquad \max_x B_4(x)<26,
\tag{6}
\]

\[
\sum_{\substack{\text{heads }v\\d\le20}}
2^{-d}B_4(-12\cdot2^{d/2}-v-1)<7/80.
\tag{7}
\]

There are 258 heads in (7). Every finite path reaches \(-3\) or a
separately witnessed cycle; none is discarded at a computation limit.
Since \(6650=\lfloor2(3/2)^{20}\rfloor\), (3) proves exhaustive
coverage for \(d\le20\). The adjacent evidence recomputes these finite
rational systems and paths, failing on any unresolved input.

For each even \(d\), (3) bounds the number of heads by
\(2(3/2)^d\). The remaining sum of (2) is at most

\[
26\sum_{d=22,24,\ldots}2(3/2)^d2^{-d}
=\frac{832}{7}(3/4)^{22}.
\]

Exact integer comparison gives
\(7/80+(832/7)(3/4)^{22}<3/10\). The union bound proves the all-head
estimate. Taking only \(v=2\) in (2) gives the direct inverse bound.

## Finite catalogues and actual parameters

For positive integer \(k=h/2\),

\[
\Phi(k)=-12(-2)^{3(4^k-1)}-3=n_h.
\]

The sign uses the odd ordinary integer \(4^k-1\). This extends to
\(\mathbb Z_3\) with \(\Phi(0)=-15\), and elementary lifting of
exponents twice gives
\(v_3(\Phi(k)-\Phi(l))=4+v_3(k-l)\). At each finite level the
resulting injection is a bijection of sets of equal size. Thus \(\Phi\)
is a scaled isometry onto the entire ball, and every nonempty cylinder
there contains infinitely many actual positive even parameters.

Fix a finite catalogue of literal forward words from \(n_h\), followed
by inverse words to donors. For large enough \(h\), each occurring
forward word is a prefix of \((ou)^r\). If its length is odd, append
the next \(u\) to both sides of the co-orbit equality. It then ends
after \(k\) pairs at \(q9^k-3\), with
\(q=12\cdot8^{r-k}\ge8\).

An inverse word with at most \(2k\) divisions cannot pay. Otherwise
split it after \(2k\) divisions, obtaining a head (4) and a fixed suffix.
The donor is a fixed affine function \(\beta n_h+\gamma\). If
\(\beta>1\), it pays only finitely many parameters. If \(\beta=1\),
unique factorization forces \(d=0\) and no suffix letter; the donor is
the unchanged original. Every remaining catalogue member therefore has
slope below one and a guard cylinder belonging to the union bounded by
\(3/10\).

Their finite union is clopen and cannot fill the ball. Its complement
contains a cylinder and hence infinitely many actual parameters. Taking
them sufficiently large excludes all finite small-price exceptions.

For an infinite catalogue the union need not be closed. A small open set
can contain a prescribed countable dense set. The measure bound does not
prove any actual positive parameter uncaptured by unrestricted words.
