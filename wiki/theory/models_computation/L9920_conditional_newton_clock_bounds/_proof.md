---
name: theory/models_computation/L9920_conditional_newton_clock_bounds/_proof
title: "Proof: Conditional common bounds for the signed GE clock"
desc: "Three explicit actual-history floor hypotheses imply uniform lower bounds for the signed inverse-history clock, including terminal boundary allowances."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T00:42:45Z
---

# Proof: Conditional common bounds for the signed GE clock

***

Consider the GE coset p=243,q=128,h=115. Write H=bitlen(k),
where k is the actual arc root. The original native map is
128t'=243t-d, d in {8,9}. Its signed clock from L9907 is
R_*(t)=bitlen(t^100)-200B_old+105r_old. The arc root is the
outgoing edge integer of the native t-root s. Thus
s-9/115>k and t_B>=(243/128)^B(s-9/115). The arc switch count
includes the current outgoing digit, so r_old>=r-1. Since
3^12>2^19, log_2(243/128)>11/12, giving

```text
R_*(t_B)>100H-(325/3)B+105r-205.                 (1)
```

Solving the absolute carry recurrence gives, with u=115/128,

```text
|A_B|<=k u^B+(2^B-u^B)/141,
M_B<=(141k-1)u^B+2^B.
```

Using 56^16<2^93,141<256 and 115/128^2<2^(-7),

```text
G_B<2^(6H+93r/16+8-7B)+2^(5H+93r/16-6B).
```

If MF holds, G_B>1 at a nonterminal arc source, so at least one of
7B<6H+93r/16+9 and 6B<5H+93r/16+1 holds. Substitution into (1)
gives, respectively,

```text
(50/7)H+(1685/112)r-2410/7,
(175/18)H+(5/96)r-4015/18.
```

All variable coefficients are positive, and both constants exceed -345.
The native t vertices not covered this way lie at most two edges
after a nonterminal arc source, or belong to a component with at most
one edge from its root. The raw clock loses at most 200 per edge and
is positive at a root. Hence MF implies R_*(t)>-745 for every t>=1.

The sum floor NF gives a separate conditional bound. Its carry
envelope yields

```text
Gamma_B<2^(6H+5r-7B)+(142/141)2^(5H+5r-6B).
```

If both 7B>=6H+5r+2 and 6B>=5H+5r+2, the right side is below 1.
Thus NF forces one reversed strict inequality. Using the weaker exact
bound 3^50>2^79, hence log_2(243/128)>9/10, gives
R_*>100H-110B+105r-205. The two alternatives give
(40/7)H+(185/7)r-1655/7 and (25/3)H+(40/3)r-725/3, both
greater than -242. The same endpoint accounting proves R_*>-642.

A third sufficient input is high amplitude HA:
M_B>=4*2^B at every nonterminal GE arc source. The envelope then gives

```text
(256/115)^B <= (141k-1)/3 <47k.
```

Since 115^7<2^48, B<(7/8)(H+6). Equation (1) implies
R_*>(125/24)H+105r-3095/4>-774 at those sources, and hence
R_*>-1174 at every native t after the two-edge allowance.

Each implication is conditional. MF, NF and HA are unproved globally;
fixed-switch floors do not suffice. Adding the corresponding integer
constant to R_* would give a natural paid native block reserve under
the stated hypothesis. None of these implications supplies full-unit
payment or relates the other two block obligations to this one.


## Verification record

Author-recorded argument. The [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/_index|exact evidence]]
checks only its stated finite inputs and arithmetic reductions. No independent
review or formal verification is asserted.
