---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height
desc: "Literal corrections at changing half discrepancies, exact affine reachability and its integer-selection gap, with full inverse lifts and scoped counterexamples."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-31T22:10:48Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height

[[research/g0_cycles/uniform_gcd_cycle_exclusion/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/diagnostics|diagnostics]]: Exact literal decoding, local and global scope tests, adjacent determinants, and rational denominator controls for the reconstruction sketch.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/_index|evidence/]]: Self-contained exact checks for the changing-height claims, corrected decoder and rational controls; no scratch dependencies.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/_index|sum_fold_complement/]]: The constant-height sum-fold complement: exact source normalization, conditional height descent, and the remaining forcing-one divisibility problem.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/twisted_differences|twisted_differences]]: Twisted divisibility, constant-height transition graphs, and the exact limits of separate conductor tests and coordinate splicing.

***

The target remains
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526: every positive
shortcut periodic point is 1 or 2]]. This argument chooses a hypothetical
nontrivial positive integer cycle of least primitive odd period and seeks
either a nonzero integer residual of absolute value below one or a
strictly shorter nontrivial positive integer cycle. Every retained new
result is author-recorded, tier 0.

There are actual corrections at changing heights:
[[theory/g0_cycles/L1077_padded_excursion_integer_descent/_index|the padded height-three family closes globally]], and
[[theory/g0_cycles/L1079_explicit_dyadic_quotient_folds/_index|the two larger rational witness words have explicit dyadic quotient targets]].
The unresolved step is a uniform choice of useful target words from
the full integer source. [[theory/g0_cycles/L1080_affine_reconstruction_denominator_criterion/_index|The affine reconstruction criterion]]
solves coefficient transport once such a target is given; it does not
choose it. [[theory/g0_cycles/L1081_integral_sum_half_target_supplier/_index|An integer sum loop alone fails to supply a target]].

## Full constrained interface

For a positive exponent word $w=(e_0,\ldots,e_{2t-1})$ of total
$2a$, use $E_j=\sum_{i<j}e_i$ and

$$
\rho(w)=\sum_{j<2t}3^{2t-1-j}2^{E_j},\quad
D=2^a-3^t>0,\quad M=2^a+3^t,\quad
x_i=\frac{\rho(\sigma^iw)}{DM}.
$$

Let $h_i=\sum_{j<t}e_{i+j}-a$, $m_i=\min(h_i,0)$,
$H_i=|h_i|$, $f_i=e_{i+t}$. Then
$h_{i+t}=-h_i$ and $h_{i+1}-h_i=f_i-e_i$.
Define

$$
S_i=2^{-m_i}(x_i+2^{h_i}x_{i+t}),\qquad
U_i=2^{-m_i}(x_i-2^{h_i}x_{i+t}),
$$

$$
Q_i=1+2^{H_i},\quad
C_i=2^{\max(-h_i,0)}-2^{\max(h_i,0)},\quad
\alpha_i=e_i+m_{i+1}-m_i.
$$

Direct substitution gives the exact equations

$$
2^{\alpha_i}S_{i+1}=3S_i+Q_i,\quad
2^{\alpha_i}U_{i+1}=3U_i+C_i,\quad
S_{i+t}=S_i,\quad U_{i+t}=-U_i,\quad
\sum_{i<t}\alpha_i=a.
$$

Every $\alpha_i$ is positive. Without a sign crossing it is $e_i$
or $f_i$; crossing from positive to negative gives $h_i+f_i$,
and crossing from negative to positive gives $e_i-h_i$.
The sum has denominator dividing $D$, and the difference denominator
divides $M$, as follows from their periodic and antiperiodic returns.
Since $\gcd(D,M)=1$, the two conductor conditions remain distinct.

For $h_i=H_i\ge0$ the inverse is

$$
x_i=(S_i+U_i)/2,\qquad x_{i+t}=(S_i-U_i)/2^{H_i+1}.
$$

Odd integer lifts require
$S_i+U_i\equiv2\pmod4$ and
$S_i-U_i\equiv2^{H_i+1}\pmod{2^{H_i+2}}$; positivity
requires $S_i>|U_i|$. For negative $h_i$, interchange the two
denominators. The coordinates and congruences belong to one original
orbit. Choosing them independently, or retaining only the integral
sum coordinate, does not retain full integer closure.

For $Z_i=A_iS_i+B_iU_i+\gamma_i$, coefficientwise literal target
exponents $v_i>0$ require

