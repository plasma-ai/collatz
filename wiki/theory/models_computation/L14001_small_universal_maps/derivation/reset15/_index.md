---
name: theory/models_computation/L14001_small_universal_maps/derivation/reset15
title: Reaching 1 at modulus 15
desc: |
  A common exit for two transfers frees the class of 1 for a reset.
  Every other step strictly increases the input. Thus 1 is the only
  cycle, and reaching it is complete for computably enumerable sets.
tags: []
sources: []
created: 2026-12-16T18:56:00Z
updated: 2026-12-16T18:56:00Z
---

# Reaching 1 at modulus 15

[[theory/models_computation/L14001_small_universal_maps/derivation/_index|..]]

[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/input|input]]: Repeat a unary computation to cancel its unknown marker multiplier.
One fixed sequence of seeds suffices for a many-one reduction and
has a noncomputable density of halting indices for a universal source.

[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/markers|markers]]: Solve the marker equations at 3 and 5. The last cleanup turn
selects the reload or the reset. A final congruence determines
which higher digits route the halt to 1.

[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/rates|rates]]: Choose the transfer rates so that the E and U loops remove equal
amounts of scratch. Align the five possible overruns with the
same two helper rules.

***

**Theorem.** There is one computably specified map $f$ of the positive
integers with one rational affine rule per residue modulo 15 such that

* $f(n)=1$ on $n\equiv1\bmod15$,
* $f(n)>n$ on all fourteen other classes,
* the set of $n$ such that $f^j(n)=1$ for some $j\ge0$ is
  $\Sigma^0_1$-complete under computable many-one reductions.

In particular, on **every** input, divergence to infinity is equivalent to
never hitting 1. Thus the divergence set of this same map is
$\Pi^0_1$-complete. The fixed point 1 is the only cycle. The coefficients
are enormous.

The [[theory/models_computation/L14001_small_universal_maps/derivation/reset15/input|input construction]]
gives a single marker for the entire sequence $A+B3^{CD^j}$. It also gives a
decoder for the stopped computation and a noncomputable density among the
sequence indices. Read its first two sections for the source program, then
return to the scalar construction here.

The key change from
[[theory/models_computation/L14001_small_universal_maps/derivation/inverse_pair|the 15-row map with halt cycles]]
is that both transfers remove the same scratch exponent per turn. At the end
of each, we normalize and apply the *other* transfer rule once. The two
affine images now have a common center and the same data scale. Hence the
two transitions to cleanup use one cell. The spare cell can return the
integer 1.

The [[theory/models_computation/L14001_small_universal_maps/derivation/reset15/rates|rate choices]]
and [[theory/models_computation/L14001_small_universal_maps/derivation/reset15/markers|marker congruences]]
supply the arithmetic. In the rates page $s,U,C,z$ stand for
$b_*,T',C_*,z_E+D/\ell$ here. Its auxiliary $t$ selects $T'$. Here and in
the marker calculation $t=e+\ell$. The marker calculation writes $z$ for
$z_E$.

## 1. The source and the addresses

Use the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/input|unary counter program]].
A boundary encodes register $n$ by $(2n-1,2)$. An A request adds $(-1,2)$
and B adds $(1,-1)$. If the requested move would make a component negative,
perform the other move. Each request has separate successors for success and
failure. Both counters are positive before a successful request. At failure just the
requested counter is zero. Halt occurs at a boundary.

Number the instructions by distinct positive integers $i_0$. Choose
$v_*\equiv2\bmod3$ exceeding all $6i_0+5$ by at least ten. Choose
$S\equiv1\bmod3$ a multiple of $20,p-1,q-1,b_*-1$ and all primes up to $v_*$
except 3, where
$$
 p=23,\quad q=113,\quad b_*=152093.
$$
Set $M_0=1+v_*S,\ \delta=3S$. Use entry address $S$. For a request use
target $j=(6i_0+1)S$ on A or $(6i_0+2)S$ on B. Place its successors after
actual A and actual B at $j,j+\delta$ respectively. Unused failure
destinations may be filled arbitrarily. Different incoming addresses can
carry the same instruction. **Use target $j=1$ at halt**, with no successor
required.

