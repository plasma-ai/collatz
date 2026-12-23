---
name: theory/models_computation/tao_power_rate/L14441_two_defect_moments_and_all_real_cutoffs
desc: |
  Exchanging outputs at twenty odd inputs creates a second cycle
  with positive basin density. Invariant marks still cancel
  two reciprocal moments and invariant sets satisfy both
  cutoff inequalities at every real radius. The finite graph
  test has a strictly positive limit on this map. One original
  odd return detects the change.
tags: []
sources: []
id: L14441
statement: |
  On positive integers use T(2n)=n, T(2n+1)=3n+2. Form U by
  swapping the two T images in each column of the ordered rows
  P=(189,231,675,2025,5775,17325,40425,121275,155925,363825),
  N=(175,297,441,4725,6237,19845,22275,43659,51975,99225).
  This preserves halving and image multiplicities from odd inputs.
  The U basins C of 175 (least period 16 with ten odd sites)
  and V' of 1 both have positive natural density. C has least
  element 27 and the density of the T visitors to 175. The
  T visitors to 1 are the disjoint union of C and V'.
  Every bounded real f with f(Ux)=f(x) has natural mean d(f),
  sum_(x>=1) (f(Tx)-f(x))/x^j=0 for j=1,2, and
  sum_(v<=X) f(v)(3[v=2 mod 3]/(2v-1)-1/(2v))
  tends to ln(4/3)d(f)/2. For real R>0 put
  D_f(R)=sum_(n>=1) f(n)(R-n)_+/n^2
  -3 sum_(n=2 mod 3,n>=1) f(n)(R-n+1/2)_+/(n-1/2)^2,
  N_o(f,R)=sum_(odd x<=R) f(x). Put g(u)=0 for 0<u<=1,
  u(u-1) for 1<u<3/2 and r-r^2/3 for u>=3/2,
  r=u 2^(-floor(log_2 u)). For R>=3*363825/2,
  R D_f(R)=sum_(odd x) f(x) g(R/x). For U-invariant Boolean f
  at every R>0, (2/3)N_o(f,2R/3)<=R D_f(R)<=(3/4)N_o(f,R).
  For B>=545738 impose f(Ux)=f(x) only on inputs x<=B.
  The identity holds for bounded real f at 3*363825/2<=R<=B.
  Both bounds hold for Boolean f at 0<R<=B.
  For f_B indicating the complement of the component of one
  using these undirected edges, D_(f_B)(B^(1/10)) tends to
  ln(4/3)(1-d(V'))>0. With T in place of U, the analogous
  limit is ln(4/3) times the density of starts missing one,
  and is nonpositive iff every positive integer reaches one.
  For o(n) the odd part, Sx=o(3x+1) on odds,
  F(n)=1_C(S(o(n))) violates the upper bound at R=16384.
  [map: positive shortcut T and the indicated odd exchanges]
status: proved
tier: 0
depends_on: [L14130, L14131, L14132]
created: 2026-12-23T03:05:56Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14441_two_defect_moments_and_all_real_cutoffs

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14441_two_defect_moments_and_all_real_cutoffs/_proof|_proof]]: Separate the changed doubling towers, sum the original
defect on each row and take exact quadratic extrema between
consecutive edits and between consecutive binary phases.

[[theory/models_computation/tao_power_rate/L14441_two_defect_moments_and_all_real_cutoffs/evidence/_index|evidence/]]: Check twenty odd inputs, the new cycle, the two reciprocal
moments, both quadratic ranges, four phase sums and a failure
after one original odd return. The computations use fractions.

***

**One fixed permutation of outputs at odd inputs passes two moment tests
and both real cutoff inequalities while creating an extra cycle.**
For the original graph a nonpositive lower limit in the finite
test below would prove convergence. The same test on this
permutation has a strictly positive limit.

## Statement

On the positive integers put $T(2n)=n$ and $T(2n+1)=3n+2$.
Exchange the two $T$ images in each column of the following rows,
keeping every other edge. Denote the resulting map by $U$.
$$
\begin{aligned}
 P&=(189,231,675,2025,5775,17325,40425,121275,155925,363825),\\
 N&=(175,297,441,4725,6237,19845,22275,43659,51975,99225).
\end{aligned}
$$
The even rule and each output's number of odd parents are preserved.
The $U$ cycle through $175$ has least period 16 and ten odd sites.
Let $C$ and $V'$ be the sets of starts visiting $175$ and $1$
respectively under $U$, allowing date zero. Both have positive
natural density. Their disjoint union is the set of $T$ visitors to
one. The least member of $C$ is $27$, and $d(C)$ equals the density
of $T$ visitors to $175$.

For any bounded real mark $f$ satisfying $f(Ux)=f(x)$ the natural
mean $d(f)=\lim_{X\to\infty}X^{-1}\sum_{v\le X}f(v)$ exists and
$$
\begin{aligned}
 \sum_{x\ge1}\frac{f(Tx)-f(x)}{x^j}&=0\qquad(j=1,2),\\
 \lim_{X\to\infty}\sum_{v\le X} f(v)
 \left(\frac{3[v\equiv2\bmod3]}{2v-1}-\frac1{2v}\right)
 &=\tfrac12\ln(4/3)d(f).
