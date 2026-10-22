---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_order_basis
title: Primitive order bases for the literal H1 decoder
desc: |
  The rational-input primitive recurrence works, but a local height
  law fails on certified natural pd controls. Resetting at arbitrarily
  deep whole-future pd anchors also fails exactly after integer lifting.
  A global signed height supplier remains open.
tags: []
sources: []
created: 2026-10-21T21:22:44Z
updated: 2026-10-21T21:22:44Z
---

# Primitive order bases for the literal H1 decoder

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_order_basis/construction|construction]]: A complete rational-discrepancy recurrence with integer contents,
determinant and weighted-height accounting, and the exact lift from
a tail decoder back to its original natural seed.

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_order_basis/evidence/_index|evidence/]]: Exact rational basis checks, two denominator-clearing choices,
full primitive contents, certified natural pd controls, and
original-seed reset heights with their evaluated integers.

***

The attempted theorem is **E: no positive natural H1 seed exists**, using
two small integer approximation columns for the literal decoder. The
deciding tests are whether complete primitive contents pay the denominator
cost of an odd block, and whether selecting arbitrarily deep pd anchors
from the entire H1 future repairs that cost. The recurrence transfers
exactly. The proposed local bound is false, and the reset-and-lift repair
fails at every such anchor. Neither failure refutes the full existential
height implication or every global signed recombination.

**Standing.** Author-recorded construction, proofs and finite checks by
Plasma AI. No independent review, claim promotion or H1 exclusion is
asserted. No link of E is proved by the height attempts below.

## Target, consumer and proof map

Use the shortcut map \(T(x)=(3x+1)/2\) for odd \(x\), \(x/2\) for even
\(x\), on positive integers. Write \(x_t=T^t(n)\) and
\(d_t=v_2(x_t+1)\). The quantifiers are

\[
 \operatorname{pd}(t)\ \Longleftrightarrow\
       \forall j\ge0,\quad 3d_{t+j}\le3d_t+2j,
 \qquad
 H1(n)\ \Longleftrightarrow\
       \forall V\ \exists N_V\ \forall t\ge N_V,\quad
       \operatorname{pd}(t)\Rightarrow d_t>V.
\]

For the actual parity word, \(O_k=\sum_{j<k}w_j\) and

\[
 Z_w(X)=\sum_{k\ge0}(1-w_k)3^{-O_k}X^k,\qquad
 Z_w(2)=-(n+1)\quad\hbox{in }\mathbb Q_2.
\]

The open supplier asks whether every hypothetical positive natural H1 seed
admits an order \(R\) and two integer columns \(V_i=(Q_i,P_i)\) with

\[
 \operatorname{ord}_X(Q_iZ_w-P_i)\ge R,\qquad
 Q_1P_2-Q_2P_1=D_RX^R,\quad D_R\ne0,\qquad
 H_2(P_i)+(n+1)H_2(Q_i)<2^R\quad(i=1,2),
\]

where \(H_2(P)=\sum_j|p_j|2^j\). The
[construction and consumer](construction.md) prove that the *same*
integers \(I_i=P_i(2)+(n+1)Q_i(2)\) are divisible by \(2^R\), and
that their quotients satisfy \(Q_1(2)I_2/2^R-Q_2(2)I_1/2^R=D_R\).
The strict bounds would force both to zero, a contradiction.
Existence of these bounds is a gap, not a premise.

| Proposed link | Mathematical outcome |
| --- | --- |
| Rational discrepancies to primitive integer order bases | Proved here, including all denominator clearing, full-column contents, degrees, determinant and evaluation updates. |
| One complete pd odd block gives a height increase at most its order budget | False on the explicit natural family below; the uncancelled factor is \(3^d\). |
| Select deep whole-future pd run starts, reset the basis there and lift it to the original seed | Exact formulas show both columns fail the strict bound at every selected run start, even under the entire hypothetical H1 future. |
| Keep a global signed basis and amortize primitive reduction across many blocks | Attempted through the exact height recurrence and determinant boundary; no H1-to-content or column-balance estimate is obtained. This remains open, with no asserted replacement height theorem. |

