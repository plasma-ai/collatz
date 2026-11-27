---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase
desc: "Joint integer defects and cyclic residue weights isolate a last unit candidate; two proposed exclusions are refuted."
tags: []
sources: []
created: 2026-10-27T12:59:00Z
updated: 2026-10-27T13:11:42Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/evidence/_index|evidence/]]: Exact witnesses, independent path counts, cyclic residues and certified finite-control inputs for the defect-phase argument.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/finite_controls|finite_controls]]: Exact minimum bounds, reduced-cell deduplication and bounded first tests, with their exploratory limits explicit.

***

The target remains a shorter positive ordinary half cycle from a globally
least primitive literal-unit source in the nonconstant-height even-even
class. The joint defect recurrence is explicit and gives an exact count.
Its unit bound is **at most one**, not zero. Two natural ways to remove
that last candidate are false. The exact sum-closed cyclic phase repair
remains open and has passed its finite first tests.

## Complete argument and standing

1. A scoped source is one connected positive ordinary $3x+1$ cycle,
   with primitive period $2t$, exponent total $2a$ and
   $3^t<2^a<4^t$. Its coupled sum is periodic, its difference is
   antiperiodic, and it satisfies both conductors $D=2^a-3^t$ and
   $M=2^a+3^t$. The
   [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/full_m_transfer|held reduction]]
   uses the actual source seam.
2. The complete interior identity of
   [[theory/g0_cycles/L2832_interior_signed_cut_identity/_index|L2832]]
   supplies exact signed weights for every legal periodic strip path.
   **Open:** a nonzero ordinary target count from the same source.
   The required cleared modulus is $KD$, not $D$ alone.
3. Once such a path is supplied,
   [[theory/g0_cycles/L2123_dyadic_strip_target_consumer/_index|L2123]]
   gives its positive ordinary target and
   [[theory/g0_cycles/L2111_half_cell_target_equivalence/_index|L2111]]
   gives primitive period dividing $t$, strictly below $2t$, avoiding one
   and disjoint from the source. Global leastness gives the contradiction.
   The consumer has no remaining gap. The supplier restricted to the
   stated least-source premise is logically equivalent to that restricted
   reconstruction target: each would rule out that premise. No independent
   strength ruling or keystone claim is made.
4. A second route counts a larger domain of complementary ordinary finite
   paths. [[theory/g0_cycles/L2830_complementary_path_lattice/_index|L2830]]
   supplies its complete lattice. An actual source supplies an exchanged
   pair and a strict reversal. The filtered zero-count assertion
   [[theory/g0_cycles/L2831_unit_complementary_reversal_exclusion/_index|L2831]]
   would exclude the source without using leastness. It remains open.
5. [[theory/g0_cycles/L2836_joint_defect_terminal_count/_index|L2836]]
   constructs the joint prefix recurrence, preserves endpoint coordinates
   and actual integer seams, and proves a quantitative bound of one unit
   reversal per fixed word. **Open:** exclude that residue from the strict
   reversal interval on the exactly sum-closed face, including actual
   sources with closing defect zero.
6. [[theory/g0_cycles/L2839_cyclic_noaddition_characterization/_index|L2839]]
   proves an all-cut language restriction. Its addition-only weights are
   constant at unit forcing. The varying cyclic-carry weight of
   [[theory/g0_cycles/L2840_cyclic_residue_phase_identity/_index|L2840]]
   evaluates to the full return lift. **Open:** an inequality for the
   actual prefix digits or a cross-word weighted identity that supplies
   the missing zero/nonzero count. No such evaluation is asserted.

The third step makes source and target counting domains explicit. The
fourth route is a sufficient stronger exclusion, not a construction of a
half target. A source-dependent homogeneous identity could still prove
the target: for example, an identity $N_{\rm source}=2N_{\rm target}$
would suffice from $N_{\rm source}>0$. The fact that it also holds when
both counts vanish is not a barrier. No such identity is known here.

## Exact defects and the surviving residue