$$
2^{v_i}A_{i+1}=2^{\alpha_i}A_i,\quad
2^{v_i}B_{i+1}=2^{\alpha_i}B_i,\quad
2^{v_i}\gamma_{i+1}=3\gamma_i+1-A_iQ_i-B_iC_i.
$$

A formal half-period return with nonzero $A$ has
$A_t=A_0,B_t=-B_0,\gamma_t=\gamma_0$ and $\sum v_i=a$,
forcing $B=0$ in this particular affine class. This does not exclude
using $U$ and the inverse lifts to select $A,\gamma,v$.
Constant $|h|=H$ gives $A=(1+2^H)^{-1}$, $\gamma=0$ and
recovers [[theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/_index|L1071]].
Changing heights can have nonzero offsets whose weighted defect
cancels around the entire return, as L1077 demonstrates.

## What the arithmetic constructions supply

[[theory/g0_cycles/L1072_hankel_literal_half_fold/_index|L1072 gives the constant-forcing Hankel system and resultant]];
it need not be invertible. [[theory/g0_cycles/L1073_hankel_conductor_prime_image/_index|L1073 gives its image condition at conductor primes]],
with a converse only at determinant valuation one. This restriction
does not forbid structural coefficient cancellations or affine offsets.
[[theory/g0_cycles/L1074_formal_affine_period_constraint/_index|L1074 restricts formally periodic nonzero weights to matching slopes]]:
with $g=\gcd(K,A)$ the eligible shorter totals are
$(jK/g,jA/g)$ for $1\le j<g$. Half periods are not the only option.

[[theory/g0_cycles/L1076_odd_last_height_change_obstruction/_index|An odd final height change prevents an unchanged averaged block]],
but that hypothesis does not cover a longer block with unchanged-height
padding. L1077 supplies one successful padding pattern.
[[theory/g0_cycles/L1078_common_one_padding_obstruction/_index|Common-one padding of the competing first excursion fails for every length]].
These obstructions have different scopes; neither erases the successful
pattern or its global closure. The [diagnostics](diagnostics.md) retain
the complete literal decoder, its positive controls, and all named tests.

L1079 gives actual carry paths for the two larger fixtures. Write
$Z_i=(x_i+b_i)/2^{s_i}$. The exact recurrence is

$$
b_{i+1}=\frac{3b_i+2^{s_i}-1}{2^{e_i}},\qquad
s_{i+1}=s_i+v_i-e_i.
$$

At a half boundary, with raw difference $R=x_0-2^hx_t$, closure is
$s_t=s_0-h$, $2^hb_t=b_0+R$. The two displayed tables have
nonnegative integral $s_i$ and positive integral $b_i$. There is
no proved rule selecting their starts or letters for an arbitrary
fully integral source, and no decreasing carry potential is held.

For unrestricted coefficients in $\mathbb Z[1/6]$, L1080 gives
exact reachability by reduced-denominator divisibility. For
$S_0=F/D$ it is $\gcd(D,F)\mid\rho(v)$; for pure 2/3-power
slopes it is membership of $\rho(v)$ in the $\langle2,3\rangle$
orbit of $F\pmod D$. If the source is integral, $F\equiv0\pmod D$:
the required target must already satisfy $D\mid\rho(v)$.
Enlarging a coefficient window cannot supply that word. L1081's
integer-sum counterfeit fails exactly the difference/inverse-lift
condition and must not be treated as an integer source.

## End-to-end sketch and exact gaps

1. **Proved encoding and consumers.** Take a primitive nontrivial
   positive integer cycle of globally least odd period $K$.
   Full closure is $2^A-3^K\mid\rho(w)$; all rotations are positive
   odd integers, and $A<2K$. A proved nonzero integer residual below
   one or a shorter nontrivial positive integer cycle is contradictory.
2. **Proved on small balanced discrepancies; [GAP 1] at large ones.**
   [[theory/g0_cycles/L1068_rational_shift_crossing_exclusion/_index|L1068]]
   excludes a non-invariant balanced shift with maximum discrepancy
   at most two, including odd-order splits. The supplier of a useful
   residual at larger discrepancies is open.
