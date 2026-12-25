---
name: research/spine_potential/g1_tower_kill_l527/periodic_structure/coupled_selection
desc: |
  Exact factor cancellation, critical recurrence lifts, coupled norm and square obstructions, and the open parity-repunit selector.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-24T10:51:36Z
---

# research/spine_potential/g1_tower_kill_l527/periodic_structure/coupled_selection

***

The target is
[[theory/g1_tower/L10771_unbounded_depth_unit_toll_cycles/_index|L10771's actual positive integer unit-toll cycles at unbounded depth for every fixed floor]].
The exact quantifier is: for every $h\ge1$ and every $D\ge1$, construct
one cycle at some $d\ge D$, with every $K_i\ge h$ and every bank coprime
to six. This does not require a cycle at every sufficiently large depth.
Different family members need not share their source.

The repunit construction is sufficient for that target; its converse is
unknown. No implication from the Collatz conjecture to this family or to
the repunit selection statement is established here. The held implication
is complete repunit selection implies L10771, which through the unit-toll
consumer L8489 refutes the sufficient generalized supplier L3789.
L10771 would also refute the pointwise-slack suppliers L8833 and L8843,
by [[theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/_index|L15005]]
(tier 0). It does not refute L527 or L3797. The equations with multiplier
$3^d$ and constant toll one are not ordinary Collatz words of length $d$:
composing ordinary edges also composes their additive terms.

## Exact hardest form and sketch

The broader sufficient selection has the form

$$\forall h\ge1\ \forall D\ge1\ \exists d\ge D,e,u\ge1,
\eta\in\{0,1\},\epsilon\in\{-1,1\},w\ge1.$$

The following conditions are required together. Put
$Q=3^d>A=2^h$, $B=Q-A$, $x=2^e$, $E=2e+\eta$, $H=2^E$,
$T=x+\epsilon$, $k=v_3(T)<du$, $M=3^{du-k}$, and
$F_w=wx^2-x+\epsilon$. Require:

1. $M\mid F_w$, $wT-1>0$, $v_2(wT-1)=\eta$ and $wT\equiv1\pmod B$.
2. With $z=(T/3^k)F_w/M$, $X=A^uH$, $Y=Q^u$, require the exact
   native clock $Y<X\le(Q+1)^u$ and
   $z\le Z=(H-1)Q^{u-1}(Q+AH)/(X^2-Y^2)$.
3. From the integer $n=(wT-1)/(2^\eta B)$, require the actual odd
   trajectory to have a length-$u$ prefix with every valuation at least
   $h$, total excess $E$, and endpoint $m=(A^u z-1)/B$.

[[theory/g1_tower/L10785_parity_repunit_interface/_index|L10785 proves the seed construction and exact endpoint, size and first-drop interfaces]].
It does not construct the parameters in this quantified statement.
Steps 1--2 are **open arithmetic selection**. Step 3 is **open complete
return**, not a consequence of the first-drop test. Together they give
one integer cycle per selected tuple, not compatible finite pieces of an
infinite orbit from one fixed source. The relation of either individual
gap to the unrestricted target is unknown; neither is asserted to be a
strictly weaker keystone.

The preferred even-excess interface remains a live special case,
with $\eta=0$, $\epsilon=(-1)^{e+1}$ and $w=2v$. Its complete clock
reduction, common starting bank and coefficient restrictions are stated
on the [[research/spine_potential/g1_tower_kill_l527/periodic_structure/repunit_selection|repunit selection page]].
The following tests decide specific proposed ways to supply the missing
selection, with their restrictions kept explicit.

## Factor cancellation and the remaining denominator

An integer mean $N/t$ is too restrictive for a nontrivial native family:
[[theory/g1_tower/L10781_integer_mean_unit_toll_cycles/_index|L10781 forces every bank to one and $2^{N/t}=Q+s$]].
For $Q=3^d$ the native case is only $d=1$, with letter two. This excludes
a cyclotomic test requiring $t\mid N$, not cyclotomic cancellation at
nonintegral mean.

The broader factorization uses $g=\gcd(N,t)>1$:

$$2^N-Q^t=\prod_{j\mid g}\Phi_j(2^{N/g},Q^{t/g}).$$

For two equal-clock blocks of length $u$ and total valuation $n$, put
$R=2^n$, $V=Q^u$. By
[[theory/g1_tower/L10762_unit_toll_exact_closure/_index|the exact composition law]],
their numerator and denominator are

$$S_{AB}=VS_A+RS_B,\qquad \Delta_{AB}=(R-V)(R+V).$$

Since $\gcd(V,R+V)=1$, cancellation of $R+V$ is equivalent to
$S_B-S_A=c(R+V)$ for some integer $c$. The remaining full-closure
condition is exactly

$$R-V\mid S_A+cR. \tag{C}$$

Distinct equal-clock blocks can cancel the proper factor. At $Q=9$,
$u=8,n=26,h=1$, one example is

$$A=(1,1,2,3,2,3,9,5),\qquad B=(1,5,8,6,2,1,2,1),$$

with $S_A=8455823$, $S_B=1330322843$ and
$S_B-S_A=12\cdot110155585=12(R+V)$. It fails (C).
The complete alphabet has 480700 seeds and 310 unordered distinct
collisions modulo $R+V$, none of which closes. Thus a repetition-only
claim is false, while a divisibility-preserving depth substitution is
still missing.

Without requiring the two halves to have equal clocks, the native word
$(1,1,1,3,6,2,5,7)$ has numerator $7184711=14753\cdot487$ and
denominator $24062143=14753\cdot1631$. Its source is $487/1631$,
not an integer. This is one of 32 nonrepeated proper-factor cancellations
among all 480700 words with $Q=9,t=8,N=26,h=1$. At $h=2$, all 19448
words have no nonrepeated cancellation. Neither finite domain contains
a full closure. Other complete equal-clock tests are:

| $Q,u,n,h$ | Ordered pairs | Nonrepeated proper-factor cancellations | Full closures |
| --- | ---: | ---: | ---: |
| $9,4,13,1$ | 48400 | 0 | 0 |
| $9,4,13,2$ | 3136 | 0 | 0 |
| $27,5,24,3$ | 511225 | 0 | 0 |

The additional collision tests are explicitly listed in
`evidence/util/factor_collisions.py`. Some clocks at depths four through
six are inadmissible; they are marked as such and supply no absence
statement about admissible words. Controls include both signs of three
and positive five. Enlarging these alphabets is not a construction of
an unbounded-depth family. A structural use of cancellation still owes (C).

## Critical coordinates and coupled lifts

The original coefficient sequence is
$a_e=s(2^e+(-1)^e)/2^{2e+1}$, with
$8a_{e+2}=2a_{e+1}+a_e$.
[[theory/g1_tower/L10782_critical_repunit_recurrence/_index|L10782 supplies its exact square coordinate and exponent-lift law]].
For $z_e=(-2)^{-e}$ and $\delta_e=s(-1)^e$,

$$1+8\delta_e a_e=(1+2z_e)^2.$$

At fixed parity and precision $3^n$, the normalized image is
$(9y^2-1)/8$; its density among all residues tends to $1/24$.
Uniformity of the whole residue is therefore false. This says nothing
by itself about the required high digits in the much shorter exponent
range allowed by a clock.

For $e>1$, $r=v_3(e-1)$ and $j>r$, the particular lift
$e'=e+2\cdot3^j$ preserves exactly $2+j+r$ digits. At $e=1$ it preserves
$2+2j$. This is logarithmic in $e'$, while any new preferred native clock
requires more than $2e'\log_3(2)-1-\log_3(e')$ digits. For example
$e=2,e'=56$ agree with residue 190 modulo $3^5$ and differ modulo
$3^6$. A new joint coefficient choice is needed to supply the missing
precision; the fixed-period lift does not supply it.

Two coupled alternatives have exact scoped obstructions:

* [[theory/g1_tower/L10783_repunit_norm_precision/_index|L10783 gives the polynomial norm identity and its exact precision]].
  For $F=2vx^2-sx+s_2$, the $j$th norm has valuation
  $v_3(F)+2v_3(j)$ when $3\nmid v$ and $v_3(F)\ge2$.
  From an admitted large-depth input, this is smaller than a new
  clock at exponent $je$ requires, even if the unit coefficients matched.
* [[theory/g1_tower/L10784_repunit_square_lift_height/_index|L10784 excludes positive whole-square preservation by size]].
  If $2wx^4-x^2-1=GF^2$ with positive integers $w,G$, then
  $w\ge x^3/2304$. At $e\ge256$ this exceeds the new large-depth
  size cap. Precision is repaired, but retaining the coprime part of
  $F^2$ imposes an excessive coefficient.

These do not rule out selecting only the three-primary divisor while
changing a dense coefficient, nor every other rule for the exponent.
That is an unresolved selection problem, not a successful construction.
The first tests exercise the same identities on negative three and
natural five. No three-specific valuation or size theorem is silently
transferred to five.

## Both factors and odd excess

L10785 replaces the preferred factor by either $T=x+\epsilon$, permits
$v_q(T)=0$, and takes total excess $E=2e+\eta$. The exact identity is

$$Q^u z=s+x^2(wT-s),\qquad
n=\frac{wT-s}{2^\eta(Q-A)}.$$

The bit condition, bank congruence, signed clock and size condition are
separate. The first-drop variable is

$$\alpha=(Q-A)n+s=\frac{wT+s(2^\eta-1)}{2^\eta}.$$

If $\alpha=0$, the negative bank-one fixed point cannot give positive
excess. Otherwise $v_2(\alpha)=hr$, $1\le r\le u$, is necessary and
leaves the later letters and final endpoint unresolved.
[[theory/g1_tower/L10786_extended_repunit_clock_selection/_index|L10786 gives the complete one-coefficient segment and its large-depth height bound for this extended interface]].
The numerical bound applies to either sign of three; no matching numerical
five-map bound is asserted.

The first exact test covers $1\le d\le8$, $h\in\{1,2\}$,
$1\le e\le64$, both parities and both factors, every $u$ with $du>k$
in the complete finite clock interval, and every allowed coefficient
up to its exact rational size endpoint. It requires $Q>A$ and, for the
negative sign, $Q-1>A$. The excluded equality has an unbounded clock
interval. No coefficient search is silently truncated.

| System | Clock tuples | Size admissions | Bit, bank and first-drop admissions | Complete cycles |
| --- | ---: | ---: | ---: | ---: |
| Native three | 14374 | 0 | 0 | 0 |
| Negative three, stated finite-clock domain | 3508 | 2 | 2 | 2 |
| Positive five | 25740 | 2 | 2 | 2 |

The negative controls are two representations of $(3,3)$ at
$Q=9,h=1,e=1,\eta=0,u=1$: $(\epsilon,k,w)=(-1,0,6)$ or $(1,1,2)$.
Positive five has the following exact controls:

| $h,e,\eta,\epsilon,k,u,w,z$ | Word | Banks |
| --- | --- | --- |
| $1,1,1,-1,0,2,7,1$ | $(1,4,1,4)$ | $(1,3,1,3)$ |
| $1,2,0,1,1,3,8,5$ | $(1,1,5,1,1,5)$ | $(13,33,83,13,33,83)$ |

The first control requires odd excess and a zero prime cut in this
representation. The ordinary native bank-one seed with excess one has
$e=0$ and is outside this test. No native admission was found in the
declared finite domain. The broader all-parameter selector remains open.

The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/primary_lifts|primary-lift analysis]]
keeps the new clock, bit, bank and size filters explicit. A controlled
denominator retains a cubic height penalty (L10787); removing the whole
coprime square is exactly the original primary-only selector. A product
of distinct quadratics attains the correct coefficient scale (L10788),
but its two explicit central families fail primary precision. General
changing coupled factors and the separate full return remain open.

