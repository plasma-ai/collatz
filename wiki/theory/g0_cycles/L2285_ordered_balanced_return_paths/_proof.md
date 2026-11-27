---
name: theory/g0_cycles/L2285_ordered_balanced_return_paths/_proof
desc: "A mechanical P/R word, nearest guarded representatives and three exact shifts produce a balanced family with unequal joins."
tags: []
sources: []
created: 2026-10-26T19:00:00Z
updated: 2026-10-26T19:00:00Z
---

# theory/g0_cycles/L2285_ordered_balanced_return_paths/_proof

***

This is an author-recorded finite construction. Every large finite
assertion below is an explicit obligation of `evidence/main.py`.
There is no finite-to-uniform extrapolation.

## The rational reference cycle

Use n=32927, c=13481 and the binary mechanical word

\[
 e_j=\left\lfloor\frac{(j+1)c}{n}\right\rfloor
     -\left\lfloor\frac{jc}{n}\right\rfloor,
 \qquad 0\le j<n.
\]

Replace a zero by P=(1,2) and a one by R=(1,3,1). Call the
expanded exponent word w. It has K=2n+c=79335 odd steps and
E=3n+2c=125743. Compose its affine row by starting C=A=0 and,
for each exponent a, replacing C by 3C+2^A and A by A+a.
Put D=2^E-3^K and x_0=C/D. Generate x_(i+1)=(3x_i+1)/2^w_i.

The checker keeps the integer numerators D*x_i, verifies D>0,
closure, all exact valuations, and K distinct positive states. It
checks gcd(C,D)<D, hence nonintegrality. At H=32 every nominal
P/R boundary is a hole and these are all the holes. Every path stays
below 2^(H+2), with no skipped hole. Thus the labels really are the
complete first returns, not labels imposed after deleting other cuts.

Congruences of rational states use their odd denominators. A hole is
an x in J=[(4*2^H-1)/3,2^(H+1)) with x=3 modulo 4. For both
rational and ordinary integer paths every exponent is its literal
two-adic valuation.

## Integer representatives with full local guards

At cut j take its preceding five odd exponents p and its outgoing
P or R label followed by the next cut's exponent 1, denoted f.
Put B=E(p), A=E(f). Its ordinary integer source class is

\[
 y\equiv C(p)2^{-B}\pmod{3^5},\qquad
 y\equiv (2^A-C(f))3^{-|f|}\pmod{2^{A+1}}.
\]

These two conditions give one residue r modulo M=2^(A+1)3^5.
The second is the complete literal future condition, while the first
makes each prescribed inverse step (2^a y-1)/3 an odd integer.
Pull back every dyadic binade and hole guard on the five incoming
steps and the entire outgoing return, including its target in J.
Intersect them to form the half-open source cell I_j.

Choose the member of (r+M Z) intersect I_j nearest the rational
source x_i, using the smaller integer in case of a tie. The two
lattice points bracketing x_i suffice to find this member, since
x_i lies in the interval and that intersection is nonempty. The
checker verifies all these facts. Call the choices y_j and their
literal return images z_j.

The nearest choices have both required strict orders. Before the
adjustment below, the total defect is

\[
 \sum_j z_j-\sum_j y_j=-2916=-3(4\,3^5).
\]

## Three shifts preserve the guards and cancel the total defect

For a P return the source modulus is 2^5*3^5=7776, because
f=(1,2,1). The affine P map is (9y+5)/8. Shifting its source
by 7776 shifts its target by 8748, so it increases the total defect
by 972=4*3^5.

Shift the sources at zero-based cuts 0, 1 and 3 by +7776 and
recompute their literal images. These are P positions, and the checker
verifies that each shifted source remains in its full incoming and
outgoing guard cell. It then independently reconstructs every five-step
integer past and every outgoing integer path, checking positivity,
oddness, exact exponents, all binades, and the hole status at every
state. In particular the correction is not merely formal affine
arithmetic on endpoints.

The resulting lists have equal sums. If the cuts are sorted by their
rational source, the integer sources are strictly increasing with
minimum successive difference 46656. Sorting by rational target gives
strictly increasing integer targets with minimum difference 52488.
These two orders do not imply that the lists coincide.

All join defects z_j-y_(j+1) are multiples of 972. Exactly 31361
are nonzero: 15658 are positive and 15703 negative. For example,
cut 1 is the literal path

\[
 6832019803\longmapsto10248029705\longmapsto7686022279,
 \qquad y_2=7686023251.
\]

Its defect is -972. The intervening odd state and exponents (1,2)
are checked directly. This unequal join proves that aggregate balance,
both strict orders and all the stated local arithmetic and real guards
do not supply endpointwise equality.

## Scope and controls

All edges in this construction are ordinary positive integer paths for
3x+1. The rational orbit only prescribes their labels, guard cells and
orders. There is no shared ordinary integer orbit across the failed
joins, so this is not a counterexample to cycle triviality. The same
literal arithmetic used in the checker preserves the actual 3x-1
cycles through 5 and 17 and the 5x+1 cycles through 13 and 17. No
exclusion distinguishing these controls is asserted.
