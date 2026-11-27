---
name: theory/g0_cycles/L2540_two_level_window_descent/_proof
desc: "A positive two-shift polynomial produces a power-of-two forcing vector; window differences prove positive target exponents and denominator intersection proves ordinary inheritance."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:52:42Z
---

# theory/g0_cycles/L2540_two_level_window_descent/_proof

Use cyclic indices and the weighted shift
$(Hv)_i=2^{a_i}v_{i+1}$. Then $H^K=2^A I$ and the actual source
equations are $(H-3I)x=\mathbf1$.
For a rational polynomial f, commutation gives

$$
(H-3I)f(H)x=f(H)\mathbf1.
$$

If $v=f(H)\mathbf1$ has entries $2^{r_i}$, put
$y_i=(f(H)x)_i/2^{r_i}$. The preceding equation is precisely

$$
2^{a_i+r_{i+1}-r_i}y_{i+1}=3y_i+1.                    \tag{1}
$$

Its last row is included. Positive target exponents make this the
unique literal cycle of the target word: the standard cyclic
numerators are odd, so the valuations in (1) are exact.

Now write the window total as
$E_i=\sum_{j=0}^{h-1}a_{i+j}=u+d\epsilon_i$ and set

$$
c_0=\frac{2^d-2^z}{2^d-1},\qquad
c_h=\frac{2^z-1}{2^u(2^d-1)},\qquad f(t)=c_0+c_h t^h.
$$

Both coefficients are positive. Direct substitution gives
$c_0+c_h2^{E_i}=1$ at the lower level and $2^z$ at the upper level.
Thus $v_i=2^{z\epsilon_i}$, as required. Window differences give

$$
a_{i+h}-a_i=d(\epsilon_{i+1}-\epsilon_i),\qquad
b_i=a_i+z(\epsilon_{i+1}-\epsilon_i).
$$

Only a downward window transition could threaten positivity.
There $a_i=a_{i+h}+d\ge d+1$, so
$b_i\ge d+1-z\ge2$. At all other transitions $b_i\ge1$.
The total exponent sum is still A.

The target is the positive weighted average

$$
y_i=\frac{c_0x_i+c_h2^{E_i}x_{i+h}}{c_0+c_h2^{E_i}}.   \tag{2}
$$

Distinct phases of a primitive literal cycle have distinct values:
an equality would repeat its deterministic odd orbit sooner. Since
$0<h<K$, the two terms in (2) are distinct. Every $y_i$ is therefore
strictly between the global source minimum and maximum.

Let s be the least common multiple of the reduced coefficient
denominators, and q the source reduced denominator. Formula (2)
places each target denominator among divisors of $2^{r_i}s q$.
Literal closure also places it among divisors of D. Since D is odd
and $q\mid D$, the condition $\gcd(s,D)=1$ forces the target
denominator to divide q. This proves full conductor inheritance,
including every prime power. When $d=2$, necessarily $z=1$ and
the only possible odd coefficient denominator is 3. Since
$D=2^A-3^K$ is coprime to 3, the condition is automatic.

For a nontrivial ordinary source the minimum is at least 3.
The target has larger minimum, is therefore nontrivial, and its
primitive period is at most K. Strictly smaller maximum gives
lower original primitive rank. Thus no globally least hypothetical
ordinary nontrivial source has the specified gap-two window.

This proof also explains the controls. The positivity and literal
equations work natively for another odd multiplier, but
$D=2^A-m^K$ can share a coefficient denominator. On the ordinary
$5x+1$ word 133, $D=3$ and the gap-two mixture has conductor 3
and maximum $97/3<43$. On 115 the gap-four, $z=2$ mixture has
reduced coefficient denominator 10, coprime to D, and reaches 133
ordinarily. For $(1^9,4,4,4)$ in the $3x+1$ map, the gap-three,
$z=1$ mixture changes conductor $223673$ to $7\cdot223673$.
The condition cannot be replaced by a radical-free or even-even
shortcut. No window-coverage statement is proved.
