---
name: research/g0_cycles/coupled_height_excursions/height_strip/boundary_orientation
desc: "A nonvacuous ordinary boundary pair and its exact missing antiperiodic-conductor closure."
tags: []
sources: []
created: 2026-10-26T22:36:06Z
updated: 2026-10-27T00:50:57Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/boundary_orientation

***

## The stronger repair

[[theory/g0_cycles/L2126_ordinary_boundary_pair_orientation/_index|L2126]]
asks whether two ordinary unit paths with complementary boundary
heights at every phase can reverse their normalized order while
closing their sum. L2124 is refuted: its exact paths show that
initial complementarity does not suffice. The retained repair uses both paths at every phase and
does not assume a globally nondecreasing return map.

The first test matches exact half paths using their exponent sums
and endpoint sum, rather than enumerating rational words and
mistaking ordinary S for a source. For h_0=H>0, index a y path by
(t,a,H,y_t-2^H y_0), where sum f=a-H, and match an x path with
sum e=a+H and key x_0-2^H x_t. Equality is exactly S_t=S_0.
The bounded test uses 2<=t<=80, the two smallest integer a above
t log_2(3) with a<2t, and odd starts from 3 through 40001.
It finds 342 matches and no normalized orientation reversal.
All matches are also checked for the nonconstant-height condition;
the finite result does not reach the infinite assertion.

## An ordinary example with a positive minimum

Take t=17,a=27,h_0=3 and the two literal paths

```text
x = (731,1097,823,1235,1853,695,1043,1565,587,881,661,31,47,71,107,161,121,91)
y = (31,47,71,107,161,121,91,137,103,155,233,175,263,395,593,445,167,251).
```

Their exponent totals are 30 and 24. The height magnitudes,
including the terminal value, are

```text
H = (3,3,2,2,2,1,2,2,1,1,0,4,4,4,4,3,2,3).
```

They have S_0=S_t=979, U_0=483 and U_t=477. Their ordinary
minimum is 31; they do not coincide at any same phase, although
their trajectories overlap at different phases. The example
shows that ordinary boundary matching is nonvacuous even with a
positive retained minimum. It is not a closed source:
x_t=91 differs from y_0=31 and U_t is not -U_0.

## The exact missing conductor

For any such matched pair with h_0=H>=0 put delta=y_0-x_t and
M=2^a+3^t. The unique rational cycle formed by concatenating its
two exponent words has the initial half values

$$x^*=x_0+\frac{2^{a+H}\delta}{M},\qquad
y^*=y_0-\frac{2^a\delta}{M}.$$

Indeed the half multipliers are 3^t/2^(a+H) and
3^t/2^(a-H), while S closure gives y_t-x_0=2^H delta.
Solving the two affine closing equations gives the display.
Because M is odd and x_0,y_0 are integers, the concatenated
rational cycle is ordinary exactly when M divides delta.
This reconstructs a source after a congruence is satisfied; it
does not supply a target or force the congruence.

In the example delta=-60 and M=263357891. The paths satisfy the
proposed orientation inequality without the missing source closure.
An actual source would have delta=0 and U_t=-U_0. The proof sought
must exclude this opposite orientation for its full ordinary
boundary data, not infer closure from the example.

Net contraction cannot replace that argument. The ordinary unit
trajectory from 165 to 167 in 17 odd steps has exponent total 27,
so 3^17<2^27, but its value increases. Its full path is retained
and checked in the evidence. The additive forcing cannot be
discarded in a comparison of the two endpoints.

**Standing.** The example and reconstruction are exact
author-recorded calculations. The universal orientation statement
is open. The next proof obligation is the sign of
3^t U_0 minus the signed forcing sum at all allowed ordinary
crossings with alpha<H. The finite test and known local order
lemma do not decide it.

## The residue window and the zero-defect exception

[[theory/g0_cycles/L2127_boundary_residue_window/_index|L2127]]
proves the exact ordinary window. With h_0=h>=0, p=3^t,
P=2^a, D=P-p, M=P+p and
$G=2^h\rho(f)-\rho(e)$, every positive ordinary matched pair
corresponds to exactly one integer n satisfying

$$-S<n<S,\qquad Mn\equiv G\pmod {2^{a+h+2}}.$$

Its starts are $(S+n)/2,(S-n)/2^{h+1}$ and $PU_t=pn-G$.
Reversal is precisely n lying strictly between 0 and G/p.
This is a characterization, not an exclusion of that interval.

Writing $\eta=y_t/2^h-y_0$ gives

$$U_0U_t=2^{2h}(\delta^2-\eta^2),\qquad
Mn-G=-2^{a+h+1}\delta.$$

For nonzero delta, compatible continuation across the seam has
finite 2-adic forward rank and exactly $\nu_3(|\delta|)$ inverse
shifts. The actual source is delta=0, where these ranks do not apply.
The same cancellation works at other odd forcing coefficients;
it cannot alone supply a unit-source exclusion.

The disjoint ordinary paths
X=(19,29,11,17,13,5) and Y=(27,41,31,47,71,107)
have (t,a,h)=(5,8,2), closed S=127 and U endpoints -89,-87.
They refute an overlap-only reduction, not orientation. L2127's
proof and evidence retain this witness and the exact finite
continuation arc from (2369,107) to (2493,27) under five inverse
shifts.

The ordinary-S controls at cells (4,7),(8,15),(9,15) have
nonordinary U with respective denominators 11,67,413 and empty
unit half cells. Multiplying by those denominators gives primitive
ordinary cycles at changed forcing, of minima 13,17,911.
Their exact words are in the evidence assets. They locate the
missing difference-coordinate hypothesis; they do not satisfy
full ordinary unit closure.
