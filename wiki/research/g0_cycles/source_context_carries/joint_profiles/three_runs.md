---
name: research/g0_cycles/source_context_carries/joint_profiles/three_runs
desc: "An exact three-run residual and its conditional ordinary exclusion, with the nonunit cancellation guard."
tags: []
sources: []
created: 2026-10-29T23:54:08Z
updated: 2026-12-04T02:12:50Z
---

# research/g0_cycles/source_context_carries/joint_profiles/three_runs

***

For $w=(22)^p(122)^{2s}(1122)^r$, $p,s,r\ge1$, direct geometric sums
give the block numerators

$$\rho((22)^p)=16^p-9^p,\quad
\rho((122)^{2s})=\frac{23(32^{2s}-27^{2s})}{5},\quad
\rho((1122)^r)=\frac{73(81^r-64^r)}{17}.$$

Combining these by $\rho(ab)=3^{K(b)}\rho(a)+2^{A(a)}\rho(b)$ gives

$$85\rho(w)+365D=18\cdot3^{4r}J(p,s),$$

$$J=42\cdot2^{4p+10s}-17\cdot2^{4p}3^{6s}-25\cdot3^{2p+6s}>0.$$

The positivity follows from $2^{4p}>3^{2p}$ and $2^{10s}>3^{6s}$.
Ordinary admission $D\mid\rho(w)$ therefore forces $D\mid J$.
The half factor $M=2^{2p+5s+3r}+3^{p+3s+2r}$ divides $D$, and admission
modulo $M$ forces $M\mid J$. Both $D$ and $M$ are coprime to eighteen.
The converses cannot cancel the factor $85$ when five or seventeen divides
the modulus.

The exact calibration covers $1\le p,s\le24$ and every $r\ge1$ for which
$D>0$: $27681$ words, $471$ direct physical-word reconstructions, $8184$
nonunit-$85$ cases, and no half-factor residual hit. The bound on $r$ in
this finite box comes from the actual decreasing ratio $(64/81)^r$;
the code rejects an unfinished search. This finite result alone proves
no unbounded exclusion.

[[theory/g0_cycles/L13046_three_run_paired_exclusion/_index|L13046 gives
the separate conditional ordinary exclusion]]: block divisibility forces
$K<3\log_2x+12$, while the retained effective measure bounds
$x<8192K^{14}$ and the retained finite-period result gives $K\ge8192$.
The constants are incompatible. The result retains both premises'
standing and does not derive arbitrary paired-word coverage from this
three-run calculation.
