---
name: theory/models_computation/L14001_small_universal_maps/derivation/reset15/rates
title: Equal decrements in two transfer loops
desc: |
  Choose the transfer rates so that the E and U loops remove equal
  amounts of scratch. Align the five possible overruns with the
  same two helper rules.
tags: []
sources: []
created: 2026-12-16T18:56:00Z
updated: 2026-12-16T18:56:00Z
---

# Equal decrements in two transfer loops

***

These parameters realize the shared exit in
[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/_index|the reset at 15]].
It imposes
$$
 \alpha\ell=\beta r=e,\qquad b-a=(\beta+1)r-(\alpha+1)\ell=r-\ell,
 \quad 0<r-\ell<r.
$$
It also gives $d_1+g<k<(\beta+1)r$, positive biases and the required stride
divisions. It concerns the source and the exponents. The
[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/markers|marker calculation]]
and the main proof handle the affine identities and the halt.

## Source and test moduli

Use
$$
 p=23,\quad q=113,\quad m=7pq=18193,\quad h=225,\quad
 s=152093,\quad\gamma=3s+1=456280,
 \quad\lambda=h/s,\quad\eta=\lambda^2\gamma .
$$
Trial division up to 389 proves $s$ prime. It is 1 modulo 4, 2 modulo 3, 4
modulo 7 and 3 modulo 5. In particular $698<1/(1-\eta)<699$. Take address
spacing $S$ divisible by $20,p-1,q-1,s-1$ and 1 modulo 3. Use the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/_index|address construction]],
reserving $M$ for a rate below and writing $M_0$ for its address origin. Use
$\delta=3S$ and an arbitrarily large clock $C$ with the prescribed request
residues. Take $R=\gamma^C s^{M_0-1}$. A nonterminal A target is 1 modulo 3,
B is 2, the stop target is 1.

Choose $P,Q$ before taking the clock large, with
$$
 P\equiv Q\equiv1\pmod{3\cdot5^2\cdot7s},
 \qquad P\equiv1\bmod8,\qquad Q\equiv5\bmod16,
$$
$$
 P\equiv p\bmod p^2,\quad P\equiv13\bmod13^2,\quad P\equiv1\bmod q,
 \quad Q\equiv q\bmod q^2,\quad Q\equiv1\bmod13p .
$$
For
$$
 A_0=P^2s^\delta,\quad E=Q^3,\quad H=A_0-E,\qquad c=A_0/E
$$
require $101/100<c<103/100$. This is possible by taking $Q$ sufficiently
large in its progression, then choosing $P$ in the resulting interval. The
interval length tends to infinity. We have $v_2(H)=2$. Further put
$$
 Y=RPs^\delta,\quad M=Y/Q,\quad N=RQ^2/P=M/c.
$$
The intended rates are $W/\alpha=N$ and $W/\beta=M$.

For a common factor $B$ chosen below use the J stride $mB$, entry shift
$4pqT$ (or $11pqT$ with the same depths) and $T/B=J_0\equiv1\bmod m$. Set
$$
 d_1=5198B=2pqB,\quad d_2=7910B=70qB,\quad
 D=7291B=d_1+7\cdot13p B,
$$
$$
 \Delta=d_2-d_1=2712B=\Delta_0B,\qquad d=D-d_1=2093B.
$$
The J depths are zero on successful A, $d_1$ on successful B, $d_2$ on
failed A and $D$ on failed B. Stop has both counters positive and is exact
like successful A. Indeed impose $Z\equiv2\bmod7$, $hZ\equiv-70q\bmod p$,
$hZ\equiv-7\cdot13p\bmod q$ for the padding. Then the J register
$ZP^iQ^j h^{M_0+i_0-j_0}s^{j_0}$ is $2\cdot4^{j_0}$ modulo 7 for an address
$i_0$ with target $j_0$. On failure the cross congruences for $P,Q$ remove
the nonzero counter and the address periods remove everything else except
$hZ$. All assertions follow modulo $7,p,q$ separately.

## The exact rate equality

Choose a positive $\tau$ of 2-order one, congruent to $1\bmod 5$, prime to
$3,7,q,s$ and divisible by $p$, with
$$
 RQ^2 H\tau\Delta_0\equiv2\bmod13.
