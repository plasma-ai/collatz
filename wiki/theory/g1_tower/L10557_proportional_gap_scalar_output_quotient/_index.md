---
name: theory/g1_tower/L10557_proportional_gap_scalar_output_quotient
desc: "The actual scalar output quotient retains the original norm and a two-vector integer consumer."
tags: []
sources: []
id: L10557
statement: "For the safe asymmetric sources and original weighted real-input metric of L3695, with h>=6, m=floor(18h/5), D=floor(h/6), windows delta=-D,...,D+1, k=2D+2, n=20k, a in {3,5}, alpha=log2(a) and eta in {-1,1}, let Q be the rank55 source quotient of L3695, L its descended actual (A,C) image and H={(pi(A),pi(C)):(A,C) in L}, where X is the theta source and pi the projection used by L3693. L and H have ranks 35 and 2. Put rho=pi(X) in Q_2 and let rho_infinity be the ordinary real value of the same series. Let Xmin=min_delta X_delta, where X_delta is the bit length of the largest absolute coordinate of the safe integral pair (A_delta,C_delta), and let K_h=ceil((min_delta V_delta-16)/20), where V_delta=20v2(A_delta X-C_delta) is the t-adic order of the safe remainder of window delta. With induced quotient norms, lambda2(H)<=lambda35(L)<=lambda55(Q), every c=(c1,c0) in H has max|c_i|<=20 sqrt(n) 2^Xmin ||c||_H and c1 rho-c0 in 2^K_h Z_2. The norm on H is within factors 2^{O(h+log h)} of sqrt(2^{-2Xmin}c1^2+2^{-2Xmin+2 epsilon h^2}(c0-rho_infinity c1)^2), with epsilon=(alpha-13/10)8597/900. Its exact dual is the restricted scalar pencil, not a projected field dual. If K_h-Xmin-log2 lambda2(H)-log2(20 sqrt(n)) tends to infinity cofinally, no fixed rational bank realizes the tape. Under the retained fixed-base gcd premise carried through L10546, L10547 and L10551, -(803/18)alpha h^2-o(h^2)<=log2 covol(L)<=-(553/18)alpha h^2+o(h^2) and -(743/180)alpha h^2-o(h^2)<=log2 covol(H)<=-(1111/360)alpha h^2+o(h^2)."
status: proved
tier: 0
depends_on:
- L3693
- L3695
- L3699
- L10546
- L10547
- L10551
- L10543
created: 2026-10-29T02:00:00Z
updated: 2026-12-04T02:10:50Z
---

# theory/g1_tower/L10557_proportional_gap_scalar_output_quotient

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10557_proportional_gap_scalar_output_quotient/_proof|_proof]]: The actual scalar output quotient retains the original norm and a two-vector integer consumer.

***

**Standing.** Author-recorded proof, tier0. Its stated premises remain explicit. No independent verification or target resolution is claimed.

The precise conventions and argument are in the [supporting argument](_proof.md).

## Dependency roles

[[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693 supplies the safe integral sources and the exact dyadic remainder orders behind K_h]].
[[theory/g1_tower/L3695_proportional_gap_integral_source_quotient/_index|L3695 supplies the integral source module, safe generators and original weighted real-input metric]].
[[theory/g1_tower/L3699_proportional_gap_quotient_covolume/_index|L3699 supplies the weighted Gram determinant that bounds the normalized shear volume below]].
[[theory/g1_tower/L10546_proportional_gap_quotient_layers/_index|L10546 supplies the exact layers, the flat A factor and the covolumes of Q and its A-null sublattice]].
[[theory/g1_tower/L10547_proportional_gap_source_divisors/_index|L10547 supplies the paid factorial divisors and the dyadic precision n_h]].
[[theory/g1_tower/L10551_proportional_gap_quotient_output_bounds/_index|L10551 supplies the output and real-remainder bounds and the conditional A-content asymptotic]].
[[theory/g1_tower/L10543_proportional_gap_first_source_null_cost/_index|L10543 supplies the uniform twenty-embedding remainder bound used in the real shear]].

## How to verify

Read the argument and its named premises. Reconstruct the finite checks with:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --scalar-output-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence page specifies exact domains and limitations]]. Finite checks do not prove a cofinal estimate.

## Roadmap

The auxiliary statement is proved at author standing. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/scalar_output|The scalar-output sketch]] keeps the remaining shape, actual phase and source-lift obligations separate. The fixed tape and L527 remain open.

- [ ] The proof bounds the normalized shear volume below by "the weighted
  leftmost determinant in L3699, formula GRAM", and Dependency roles says
  L3699 supplies that determinant. GRAM is a display of L3699's proof.
  L3699's statement does not assert it. A clause for the determinant bound in
  L3699's statement, or a derivation of it here, would close this.
