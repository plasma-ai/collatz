---
name: theory/models_computation/unit_return_trace/L8126_uniform_height_correction/_discussion
title: "Uniform integer-height correction for dyadic cycle exclusion — discussion"
desc: "An explicit open boundary equation is equivalent to excluding every nonterminal positive integer Collatz cycle."
created: 2026-10-27T16:48:27Z
updated: 2026-10-27T16:48:27Z
---

# Uniform integer-height correction for dyadic cycle exclusion — discussion

***

Premises: [[theory/models_computation/unit_return_trace/L8122_raw_binary_core/_index|L8122]]. The uses are identified below.

The proposed repair is a correction depending on the whole integer
height, with the upper boundary present. For an odd integer bound \(H\),
take the basis \(V_H=\{3,5,\ldots,H\}\). Let \(F_H e_n=e_{T(n)}\) if the
odd Collatz successor \(T(n)\) is in \(V_H\), and zero if it is 1 or exceeds
\(H\). Equivalently consider the integer boundary equation

\[
 w_H(n)-w_H(T(n))=1\quad(n\in V_H),\qquad
 w_H(1)=0,\quad w_H(n)=0\ (n>H),                           \tag{14.1}
\]

where the last two values are boundary data only. No compatibility of these
zero boundary values between different heights is asserted.

If the finite graph has no internal cycle, its matrix is nilpotent,
\((I-F_H)^{-1}\) is the finite sum of its powers, and the solution of
(14.1) is the integer number of steps to the first boundary hit. If an
internal cycle exists, summing (14.1) on it gives \(0=\text{length}>0\),
which is impossible. These facts supply the exact implication to cycle exclusion:
a construction of (14.1) for every \(H\), independently of assuming
acyclicity, would exclude every nonterminal cycle at its own maximum
integer height. This is target-equivalent, not a claimed weaker keystone.

The first test constructed the finite graphs and corrections at
\(H=255,1023,4095,16383\). For production three the maximum corrections
were 17, 33, 61 and 68, and \(\det(I-F_H)=1\) at each tested height.
The numbers of edges exiting the upper boundary were 22, 86, 342 and
1,366, kept separately from edges to 1. These finite computations warrant
no statement at larger heights.

Every control was retained at every displayed height:

* Production five has the internal cycles \((13,33,83)\) and
  \((17,43,27)\); the equation is inconsistent and the determinant is zero.
* Production three with sign minus has \((5,7)\) and
  \((17,25,37,55,41,61,91)\); again it is inconsistent.
* With the threshold-10 closure, the successor at 103 is 31 rather than 155;
  the exact nine-state cycle survives and the equation is inconsistent.

The correction is outside the window class excluded in [[theory/models_computation/unit_return_trace/L8125_binary_potential_obstructions/_index|L8125]] in a visible way:
\(w_H(25)=7\), \(w_H(19)=6\) at these heights, although their length-four
window vectors coincide. It has an actual upper boundary and need not be
a global monotone function on all integers. Nevertheless its tested
construction used finite graph elimination; it supplies no uniform
arithmetic construction for arbitrary \(H\). Merely letting a program
try larger heights would not fill that gap.

**Exact remaining input.** An integer-height boundary identity or a
uniform construction of the corrections (14.1), using the dyadic carry
relations without first knowing that the finite graph is acyclic. Neither
is false by the controls, and neither is proved here. The first test shows
that this proposed repair escapes the specific trace, relative-pair and
potential obstructions above; it does not show that a uniform construction
is available.

## Equivalence to literal dyadic return exclusion

A positive odd Collatz cycle has equations \(Q_i x_i-3x_{i-1}=1\) after cyclic reindexing, with \(Q_i=2^{a_i}\), \(a_i\ge1\). Multiplying \(Q_i=(3x_{i-1}+1)/x_i\) proves \(D>0\). Conversely a positive integral solution of these equations has odd coordinates, since \(Q_i x_i-3x_{i-1}=1\) forces \(x_{i-1}\) odd; the dyadic divisions are therefore exact odd successors. It supplies an actual positive integer cycle. The constant solution \(x_i=1\) has \(Q_i=4\), including repeated terminal profiles. Primitiveness removes those repetitions.

By [[theory/models_computation/unit_return_trace/L8122_raw_binary_core/_index|the anchored equivalence]], exclusion is equivalent to saying that the raw trajectory from \(Q\) reaches \(b\) only for \(Q=(4,\ldots,4)\). By the finite-graph argument above it is also equivalent to the existence of the boundary correction at every height. These equivalences expose the same missing arithmetic input; none is claimed as a strictly weaker keystone.


## The precise consumer in L526

For clarity, write \(T_{\rm full}(n)=n/2\) for even \(n\), and
\(T_{\rm full}(n)=(3n+1)/2\) for odd \(n\). Every positive periodic orbit of this map contains an odd number, since successive even steps strictly decrease. Recording only the odd entries gives the odd-successor cycle \(n\mapsto\operatorname{oddpart}(3n+1)\). If this odd cycle contains 1 it consists only of 1, and its expanded \(T_{\rm full}\)-cycle is exactly \(1\to2\to1\). Otherwise every odd entry is at least 3, and the cycle lies inside \(V_H\) for its maximum odd entry \(H\). The uniform correction contradicts that cycle by summing its boundary equations. Conversely every nonterminal odd cycle expands along the intervening even halvings to a nonterminal positive \(T_{\rm full}\)-cycle. Thus the stated uniform correction is equivalent to the exact positive-periodic-point assertion of L526, rather than only a claim about one choice of cycle length.

## Verification standing

Author-recorded mathematics. All exact finite checks are rerunnable from the retained evidence. They are not independent review; no unexamined paper is used as a premise.
