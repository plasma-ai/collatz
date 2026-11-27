---
name: research/g0_cycles/shared_integer_values/adaptive_arity
desc: >-
  All-rank four-value failure, its six-value repair and an adaptive prefix
  theorem isolate the global exact-zero branch at small denominator.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:06:36Z
---

# research/g0_cycles/shared_integer_values/adaptive_arity

[[research/g0_cycles/shared_integer_values/_index|..]]

[[research/g0_cycles/shared_integer_values/adaptive_arity/evidence/_index|evidence/]]: Complete exact replay of the all-rank four-value obstruction and small arities, its adaptive repairs, prefix zeros and literal integer controls.

***

The target is every nontrivial positive integer cycle. Keep one ordered
set of odd integer values, its connected successor matching, and the
same value in the incoming and outgoing equations
3y_i+1=2^e_i*y_(pi(i)). Numbering by orbit below is only a way to
write that actual matching; it does not replace shared values by
independent edges, word frequencies or separately lifted residues.

For a rational comparison, write y_i=N_i/D in orbit order, where
D=2^E-3^K, E=sum e_i, and let q be the common reduced denominator.
For nonzero x, core(x)=|x|/(2^v_2(x)3^v_3(x)). Nonzero combinations
of ordinary integer values have integer core at least one. A subunit
core is therefore a valid exclusion certificate. Existence of that
certificate is the hard step, not its use.

## Complete implication and exact gaps

1. A nontrivial positive integer cycle supplies the shared-value system
   above with every odd value greater than one. This reduction is proved.
2. [[theory/g0_cycles/L2186_unit_denominator_certificates/_index|L2186]]
   proves that q>1 exactly when a bounded-coefficient integer combination
   has nonzero subunit core; coefficients at most 3+2^e_max suffice on
   all K states. This equivalence is proved, and includes an exact
   row-difference kernel index D/q.
3. **[GAP 1]** Uniformly supply a certificate for every primitive positive
   rational unit cycle above one, including a hypothetical q=1 cycle.
   This unrestricted formulation is equivalent to the integer-cycle
   target. Coverage only of cycles already known to have q>1 does not
   prove it. Target equivalence is not a barrier to a constructive selector.
4. The proposed implementation using just y_i+y_j-y_k-y_l at arbitrary
   ranks is false by
   [[theory/g0_cycles/L2185_all_rank_four_value_obstruction/_index|L2185]].
   The same word is rejected by a balanced six-value combination, so
   adaptive arity remains outside that obstruction.
5. [[theory/g0_cycles/L2187_adaptive_prefix_alternative/_index|L2187]]
   supplies a short actual-prefix detector or an exact zero, and proves
   a detector exists when q exceeds an explicit slope bound H. This
   moves the prefix-density link and its large-denominator branch.
6. **[GAP 2]** Resolve the q<=H exact-zero branch using whole-cycle
   closure and the positive literal unit. This branch includes q=1.
   Removing zeros on local prefix information is false; no global
   replacement is proved here. Completion of this branch, together with
   the prefix-length condition or a separate treatment of its failures,
   would complete the certificate route.
7. The alternative
   [[research/g0_cycles/shared_integer_values/moment_closure/_index|population
   argument]] proves integrality of recurrent means and describes their
   exact moment modules. Its separate **[GAP 3]** is a supplier of a
   second nontrivial ordinary integer cycle with smaller maximum or
   diameter. A minimal-countercycle argument would consume such a
   supplier. Local representations and forced integrality do not supply it.

These are author-recorded results and open obligations. No whole-target
proof or refutation, independent promotion, or weaker-keystone ruling is
claimed. The fixed-window and fixed-prefix barriers in the
[[research/g0_cycles/shared_integer_values/certificate_limits|certificate
comparison]] keep their precise scopes; neither rules out every adaptive
or nonlinear shared-value construction.

## The all-rank failure and its repair

L2185 retains one primitive word with K=15601, E=24727, all states
above one, and q of 24712 bits. Every balanced four-value combination
at arbitrary ranks either vanishes or has core at least one. So does
every signed sum of at most three values. The coverage proof partitions
by the actual smooth part; all valuation and real-gap tests are exact.
There is no finite-rank qualification hidden in this absence claim.

The six-value expression

    x=y_15600+y_25+y_20-y_0-y_11-y_29

has core in (0.001352,0.001353); all its states lie among the forty least
values. Transport by the actual rows gives

    32y_0+2y_26+4y_21-2y_1-2y_12-2y_30=3x.

This uses six states of the first 44 orbit positions, with coefficient
mass 44. It does not identify a signed six-tuple on that prefix.
Unbalanced arity four and arity five are not completely classified.
The minimum signed tuple arity is therefore only in {4,5,6}. Complete
valuation checks also show that none of the expressions y_i+c for
-40<=c<=40 is a detector on this word. These finite absences do not
prove a universal obstruction for every fixed arity or affine family.

## Adaptive prefix density and the remaining denominator branch

Start at a minimum a and choose r<=K with (4/3)^r>4(a+1). The actual
positive unit rows imply

    sum_(j<r) y_j < 2(a+1)(3/2)^r < M=2^(r-1).

There are 2^r subsets and only M dyadic residues. A collision supplies
a nonzero vector c in {-1,0,1}^r with sum c_j y_j either zero or a
detector. Put S_j=sum_(h<j)e_h and S=S_(r-1). The coefficient of y_0
in the common-denominator prefix equation is

    U_c=sum_(j<r)c_j 3^j 2^(S-S_j).

