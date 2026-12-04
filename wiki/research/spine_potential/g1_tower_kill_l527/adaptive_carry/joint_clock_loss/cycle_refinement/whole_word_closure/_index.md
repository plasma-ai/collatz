---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/whole_word_closure
desc: Exact closure corrections, their finite first tests and the remaining period-uniform integer problem.
tags: []
sources: []
created: 2026-10-28T02:12:43Z
updated: 2026-10-28T03:52:05Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/whole_word_closure

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/whole_word_closure/evidence/_index|evidence/]]: Replay of 291 integer cycles, rational counterexamples, exact closure minima and finite strict-run censuses.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/whole_word_closure/finite_tests|finite_tests]]: Exact retained witnesses and fixed-data minima distinguish failed amplification tests from open asymptotic questions.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/whole_word_closure/heuristic_model|heuristic_model]]: A nonrigorous entropy model with exact bank-unit accounting and no counting conclusion.

***

For fixed $h\ge1$, consider positive integer cycles
$$
2^{K_i}m_{i+1}=q^{D_i}m_i+sC_i,\qquad D_i,K_i\ge h,
$$
whose banks and tolls are prime to $2q$. The native domain is $(q,s)=(3,1)$;
the controls are $(3,-1)$ and $(5,1)$, with natural units modulo $6$ and $10$.
Write $N=\sum K_i$, $D=\sum D_i$, $\tau=\sum\log_2C_i$ and
$\mu=(.99N-\tau)/t$. The native supplier L3789 asks for one $h$ and one
finite upper bound on $\mu$ for all such cycles. Its refutation requires
unbounded means at every $h$.

## Argument and open links

1. Exact closure is
   $$
   \Delta m_0=sS,\quad \Delta=2^N-q^D,\quad
   S=\sum_iq^{\sum_{j>i}D_j}2^{\sum_{j<i}K_j}C_i.
   $$
   A cycle exists exactly when $s\Delta>0$ and $|\Delta|\mid S$.
   Rotation gives every bank, and the endpoint terms force all bank units.
   There is no independent bank-parity condition after integer closure.
2. [[theory/g1_tower/L8482_two_boundary_word_minimum/_index|Exact two-boundary optimization]]
   prices any fixed whole interior word over every bank.
   [[theory/g1_tower/L8487_unrestricted_closure_toll_minima/_index|One- and two-toll closure minimization]]
   also removes the requirement that a distinguished bank equal one.
   Both results leave the word and its exponent list fixed.
3. Direct repetition of a fixed nonintegral word forces exponentially large
   starting banks, as proved below. The [finite tests](finite_tests.md)
   try changing both boundary exponents, splicing whole words, freeing the
   anchor bank and varying a second toll. No tested splice gives an amplifier.
4. [[theory/g1_tower/L8488_clustered_correction_product_bound/_index|A restricted uniform obstruction]]
   proves that constant-exponent all-one words with changes confined to a
   short consecutive block cannot amplify their mean. Nonconstant exponents
   and separated corrections lie outside its hypotheses.
5. **[GAP 1]** Coordinate nonconstant exponent words and correction locations
   so their total toll product grows sufficiently slowly. The exact optimizers
   and adjacent/separated first tests are available. No sequence with
   unbounded mean for every $h$ is established.
6. A second tested construction branches the toll choices in
   [[theory/g1_tower/L8483_bounded_toll_radix_cycles/_index|the terminating radix family]].
   **[GAP 2]** At fixed $h,L$, prove that the terminal exponent divided by
   completed bounded-toll period is unbounded. Finite period improvements
   establish neither this assertion nor its negation.
7. Alternatively prove $\prod C_i\ge2^{.99N-At}$ for every native cycle at
   one $h$. **[GAP 3]** This full period-uniform bound remains open.
   [[theory/g1_tower/L8485_uniform_path_cycle_equivalence/_index|Uniform paths and repeated cycles]]
   identify a proposed path estimate U with the supplier at the same slack.
   P5 is a sufficient, unproved premise; its implication needs no imported
   logarithmic-form theorem. [Analytic comparisons](../conditional_bounds.md)
   explain why fixed-dimensional constants do not discharge this link.