For every used address $i$ the length $d=M_0+i$ is prime to 3 and the
lengths are pairwise coprime. A common prime divisor would have to divide
the difference of the address indices and be prime to $S$, leaving only 3.
Thus we can take an arbitrarily large clock $C_*$ with $C_*\equiv j\bmod d$
for each address and its target. All targets satisfy $1\le j\le d-3$. Every
ordinary target is zero modulo four, whereas the halt target is one modulo
four.

## 2. Two exponents

Use the integer parameters and padding of
[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/rates|the rate calculation]].
Write
$$
 h=225,\quad \gamma=3b_*+1,\quad R=\gamma^{C_*}b_*^{M_0-1},
 \quad N=RQ^2/P,\quad M=RP b_*^\delta/Q,\quad m=7pq.
$$
The two rates are $W/\alpha=N$, $W/\beta=M$. Further
$$
 \rho=\alpha h/b_*,\qquad \eta=h^2\gamma/b_*^2,\qquad
 e=\alpha\ell=\beta r,\qquad F=\eta\alpha L.
$$
Write
$$
 A=b_*T',\quad A'=6T',\quad b_H=3b_*T',\quad
 b_D=h^2TZ\gamma^{C_*},\quad s_0=4pq .
$$
The working exponent encodes counters $a_1,a_2$ by
$$
 X=TZV,\qquad V=P^{a_1}Q^{a_2}h^u b_*^{v}\gamma^w.
$$
We use a scratch exponent $Y$. The following table gives the loop changes,
with one subtraction loop in each of H,J,D and one transfer loop in each of
C,E,U.

| Control | H | J | D | C | E | U |
|---|---:|---:|---:|---:|---:|---:|
| $\Delta X$ | $-b_H$ | $-mB$ | $-b_D$ | $L$ | $\ell$ | $r$ |
| $\Delta Y$ | $\rho b_H$ | $WmB$ | $\alpha b_D/h$ | $-F$ | $-e$ | $-e$ |

The intended actions are as follows. A subtraction runs until $X$ first
becomes nonpositive. A deficit is the absolute value of that final $X$. A
transfer rebuilds a positive working exponent and stops at $Y=0$. Below, the
name $X$ in a formula for the restored value means the original, unshifted
working exponent.

* H has a direct entry $(X,0)$ and a shifted entry $(X-A',\rho A')$. Start
  shifted with $u=1,v=d-1,w=C_*$. At a direct entry, if $u>0$ and $v>0$ the
  subtraction is exact, and if $u=0$ it has deficit $A$. At a shifted entry,
  if $v>0$ and $u>0$ it has deficit $A'$, and if $v=0$ it is exact. Indeed
  $X/T'$ vanishes modulo $3b_*$ when both factors are present. On depletion
  it is $2b_*$ or $6$ respectively by the H calculation in the rate
  calculation.
* On an H overrun, E restores $hX/b_*$ and returns to shifted H. An exact H
  exit uses C to restore $\rho LX/F=b_*X/(h\gamma)$. With clock remaining it
  returns to direct H. At exhaustion it goes to J. Thus one block fills $u$
  to $d$ and then consumes $d$ ticks, moving one factor at a time. The last
  block ends with $u=d-j\ge3,\ v=j,\ w=0$.
* J starts at $(X-s_0T,Ws_0T)$. Its deficit is $B((T/B)(s_0-ZV)\bmod m)$.
  The requests give the following table.

| Request | Deficit | Transfer | Actual move |
|---|---:|---|---|
| A succeeds, or halt | 0 | E | A |
| A fails | $d_2=7910B$ | U | B |
| B succeeds | $d_1=5198B$ | U | B |
| B fails | $D=7291B$ | E | A |

Indeed $T/B\equiv1\bmod m$ and $ZV\equiv2\cdot4^j\bmod7$. On a success or
halt the dividend vanishes modulo $pq$. On failure it vanishes at the other
counter prime, and reduces to $hZ$ at the requested prime by the cross
congruences on $P,Q$ and the periods dividing $S$. This gives the displayed
depths by the choices of $Z$.