$$
This is possible as $13\nmid RQH\Delta_0$. Also require
$$
 J=P(Y-Q)Q^2(\tau/2)\Delta_0-1
$$
to be a unit modulo 7. This excludes at most one further residue. Also
$J\equiv-2\bmod5$. These are fixed moduli, so $\tau$ is bounded
independently of the size of the clock. Let $u$ be an odd positive scale
specified later and put
$$
 \ell=uE,\qquad r=uA_0,\qquad B=\ell H(P/13)\tau .
$$
Define
$$
 \beta+1=13(M-1)\Delta/(2r),\quad \alpha=c\beta,\quad
 W=\beta M,\quad \rho=\lambda\alpha,
 \quad a_*=HJ-E .
$$
Directly $\alpha=a_*/E,\ \beta=a_*/A_0,\ W=a_*R/(PQ)$ and
$e=\alpha\ell=\beta r=u a_*$. In particular $e$, $r$ and $\ell$ are odd and
$v_2(B)=3$. The division gap at U is
$$
 g=\frac{(W+1)\Delta}{\beta+1},\qquad
 \frac gr=\frac{N\Delta}{\ell}-\frac2{13}
 =\frac{RQ^2H\tau\Delta_0-2}{13}\in 2\mathbb Z .
$$
This is why the auxiliary prime 13 divides $P$ and $D-d_1$ but is absent
from $B/\ell$. It avoids rounding an integer down to its predecessor, which
would put $g$ outside the desired range. Also
$$
 \frac{(M-1)(d_1-D)}{(\beta+1)r}=-\frac{161}{1356}
$$
is a unit at 5.

## H and C

Make the H stride $3sU$, with direct deficit $A=sU$ and shifted depth and
entry shift $A'=6U$. To obtain the required E alignment put
$$
 V=h a_*+sE,\qquad
 \frac UB=\frac{t s J}{V(s-6)(P/13)\tau}.
$$
Choose $t\equiv8\bmod16$ prime to $3,5,7,p,q,s$ such that $2000<U/B<2100$.
This is possible because the increment in $U/B$ per unit $t$ tends to
$$
 \frac{s}{hH(s-6)(P/13)\tau}
$$
as $C$ grows for each possible $\tau$. There are only finitely many choices
if we use the least admissible residue in each case. We can make $H$ large
before fixing the clock. Thus the interval in $t$ can be made longer than a
full period of the fixed congruence restrictions. Here $J\equiv-1\bmod8$ and
$V=h HJ+(s-h)E\equiv8\bmod16$ since $H\equiv4$, $s-h\equiv12$ and
$E\equiv13\bmod16$. Thus $v_2(U)=2$. Put
$$
 J_0=\frac{tsJ}8 j,\qquad T=BJ_0.
$$
Choose $j$ odd and prime to $3,5,s$ with $J_0\equiv1\bmod m$. Indeed $J$ is
a unit at $7,p,q$ by construction. Then
$$
 \frac TU=j\frac V8(s-6)(P/13)\tau
