---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/restricted_mahler_candidates
desc: |
  Unconsumed repair sketches for the identity-gauge Mahler alternative:
  lacunary specialization, formal weight rigidity, and nonvanishing for
  finite sums of convergent algebraic-coefficient components. The exact
  AF consumer and auxiliary-ring audits remain open.
tags: []
sources: []
created: 2026-10-20T02:50:00Z
updated: 2026-10-20T02:50:00Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/restricted_mahler_candidates

These are provisional author arguments for the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/mahler_import|unfinished
Mahler import]], not inputs to
[[theory/g1_tower/L765_perron_schedule_seed_transcendence/_index|L765's
proposed direct value argument]]. Its functional part survives, but
the required exact-unit arithmetic replacement remains unproved after
the general analytic source inference fails. The stronger
objects below would matter only to a separate lifting proof.

## Lacunary specialization and the auxiliary ring

Use the matrix M, exponent rows q_j, and Perron eigenvector v of L765.
For any positive integer column b, the exponents m_j=q_j b have
m_j=C_b rho^j+o(rho^j), with C_b>0. Their consecutive differences
tend to infinity. Thus G(t^b)=sum_j t^{m_j} has an infinite tail
of isolated coefficients separated by arbitrarily long zero intervals.

A proposed algebraic relation P(x,G(x))=0 can be specialized by
x_i=t^{b_i}, choosing b so that the finitely many x-monomials of P
have distinct weights. This preserves a nonzero polynomial relation.
An algebraic one-variable series in characteristic zero is D-finite:
its derivatives lie in a finite-dimensional extension of K(t).
A cleared differential equation yields a polynomial-coefficient
recurrence of fixed width. Once its forward coefficient is nonzero,
a sufficiently late zero interval forces an eventually zero tail,
contrary to the displayed support. Before using this argument as a
lemma, the coefficient recurrence and its initial-index exception
must be written explicitly.

The suggested next implication is algebraic independence of G(x)
and G(y) in disjoint blocks, by successively expanding a polynomial
relation in the two sets of variables. That implication also needs
a complete coefficient argument. If supplied, it would identify
K[z,F_1,F_2] with a polynomial ring K[z,U,V]. The ideal generated
by z then has multiplicative lowest-degree order. This is a possible
repair for the specific auxiliary ring; it does not justify the
general prime-ideal assertion refuted by the cusp example.

## Formal rigidity

Put omega=(v,sqrt(2)v). Its entries are positive and rationally
independent: Q(rho) has degree five and contains no quadratic
subfield. Also T omega=rho omega. Every nonzero formal series has
a unique least-weight monomial, because bounded-weight supports
are finite. Its weight defines a multiplicative valuation, extended
to fractions, with

```text
val_omega(h(T^e z))=rho^e val_omega(h).
```

This gives the following proposed rigidity argument for e>=1 and
constants a,b: if h(T^e z)=a h(z)+b in that fraction field, h is
constant. For a=0 use injectivity. For a nonzero and nonzero weight,
comparison of the two weights gives a contradiction (a positive
weight first forces b=0). At weight zero, rational independence
makes the leading numerator and denominator monomials equal.
Subtract their coefficient ratio c; the remaining fraction either
vanishes or has positive weight. Leading coefficients give c=ac+b,
and the homogeneous equation rules out the latter case. The real
weight here concerns exponents, not the norm of C_2 coefficients.

## A restricted convergent-component class

Let A_2 be the ring of convergent C_2 power series with algebraic
coefficients, and define B_2 to consist of finite sums a_i f_i,
where a_i is in C_2 and each f_i belongs to A_2. Every component
must converge. A finite coefficient span alone does not suffice,
as the counterexample in the import account shows. Finite sums,
products and substitution by T preserve B_2.

[[../library/corvaja_zannier_2005_ens/theorem_3|Corvaja–Zannier's
algebraic-coefficient zero-set theorem]] is the proposed arithmetic
input for the base case. Its needed exact-unit zero-set conclusion
must be justified independently of the failed general near-unit
inference described in the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/source_audit|source audit]].
Conditional on that input, L765's height/contraction estimates and
proper-coset calculation imply that a nonzero A_2 series has only
finitely many zeros on this orbit: an infinite zero subsequence would
give a finite coset cover and vanishing on the full torus. The
common-scale counterexample does not itself refute this exact-unit
input.

For a nonzero sum F=sum_{i=1}^t a_i f_i, choose the a_i linearly
independent over Qbar and remove zero components. Suppose F vanishes
on an orbit tail. Then the same is true of

```text
H(z)=sum_{i<t} a_i (f_i(z)f_t(Tz)-f_i(Tz)f_t(z)).
```

Induction on t would force H=0 as a series. Independence of the
coefficients forces each bracket to vanish. The rigidity argument
then makes each f_i/f_t constant, and comparison of algebraic
coefficients makes that constant algebraic. This contradicts the
algebraic-coefficient base case for the original nonzero F.

There is a parallel proposed induction for Psi(k,z) in B_2[k].
With degree d and leading coefficient f_d, form

```text
Xi(k,z)=Psi(k+1,Tz)f_d(z)-Psi(k,z)f_d(Tz).
```

Its degree in k is smaller. If it vanished on a tail, induction
would make Xi identically zero. For d>0, the next coefficient gives
u(Tz)=u(z)-d for u=f_(d-1)/f_d, contradicting rigidity.
Degree zero is the preceding component argument. These sketches
concern nonvanishing infinitely often for the specified class;
they do not establish arbitrary-coefficient admissibility (c).

## The unfilled composition

For the identity gauge, the AF coefficient expressions may lie in
B_2[k], with trivial exponential group and denominator one. This is
a proposed interface, not a checked replacement for the source
hypotheses. A proof must enumerate every consumer, including
Lemmas 6.2, 6.3 and both choices in Lemma 6.8, then check denominator
clearing, algebraic extensions, auxiliary construction, dimension
bounds, Liouville estimates and the final analytic subtraction.
It must also supply the algebraic-independence and polynomial-ring
arguments above. Any consumer outside B_2[k] requires another
nonvanishing theorem. The direct family theorem does not rely on
any of these unfinished steps.