* E on an A action restores $NX$, and U on a B action restores $MX$. This
  implements the counter change, supplies the new clock, and makes the
  exponent of $b_*$ equal to $M_0-1+j+\delta[\text{actual B}]$.
* D starts with zero scratch and uses E to restore $X/h$. Repeat down to
  exactly one $h$. Each D subtraction is exact. Its turn count is the
  product of the new counter powers, the new power of $b_*$, and $h^{u-2}$
  with $u$ the number of factors before this pass. Thus modulo 5 it is zero
  before the final pass and then 1 on ordinary requests, 3 at halt. On the
  final pass the marker sends ordinary requests to shifted H and sends halt
  to a special projection.

The arithmetic conditions on $Z$ include $L\mid TZ$, $\ell\mid TZ$,
$r\mid TZR$, and the fixed residue at 4 in
[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/markers|the marker calculation]].
In particular the U value is divisible by $r$ since $Q$ is present whenever
B is performed. We choose the 5-order of $Z$ large enough to make all terms
proportional to the working data in the turn counts vanish modulo $5^{t+1}$,
except the D counts in which $Z$ cancels. The J count has data term
$TZV/(mB)$, which is constant modulo four since $P,Q,h,b_*\equiv1\bmod4$ and
the clock has expired. Its common contribution is absorbed by the C to J
multiplier. This is possible because all divisors in those other counts are
fixed independently of $Z$. We can increase $Z$ in these classes so the
entry shifts and the fixed transfer corrections below leave positive
starting exponents wherever required. In particular $\alpha(a-k-L)$ may be
negative, but $WX+\alpha(a-k-L)>0$ at J exact.

## 3. A scalar table

For the moment use an untranslated coordinate $y$. We will translate in
Section 6. Write
$$
 z_E=(a-k)/\ell,\quad v_0=(b-k+d_1)/r,\quad
 B_0=b-a=r-\ell,\quad t=e+\ell.
$$
Both $z_E,v_0$ are positive odd integers. The biases from the rates
calculation satisfy
$$
 \begin{aligned}
 h_H&=\alpha(a-k)+(\alpha+1)d_2-(\rho+1)A',\\
 h_J&=\alpha(a-k)+(\alpha-W)D=\beta(b-k)+(\beta-W)d_1,\\
 h_D&=\alpha(a-k)+(\beta+1)r-k.
 \end{aligned}