$$
is integral and a unit at $3,s$. At 3 this uses $V\equiv sE$, and at $s$ we
have $V\equiv h P Q^6(\tau/2)\Delta_0\not\equiv0$. Choose the free residues
$ZT/U\equiv2\bmod3$ and $hZT/U\equiv6\bmod s$. On H direct depletion of the
$h$-factors the working register divided by $U$ is $2s$ modulo $3s$. On
shifted depletion of $s$ it is $6$ modulo $3s$. These tests use
$\gamma\equiv1\bmod3s$ and the address lengths being 1 modulo $s-1$. The
stated depths follow. In particular $A'>d_2$, and
$$
 m_H=d_2+\frac{\rho+1}{\alpha+1}(A-A')=d_2+t\ell .
$$
The difference is a positive even multiple of $\ell$ and $(s-6)/(3s)$ is a
5-unit.

Choose $l_0\equiv8\bmod16$, prime to $3,5,7,p,q,s$, such that
$$
 1/5<(N-1)D/\ell-(1-\eta)l_0<4/5.
$$
The interval has length greater than 418 and thus contains at least 26
successive candidates in the progression. The excluded primes rule out at
most $9+6+4+2+1+1=23$ of these. Set
$$
 L=l_0\ell,\qquad F=\eta\alpha L,\qquad
 k=F-\alpha L+(W-\alpha)D.
$$
Then $1/5<k/e<4/5$. As $C$ grows, $(d_1+g)/e$ tends to $2/13$ and $m_H/e$
tends to zero. Indeed $e=13(M-1)\Delta/2-r$ and
$g=(M-(M-1)/(\beta+1))\Delta$, while $A/B$ is bounded above by $2100s$. Thus
for large clock
$$
 d_1+g<k<e<(\beta+1)r,\qquad m_H<k.
$$
Also $F>e$ since $F/e=\eta l_0$ and $l_0$ grows without bound. Both $L$ and
$D$ are even, hence $k$ is even after clearing the odd denominators below.

The orders of $T,L$ at 2 are both three. We can impose $L\mid TZ$,
$r\mid TZR$ and $\ell\mid TZ$ with $Z$ odd. For $L$ it suffices to include
the odd part of $l_0$ in $Z$. For $r$, the scale $u$ cancels and
$A_0=P^2s^\delta$ has no factor at $3,7,q$. At $p$ the two factors are
supplied by $P/13$ and $\tau$. At $s$ all factors are supplied by $R$,
because $M_0-1>\delta$. All other required factors are compatible with the
CRT on $Z$. In particular the restored exponent on U is a multiple of $r$,
since it is the incoming working exponent multiplied by $RP s^\delta/Q$ and
at least one $Q$ is present during that action.

## Biases

Put
$$
 z=1+\frac{(M-1)d}{(c-1)\ell},\qquad
 v_0=1+\frac{(N-1)d}{(c-1)\ell}.
$$
They are positive odd integers. Indeed
$$
 \frac{d}{(c-1)\ell}=2093 E(P/13)\tau=7pEP\tau
$$
is even and clears the denominators of $M$ and $N$. Choose
$$
 a=k-D+\ell z,\qquad b=k-d_1+r v_0 .
$$
The identity $M=cN$ gives both
$$
 b-a=r-\ell,\qquad e(z-v_0)=Wd .
$$
Consequently
$$
 h_J=e z-WD=e v_0-Wd_1
    =\alpha(a-k)+(\alpha-W)D=\beta(b-k)+(\beta-W)d_1.
$$
In particular $a-k$ is a multiple of $\ell$ and $b-k+d_1$ is a multiple of
$r$. The second U arrival uses $d_1+g$ with $r\mid g$. The other E entries
align because $D,d_2,m_H,L$ are multiples of $\ell$.

Moreover
$$
 \frac{h_J}\alpha=\ell+\frac{(N-1)d}{c-1}-Nd_1>0
$$
for sufficiently large $C$, since $d/d_1=2093/5198>2/5$ whereas $c-1<3/100$.
The same estimate gives $a-k>ND$. Thus
$$
 h_H=\alpha(a-k)+(\alpha+1)d_2-(\rho+1)A'>0,
 \qquad h_D=\alpha(a-k)+(\beta+1)r-k>0,
$$
since $A'/B<12600$ and $N$ grows without bound. These are the subtraction
biases with the ordinary H and J helper uses and D exact on the U loop.
Their signs modulo two are $h_H,h_J,h_D\equiv1$, because $e,z$ are odd and
$D,A',d_2,k$ are even with odd-denominator rates.

## Clearing the denominators

All ratios and choices through $l_0,z,v_0$ are independent of $u$. Every
stride, depth, bias and scratch increment scales linearly with $u$. At $u=1$
their denominators are odd and prime to 5. Indeed $a_*/E$, $a_*/A_0$,
$a_*R/(PQ)$ and $\lambda$ have this property. So does $U$ since $v_2(U)=2$
and $V\equiv sE\not\equiv0\bmod5$, and $s-6\not\equiv0\bmod5$. Take $u$ a
common multiple of the denominators, odd and prime to 5. This makes every
desired quantity integral and both transfer strides odd 5-units. The D
subtraction stride $h^2TZ\gamma^C$ gives integral scratch increment
$\alpha hTZ\gamma^C$ since $E\mid T$. The choice of $Z$ can absorb
arbitrarily many additional powers of 5. Impose its odd class modulo four as
in the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/markers|marker calculation]].
All other congruences for $Z$ have odd moduli. This fixes the parameters
without any conditions on the variable input.
