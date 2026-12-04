---
name: theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/_proof
desc: |
  The proof of L13567. A least violation ends exactly one step past K
  times its charge, with K odd terms last, because each of its
  prefixes costs no more. Its first two blocks of odd terms are
  shorter than three times the bits of the start, so the second block
  of even terms ends early, and the long word after it fixes the term
  there among the integers of that size. For two orbits, a weighted
  difference is multiplied by 3/2 at each step where both terms are
  odd and loses at most a bounded factor elsewhere; when the even
  counts stay within one and the orbits do not meet, it vanishes in
  one block of odd terms at most. Complete on the page.
tags: []
sources: []
created: 2026-12-03T20:16:44Z
updated: 2026-12-04T02:15:00Z
---

# theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/_proof

[[theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/_index|..]]

This page proves
[[theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/_index|L13567]].
It is author-recorded and uses no other claim.

$T$ is the shortcut map on the positive integers, $E_t(n)$ the
number of even terms among $n,\dots,T^{t-1}(n)$, $b(n)$ the bit
length of $n$, and $C(n,t)=1+b(n)+E_t(n)$. Write $Y_i=T^i(n)+1$. The
step at $i$ is **free** if $T^i(n)$ is odd, that is if $Y_i$ is
even, and a **payment** otherwise:

$$
Y_{i+1}=\tfrac32\,Y_i\ \text{ at a free step},\qquad
Y_{i+1}=\frac{Y_i+1}2\ \text{ at a payment}.   \tag{0.1}
$$

So $Y_{i+1}\le\tfrac32Y_i$ always, a payment does not increase $Y$,
and a run of $r$ free steps from $i$ needs $2^r\mid Y_i$.

## 1. Clause (a)

Let $K\ge1$ and let $(Q,t,n)$ be the least $K$-violation: $t>KQ$,
$Q=C(n,t)$, and no violation has a smaller triple.

**(i)** Let $i<t$. Then $C(n,i)\le Q$, so the triple
$(C(n,i),i,n)$ is smaller than $(Q,t,n)$, and $(n,i)$ is not a
violation: $i\le K\,C(n,i)$.

**(ii)** By (i) at $i=t-1$, $t-1\le K\,C(n,t-1)\le KQ$. With $t>KQ$,
$t=KQ+1$.

**(iii)** $t=KQ+1>K$. By (i) at $i=t-K$,
$KQ+1-K\le K\,(1+b(n)+E_{t-K}(n))$, that is
$E_{t-K}(n)\ge E_t(n)-1+1/K$. Both counts are integers, so
$E_{t-K}(n)=E_t(n)$: the last $K$ terms are odd. $\square$

## 2. Clause (b)

Let $K\ge7$ and let $(Q,t,n)$ be the least $K$-violation;
$b=b(n)$.

**The second gap ends before $3Q$.** Let $r_0\ge0$ be the number of
free steps at the start. Then $2^{r_0}\mid n+1\le2^b$, so $r_0\le b$.
If the first $t$ steps were all free, $t\le b<Q$. So there is a
first gap, of $g_1\ge1$ payments. Let $r_1$ be the number of free
steps after it, up to $t$. At their start $Y\le(n+1)(3/2)^{r_0}$,
because payments do not increase $Y$, and $2^{r_1}$ divides that
$Y$; so $r_1\le b+r_0\log_2\tfrac32<2b$. If there were no second
gap, $t=r_0+g_1+r_1<3b+E_t(n)<3Q$, against $t=KQ+1$. So there is a
second gap, of $g_2\ge1$ payments. By clause (a) the window ends
with a free step, so this gap ends inside the window, at

$$
j=r_0+g_1+r_1+g_2\le r_0+r_1+E_t(n)<3Q .
$$

**The term at $j$ is fixed.** Let $m\ge1$ with $b(m)\le Q$ and
$0\le j'\le j$, and suppose that $T^{j'+i}(m)$ and $T^{j+i}(n)$ have
the same parity for $0\le i<\ell$, where $\ell=t-j$. Put
$u=T^j(n)+1$ and $u'=T^{j'}(m)+1$. By (0.1), at each of the $\ell$
common steps the difference of the two shifted terms is multiplied
by $3/2$ or by $1/2$. So after them it is $3^s2^{-\ell}(u-u')$ for
some $s\ge0$, and it is an integer: $2^\ell$ divides $u-u'$. On the
other hand

$$
0<u\le2^b\,(3/2)^j,\qquad 0<u'\le2^{b(m)}(3/2)^{j'}\le2^Q(3/2)^j,
$$

and $2^Q(3/2)^j<2^{Q+3Q}\le2^{\ell}$, because
$\ell=KQ+1-j>(K-3)Q\ge4Q$. So $u=u'$. $\square$

## 3. Two orbits: clause (c)

Let $n,m\ge1$. Write $Z_i=T^i(m)+1$, $e_i=E_i(n)$, $f_i=E_i(m)$,
$d_i=f_i-e_i$, $a_i=\min(e_i,f_i)$, and let $p_i,q_i\in\{0,1\}$ say
whether the step at $i$ is a payment for $n$ and for $m$. Put