The consumer serves the exclusion link in the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|G1-K proof sketch]].
The natural-realizer argument of
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601 supplies recurrent pd times and divergence under natural H1]],
and
[[theory/spine_potential/L687_tape_form_g1_horn_minimal/_index|L687 identifies the minimal tape exclusion with the G1 target]],
both at tier 0. This is equivalent-strength work, with no known slack.
For the keyhole application,
[[theory/spine_potential/L692_two_rung_decoder/derivation/_index|spread condition (S) consolidates eventual zero readings into one natural seed]];
zero fails H1. Condition (T) supplies the different reverse per-rung
natural lock. The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/_index|pose's conventions and open seams]]
remain: both signs of \(2^A-3^K\), the \(\{0,1\}\) collision, NatKR/EZ
rather than L568 Read, ladder \(K\) rather than \(O_k\), and every
unbounded-tail quantifier. L690–L692 remain tier 0, L714 and the conjuncts
remain open, and L315 is tier-2 assembly only.

## The local denominator test is false

Let \(H_R=\max_i h_n(V_i)\) for the prescribed primitive equal-shift
basis in [the construction](construction.md). The tested local proposal
was

\[
 \operatorname{pd}(s),\ d=d_s
       \quad\Longrightarrow\quad H_{s+d+1}\le2^{d+1}H_s.       \tag{B}
\]

It asks whether primitive contents at least prevent normalized height
from increasing across the \(d\) odd steps and their terminal zero.
A proof with additional strict savings might have supported an amortized
whole-H1 argument. Even (B) fails. This is a different test from the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_order_basis/_index|G2 factor-16 law, already refuted for its own bounded sign input]];
neither its height bound nor its escaping-vector premise is imported.

For every \(d\ge1\), put

\[
 k=3^{d-1},\qquad u=\frac{2^k+1}{3^d},\qquad n_d=2^du-1.       \tag{11}
\]

Induction on \(d\), using \(a^3+1=(a+1)(a^2-a+1)\), gives
\(v_3(2^{3^{d-1}}+1)=d\); hence \(u\) is an odd positive integer.
The complete orbit is certified: its first \(d\) odd steps have states
\(3^j2^{d-j}u-1\), reach \(2^k\), then halve to 1 and enter \(1,2\).
Time 0 is pd against the whole future: depths decrease from \(d\) to
zero in the initial block, and all later depths are at most 1.
These are not H1 seeds, since their late pd depths equal 1.

At order \(d\), the basis is \((1,0),(0,X^d)\). At its first nonzero
decoder coefficient the minimal clearing denominator is \(3^d\),
the integer discrepancies are \(1,-3^d\), and the new columns are

\[
 V_1=(X,0),\qquad V_2=(3^d,X^d),\qquad R=d+1.                 \tag{12}
\]

Both contents equal 1 and \(D_R=1\). Their heights are
\(2(n_d+1)\) and \(3^d(n_d+1)+2^d\). Since \(H_0=n_d+1\),

\[
 \frac{H_{d+1}}{2^{d+1}H_0}
 \ge \frac12(3/2)^d+\frac1{2(n_d+1)}.
\]

Thus (B) fails for every \(d\ge2\); no fixed multiplier repairs this
block estimate over the family. The smallest example is \(n=3,d=2\):
\(H_0=4,H_3=40>32\). Its orbit is \(3,5,8,4,2,1,2,\ldots\).
The failure is a denominator cost with *no available primitive content*,
not a large determinant constant.

## Whole-future selection does not repair a reset basis

The replacement supplier uses information unavailable to the local test:
select run starts from the entire hypothetical H1 future, at increasing
pd depths, and build a fresh tail basis at each. Such run starts do exist
under natural H1. A pd point inside an odd run can be moved back to its
start: preceding depths decrease by one per step, and the pd bound after
the chosen point only becomes weaker. Recurrent pd times and finite odd
runs then give unbounded run starts with unbounded depths.

