---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation
title: Literal annihilation of an entire priced span
desc: |
  Real separation selects an already priced integer generator without
  rounding. Exact signed expansion permits exponential width loss;
  a projected-error alternative confines the remaining estimate to
  exactly collinear evaluated spans. Uniform binary supply is open.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-12-04T03:27:45Z
---

# Literal annihilation of an entire priced span

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/binary_border_loss|binary_border_loss]]: An exact binary contact border loses more than the factor 2q while
the minimum denominator valuation stays zero. Both entire integer
lattices have bases of height at most four. This refutes that
valuation-charge induction, not the uniform literal supplier.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/evidence/_index|evidence/]]: Signed finite cylinders, full binary border lattices, integral root
stripping, and projected-error cases test the same-row consumer.
A proper complete periodic span tests its collinear branch.
No uniform binary supplier is asserted.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/projected_error|projected_error]]: Contracting removal of common evaluation zeros keeps a finite list
integral and priced. Its two projected evaluation functionals either
separate every literal value or give one exact scalar to bound.
Uniform control of the binary collinear branch remains open.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/ternary_past_rows|ternary_past_rows]]: A report with its derivation, for the log-depth family of L527. Rows
that cancel the ternary past of a plateau predict its last integer.
All but 2^(O(M/sqrt d)) of the 2^M words of a plateau have a row
whose prediction is too small for a positive integer. On the others
neighbouring predictions agree exactly, with no bound on their
value. A residue test at the change of depth is defeated by legal
words. It excludes no orbit.

***

This author-recorded construction by Plasma AI weakens the sufficient
input to the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/_index|complete
affordable-span construction]]. A real direction separating a linear
literal form guarantees that one of the original integer generators
separates it. The real direction need not itself be made integral.
Its width consequently incurs no rounding charge in this contradiction.
The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/signed_span_rounding/_index|signed
rounding theorem]] retains its stronger output of an integral wide row.

The conclusion remains conditional on a supplier. No arbitrary binary
word class is newly excluded here. The exact normalization of
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|L824]]
and the other project arguments retain their author standing. In
particular, the following logarithmic-depth problem is only one part
of the open full L527 target.

## The same expansion controls lower and upper height

Use the actual word

```text
d_j=floor(log_2(j+1))+6,
a_j=floor(d_j log_2 3)-2,       b_j in {0,1},
t_j=3^d_j/2^(a_j+b_j),         u_j=2^d_j/3^d_j.
```

The gap convention of L824 is epsilon_j=2-b_j. If A_k is the
number of ones before run k and r_k its starting position, put

```text
E_k=A_k log_2 3-r_k.
E_(j+1)-E_j=log_2 t_j,
product_(j_0<=j<k)t_j=2^(E_k-E_j0),       k<=E_k<3k.
```

Under a hypothetical fixed signed rational literal seed, the moving
values y_j have reduced denominators dividing one fixed positive odd
integer B, finite exact depths v_2(y_j+1)=d_j, and

```text
y_(j+1)=t_j(y_j+1-u_j),       t_j>2,       0<u_j<1.
```

For rho(y)=max(y,-y-2,0), choose j_0 with 2^d_j0>B. The
nonzero integer B(y_j0+1) has absolute value at least 2^d_j0,
so rho(y_j0)>0. On either escaping component direct substitution
gives rho(y_(j+1))>=t_j rho(y_j). Thus

```text
|y_k|>=rho(y_k)>=c_nu 2^E_k,
c_nu=rho(y_j0)2^(-E_j0)>0.                         (1)
```

This is the exact product in the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/signed_growth|signed
growth proof]], rather than only its lower bound by 2^k. The same
normalization, with the finite real sum bounded by two, gives
H(y_k)<=C_nu 2^E_k. Both constants depend on the fixed hypothetical
seed. Unbounded exact depths and the fixed denominator are essential;
neither is inferred from TENDING alone.

## A finite list whose every literal integer must vanish

At the local logarithmic scales take

```text
k=2^n, d=n+6, D=3^d, a=floor(d log_2 3)-2, x=2^a,
q=x/D in (1/8,1/4), u=2^d/D, r=2q,
M=ceil(16k/d), L<=5M/8+o(M),
log_2 H<=(M/4)log_2 D+o(Md).
```

The window fits the depth plateau eventually. Write
H_M(z)=sum_(j<M)c_j z^j, with c_0=1 and
c_(j+1)/c_j in {1,2}. Let R_i=(P_i,Q_i) be the complete
prefix generators, with degree at most L, contact M, and joint
integer coefficient height at most F_L H, where log_2 F_L=O(M).
Their real span V_H contains every original-height contact row.
All statements below also apply to any explicitly priced finite list
with these properties; completeness is required when a negative
certificate is interpreted as covering every affordable row.

For y_k=A/B_k in lowest terms define the real linear functional

```text
ell_k(P,Q)=y_k Q(q)+(1-u)P(q).
```

On each integral generator its cleared form is

```text
I_i=B_k D^(L+1)ell_k(P_i,Q_i)
   =B_k(D-2^d)D^L P_i(q)+A D^(L+1)Q_i(q).           (2)
```

