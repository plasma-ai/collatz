---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/height_and_failures
title: Full height and failed occurrence implications
desc: |
  Signed heights, near-cycle dip bounds, and precise failures of the attempted bridges to unrestricted H2.
tags: []
sources: []
created: 2026-10-26T11:47:25Z
updated: 2026-10-26T11:47:25Z
---

# Full height and failed occurrence implications

***

The following arguments use the [common coordinates and sketch](_index.md).
The elementary identities are author-recorded. FLOOR is consumed only at
its current standing, from
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683's reciprocal-summability statement]].

## Absolute height


Write lambda=a_w/b_w, e=e_w/b_w, and Delta=Y_s-Y_t. Define

    K_(t,s)=|lambda-1|P_t+|(lambda-1)R_t+e|.

Then, for the primitive pair and exact precision already specified,

    h = 2^s K_(t,s)/(g_w 3^c),
    S = v+c log_2 3+log_2 g_w-log_2 K_(t,s).                 (5.1)

This follows directly by taking the absolute values of both raw
coefficients; no sign of A is presumed. For lambda>1, K=Delta, recovering
the expanding case of L4000. For lambda<1 put a=$1-\lambda$P_t. Then

    K=a+|Delta+a|=max(Delta+2a,-Delta),
    K>=|Delta|,       K>=|lambda-1|P_t.                       (5.2)

The potentially cancelling constant coefficient never cancels the
coefficient of the original seed. This is the obstruction to gaining
unbounded precision merely by changing to contracting words.

Conditional use of a held result, with its standing explicit: L683's
FLOOR is author-recorded, tier 0, with the warrant on its card. On a
hypothetical divergent positive orbit it gives sum 1/x_t<infinity.
Since Y_t<=z_t<=z_0Y_t, sum 1/Y_t also converges. The exact identity

    Y_t/P_t=product_(zero i<t)(1+1/Y_i)

then tends to a finite positive limit C. Thus log P_t=log Y_t+O(1), and
(5.2) yields, for *either sign* of A,

    S <= v+c log_2 3+log_2 g_w-log_2 Y_t
         -log_2 |lambda-1|+O(1).                            (5.3)

The O(1) depends on the fixed orbit, which is permitted; it does not
grow with t,s. This use of FLOOR neither raises its tier nor proves H2
occurrence. It shows precisely why the signed-height repair alone does
not remove the ancestry cost on the intended integer domain.


## Near-cycle windows


For the near-cycle branch there is a direct dip bound. For lambda>1 let
Z=e/$\lambda-1$=|z*_w|. If Z>=Y_t, then some j in (t,s] obeys

    Y_j <= (L/2)(2lambda-1)/(lambda-1).                       (7.1)

Indeed e is the sum, over zero positions, of half the following suffix
multiplier. Choose the largest such multiplier Lambda, attained just
after a zero at j. Then e<=L Lambda/2 and Y_s>=Lambda Y_j. The hypothesis
gives Y_t<=e/$\lambda-1$, hence
Y_s=lambda Y_t+e<=e(2lambda-1)/$\lambda-1$. Combining proves (7.1).
For lambda>=2 this gives Y_j<=3L/2. No linear-forms theorem is needed.

The ancestry ratio is

    2^tau=(Y_t+Z)/(1+Z).

When Z>=Y_t it lies in [1,2]. But then

    e <= Y_s-Y_t <= 2e,

so the remaining surplus still needs v+c log_2 3+log_2 g to beat
log_2 e. Cheap ancestry alone does not supply precision.

First tests use balanced words with O ones and L=floor(O log_2 3),
with prefix counts floor(i O/L). A preceding $1110$^m is chosen so
Y_t<=Z but the next such prefix would exceed Z; the following bit is an
immediate mismatch. All data are exact; the table's logarithms are
diagnostics. The evidence retains the actual constructors.

| $O,L$ | ancestry tau | numerical g | full surplus |
| --- | ---: | ---: | ---: |
| $12,19$ | 0.909 | 1 | -3.990 |
| $53,84$ | 0.759 | 1 | -6.008 |
| $306,484$ | 0.676 | 244-bit integer | +234.286 |
| $15601,24726$ | 0.829 | 1 | -14.816 |

The positive row is an actual repeated-word/content effect $\gcd(O,L)=2$,
not a generic consequence of cheap ancestry. The first and last rows
show why that consequence cannot be assumed. The separate dip-lemma
test checks 1,663 near-cycle cases exactly.

