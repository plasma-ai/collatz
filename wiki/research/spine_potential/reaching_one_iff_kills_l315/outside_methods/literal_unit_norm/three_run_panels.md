---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/three_run_panels
desc: |
  A three-run panel factors into two signed reciprocal residuals and two
  paid endpoint terms when the oldest rows have not reached the second
  bridge. Literal natural completions keep its full primitive norm large.
tags: []
sources: []
created: 2026-10-21T13:28:30Z
updated: 2026-10-21T13:28:30Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/three_run_panels

***

This author-recorded argument by Plasma AI tests a joint determinant as a
repair of the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/return_phases|literal return-phase supplier]].
The whole target remains the exclusion of every positive natural H1
orbit by a strict bound on the same nonzero integer. The proposed local
repair puts three long odd runs into one panel, allowing their signed
terms to cancel before taking any norm. Under the explicit sampling
conditions below it has a closed scalar factorization. A family of
actual natural pd panels fails the desired strict bound at every stated
rank, after full content removal. This is not an H1 counterexample or
an obstruction to all three-run constructions.

## The sampling conditions and exact signed transfer

Let three odd runs on one positive natural orbit have depths
\(D<E<F\). Write their initial states plus one as
\(2^D u,2^E v,2^F w\), with positive odd cores. Their literal
bridges have lengths
\(L_1,L_2\) and one-counts \(O_1,O_2\). Let their even exits
be \(e,f,g\), and their bridge zero polynomials be \(H_1,H_2\).
Then
\[
F_e=H_1+3^{L_1-O_1}X^{L_1+E}F_f,\qquad
F_f=H_2+3^{L_2-O_2}X^{L_2+F}F_g.
\tag{1}
\]
Select the first \(1\leq p\leq D\), \(1\leq q\leq E\),
\(1\leq r\leq F\) states of the runs, reversed within
each block, with disjoint increasing depth intervals starting at
\[
A=D-p+1,\quad B=E-q+1,\quad C=F-r+1.
\]
Put \(h_1=B-A\), \(h_2=C-B\), and require
\[
F-A<L_1+E,\qquad
\deg(PH_1)\leq h_1,\qquad \deg(QH_2)\leq h_2,
\tag{2}
\]
where
\[
P=[H_1^{-1}]_{<p},\qquad Q=[H_2^{-1}]_{<q},\qquad
S=[F_g^{-1}]_{<r}.
\]
The first condition ensures that every sampled coefficient of an old
row still comes from \(H_1\). Every sampled second-block coefficient
comes from \(H_2\), since \(F-B<L_2+F\).

In the following formulas polynomials are evaluated at \(\rho=2/3\).
Write \(R_1=1-PH_1\), \(R_2=1-QH_2\). The original panel is
exactly
\[
\boxed{\quad
2^{p+q+r}J
 =1+3^D uP+3^E vR_1Q+3^F wR_1R_2S.
\quad}
\tag{3}
\]

Here is a coefficient derivation, retaining the integer coordinates.
Use the inverse coefficients \(B_i=C_i/2^i\) of the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/signed_blocks|signed block identity]].
If \(P=\sum b_iX^i\), \(Q=\sum c_jX^j\), and
\(S=\sum d_lX^l\), those coefficients in the three blocks are
\[
b_i,\qquad \alpha_1c_j,\qquad \alpha_1\alpha_2d_l,
\qquad
\alpha_i=3^{h_i}R_i/2^{n_i},\quad(n_1,n_2)=(p,q).
\tag{4}
\]
All entries in (4) are integers. The first-block elimination is the
complete-convolution calculation for two runs. At the first third-block
column, the old and middle contributions to the residual are
\(3^{C-A}PH_1\) and \(3^{C-A}R_1QH_2\). Subtracting both
from \(3^{C-A}\) leaves \(3^{C-A}R_1R_2\). Dividing by
\(2^{p+q}\) gives \(\alpha_1\alpha_2\). Subsequent columns
are solved by the reciprocal of \(F_g\); (2) makes their old forcing
constant. The same polynomial-contact divisibilities that establish the
two-run formula establish integrality in (4). Finally the cores within
a reversed block are \(3^{p-1-i}u\), and analogously for the other
two blocks. Substitution in the original core-pairing identity proves (3).

