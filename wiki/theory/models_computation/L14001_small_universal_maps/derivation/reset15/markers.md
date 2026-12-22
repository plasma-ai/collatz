---
name: theory/models_computation/L14001_small_universal_maps/derivation/reset15/markers
title: Selecting the cleanup, reload and reset classes
desc: |
  Solve the marker equations at 3 and 5. The last cleanup turn
  selects the reload or the reset. A final congruence determines
  which higher digits route the halt to 1.
tags: []
sources: []
created: 2026-12-16T18:56:00Z
updated: 2026-12-16T18:56:00Z
---

# Selecting the cleanup, reload and reset classes

***

We use the unshifted residue table of
[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/_index|the scalar construction]].
Throughout this calculation $15$ in a normalization factor stands for
$\mathcal D=15/I$, with $I\equiv1\bmod 15^{w_0}$ as specified there. The
exact scalar identities are in the main proof. Locally we may replace every
additional power of $I$ by 1. After the displayed powers of 3 and 5 have
been extracted, all such factors are units congruent to 1 even at the final
precision $5^{t+k+1}$ and the precision used for the offset ratios. The
letter $D$ without calligraphic type denotes the J depth or the cleanup
control.

Write $b_*=152093$ for the backup prime denoted $s$ in
[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/rates|the rate calculation]],
keeping $b$ for the U bias. Set $N=W/\alpha$, $M=W/\beta$. The J primes are
$p=23,q=113$ and $m=7pq$. We use $(d_1,d_2,D)=B(5198,7910,7291)$. The
ordinary E and U outputs first divide by $15^\ell$, then use the other
transfer loop once. The common center is
$$
 O=G_U(15^{-\ell}o_E)=G_E(15^{-\ell}o_U).
$$
Here $r>\ell$ are odd, $B_0=r-\ell=b-a$,
$e=\beta r=\alpha\ell$ is odd and $t=e+\ell$. We take $\ell<k<a<b$ and $k$
even.
The slopes are $S_E=3^\ell M_E/5^e$ and $S_U=3^r M_U/5^e$.
Write $g$ for the difference between the two U division counts, so the U
turn counts after J have constant terms $v_0$ and $v_0+g/r$, with $g/r$
even. Take
$$
 z=(a-k)/\ell,\qquad v_0=(b-k+d_1)/r
$$
both odd. Here $z_D=z+D/\ell$ is called $z$ in the rate calculation. The J
depths $d_1,d_2,D$ and $L$ are even, while $d_i/B$ is even and $D/B$ is odd.
H has stride $3b_*T'$, direct depth $A=b_*T'$ and shifted depth $A'=c_HT'$
with $c_H=6$. Take $m_H$ even and $\ell,r$ prime to 5. Both $3b_*$ and
$b_*-c_H$ are 5-units.

## Signs

Keep $o_H,o_J,o_D=-1$, $o_C=+1$ modulo 3 and
$o_E/15^k=+1$, $o_U/15^k=-1$ at 3. Use $P_E=-1,P_U=+1$. The E helper is in
row $+1$ and the U helper in row $-1$. For H,J,D,C,E,U, respectively, choose
loop multipliers
$$
 (-1,-1,+1,+1,-1,-1)\pmod3 .
$$
In particular the offset ratio $y_0=o_H/o_J$ must be $+1$ modulo 3. The last
two loop signs are compatible with the common center. In fact
$$
 R_0:=o_E/o_U=
 \frac{5^t-3^{B_0}M_U15^\ell-M_E}
      {5^t-M_E15^\ell-3^{B_0}M_U}
$$
is $-1$ modulo 3 when $M_E=-1$ since $t$ is even. The D offset has the
opposite sign to C since $o_D/o_C\equiv5^{r+e}/M_U=-1\bmod3$. The exponent
$e$ here comes from dividing by the U slope.

The scratch biases $h_H,h_J,h_D$ are all odd. This follows from
$$
 h_H=e z+(\alpha+1)d_2-(\rho+1)A',\qquad
 h_J=e z+(\alpha-W)D,\qquad
 h_D=e z+(\beta+1)r-k,
$$
where $\alpha,\beta,\rho$ are odd at 2 and $W$ is even. The D stride times
its scratch rate $\alpha/h$ is even because $T$ is even. Each underlying
working dividend is even. For the four H cases, the parts of the turn counts
independent of the data are $0,-c_H/(3b_*),1/3,0$ for direct exact, shifted
exact, direct overrun, shifted overrun. The data term vanishes modulo four
by padding. Give both H entries sign $+1$. Both exact markers are $+1$,
producing row $+1$ since $h_H$ is odd. On each overrun the combined scratch
and depth $\rho(X+d)+d$ is even. The overrun markers are $-1,+1$
respectively, so the two raw signs are $+1,-1$. Both E arrivals have marker
$+1$ after the helper. Their counts have parities $z+m_H/\ell,z+d_2/\ell$,
both odd. At the end E has marker $-1$, which becomes $+1$ on the additional
U turn.

