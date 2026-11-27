---
name: theory/g0_cycles/L8706_matched_path_image_consumer/_proof
desc: "Complete affine congruence intersection, a literal path section and the closure-height consumer."
created: 2026-10-29T03:20:48Z
updated: 2026-10-29T03:20:48Z
---

# theory/g0_cycles/L8706_matched_path_image_consumer/_proof

Write each endpoint as $(uX+vY+w)/d$, with integer coefficients and
positive $d$. Its odd integrality is the congruence
$uX+vY+w\equiv d\pmod{2d}$. If its actual incoming exponent is $f$,
the literal incoming row also gives

$$
uX+vY+w\equiv d\,2^{-f}c\pmod{3d}.
$$

Here $2^{-f}$ means its residue modulo three. For a segment difference
$(uX+vY+w)/d$ with content $g$, divisibility by $g$ is the congruence
$uX+vY+w\equiv0\pmod{dg}$. These are necessary constraints on the
same endpoints, not separately chosen integral lifts.

## Complete congruence intersection

Suppose the constraints already imposed have solution set $b+L\mathbb Z^2$.
A new congruence becomes $Uz_1+Vz_2\equiv R\pmod m$ in its parameter
coordinates. If $U=V=0$, it is either redundant or inconsistent.
Otherwise put $h=\gcd(U,V)>0$, choose $pU+qV=h$, and set
$d=\gcd(h,m)$. There is a solution exactly when $d\mid R$. In that
case let

$$
s\equiv (R/d)(h/d)^{-1}\pmod{m/d}.
$$

A particular parameter is $(ps,qs)$, and a complete kernel basis has
columns

$$
(p m/d,q m/d),\qquad (V/h,-U/h).
$$

Indeed $(z_1,z_2)=(pt+(V/h)w,qt-(U/h)w)$ is a unimodular
change of variables, taking the left side to $ht$. Iterating this
construction gives the whole affine lattice or proves it empty.

The fixed partition sum is an affine form $H=AX+BY+C$. On the lattice
it has image $h_0+h_1\mathbb Z+h_2\mathbb Z$. The three coefficients
are integers because every normalized segment difference is integral.
By [[theory/g0_cycles/L8702_matched_congruence_consumer/_index|odd-endpoint parity and cyclic telescoping]],
the image is contained in $4\mathbb Z$. In particular
$\gcd(h_0,h_1,h_2)$ is the largest homogeneous divisor implied by
these displayed congruences. This maximality concerns these constraints
only; it does not exhaust path or closure information.

## The literal connecting path

Keep the actual first segment equation $tY-pX=C_P(c)$, where
$p=3^r$ and $t=2^s$. On the endpoint lattice it is

$$
Uz_1+Vz_2=R,\qquad
(U,V)=(-p,t)L,\qquad R=C_P(c)+pb_X-tb_Y.
$$

The endpoint lattice has full rank, so $(U,V)\ne(0,0)$. Let
$h=\gcd(U,V)$ and choose $uU+vV=h$. If $h\nmid R$, there is no
integer endpoint pair on this actual path. Otherwise its complete
integer solution set is

$$
b'=b+L(u,v)^T(R/h),\qquad
(X,Y)^T=b'+L(V/h,-U/h)^T\mathbb Z.
$$

Consequently $H=h_0+d_H\mathbb Z$, with integral coefficients.
For $d_H\ne0$, put $G=|d_H|$ and $R_0=h_0\bmod G$. If $R_0=0$,
the least nonzero magnitude is $G$, and zero is permitted. Otherwise
zero is forbidden and the least magnitude is
$\min(R_0,G-R_0)$. If $d_H=0$, the image is the singleton $\{h_0\}$:
its least nonzero magnitude is $|h_0|$ when $h_0\ne0$, while the
image $\{0\}$ supplies no strict exclusion. These facts prove the
claimed consumers.

The composite path equation with odd integral endpoints also certifies
every stated intermediate odd row. For a first exponent $f$, reduction
modulo $2^f$ shows $3X+c\equiv0\pmod{2^f}$, since the remaining
power of three is invertible modulo $2^f$. Thus the first intermediate
value is integral. If a tail remains, its constant is odd and its
composite equation forces that intermediate value to be odd. Otherwise
it is the given odd terminal endpoint. Induction proves the assertion.
The consumer needs only the necessary endpoint constraints and path
equation; no additional ordinary orbit is substituted.

There is also a useful explicit obstruction before computing the image.
If the first cross content is $g_1$, then

$$
(\alpha t-p)X\equiv C_P(c)-\beta ct\pmod {g_1}.
$$

Clear dyadic denominators, which are units at $g_1$. Failure of the
coefficient's gcd with $g_1$ to divide the right side makes the path
lattice empty. Both occurrences of the forcing are necessary.

## Closure and minimum height

For a positive closed cycle with $2k$ odd rows, total exponent $2e$ and
minimum $M$, multiply its literal equations. Positivity gives $2^e>3^k$,
and $\log(1+t)\leq t$ yields

$$
\log(2^e/3^k)
=\frac12\sum_{i=0}^{2k-1}\log\left(1+\frac c{3x_i}\right)
\leq\frac{kc}{3M}.
$$

For $0<z<1$, $-\log(1-z)>z$. Apply this with
$z=(2^e-3^k)/2^e$ to obtain

$$
M<\frac{kc2^e}{3(2^e-3^k)}.
$$

Rotate to a least phase. Substitute the two literal prefix coordinates
$X_i(M),X_j(M)$ into the already matched affine form $H=AX+BY+C$;
the other two endpoints remain specified by the actual matching.
This gives $A_{ij}M+B_{ij}$. Its strict image test gives an interval of
candidate heights, with an allowed exact-zero height removed when
necessary. An empty necessary path lattice excludes every height.
If these sets cover all candidate odd minima below the displayed bound,
an ordinary cycle would contradict its own actual rectangle constraint.
Coverage is a separate hypothesis, not a consequence of this proof.

At forcing $q$ after denominator clearing, the constants, contents,
matched offsets, image and height bound must all be recomputed. The
bound scales by $q$. For multiplier five its corresponding denominator
factor is five; the signed controls lie outside the positive-forcing
hypothesis. This explains why the consumer does not exclude the
literal control cycles.
