---
name: theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_proof
title: "A short boxed predecessor floor of exponent 21/32 \u2014 argument"
desc: "An exact 162-class certificate constructs fertile short predecessors; the same minimum-of-lifts kernel has a three-quarter ceiling."
created: "2026-10-27T01:20:00Z"
updated: 2026-10-27T01:22:07Z
---

# A short boxed predecessor floor of exponent 21/32 — argument

[[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|Claim and standing]]

## Exact certificate

Put \(\theta=21/32\), \(\lambda=2^\theta\), and
\(t(1)=1/32\), \(t(e)=e-\log_2 3\) for \(e\ge2\).
The asset `assets/boxed_243_21_32.json` under the shared evidence contains
one positive rational \(c_m\) for each of the 162 fertile residues modulo 243.
Its minimum is 1 and its maximum is
\(424413086215/68719476736<16\).

For each class \(m\), start with \(e_0=1\) if \(m=2\pmod3\),
and \(e_0=2\) otherwise. Among \(e_0,e_0+2,\ldots,e_0+52\),
retain the eighteen exponents for which
\(r_e=((2^e m\bmod243)-1)/3\) is fertile. The exact row inequalities are

\[
 \sum_e w_e\min_{j=0,1,2}c_{r_e+81j}\ge c_m,
 \qquad 0<w_e\le2^{-\theta t(e)}.
\]

The checker derives denominator-\(2^{48}\) weights and proves their
soundness using integer powers. For \(w=a/b\), these tests are
\(a^{1024}2^{21}\le b^{1024}\) when \(e=1\), and
\(a^{32}2^{21e}\le3^{21}b^{32}\) otherwise.
The minimum row surplus is exactly

\[
 \frac{223959629327957747184957}{19342813113834066795298816}>0.
\]

All rows, weight inequalities and vector entries are re-read and checked;
a saved success report is not an input.

## Constructive induction

For a fertile odd nonperiodic root \(u\), define \(Q_u(y)=\{u\}\)
for \(0\le y\le54\). For \(y>54\), take the union of
\(Q_{u_e}(y-t(e))\) over the eighteen fertile children
\(u_e=(2^eu-1)/3\), attaching their paths to \(u\).
Each recursive budget stays positive and decreases by at least \(1/32\).
Two child cones cannot intersect: deterministic forward iteration would
force a return to the nonperiodic root. Descendants of that root are also
nonperiodic. Thus every leaf is a distinct ordinary fertile odd integer.

For \(e\ge2\),
\(2^{y-t(e)}u_e<2^yu\); for \(e=1\),
\(2^{-1/32}(2u-1)/3<u\). The attached edge has unshortened peak
\(2^eu\le2^yu\), since a split occurs only at \(y>54\ge e\).
Consequently every path stays below \(2^yu\).
Its odd depth is at most \(\lceil32\max(0,y-54)\rceil\).

The base interval and the certified rows give, by induction,

\[
 \#Q_u(y)\ge \frac{2^{-54\theta}}{c_{\max}}
                  c_{u\bmod243}2^{\theta y}.
\]

The minimum in a row is at most the entry of its actual integer child.
No monotonicity of the sets \(Q_u(y)\) in \(y\) is assumed.

For an arbitrary fertile odd \(b\), its three integral odd children of
exponent at most 6 include two fertile ones. At most one can be on a cycle
through \(b\). Choose a nonperiodic fertile child \(u<64b/3\).
For \(X\ge64b\), apply the construction at \(y=\log_2(X/u)\)
and append this edge. The constant is bounded below by

\[
 \frac{2^{-54\theta}}{c_{\max}}(3/64)^\theta>2^{-46},
\]

since \(54\theta<36\), \(c_{\max}<16\), and
\((3/64)^\theta>1/64\). The extra edge gives the stated depth.

## Ceiling of this kernel

For \(Q=3^d\), \(q=Q/3\), define the same operator with exact weights
and minima over \(r,r+q,r+2q\). For any fixed exponent \(e\), eligible
root classes map bijectively to fertile residues \(r\pmod q\): the inverse
is \(m=2^{-e}(3r+1)\pmod Q\). Therefore, even when all exponents are admitted,

\[
 \sum_m(F_\theta c)_m
 =\left(\sum_{e\ge1}2^{-\theta t(e)}\right)
      \sum_{r\bmod q,\ 3\nmid r}\min_jc_{r+jq}
 \le\frac{\sum_e2^{-\theta t(e)}}3\sum_m c_m.
\]

For \(\theta\ge3/4\), allowing \(t(1)=0\) only increases the sum,
and

\[
 \sum_e2^{-\theta t(e)}
 \le1+\frac{3^{3/4}}{2^{3/4}(2^{3/4}-1)}
 <\frac{1141587}{381587}<3.
\]

The strict comparison follows from
\(3^{3/4}<57/25\), \(2^{3/4}>1681/1000\), each checked by fourth
powers. A positive \(c\) with \(F_\theta c\ge c\) is impossible.

The retained finite supersolutions also rule out exponent \(21/32\)
at modulus 81 and \(43/64\) at modulus 243 for the 54-shift kernel.
Their assets use certified *upper* weights and satisfy \(F c_*<c_*\).
If a positive subsolution \(z\) existed, choose a class maximizing
\(z_m/(c_*)_m\); monotonicity and homogeneity contradict its row.
This is an exact finite failure, not a numerical eigenvalue assertion.

## Controls

The 486 constructed boxes check all 162 classes at \(y=54,55,58\),
with integer-power budget comparisons, distinct leaves and exact ceilings.
These support the induction; they do not prove the infinite statement by
sampling. Fertility, inverse subtraction and the certificate belong to
\(3x+1\). No floor for either comparison map is inferred.