The exact difference between rational and integer closure is indispensable.
[[theory/g1_tower/L8486_rational_bank_loss_unbounded/_index|Rational cycles with every bank above one]]
have unbounded means at every floor, even with all local units. This
invalidates replacing divisibility by real lower-bank constraints.

## Repeated-word identity

Fix a nonempty word $bn=am+sS$, where $a=q^A$, $b=2^B$ and all tolls
and exponents in the word are fixed. Write its rational fixed point in
lowest terms as
$$
f=\frac{sS}{b-a}=\frac ed,\qquad d>0,\quad \gcd(e,d)=1.
$$
The $r$-fold word has the same fixed point. Every integral realization
has a unique integer $z$ with
$$
dm-e=b^rz,\qquad dn-e=a^rz.                         \tag{R}
$$
Indeed the affine relation gives
$b^r(dn-e)=a^r(dm-e)$ and $\gcd(a,b)=1$.
Moreover $d\mid|b-a|$, so $\gcd(d,ab)=1$. Conversely (R), with
$b^rz\equiv-e\pmod d$, gives integral endpoints; the composed numerator
modulo each prefix power of two gives integral intermediate banks.
Positivity and natural units remain required when such endpoints are used
as a legal path.

If $d>1$, then $z\ne0$. Once $b^r>|e|$, positivity of $m$ forces $z\ge1$,
and therefore
$$
m\ge\frac{b^r-|e|}{d}.
$$
The same conclusion holds when $d=1$ and the zero choice gives no positive
path. The exceptional zero choice is an already integral fixed cycle,
when its intermediate banks are positive. This is a bank-growth statement,
not a bound over all paid boundary exponents. The evidence tests five
words at $r=1,2,3,4,8,16$, including both controls.

## Branched radix construction

Put $a=q^h$, $b=2^h$. Into a bank $n$, at binary exponent $h$, permit
$$
C=c_0+2aj,\qquad 0\le j<L,
$$
where $c_0$ is the least positive odd residue of $sbn$ modulo $a$.
For each choice, strip the full $q$-valuation from $bn-sC$ and retain
only a predecessor $m$ satisfying $0<m<n$. It has $D\ge h$ and is
prime to $2q$. Since $C\equiv sbn\pmod q$, the toll is also prime to $q$.
Every such transition is a legal forward edge. The starting bank is the
exact bank of a power-of-two terminal edge, as in the radix construction;
an entry from one is always charged.

Every nonentry toll is less than $2Lq^h$. The native bounded-toll output
continues until the original terminating threshold, and its entry toll
also satisfies this bound. A separately retained best paid cycle may stop
earlier and have an arbitrarily large entry toll. Its short period cannot
be used as bounded-toll compression.

For the native bounded output of period $t$, with terminal exponent $K$,
$$
\mu>\frac{.99K}{t}-\log_2(2Lq^h).
$$
Thus unbounded $K/t$ at fixed $h,L$ suffices. Letting $L$ increase changes
the charged bound; omitting $\log_2L$ is not a repair.

## Standing and continuation

These proofs and finite checks are author-recorded. No independent
verification, strict-weakness ruling or actual-orbit claim is made.
The separate conditional consumer of L3789 is not examined here.

The unresolved arithmetic question is to choose nonconstant exponents together
with separated correction positions, using the exact modular minimizer to
eliminate every bank cutoff. Such a family must explain why its correction
product avoids the exponential size of the whole closure determinant.
Both the two-correction and bounded-radix mechanisms have completed first
tests; neither a scalable family nor a general obstruction is known.

The [growing-path analysis](../growing_path_transfer/_index.md) tests a
different requirement: exact closure must preserve a pointwise toll floor,
clocks tending to infinity, and one fixed source. The canonical boundary
operations and grouping fail that transfer. A smooth-binomial replacement
has finite aligned paths, and its tested relaxations supply no compatible
infinite construction. These failures do not decide the cycle supplier.

The [finite evidence](evidence/_index.md) is self-contained apart from
declared shared repository arithmetic. Finite menus and beam rankings are
not optimality certificates across exponent lists or periods.
