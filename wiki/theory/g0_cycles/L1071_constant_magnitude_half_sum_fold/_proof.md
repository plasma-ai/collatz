---
name: theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/_proof
desc: "Literal barycentric folding, the denominator intersection, and the exact boundary at changing half discrepancies."
tags: []
sources: []
created: 2026-10-24T22:17:44Z
updated: 2026-10-24T22:42:19Z
---

# theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/_proof

***

All indices of the original word are cyclic modulo $2t$. Write
$f_k=e_{k+t}$, $s_k=x_k+2^{h_k}x_{k+t}$ and $q_k=1+2^{h_k}$.
The original equations give

$$
h_{k+1}-h_k=f_k-e_k,\qquad
2^{e_k}s_{k+1}=3s_k+q_k.
$$

Also $h_{k+t}=-h_k$ and $s_{k+t}=2^{-h_k}s_k$. Consequently
$z_k=s_k/q_k$ always satisfies $z_{k+t}=z_k$ and

$$
2^{e_k}\frac{q_{k+1}}{q_k}z_{k+1}=3z_k+1.                 \tag{1}
$$

If $h_k,h_{k+1}\in\{H,-H\}$, then

$$
\frac{q_{k+1}}{q_k}=2^{(h_{k+1}-h_k)/2}.
$$

The difference $f_k-e_k$ is $0$ or $\pm2H$. Thus
$v_k=(e_k+f_k)/2$ is a positive integer, and (1) becomes the
literal odd-step equation $2^{v_k}z_{k+1}=3z_k+1$. Summing
$v_k$ over $0\le k<t$ gives $a$. Periodic closure of this
literal word gives $z_0=\rho(v)/D$, with $D=2^a-3^t$; the
same holds at every rotation. In particular the reduced denominator
of each $z_k$ divides $D$.

Now consume full integrality of the original orbit. All its $x_k$
are positive odd integers. If $h_k=H$, then

$$
z_k=\frac{x_k+2^Hx_{k+t}}{2^H+1};
$$

if $h_k=-H$, interchange the two numerator weights. In either case
the numerator is an odd positive integer. The reduced denominator
also divides $2^H+1$. Coprimality with $D$ forces denominator
one. Since $2^H+1$ is odd, $z_k$ is odd, so its displayed valuation
$v_k$ is exact. These are values of one literal positive integer
orbit, not merely a smaller factor or a generalized forcing system.

The two coefficients in $z_k$ are strictly positive and sum to one.
If $z_k=1$, both positive odd inputs equal 1. The original deterministic
orbit then consists of 1 at every odd phase. Therefore a nontrivial
source yields a nontrivial target of primitive odd period at most
$t<2t$. For a primitive source presentation, this is already a
strict primitive-period decrease.

The same strictness holds for a repeated presentation. Let $p$ be
the source's primitive odd period and write $2t=dp$. If $d$ were
even, a half word would consist of whole primitive periods and every
$h_k$ would be zero, contrary to $H\ge1$. Thus $d$ is odd,
$p=2s$ is even and $t\equiv s\pmod p$. The source word and
states are $p$-periodic, so $h_{k+s}=h_{k+t}=-h_k$ and
$x_{k+s}=x_{k+t}$. The normalized half sum consequently satisfies
$z_{k+s}=z_k$, and its target exponents are $s$-periodic too.
Its primitive odd period is therefore at most $s=p/2<p$,
even when the displayed $t$ exceeds $p$.

Applying this to a hypothetical nontrivial cycle of globally least
odd period proves the last assertion. No claim that the target
retains the constant-discrepancy hypothesis is needed for that
minimal-period consequence.

For completeness, at a cut with $h=H$ put $q=2^H+1$ and
$R=x-2^Hy$. The inverse coordinates are

$$
x=\frac{qz+R}{2},\qquad y=\frac{qz-R}{2^{H+1}}.
$$

For integral $z,R$, these are odd integers exactly when
$qz+R\equiv2\pmod4$ and
$qz-R\equiv2^{H+1}\pmod{2^{H+2}}$; both are positive exactly
when $|R|<qz$. Thus the fold's lift conditions remain explicit.
The forward argument already supplies these conditions from the
same original orbit, and does not assume that an arbitrary target
has a lift. The positivity argument above excludes a nontrivial
lift of 1 independently of these congruences.

Without the gcd hypothesis, the valid denominator conclusion is only
that the target denominator divides $\gcd(D,2^H+1)$. For $H=1,3$
that gcd is one, because $3\nmid D$.

## Exact scope of the normalization

For any integral $h$,

$$
q(h)=1+2^h=2^{\min(h,0)}(1+2^{|h|}).
$$

Its odd part is $1+2^{|h|}$ when $h\ne0$, and is 1 when
$h=0$. These odd parts are distinct for distinct $|h|$. Thus
$q(h')/q(h)$ is a power of two if and only if $|h'|=|h|$.
Since every $z_{k+1}$ is positive, equation (1) can be a literal
single odd step only under this condition. The unmodified weighted
average therefore gives a literal one-step fold at every phase
exactly when $|h_k|$ is constant. This limitation concerns this
normalization, not all conditional integer operations or operations
which change the phase itinerary.

## Controls

The negative $3x+1$ primitive controls through $-1,-5,-17$ have
totals $(K,A)=(1,1),(2,3),(7,11)$. The positive $3x-1$ controls
through 5 and 17 have the corresponding last two totals. The
$5x+1$ primitive cycles through 13 and 17 both have $(K,A)=(3,7)$.
None has the even-even totals of this statement. An even-even
repetition of these words has half-shift discrepancy zero, so fails
$H\ge1$. The folding algebra itself works with another multiplier
and additive constant, with its corresponding conductor. It asserts
a reduction under its hypotheses, not that those other maps lack cycles.

The step excluding nontrivial lifts of 1 specifically uses positivity
of the original integers and the constant $+1$ map with fixed odd
point 1. It is not applied to negative cycles or to the other maps.