## Local residues and statistical models

Multiplication of actual integer edges gives the exact cutoff, with
$\Lambda=|N\log2-t\log Q|$:

$$0<\Lambda\le t\log(1+1/Q)\quad(s=1),\qquad
0<\Lambda\le-t\log(1-1/Q)\quad(s=-1).$$

Each factor in $2^N/Q^t=\prod_i(1+s/(Qm_i))$ lies between the stated
integer endpoints. This argument uses positivity and $m_i\ge1$.
It does not distribute word numerators uniformly modulo their denominator.

For $1\le V<3^n$, a least residue $v\le V$ has all digits from
$j=\lfloor\log_3 V\rfloor+1$ through $n-1$ equal to zero. This is a
necessary size reformulation, not a theorem selecting those digits.
Finite longest-run observations cannot exclude every changing selector;
the square image above also rules out unqualified whole-residue uniformity.

Local residue and exact-valuation conditions alone do not force a
minimum bank proportional to $Q$. For fixed $h$, choose a positive
unit $m<3\cdot2^h$ with $Qm+1\equiv0\pmod{2^h}$, and put
$K_0=v_2(Qm+1)$. Since two generates the units modulo $3^d$, choose
$K_1\ge h$ with $2^{K_1}m\equiv1\pmod Q$. The Chinese remainder
theorem supplies a positive $n$ such that