\end{aligned}                                                    \tag{1}
$$
For $R>0$ and $u_+=\max(u,0)$ write
$$
\begin{aligned}
 D_f(R)&=\sum_{n\ge1}f(n)\frac{(R-n)_+}{n^2}
 -3\sum_{\substack{n\ge1\\n\equiv2\bmod3}}f(n)
              \frac{(R-n+1/2)_+}{(n-1/2)^2},\\
 N_o(f,R)&=\sum_{\substack{1\le x\le R\\x\ {\rm odd}}}f(x).
\end{aligned}
$$
With $r=u2^{-\lfloor\log_2 u\rfloor}$ define $g(u)$ to be zero
for $0<u\le1$, $u(u-1)$ for $1<u<3/2$ and $r-r^2/3$ for $u\ge3/2$.
Then
$$
 R D_f(R)=\sum_{x\ {\rm odd}}f(x)g(R/x)
                    \qquad(R\ge3\cdot363825/2).                  \tag{2}
$$
For Boolean $U$-invariant marks the following bounds hold at
**every** real $R>0$.
$$
 \tfrac23 N_o(f,2R/3)\le R D_f(R)\le\tfrac34 N_o(f,R).           \tag{3}
$$

For $B\ge545738$ keep only the undirected edges $\{x,Ux\}$ for
$x\le B$. Take marks constant on each resulting component.
For bounded real marks, (2) holds at $3\cdot363825/2\le R\le B$.
For Boolean marks, both bounds in (3) hold at $0<R\le B$.
Let $f_B$ indicate the complement of the component of one. Then
$$
 \lim_{B\to\infty}D_{f_B}(B^{1/10})=\ln(4/3)(1-d(V'))>0.          \tag{4}
$$

For comparison, use the same cutoff with the original edges
$\{x,Tx\}$. Let $f_B^T$ indicate the complement of the resulting
component of one and $V$ the full set of $T$ visitors to one. Then
$$
 \lim_{B\to\infty}D_{f_B^T}(B^{1/10})=\ln(4/3)(1-d(V)).
$$
In particular $\liminf_B D_{f_B^T}(B^{1/10})\le0$ is equivalent
to convergence to the ordinary cycle from every positive start.

Let $o(n)$ denote the odd part and $Sx=o(3x+1)$ the original
odd return on odd $x$. For $F(n)=1_C(S(o(n)))$ the upper bound
in (3) fails at $R=16384$.

## What it says

The tests use the original arithmetic weights even on the changed
graph. The change is fixed across all cutoffs and all marks.
Thus the two cancellations, the image multiplicities and the
cutoff inequalities together cannot force the required sign.
A single application of the original odd return to the arguments
of the mark distinguishes the two rules.

## What it does not give

The new cycle is a cycle of $U$. The construction preserves each
original path missing one, and says nothing about whether such
a path exists. The inequalities are stated for Boolean marks
invariant under the specified edges. For signed marks even the
constant $-1$ fails the upper bound at $R=1$. At small radii
the exact kernel identity (2) can have a nonzero correction.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14086_exact_windows_for_preserving_mergers/_index|L14086]]
keeps parent counts and early meetings while introducing escape.
[[theory/models_computation/tao_power_rate/L14212_recovering_finite_classes_in_one_octave/_index|L14212]]
tests finite classes by dyadic differences and changes one edge
at five.
[[theory/models_computation/tao_power_rate/L14373_flat_phase_residual_at_every_root_of_unity/_index|L14373]]
makes a phase residual flat at every root of unity. Here twenty
changed edges give both exact cancellations and the two real
bounds, including the radii where the correction to (2) is nonzero.

**The search behind "new".** The comparison on 2026-12-23 covered
the ledger for output exchanges at odd inputs, defect moments and cutoff
inequalities, and the statements of these three claims. It is
confined to this corpus.

## Standing

Proved, tier 0. The statement and argument come from working
notes on exchanging outputs at odd inputs. Two Astra
readers independent of the source writer and of this card's
author checked the moment and cutoff arguments separately. The
[proof](_proof.md) derives the basin description, the identities,
the phase bounds, the finite graph tests for both maps and the
failure after one odd return. It takes the following three
tier 0 inputs as stated. These readings confer no verification
tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives the densities of the original visitors and their positivity
for targets prime to three.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives means for invariant sets of $T$, used to get the mean in (1).
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
bounds the number of late visitors to one for both finite graphs.

## How to verify

From the repository root run the
[[theory/models_computation/tao_power_rate/L14441_two_defect_moments_and_all_real_cutoffs/evidence/_index|exact checks of the paths and quadratic extrema]].

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14441_two_defect_moments_and_all_real_cutoffs/evidence/main.py
~~~

Check the two tail terms in (1), the sign of the correction in
(3) and the range of edges needed at the cut in (4).

## Roadmap

The construction proves the stated limits of the tests. A
convergence proof using them would need an additional property
of the original assignment of outputs at odd inputs.
