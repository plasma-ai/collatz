---
name: theory/models_computation/moving_scale_hubs/L5433_single_height_selected_code/_proof
title: "Selected lower entrances at one prescribed height \u2014 argument"
desc: "Two sibling outputs supply opposite ternary phases at the same height with bounded integer multiplicity."
created: "2026-10-27T01:20:00Z"
updated: 2026-10-27T01:22:07Z
---

# Selected lower entrances at one prescribed height — argument

[[theory/models_computation/moving_scale_hubs/L5433_single_height_selected_code/_index|Claim and standing]]

## The two outputs

For fertile odd \(w\), choose the unique \(e\in\{5,\ldots,10\}\)
with \(2^ew=4\pmod9\). Then \(u=(2^ew-1)/3\ge11\) is odd and
\(u=1\pmod3\). Its sibling \(4u+1\) has residue 2 modulo 3.

L5412's exact binary-mantissa covering gives \(j\in\{0,\ldots,4\}\)
for which the mantissa of \(u/3^j\) lies in \([25/16,31/16]\).
Apply \(j\) more residue-one-child operations, each with exponent 5
through 10, to obtain \(v\). If \(S_i\) is the accumulated exponent,

\[
 v=\frac{2^{S_j}}{3^j}(u-\varepsilon_j),\qquad
 \varepsilon_j=\sum_{i=1}^j\frac{3^{i-1}}{2^{S_i}}<1/29.
\]

Its mantissa therefore lies in \([3/2,31/16]\), since \(u\ge11\)
and \((25/16)(1-1/319)>3/2\); no normalization boundary is crossed.
Replace only the final exponent by that exponent plus 2. This gives
\(v'=4v+1\), with the same earlier inverse path, residue 2 modulo 3,
and mantissa at most \(31/16+1/32=63/32\).
Moreover \(\lfloor\log_2v'\rfloor=\lfloor\log_2v\rfloor+2\).
Both outputs reach \(w\) in at most five odd edges. Their entire ordinary
paths are bounded by \(2^{52}w\): five steps cost at most 1024 each,
and increasing the final exponent costs at most a factor four.

## Select one phase at the prescribed height

Assume \(2^{52}w<A/2\). Let \(y,y'\) be the largest doublings of
\(v,v'\) strictly below \(A/2\). Their mantissas give
\(y,y'\in[3A/8,63A/128]\). If \(y=2^rv\), then
\(y'=2^{r-2}(4v+1)\), with \(r\ge2\). Their residues modulo 3
are opposite. Choose the one, denoted \(b_0\), of residue 2, and put
\(n=(8b_0-1)/3\).

This is an integer selected start. Its first lower-exit path is exactly
\(n,4b_0,2b_0,b_0\): the first three terms lie in \([A/2,2A)\),
and \(b_0<A/2\). Its continuation to \(w\) lies below \(A/2\).
Thus the endpoint belongs to the actual support, irrespective of other
selected starts that may merge into it.

Each fixed inverse word is an injective affine function of the input.
Including the two final choices gives at most

\[
 B_0=2\sum_{i=1}^5 6^i=18660
\]

words. Consequently at most \(B_0\) distinct inputs can produce the same
chosen odd output. Distinct odd outputs have distinct doubling tops at a
fixed height. The height-dependent choice of output does not change this
bound.

Apply this construction to L5432's fertile odd inputs for the target
\(b\) in the box \(X=(A/2-1)/2^{52}\). The count loses at most
\(B_0\), paths remain below \(A/2\), and depth gains at most five
odd edges. This proves the statement. The proof uses injectivity of
integer words to bound collisions; it never counts words as distinct starts.

The evidence checks 1349 inputs (including integers through 256 bits) at
four heights each, all exact paths and corridor inequalities, and separate
incoming cones. These are finite checks of the construction, not an
empirical multiplicity or exponent fit.