$$n\equiv2^{-K_0}\pmod Q,\qquad
n\equiv(2^{K_1}-1)Q^{-1}\pmod{2^{K_1+1}}.$$

Both cyclic incoming-residue laws and both exact valuations hold.
The quotient equalities need not hold. At $Q=9,h=2$, the banks $(7,19)$
and letters $(6,2)$ give $64/64=1\ne19$ and $172/4=43\ne7$.
This refutes a congruence-only inference, not a lower bound under actual
integer cycle closure. The 24 retained CRT instances distinguish their
two genuine small controls explicitly.

A finite general-toll test uses nine specified multiplier/letter patterns
of period at most three and positive tolls coprime to six bounded by
$1,11,47$, for 27 boxes. The exact closure is solved and every bank of
every success is replayed. At $Q=9$, letters $(3,4)$ and toll bound 47,
there are 5 closures among 256 vectors; at letters $(3,3,4)$, there are
13 among 4096. By contrast the unique unit-toll vector at $Q=3$ and
letters $(2,2,2)$ closes, whereas a uniform-residue model assigns weight
$1/37$. Repetition produces a structural correlation.

The formal sum $\sum\binom{N-1}{t-1}/|2^N-Q^t|$ is a chosen model
weight. No uniform theorem bounding the deterministic closure count by
that sum is provided. Truncating periods or depths supplies no infinite
tail bound; replacing exact toll counts by volumes supplies no theorem
for the unbounded toll lattice. Numerical model thresholds and small
model masses prove neither L3789 nor its negation. An argument for
actual minimum banks must use the missing quotient equalities and full
return, and an argument for counts must establish its residue correlations.

## Standing and reproducibility

L10781--L10785 are author-recorded tier 0. Their proofs state all
infinite conclusions and imported size bounds. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|shared evidence entry point replays the exact identities, finite domains and named controls]].
No independent review or whole-target proof is asserted. Proper-factor
cancellation, a new source parametrization and successful control cycles
leave the native arithmetic selection and complete partner unresolved.
