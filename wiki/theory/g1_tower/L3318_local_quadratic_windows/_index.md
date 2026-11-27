---
name: theory/g1_tower/L3318_local_quadratic_windows
desc: |
  Growing Gaussian cancellation needs an exact quadratic window only;
  bounded support and clock defects outside it retain a paid positive form.
tags: []
sources: []
id: L3318
statement: |
  Fix integers a>=1, b>=0, M>=0 and G>=1. Let eta_i in {0,...,M}
  for i>=1, p_0=0, p_i-p_(i-1)=ai+b+eta_i, and let 1<=g_i<=G
  for i>=0. Put G_0=0, G_(i+1)=G_i+g_i, c_i=(2^g_i-1)2^G_i
  and Phi(Z)=sum_(i>=0)c_i Z^p_i. Suppose cofinally many integers j>=2
  have, with r=floor(5j/8), eta_i=0 for j-r<i<=j+r-1 and
  g_i=g for j-r<=i<=j+r-1, where g may depend on j. Define
  B=sum_(h=0)^r (-2^g)^h Z^(h(aj+b)) [r choose h]_(Z^a),
  D=p_(j-1)+ar(r+1)/2, N=p_j+r(aj+b), and A=[B Phi]_(<=D).
  Then deg A,deg B<=D and B Phi-A has exact formal order N.
  For all sufficiently large such j its value at xi=2/3 has exact
  dyadic order N+G_j+gr. For every fixed nonnegative integral polynomial F
  and integers e,k>=0 with deg F<=k, put C=BF+2^e Z^k A and n=D+k.
  The integers u=3^n B(xi) and v=3^n C(xi) are eventually positive.
  Their full coefficient price P=3^n(||B||_xi+||C||_xi) satisfies
  lim_(j in the stated cuts) (N+G_j+gr+e+k-log2 P)/j^2
  =a(144-89log2 3)/128>a/80, where ||H||_xi=sum |H_i|xi^i.
  Consequently (F+2^e Z^k Phi)_2(2/3) is not a negative ordinary
  integer. No existence of these windows in an arbitrary H1 word is asserted.
status: proved
tier: 0
depends_on: [L3317]
created: 2026-10-28T03:58:00Z
updated: 2026-10-28T04:11:04Z
---

# theory/g1_tower/L3318_local_quadratic_windows

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3318_local_quadratic_windows/_proof|_proof]]: Group localization retains the original Gaussian saving while allowing
bounded support and even-clock changes outside the cancellation window.

[[theory/g1_tower/L3318_local_quadratic_windows/evidence/_index|evidence/]]: Reconstruct local-window identities, infinite-tail precision bounds,
full prefix prices, internal-defect failures and cyclic roots.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) keeps
every coefficient before and after the window, and prices the entire
fixed original prefix. The [finite checks](evidence/_index.md) exercise
both boundaries of the window, varying clocks and curvature, positive
images, exact dyadic orders, and the cyclic controls. They do not
establish an arbitrary-H1 selection theorem.

**Dependency role.**
[[theory/g1_tower/L3317_growing_gaussian_cancellation/_index|L3317 supplies the Gaussian identity and its coefficient bound]].
The extension proves which groups use exact quadratic support and
which need only degree bounds. An infinite example has unit support
defects at the indices 8^m and a constant even-block length: the cuts
j=3*8^m meet the window condition. Its tail is never exactly quadratic.

The [complete-source sketch](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/_index.md)
still needs a paid cofinal supplier for unrestricted actual words.
One defect inside the window can spoil direct Gaussian cancellation,
and the full gcd-reduced consecutive-difference repair also fails at
retained finite cuts. These are failures of specified constructions,
not counterexamples to a supplier for the full lattice.

## Roadmap

The stated window theorem is closed at author standing. Internal-defect
corrections and a selection theorem covering arbitrary H1 words remain
outside its hypotheses.
