---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/source_lattice/limits
title: Precision caps, nonlinear repairs and boundary multiplicity
desc: The one-place certificate misses the first boundary, fixed polynomials retain a zero direction or pay their constant term, and sparse roots do not bound later hits.
tags: []
sources: []
created: 2026-10-28T10:26:06Z
updated: 2026-10-28T10:26:06Z
---

# Precision caps, nonlinear repairs and boundary multiplicity

***

These arguments identify exact failed implications in the
[source-lattice sketch](_index.md). They do not classify all
nonlinear instruments or settle its open target.

## Positive one-place cap

Use the macro constants of
[[theory/g2_divergence/L4783_thue_morse_macro_exclusion/_index|L4783's positive certificate]].
Its left side is

```text
s_0+delta+v_2(q)-log_2 H <= tm,
H=max(p,q), s_0<=tm-delta.
```

Its right side is log_2(A_0+M)>log_2 z_0+log_2(3^o Q).
For the three alphabets log_2(3^o Q) is respectively about
14.770,21.278,24.820, greater than t=7,10,11. A first complete
macro crossing of floor(log_2 z_0)+1 has time at most
floor(log_2 z_0)+t. Thus this instrument cannot contradict
that crossing. A first P5 block crossing can overshoot by
three, which is smaller still. This cap does not apply to a
different certificate that uses additional power information.

[[theory/g2_divergence/L4784_positive_gain_rational_sign/_index|The sign characterization]]
also shows why generic positive-approximant existence is not an
independent arbitrary-future supplier. The known explicit code
construction remains valid; the uniform structural input is open.

## Fixed nonlinear escape loses precision

Suppose an ordinary normalized source form R is divisible by
2^S, and q is odd. If v_2(D)<2S, unequal valuations give

```text
v_2(R^2+Dq^2)=v_2(R^2-Dq^2)=v_2(D).
```

At R=8,q=1, the positive norm 65 and indefinite norm 47
(D=17 in the latter) are both odd. Choosing a quadratic
irrational branch does not help when the actual congruence
makes R/q close to zero. Choosing D=2^(2S)D_0 restores
precision but charges at least 2S bits of coefficient height.
For example R=2^12,q=1,D=2^24 gives norm 2^25.

If two normalized actual forms have valuations S and S+j,
j>0, their sum of squares has valuation 2S. Multiplying the
shallower square by 2^(2j) gives valuation 2(S+j)+1, while
paying the missing difference in its coefficient.

More generally, for integer homogeneous
F(X,Y)=sum_(j=0)^d f_j X^j Y^(d-j), if f_0 is nonzero and
S>v_2(f_0), then

```text
v_2(F(R,q))=v_2(f_0).
```

The constant term has unique least valuation. A fixed F
either vanishes on X=0 (so X divides F) or has bounded
valuation on these approximants. A moving nonzero f_0
that permits 2^S|F(R,q) must satisfy |f_0|>=2^S.
Clear denominators and primitive content before charging it.
This does not give an optimal theorem for all moving high-degree
auxiliaries; an additional word-sensitive relation could lie
outside the hypotheses. No such supplier is proved here.

[[theory/g2_divergence/L4785_two_place_macro_lattice/_index|The independent-approximant repair pays the exact two-place determinant]].
Its explicit positive pairs have
I/3^(N+o)=2^(sigma+delta) for both approximants. Thus the
fixed-norm failure occurs on the retained actual-source
examples too. Independence of the approximants does not give
independent normalized source values.

## Boundary count with lifetimes retained

For a literal full boundary beta let m_B(beta) count full-hit
anchors in bands 3 through B whose greedy descent ends there.
[[theory/g2_divergence/L4100_good_root_boundary_reduction/_index|Unique greedy descent and forward determinism]]
give the exact partition

```text
sum_(b=3)^B N_b=sum_beta m_B(beta).
```

At most six P5 anchors lie in a dyadic band: seven would have
ratio at least (9/8)^6>2. Writing b_beta for the boundary band,

```text
m_B(beta)<=6*max(0,B-max(3,b_beta)+1).
```

This bound is linear in B. A hypothetical single infinite
positive P5 future would give one fixed beta and, by
[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016's eventual band hits]],
m_B(beta)>=B-O(1). One abstract boundary label with one
incidence in each of 100 bands is already a countermodel to
the unweighted combinatorial inference. It is not a constructed
positive Collatz orbit. Thus
[[theory/g2_divergence/L4782_fixed_family_boundary_sparsity/_index|fixed-family boundary sparsity]]
cannot discard future multiplicities. The needed sublinear
weighted sum is exactly the full-joint count, still open.

## Real intervals do not supply the missing arithmetic

For a common-slope pair set x=2^t/3^o and
I=[E_v/Q,E_u/Q]. Every infinite symbolic code has a real
tail in I. The two inverse branch images have overlap length
(2x-1)(E_u-E_v)/Q. For 23/32 it is 52/3105>0; the
images cover I. For 223/232 and 233/323 the lengths are
-4448/282609 and -9860/121851, so their real cylinders
are separated. Neither result identifies which fixed ordinary
positive roots have the required two-adic values, nor covers
all P5 words. Real convergence also holds for the quinary
control. No additional real-place spread theorem is assumed.

The [evidence](evidence/_index.md) checks the norm, polynomial,
interval and incidence examples. The inequalities identify
their scopes rather than a universal method barrier.
