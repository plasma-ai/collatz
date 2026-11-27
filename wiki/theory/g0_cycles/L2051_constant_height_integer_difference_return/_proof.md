---
name: theory/g0_cycles/L2051_constant_height_integer_difference_return/_proof
desc: "Proof of L2051: Positive normalized differences reconstruct the full ordinary source; their reduced denominators equal the source denominator."
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:00:00Z
---

# theory/g0_cycles/L2051_constant_height_integer_difference_return/_proof

***

## Word and block coordinates

For a positive word $v=(v_0,\ldots,v_{m-1})$, set
$\rho(v)=\sum_{j<m}3^{m-1-j}2^{v_0+\cdots+v_{j-1}}$.
The source of $w$ is $x_i=\rho(\operatorname{rot}_i w)/(2^{2a}-3^{2t})$.
All these rationals are positive 2-adic units, and their reduced denominators
are odd and prime to 3. Put $h_i=\sum_{j<t}e_{i+j}-a$.
Since $h_{i+t}=-h_i$, the number $k$ of sign changes per half is odd.
The normalized letters in the statement are positive, $t$-periodic, total
$a$; at a reversal they are at least $H+1$.

Choose $X_i,Y_i$ from the antipodal pair so that $S_i=X_i+B Y_i$ is the
normalized sum: if $h_i=H$, take $(X_i,Y_i)=(x_i,x_{i+t})$; if $h_i=-H$,
interchange them. Blocks start immediately after a reversal and end with
the next one. Their last letter is the only letter whose ordinary exponents
on the two branches differ; it does not enter $R_i=\rho(\text{block }i)$.
Hence, with indices modulo $k$,

$$2^{A_i-H}X_{i+1}=3^{n_i}Y_i+R_i,\qquad
 2^{A_i+H}Y_{i+1}=3^{n_i}X_i+R_i. \tag{1}$$

These equations allow every sign and size of reversal output. They include
the intervening normal edges. In particular $A_i\ge n_i+H$ and

$$0<R_i<2^{A_i-H-n_i}3^{n_i}. \tag{2}$$

The latter follows by bounding each partial exponent sum as in L2050.
For an integral positive source, multiplication of the ordinary orbit
equations gives $t+kH\le a<2t$, with strictness because $H>0$.

## Positive difference recurrence

Put $T_i=2^{A_i-H}$ and $d_i=(X_i-Y_i)/T_i$.
Subtracting (1) gives
$B^2Y_{i+1}-X_{i+1}=3^{n_i}d_i$. Thus

$$ (B^2-1)Y_i=3^{n_{i-1}}d_{i-1}+T_i d_i, \tag{3}$$
$$ 2^{A_i+A_{i+1}}d_{i+1}
 =3^{n_{i-1}+n_i}d_{i-1}+(B^2-1)R_i. \tag{4}$$

The index advance by two makes one cycle because $k$ is odd. Its product
of linear gains is $\beta=3^{2t}/2^{2a}<1$, and each additive term is
positive. Unrolling once gives a positive numerator divided by $1-\beta$,
so all $d_i>0$. Equation (3) gives $Y_i<X_i<B^2Y_i$; normal edges preserve
$X>Y$ at intermediate phases too. The labels therefore identify the smaller
and larger members of the pair throughout the source.

Each $d_i=(B^2Y_{i+1}-X_{i+1})/3^{n_i}$ is a 2-adic unit. For an integer
source it is an odd integer, so the division by $T_i$ is exact.

## Both conductor factors

At every normalized letter, $2^\alpha S'=3S+B+1$.
Writing $U=X-BY$, the normal rule is $2^\alpha U'=3U-(B-1)$ and the
reversal rule is its negative. On a whole normalized period the first rule
implies $D S=(B+1)\rho(\alpha)$, and the odd reversal parity in the second
implies $M U=(B-1)I$ for an integer signed numerator $I$.

For an integer source this gives $(B+1)/g\mid S$ and $(B-1)/p\mid U$.
Modulo these respective factors, $S\equiv X-Y$ and $U\equiv X-Y$.
The factors are coprime and odd. Since $T_i$ is a power of two,

