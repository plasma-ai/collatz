---
name: theory/g0_cycles/L2076_projective_odd_period_rigidity/_proof
desc: "Proof of L2076: For a fixed exponent itinerary, every primitive odd-reversal integer cycle has exactly the projective modular period."
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:00:00Z
---

# theory/g0_cycles/L2076_projective_odd_period_rigidity/_proof

***

Write an odd cycle's length as $m\ell$. Multiplying the recurrences
modulo $d$ and using the unit starting numerator gives
$\tau^m=-1$. Hence the least projective order $n$ divides $m$,
$\tau^n=-1$, and the ordinary multiplicative order is $2n$.
For completeness, the existence of a power equal to $-1$ means that
the cyclic subgroup has even order and its unique element of order two
is $-1$; its first power in $\{1,-1\}$ is therefore that element.

Compare the given cycle to its shift by $n\ell$. There is a unique
$\sigma_i\in\{1,-1\}$ with

$$r_i\equiv\sigma_i r_{i+n\ell}\pmod d.$$

Existence follows from the modular multiplier over $n$ full exponent
periods and the intervening signs. Uniqueness uses that $r_i$ is a
unit and $d>1$ is odd. Since both numerators are odd,

$$z_i=\frac{r_i-\sigma_i r_{i+n\ell}}{2d}\in\mathbb Z.$$

Reducing the next recurrence modulo $d$ gives
$\sigma_{i+1}=\epsilon_i\epsilon_{i+n\ell}\sigma_i$.
Subtract the two recurrences, divide by $2d$, and put
$b_i=(1-\sigma_i)/2$. Then

$$z_{i+1}=\epsilon_i\frac{3z_i-b_i}{2^{f_i}},
\qquad b_i\in\{0,1\}. \tag{1}$$

For a nonzero integer $z$, both $3z$ and $3z-1$ have the sign of $z$.
If all $z_i$ were nonzero, multiplying their signs around (1) would
give $1=\prod_i\epsilon_i=-1$. Some $z_i$ is therefore zero.
At such a phase, $b_i=1$ would make
$z_{i+1}=-\epsilon_i/2^{f_i}$ nonintegral. Thus $b_i=0$,
$\sigma_i=1$ and $z_{i+1}=0$. Propagating around the cycle shows that
all $z_i$ vanish and all $\sigma_i=1$.

The shift by $n\ell$ is consequently an actual period of the state
sequence. Its signs also agree, since the numerator $3r_i-d$ is
nonzero and the next state determines its sign. Primitivity and
$n\mid m$ imply $m=n$.

Now compare two odd cycles meeting the same projective residue at a
fixed phase. Both have length $n\ell$. Propagate $\sigma$ between the
two cycles and repeat (1) over this common length. The same argument
makes the two cycles coincide. At a fixed phase multiplication by
$\tau$ on projective unit residues has all orbit lengths $n$:
a unit residue can return only when $\tau^j=\pm1$. There are
$\phi(d)/2$ such residues. Thus there are at most
$\phi(d)/(2n)$ odd cycles, and at most $\ell\phi(d)/2$ vertices
on all of them.

For $d=1$, every nonzero odd integer $r$ has the same sign as $3r-1$.
An odd product of reversal signs cannot close a cycle, proving the
remaining assertion.

## Scope, integer use and controls

The decisive input is $z_i\in\mathbb Z$. For rational $0<z<1/3$,
$3z-1$ changes sign, so the proof is not a rational-minimum argument.
With any odd multiplier $a\ge3$ and $\gcd(a,d)=1$, the same proof
uses $az-b$ and $\tau=2^A a^{-\ell}$. It is therefore a structural
period theorem, not a multiplier-specific exclusion.

The scalar word $(2)$ with $d=25$ has the odd cycle $(7,-1)$,
of two scalar periods. With $d=337$ it has distinct odd cycles
$(-121,175,47,-49)$ and $(7,79,-25,103)$, each of four scalar
periods. These satisfy the theorem; neither a single scalar period
nor uniqueness of the entire odd cycle is asserted.
For every $m\ge1$,

$$d=4^m+3^m,\qquad r_i=2\,3^i4^{m-i}-d\quad(0\le i<m)$$

gives a literal exponent-two cycle with only its last edge reversed.
Its projective period is $m$: for $j<m$,
$0<4^j+3^j<d$ and $0<4^j-3^j<d$, so neither modular sign can
occur earlier.

If $d\mid2^H-1$, the theorem bounds the number of scalar periods by

$$n\le\frac{\phi(d)}2\le\frac{d-1}2<2^{H-1}.$$

This only bounds primitive signed cycles over a fixed exponent word.
Odd repeated traversals give no new source. The theorem does not
bound the primitive exponent word's length. The family in
[[theory/g0_cycles/L2077_varying_primitive_itinerary/_index|L2077 isolates that omitted hypothesis]]
shows why a denominator-only extension cannot be inferred.
