---
name: theory/models_computation/L14001_small_universal_maps/derivation/inverse_pair
title: A pair of inverse rules at modulus 15
desc: |
  Two ordinary transfers undo each other at a halt. Every point
  of one arithmetic progression lies on a different cycle of the
  same length. The first visit recovers the answer.
tags: []
sources: []
created: 2026-12-16T18:23:56Z
updated: 2026-12-16T18:23:56Z
---

# A pair of inverse rules at modulus 15

***

**Fifteen residues suffice for undecidable divergence.** The map divides
multiples of 15 by 15. Each other rule has integer coefficients and positive
slope and sends each input to a strictly larger multiple of 15. Only the
initial integer varies.

The ordinary simulation uses all fifteen residues. To signal a halt, make
two ordinary transitions exact inverses after the prescribed divisions.
Usually a transfer between them has work to do. At stop an exceptional
remainder makes that transfer empty. The orbit then alternates between
residues 13 and 1 with a fixed number of divisions after each. Section 8
gives a single halt progression and its output decoder. Section 9
chooses the constants so that reaching the integer 1 is decidable.

Two choices make this work. The low digits of a multiplier at 5 route the
ordinary instructions. Higher digits send the stopping input to the inverse
pair. For both inverse rules to stay positive we choose two exponents in
prescribed progressions using the irrationality of $\log 3/\log 5$. The
coefficients can be very large. Each choice below is effective by finite
arithmetic or a search with proved termination.

## 1. The fixed program

Start with the
[[theory/models_computation/L14001_small_universal_maps/_proof|clocked register interpreter]]
and the two actions of Section 1 of the
[[theory/models_computation/L14001_small_universal_maps/derivation/six_cycle|six-cycle construction]].
Change the block size from 540 to $L_0=243100$. Omit the terminal BB and
stop at the guard boundary. Here are the details needed for the new
addressing scheme.

A request for A adds $(-1,2)$ to a pair of counters. A request for B adds
$(1,-1)$. If the requested move is impossible, do the other one. Success and
failure have separately assigned successor labels. With $L_0=243100$ a
boundary represents register $N_0$ by $(L_0N_0+10,2)$. Every successful request
starts with both counters positive. At failure the other counter is 11
modulo $L_0$. Stop at the boundary for the halt label, with both counters
positive.

Each guard includes a factor of 103, invisible to the register tests and
output. For positive multiples $d_0,k_0$ of $L_0$, take the word
$$
 A^{d_0+9}(BA)^{k_0-11}A,
$$
then repeat $A^{d_0-1}(BA)^{k_0}A$ until its first A fails. From
$(d_0G_0+10,2)$ the failure is at $(0,(2d_0+k_0)G_0+11)$. It performs B.
Repeat BB until the first B fails, performing A and leaving
$((2d_0+k_0)G_0+10,2)$. Each BA pair preserves the positive first counter
and adds one to the second. Only the leading A of a repeated block can fail.
The second counter is even immediately after that failure, so the second B
in every pair succeeds. The other counter at the failing B is
$(2d_0+k_0)G_0+11$. Take $d_0=k_0=L_0$ and count full groups modulo the
guard prime. Then use $d_0=3L_0s,\ k_0=L_0t'-2d_0$ for a guard branch
multiplying by $t'/s$ including the factor 103. Here $s\le17,\ t'\ge103$, so
this is a finite program with the required behavior and c.e.-complete
halting.

Number the expanded requests starting at 1. For request $s$ put $j=(6s+1)S$
for A and $j=(6s+2)S$ for B. Its successors after actual A and B have
addresses $j,j+\delta$ respectively, where $\delta=3S$. A name may occur at
several addresses. Use entry address $S$. Assign target $3S$ to stop.

Choose $v_*$ congruent to 2 modulo 3 and larger than all address and target
indices by at least ten, indexing in units of $S$. Take $S\equiv1\bmod3$
divisible by 1215500 and every prime up to $v_*$ except 3. We may enlarge it
before fixing the clock. Put $M=1+v_*S$. Every occupied address $i$ has
$i/S$ nonzero modulo 3. Thus $3\nmid M+i$. A prime common to two moduli
$M+i$ would divide the difference of the indices and be coprime to $S$,
which is impossible. Choose $C_*\equiv1\bmod3$ arbitrarily large by the
Chinese remainder theorem with
$$
 C_*\equiv j\pmod{M+i}
$$
at every occupied address. Each target is positive and smaller than $M$.

## 2. Rates and arithmetic

Write
$$
 p=7151,\quad q=243101,\quad h=225,\quad \gamma=100,\quad
 R=\gamma^{C_*}11^{M-1},\quad m=7pq,\quad s_0=5215245753.
$$
The numbers $p,q$ are primes by trial division up to 84 and 493
respectively. Both $p-1,q-1$ divide $L_0$. Choose coprime positive counter
factors $P,Q$ with
$$
 P\equiv p,\quad Q\equiv q\pmod{p^2q^2},\qquad
 P\equiv4,\quad Q\equiv1\pmod9,
