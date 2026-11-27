---
name: research/spine_potential/g1_tower_kill_l527/branching_specialization/coupled_theta
title: "Coupled theta auxiliaries and their paid failures"
desc: "A genuinely coupled Gaussian auxiliary, its exact degree/contact budget, and the limited scope of tested cyclotomic, trace, difference and product repairs."
tags: []
sources: []
created: 2026-10-28T02:49:22Z
updated: 2026-10-28T02:49:22Z
---

# Coupled theta auxiliaries and their paid failures

***

These calculations test the growing-coupling mechanism before any
specialized-value independence premise is used. They provide explicit
auxiliaries beyond constant-tail truncation, but not the desired cofinal
bank exclusion. The [[research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/_index|exact evidence]]
recomputes the finite tests. Their failure does not close other couplings.

## Simultaneous Gaussian cancellation

For the period-two word, put $X=q^3$, $Y=4q^2$,
$U=\Theta(X,Y)$, $V=\Theta(X,XY)$, with
$\Theta(X,Y)=\sum_{n\ge0}X^{n^2}Y^n$ and $K=U+2q^2V$.
For even $m=2s\le r$, choose

$$A(Y)=\sum_{j=0}^m(-1)^jX^{(2r+1)j-j(j-1)/2}
 {m\brack j}_X Y^j.$$

The finite Gaussian product identity gives

$$\sum_j A_jX^{j^2}t^j=\prod_{h=1}^m(1-X^{2r+1+h}t).$$

For $U$ the cancellation arguments are $t=X^{-2n}$; for $V$ they
are $t=X^{-(2n+1)}$. Both residuals vanish when $r<n\le r+s$.
With $B_0=[AU]_{\le r}$ and $B_1=[AV]_{\le r}$, use the single form
$AK-(B_0+2q^2B_1)$. All branches share this actual denominator.

After specialization, its exact largest $q$-degree is

$$L=3r^2+3m(m+1)/2+5r+2.$$

The first surviving $U$ term has exact dyadic order

$$T=3(r^2+rm-m^2/4+2r+m/2+1)+4(r+m/2+1).$$

The $V$ residual has larger valuation, so it cannot cancel that term.
The leading optimum of $T/L$ is $(1+\sqrt{17})/4<\log_23$, attained
at $m/r=(\sqrt{17}-3)/2$. This displayed construction therefore lacks
a surplus at the literal $3^L$ scale; its nonzero $A_0$ alone already
contributes that scale. Finite primitive image tests at
$(r,m)=(12,6),(24,14),(40,22),(64,36)$ also fail the height budget.
An asymptotic upper bound on arbitrary accidental specialized gcds is
not proved, so this is not an impossibility theorem for every normalization.

## Cyclotomic and shift repairs

The multiplicity of $\Phi_d(X)$ in ${m\brack j}_X$ is
$\lfloor m/d\rfloor-\lfloor j/d\rfloor-\lfloor(m-j)/d\rfloor$.
If $m=kd+r_d$, exactly $(k+1)(r_d+1)$ coefficients lack that factor.
For a fixed number $C$ of exceptions, the condition
$(k+1)(r_d+1)\le C$ leaves $O_C(1)$ possible factors, of total degree
$O_C(m)$. Such structural factors cannot supply a quadratic saving.
This does not bound accidental image gcds.

The filters $\prod_{t=0}^{h-1}(E_r-X^{2t})$ and the corresponding
high-index filters were tested at $(r,m)=(12,6),(20,12),(32,18)$, with
all $0\le h\le\min(m,\lfloor r/2\rfloor)$ in both families. The 70
full polynomial tests divide common monomials, pay every filter weight,
clear all denominators and remove the full image content. Every row has
negative paid surplus; none improves its unfiltered contact/cost ratio.
Exact logarithm intervals certify the comparison. This rules out this
finite filter box, not arbitrary shifted auxiliary combinations.

## Conjugate trace and the extra-value gap

Let $\xi^4=q$, $Z=\xi^3$, $W=2q$, $\vartheta=\Theta(Z,W)$ and
$\tau(\xi)=-\xi$. Separating even and odd indices gives

$$K=\frac{(1+\xi)\vartheta+(1-\xi)\tau(\vartheta)}2.$$

For $E=A\vartheta-B$, trace elimination is exactly

$$A\tau(A)K-\frac{(1+\xi)\tau(A)B+(1-\xi)A\tau(B)}2
 =\frac{(1+\xi)\tau(A)E+(1-\xi)A\tau(E)}2.$$

The coefficients lie in $\mathbb Q(\xi^2)$. Its two rational coordinates
have valuation classes differing by one half, so their separate forms
inherit the resulting valuation bounds without cancelling each other.
The tests at $(r,m)=(6,4),(12,8),(24,16),(36,24)$ clear these coordinate
denominators and the full image gcd, and fail the paid image budget.
This is a failure of this explicit trace family, not a universal theorem
charging every nonlinear system its branch count.

Direct convolution also gives

$$\Theta(Z,W)\Theta(Z,-W)=\sum_{n\ge0}(-1)^nZ^{2n^2}W^{2n}
 \left(1+2\sum_{k=1}^n(-1)^kZ^{2k^2}\right).$$

Odd coefficients cancel; recentering the even coefficient at $j=n$
proves the formula. The growing finite sum is an extra value, not a
constant norm of the original bank. Knowledge of $K=U+2q^2V$ alone
does not eliminate $V$ from $UV$.

Andrews–Warnaar, *The product of partial theta functions*, Theorem 1.1,
[DOI 10.1016/j.aam.2005.12.003](https://doi.org/10.1016/j.aam.2005.12.003),
is a comparison for $UV$ under $Q=X^2$, $a=-XY$, $b=-X^2Y$.
The [author-posted typeset text](https://georgeandrews1.github.io/pdf/255x.pdf)
is marked article in press; no unproved conclusion from it is used as a
premise here. Its displayed product denominator has no extra
$(ab;Q)_n$. The modular specialization agrees at 120, 240 and 480 bits.
Each summand after the common product has valuation $6n$, whereas literal
finite-product denominator degrees grow quadratically. Direct $UV$ Padé
tests at total orders 16, 24, 32 and 48 also fail, with the zero-degree
denominator best on the tested even-degree grids. Any useful repair must
both eliminate the additional value and pay the resulting height.

The finite identities do not imply a transcendence measure or a
specialization theorem. The live replacement is the
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/short_relations|complete-source integer relation]],
whose exact distinguished-coordinate gap remains visible.
