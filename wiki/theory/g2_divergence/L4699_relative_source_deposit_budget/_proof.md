---
name: theory/g2_divergence/L4699_relative_source_deposit_budget/_proof
title: Relative costs and primitive source transport
desc: The pre-step even-deposit recurrence yields an exact product, a conditional remaining-deposit budget and the full primitive original center.
tags: []
sources: []
created: 2026-10-28T10:24:00Z
updated: 2026-10-28T10:24:00Z
---

# Relative costs and primitive source transport

This is an author-recorded proof of
[[theory/g2_divergence/L4699_relative_source_deposit_budget/_index|the stated conditional budget and original-center identities]].

## Product and budget

For an actual source bit eta_t, set Y_t=y_t+1. Its native recurrence is

    2Y_(t+1)=3^eta_t Y_t+(1-eta_t).

Thus L_y(t) is nondecreasing, with increment 1/P_y(t) on a source even
step and zero on an odd step. On the stated cofinal cuts,

    L_y(t_(j+1))=L_y(t_j)(1+z_j),
    A_j>=0, z_j>=0.

Boundedness of this positive product is equivalent to convergence of
sum log(1+z_j). This is equivalent to sum z_j<infinity: one direction
uses log(1+z)<=z; in the other z_j tends to zero and
log(1+z_j)>=z_j/2 eventually. Monotonicity of L_y handles every clock
between the cofinal cuts.

For a summable nonnegative majorant e_j, all the tail products Q_j are
finite, at least one, and Q_j=(1+e_j)Q_(j+1). Therefore

    A_j+V_(j+1)/G_j
      =Y_j[(1+z_j)Q_(j+1)-1]
      <=Y_j[(1+e_j)Q_(j+1)-1]=V_j.

The source is unchanged, and no comparison-slope monotonicity is used.
Taking e_j=z_j merely restates the finite-completion condition; it does
not prove that condition from a separate input hypothesis.

If an ordinary positive deterministic orbit does not tend to infinity,
it visits some bounded set infinitely often, repeats a value and becomes
periodic. A positive shortcut cycle contains an even step: the all-odd
map strictly increases every positive value. Over a cycle the deposit is
positive, so its homogeneous gain G is less than one. At repeated cycle
cuts L_y increases by the factor 1/G>1 and cannot have a finite limit.
This proves that finite completion forces divergence.

At the level of abstract positive sequences, z_j=1/(j+1)^2 has finite
product but no geometric completion-tail bound: the product tail minus
one is at least the sum of the next j terms, hence at least
j/(2j+1)^2. This is not a constructed Collatz source and does not
prove strictness inside the class of actual original pairs.

## The primitive original center

Assume m=(129n-239)/256 is positive integral. Substitution into the
actual source affine word gives

    n Vraw+Uraw=2^(t+8)(y_t+1),
    Vraw=129*3^ell,
    Uraw=-239*3^ell+256(B_t+2^t).

Vraw is odd, so gcd(Vraw,Uraw)=gcd(Vraw,y_t+1). Dividing by this
full gcd g, including any factor 43, makes U,V primitive. Since g is
odd and divides y_t+1, the original contact identity becomes

    nV+U=2^(t+8+d(y_t))h,
    h=oddpart(y_t+1)/g.

Dividing instead by Vraw gives the exact ratio

    kappa_t=U/V=(256/129)L_y(t)-n,
    kappa_0=17/129.

On an odd step B_(t+1)=3B_t+2^t and ell increases by one; both raw
coordinates triple. Also y_(t+1)+1=3(y_t+1)/2, so g triples and
the primitive pair and h are unchanged. On an even step B and ell
are unchanged, Vraw is fixed, and Uraw increases by 256*2^t. Hence

    kappa_(t+1)-kappa_t=(256/129)/P_y(t)

on even steps and is zero on odd steps. In particular U is positive.
These identities do not assert that the separate input word follows
this center through a complete negative guard. They also do not bound
the total increase of kappa: doing so is exactly bounding L_y.

## Controls and the ordinary-integer premise

For multiplier p and sign sigma the native coordinate is
Z=(p-2)y+sigma, and 2Z_next=p^eta Z+sigma(1-eta).
The ordinary-integer premise enters the periodicity argument above.
The positive-cost product argument also applies in other native maps
when its hypotheses hold; it supplies no ternary separation by itself.

The positive ternary cycle through 1 has relative cost per period 1/3.
The positive quinary cycles through 1,13,17 have respective costs
7/25,3/125,3/125. Repetition is not summable. The signed ternary
cycles through 5 and 17 instead have costs -1/9 and -139/2187, so
the nonnegative-deposit premise fails. Its fixed point 1 has Z=0 and
no relative ratio is formed. Thus no native cycle is accidentally
excluded. Ternary-specific source selection remains a separate task.