The finite literal block identity gives 2^(aM) dividing I_i,
also when I_i=0. The geometric coefficient bound gives

```text
|I_i|<=4H(y_k)F_L H D^(L+1),
aM-log_2[4H(y_k)F_L H D^(L+1)]
  >=(2log_2 3-3)k-o(k) -> infinity.                 (3)
```

For example the leading positive term in the difference is
(M/8)log_2 D, at least 2k log_2 3; the moving height costs
E_k<3k. All O(M) factors are o(k). Every displayed I_i
therefore vanishes for all sufficiently large selected k under
rationality. By real linearity, ell_k vanishes on V_H.

This argument does not clear the coefficients of a real linear
combination. It only clears the original integral generators. A real
direction with nonzero ell_k proves that at least one member of that
finite list has I_i!=0, contradicting (3). For a specified hypothetical
rational seed, that member can be selected by exact rational evaluation.
The chosen row need not itself have the width of the real direction.

The actual integer weight map also stays on that same member:

```text
W_j=c_(L+1-j)(Q_i)_j,
A_(h,j)=c_(L+1+h-j)/c_(L+1-j),       AW=0.
```

The standard map back multiplies the pair by c_(L+1), at most
2^(L+1). The same scalar multiplies its literal integer; this
additional O(M) logarithmic price is absorbed in (3). No denominator
unit, coefficient saturation, or unpriced polynomial division is used.

## The weaker width threshold

For any real contact pair in V_H, put
N(Q)=sum_(j<=L)|Q_j|2^(-j). Finite convolution gives

```text
1<=H_M(q)<1/(1-r)<2,
|Q(q)H_M(q)-P(q)|<=N(Q) r^M/(1-r).                  (4)
```

Indeed contact cancels all coefficients below M, and the absolute
convolution coefficient of degree m is at most 2^m N(Q). Summing
the finite remaining tail and extending its upper bound geometrically
proves (4). No real infinite series is identified with a literal seed.

The identity

```text
ell_k(P,Q)=[y_k+(1-u)H_M(q)]Q(q)
          -(1-u)[Q(q)H_M(q)-P(q)]                  (5)
```

shows that annihilation of V_H entails

```text
|y_k+(1-u)H_M(q)| sigma_q(V_H)<=(1-u)r^M/(1-r),
sigma_q(V_H)=max{|Q(q)|:(P,Q) in V_H, N(Q)<=1}.
```

By (1), the absolute factor on the left is eventually at least
(c_nu/2)2^E_k. Hence rationality implies

```text
sigma_q(V_H)<=(4/c_nu)2^(-E_k)r^M.                 (6)
```

The complete projector gives a lower certificate gamma_k<=sigma_q(V_H).
A sufficient supplier is therefore

```text
limsup_(selected k) 2^E_k gamma_k r^(-M) = infinity. (7)
```

A cofinal subsequence on which the expression diverges suffices. A fixed
positive numerical lower bound does not eliminate the unknown constant
c_nu. In particular, for any one fixed theta<1, the cofinal estimate

```text
gamma_k>=r^M 2^(-theta k)                           (8)
```

would suffice. This allows linear-in-k logarithmic width loss, without
charging it to the integer height. The earlier o(k) width loss implies
(7), but (8) need not meet that earlier sufficient regime. This is a
comparison of quantitative sufficient hypotheses, not a newly covered
binary family.

## The attempted supplier and its replacement

The [binary border control](binary_border_loss.md) refutes a proposed
repair of the failed one-contact estimate: a large loss need not create
a new common power of z. Both complete integer lattices in that control
have bases of height at most four, and their minimum denominator
valuation is unchanged. Neither small integer price nor that valuation
pays the lost evaluation direction. This is a failure of that induction,
not a counterexample to (7).

The [projected-error construction](projected_error.md) avoids demanding
an angle estimate on every span. It first removes exact common evaluation
zeros from individual integer generators at a contracting price. On the
resulting paid span, two independent evaluated pairs already separate
every possible literal value. Only an exactly collinear span needs a
scalar estimate; its exact error-to-value ratio is computed from two
projected functionals. This ratio cancels harmless common factors and
can remain small when the width of a supplied span is extremely small.
The example establishing this distinction is explicitly a supplied
proper span, not a counterexample about the full affordable span.

The next supplier must prove cofinal exact separation, or bound that
scalar ratio in the collinear branch, for actual arbitrary binary
windows at the stated price. The construction gives an exact test and
same-generator implication, but no uniform theorem for this branch.
Whole-plateau application keeps its own weight price, as detailed there;
its selecting gap and the extension to nonlimiting DIV*/TENDING profiles
remain open.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/ternary_past_rows|A report with its derivation reaches the same collinear branch from rows built on the ternary past of a plateau, and counts the words of a plateau that can lie in it]].
It excludes no orbit.

The [evidence](evidence/_index.md) retains the finite literal cylinder,
bounded signed model, complete binary border lattices, projected-error
controls and exact root operations. These are author checks. They do
not establish (7), the scalar supplier, or L527.
