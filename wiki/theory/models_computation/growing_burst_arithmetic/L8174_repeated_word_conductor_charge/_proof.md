---
name: theory/models_computation/growing_burst_arithmetic/L8174_repeated_word_conductor_charge/_proof
desc: "A fixed source pays for repetitions of a parity word; complete author proof and scope."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T16:31:59Z
---

# theory/models_computation/growing_burst_arithmetic/L8174_repeated_word_conductor_charge/_proof


Composition of the native odd rule (qn+c)/2 and even rule n/2 gives

\[
T_W(x)=\frac{p x+cB}{Q},\qquad
p=q^a,\quad Q=2^s,\quad
B=\sum_{j:\ W_j\text{ odd}}2^j q^{\#\{\text{later odd letters}\}}.
\]

Indices start at zero, and B>0 because a>=1. Define M=(p-Q)x+cB.
The affine identity

\[
(p-Q)T_W(y)+cB=\frac pQ\bigl((p-Q)y+cB\bigr)
\]

iterates to

\[
Q^t\bigl((p-Q)T_W^t(x)+cB\bigr)=p^tM. \tag{1}
\]

The correct native parities ensure T_W^t(x) is an integer. Since p is
odd and Q is a power of two, (1) implies Q^t divides M. Nonzero M
then has |M|>=Q^t, proving the bound. For positive x, c=1 and p>Q,
M>0; fixed finite M cannot have unbounded 2-adic valuation.

This retains the whole affine offset, not just the odd and even counts.
For W=OOE, p=9, Q=8, B=5 and M=x+5. With
x=9*8^r*7-5 one has v_2(M)=3r, and the first r copies of OOE are
actual: after j copies the state is 9^{j+1}8^{r-j}7-5, which is 3 modulo
8 while j<r. Such a state has its next three parities O,O,E. The final
endpoint may be even; no extra odd-boundary condition is claimed.

The positive 3x-1 cycles through 5 and 17 have p>Q but c=-1 and M=0.
The 5x+1 cycles through 13 and 17 have p<Q and M=0. They are allowed
by (1), as required. The same nonzero-defect bound for q=5,c=1 does
not exclude an aperiodic divergent trajectory. A sourcewise occurrence
and amortization theorem for many different words is an additional open
input, not a consequence of the divisibility identity.