$$
L_i=3^{\,e_i-a_i}\,Y_i-3^{\,f_i-a_i}\,Z_i ,\qquad h_i=\max(1,|L_i|).
$$

$L_i$ is an integer, and one of the two exponents is 0 and the other
$|d_i|$.

**The recurrence.** By (0.1),
$3^{e_{i+1}}Y_{i+1}=\tfrac32(3^{e_i}Y_i+p_i3^{e_i})$, and the same
for $m$. Subtracting and dividing by $3^{a_i}$,

$$
2\cdot3^{\,a_{i+1}-a_i}\,L_{i+1}=3\,\bigl(L_i+p_i3^{\,e_i-a_i}-q_i3^{\,f_i-a_i}\bigr).   \tag{3.1}
$$

**A common free step**, $p_i=q_i=0$: then $a_{i+1}=a_i$ and
$L_{i+1}=\tfrac32L_i$. So $h_{i+1}=\tfrac32h_i$ if $L_i\ne0$, and
$h_{i+1}=h_i=1$ if $L_i=0$.

**Any other step.** $a_{i+1}-a_i$ is 0 or 1, so by (3.1)
$|L_i|\le2|L_{i+1}|+|p_i3^{e_i-a_i}-q_i3^{f_i-a_i}|\le2|L_{i+1}|+3^{|d_i|}$,
and $h_i\le(2+3^{|d_i|})\,h_{i+1}$.

Let $U$ be the set of the $i<N$ with $p_i+q_i\ge1$, and $A$ the
number of common free steps $i<N$ with $L_i\ne0$. Multiplying the
relations over $i<N$,

$$
\Bigl(\frac32\Bigr)^{A}h_0\ \le\ h_N\prod_{i\in U}\bigl(2+3^{|d_i|}\bigr).   \tag{3.2}
$$

This is clause (c). $\square$

## 4. Where the difference vanishes

Suppose $|d_i|\le1$ and $Y_i\ne Z_i$ for $0\le i\le N$.

**Lemma 4.1.** The common free steps $i<N$ with $L_i=0$ are
consecutive steps.

*Proof.* Let $L_i=0$ with $i\le N$. As $Y_i\ne Z_i$, $d_i\ne0$, so
the two shifted terms are $3v$ and $v$, the orbit at $v$ having one
payment more. They have the same parity.

- If $v$ is even and $i<N$, the step at $i$ is free for both, the
  terms become $\tfrac92v$ and $\tfrac32v$, and $L_{i+1}=0$.
- If $v$ is odd and $i<N$, both pay, and the terms become $3B-1$ and
  $B$ with $B=(v+1)/2$; $|L_{i+1}|=1$. Suppose $i+2\le N$. If $B$ is
  even, the orbit at $3B-1$ pays and the other does not, and both
  reach $\tfrac32B$: the orbits meet. If $B$ is odd, the orbit at $B$
  pays and the other does not, and $|d_{i+2}|=2$. Both are excluded.
  So $i+1\ge N$.

So from the first $i_0$ with $L_{i_0}=0$ the difference stays 0 over
common free steps until a common payment, and that payment is the
step $N-1$. The common free steps with $L_i=0$ are those from $i_0$
to that payment, or to $N$. $\square$

**Lemma 4.2.** A run of $r$ free steps of $n$ among its first $N$
steps has $r\le(5b(n)+3N)/8$.

*Proof.* If it starts at $i$, then $2^r\le Y_i\le2^{b(n)}(3/2)^i$
and $i\le N-r$. As $(3/2)^5<2^3$,
$r\le b(n)+\tfrac35(N-r)$. $\square$

## 5. Clause (d)

Under the hypotheses of section 4, let $P=|U|$. Each step is in $U$
or is a common free step, and by the two lemmas at most
$(5b(n)+3N)/8$ common free steps have $L_i=0$. So

$$
A\ \ge\ N-P-\frac{5b(n)+3N}8=\frac58\,(N-b(n))-P .
$$

In (3.2), $h_0\ge1$ and each factor is at most 5. With
$\log_2\tfrac32>\tfrac12$, as $9/4>2$, and $\log_25<\tfrac52$, as
$25<32$,

$$
\log_2h_N\ \ge\ \frac A2-\frac52\,P\ \ge\ \frac5{16}\,(N-b(n))-3P ,
$$

where the middle step is right also when the lower bound for $A$ is
negative. And $P\le e_N+f_N\le2e_N+1$. This is the first part of
(d).

If $N\ge1024\,(1+b(n)+e_N)$, then with $b=b(n)$

$$
\frac5{16}(N-b)-3P-\frac N4=\frac{N-5b-48P}{16}\ \ge\
\frac{976+1019\,b+928\,e_N}{16}>0 ,
$$

so $\log_2h_N>N/4$; then $h_N>1$, $h_N=|L_N|$, and
$|L_N|>2^{N/4}$. $\square$
