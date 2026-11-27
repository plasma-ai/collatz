---
name: theory/g1_tower/L3694_proportional_gap_sublinear_window_barrier/_proof
desc: "Sublinear window spread cannot pay the safe full-spanning-set certificate; primitive field content retains an explicit lcm obligation. Proof."
tags: []
sources: []
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:30:00Z
---

# theory/g1_tower/L3694_proportional_gap_sublinear_window_barrier/_proof

***

Use the exact forms, scales, rates Delta and normal-form map of [[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693]].

This section bounds the proposed **full-spanning-set norm certificate**.
It does not upper-bound actual primitive output margins.

First consider the canonical three inputs 1,v,v^2 for H_(h,m), with
m>=2h+2 and m/h->c>=2, and their rank-55 integer descent lattice S_(h,m). Normalize
its leading forms by

```text
s_A=2^ceil((52hm+26h^2+596h+78)/20)/a^[h(2h+1)],
A'_j=s_A A_j in O, j=0,1,2,
J_hm=sum_j A'_j O.
```

For finite-place estimates use q=r^-1, the convention of L3679 and L3680.
For a=3, [[theory/g1_tower/L3679_mixed_grid_local_multiplicity/_index|L3679's local multiplicity lemma]] and the [[theory/g1_tower/L3680_proportional_gap_subquadratic_source_index/_index|L3680's power-gcd summation]] give

```text
log2[O:J_hm]=o(h^2),                                  (ideal)
```

uniformly in this m/h regime. Here is the needed extension in m,
rather than an unqualified use of L3680's m=4h+4 notation. The local
lemma already allows every m; its bounds use the string lengths and
min(v(q^L-1),v(z_s^L-epsilon)), not the starting point m. The
order-three recurrence generates all moments from the first three
away from 2a for every m. The normalized dyadic ideal order is in
[0,19], and A'_0 is a multiplier-unit at a. The one exceptional prime
five has the same O(h) q-factorial bound. Thus exactly L3680's fixed-base gcds and standard Subspace-Theorem premise prove (ideal); there
is no moving-base theorem or unspecified uniformity assertion.

Let D0:O->Z^5 be the fixed descent map. Its image has fixed finite
index, since it has rational rank five. The image of the 5 by 60
integer constraint matrix is D0(J_hm); its index in Z^5 is at most
that fixed index times [O:J_hm]. On the other hand

```text
log2 ||s_A H(0)||=alpha(2c-1)h^2+O(h),
A_j/H(0) -> r^(-j(j+1)/2), j=0,1,2.
```

After removing the displayed scalar size, the j=0 multiplication block
approaches multiplication by one of finitely many nonzero monomials,
according to the exponent modulo20. Its descent rows have rank five, so the Gram determinant
has neither a hidden exponentially small row direction nor a leading
cancellation. All blocks obey the matching upper estimate. The
integer-kernel covolume identity therefore gives

```text
log2 covol(S_hm)=5alpha(2c-1)h^2+o(h^2).
```

Any 55 independent input vectors of coordinate norm <=B span a
sublattice whose covolume is at most (sqrt(60)B)^55. Therefore

```text
log2 lambda_55(S_hm) >= b(c)h^2+o(h^2),
b(c)=alpha(2c-1)/11.                                 (minimum)
```

Now take the actual delta family with D=o(h). The source-normal-form
map of L3693 has height and clearing denominator 2^o(h^2) and
maps the descent subspace onto the canonical rank-55 subspace for
(h-D,m+D). Its ranks are proved, not guessed from LLL. Thus the safe
field presentation has

```text
log2 lambda_(20k-5)(Y,weighted norm) >= b(c)h^2+o(h^2).
```

This exceeds the safe field surplus Delta(c,0) at every c>=2. To see
this without decimal logarithms, 3^12>2^19 gives alpha>19/12, whence

```text
Delta(c,0)-b(c)
  < [-187c^2+1336c-2758]/1320 <0.
```

The last numerator has discriminant -278088. In fact the deficit is
uniformly greater than 278088/(4*187*1320)>0.28 times h^2. Thus the
full-basis certificate for the safe presentation is false cofinally.
The conclusion is relative only to the explicit external premise in
(ideal), not to an irrationality assumption about rho.

The primitive field content must NOT be silently discarded from this
comparison. Set

```text
g_delta=coordinate gcd of S_delta(A_delta,C_delta),
G_h=lcm_delta g_delta,  g_*=max_delta g_delta.
```

All these gcds are odd and coprime to a. Uniformly for D=o(h),

```text
X_delta=alpha(c^2/2+1)h^2-log2 g_delta+o(h^2),
Xmin=alpha(c^2/2+1)h^2-log2 g_*+o(h^2),
W_delta=(g_*/g_delta) 2^o(h^2).
```

In the forward normal-form map the primitive scalar is 1/g_delta.
After weighting it cancels against W_delta^-1, leaving operator
norm at most 2^o(h^2)/g_*. Clearing all inputs costs G_h, in addition
to the 2^o(h^2) monomial denominator already paid. The images of a
full-rank set in Y still span the canonical 55-dimensional kernel.
Hence

```text
log2 lambda_(20k-5)(Y,W)
   >= b(c)h^2+log2 g_*-log2 G_h+o(h^2).              (primitive)
```

The uniform field-value/triangle-height certificate of the weighted full-spanning-set construction is at
most

```text
[Delta(c,0)-b(c)]h^2+log2 G_h+o(h^2).                (certificate)
```

Therefore a sublinear-spread BALANCE proof using these field sizes
requires a quadratic log2 G_h contribution, at least b(c)-Delta(c,0)
on its useful cofinal sequence. In particular it cannot hold if
log G_h=o(h^2). No such upper bound on G_h is proved here; (ideal)
bounds a common source ideal, not this lcm of separate pair contents.
Substituting one for the other would be a new gap.

This does not prohibit a macroscopic spread D comparable to h,
additional cancellation in selected rational outputs, or a pair of
short useful outputs when the largest input minimum is too large.
Those are distinct repairs. An ordinary shape theorem for the fully
odd-saturated projected image still has L3683's irrationality-strength
qualification and is not supplied by the present source calculation.
