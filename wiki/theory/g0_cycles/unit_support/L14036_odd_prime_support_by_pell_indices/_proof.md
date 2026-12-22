---
name: theory/g0_cycles/unit_support/L14036_odd_prime_support_by_pell_indices/_proof
desc: |
  At each normalized index above one, two cyclotomic
  factors supply distinct new primes. Separate the
  least row of each squarefree part on a rotation grid.
tags: []
sources: []
created: 2026-12-17T06:38:18Z
updated: 2026-12-17T06:38:18Z
---

# theory/g0_cycles/unit_support/L14036_odd_prime_support_by_pell_indices/_proof

***

We prove the [[theory/g0_cycles/unit_support/L14036_odd_prime_support_by_pell_indices/_index|bounds on odd prime support]]
by counting each prime at its first index for a given
squarefree part.

Let $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$.
In a positive integer cycle other than $\{1,2\}$, let $n$ be the least
period, $K$ the number of odd states in that period and $w$ the number
of distinct primes dividing their product. Then
$$
 K\le (w+3)2^{w-1},\qquad w\ge17.
$$
The count for $K$ is elementary. The floor of 17 uses two finite descent
checks in L13889. Separately, if the least odd state is at least
$2^{69}$, then $w\ge33$. This applies in particular under the
hypothesis that every positive start through $2^{71}$ reaches one.

## Odd returns and squarefree parts

Write the distinct odd states in cyclic order as $y_0,\ldots,y_{K-1}$.
There is at least one, since even steps strictly decrease. The return
equations, with indices modulo $K$, are
$$
 3y_i+1=2^{a_i}y_{i+1},\qquad a_i\ge1,\qquad \sum_i a_i=n.
$$
Every $y_i>1$ is prime to three by its incoming equation. Thus the
set $S$ of primes dividing $\prod_i y_i$ has $w\ge1$ members, all at
least five. For each row $t=3y_i$ write $t(t+1)=Dv^2$ with $D$
squarefree and $v>0$.
All primes of $Dv$ lie in $\{2,3\}\cup S$. Since $v_3(t)=1$, we have
$3\mid D$, $3\nmid v$ and
$$
 (2t+1)^2-D(2v)^2=1,\qquad 2t+1\equiv7\pmod{12}.
$$

Fix an occurring $D$. Let $\epsilon>1$ be the least norm-one unit
above one in $\mathbb Z[\sqrt D]$. It exists by the displayed solution
and discreteness of the integer constant coefficient $(u+u^{-1})/2$
of such units $u$. Every such $u$ is a power of $\epsilon$, since
division by a power leaves a unit in $[1,\epsilon)$ and the inverse
is the conjugate.

Write $u_h=(\epsilon^h+\epsilon^{-h})/2$. The recurrence
$u_{h+2}=2u_1u_{h+1}-u_h$ gives $u_{2h}$ odd and $u_{2h+1}$ of
the parity of $u_1$. Also $u_{2h}=2u_h^2-1$. If $u_1$ is odd, even
indices give $1\bmod4$. If $u_1$ is even, odd indices are excluded
and multiples of four give $1\bmod4$. Put $\eta=\epsilon$ in the first
case and $\eta=\epsilon^2$ in the second. Write
$\eta^h=X_h+Y_h\sqrt D$ for $h\in\mathbb Z$. Each row for $D$ now
has $X_j=2t+1$, $Y_j=2v$ for a distinct positive odd $j$.

Since $X_1$ is odd, $DY_1^2=X_1^2-1$ is divisible by eight. Expanding
the odd power gives $X_j\equiv X_1\bmod4$. Modulo three we have
$X_j\equiv X_1^j$ and $Y_j\equiv jX_1^{j-1}Y_1$. Hence
$X_1\equiv7\bmod12$, $3\nmid j$ and $\eta\ge7+\sqrt{48}>13$.
In particular
$$
 12y_i=\eta^j(1-\eta^{-j})^2.
$$
Successive values of $y_i$ in increasing order for this $D$ grow by
a factor greater than 169. Retain the smallest actual $y_i$ for each
$D$ and call the set of retained positions $I$. Three is compulsory
in $D$, while two and the primes of $S$ are optional. For any lower
bound $M>0$ on the odd states we obtain
$$
 |I|\le2^{w+1},\qquad
 S_M:=\sum_i\frac M{y_i}
 \le\frac{169}{168}\sum_{i\in I}\frac M{y_i}
 \le\frac{169}{168}2^{w+1}.                                      \tag{1}
$$

## Two new primes at each index above one

For $j>1$ coprime to six, use the cyclotomic polynomials to form
$$
 A_j=\eta^{-\varphi(j)/2}\Phi_j(\eta),\qquad
 B_j=\eta^{-\varphi(j)/2}\Phi_{2j}(\eta).