$$
We have $d_1+g<k<e<F$ and $d_2<m_H<k$, where
$$
 g=(W+1)(d_2-d_1)/(\beta+1),\qquad
 m_H=d_2+(\rho+1)(A-A')/(\alpha+1).
$$
Here $g/r$ is even. We can also require $k>r,\ g>d_2-d_1$ by increasing the
clock, since $k>e/5$, $\beta$ grows without bound and $W/\beta=M$ grows
without bound.

Represent a state in control $s$ by $o_s+K_s3^X5^Y\mu$, with
$$
 (K_H,K_J,K_D,K_C,K_E,K_U,K_O)
 =(5^{h_H},5^{h_J},5^{h_D},3^x,3^a,3^b,3^b5^{-t}).
$$
The positive bias $x$ is chosen modulo four in the marker calculation.
$o_O=O$ is a common center used for two exits. The marker $\mu$ is a
rational unit at 3 and 5. The representation only needs to be an integer at
the actual scalar visits.

Use a normalizing factor
$$
 \mathcal D=15/I,\qquad I>30,\qquad I\equiv1\bmod15^{w_0},
$$
where $w_0>10(1+A+A'+g+k+t+m_H+d_2+D+r)$ suffices. This makes normalization
strictly increasing in the real coordinate and preserves the local marker
calculations with 15. Choose a common integer $n_*$ sufficiently large as
specified below.

| mod 3 \ mod 5 | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| 0 | $y/\mathcal D$ | U loop | O to D | O to shifted H | E loop |
| $+1$ | E helper | C to direct H | C loop | H to C | C to J |
| $-1$ | U helper | D loop | J loop | H loop | reset |

The reset is specified after translation. The helper rules are
$3^kP_i(y+B_i)$ for $i=E,U$. Every other rule except normalization is
$$
 \mathcal D^{n_*}\left(o_j+\frac{K_j}{K_s}
     3^{u_1}5^{v_1}M_{sj}(y-o_s)\right). \tag{1}
$$
On a loop, $j=s$, $M_{ss}=M_s$, and $(u_1,v_1)$ is its change in Section 2.
On O to shifted H take $(-A',\rho A')$, on C to J take $(-s_0T,Ws_0T)$ and
on all other connectors take $(0,0)$. Every $M_{sj}$ and $P_i$ is a positive
integer prime to 15. For a loop write $G_s$ for (1) without the prefactor.
The slopes before the prefactor on C,E,U are
$$
 S_C=3^L M_C/5^F,\qquad S_E=3^\ell M_E/5^e,\qquad
 S_U=3^r M_U/5^e .
$$

Choose $n_*$ larger than $k,A,A',D,d_1,d_2$ and large enough that the powers
of 3 and 5 in the slopes in (1) are both positive, even including $K_O$.
This uses only the exponents. All multipliers in (1) may be taken
arbitrarily large and divisible by $I^{n_*}$ within their prescribed residue
classes. Thus the slopes can be integers greater than 1. A common scale on
the offsets will handle the constant terms.

## 4. Choosing the affine centers

The key equality is
$$
 O=G_U(\mathcal D^{-\ell}o_E)=G_E(\mathcal D^{-\ell}o_U).
$$
Set $R_0=o_E/o_U$. Solving for the ratio gives
$$
 R_0=\frac{1-S_U-S_E\mathcal D^{-\ell}}{1-S_E-S_U\mathcal D^{-\ell}}
 =\frac{5^t-3^{B_0}M_U15^\ell-M_E I^\ell}
        {5^t-M_E15^\ell-3^{B_0}M_U I^\ell}. \tag{2}
$$
The last denominator is a unit at 3 and 5. Introduce
$$
 l=\frac{\mathcal D^{d_2-d_1}-1}{\mathcal D^g-1},\qquad
 f_0=\mathcal D^{d_1-d_2}(l-1),\qquad
 a'=A'-d_2>0 .
$$
We want the ratios $y_0=o_H/o_J$ and $\nu=P_E/P_U$ to satisfy
$$
 R_0=(\mathcal D^{a'}y_0+f_0)/l,\qquad
 \nu=\frac{(\mathcal D^{m_H-D}-1)R_0 l}{\mathcal D^{A-D}y_0-1}. \tag{3}
$$
Here $l\equiv1$ and $f_0\equiv-1$ at 3 and 5, since $g>d_2-d_1$. In
particular, if $y_0$ is locally integral, then $R_0,\nu$ are both $-1$ at
these primes.

The following choice order enforces all the equalities as rational identities.

1. Temporarily set $y_0=1$ locally at 3 and $y_0=-1$ locally at 5. Compute
  $R_0$ through precision $3^{a'+1},5^{a'+t+2}$, and $\nu$ modulo $5^{t+1}$
  by (3).
2. Prescribe $M_U\equiv1\bmod5$, $M_U\equiv-1\bmod3$. Solving (2) for
  $M_E/M_U$ modulo $5^{t+1}$ uses only the first digit of $M_U$, because its
  remaining occurrence is multiplied by $5^t$. With this ratio and $\nu$ use
  [[theory/models_computation/L14001_small_universal_maps/derivation/reset15/markers|the equations for the unit group]]
  to obtain $M_U$ modulo $5^{t+1}$. In detail, the unit group splits into a
  part of order four and a principal-unit part generated by 81. The latter
  statement follows from $v_5(81^{5^j}-1)=j+1$ by the binomial theorem. The
  two path agreements and the required ratio give a linear system in the
  principal-unit logarithms. The coefficient after elimination is
  $-161/1356$, a 5-unit. Thus the prescribed digits exist without knowing
  any absolute offset.
3. Choose an actual $M_U$. Solve (2) for $M_E$ at both precisions of step 1.
  Its coefficient is a unit since $I^\ell-R_0 15^\ell$ is a unit. This gives
  $M_E=-1\bmod3$ and retains the required digits at 5. We can take $M_U$ and
  then $M_E$ so large in their progressions that $1<M_E/(3^{B_0}M_U)<2$.
  These and all other choices of multipliers in (1) include the factor
  $I^{n_*}$ by CRT. For sufficiently large values the actual $R_0$ of (2) is
  between $1/3$ and $3$, since $15^\ell/I^\ell<1/2$.
4. Define the actual $y_0=(R_0l-f_0)/\mathcal D^{a'}$, then $\nu$ by (3). We
  retain the required $y_0$ residues and $\nu$ digits. Moreover $0<l<1$,
  $-1<f_0<0$ and $0<\mathcal D^{A-D}y_0<1$ since $A-D-a'$ is large. Thus
  $\nu>0$. Realize it as a ratio of positive integers $P_E/P_U$ prime to 15.
  By a common multiple we may impose
  $P_U\equiv1\bmod3,\ P_U\equiv3^{1-k}\bmod5$. Now the C multiplier is fixed
  at working precision by the E path agreement in the marker calculation.

Choose $o_J$ with residues $-1,2$ at 3 and 5, and define
$$
 \begin{aligned}
 o_H&=y_0 o_J,\qquad o_U=3^kP_U l o_J,\qquad o_E=R_0 o_U,\\
 B_E&=\mathcal D^D(o_E/(3^kP_E)-o_J),\qquad
 B_U=\mathcal D^{d_1}(l-1)o_J,\\
 o_C&=\frac{\mathcal D^{-k}o_E-S_Co_J}{1-S_C},\qquad
 o_D=o_U+\frac{\mathcal D^{r-k}o_E-o_U}{S_U}.
 \end{aligned}
$$
Use $S_C>1$. The required residues are

| | H | J | D | C | E | U |
|---|---:|---:|---:|---:|---:|---:|
| modulo 3 | $-1$ | $-1$ | $-1$ | $+1$ | 0 | 0 |
| modulo 5 | 3 | 2 | 1 | 2 | 4 | 1 |

Indeed $o_E/\mathcal D^k,o_U/\mathcal D^k$ have residues $+1,-1$ at 3. The
assertions for C and D at 5 use $F>k$ and $r+e>k$. At 3 the leading term for
D is $5^{r+e}/M_U=-1$. All six offsets and the helper constants are integral
at these primes. Also $v_3(O-o_U)=k+B_0$, $v_5(O)=-t$. The latter equality
follows from $v_5(\mathcal D^{-\ell}o_E-o_U)=-\ell$.

Scale these offsets, $O$ and the helper constants simultaneously by a
positive integer congruent to 1 modulo $3\cdot5^{t+1}$, clearing all
denominators away from 3 and 5 and including a further factor $I^{n_*}$
after clearing them. This preserves every identity and makes each integral
offset a multiple of $I^{n_*}$. The term involving $O$ in the intercepts of
(1) is integral at 5 because $1/K_O$ contributes $5^t$. All intercepts
except normalization are now integral. The helper slopes exceed one. All
remaining multiplier prescriptions are only residue conditions and allow
arbitrarily large representatives. The choice of $n_*$ may use the worst
case over $1\le x\le4$.

## 5. Checking a full instruction

An ordinary step (1) takes $n_*$ normalizations, unless one of the following
calculations specifies a different number. For any integer output $y$ we can
take $j$ successive normalizations exactly when $y/\mathcal D^j$ is integral
at 3 and 5. Indeed the only possible new denominators are 3 and 5 and each
normalization reduces both valuations by one. An endpoint outside $(0,0)$
certifies that this count is exact. Thus we can check the proposed endpoints
directly.

While a subtraction has positive working exponent or a transfer has positive
scratch, both physical exponents are positive, so the offset gives the loop
cell. At exact H exhaustion, the marker signs give $(+1,3)$ and the H to C
rule starts C with physical 3-exponent $x$ and scratch $\rho X$. At C
exhaustion the marker gives $(+1,1)$ or $(+1,4)$ according to whether the
clock continues or ends. Take the H to C and C to direct H multipliers
congruent to 1 at working precision, including at 3. The C to J multiplier
is free to set the J entry marker.

### Shared exact exits

The two offset identities are
$$
 \mathcal D^k G_C(o_J)=o_E,\qquad
 \mathcal D^{k-r}G_U(o_D)=o_E .
$$
J exact reaches $(+1,2)$, the C loop. Taking $n_*-k$ normalizations after
this loop gives E with physical 3-exponent $k+L$ and scratch
$$
 h_J+Y+k-F=Y+\alpha(a-k-L),\qquad Y=WX.
$$
D exact reaches $(0,1)$, the U loop. Taking $n_*-k+r$ normalizations after
this loop gives E with physical 3-exponent $k$ and scratch
$$
 h_D+Y+k-r-e=Y+\alpha(a-k),\qquad Y=\alpha X/h.
$$
The two marker factors are $M_C I^{-k}$ and $M_U I^{r-k}$, respectively. In
each case the E transfer stops at physical 3-exponent $a+Y/\alpha$.

### Overruns

For a deficit $c_0>0$, take $n_*-c_0$ normalizations after the subtraction.
Including the ordinary loop multiplier in $\mu$, this gives
$$
 \mathcal D^{c_0}o_s+5^{h_s+Y+c_0} I^{-c_0}\mu,
$$
where $Y$ is the scratch at the end of the subtraction. This is in column
zero, in the row of the indicated helper. The identities
$$
 3^kP_i(\mathcal D^{c_0}o_s+B_i)=\mathcal D^{j_0}o_{\rm target}
$$
follow by substitution from (3) and the definitions of $l,f_0$. The complete
list is

| Deficit | Helper $i$ | Normalizations $j_0$ | Target |
|---|---|---:|---|
| J at $d_1$ | U | $d_1$ | U |
| J at $d_2$ | U | $d_1+g$ | U |
| H at $A'$ | U | $d_2$ | E |
| J at $D$ | E | $D$ | E |
| H at $A$ | E | $m_H$ | E |

After these normalizations the data term is
$$
 3^{k-j_0}5^{h_s+Y+c_0-j_0}P_i I^{j_0-c_0}\mu.
$$
Every $k-j_0$ is positive. Put $b_i=a$ or $b$ according to the target E or
U, and $\sigma=\alpha$ or $\beta$ respectively. For each line the new
scratch is
$$
 \sigma(X_{\rm out}+b_i-k+j_0).
$$
For J use $Y=W(X+c_0)$, $X_{\rm out}=WX/\sigma$ and
$(W+1)(d_2-d_1)=(\beta+1)g$. For H use $Y=\rho(X+c_0)$, $X_{\rm out}=hX/b_*$
and $(\rho+1)(A-A')=(\alpha+1)(m_H-d_2)$. The physical exponent at the end
is therefore $b_i+X_{\rm out}$. All turn counts are integral by the stride
and bias conditions of the rate calculation. The same applies to both shared
exact exits and to C.

### The common exit

At the end of E or U let $X$ now denote the restored value. Take $\ell$
extra normalizations and apply the opposite loop. For E ending with marker
$\mu_E$ or U ending with marker $\mu_U$, the two resulting values after
removing the prefactor are
$$
 O+3^{b+X}5^{-t}\zeta,\quad
 \zeta=I^\ell M_U\mu_E\ \text{or}\ I^\ell M_E\mu_U . \tag{4}
$$
Here $a+r-\ell=b$. We verify the normalizations even though (4) is written
with a denominator. For $d'=2,3,0$ prescribe, modulo $5^{t+1}$,
$$
 \zeta_{d'}=3^{-b}5^t(d'-O).
$$
These are units. Since $X\equiv0\bmod4\cdot5^t$, (4) is integral at 5 with
digit $d'$ for $\zeta=\zeta_{d'}$. Writing $y_O$ for (4), the input of the
opposite loop $i$ is therefore $o_i+S_i^{-1}(y_O-o_i)$. It has the same
column as $o_i$ since $v_5(1/S_i)=e>0$. Its 3-order is $k-\ell>0$. This
certifies the extra $\ell$ normalizations and the correct opposite loop.
After that loop (4) has 3-order $k$, with leading digit $-1$ after division
by $\mathcal D^k$.

The [[theory/models_computation/L14001_small_universal_maps/derivation/reset15/markers|marker proof]]
supplies every sign and all the digits just used. In that calculation each
extra power of $I$ is 1 at working precision. In particular (2) reduces to
the displayed local ratio there. On ordinary J paths the four transfers give
$\zeta_2$. D preserves this marker until the final cleanup pass, when its
loop count gives $\zeta_3$ on ordinary requests and $\zeta_0$ on halt. In
fact the D multiplier is $1$ modulo $5^t$ and its first varying digit adds 1
to column 2 on a count of 1, hence 3 on a count of 3. H reloads also give
$\zeta_3$. The two connectors from O now have exactly the data scale in (1),
and supply the prescribed entry markers of D and shifted H. All required
residue classes on independent multipliers can be imposed simultaneously by
CRT.

Thus every ordinary path goes to the indicated next control. Only the halt
projection gives column zero in (4). There $k$ additional normalizations
will lead to reset provided
$$
 O+3^{b+X}5^{-t}\zeta\equiv4\cdot15^k\bmod5^{k+1}. \tag{5}
$$
Indeed $I^k\equiv1\bmod5$ and the row after those normalizations is $-1$. We
still have to arrange the digits above working precision for this one test.

## 6. The positive-integer map and the reduction

Write $g_c$ for the fourteen nonreset rules in the untranslated coordinate,
indexed by $c\bmod15$. All have slope greater than one, including
$g_0(y)=Iy/15$. Take a sufficiently large positive $K\equiv13\bmod15$ that
$g_c(y)>y$ for every $y>K$ and every such rule. Set
$$
 f(n)=
 \begin{cases}
 1 & n\equiv1\bmod15,\\
 g_{(n+K)\bmod15}(n+K)-K & \text{otherwise}.
 \end{cases}
$$
The untranslated reset cell $(-1,4)$ is residue 14. Thus the translated rule
resets exactly on residue 1. This defines a total positive-integer map. For
$n=15q+r$ each rule can equivalently be written $A_r q+B_r$ with integer
coefficients. On the translated normalization class this follows from
$15\mid n+K$. Every choice in the construction is effective, for example by
finite search for the stated congruences and inequalities.

For initial register $n_0$ choose the translated input
$$
 n=o_H+5^{h_H+\rho A'}3^{X-A'}\mu-K,\qquad
 X=TZP^{2n_0-1}Q^2 h\, b_*^{M_0+S-1}\gamma^{C_*}.
$$
Take a positive integral marker $\mu$ with sign $+1$ at 3 and shifted marker
$m_s$ modulo $5^{t+1}$, large enough to give $n>1$. Every such lift executes
the identical ordinary simulation. On a nonhalting computation it never
resets and hence tends to infinity.

## 7. Fixing the last digits

If the computation halts, the path through (4) is identical up to the first
zero column for every lift of the initial marker modulo $5^{t+k+1}$. The
marker changes only by multiplication by fixed units. Hence those $5^k$
lifts give every multiple of 5 modulo $5^{k+1}$ in (4), and one gives (5).
Guessing this lift would give a finite disjunction of reachability tests.

The [[theory/models_computation/L14001_small_universal_maps/derivation/reset15/input|repetition argument]]
fixes one lift in advance. It repeats a simulated computation a number of
times stored in the input. If it halts, the product of the unknown marker
contributions is 1 at the required precision. The initial and final
contributions can be computed without running the body. This gives a single
computable input per instance. A nonhalting run never reaches the reset
class.

The least affine modulus is 15. For any affine modulus $d$, the class of 1
modulo $d$ has infinitely many points in the reset class, so its formula is
constant 1. It cannot meet any other class modulo 15 since a nonempty
intersection is infinite and every other rule has slope greater than 1. Thus
$15\mid d$. Replacing the reset by the identity gives the same least modulus
by uniqueness of the slope 1. It also preserves the divergent seeds, since a
trajectory entering that class is then stationary.

The [[theory/models_computation/L14001_small_universal_maps/evidence/_index|arithmetic checks]]
use shortened powers. The proof of the simultaneous parameter choices is
independent of these examples.