The broad regular/dip split is **open at its clock transfer**. A bound
by L^(1+kappa) does not supply a bound by j^(1+kappa) when the maximum
suffix begins near t and s-t is unrestricted. The converse use is also
invalid: even w=1110 at Y_t=1 has small internal values but Z=8/11<Y_t.
One cannot assert that the polynomial-value branch has near-cycle
windows merely from being that branch.

There is a valid late-time sharpening under FLOOR. Put

    H_(t,s)=product_(zero i in [t,s))(1+1/Y_i),
    eta_t=exp(sum_(zero i>=t)1/Y_i)-1 -> 0.

Then Y_s=lambda Y_t H_(t,s), e=lambda Y_t(H_(t,s)-1), and Z>=Y_t implies,
once eta_t<1,

    1<lambda <= 1/(1-eta_t),
    Y_s/Y_t <= (1+eta_t)/(1-eta_t).                           (7.2)

This correctly says that late windows with cheap ancestry have nearly
unit multipliers and nearly equal formal endpoint sizes. What is
missing is a relation between eta_t, the return length, and the actual
H2 times. FLOOR gives convergence, not that rate. A Baker/Rhin-type
estimate would give a lower bound on |lambda-1| in terms of L, but it
does not by itself supply the missing clock relation. No such external
estimate is imported here; a proposed use requires those additional hypotheses.


## Failure points and possible repairs

| Attempted link | Missing input and standing | What would reopen it |
| --- | --- | --- |
| Common-multiplier gcd is a proxy for new content | False. Equal length and odd count can give huge multiplier gcd but content one. | Use L4300's exact inherited content and primitive determinant. |
| Arithmetic backward agreement is literal repetition | False for unrestricted gaps; the positive witness and neutral-tail construction have no matched odd suffix. | Unit-gap coding is valid, or a new analysis must retain arithmetic cancellation. |
| Random finite avoidance gives an all-span content obstruction | Unproved. A span cap omits future intervals and new determinant divisors. | Prove a uniform extension estimate at every interval; finite sampling is insufficient. |
| A window-length dip bound gives an absolute-time bound | Unproved: the witness may lie near the left cut while the right cut is arbitrarily far away. | Bound window length against witness time, or avoid this transfer. |
| A polynomial-size dip implies the near-cycle hypothesis | False: at Y_t=1, w=1110 has small internal values but Z=8/11<Y_t. | Supply a separate structural hypothesis selecting near-cycle windows. |
| H2 implies low factor complexity | False on formal tapes; encoded de Bruijn tapes have p(4k)>=2^k. Unknown when conditioned on a divergent positive integer orbit. | A genuinely integer restriction on the tape's complexity or a high-complexity supplier. |
| Three-adic residue controllability forces useful actual returns | Unproved. Chosen words or varying finite positive lifts do not select the future of one integer. | Couple precision and height with actual occurrence. |
| The growth charge contradicts cofinality | False as an inference: arbitrarily sparse clocks obey the lower gap bound. | An additional upper gap/growth constraint or an accounting argument that charges a finite resource. |

For the first row, exhaustive splits of a fixed random block tape include a
126-bit common multiplier gcd at cuts $0,120,240$, with both component
contents and concatenated content equal to one. The exact inherited-content
counterfamily $u=(110)^m,v=(101)^m$ in
[[theory/g2_divergence/L4300_exact_concatenation_content/_index|L4300's proof]]
shows the opposite possibility: large content can remain inherited.

The low-complexity supplier is already recorded in
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/escape_time_complexity_floor/_index|the escape-time complexity floor, bounded-depth Corollary B2]].
In the present notation, a global one-run ceiling $V\ge2$,
$\gamma=V\log_2(3)/(V+1)-1$, and a repeated length-$n$ factor at
$t<s$ give $M-\log_2h\ge n-\gamma s-O_V(1)$.
Pigeonholing $s\le p(n)$ excludes $\liminf p(n)/n<1/\gamma$ for a
divergent positive orbit. This restricted result is not coverage of H2.
The retained Fibonacci-block test calibrates it; the high-complexity
de Bruijn construction tests its exact boundary.

At critical mechanical growth $O_t=\lfloor t/\log_2 3\rfloor$,
$1/3<P_t\le1$ and affine composition gives
$z_t\le z_0+(3/2)N_0(t)=(0.55361\ldots+o(1))t+z_0$.
Distinct positive integer values cannot all fit this envelope. This is a
valid integer packing argument but adds no exclusion beyond FLOOR's bounded
carry product, which already forces $P_t\to\infty$ for a divergent
positive orbit. No such upper envelope is proved for general H2.

The exact all-prime and formal-factor results repair the algebraic part of
the sketch; they do not imply that every content supplier fails. In
particular no universal visible-form barrier is retained as proved.