$$
both 1 modulo $8\cdot125\cdot7\cdot11\cdot5023$. Choose $P$ first, then
impose $Q\equiv1\bmod(P/p)$ as well. These moduli are coprime. With
$\ell=Q^3$ set
$$
 e=2P^2 11^\delta,\quad G=e+\ell,\quad
 \alpha=e/\ell,\quad \beta=2,\quad W=2RP11^\delta/Q,\quad
 \rho=h\alpha/11,\quad \eta=h^2\gamma/121.
$$
Use
$$
 \begin{aligned}
 B&=19\ell P^2 11^\delta,\quad T=J_0 B,\quad J_0=Gt,\qquad J_0\equiv5323009\bmod m,\\
 (D,d_1,d_2,c)&=B(21453,1034637856,3476830502,5215245753),\\
 b_H&=33T,\quad A=11T,\quad A'=6T,\quad
 n=(A-c)/e,\quad L=Gn,\quad F=\eta\alpha L,\\
 r&=(W+1)(d_2-d_1)/6,\quad
 k=F-\alpha L+(W-\alpha)D,\quad
 m_H=d_2+(\rho+1)(A-A')/(\alpha+1).
 \end{aligned}
$$

### Choosing the strides

Take $S$ large enough that $\alpha>10^6$. Write $X_0=2RP11^\delta+Q$. Since
$M-1\equiv2$ and $\delta\equiv0$ modulo 6, $R\equiv4$ and $X_0\equiv6$
modulo 9. Thus
$$
 r=(X_0/3)Q^2\cdot1221096323\cdot19P^2 11^\delta
$$
is an odd integer prime to 3 and 5. Choose $t$ by
$$
 t\equiv7\bmod8,\quad t\equiv0\bmod3,\quad
 t\equiv2\bmod5,\quad t\equiv1\bmod11,\quad
 Gt\equiv5323009\bmod m .
$$
Indeed $G$ reduces to $3,\ell,e$ at $7,p,q$ respectively, all nonzero.
Substitution gives
$$
 n=19\ell(11Gt-3pq)/2,\qquad
 m_H=d_2+5Bt(he/11+\ell).
$$
Here $G\equiv3\bmod8$, $11Gt\equiv7\bmod8$ and $3pq\equiv1\bmod8$. Hence
$n,J_0\equiv1\bmod4$ and $L,T,B\equiv3\bmod4$. Also $3\mid G$ and $3\mid t$,
so $v_3(n)=1$. The difference $11Gt-3pq$ reduces to $3,6,711,208859,-3$ at
$5,7,p,q,11$ respectively.

Thus $5\nmid n$. The quantities $F,k$ are integers. In particular $\ell\mid L,D$, $Q\mid D$
and $121\mid e$. Modulo four $F,W$ vanish, $\alpha\equiv2$, and $D+L$ is
even, so $4\mid k$. Here and below rational congruences use inverses of unit
denominators.

Increase the clock along its progression until some allowed $t$ gives
$$
 \frac{105}{100}\frac{WD}{\alpha}<L<
 \frac{106}{100}\frac{WD}{\alpha},\qquad n\ell>c.
$$
This is possible since the allowed values of $L$ form a fixed arithmetic
progression and $W$ grows without bound. Take the clock large enough also
for
$$
 D<d_1<d_2<c<A'<A<m_H<k,\quad
 d_1+2r<k<3r,\quad k<F.
$$
Indeed $41838<\eta<41839$, so $43900<k/(WD)<44400$ eventually and
$\alpha L>WD$. Also $r/(WD)$ tends to $2442192646/(6\cdot21453)$, between
18900 and 19000. Finally $A=c+L\alpha/(\alpha+1)$ and
$(m_H-d_2)/T=5(\rho+1)/(\alpha+1)$ lies between 102 and 103.

### Exponent biases and padding

Take large positive $z,v_0$ with
$$
 P^2 11^\delta(z+D/\ell)-rv_0=W(D-d_1)/2,\qquad z\equiv3\bmod4.
$$
Take $v_0\equiv0\bmod5$. Dividing by $P^2 11^\delta$ leaves integral
coefficients and right side since $PQ\mid D-d_1$. The coefficient of $v_0$ is
odd and prime to 5. Thus an appropriate class of $v_0$ modulo 20 gives the
desired $z$, and both can grow along this progression. Set
$$
 \begin{aligned}
 a&=k+\ell z,\quad b=k-d_1+rv_0,\\
 h_H&=\alpha(a-k)+(\alpha+1)d_2-(\rho+1)A',\\
 h_J&=\alpha(a-k)+(\alpha-W)D=2(b-k)+(2-W)d_1,\\
 h_D&=\alpha(a-k)+3r-k .
 \end{aligned}
$$
Choose the biases large enough that $a>k+L$, $b>k$ and $h_H,h_J,h_D>0$. Here
$k,F,h_H,h_J$ are even and $h_D,m_H$ are odd. Another positive bias $x$ is
free.

Choose a positive padding factor $Z$ satisfying
$$
 Z\equiv-1\bmod4,\quad Z\equiv2\bmod3,\quad Z\equiv1\bmod7,\quad
 Zh\equiv6\bmod11,\quad Zh\equiv15\bmod pq .
$$
Require $5^{k+5}\mid Z$, $L\mid TZ$ and $4r\mid TZ\gamma$. For the middle
condition cancel $G$ and supply $n/\gcd(n,Bt)$ in $Z$. At 3 the factor $t$
suffices and at $q$ the factor $\ell$ is already in $B$. The remaining
factors are coprime to $2,3,5,7,11,p,q$ by the residues above.

For $r$ use $1221096323=5023q$. Its formula gives orders $2,3,\delta$ for
$r$ at $p,q,11$ respectively, supplied by $B$. Indeed $X_0$ is a unit at all
three primes. At 7 it is 1 plus a power of 2 and hence nonzero. Thus the
remaining factors of $r$ are compatible with the prescribed residues of $Z$.
The factor 4 comes from $\gamma$. Increase $Z$ within these conditions as
needed. Its power of 5 kills the data terms in the turn counts modulo
$5^{k+1}$ except in the D loop, where the stride itself contains $Z$.

### The arithmetic being simulated

Write $V=P^{a_1}Q^{a_2}h^u11^v\gamma^w$, and let the working exponent be
$X=TZV$. A lookup at address $i$ starts with $u=1,\ v=M+i-1,\ w=C_*$. Put
$d=M+i$.

* H subtracts $b_H$ per turn and adds $\rho b_H$ to scratch. A direct entry
  starts at $(X,0)$ and a shifted entry at $(X-A',\rho A')$. Thus a deficit
  $c_0$ gives scratch $\rho(X+c_0)$. When $u,v>0$ the direct entry is exact
  and the shifted one overruns by $A'$. At $u=0$ the direct deficit is $A$
  since $ZV\equiv22\bmod33$. At $v=0$ the shifted entry is exact since
  $ZV\equiv6\bmod33$. This uses $d$ odd, $d\equiv1\bmod10$ and
  $\gamma\equiv1\bmod33$.
* On either H overrun, E restores $hX/11$, exchanging a factor 11 for $h$,
  and returns to shifted H. An exact H exit uses C to restore
  $11X/(h\gamma)$, consuming a factor $h$ and a clock tick. If the clock
  remains, return to direct H. Otherwise go to J. The initial H entry is
  shifted. Each full block consumes $d$ ticks, so the last partial block
  leaves $u=d-j,\ v=j,\ w=0$. Indeed the reloads exchange all
  factors of 11 for $h$, and the final shifted exit consumes the
  first $h$ once $v=0$. Each consumption reduces $w$ by one and
  raises $v$ by one. Thus the final $v$ is $C_*\bmod d=j>0$ and
  $u\ge3$.
* J starts at $(X-s_0T,Ws_0T)$ and subtracts $mB$ per turn, adding $WmB$ to
  scratch. At the end, $VZ\equiv4^j\bmod7$, since $h\equiv1\bmod7$. On
  success and stop the dividend is zero modulo $pq$. On failed A it is
  $15q^{11}$ modulo $p$ and zero modulo $q$, and on failed B it is
  $15p^{11}$ modulo $q$ and zero modulo $p$. This uses $p-1,q-1\mid L_0$,
  $d-j\equiv1$ and $j\equiv0\bmod L_0$. Thus the Chinese remainder theorem
  gives the five residues below. The deficit is $B(J_0(s_0-ZV)\bmod m)$.

| Request | $ZV\bmod m$ | Deficit | Destination |
|---|---:|---:|---|
| A succeeds | 5215245753 | 0 | E |
| A fails | 3539064358 | $d_1$ | U |
| B succeeds | 8692076255 | $d_2$ | U |
| B fails | 1748619728 | $D$ | E |
| Stop | 10430491506 | $c$ | special E transfer |

An ordinary J transfer restores $WX/\alpha=RQ^2X/P$ via E, or
$WX/2=RP11^\delta X/Q$ via U. D then divides the result by $h$ on each pass
through E until exactly one $h$ remains. D takes steps of
$b_D=h^2TZ\gamma^{C_*}$ with scratch increment $\alpha b_D/h$. On the last
pass the dividend contains $h^2$, so all these divisions are exact. This
leaves the new address $j$ or $j+\delta$, the updated pair of counters, and
a fresh clock. In fact after the J transfer the working value is
$TZP^{a_1'}Q^{a_2'}h^{d-j}11^{M-1+i'}\gamma^{C_*}$ with the updated counters
and address $i'$. The D count for an incoming power $h^u$ is then
$$
 P^{a_1'}Q^{a_2'}h^{u-2}11^{M-1+i'}.
$$
It vanishes modulo 25 for $u>2$ and is 1 modulo 25 at $u=2$ since
$5\mid M-1+i'$. The positive address margins make all entry shifts safe. In
particular $h^{d-j}$ alone exceeds $s_0$ at J.

## 3. The scalar map

The six control offsets are denoted $o_H,o_J,o_D,o_C,o_E,o_U$. The letter C
for a control is distinct from the clock $C_*$. Represent a working state by
$$
 o_s+K_s3^X5^Y\mu,\qquad
 (K_H,K_J,K_D,K_C,K_E,K_U)=(5^{h_H},5^{h_J},5^{h_D},3^x,3^a,3^b).
$$
Here $\mu$ is a positive integer coprime to 15. We refer to it as the
marker. Formal exponents can be negative provided the physical exponents,
including the powers in $K_s$, stay nonnegative. The two types of loop have
the following changes per turn. The variable $Y$ is the scratch
exponent. The table constant $N$ below counts divisions, independently
of the register. The projection index $j$ in (1) is local to the rule.

| Control | H | J | D | C | E | U |
|---|---:|---:|---:|---:|---:|---:|
| $\Delta X$ | $-b_H$ | $-mB$ | $-b_D$ | $L$ | $\ell$ | $r$ |
| $\Delta Y$ | $\rho b_H$ | $WmB$ | $\alpha b_D/h$ | $-F$ | $-e$ | $-2r$ |

The full table uses the input modulo 3 for its row and modulo 5 for its
column.

| | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| 0 | divide by 15 | U loop | E to D | E to shifted H | E loop |
| $+1$ | E helper | C to direct H | C loop | H to C | C to J |
| $-1$ | U helper | D loop | J loop | H loop | U to D |

Except for division and the two helpers, a cell with source $s$, target
$t_1$, changes $(u_1,v_1)$ and marker multiplier $M_{st_1}$ has formula
$$
 15^N\left(o_{t_1}+\frac{K_{t_1}}{K_s}3^{u_1}5^{v_1}M_{st_1}(15^j y-o_s)\right) \tag{1}
$$
on a scalar input $y$. On a loop use $t_1=s$, the changes in the table and
denote its multiplier by $M_s$. Other changes are zero except
$(-A',\rho A')$ on E to H and $(-s_0T,Ws_0T)$ on C to J. The input
projection $j$ is $k-1$ on both E exits, $k$ on U to D, and zero elsewhere,
including all loops. **Both $M_{HC}$ and $M_{CH}$ equal 1.** Other
multipliers are positive integers coprime to 15. Take $N$ sufficiently large
to clear all denominators, make the coefficients divisible by 15 and exceed
all the fixed division deficits below.

### Offsets and helpers

Set
$$
 l=\frac{15^{d_2-d_1}-1}{15^{2r}-1},\quad
 f=15^{d_1-d_2}(l-1),\quad
 a'=A'-d_2,\quad t'=15^{m_H-D}-1 .
$$
The identity $f=-(15^{2r-(d_2-d_1)}-1)/(15^{2r}-1)$ shows that $f$ is a unit
at 3 and 5 and is $-1$ modulo 25.

Choose positive unit factors $P_U,P_E$ coprime to 15 with
$P_U\equiv1\bmod3,\ P_U\equiv3\bmod5$. Write $\nu=P_E/P_U$. Choose $o_J<0$
congruent to $-1\bmod3$ and $2\bmod5$. Define
$$
 y_0=\frac{ft'+\nu}{\nu15^{A-D}-t'15^{a'}},\quad
 o_H=y_0o_J,\quad o_U=3^kP_U l o_J,\quad o_E=3^kP_U(15^{a'}o_H+f o_J).
$$
Require $y_0\equiv1\bmod3$ and $y_0\equiv-1\bmod5$. To obtain this,
prescribe those values for $y_0$ locally and solve
$$
 \nu=t'(15^{a'}y_0+f)/(15^{A-D}y_0-1)
$$
modulo $3^{a'+1}$ and $5^{a'+1}$. In the inverse formula the denominator has
order $a'$ at both primes. Thus these precisions suffice. In particular
$\nu\equiv-1\bmod15$ and $\nu\equiv-1\bmod25$. First fix the residue of
$P_U$ at both full precisions, then fix a positive $P_E$ giving the required
ratio. Take $P_U$ arbitrarily large in its progression to make $\nu$ small
and positive.

At $\nu=0$ we have $y_0=-f15^{-a'}$, strictly between $15^{D-A}$ and
$15^{m_H-A}$ since $15^{d_1-d_2}/2<-f<1$ and $d_1>D$. Keep these strict
inequalities by taking $\nu$ small enough. This gives negative offsets,
since
$$
 \frac{o_E}{3^kP_E}=\frac{15^{A-D}o_H-o_J}{15^{m_H-D}-1}.
$$
Use the two helper rules
$$
 3^kP_E(y+B_E),\qquad 3^kP_U(y+B_U),\qquad
 B_E=15^D\left(\frac{o_E}{3^kP_E}-o_J\right),\qquad B_U=15^{d_1}(l-1)o_J.
$$
Both added constants are positive by the inequalities above.

Write $S_C=3^L M_C/5^F,\ S_U=3^r M_U/5^{2r}$ and set
$$
 o_C=\frac{15^{-k}o_E-S_Co_J}{1-S_C},\qquad
 o_D=o_U+\frac{15^{r-k}o_E-o_U}{S_U}.
$$
Choose $M_C,M_U$ large in the classes given below, so both offsets are
negative and $S_C,S_U>1$. With $M_U\equiv1\bmod3$, the residues of the
offsets are as follows.

| | H | J | D | C | E | U |
|---|---:|---:|---:|---:|---:|---:|
| modulo 3 | $-1$ | $-1$ | $-1$ | $1$ | $0$ | $0$ |
| modulo 5 | 3 | 2 | 1 | 2 | 4 | 1 |

Indeed $v_3(o_E)=v_3(o_U)=k$ and $o_E/15^k,o_U/15^k$ have residues $1,-1$ at
3. Also $F>k,\ 3r>k$ give the claims at 5. All six offsets and both helper
constants are integral at 3 and 5. Clear their denominators with one
positive common factor congruent to 1 modulo $3\cdot5^{k+2}$. This preserves
all the identities and the finite-precision prescriptions used to choose
$M_C,M_U$.

## 4. Normalization

After an ordinary step (1), $N$ divisions undo the prefactor, subject to the
following exceptions. When E or U finishes, extra divisions expose the exit
cell. Its projection restores the divided power before applying the affine
transfer. An overrun stops dividing early. The C and U loops also handle the
exact J and D exits respectively.

For $G_s(y)=o_s+S_s(y-o_s)$ the offsets give
$$
 15^kG_C(o_J)=o_E,\qquad 15^{k-r}G_U(o_D)=o_E.
$$
Thus J exact takes $N-k$ divisions, reaching E with physical 3-exponent
$k+L$ and scratch $h_J+Y+k-F=Y+\alpha(a-k-L)$. D exact takes $N-k+r$
divisions, reaching E with physical exponent $k$ and scratch
$h_D+Y+k-3r=Y+\alpha(a-k)$. Both restore precisely $Y/\alpha$.

On overrun by $c_0$, take $N-c_0$ divisions. The resulting raw integer is
$$
 15^{c_0}o_s+5^{h_s+Y+c_0}\mu .
$$
The table below gives the ordinary outcomes by substitution in the helper
constants. Its counts $j_0$ satisfy
$3^k P_i(15^{c_0}o_s+B_i)=15^{j_0}o_{\rm target}$.

| Overrun | Helper | Divisions $j_0$ | Target |
|---|---|---:|---|
| J at $d_1$ | U | $d_1$ | U |
| J at $d_2$ | U | $d_1+2r$ | U |
| H at $A'$ | U | $d_2$ | E |
| J at $D$ | E | $D$ | E |
| H at $A$ | E | $m_H$ | E |

The data term becomes $3^{k-j_0}5^{h_s+Y+c_0-j_0}\mu P_i$. Inserting
$Y=\rho(X_{\rm in}+c_0)$ or $W(X_{\rm in}+c_0)$ gives the restored exponents
in Section 2. The two U cases use $(W+1)(d_2-d_1)=6r$, the two H cases use
$(\alpha+1)(m_H-d_2)=(\rho+1)(A-A')$. All starting 3-exponents are positive.
Every E start differs from $a$ by a multiple of $\ell$, every U start from
$b$ by a multiple of $r$. The C start is at physical exponent $x$ with the
full H scratch. All restored exponents are divisible by the corresponding
stride. For C use $L\mid TZ$ and $h\gamma\mid V$ at consumption. For E use
$\ell\mid T$ and the fact that the division by $P$ on actual A cancels a
counter factor. In particular, on an actual B action $Q\mid V$, so
$r\mid WX_{\rm in}/2$ follows from $r\mid TZ\gamma$ and $\gamma\mid R$. The
residues checked below certify that no further divisions occur at any of
these stages.

## 5. The stop instruction

Here is the special transfer that determines the E loop multiplier. Put
$$
 w_*=A-c=ne,\qquad
 K=(1-15^{c-D})\left(15^{m_H-A}\frac{o_E}{3^kP_E}-o_H\right).
$$
Here $K$ is a unit at 3 and 5. On the J overrun of depth $c$ the E helper is
used. After $c$ divisions the result is
$$
 o_E+3^kP_E15^{w_*}K+
 3^{k-c}5^{h_J+Y}P_E\mu,\qquad Y=W(X_{\rm in}+c).
$$
Indeed the constant correction to $o_E$ is $3^kP_E(15^{-c}-15^{-D})B_E$.
This gives the displayed expression by the offset identities. The 5-order of
the difference from $o_E$ is exactly $w_*$. We may take $Z$ sufficiently
large that
$$
 h_J+Y-w_*\ \ge\ k+h_H+1
$$
even at the smallest possible stop dividend. The difference $h_J-h_H$ is
independent of the free bias $z$. After $i<n$ turns the difference from $o_E$ has 5-order
$w_*-ie>0$, and both data terms are still divisible by 3.
Thus all $n$ turns use the E loop at $(0,4)$. After those turns and their ordinary divisions
the integer is
$$
 y_*=o_E+3^{k+L}P_E M_E^n K+
 3^{k-c+n\ell}5^{h_J+Y-w_*}P_E M_E^n\mu . \tag{2}
$$
Since $n\ell>c$, its 3-order is $k$, with $y_*/15^k\equiv1\bmod3$ when
integral.

Choose $M_E$ to satisfy
$$
 o_E+3^{k+L}P_E M_E^n K
 \equiv15^k(o_H-5^{h_H}3^{-x})\pmod{5^{k+h_H+1}}. \tag{3}
$$
There is a unique solution among units at 5, since $n$ is odd and prime to
5. Modulo 5 it has $M_E^n\equiv o_J/(3^Lo_H)=-3^{-L}=2$, so $M_E\equiv2$.
Its value modulo $5^{k+1}$ is independent of $x,h_H$ and of the common scale
on the offsets. We use only that value for the rest of the construction
until the last lift in Section 7.

By (2) and (3), after $k$ additional divisions we have
$y_*/15^k=o_H+5^{h_H}u$ with
$$
 3^xu\equiv-1\bmod5.
$$
This is the cell $(+1,3)$, the H to C rule. It produces $o_C+3^xu$ after the
ordinary divisions. This integer is in $(+1,1)$, the C to direct H rule.
That rule returns exactly $o_H+5^{h_H}u$. The two cells are residues 13 and
1 modulo 15. Each is followed by exactly $N$ divisions, so the orbit has
exact period $2(N+1)$ from this point. A shorter period would have to return
to residue 13 sooner. No bound on the incoming marker was needed.

## 6. Checking every residue

On positive working exponent in a subtraction loop, or positive scratch in a
transfer loop, both physical powers are positive. The current residue is the
control offset. We now arrange all other residues. All multipliers except
the two inverse ones may be chosen arbitrarily large within the indicated
congruences.

### Signs at 3

In order H, J, D, C, E, U, take the loop multipliers modulo 3 to be
$$
 (+1,+1,+1,-1,-1,+1).
$$
The helper unit factors $P_E,P_U$ have signs $-1,+1$. All scratch increments
on subtraction are even. On H take the entry marker $-1$ for both entry
types. Thus the exact exit adds $-1$ to the loop row $-1$, giving $+1$. On
overrun, the additional power $5^{c_0}$ gives raw sign $+1$ at $A$ and $-1$
at $A'$. These are the E and U helpers respectively. The resulting E markers
are $+1,-1$, and the E counts have parities $z+m_H/\ell$ and $z+d_2/\ell$,
even and odd respectively. Both end with $+1$. E to H supplies the required
sign by using multiplier $-1$.

On C the count of turns is the restored working exponent divided by $L$. It
is even for continuation and odd for clock exhaustion. Thus the two inverse
rules with multiplier 1 preserve the direct H marker on continuation. On
exhaustion choose the C to J multiplier so that the J marker is $-1$. The
exact J exit is then in row $+1$. The even depths $d_1,d_2$ use the U helper
and the odd depths $D,c$ the E helper. Ordinary J exact and depth $D$ both
send marker $+1$ into E. The E turn counts have parities $z-L/\ell$ and
$z+D/\ell$, both even. Both U arrivals have marker $-1$, unchanged on U.

The two transitions to D set the marker to $-1$. Since $h_D$ is odd, the
exact D exit adds $+1$ to row $-1$, reaching row zero and the U loop
formula. It preserves the marker $-1$. The E turn count has parity $z$, odd,
so all E ends again have marker $+1$. This checks the signs including the
shared rules. The projected E and U exits are treated next.

### Units at 5

Work in the group of units modulo $5^{k+1}$ of order $4\cdot5^k$. Write
$[b']$ for the discrete logarithm of the principal-unit part of $b'$ to base
81, taken modulo $5^k$. This is well defined because $v_5(81-1)=1$ and
raising to the fifth power increases that order by one. A residue modulo 5
together with this logarithm specifies a unit uniquely. Rational exponents
below have denominator prime to the relevant group order when used on the
entire group, or prime to 5 when used only on logarithms.

At the E and U ends immediately after a request define the desired markers
$m_E,m_U$ by
$$
 o_E+3^a m_E\equiv 2\cdot15^{k-1},\qquad
 o_U+3^b m_U\equiv 4\cdot15^k\pmod{5^{k+1}} .
$$
Every restored working exponent here and during cleanup is zero modulo
$4\cdot5^k$. Thus E projects to $(0,2)$ after $k-1$ divisions, and U to
$(-1,4)$ after $k$ divisions, using the leading 3-digits of the offsets and
$a,b>k$. We later change the E column to 3 for the shifted H entry.

For the first digit of each transfer multiplier and the J and D multipliers,
use
$$
 M_E=3^{-1},\quad M_C=1,\quad M_J=3^{1+D+L}=2,\quad
 M_U=3^{-r},\quad M_D=1.
$$
The first is already forced by (3). The J counts modulo four for exact,
$d_1,d_2,D$ are $2,2,0,3$, respectively. In fact they are
$(J_0(ZV-s_0)+c_0/B)/m$, with $ZV\equiv-1\bmod4$ at exhaustion because $j$
is even. J exact and depth $D$ give the same E output since
$M_C=P_E M_J M_E^{(D+L)/\ell}$ modulo 5. The U paths agree because
$M_U^2=M_J^2=-1$ and the second U transfer takes two extra turns. The
desired ratio of the U and E outputs follows from
$$
 \frac{P_U M_U^{v_0}}{M_C M_E^{z-L/\ell}}
 =3^{1-rv_0+z-L}=-3^{z-rv_0}=m_U/m_E\pmod5.
$$
This uses $o_U=-o_E\bmod5$ and $d_1\equiv0\bmod4$.

For the higher digits let $i_E=[M_E]$ be given by (3), and write
$j_J=[M_J]$. Set
$$
 [M_C]=[P_E]+\frac{D}{mB}j_J+\frac{D+L}{\ell} i_E,\qquad
 [M_U]=-\frac{d_2-d_1}{2mB}j_J.
$$
These are precisely the same two agreements on the J paths, since the terms
in the counts proportional to the padded data vanish in logarithms. The
required U versus E difference is now
$$
 [m_U/m_E]=[P_U/P_E]-(z+D/\ell)i_E+
 \left(\frac{d_1-D}{mB}-v_0\frac{d_2-d_1}{2mB}\right)j_J .
$$
Choose $v_0\equiv0\bmod5$ and $z\equiv3\bmod4$ in the bias equation. Then
the coefficient of $j_J$ is a 5-unit. This determines $j_J$, hence also the
two loop logarithms. The C to J multiplier can put the common incoming J
marker at any required value once the C output marker is known. All required
values of $o_E,o_U$ at this stage are independent of $M_C,M_U$, since the
later denominator clearing preserves the prescribed digits.

### Cleanup and reload

For D take $M_D=81^{5^{k-2}t_D}$ at the working precision. Choose the E to D
multiplier to make $M_{ED}M_U M_E^z=1$ at this precision. Choose U to D so
that $m_U M_{UD}M_U M_E^z=m_E$. These equations omit D turns, whose
contribution we now compute. D takes $X/(h^2TZ\gamma^{C_*})$ turns. The
count is zero modulo 25 before the last cleanup and 1 modulo 25 on the last,
by the padding calculation. Hence the ordinary E marker stays $m_E$ up to
the last step. Choose $t_D$ modulo 5 so that $m_f=m_E M_D$ gives
$$
 o_E+3^a m_f\equiv3\cdot15^{k-1}\pmod{5^k}.
$$
The digit takes each of the five values once since
$v_5(81^{5^{k-2}}-1)=k-1$. Fix one lift of $t_D$. Thus the entire final
marker modulo $5^{k+1}$ is the same every time.

For H solve in the full unit group
$$
 M_H^{5/33}=(P_U/P_E)M_E^{(d_2-m_H)/\ell}. \tag{4}
$$
The right side has logarithm divisible by 5 because $P_U/P_E\equiv-1\bmod25$
and $5\mid(m_H-d_2)/\ell$. The fifth-power map is invertible on the
order-four part, so a solution exists. Define the direct and shifted H
markers to be
$$
 m_d=m_f P_E^{-1} M_E^{-z-m_H/\ell} M_H^{-11/33},
 \qquad m_s=m_dM_H^{6/33}.
$$
Use $M_{EH}=m_s/m_f$. The H turn counts modulo $4\cdot5^k$ for direct exact,
shifted exact, direct overrun, shifted overrun are $0,-6/33,11/33,0$. The
term $ZV/33$ vanishes because a clock tick remains and $5^{k+5}\mid Z$. Both
exact exits therefore give $m_d$, and both overrun paths after E give $m_f$
by (4). On a reload the restored working exponent is still divisible by four
and by $5^{k+1}$.

The C loop has multiplier 1 modulo 5 and its count vanishes modulo $5^k$.
Hence C always ends with marker $m_d$. Choose $x$ modulo four so
$3^x m_d=-1\bmod5$. With clock remaining the restored exponent is zero
modulo four, giving column $2-1=1$ and the direct H entry with unchanged
marker. With clock exhausted it is 1 modulo four, giving column $2-3=4$ and
the J entry. This closes all the marker conditions.

## 7. Positivity, choice order and reduction

First fix the source, rates, padding and helper ratios, taking $Z$ large
enough for (2). Choose one initial pair of biases $z,v_0$ as above. Retain
their classes modulo $4\cdot5^{k+1}$ when increasing them along the positive
solution progression. This freezes the residues of $a,b$ needed for the
marker equations and all counts used there. Compute $M_E$ from (3) only
modulo $5^{k+1}$, and then the classes of $M_C,M_U$. Choose actual large
positive representatives of the latter with the indicated signs, form
$o_C,o_D$, and clear denominators as in Section 3. This fixes all offsets.
Equation (4) and the marker equations determine $x$ modulo four
independently of how far we go in the retained progression.

Write $s=3^x/5^{h_H}$. Before multiplying by $15^N$, the two inverse
formulas on H to C and C to H are
$$
 y\longmapsto sy+\varepsilon,\qquad
 y\longmapsto (y-\varepsilon)/s,\qquad
 \varepsilon=o_C-s o_H .
$$
We can arrange $|\varepsilon|<\min(1,s)/2$. Indeed $o_C/o_H>0$ is fixed,
$h_H$ now runs through an unbounded integral arithmetic progression and $x$
through a prescribed class modulo four. Since $\log 5/\log 3$ is irrational
by unique factorization, the residues of $h_H\log 5$ modulo $4\log 3$ are
dense, even on each tail. Thus $x\log3-h_H\log5$ comes arbitrarily close to
$\log(o_C/o_H)$ with both exponents arbitrarily large. The strict inequality
itself can be tested using rational arithmetic. Both formulas are now
positive even at 1. For Section 9 require also $3^x>1+|o_C|$, possible
on the same tail.

With the final $x,z,v_0$, lift $M_E$ by (3) and impose its sign at 3 by CRT.
No offset depends on this last lift. All other unconstrained representatives
can be taken as large as necessary by CRT. Every remaining formula (1) is
positive at 1 for large enough multiplier because its source offset is
negative. The two shared loops are already positive since their slopes
exceed one and their offsets are negative. The helpers have positive added
constants. Take $N$ large enough as specified after (1). Every rule (1) then
has slope at least 15 and positive value at 1, and sends positive integers
to multiples of 15 strictly above their inputs. Both helpers have slope
greater than one. Their inputs and added constants are divisible by 5, and
their slopes supply 3. Thus they have the same property on their own
classes.

Only the division rule has slope $1/15$. For any affine modulus $d$ the
class of 0 modulo $d$ intersects the class of 0 modulo 15 infinitely often,
so has this same slope. It cannot meet another class modulo 15 since any
such intersection would also be infinite. Hence $15\mid d$ and the least
affine modulus is 15.

At entry take the shifted H representation
$$
 o_H+5^{h_H+\rho A'}3^{X-A'}\mu,\qquad
 X=TZP^{L_0 N_0+10}Q^2 h\,11^{M+S-1}\gamma^{C_*}
$$
for the starting guard register $N_0$. Choose one fixed initial $\mu$ with
the shifted marker residues, larger than every absolute offset. The entry
integer is computable from $N_0$. Ordinary marker multiplications never
decrease the marker. The actual scalar steps are positive by construction,
including the partially normalized steps and the special stop.

All ordinary lookups and transfers are finite. A halting execution enters
the periodic orbit of Section 5. On an infinite execution the guard-boundary
register grows without bound by the unused-prime factor in Section 1.
Consequently there is an unbounded subsequence of scalar states. A
deterministic positive-integer orbit with an unbounded subsequence cannot
repeat. For every bound only finitely many integers lie below that bound, so
such an orbit tends to infinity.

This reduces the complement of a c.e.-complete halting problem to
divergence. A repeated value semidecides nondivergence for every starting
number, proving $\Pi^0_1$-completeness.

## 8. The halt progression and the output

There are infinitely many different halt cycles. Define $\mathcal H$ by
$$
 y\equiv1\pmod3,\qquad
 y\equiv o_H-5^{h_H}3^{-x}\pmod{5^{h_H+1}}.
$$
This is one class modulo $3\cdot5^{h_H+1}$. Every positive member has
residue 13 modulo 15. Writing it as $o_H+5^{h_H}u$ gives
$3^xu\equiv-1\bmod5$. Thus the two inverse rules in Section 5 apply to every
member. Each cycle has least period $2(N+1)$ and contains only one point of
residue 13, so distinct members have disjoint cycles.

On a halting computation the point $y=y_*/15^k$ from (2) lies in
$\mathcal H$. It is the first visit. An ordinary visit to residue 13 puts
positive scratch at C after $N$ divisions, hence column 2 instead of column
1. The special E turns use column 4 and all intermediate divisions use
residue zero. An infinite computation avoids the progression since it
diverges.

The output can still be read despite the unusual E transfer. Put
$$
 O=o_E+3^{k+L}P_E M_E^n K .
$$
This is an integer since $3^kP_E K=(1-15^{c-D})(15^{m_H-A}o_E-3^kP_Eo_H)$.
All the marker factors in the last term of (2) are units at 5. Recover
$$
 Y=v_5(15^k y-O)-h_J+w_*,\qquad
 V=\frac{Y/W-c}{TZ},\qquad
 N'=\frac{v_p(V)-10}{L_0}.
$$
Indeed $v_p(P)=1$ and $Q,h,11$ are units at $p$. The clock is exhausted and
the first counter is $L_0N'+10$ regardless of which copy of stop was
reached. Return $v_2(N')$ for the guarded interpreter. Return zero on a
nonpositive valuation argument or a failed exact integer division. Together
with the seed formula this gives total computable conversions.

Reaching $\mathcal H$ and having least eventual period $2(N+1)$ are both
$\Sigma^0_1$-complete by the
[[theory/models_computation/L14001_small_universal_maps/_proof|common reductions]].

## 9. Which seeds reach 1?

The stop cycle visits residue 1 modulo 15. We can arrange that the
only seeds reaching the **integer** 1 are $15^j$ for $j\ge0$.

Choose both helper factors $P_E,P_U$ and all marker multipliers
except $M_{HC}=M_{CH}=1$ even. The prescribed congruences have
odd moduli. In particular the choice of a small positive helper
ratio still works by increasing $P_U$ in its even class. When
clearing denominators in Section 3, take a common multiple of
twice every denominator, still 1 modulo $3\cdot5^{k+2}$. All offsets
are then even. Impose evenness each time a representative is
chosen, including at the final lift of $M_E$. This preserves the
marker equations, which prescribe residues only at 3 and 5.

The helpers now have even outputs. Every rule (1) except the two
inverse rules also gives even outputs, since all denominators in
the slope factors are powers of 3 and 5. None can give a power of 15.

For the H to C rule divide the output by $15^N$. The result
$$
 o_C+3^x(y-o_H)/5^{h_H}
$$
has valuation zero at 3. If the actual output were a power of 15,
this rational number would have to equal 1. That would imply
$3^x\mid 1-o_C$, contrary to the size condition in Section 7.
For C to H the corresponding expression is
$$
 o_H+5^{h_H}(y-o_C)/3^x.
$$
It is 3 modulo 5. This excludes 1, while every other power of 15
with integer exponent has nonzero valuation at 5. Thus only division can land on a
power of 15. Iterating the preimage argument from 1 proves the
assertion, since division takes every such positive power down to 1.

The [[theory/models_computation/L14001_small_universal_maps/evidence/_index|finite checks]]
exercise sample parameters and reduced precisions. The identities and choice
arguments above apply to the full constants.