A continued C transfer has even count and returns to direct H with marker
$+1$. At exhaustion C to J can set the exact J marker to $+1$. Indeed the J
count on exact exits has fixed parity, and on deficits its parity changes by
$d/B$ modulo two. The exact J exit is in row $+1$, the $D$ deficit in row
$+1$ and the two $d_i$ in row $-1$. On the exact path the C multiplier
preserves $+1$. The E helper takes the marker $-1$ to $+1$ on the $D$ path.
The U helper preserves $+1$ on both $d_i$ paths. The E counts have parities
$z-L/\ell$ and $z+D/\ell$, both odd. The U counts have parities $v_0$ and
$v_0+g/r$, also both odd. Thus E and U end with $-1$, and **after the extra
turn both have sign $+1$**.

Give the common connector to D sign $-1$. D exact adds $+1$ to the offset
sign, reaching the U loop in row zero. It uses $M_U=-1$ to enter E with
marker $+1$, and then takes an odd number of E turns, giving $-1$ before and
$+1$ after the extra U turn. The common connector to shifted H has sign
$+1$.

## The target marker

Work modulo $5^{t+1}$ on units, writing $[u]$ for the principal-unit
logarithm to base 81 modulo $5^t$. Assume the ordinary terms proportional to
data vanish in logarithms by padding, except for D counts. On an E or U
terminal value the restored exponent $X$ vanishes modulo $4\cdot5^t$. With
$d=2,3,0$ for cleanup, reload, stop respectively prescribe
$$
 \zeta_d=3^{-b}5^t(d-O),\qquad m_E=\zeta_2/M_U,\qquad m_U=\zeta_2/M_E .
$$
Here $5^tO$ is a 5-unit. The scalar after the extra turn is
$$
 O+3^{b+X}5^{-t}\zeta,\qquad
 \zeta=M_U\mu_E\ \text{or}\ M_E\mu_U.
$$
Thus $\zeta_d$ gives column $d$. Reversing the additional affine turn at 5
shows that the first projection is exact. For example, if
$\zeta=M_U\mu_E=\zeta_d$, then
$$
 \frac{o_E+3^{a+X}\mu_E}{15^\ell}
 \equiv o_U+5^e3^{-r}M_U^{-1}(d-o_U)\pmod{5^{e+1}},
$$
so the E terminal input after $\ell$ divisions has the U column. It is in
row zero since $k>\ell$. The U terminal check is identical with the controls
exchanged. The common scalar following that turn has 3-order exactly $k$ and
its quotient by $15^k$, if integral, has residue $-1$ modulo 3. Indeed
$v_3(O-o_U)=k+B_0$ and $b>k$.

## The four-torsion

In this paragraph $u,i,j$ are local variables for the exponents of 3 modulo
four giving the residues of $M_U,M_E,M_J$ modulo 5. Take the helper
exponents $1-k$ at U and $3-k$ at E, so $o_U=1,o_E=4\bmod5$. At U,E,J,C use
exponents
$$
 u=0,\qquad i=B_0+2,\qquad j=2,\qquad h_C=1-k.
$$
The common-center identity forces $i-u=B_0+2$ since $R_0\equiv-1\bmod5$. The
two U arrivals agree as $(d_2-d_1)/B$ is even. The E arrivals agree because
$$
 h_C=3-k+\frac{D}{mB}j+\frac{D+L}{\ell}i\pmod4.
$$
In the term $D/(mB)$ cancel $B$ first. The target ratio is
$m_U/m_E=M_U/M_E$. Put
$$
 z_D=z+D/\ell,\qquad c_J=(d_1-D)/(mB).
$$
Both are odd at 2. The ratio condition now reads
$$
 2+c_J j+(v_0-1)u-(z_D-1)i=0\pmod4 ,
$$
which holds. Since $v_2(T)=v_2(L)=3$, choose the padding
$Z\equiv (1-k)L/T\bmod4$, so at exhaustion
$$
 X_{\rm out}/L\equiv L+h_C\pmod4 .
$$
This requires only a fixed odd residue for the padding factor, since
$P,Q,h,b_*\equiv1\bmod4$. On continuation the count vanishes modulo four
thanks to a clock factor. With these choices
$3^{X_{\rm out}}M_C^{X_{\rm out}/L}$ is 3 on exhaustion and 1 otherwise.

## The higher digits

The following calculation is conditional on the offset construction
prescribing $R_0,P_E/P_U$ to the needed precision, before fixing the
individual higher digits of $M_E,M_U$. The ratio of the loop multipliers
satisfies
$$
 \frac{M_E}{M_U}
 =3^{B_0}\frac{R_0-15^\ell+(1-R_0)5^t/(3^{B_0}M_U)}
                    {1-R_0 15^\ell}.