$$
Both polynomials are reciprocal of even degree $\varphi(j)$, so their
normalized values are integers by $\eta^h+\eta^{-h}=2X_h$.
Pairing conjugate roots and bounding each distance from $\eta$ below
by $\eta-1$ gives
$$
 \min(A_j,B_j)\ge (2X_1-2)^{\varphi(j)/2}>j.
$$
Indeed $\varphi(j)\ge\sqrt j$ by the odd prime power formula, and
$\sqrt{12}>e$ and $\sqrt j>\ln j$.

For $r=(j-1)/2$ put
$$
 F_j=\eta^{-r}\frac{\eta^j-1}{\eta-1},\qquad
 G_j=\eta^{-r}\frac{\eta^j+1}{\eta+1}.
$$
These are the products of $A_d$ and $B_d$, respectively, over
$d\mid j$, $d>1$. Both are odd because their symmetric Laurent sums
have middle term $\pm1$ and all paired terms are even. Directly,
$$
 (X_1-1)F_j^2=X_j-1,\qquad (X_1+1)G_j^2=X_j+1,\qquad
 F_jG_j=Y_j/Y_1.
$$
Thus $F_j,G_j$ are coprime, as are $A_j,B_j$.

For any prime $\ell\mid A_jB_j$ let $r_\ell$ be its first positive
index in $Y_h$. The indices with $\ell\mid Y_h$ form a subgroup of
$\mathbb Z$ by multiplication and conjugation of powers of $\eta$.
Hence $r_\ell\mid j$. For $h\ge1$,
$$
 v_\ell(Y_{r_\ell h})=v_\ell(Y_{r_\ell})+v_\ell(h).
$$
Indeed if $\ell\mid Y_i$ then $\ell\nmid X_i$. In the binomial
expansion of $\eta^{ib}$ the linear term in $Y_i$ preserves its
valuation for $\ell\nmid b$. For $b=\ell$ it adds one. All higher
odd terms have strictly larger valuation in either case since
$\ell$ is odd and each contains at least $Y_i^3$.

For each $b\mid j$, factor $Y_b=Y_1\prod_{d\mid b,\ d>1}A_dB_d$.
With $r=r_\ell$ the preceding formula gives
$$
 v_\ell(Y_b)=\mathbf1_{r\mid b}\,v_\ell(Y_r)
              +\sum_{a\ge1}\mathbf1_{r\ell^a\mid b}.
$$
Contributions at individual divisors are unique by subtracting those
at proper divisors in increasing order. This includes the contribution
of $Y_1$ at divisor one. Thus if $r<j$ then $j=r\ell^a$ for some
$a\ge1$, and $v_\ell(A_jB_j)=1$.

If instead $r_\ell=j>1$ and $\ell\mid D$, then $\ell\nmid Y_1$ by
minimality and $X_1^2\equiv1\bmod\ell$. Since
$Y_i\equiv iX_1^{i-1}Y_1\bmod\ell$, we have $\ell\mid Y_\ell$.
Thus $j\mid\ell$, forcing $j=\ell\ge5$ since $j$ is coprime to six.
In $Y_\ell/Y_1$ the linear term $\ell X_1^{\ell-1}$ has valuation
one. Every intermediate term contains both a binomial coefficient
divisible by $\ell$ and a factor $D$. The last contains
$D^{(\ell-1)/2}$ with $(\ell-1)/2\ge2$. Hence the linear term alone
has the lowest valuation and $v_\ell(A_jB_j)=1$.

Consequently all prime factors of $A_jB_j$ with earlier first index
or dividing $D$, counted with multiplicity, have product dividing $j$.
Each of $A_j,B_j$ exceeds $j$, so each supplies a different prime
outside $D$ of first index $j$. For an occurring row these primes
divide $2v$ and belong to $S$. At fixed $D$ the pairs for different
indices are disjoint.

If $d$ primes of $S$ are absent from $D$, there are therefore at most
$1+\lfloor d/2\rfloor$ rows, allowing one at index one. Summing over
the choices of $D$ and using that half the subsets have odd size gives
$$
 K\le2\sum_{d=0}^w\binom wd(1+\lfloor d/2\rfloor)
   =(w+3)2^{w-1}.                                               \tag{2}
$$

## Logarithmic estimates

Put $\theta=\log_2 3$, $z_i=\log_2(y_i/M)$ and
$c_i=\log_2(1+1/(3y_i))$. The odd returns and $\ln(1+x)<x$ for $x>0$ give
$$
 z_{i+1}=z_i+\theta-a_i+c_i,\qquad
 0<n-K\theta=\sum_i c_i<\frac{S_M}{3M\ln2}.                     \tag{3}
$$
Use the coprime pairs
$$
 (p,q)=(301994,190537),\qquad
 (P,Q)=(217976794617,137528045312).