Let \(J''_r=(1+3^F wS)/2^r\) be the last one-run panel. Substituting
the two exact natural transports into (3) gives
\[
\boxed{\quad
J=\frac{R_1R_2}{2^{p+q}}J''_r
 +2^{L_2+F-p-q-r}3^{-O_2}wR_1Q
 +2^{L_1+E-p-q-r}3^{-O_1}vP.
\quad}
\tag{5}
\]
The powers in (5) are rational factors unless their exponents are
known nonnegative; that will hold in the family below. No real value
of an infinite series was used.

The full ternary clearing is visible. Put
\[
K_1=O_1+p-1,\quad K_2=O_2+q-1,\quad
\sigma_1=3^{p-1}P,\quad\sigma_2=3^{q-1}Q,\quad
a_i=3^{K_i}R_i/2^{n_i}.
\]
These are integers by the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/mixed_runs|two-run contact calculation]],
and
\[
3^{K_1+K_2}J
 =a_1a_2J''_r
 +a_1 2^{L_2+F-q-r}w\sigma_2
 +3^{K_2}2^{L_1+E-p-q-r}v\sigma_1.
\tag{6}
\]
Whenever the displayed binary exponents are nonnegative, this is an
integer identity with exact ternary valuation \(K_1+K_2\) on its
right side. The original \(J\) is a ternary unit. Thus dividing
that content gives the original value, not a gain in its norm.

## Literal natural controls through three reciprocal resets

Take any positive even integer \(b\), long depths
\[
(D,E,F,G)=(300b,450b,675b,2025b/2),
\]
and put the bridges
\(\mathcal B_{4b-1},\mathcal B_{6b-1},\mathcal B_{9b-1}\)
between them, where \(\mathcal B_k=(011)^k0\). Complete the
whole finite word by the author-tier-0
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|natural completion]].
The first two pd-prefix counts are those on the return-phase page;
the third is
\[
\left\lfloor\frac{783b/2-4}{5}\right\rfloor+1>54b.
\]
Later peaks and every short bridge peak are below the next long peak.
The completion bounds the entire remaining future. Hence the ranks
\[
4\leq p\leq\left\lfloor\frac{174b-4}{5}\right\rfloor+1,
\quad4\leq q\leq36b,\quad4\leq r\leq54b
\tag{7}
\]
all consist of actual pd rows. They include the three H1 block ranks
\((12b,18b,27b)\), the first reciprocal reset ranks, and the
following negative coefficients. Their depths are disjoint.

The first margin in (2) follows from
\(F-A\leq410b-1<462b-2=L_1+E\). The other two follow
by bounding each product degree by its reciprocal rank plus its bridge
length minus two. Thus (3)--(6) apply on the original trajectory.

Use the return-phase formulas with periods \(12b,18b,27b\).
Their exact binary excess function is denoted \(\chi_M\) there.
They give
\[
|R_1|,|R_2|>2^{-3b},\qquad0<P,Q<2,\qquad
J''_r>3^{675b-2}w/2^r,\quad v_2(J''_r)=\chi_{27b}(r).
\tag{8}
\]
For the second residual the exponent in its phase is at most
\(12b+1\); for the first it is at most the same bound. The valuation
of the last panel follows from its actual next long run, whose first
omitted zero occurs at \(L_3+G=2079b/2-2\), far beyond
\(r+\chi_{27b}(r)<81b\).

