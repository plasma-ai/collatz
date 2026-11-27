---
name: theory/g2_divergence/L10258_binary_run_precision_and_repetition/_proof
title: Proof of L10258
desc: |
  Binary run precision, complete content and repeated directions with all hypotheses and limitations.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of L10258

***

**Verification.** Complete author argument. The executable checks test the
finite witnesses and algebraic interfaces; they confer no independent standing.


Subtract consecutive macro equations to obtain the exact identity

    128D_(i+1)=243D_i+c_(i+1)-c_i.                 (1)

If c stays unchanged, v2(D) decreases by seven and v3(D) increases by
five. At a switch the deposit difference is plus or minus 36. Integrality
of D_(i+1) then forces v2(D_i)=2. The ternary orders of 243D_i and
the deposit difference are unequal, respectively at least five and exactly
two, so v3(D_(i+1))=2.

An infinite constant tail would require the fixed positive integer D_i to
be divisible by 128^h for every h. Thus each run terminates. Iterating the
valuation identities up to its actual terminating switch gives

    v2(D_i)=2+7(h_i-1), nu_i=7(i+h_i)+3.

Starting just after a switch gives v3(D_i)=2+5a at run age a. These
are clocks of one actual run; they are not independent bonuses to maximize
on different rows.

By [[theory/g2_divergence/L10257_synchronized_binary_paid_sections/_index|the exact synchronized formula]],

    A_i,r=3^r(230*3^q+c_i), q=5i-r>0.

Both allowed c_i are prime to 3, so v3(A_i,r)=r. Factoring
D_i=2^v3^w u proves the complete-content formula. In particular, with
G=gcd(u,230*3^q+c_i), the primitive evaluation has odd part
3^(w-min(r,w))*u/G. The elementary bound
|f(z)|<=z*norm1(f), z=n+1, yields

    Q_i,r <= z*3^(min(r,w)-w)*G/u.                  (2)

The original-height equality in L10257 remains stronger information than
this necessary upper bound. Equation (2) is not a lower bound for a selector.

When c_(i+1)=c_i, equation (1) gives D_(i+1)=243D_i/128.
Direct substitution in L10257 at r'=r+5 gives

    A_(i+1,r+5)=243A_i,r,
    E_(i+1)=243E_i,
    B_(i+1,r+5)=243B_i,r.

Complete content therefore multiplies by 243. Primitive division removes
exactly the same factor from both coordinates; the original source has
not moved. The primitive vector, its nonzero value, precision and quality
are identical. An actual first-return representation of that direction at
the new anchor can nevertheless have a different coefficient price.

Finally at fixed i, E_i is fixed and

    (A_i,s-A_i,r, B_i,s-B_i,r)
      =c_i(3^s-3^r)(1,-n).

The extra direction has zero evaluation at the same source. A paid
difference can therefore lose both the genuine odd initial root and the
required nonzero first failure; its zero value must not be assigned an
infinite precision. The retained paid-pencil example verifies this directly.
The identities do not prove that every other signed combination is ineffective.