$$L=\frac{B^2-1}{gp}\mid d_i.$$

Dividing (3)--(4) by $L$ proves the displayed formulas for $\zeta_i$.
For integer sources they are positive odd integers; reduction of their
recurrence modulo 3 also makes each prime to 3, since $G$ and $R_i$ are
prime to 3.

For comparison, put $b=3^{v_3(B-1)}$, $c=(B-1)/b$. Since $p\mid c$,
$L_0=b(B+1)/g$ divides $L$, and the older variable $z_i=d_i/L_0$
equals $(c/p)\zeta_i$. Its return has additive coefficient $gcR_i$.
The strongest envelope factor is $G/B^2\le gc/B^2<1$.
Also $(B^2-1)/\gcd(B^2-1,DM)$ divides $L$; it cannot be multiplied in
as another independent requirement.

## Automatic inverse congruence

Suppose one $\zeta_i$ is an integer. Every $\zeta$ has odd reduced
denominator. The recurrence expresses the next index in the advance-by-two
cycle as an integer divided by a power of two; therefore it is an integer.
All $\zeta_i$ are integral. Let

$$\tau_i=T_i\zeta_i,\qquad
 \kappa_i=3^{n_{i-1}}\zeta_{i-1},\qquad q_i=3^{n_i}/T_i.$$

Modulo $G$, all denominators here are units, $B^2=1$, and the recurrence is

$$ (\tau_{i+1},\kappa_{i+1})=q_i(\kappa_i,\tau_i).$$

After odd $k$ steps the coordinates swap with multiplier
$Q=3^tB^k/2^a$. Modulo $g$, $B=-1$ and $2^a=3^t$; modulo $p$, $B=1$
and $2^a=-3^t$. Thus $Q=-1$ modulo both coprime factors, hence modulo $G$.
Closure implies $\tau_i+\kappa_i=0\pmod G$. Therefore

$$Y_i=\frac{\tau_i+\kappa_i}{G},\qquad X_i=Y_i+L\tau_i$$

are integers. All intermediate source phases are integral because forward
evaluation can introduce only powers of two into their known odd denominators.
They are positive odd integers for the forcing-one source.

The same integrality equivalence holds after multiplying every source value
and $\zeta$ by any integer $d$. The argument uses odd *denominators*, not
odd numerators, so even $d$ causes no problem. Clearing a source denominator
shows that the $\zeta$ denominator divides it. Clearing a $\zeta$ denominator
proves the reverse divisibility. Source denominators are constant around
the orbit since they divide the odd number $\Delta$ prime to 3 and are
preserved by each affine step. This proves equality of all reduced denominators.

## Conditional height change

An additional consequence useful for testing descent is obtained by setting
$u=2^{A_i}\zeta_i/G$, $v=3^{n_{i-1}}\zeta_{i-1}/G$.
Then $X_H=Bu+v$, $Y_H=v+u/B$, with $u,v>0$.
Normal evolution is $u'=3u/2^\alpha$, $v'=(3v+1)/2^\alpha$; reversal
also swaps the coordinates. For an integral source their common reduced
denominator $\delta$ divides $G$, is prime to 6, and is constant along the
loop. Write $u=U/\delta$, $v=V/\delta$ with
$\gcd(U,V,\delta)=1$. Integrality at $H$ gives $V=-BU\pmod\delta$, so
$\gcd(U,\delta)=1$. For $0\le h\le H$, the two reconstructed values
$2^hu+v$ and $v+u/2^h$ are integers exactly when

$$2^h\equiv2^H\pmod\delta.$$

There is no other power-of-two denominator: $u$ contains $2^{A_i}$ with
$A_i\ge H+1$, while $v$ is an odd 2-adic unit. A smaller admissible height
would strictly reduce their sum. Existence of that height is not proved.
For forcing 59, $H=2$, $u=608/5$, $v=513/5$ gives $(X_H,Y_H)=(589,133)$,
and neither $h=0$ nor $h=1$ is admissible. This prevents a forcing-invariant
inference of height descent.


**Verification record.** Author-recorded proof and exact author checks; no independent review.