Let \(M_0\) be the first term of (5), and \(T_2,T_1\) its
second and third terms. Equation (8) and natural transport
\(v<2^{L_2+F}3^{-(O_2+E)}w\) give
\[
\frac{|T_2|}{|M_0|}
 <\frac{2^{696b-1}}{3^{687b-4}}<\frac14,\qquad
\frac{|T_1|}{|M_0|}
 <\frac{2^{1161b-3}}{3^{1145b-6}}<\frac14.
\tag{9}
\]
Both last inequalities follow already from \(3>2^{3/2}\).
Thus the endpoint terms cannot cancel the signed product:
\[
\operatorname{sign}J=\operatorname{sign}(R_1R_2),\qquad
|J|>3^{675b-2}w/2^{p+q+r+6b+1}.
\tag{10}
\]
The exact binary valuation is
\[
v_2(J)=\chi_{12b}(p)+\chi_{18b}(q)+\chi_{27b}(r)<57b.
\tag{11}
\]
Indeed \(M_0\) has that valuation, whereas \(T_2\) has valuation
at least \(603b-2\) and \(T_1\) at least \(337b-2\).
All reciprocals evaluated here are binary units.

Every original row and column has odd gcd one. It is enough to check
its square diagonal block: each has rank at least four and the actual
postexit pattern \(0110\). Its diagonal entry \(a=(e+2)/2\)
and the entry three places to its right satisfy
\(8a_4=27a+12\) and \(3\nmid a\). The first row and last
column contain this pair. Every other row or column contains \(a\)
and a pure product of its odd core and powers of two and three, coprime
to \(a\). The same argument holds at \(f,g\). Adjoining
other blocks cannot introduce an odd common divisor.

After full row, column, binary and ternary content removal, the
primitive magnitude is therefore
\[
\left|\frac{J}{2^{\chi_{12b}(p)+\chi_{18b}(q)+\chi_{27b}(r)}}\right|
 >\frac{3^{675b-2}}{2^{188b+1}}>3^{300b}=3^D.
\tag{12}
\]
The last inequality follows from \(3>2\) and
\(375b-2>188b+1\). The first depth is \(A\leq D\), and
the transported least-residue bound remains at most \((3^A-1)/2\).
Both thresholds are strictly below the corresponding actual value.
No binary or ternary content was counted twice.

At \((p,q,r)=(12b,18b,27b)\), all three finite reciprocal
residuals tend to zero. The canonical pd core ratios across both
gaps also tend to zero. Yet (12) keeps the primitive value divided
by its transported least-residue bound above two. Thus adding a
third vanishing residual and a second coherent contracting pair
does not repair the uniform local implication stated on the
return-phase page.

## Post-mortem and the next sampling condition

The three-run determinant is a genuine joint signed value. It does not
create the desired cancellation in (7): the two residuals multiply,
while the two endpoint terms retain smaller magnitudes and higher binary
valuations. The exact evaluated ternary content still returns the
original panel. This refutes the local supplier that infers a small
three-run panel from these finite return phases and pd blocks alone.
The written inequalities cover all ranks in (7); a finite minimum search
is not the argument.

The factorization also identifies its boundary. It relies on the oldest
rows not yet sampling the second bridge, the first condition in (2).
Once that condition fails, the extra literal term
\(3^{L_1-O_1}X^{L_1+E}P F_f\) enters the old forcing. It was
absent from (3); it cannot be dropped or called a small correction
without a new proof. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/coupled_panels|fully coupled formula]]
constructs that term with both incomplete convolutions on an
H1-forced selection. Its
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/sampling_controls|natural sampling controls]]
reject a local norm gain from first coupling and a discrete
sign-crossing repair. The whole H1 tail may supply an additional
constraint on the same signed value; that estimate remains open.
No abstract word is supplied as a natural H1 counterexample.

The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/evidence/_index|exact evidence]]
checks the same original matrices, all three terms of (5), the full
ternary clearing, signs, binary valuations and row/column content on one
retained four-run natural completion. The unbounded conclusions are
proved above and remain at author standing.