Orient $w=ef$ with half totals $a+h,a-h$, $h\ge0$. Put
$A=3^t$, $q=2^h$, $P=2^{a+h}$, $B=\rho(e)$,
$C=q\rho(f)$, $F=B+C$, $G=B-C$. For actual ordinary paths
$x\to X,y\to Y$ define

$$
\varepsilon=x+qy-qX-Y,\qquad \delta=y-X.
$$

L2836 retains the fixed endpoint coordinates $T=qX+Y$ and $X$ while
inserting or deleting prefixes. Its affine recurrences do not assume
that shortened paths have periodic sums. The exact relations are

$$
dF=D(x+qy)-2^a\varepsilon,\qquad
D\mid dF\ \Longleftrightarrow\ 2D\mid\varepsilon.
$$

At $\varepsilon=0$, $S=dF/D$ is an integer. All strict reversals are
the odd integers $X$ satisfying $PX\equiv dB\pmod A$ in

$$
I=\left(\max(0,dB/P),\min(S/q,(AS+dB)/P)\right)
\cap\left(\min(b_0,b_1),\max(b_0,b_1)\right),
$$

where $b_0=S/(2q)$ and $b_1=(AS+2dB)/(2P)$. Suffix insertion
retains one residue class modulo $2\cdot3^j$ at stage $j$. For
$I=(l,u)$ its count is

$$
N_j=\max\left(0,\left\lceil\frac{u-R_j}{2\cdot3^j}\right\rceil
-\left\lfloor\frac{l-R_j}{2\cdot3^j}\right\rfloor-1\right).
$$

One has $N_{j+1}\le\lceil N_j/3\rceil$, and the total interval width
gives $N_t\le1$ at $d=1$. A single atom can survive every ceiling.
There is no valid rounding argument from this estimate to zero.
All these formulas are ordinary integer statements; a rational or
2-adic path cannot supply a counted atom without the full residue.

The
[[theory/g0_cycles/L2834_reversal_window_collapse/_index|window collapse]]
shows that if $|dG|\le2^{h+2}A$, every reversal has $\delta=0$.
On those words the exclusion is exactly source nonexistence, not an
induction on nonzero closing defects. Outside that range, nonclosed
pairs are possible. The forcing-187 pair has one final atom after
successive counts $5,2,1$ and has $\delta=24$.

## Repairs tested at their exact scope

| Proposed input | Standing | Exact consequence |
| --- | --- | --- |
| No additions in the two selected inverse half recursions prevent reversal | Refuted, L2837 | At $d=7$, $(t,a,h)=(17,27,1)$ and canonical starts $(3175,1615)$ give $U_0=-55,U_t=47$, ordinary $S=6405$ and $\delta=2$. The same word has integral unit sum 915. |
| Canonical unit starts and $\varepsilon\le0$ prevent reversal | Refuted, L2838 | At $(t,a,h)=(29,46,2)$, starts $(2347,581)$ give $\varepsilon=-66$, $U_0=23,U_t=-121$. Its periodic sum is nonintegral. |
| A fixed sign cone for either prefix defect | Refuted | The sum-closed unit pair $(19,27)$ has epsilon values $0,66,-54,-16,-43,0$; the sum-closed unit pair $(463,927)$ has both delta signs. |
| Halve the scalar sum cycle with forcing $1+2^H$ and apply reversal exclusion again | Refuted, L2841 | A positive integer six-cycle has differences $7,-7$ after halving. Its original unit difference is nonordinary. |
| All inverse additions zero imply all cyclic carries nonnegative | Refuted at ordinary-sum scope, L2840 proof | The unit word of L2837 has ordinary $S=915$ and cyclic carries from $-2$ to $4$, but fails full $M$ integrality. |
| All cyclic cuts addition-free, with exact sum closure and the original filters | Open | L2839 reduces positive forcings to $d=1$, or $d=7$ with no letter two. Both branches have been tested on actual finite paths; no general exclusion follows. |