$$
Thus $\Lambda=[M_E/M_U]$ is known, since only the residue of $M_U$ modulo 5
occurs on the right at this precision. One can later lift $M_E$ further to
preserve the required common-center ratio to any prescribed finite
precision. The coefficient of $M_E$ after cross multiplication is a unit at
both primes.

Now use $u,i,j$ for the logarithms of $M_U,M_E,M_J$. Put
$$
 e_J=(d_2-d_1)/(mB),\quad g_0=g/r,\quad i=u+\Lambda.
$$
The two paths to U and the two paths to E agree if
$$
 e_J j+g_0u=0,\qquad
 [M_C]=[P_E]+\frac{D}{mB}j+\frac{D+L}{\ell}i.
$$
The U-to-E ratio equation is
$$
 [P_U/P_E]+c_J j+(v_0-1)u-(z_D-1)i=0.
$$
The change from $v_0,z_D$ to $v_0-1,z_D-1$ comes from the additional turn on
each path. Here $e_J=2712/m$ is a 5-unit. The coefficient of $u$ after
eliminating $j$ is
$$
 v_0-z_D-c_J g_0/e_J
 =\frac{(W-\beta)(d_1-D)}{\beta(\beta+1)r}=\frac{(M-1)(d_1-D)}{(\beta+1)r}=-\frac{161}{1356}.
$$
Indeed $\beta r(v_0-z_D)=W(d_1-D)$ and $(\beta+1)g=(W+1)(d_2-d_1)$. The last
equality uses $(\beta+1)r=(13/2)(M-1)(d_2-d_1)$. This coefficient is a
5-unit, so the linear equation uniquely determines $u$, and then all the
other logarithms. This determines the loop multipliers at working precision.
Once the C output is known the free C to J multiplier sets $m_E$ and
therefore also $m_U$.

## Cleanup, reload and stop

Let the common connector from the additional turn to D have multiplier
$M_{OD}$ with $M_{OD}M_U^2M_E^{z}=1$ at working precision. Thus ignoring D
turns the marker $\zeta_2$ is preserved under a full pass. On D choose
$M_D\equiv81^{5^{t-1}\tau_D}\pmod{5^{t+1}}$. This unit has order dividing 5.
The D count is zero modulo 5 on every pass before the last. Its last value
is $d_0=1$ modulo 5 on ordinary cleanup and $3d_0$ at stop. Choose
$\tau_D\bmod5$ to give $\zeta_2M_D^{d_0}=\zeta_3$. This is possible since
$\zeta_3/\zeta_2\equiv1\bmod5^t$. Then $\zeta_2M_D^{3d_0}=\zeta_0$ by the
binomial expansion. Indeed $P,Q\equiv1\bmod5$, and $M_0-1,\delta$ are
multiples of four. Thus the only varying factor at 5 in the last count is
$b_*^{j_{\rm target}}$ with $b_*=3\bmod5$, ordinary targets zero modulo four
and the stop target one modulo four.

Set $m_f=\zeta_3/M_U$. Choose $M_H$ by
$$
 M_H^{(b_*-c_H)/(3b_*)}=(P_U/P_E)M_E^{(d_2-m_H)/\ell}.
$$
The exponent is invertible on the whole group. Take
$$
 m_d=m_fP_E^{-1}M_E^{-z-m_H/\ell}M_H^{-1/3},
 \qquad m_s=m_d M_H^{c_H/(3b_*)}.
$$
The two H exact markers are $m_d$ and both E reloads return $m_f$. Choose
the connector to shifted H to send $\zeta_3$ to $m_s$. Take the H to C and C
to H multipliers to be 1 at the working precision. Choose the C bias $x$
with $3^xm_d=-1\bmod5$. This gives the required C columns 1 and 4 under
continuation and exhaustion. On exhaustion the full C marker is fixed since
the count is zero modulo $5^t$ and fixed modulo four.

At stop $\zeta_0$ fixes only the first zero column. Consider all lifts of
the initial marker modulo $5^{t+k+1}$ with the prescribed lower $t+1$ digits
and prescribed sign at 3. A nonhalting computation has identical control
choices for every lift. If the computation halts, all choices up to the zero
column are still identical, and the marker is multiplied along the way by
fixed units. Consequently the final marker ranges bijectively over its
corresponding lifts. In $O+3^{b+X}5^{-t}\zeta$, these lifts give every
residue divisible by 5 modulo $5^{k+1}$. One lift gives $4\cdot15^k$ modulo
$5^{k+1}$, thus reaching $(-1,4)$ after precisely $k$ additional divisions.
The
[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/input|repeated program]]
determines that lift before the computation begins.
