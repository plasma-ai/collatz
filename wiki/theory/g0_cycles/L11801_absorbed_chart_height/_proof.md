---
name: theory/g0_cycles/L11801_absorbed_chart_height/_proof
desc: "Absorbed chart height certificates are dominated by the source residue cylinder."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11801_absorbed_chart_height/_proof

***

## Absorption and the finite cylinder

For a binary prefix B of length t and odd count O, let c_B be its unit
numerator. Its affine action at h(X) is
\[
F(X)=\frac{3^O(AX+B)+2^b3^m c_B}{2^{t+b}3^m}.
\]
For ordinary integer X and O>=m the numerator cancels the entire ternary
factor. The endpoint has only a possible dyadic denominator. Actual binary
parities keep its dyadic valuation nonnegative at each step, so it is an
ordinary integer. This is exactly where ordinary integrality enters;
a general 2-adic starting value need not be an ordinary rational integer.

Let r be the least integer at least five in the residue class of x modulo
\(2^{t+b}\); such a representative always exists. Then h(r)-h(x) is
divisible by \(2^t\) in the 2-adic integers. Thus h(r) is 2-adically
integral and has the same first t parities. This can also be checked
inductively, since each shortcut step loses at most one bit of agreement.
Starting at the positive real h(r), both binary unit branches preserve
positivity. The endpoint F(r) is therefore a positive ordinary integer.

If r<=x, increasingness gives \(0<F(r)\le F(x)=y<1\), impossible.
Consequently x<r. This is an ordinary source-cylinder height exclusion at
the same precision, irrespective of the chart's discovery method.
The proof requires positivity at allowed ordinary representatives; a
negative or nonmonotone chart is outside its hypotheses.

## Transport construction and limit

For a canonical block \(P_a(X)=(3^{a+4}X+C_a)/2^{a+8}\), take its actual
target parity word B of the same shortcut length and odd count L. Starting
from \(h(X)=\lambda X+\mu\), define
\[
\lambda'=\lambda3^{L-a-4},\qquad
\mu'=(3^L\mu+c_B-\lambda'C_a)/2^{a+8}.
\]
Then \(h'P_a=T_Bh\) identically. The coefficients remain localized, and
literalness on the source residue cylinder is built into the choice of B.
Nothing here forces h' to return to h after a source circuit, or forces
a recurrent target to be nontrivial. These are independent open conditions.

The finite replay gives32 absorbed subunit certificates from four specified
complete rational source words and seven charts at two source phases.
Each parity word is independently replayed from the source C/D residue
modulo \(2^{t+b}\), and each height inequality is cross-multiplied exactly.
All32 satisfy the source-cylinder conclusion. Clearing the source's
reduced denominator q changes the forcing to q: qy is a positive integer
between1 and q-1, and no changed-forcing control is excluded.

**Verification record.** Complete author proof and finite exact checks,
tier0. No uniform integer-source supplier or independent review is asserted.
