---
name: theory/g0_cycles/L2836_joint_defect_terminal_count
desc: "Joint endpoint defects preserve integer seams and give an exact ternary interval count with at most one unit reversal."
tags: []
sources: []
id: L2836
statement: |
  Let d be positive odd, e,f positive t-letter words of sums
  E=a+h,J=a-h with h>=0, and D=2^a-3^t>0. Put A=3^t,
  q=2^h,P=2^E,B=rho(e),C=q*rho(f),F=B+C,G=B-C.
  For sum-closed ordinary pairs x->X,y->Y, necessarily S=dF/D
  is integral. When S is integral, all reversing ordinary pairs
  are parametrized by the odd integers X with PX=dB modulo A
  in the open interval I defined in the conventions. For the
  suffix residue R_j modulo 2*3^j, their exact survivor count is
  N_j=max(0,ceil((sup I-R_j)/(2*3^j))
  -floor((inf I-R_j)/(2*3^j))-1), with zero for empty I.
  One has N_(j+1)<=ceil(N_j/3) and
  N_t<=ceil(d*((3/2)^t-1)/(4*3^t)); in particular N_t<=1 at d=1.
  The joint defect recurrences, defect quantization and lift formula
  in the conventions hold for the actual ordinary paths.
status: proved
tier: 0
depends_on: [L2830]
created: 2026-10-27T13:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2836_joint_defect_terminal_count

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2836_joint_defect_terminal_count/_proof|_proof]]: Joint endpoint defects preserve integer seams and give an exact ternary interval count with at most one unit reversal.

***

**Conventions.** Let

$$
I_{\rm pos}=\left(\max(0,dB/P),\ \min(S/q,(AS+dB)/P)\right).
$$

Intersect this interval with the open interval between
$S/(2q)$ and $(AS+2dB)/(2P)$ to obtain $I$.
For the suffix $v$ of $e$ of length $j$ and total $E_v$,
$R_j$ is the least positive odd residue satisfying
$2^{E_v}R_j\equiv d\rho(v)\pmod{3^j}$; $R_0=1$ modulo two.

For arbitrary actual paths of these words, define
$h_i=h+\sum_{j<i}(f_j-e_j)$, $\ell_i=\max(-h_i,0)$,
$r_i=\max(h_i,0)$, $\alpha_i=e_i+\ell_i-\ell_{i+1}$,
$S_i=2^{\ell_i}x_i+2^{r_i}y_i$, $T=S_t$, $X=x_t$,
$\varepsilon_i=S_i-T$, and $\delta_i=y_i-X$. Then

$$
3\varepsilon_i=2^{\alpha_i}\varepsilon_{i+1}
 +(2^{\alpha_i}-3)T-d(2^{\ell_i}+2^{r_i}),
$$

$$
3\delta_i=2^{f_i}\delta_{i+1}+(2^{f_i}-3)X-d.
$$

Also $dF=DS_0-2^a\varepsilon_0$, and $D\mid dF$ if and only if
$2D\mid\varepsilon_0$. If the canonical half starts are lifted by
$2^{E+1}k,2^{J+1}l$, then
$\varepsilon_0=\varepsilon_{\rm can}+2D(qk+l)$.

**Dependency role.**
[[theory/g0_cycles/L2830_complementary_path_lattice/_index|L2830]] supplies
the established ordinary pair and prefix-residue conventions. The terminal
coordinates give the same membership test. The quantitative bound and
joint defects do not evaluate the remaining single unit candidate.

**Standing.** Complete author-recorded arithmetic proof, tier 0. The [proof](_proof.md)
contains the argument. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/evidence/_index|exact evidence]] checks the retained witnesses
and finite domains without asserting the open unit exclusion.

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/evidence/main.py
```

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|joint-defect and cyclic-phase sketch]] states the
remaining source-to-target gap and the scope of the controls.

## Roadmap

The stated joint-defect interval count is closed at author standing (tier 0; no independent review or Lean formalization). Evaluating or excluding the remaining single unit candidate in [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|the joint-defect and cyclic-phase sketch]] remains open.