3. **Proved constant-magnitude exclusions; [GAP 2] at larger noncoprime heights.**
   L1071 closes constant absolute half discrepancy when
   $\gcd(1+2^H,D)=1$, automatically for $H=1,3$. The $H=2$
   class is already excluded by L1068.
   [[theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion/_index|L1082 excludes every constant height through twenty]],
   including noncoprime denominators, by an integral twisted transition graph.
   At arbitrary height, the separate difference gcd test in
   [the twisted analysis](twisted_differences.md) is also available.
   [[theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/_index|L1083 refutes unrestricted extension of the difference graph at height 31]].
   [[theory/g0_cycles/L1084_constant_height_small_return_exclusion/_index|L1084 repairs every constant height whose reversals return to crossing seeds]],
   by a uniform strict decrease using the ordinary sum-coordinate lift.
   Constant $H\ge21$ with large reversal outputs, outside both gcd tests,
   remains open.
4. **Partly repaired changing-height link; [GAP 3] uniform integer selection.**
   L1077 closes one unbounded family with a strict primitive-period
   decrease and no lift from 1. L1079 repairs both explicit larger
   witnesses, but these are rational fixtures. L1080 proves coefficient
   reconstruction after compatible target selection. Selection from
   $S$ alone is the refuted supplier L1081. Selection from both coordinates and
   all lifts of the same fully integral source is open.
5. **[GAP 4] Other common-divisor cells.** For odd $g>1$ and for
   all eligible $j$ when $g>2$, no uniform literal shortening or
   residual supplier is held. A half-period calculation cannot close
   these cells or justify discarding their other eligible targets.
6. **[GAP 5] Coprime cells.**
   [[theory/g0_cycles/L1070_positive_conductor_split_crossing_obstruction/_index|L1070]]
   blocks every transported two-point crossing in $(K,A)=(306,485)$.
   The retained four-point fixture in the
   [[research/g0_cycles/uniform_gcd_cycle_exclusion/shift_crossings/_index|shift-crossing analysis]]
   has no uniform multipoint supplier. Formal affine slope rigidity
   does not prohibit other integer-only operations here.
7. **Proved conditional implication.** Closing all remaining cells by
   one of the two consumers proves L526. No fixed-height, fixed-block,
   or finite successful family replaces that uniform obligation.

The changing-height gap's strict weakness relative to L526 is unknown.
The [focused selector assessment](evidence/verify/selector_strength/_index.md)
extracts the formal affine family statement: an integral changing-height
source must have an integral target in an eligible shorter cell of the same
slope. L526 implies this statement; the converse and strict weakness remain
open. Rotation and repetition do not bring omitted primitive cells into its
domain, and a larger constructed source may merely return the original cycle.
No strictly weaker keystone is confirmed. The union of all uncovered cells
is the remaining cycle-exclusion problem, not an easier theorem merely
because it has been encoded by carries. The assessment's snapshot holds
L1069's card as examined; the current L1069 statement differs from that
copy only in naming its conventions (the letters e_k with cyclic indices,
rho(u), T^u, rho_k, S_k as the leading t-arc, and P and Q as the first and
second halves). This rewording of the examined statement leaves its
meaning unchanged and touches no proof step, code or input.

The [focused coverage and constant-height assessment](evidence/verify/gap4_strength/_index.md)
shows that the two half-height assertions, with the held links, exclude
globally least countercycles with even-even primitive totals. Odd-gcd and
coprime primitive totals retain separate coverage obligations. L526 implies
the residual constant-height exclusion, whose full-integrality formal form
is equivalent to exclusion of its restricted ordinary-source family;
the converse to L526 and strict weakness remain open.

## Controls, post-mortem and next construction

[[theory/g0_cycles/L1075_forcing_59_short_cycle_control/_index|The complete short 3x+59 control]] and L1081's $3x+499$
control rule out forcing-equivariant uniform descent. They fail full
forcing-one conductor divisibility. The negative $3x+1$ and positive
$3x-1$ cycles fail the positive-conductor hypothesis; the negative
cycles also fail positivity. The $5x+1$ controls have multiplier five,
while the new padded identity has an explicit nonzero multiplier-five
defect. All seven integer controls are retained in the exact evidence.

The useful repair is the constructed quotient/carry operation. A larger
affine coefficient search is no longer a plausible uniform supplier:
its reach is completely described by L1080 and it leaves the zero
residue class unchanged. The next construction should use the integral
$U$ and inverse lifts to select $(s_0,b_0,v)$, prove every required
division integral, close the twisted boundary, and exclude target 1.
A well-founded choice or decreasing potential is still missing.
Its first tests are the two positive carry tables, the local pair
$(329,41)$, and the integer-$S$, noninteger-$U$ counterfeit, which
must be rejected at its failed lift. Coprime words still need a
separate multipoint input. The successful repairs leave this mechanism
live; neither L526 nor a uniform descent theorem has been established.
