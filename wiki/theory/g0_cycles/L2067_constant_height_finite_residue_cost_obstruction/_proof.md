---
name: theory/g0_cycles/L2067_constant_height_finite_residue_cost_obstruction/_proof
desc: "Proof of L2067: Every finite projection modulo powers of two and three admits a negative-cost locally liftable odd-reversal cycle."
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:00:00Z
---

# theory/g0_cycles/L2067_constant_height_finite_residue_cost_obstruction/_proof

***

Take the word $(1^{H+1},H+1)$ with a reversal only at its last letter.
Let $N=3^{H+2}$, $q=2^{2H+2}$ and $R=N-2^{H+2}$. Since the first
$H+1$ exponents are one, the affine numerator is the geometric sum
$\sum_{j=0}^{H+1}3^{H+1-j}2^j=R$. The closed rational
difference at its start is

$$U_0=\frac{cR}{q+N}.$$

At every cyclic phase the same signed affine fixed-point calculation
gives an odd integer numerator divided by the odd denominator $q+N$,
which is prime to three. One way to see the odd numerator is to write the
affine sum: its first term is odd and all subsequent terms have positive
powers of two. Multiplication by odd $c$ preserves oddness. Each phase
is therefore an odd 2-adic unit, and the next phase being odd proves the
asserted exact valuation of $3U-c$.

Project these rational phases modulo $2^r3^s$, where their denominators
are invertible. For a single letter $e$, choose an integer input equal
to the rational input modulo $2^{r+e+1}3^s$. It is odd, has the exact
valuation $e$, and its output has the required residue modulo $2^r3^s$.
Different letters may use different integer lifts. Thus the projected
walk is locally admissible and closed, with one reversal. Its cost is

$$K=2^{-(H+1)}\frac{2^{H+1}-1}{3}<1.$$

Multiplying any proposed potential inequalities around this closed
residue walk would give $K\ge1$, a contradiction.

At $H=3$ the exact values are $U_0=1477/499$, $\sigma_0=211/13$ and
$K=5/16$. The companion has all phases above one. The evidence checks
this word and separate integer lifts modulo $2^{20}3^7$; the argument
above, rather than that one finite calculation, supplies all $r,s,H$.

An exact ordinary value, a real interval coupled to a residue, or global
reachability can carry information omitted by this projection. This
obstruction does not cover those repairs.


**Verification record.** Author-recorded argument and exact author checks; no independent review.
