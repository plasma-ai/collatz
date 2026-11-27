---
name: research/g0_cycles/integral_conductor_systems/controls
desc: "Finite transfer guards from the full-order height-37 construction, three rational half-cells, padded folds and two ordinary affine blocks."
tags: []
sources: []
created: 2026-10-26T10:32:49Z
updated: 2026-10-26T10:32:49Z
---

# research/g0_cycles/integral_conductor_systems/controls

***

## Full-order height-37 word

The full-order construction in
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/controls|the
sum-fold controls]] specifies an enormous word by a mechanical reversal
schedule. The exact parameters and the Euclidean product recursion are
retained in `evidence/util/h37.py`. They describe a word of length $2t$
and sum $2a$, with half conductors $D=2^a-3^t$ and $M=2^a+3^t$.

The finite transfer window consists of the first 4200 positions of each
pass and the last position of each pass. Among them there are exactly
571268 ordered legal one-unit transfers. For every prime below 20000
dividing $D$ or $M$, the program computes the source residue and the
changed residue from exact compressed products and prefix tail sums.
For example 33609 transfers pass the residue test at 17, and 929 pass
at 613. No transfer in this window passes all tested $M$ primes, or all
tested $D$ and $M$ primes.

These are finite observations. Changing a tested prime residue is possible;
it does not follow that arbitrary residue repairs are independent, that
one word passes every conductor factor, or that a source-dependent prime
selector cannot exist. The word itself is a rational control, not a
hypothetical ordinary integer cycle.

## Three primitive half-cell witnesses and padded folds

The exact words in `evidence/util/small_controls.py` are the rational
half-cell controls $(t,a)=(10,16),(9,15),(23,37)$ used in
[[research/g0_cycles/coupled_height_excursions/diagnostics|the coupled
excursion diagnostics]]. Their full totals are $(2t,2a)$.
They are $M$-integral and $D$-nonintegral. Exhausting their legal one-unit
transfer neighborhoods gives respectively 152, 136 and 1035 words; no
neighbor is $D$-integral or $M$-integral. The largest full-conductor gcds
among these neighbors are respectively 65, 413 and 707.

The same program checks the existing
[[theory/g0_cycles/L1077_padded_excursion_integer_descent/_index|L1077
padded identity]]. For

$$
P=(u,4,1,z,B,7),\quad Q=(u+1,3,1,z,B,1),\quad
v=(u,3,3,z-1,B,4),
$$

one has $\rho(P)+8\rho(Q)=9\rho(v)$. Its declared ranges are
$1\le u\le4$, $2\le z\le5$, and
$B\in\{(),(1),(2),(1,2),(2,1,1),(1,1,3,2)\}$, restricted to positive
short conductor. The 144 legal coupled transfers inside the two copies
of $B$ preserve that identity. This is a finite check of an existing
conditional descent, not an unrestricted selection theorem.

## Ordinary affine blocks and the exact telescoping numerator

Let $A(Y)=(aY+c)/d$ and $B(Y)=(bY+c')/d'$, with positive integer
coefficients, $d\ne a$, $d'\ne b$ and positive integers $k,\ell$.
For nonzero $\Delta_Y=d^k d'^\ell-a^k b^\ell$, the fixed point of
$B^\ell A^k$ has numerator

$$
N=b^\ell c\frac{d^k-a^k}{d-a}
  +d^k c'\frac{d'^\ell-b^\ell}{d'-b}.
$$

Its denominator before cancellation is $\Delta_Y$.
Multiplication by $(d-a)(d'-b)$ and reduction using
$d^k d'^\ell\equiv a^k b^\ell\pmod{\Delta_Y}$ gives

$$
N(d-a)(d'-b)\equiv
b^\ell(d^k-a^k)\kappa\pmod{\Delta_Y},\qquad
\kappa=c(d'-b)-c'(d-a).
$$

For the concrete ordinary blocks
$(a,c,d)=(3^{12},607537,2^{17})$ and
$(b,c',d')=(3^{10},70025,2^{16})$, the constant is
$\kappa=31976931744$. The program `evidence/util/macro_control.py`
checks all 198 pairs with $1\le k\le5$, $1\le\ell<120$,
$k+\ell$ odd and $\Delta_Y>0$. Direct affine iteration verifies the
fixed point; each has
$0<|(d^k-a^k)\kappa|<\Delta_Y$ and is nonintegral. The implication
uses $\gcd(b,\Delta_Y)=1$. These finite tests give no bound for
arbitrary numbers of alternating macro runs. The full ordinary-block
compatibility problem belongs to
[[research/g0_cycles/coupled_height_excursions/_index|the coupled
excursion argument]].
