---
name: theory/models_computation/sparse_transport/L8077_formal_independence_evaluation_failure/_proof
title: "Formal independence does not ensure evaluated independence — proof"
desc: "Proof of formal independence does not ensure evaluated independence."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T20:01:35Z
---

# Formal independence does not ensure evaluated independence — proof

Define x0=-1, epsilon_j=x_j mod2 and x_(j+1)=3(x_j-epsilon_j)/2.
All x_j are integers and epsilon_j are binary. Iterating
x_j=epsilon_j+(2/3)x_(j+1) proves E(2/3)=-1 in Q_2, since
(2/3)^n x_n tends to zero 2-adically. The initial twelve digits are
110110001101.

List polynomial coefficients in increasing degree:

    P = (-1,0,1,0,1,2,1),
    Q = (-1,1,0,1,0,1,-1),
    P2= (-1,0,0,0,3,1,1,3),
    Q2= (-1,1,-1,2,1).

Multiplication against the displayed binary prefix gives contact
through degree 11. Polynomial Euclidean division gives gcd(P,Q)=1
and gcd(P2,Q2)=1 up to rational units. Direct multiplication gives
P Q2-P2 Q=X^12(3X-2). Direct rational evaluation gives the four
values in the statement. These are fully exposed finite identities;
the evidence recomputes them exactly.

Thus independence in Q(X) can disappear at the chosen evaluation
point. An argument using several forms must establish evaluated
independence or a genuine module-basis determinant that does not
vanish there. Pairwise coprimality does not supply it.
