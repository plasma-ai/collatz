---
name: theory/g0_cycles/L2068_constant_height_grouped_winding_divisor/_proof
desc: "Proof of L2068: eliminate the contracting geometric sum, then compare the resulting exponential upper bound with L328."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:12:26Z
---

# theory/g0_cycles/L2068_constant_height_grouped_winding_divisor/_proof

[[theory/g0_cycles/L2068_constant_height_grouped_winding_divisor/_index|Claim]]

***

## The integer coordinate and divisor

Use the actual ordinary pair $X>Y>0$, $U=X-BY=u$ and
$Z=(B-1)Y+u=X-Y>0$ at the common vertex. Here $Z$ is an integer;
this is the source integrality used below. On normal edges the positive
coordinate of L2063 is multiplied by $3/2^e$, so a normal closed word
$C$ acts as specified. A fixed return $Q_0$ has an integer affine
numerator in $Y$, hence also the stated integer intercept $J$ in $Z$.

Composition of $C^mQ_0^n$ gives

$$Z=\frac{p^mr^n Z+Jq^mT_n}{q^ms^n},\qquad
T_n=\sum_{i=0}^{n-1}s^{n-1-i}r^i.$$

Since $Z,J,T_n$ are positive, $D=q^ms^n-p^mr^n>0$.
Also $\gcd(D,6)=1$. Thus

$$Z=\frac{Jq^mT_n}{D}\in\mathbb Z
\quad\Longrightarrow\quad D\mid JT_n.$$

Multiply by $(s-r)q^m$ and reduce modulo $D$:

$$Jq^m(s^n-r^n)\equiv J(p^m-q^m)r^n\pmod D.$$

Cancel the power of three $r^n$, which is coprime to $D$. This proves
$D\mid J(p^m-q^m)$. For a positive integer $D$, the equivalence
$D\mid JA\ \Longleftrightarrow\ D/\gcd(D,J)\mid A$ proves the
simultaneous gcd assertion.

These are necessary conditions. An integral $Z$ at an arbitrary vertex
need not give $Y=(Z-u)/(B-1)$ integral, nor certify every literal branch
of a proposed word.

## Effective finiteness of both counts

Put $\mu=p^mr^n/(q^ms^n)<1$ and $t=\ell m+fn$. Divisibility and
positivity give

$$0<\log(1/\mu)\le\frac{1-\mu}{\mu}
\le\frac{J(p^m-q^m)}{p^mr^n}<\frac J{r^n}. \tag{1}$$

From $m\log(p/q)<n\log(s/r)$ and the elementary inequalities
$\log x\ge(x-1)/x$ and $\log x\le x-1$ for $x>1$,

$$m<An,\qquad A=\frac{p(s-r)}{r(p-q)},\qquad
t<Kn,\quad K=\ell A+f.$$

Thus $K$ is an explicit positive rational constant. The exponent total
is $a=bm+gn$. L328, with its stated published-source qualification, gives

$$a\log2-t\log3>\frac1{720t^{133/10}},$$

using $\log2>1/2$. Together with (1) this requires

$$r^{10n}<(720J)^{10}(Kn)^{133}. \tag{2}$$

This is an exact rational comparison after clearing the fixed denominator
of $K$. The left side grows exponentially and the right side polynomially.
An effective cutoff can be obtained by finding $n_0$ where (2) fails and
$r^{10}>((n_0+1)/n_0)^{133}$; both facts then persist for every larger
$n$. This bounds $n$ and then $m$. No numerical logarithm estimate is
needed for that cutoff.

## Complete forcing-31 control

Take $H=1$, $B=2$, forcing $d=31$ and $u=95$. The difference edges are

$$u'=\epsilon(3u-31)/2^e,\qquad e=\nu_2(3u-31),$$

with $\epsilon=-1$ allowed only for $e>1$. At $u=95$ the normal word
$C$ has exponents $(1,1,1,1,1,4)$. The return $Q_0$ has exponents

$$(1,1,1,1,1,4,2,2,3,3,1,1,2,1,1,2,1,1,1,2,2),$$

with reversals at positions $6,9,16$ (positions start at one).
Both return to $u=95$ with their literal difference valuations.
The ordinary return of $Q_0$ is

$$Y\longmapsto\frac{3^{21}Y+3694656819565}{2^{34}}.$$

Consequently, with $Z=Y+95$,

$$p=729,\ q=512,\ r=10460353203,\ s=17179869184,\qquad
J=4333010837760.$$

All these identities are regenerated from the edge words in the evidence.
Here $p>q$, $s>r$ and $pr<qs$.

Since $3^{12}>2^{19}$, $a>t\log_2 3$ implies $m<3n/2$ and
$t<30n$. Thus (1) and L328 imply

$$3^{21n}<720J(30n)^{133/10}.$$

The integer comparison $3^{1050}>(720J)^{10}150^{133}$ excludes
$n=5$. The inequality $3^{210}>2^{133}$ makes the exclusion persist
for every $n\ge5$. For $1\le n\le4$, the possible $m$ are respectively
$\{1\},\{1,2\},\{1,2,3,4\},\{1,2,3,4,5\}$.
All twelve pairs fail $D\mid JT_n$, by direct integer remainders.
When $m=0$, every repetition has the same nonintegral fixed point
$Z=J/(s-r)$.

This proves the complete grouped-family exclusion on this control.
For $m=139,n=99$, an earlier positive rational source already fails the
elementary divisor size test: $D$ has 4609 bits whereas
$J(p^{139}-q^{139})$ has 1364 bits.

The control has forcing 31, which does not divide $2^1-1$.
It supplies no unit-forcing source or height exclusion. In particular the
argument is not a forcing-equivariant exclusion of every positive cycle.
