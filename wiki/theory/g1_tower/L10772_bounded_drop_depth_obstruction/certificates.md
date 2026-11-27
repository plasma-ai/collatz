---
name: theory/g1_tower/L10772_bounded_drop_depth_obstruction/certificates
desc: |
  Exact rational base certificates and monotone infinite tails for native
  bounded-drop depth exclusions.
tags: []
sources: []
created: 2026-10-28T23:23:54Z
updated: 2026-10-28T23:23:54Z
---

# theory/g1_tower/L10772_bounded_drop_depth_obstruction/certificates

***

The native inequalities in [the proof](_proof.md) give sufficient cutoffs
for cycles with at most $R$ letters above the floor:

| $h$ | $R=1$ | $R=2$ | $R=3$ | $R=5$ | $R=10$ | $R=32$ |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 130 | 213 | 300 | 485 | 981 | 3441 |
| 2 | 119 | 192 | 270 | 435 | 883 | 3135 |
| 4 | 109 | 171 | 239 | 384 | 784 | 2825 |
| 8 | 98 | 150 | 207 | 331 | 681 | 2509 |

A cell $d_0$ excludes every integer $d\ge d_0$. These cutoffs are sufficient,
not asserted optimal, and apply to the native sign only.

## A short two-drop certificate

Take $h=1$, $R=2$, $d_0=213$, $T_0=119280$, $M_0=340$ and $C_0=1080$.
Since $\ln2>2/3$ and $\theta<8/5$, exact integers verify

$$(2^{340}-1)^{10}>1080^{10}(213\cdot119280)^{133},$$

$$(1+(8/5)213)340<119280,$$

$$(3^{213}-2)^{10}>1080^{10}(213\cdot119280)^{133}. \tag{1}$$

For $d\ge213$ put $v=d/213$ and $T(d)=T_0v^2$. Then

$$\log_2(1+C_0(dT(d))^\alpha)
<M_0+3\alpha\log_2v,$$

$$1+(8/5)d\le(1+(8/5)213)v.$$

The quotient $(M_0+3\alpha\log_2v)/v$ decreases for $v\ge1$, because
$3\alpha/\ln2<3\alpha(3/2)<M_0$. Thus the period bound forces $t<T(d)$;
the ratio of its right side to $t$ decreases on this range.

The last inequality in (1) excludes $d=213$ and persists at larger integer
depths. Indeed $3^d-2$ grows by a factor greater than three, whereas

$$(1+1/d)^{3\alpha}<(1+1/d)^{40}
\le\frac d{d-40}<3.$$

This supplies the entire tail, rather than a finite scan.

## General certificate format

The shared evidence retains every tuple $(h,R,d_0,M_0,T_0)$ in
[the certificate input](../../../research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/assets/bounded_drop_certificates.json). Put

$$\theta_+=317/200,\quad \ell_-=693/1000,\quad
C_0=360R/\ell_-,\quad
G_0=\frac1h\sum_{j=0}^{R-1}(d_0\theta_+/h)^j.$$

The rational constants satisfy $\theta<\theta_+$ and $\ln2>\ell_-$:
$3^{200}<2^{317}$ verifies the first, and a positive partial sum of the
atanh series at $1/3$ verifies the second.

Each tuple satisfies

$$1+C_0(d_0T_0)^\alpha<2^{M_0},\qquad G_0M_0<T_0,$$

$$3^{d_0}-2^h>C_0(d_0T_0)^\alpha,\qquad
M_0>\frac{\alpha(R+1)}{\ell_-},$$

$$d_0>\lceil\alpha(R+1)\rceil,\qquad
\frac{d_0}{d_0-\lceil\alpha(R+1)\rceil}<3. \tag{2}$$

The fractional powers in (2) are verified by raising to the tenth power
and clearing rational denominators.

For $v=d/d_0\ge1$, choose $T(d)=T_0v^R$. The geometric factor in the period
bound is at most $G_0v^{R-1}$, and its logarithmic factor at $T(d)$ is below
$M_0+\alpha(R+1)\log_2v$. The quotient of this last expression by $v$
decreases, by (2). Hence the period bound forces $t<T(d)$.

For completeness, $M(t)/t$ decreases for $t\ge1$ at these depths:
$d\ge4$ and $C_0>1$ give
$M(t)>\alpha\log_2d\ge2\alpha>\alpha/\ln2$, while
$tM'(t)<\alpha/\ln2$. Finally the last comparison in (2) bounds the growth
of $(dT(d))^\alpha$ by a factor less than three per depth, while
$3^d-2^h$ grows by a factor greater than three. This proves every infinite
tail in the table.

## Evidence and limitations

Run the full command on the
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|shared
evidence page]]. It reads the retained exact tuples and verifies (1)--(2)
directly. It does not accept a cached success flag or use floating logarithms.
The monotone-tail deduction is the author proof above; the numerical checks
alone are not an independent verification of that deduction.