$$
They correspond to the upper convergents in
[[theory/g0_cycles/L372_area1_shell/_proof|L372, Section 0]] and
[[theory/g0_cycles/L46_records_are_rungs/silent_block|L46, level 23]].
The only numerical facts needed are
$$
 0.693<\ln2<0.694,\qquad
 93\cdot10^{-9}<\delta:=p-q\theta<94\cdot10^{-9},\qquad
 0<P-Q\theta<1/Q.
$$
For a direct rational check, put
$$
 L_u=2\sum_{j=0}^{29}\frac{1}{(2j+1)u^{2j+1}},\qquad
 U_u=L_u+\frac{2}{61u^{59}(u^2-1)}.
$$
The log series and a geometric tail give
$L_u<\ln((u+1)/(u-1))<U_u$ for $u>1$. Substitution gives
$0.693<L_3<U_3<0.694$ and, with $b=15849625007211561814537389$,
$$
 b<10^{25}(1+L_5/U_3)<10^{25}\theta
   <10^{25}(1+U_5/L_3)<b+1,
$$
which suffices by multiplication.

## The floor of 17

Use the two finite checks in
[[theory/g0_cycles/L13889_distinct_odd_product/_proof|L13889, Between the cuts and After the second cut]].
Every $2^{24}\le x<2^{39}$ reaches a value at most $19x/20$.
Each odd $1<x<2^{24}$ reaches a smaller odd value. Even inputs halve,
so induction gives arrival at one for all starts below $2^{39}$.
Thus we can take $M=2^{39}$. This uses the
[[theory/g0_cycles/L13889_distinct_odd_product/evidence/_index|full evidence]]
of L13889. Its product bound alone would not give this minimum.

Suppose $w\le16$. Then (2) gives $K\le622592$, and
$0<c_i<1/(3M\ln2)<2^{-40}$. By (3),
$$
 |qn-pK|=\left|q\sum_i c_i-K\delta\right|
 \le622592\max(q2^{-40},94\cdot10^{-9})<1.
$$
Thus $(n,K)=g(p,q)$ for a positive integer $g$. Now (1) and (3) give
$$
 106000g<3M(\ln2)g\delta<S_M\le(169/168)2^{17}<132000,
$$
so $g=1$.

For $0\le i<q$ put $\Delta_i=\sum_{h<i}c_h-i\delta/q$.
Both terms lie in $[0,\delta]$. The shifted grid
$$
 u_i=\{z_0+ip/q+\delta\}=\{z_i+\delta-\Delta_i\}
$$
uses fractional parts. Since $z_i\ge0$ and $\delta-\Delta_i\ge0$,
we have $u_i\le z_i+2\delta$ even at a wrap. Thus
$M/y_i\le2^{2\delta-u_i}$. In sorted order the grid is
$\lambda+j/q$, $0\le j<q$, for some $0\le\lambda<1/q$.
At most $J=2^{17}<q$ positions are retained in (1), so taking the
$J$ largest bounds gives
$$
 S_M\le\frac{169}{168}2^{2\delta}
       \frac{1-2^{-J/q}}{1-2^{-1/q}}
 <\frac{169}{168}(1.001)(0.382)(275001)<106000.
$$
Indeed $(J/q)\ln2<0.69(0.694)<0.48$ and the degree-five alternating
sum gives $e^{-0.48}>0.618$. Also
$(1-2^{-1/q})^{-1}<1+q/\ln2<275001$.
This contradicts the lower bound.

## The floor of 33 for a large minimum

Assume the odd states are all at least $M=2^{69}$.
If $w\le32$, then by (2)
$0<K\le35\cdot2^{31}=75161927680<Q$. By (3),
$Qn-PK>-K(P-Q\theta)>-1$. This integer cannot vanish by coprimality,
so $n-K\theta>1/Q$. Equations (1) and (3) now give
$$
 88\cdot10^8<3M(\ln2)/Q<S_M\le(169/168)2^{33}<87\cdot10^8,
$$
a contradiction. Under $H(2^{71})$ as in
[[theory/g0_cycles/L46_records_are_rungs/_index|L46]], every positive
integer at most $2^{71}$ reaches one. This implies the minimum
condition separately. No period floor from L46 is needed.

## Comparison

The same support is counted in
[[theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/_index|L13703(a)]],
which gives $w\ge3$ and restricts the case $w=3$.
For $t=3y_i$ the fixed support $\{2,3\}\cup S$ gives $K\le2\cdot3^w$
by [[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|L7856]].
Combined with $K\ge79335$ from
[[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|L13761(b)]]
this gives $w\ge10$. Neither bound is needed above. The proof of (2)
uses the unit and valuation arguments of L7856 and the odd-index
factorization of [[theory/g0_cycles/unit_support/L7884_signed_pell_deflation/_index|L7884]],
counting first appearances on both sides at each normalized index.
The phase comparison follows
[[theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/_proof|L13745(b), steps 1 and 2]]
with one retained position per squarefree part. These are necessary
conditions on the union of prime divisors. Cycles with unrestricted
support remain open.