Its last nonzero term has uniquely least dyadic valuation, so U_c!=0.
An exact zero implies q divides U_c, hence

    q <= H=sum_(j<r)3^j 2^(S-S_j).

This proves a detector for q>H. For L2185's word, r=44, S=53,
M=8796093022208, and H has only 71 bits, so this theorem rejects
the word without enumerating the 2^44 subsets. It is an adaptive-arity
repair derived from the matching itself, not just a successful widening
census. All hypothetical integer cycles remain in the branch q<=H.

There is a useful *conditional* period corollary. If the recorded minimum
premise a<174 K^(143/10) from
[[theory/g0_cycles/L2170_narrow_integer_cycle_bound/_index|L2170's use of
the logarithm estimate]] is granted with its existing source qualification,
then r=40 ceil(log_2 K)+25 works and r<=K for K>=512. Indeed
(4/3)^5>4 gives (4/3)^r>1024 K^16>4(a+1), and
40 log_2 K+65<K for K>=512. No maximum or diameter bound follows.
No new external logarithm theorem is asserted here. The unconditional
L2187 statement keeps its explicit prefix-length hypothesis.

The exact-zero failure has both rational and ordinary integer witnesses.
The primitive word 1^4 2^6 has q=499, sum y<512,
10 max y<864<2^10, and

    y_1+y_4+y_7+y_8=y_0+y_2+y_3+y_5.

This example meets the subset-sum density bound, not the stronger
sufficient geometric condition at r=10. Its affine equation is
-1996 y_0+31156=0. The literal integer transient
from 27 has a 17-state prefix meeting the density condition and
27+121=41+107. Its corresponding equation is -13*27+351=0.
The transient refutes local nonvanishing; it does not refute a theorem
that uses global closure. The additional closure argument is missing.

## First tests of further mechanisms

These comparisons identify inputs a different attack would have to add.
They are not proofs of impossibility for the broader mechanisms.

- **Dense subset-sum structure.** For the exact offset-five integer cycle
  (187,283,427,643,967,1453,1091,1639,2461,1847,2773,2081,781,
  587,883,1327,1993), the 2^17 subsets give 14934 distinct sums. The
  longest consecutive run is every integer from 6888 to 14535, length
  7648. Dividing by five gives a literal-unit rational cycle and a
  progression of step 1/5, a detector. The integer clearing gives step
  one and survives. A future use of dense sumsets must force a step
  incompatible with q=1 using the full matching; density alone does not.
- **Restricted-prime zero equations.** The dense rational zero above
  has U=-4*499, and the ordinary 27 prefix has U=-13. Thus restricting
  the exponents to one and two does not confine the slope coefficients'
  prime factors to two and three. A usable classification of vanishing
  sums would need to control these additional factors together with
  global closure; no such input is supplied by the local reduction.
- **Threshold crossing balances.** The actual successor matching on
  each required integer control and the offset-five comparison has equal
  numbers of upward and downward crossings at every rank cut: all 32
  tested cuts balance. This is also the exact telescoping identity
  sum_i (1_(y_i<=t)-1_(y_(i+1)<=t))=0 for any closed matching.
  Strict slack would require an additional weighting that consumes the
  unit equations, not just crossing counts. No such weighting is given.
- **Shifted numerator gcd.** Let n_i=qy_i in common reduced form and
  G=gcd_i(n_i+q). The proposed global bound G<=2q survives the complete
  bounded test over primitive words up to rotation, with 2<=K<=12,
  exponents {1,1+delta}, delta in {2,3,4}, and all values above one.
  The respective counts are 95,12,7; the largest G/(2q) is 3/5 at
  word (1,1,3), q=5,G=6. This is finite evidence only. The all-phase
  [[theory/g0_cycles/L2180_all_phase_prefix_realization/_index|prefix
  realization]] already rules out replacing global closure by a finite
  forbidden prefix. A uniform closed-return gcd bound remains open.

All these first tests are in the shared executable. A repeat of these
finite comparisons does not supply the missing global input. No concrete
global zero-branch construction or recurrence supplier is established.

## Scope of scale transfer and exact integrality

Scale transfer has a conditional use: if a property Phi is invariant
under positive rescaling, and integer cycles at every offset c in a
specified set C imply Phi, a unit rational cycle with denominator q in C
inherits Phi from its integer offset-q clearing. The hypothesis about
the other offsets is essential. A derivation using the unit may prove a
scale-invariant conclusion without providing it at offset q.

Arithmetic inputs also need separate scrutiny. Membership in Z_5
distinguishes (19,31,49)/5 from its integer 3x+5 clearing without an
Archimedean threshold. Thus neither all congruence input nor every
possible use of the unit is classified by scale invariance. The
bounded-coefficient equivalence in L2186 similarly identifies a hard
arithmetic condition; it does not show that every way to prove it is closed.

Every retained rank is one shared value. Ordinary integrality enters
the core inequality, the primitive numerator gcd and the recurrent
population divisibility. Connectivity enters common-denominator
propagation, row rank and any claimed second recurrent component. The
literal 3x-1, 5x+1, trivial and offset-59 controls survive. The missing
exclusion must use positive multiplier three and forcing one at its
global step. L526 remains open.