At any one of these starts, write \(x_t+1=2^du\) with \(u\ge1\) odd.
Let \(B_t=3^{O_t}\) and \(A_t=B_t Z_{w,<t}\), as in the construction.
The exact lift of a tail form is

\[
 (q,p)\longmapsto(B_tq,A_tq+X^tp),\qquad
 B_t(n+1)+A_t(2)=2^t(x_t+1).
\]

For \(0\le r\le d\), the tail basis is \((1,0),(0,X^r)\). Its lift
has heights \(2^{t+d}u\) and \(2^{t+r}\). The second is exactly the
strict threshold. At \(r=d+1\), lifting (12) gives

\[
 V_1=(B_tX,A_tX),\qquad
 V_2=(3^dB_t,3^dA_t+X^{t+d}),\qquad R=t+d+1.                 \tag{13}
\]

Both complete columns are primitive. For \(t>0\), the preceding letter
is zero and \(A_t\) has leading coefficient 1; for \(t=0\), \(B_t=1\).
The second column in (13) has coefficient 1 at its new highest term,
which does not overlap \(A_t\). The determinant is \(B_tX^R\).
All coefficients in (13) are nonnegative, so height equals the actual
evaluated integer:

\[
 I_1=h_n(V_1)=2^R u,\qquad
 I_2=h_n(V_2)=2^{R-1}(3^du+1).                              \tag{14}
\]

Both fail strictness. These identities hold at *every* run start of
*every* positive natural orbit. Consequently the whole H1 quantifier,
however used to select these anchors, cannot make this reset-and-lift
supplier work. Deep odd runs enlarge the order and the positive
prefix-and-carrier contribution together. No content remains to divide
out. A smaller late-state core is also insufficient: \(u=1\) already
misses strictness.

## Post-mortems and the remaining discrimination

The local attempt expected complete primitive normalization to pay an
odd block's denominator cost. Formula (12) disproves this expectation,
even at determinant 1, on arbitrarily deep natural pd controls with their
entire futures certified. Increasing a local constant or replacing a true
column gcd by a gcd of evaluations does not repair it.

The whole-future repair selected new anchors and transported their forms
to the original seed. It preserves the decoder, the original-height
consumer and all denominators. Formula (14) is its exact failure:
the prefix boundary and the positive \(+1\) carrier produce a nonzero
integer at least as large as the modulus. Selection alone cannot pay
this cost. Iterating these resets or shifting farther inside the same
odd block does not alter the conclusion.

A global signed reduction can change these particular columns, so (14)
is not a lower bound for every approximation pair. The original
primitive recurrence was also examined as an amortized construction:
its valid upper estimates retain the discrepancies, the two contents,
the degree correction and the factor 2 for shifting. They supply no
estimate of these quantities from H1. Removing determinant growth from
a potential leaves the necessary boundary
\(h_1h_2\ge(n+1)D_R2^R\), and a product estimate still needs individual
column balance. No telescoping cancellation or whole-H1 selection law
for that signed reduction has been proved.

The supported choice is therefore to reject the local and single-block
reset suppliers. Retrying the primitive-basis route needs a materially
different supplier: a signed, multi-block cancellation estimate on
complete integer columns. Its next discriminating question is whether
such a reduction can control *both* heights at one order after paying
the original prefix, determinant and true contents. Any local estimate
used in that supplier must survive the family (11) and the exact lift
(14) wherever its stated hypotheses apply. These controls do not test
the full H1 implication. A whole-H1 supplier must use additional information
from that entire natural future; none is supplied here. The general
existential strict-height theorem remains open.

## Evidence and scope

The [rerunnable evidence](evidence/_index.md) checks the rational
recurrence, full contents, degrees, determinant, individual heights and
evaluated integers. It compares minimal discrepancy denominators with
full \(3^{O_s}\) clearing, checks all short binary prefixes through their
actual natural realizers, certifies the natural controls against their
complete periodic tails, and checks the reset identities.
The universal arguments above, rather than a finite census, establish
the family and whole-future reset failures. No evidence run decides H1
for an unbounded nonperiodic orbit.