The forcing-7 witness does not close a source and uses no leastness.
The negative-defect witness is literal unit but misses the divisible
$\varepsilon=0$ face. Its defect under positive ordinary lifts becomes
$-66+2D(4k+l)$, so it cannot be moved onto that face. The cyclic-carry
counterexample keeps ordinary sum but fails the other conductor.
These are refutations of specific auxiliary assertions, not of the target.

## Weights on the complete cells

Let $C_d(w)$ require zero additions in every prefix insertion in every
cyclic rotation of $w$, and let $W_{\rm add}$ be their sum. Below mean
exponent two, L2839 gives

$$
C_d(w)\quad\Longleftrightarrow\quad
d=1\ \text{or}\ (d=7\ \text{and no letter of }w\text{ is }2),
$$

for positive odd $d$ coprime to three. At unit forcing the entire array
of additions is zero; any function of that array is constant within a
fixed cell. The complete rooted full-source first tests are

| $(t,a,d)$ | Full words | Half-swap fixed words | Full words with $C_d$ | Sum of $W_{\rm add}$ |
| --- | ---: | ---: | ---: | ---: |
| $(3,5,1)$ | 0 | 0 | 0 | 0 |
| $(3,5,59)$ | 36 | 0 | 0 | 1254 |
| $(4,7,1)$ | 0 | 0 | 0 | 0 |
| $(4,7,11)$ | 8 | 0 | 0 | 72 |

The unit cells being empty does not evaluate an identity conditional on a
hypothetical unit source. The addition weight itself is zero there for
every word, whether or not it would be a source.

A weight using cyclic residue phases does vary. Let $n=2t,K=2a$,
$L=2^{K+1}$, and let $r_i$ be the canonical full-word residues. Define
$k_i=(2^{w_i}r_{i+1}-3r_i-d)/L$ and
$W=\sum_i3^{n-1-i}2^{\sum_{j<i}w_j}k_i$. L2840 proves, when
$D\mid dF$,

$$
\lambda=\frac{R-r_0}{2D}\in\mathbb Z,\qquad
W=-D\lambda,\qquad x^*=r_0+L\lambda/M.
$$

Full ordinary source integrality is exactly $M\mid\lambda$.
This preserves the missing conductor, but supplies no extra inequality.
At an actual source $k_i=3p_i-2^{w_i}p_{i+1}$, $p_i\ge0$.
The zero-lift case has not been excluded. Thus this linear weight is a
precise return identity, not the required nonzero half contribution.

## Controls and next mathematical test

[[theory/g0_cycles/L2835_forcing_conductor_reduction/_index|L2835]]
explains the changed-forcing scaling: for a source coprime to $d$,
$d=d_Dd_M$ and its half targets are $d_M$ times the targets at $d_D$.
Being noncoprime to the forcing does not imply a repeated word.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/finite_controls|finite-control analysis]]
keeps deduplication, exact minimum bounds, first-test scopes and the
distinction between primitive word period and forcing coprimality.

The prefix/defect identities transport to $3x-1$ and $5x+1$.
The retained natural cycles have primitive totals $(2,3),(7,11)$ and
$(2,5),(3,7)$ respectively, outside the primitive even-even source
domain. Repetition does not create a scoped primitive source. The
original $(10,16)/(23,37)$ one-sided conductor controls, and the
different successful and failed padding scopes of L1077/L1078, retain
their limits in the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/_index|parent sketch]].
No omitted parity or constant-height case is supplied here.

The exact next link is a restriction on the selected prefix digits or
cyclic phases **on $\varepsilon=0$ at $d=1$**, which either excludes
$R_t+2A\mathbb Z$ from $I$ after the original filters or yields a
cross-word identity with a nonzero source term and a legal periodic
ordinary target term. The all-cut test repairs the changed-forcing
surrogate, while L2838 forces an exact congruence face rather than a
sign neighborhood. These are concrete surviving constraints. No
phase inequality, nonlinear identity or target count evaluation is
proved. The line is open; the tested repair has not been refuted.
