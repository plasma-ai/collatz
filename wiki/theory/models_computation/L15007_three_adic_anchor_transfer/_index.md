---
name: theory/models_computation/L15007_three_adic_anchor_transfer
desc: |
  Undoing a word from a start and from a three-adic anchor
  succeeds at both or at neither while the word divides by three
  at most as often as the forward word multiplies plus the
  valuation of start minus anchor. Past that budget it never
  succeeds at both. This is the shared step of many inverse-word
  cards. It proves no obstruction without an argument at the anchor.
tags: []
sources: []
id: L15007
statement: |
  Let v_3 be the valuation on Q_3 with v_3(0) infinite. An
  inverse letter is a map y -> (2^b y+c)/3^s with integers
  b,s>=0 and c. A forward letter is the inverse of such a map.
  Let w be a finite word of forward letters with exponent sums L
  of b and k of s. Let W be a finite word of inverse letters with
  sums L',k'. Put H=W o w and rho=2^(L'-L)3^(k-k'). Call W
  legal at x in Q_3 if w(x) and every value met while W is
  applied to w(x), H(x) included, lie in Z_3.
  (i) W is legal at x exactly when H(x) is in Z_3. The set of
  such x is one coset x_0+3^(k'-k)Z_3.
  (ii) Let x,a in Q_3 be distinct and v=v_3(x-a). Then
  H(x)=H(a)+rho(x-a). If k'<=k+v then W is legal at both or at
  neither. If k'>k+v then W is not legal at both.
  (iii) Let M be the shortcut map T on positive integers, or
  U(x)=(3x+1)/2^v_2(3x+1) on positive odd integers, or on
  nonnegative integers S(x)=(3x+1)/2 for odd x, 3x/4 for x=0
  mod 4 and (x-2)/4 for x=2 mod 4. Let j>=0 and let w be the word
  of the first j steps of n under M. Let W consist of inverse
  branches of M and let w' be the forward word that W undoes. If W
  is legal at n then h=H(n) is in the domain of M, its first
  steps are w' and w'(h)=w(n). Every h in the domain with first
  steps w' and w'(h)=w(n) arises so. Hence for a in Q_3 distinct
  from n and k'<=k+v_3(n-a), such an h exists exactly when W is
  legal at a, and then h=H(a)+rho(n-a). For k'>k+v_3(n-a) none
  exists if W is legal at a.
  (iv) In (ii) let the letters be the branches of one of these
  maps and let w(x) or w(a) lie in Z_3. For T and U suppose also
  that not both lie in 3Z_3. Then some W with
  k'=max(0,k+v+1) is legal at exactly one of x,a. For T and U,
  if both lie in 3Z_3, every W legal at either has k'=0.
  [map: shortcut T, accelerated U and the map S above]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T08:49:58Z
---

# theory/models_computation/L15007_three_adic_anchor_transfer

[[theory/models_computation/_index|..]]

[[theory/models_computation/L15007_three_adic_anchor_transfer/_proof|_proof]]: Two chains of one affine word differ by a power of two over a
power of three times the initial difference. A value outside the
three-adic integers never returns, so the endpoint alone decides.

[[theory/models_computation/L15007_three_adic_anchor_transfer/evidence/_index|evidence/]]: Compare word-by-word integrality at rational points with the
coset, the budget, actual predecessors and selected earlier uses.

***

**One inverse word can be tested at an anchor instead of at the
actual start as long as its divisions by three do not exceed a
budget, and past that budget the two points never agree on
success.**

## Statement

Write $v_3$ for the valuation on $\mathbb Q_3$, with
$v_3(0)=\infty$. An inverse letter is a map
$y\mapsto(2^b y+c)/3^s$ with integers $b,s\ge0$ and $c$, and a
forward letter is the inverse of such a map. Let $w$ be a finite
word of forward letters whose exponents $b$ and $s$ have sums $L$
and $k$. Let $W$ be a finite word of inverse letters with sums
$L'$ and $k'$. Put
$$
 H=W\circ w,\qquad \rho=2^{L'-L}3^{k-k'}.
$$
Call $W$ *legal at* $x\in\mathbb Q_3$ if $w(x)$ and every value met
while $W$ is applied to $w(x)$, the endpoint $H(x)$ included, lie
in $\mathbb Z_3$.

**(i)** $W$ is legal at $x$ exactly when $H(x)\in\mathbb Z_3$. The
set of such $x$ is one coset $x_0+3^{k'-k}\mathbb Z_3$.

**(ii)** Let $x\ne a$ in $\mathbb Q_3$ and $v=v_3(x-a)$. Then
$H(x)=H(a)+\rho(x-a)$. If $k'\le k+v$, then $W$ is legal at both
points or at neither. If $k'>k+v$, it is not legal at both.

**(iii)** Let $M$ be one of three maps: the shortcut map $T$ on
positive integers, $U(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd
integers, or, on nonnegative integers,
$$
 S(x)=\tfrac{3x+1}{2}\ (x\text{ odd}),\quad
 \tfrac{3x}{4}\ (4\mid x),\quad
 \tfrac{x-2}{4}\ (x\equiv2\bmod4).
$$
Let $j\ge0$ and let $w$ be the word of the first $j$ steps of $n$
under $M$. Let $W$ consist of inverse branches of $M$ and let $w'$ be
the forward word that $W$ undoes. If $W$ is legal at $n$, then
$h=H(n)$ is in the domain of $M$, its first steps are $w'$ and
$w'(h)=w(n)$. Every $h$ in the domain with first steps $w'$ and
$w'(h)=w(n)$ arises so.
Hence for $a\ne n$ in $\mathbb Q_3$ and $k'\le k+v_3(n-a)$, such an
$h$ exists exactly when $W$ is legal at $a$, and then
$$
 h=H(a)+\rho(n-a).
$$
For $k'>k+v_3(n-a)$ no such $h$ exists if $W$ is legal at $a$.

**(iv)** In (ii) let the letters be the branches of one of these
maps and let $w(x)$ or $w(a)$ lie in $\mathbb Z_3$. For $T$ and $U$
suppose also that not both lie in $3\mathbb Z_3$. Then some $W$ with
$k'=\max(0,k+v+1)$ is legal at exactly one of $x,a$. For $T$ and
$U$, if both lie in $3\mathbb Z_3$, every $W$ legal at either point
has $k'=0$.

## What it says

The number $k+v_3(n-a)$ is the ternary budget of the anchor $a$. A
statement about all inverse words legal at $a$ becomes, inside the
budget, a statement about all actual predecessors of $w(n)$. The
length of the inverse word does not matter, only its number of
divisions by three. The anchor may be negative, or a fraction, and
$v_3(n-a)$ may be negative.

As $w(n)$ is an integer, (iv) shows that a budget of at least $-1$
cannot be enlarged by one, apart from the exception stated there.
For example let $n=1$, let $w$ be empty and let $a=19$, so the budget
is $2$. The shortcut word $OOEEEOE$ takes $3$ to $1$ and has three odd
letters. Undoing it from $19$ ends at $265/3$. So the word is legal at
$1$ and not at $19$.

Past the budget an anchor still says something, but of the
opposite kind: a word legal at the anchor is then impossible at the
start.

The usual application is the contrapositive of (iii). If no word
legal at $a$ satisfies $H(n)<n$, then every $h<n$ in the domain whose
first steps are $w'$ and with $w'(h)=w(n)$ has $k'>k+v_3(n-a)$.

## What it does not give

It proves no obstruction. The hypothesis in the last sentence, that
no word legal at the anchor lowers $n$, has to be proved for each
anchor, and that argument is the substance of the obstruction cards
listed below.

The budget is finite for each start. If $a=p/q$ in lowest terms and
$n\ne a$, then $v_3(n-a)\le\log_3|qn-p|$, so the budget is at most
$k+\log_3|qn-p|$. Of the words with more divisions by three than the
budget, the anchor excludes those legal at $a$ and says nothing about
those not legal at $a$. Each forward word $w$ has its own budget and
needs its own comparison. In particular nothing here bears on the
kill shells L526, L527 and L528: a smaller start with the same future
may use an inverse word that is past the budget and not legal at the
anchor.

## What was on file and what is new

The comparison is on file many times in special cases. For the
shortcut map it is on file with an arbitrary forward word. No card
found states it for a general alphabet, forward word and anchor. The
cards named below are a selection, not a census.

**Statements for the shortcut map.** The closest is
[[theory/g1_tower/L3902_original_source_head_cells/_index|L3902, which gives the exact guard of every inverse word on the starts of any fixed forward word]].
It writes these positive starts as $n_0+2^tR$. For $s$ odd forward
letters and $p$ odd inverse letters the inverse word fits no $R$, or
exactly one class of $R$ modulo $3^{\max(p-s,0)}$. As $2^t$ is a unit,
this is clause (ii) on both sides of the budget for any two such
starts. Two cards state the same class in another variable:
[[theory/g1_tower/L3903_word_conditioned_conductor_measure/_index|L3903, as a ball at the endpoint, with its conditional measure]],
and
[[theory/models_computation/pair_trace/L6064_original_joint_guard/_index|L6064, as a condition on the original integer]].
[[theory/models_computation/source_elimination/L12452_native_prefix_trit_transport/_index|L12452 states the same dichotomy over the 3-adic parameters of one packet family]]:
an inverse prefix with at most $24$ divisions that is legal at one
parameter is legal at all, and one with $e\ge24$ divisions is legal on
one class modulo $3^{e-24}$.
[[theory/g2_divergence/L4694_word_determined_original_acquisition/_index|L4694 states in part (A) a form within the budget]]:
a word with at most $k$ divisions by three is legal at all starts with
one forward word or at none. When a further affine map is applied at
the endpoint, the valuation of its slope is added to $k$.
[[theory/models_computation/pair_trace/L6031_center_bridge_height_bound/_index|L6031 compares a start with a negative integer fixed by a word]]:
the start follows some copies of that word and then any word $X$. An
inverse word that leads from the fixed integer to a second integer of
this kind is integral at the start exactly when its divisions by three
are within the budget.

For $w$ empty,
[[theory/g1_tower/L827_positive_anchor_backtrace_bound/_index|L827 passes from a start to a positive integer anchor]]:
for positive integers $\alpha,\beta$ and $3^a$ dividing $n$, a word with
$a$ odd letters that is integral at $\alpha n+\beta$ is integral at
$\beta$. Two cards state the test on both sides of the budget for $w$
empty and an integer anchor at which $W$ is already legal:
[[theory/models_computation/pair_trace/L6022_word_preserving_transplant/_index|L6022, for copying an actual shortcut word onto a second endpoint]],
and
[[theory/g2_divergence/L4735_full_price_first_meetings/_index|L4735, for copying a word of the accelerated map]].

**Statements for the map $S$.**
[[theory/models_computation/recursive_capture/L5851_relative_guard_mass/_index|L5851 gives the measure of the guard of any inverse word after any forward word]]:
zero, one or $3^{-(k'-k)}$. Its proof finds the class modulo
$3^{k'-k}$. Three cards state a form within the budget.
[[theory/models_computation/recursive_capture/L5867_guarded_shadow_capture/_index|L5867 states the equivalence and the endpoint formula]]
at the anchor $-3$ for the starts $q8^t-3$, and the analogue for
$q2^t-1$.
[[theory/models_computation/L5825_cycle_shadow_capture/_index|L5825 states the step from the shadow to the actual value]]
at $-3$ for any forward word after the packet, with the budget
$2r+v_3(q)+a_f$ and the endpoint of the completed word. Its proof also
has the step at the anchor $0$ for any start $n>0$ and any forward
word, with the budget $k+v_3(n)$, for inverse words that take
$w(0)$ to $-1$.
[[theory/models_computation/recursive_capture/L5856_mixed_guard_obstruction/_index|L5856 states what the transfer gives at the anchor 7]]
for $w$ empty and any number of letters $P$: if $n\ge7$ and
$n\equiv7$ modulo $3^E$, no word with at most $E$ divisions by three
ends below $n$. A form at any dyadic anchor is in the conventions of
the proof of
[[theory/models_computation/L5824_negative_reserve_minima/_index|L5824, which transfers guards from any dyadic shadow c]]:
for $w$ empty and $v_3(y-c)\ge K$, the guards at $y$ and at $c$ agree
through any word with at most $K$ divisions.

**The endpoint and the domain.** That one word is legal on one residue
class, and that integrality of the endpoint forces every earlier
guard, is also on file. For the shortcut alphabet the class is in the
statements of L3902, L3903 and L6064 for any forward word, and for $w$
empty also in the proof of
[[theory/models_computation/tao_power_rate/L14325_first_entries_and_losses_on_capped_graphs/_index|L14325, which inverts the steps one by one]].
The second fact is stated in
[[theory/models_computation/source_elimination/L5261_clock_charge_cut_obstructions/_index|L5261, for a word undone from a positive integer]],
and is in the proofs of L3903, of L827 and of
[[theory/models_computation/source_elimination/L10812_positive_anchor_inverse_reserve/_index|L10812, in the coordinate x+1]].
For the alphabet of $S$ both facts are in the proofs of L5856 and of
[[theory/models_computation/L9251_ternary_capture_capacity/_index|L9251, which uses them to measure guard cylinders]].

**Past the budget.** Single words one division past the budget that
are legal at the start and not at the shadow are on file in
[[theory/models_computation/L5828_reserve_crossing_packets/_index|L5828, where a letter V is legal at the actual integer and not at the shadow -41]],
and in
[[theory/models_computation/L5834_nested_run_crossing_capture/_index|L5834, whose two captures both depend on such a letter]].
[[theory/models_computation/sparse_transport/L5160_finite_odd_inverse_constructor/_index|L5160 states for progressions of shortcut starts]]
that each division past the budget fixes exactly one more ternary
digit.

**Uses inside proofs.** Each card below adds an argument at its own
anchor, named here, which this claim does not replace.

- Shortcut map, anchor $0$, budget $k+v_3(n)$.
  [[theory/models_computation/source_elimination/L5483_finite_catalogue_barrier/_index|L5483 adds a potential on the cycle 5, 7, 10 and finite positive orbits]].
  [[theory/models_computation/relational_induction/L8230_bounded_word_cover_obstruction/_index|L8230 adds an invariant of the affine coefficients]].
  [[theory/models_computation/source_elimination/L10812_positive_anchor_inverse_reserve/_index|L10812 adds a complete calculation of 34 inverse levels]],
  in the coordinate $x+1$.
  [[theory/g2_divergence/pole_excursions/L8398_ordinary_inverse_quota_barrier/_index|L8398 adds the unrestricted inverse optimum at the shadow of 0]],
  which is
  [[theory/g2_divergence/pole_excursions/L8397_periodic_zero_shadow_optimum/_index|L8397, whose own proof compares the points 0 and -5]].
  Both proofs are on the
  [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/shadow_quota|research page on shadow quotas]].
- Shortcut map, other anchors.
  [[theory/models_computation/source_elimination/L5481_shadow_cycle_compilation/_index|L5481 adds returns of the shadow to the cycles of -1 and -5]]
  at $-5$, whose value after the packet is $-7/2$. It constructs
  companions and excludes none.
  [[theory/models_computation/relational_induction/L8233_recharge_exit_inverse_bound/_index|L8233 adds a phase inequality and a carry estimate]]
  at $-17$; read from its start $n$ the anchor is $-47/3$ and
  $v_3(n+47/3)=-1$.
  [[theory/models_computation/relational_induction/L8239_short_refill_odd_budget_obstruction/_index|L8239 adds a finite phase certificate]]
  at $-97711/8192$.
  [[theory/models_computation/L12008_joint_initial_odd_obstruction/_index|L12008 adds a parity and carry argument]]
  at $1$, and
  [[theory/models_computation/sparse_transport/L5159_all_clock_ternary_reserve/_index|L5159 adds a positivity argument for the comparison values]]
  at the same anchor. Both take $w$ to be a run of odd steps, and the
  budget of L5159 is $i+D$ for $i$ odd steps from a start that is $1$
  modulo $3^D$.
  [[theory/g1_tower/L3914_unbounded_inverse_return_budget/_index|L3914 adds a lower bound for the slope of the inverse word]]
  at $1$ for $w$ empty.
  [[theory/models_computation/source_elimination/L10814_ordinary_anchor_cost_and_crt/_index|L10814 adds the complete orbits of the integers below 55]]
  at $55$.
- Accelerated map.
  [[theory/models_computation/moving_height_blocks/L9769_ternary_inverse_reserve_barrier/_index|L9769 adds a pair invariant and the fixed point 1]]
  at the positive odd carry $d$ of a companion $m=2^\delta x+d$ of its
  source $x$; the start is $m$ and the budget is $v_3(x)$. Its clause
  with four extra edges goes past the budget by a separate size
  estimate.
  [[theory/g1_tower/L832_inverse_spine_localization/_index|L832 adds a product estimate and a carry argument]]
  at $0$, $1$ and $-1$.
- The map $S$.
  [[theory/models_computation/L5053_guarded_descent_valuation_barrier/_index|L5053 adds an invariant of the affine coefficients]]
  at $0$, for a run of $i$ odd steps, with the budget $v_3(n)+i$.
  [[theory/models_computation/recursive_capture/L5862_native_packet_potential/_index|L5862 adds a potential at the anchor -3]],
  [[theory/models_computation/recursive_capture/L5864_packet_trit_lifting/_index|L5864 adds the orbits of 0 to 8 at the anchor 7]],
  [[theory/models_computation/L9246_translated_cofactor_donors/_index|L9246 adds a growth bound]]
  at the integer $\delta-1$, where $\delta\ne0$, and L9251 adds a union
  bound for Haar measure at $-3$. L5825 and L5867 use the step to
  construct smaller predecessors, not to exclude them.
  [[theory/models_computation/L9234_fixed_tail_capture_normal_form/_index|L9234 adds a normal form for the words that pay]]
  at $-3$.
  [[theory/models_computation/recursive_capture/L5869_fixed_exit_shadow_obstruction/_index|L5869 classifies the heads at the shadows of -3]]
  and takes the transfer from L5867.
- Domain form, clause (i) in place of (ii).
  [[theory/models_computation/L5829_mixed_guard_cover_barrier/_index|L5829 adds a slope argument at the ternary point 1]]
  and
  [[theory/models_computation/source_elimination/L10017_mixed_finite_guard_obstruction/_index|L10017 adds a calculation with 38567 states at 0]].

For $T$ and $S$ clauses (i) and (ii) follow at once from the endpoint
classes in L3903 and in the proof of L5851, because $w(x)-w(a)$ has
valuation $k+v$. New here are:

- one statement for any alphabet of this form, any forward word and any
  point of $\mathbb Q_3$ as anchor, with both sides of the budget. L3902
  covers the positive integers that follow $w$ under $T$. The anchor
  here may also be negative, fractional or outside $\mathbb Z_3$;

- the actual predecessors of $w(n)$ read off at such an anchor, for each
  of the three maps, in clause (iii);

- clause (iv), which gives a separating word for every admissible pair
  of points and names the one exception.

The argument is elementary and the content is organizational.

**The search behind "new".** On 2026-12-24 the ledger, the theory
and research pages and the library cards were searched for:
transfer lemma, guard transport, shadow transport, ternary anchor,
ternary shadow, dyadic shadow, shadow transfer, guard transfer,
guard agreement, same guards, beyond the reserve, 3-integral,
anchor-native, legality domain, guard cylinder, ternary cylinder,
whole-divisor guard, odd budget, ternary reserve, ternary budget,
final integrality, exact guard, endpoint guard, source guard, positive
anchor, one residue class modulo a power of three, and valuations of
the form $v_3(n-a)$. The statements of the theory cards were also
filtered for those that name an inverse word or a predecessor, an
integrality test and a power or valuation of three. No literature
search was made.

## Standing

Proved at tier 0. The card's author derived the general argument
from the special cases in the cited proofs. No review under
`docs/verification.md` is filed.

**Dependency roles.** None. The proof is self-contained and uses
only the valuation at three and the branches of the three maps. The
cards named above are special cases or uses, not premises, and all
of them stand at tier 0. This claim does not confirm their
anchor-specific arguments.

## How to verify

Read the [proof](_proof.md). The one point to check in (ii) is that
the two endpoint valuations are compared at the last letter only,
which clause (i) permits. In (iii) check that each inverse branch
with an integral value lands in the matching branch of the map.
Then run the [exact checks](evidence/_index.md):

```sh
uv run --no-sync python wiki/theory/models_computation/L15007_three_adic_anchor_transfer/evidence/main.py
```

## Roadmap

Nothing is open in the stated claim. An obstruction built on it
still needs a proof at its anchor that no legal word lowers the
start. Past the budget it says nothing about the words not legal at
the anchor. A card that uses the comparison can cite clause (ii) or
(iii) for it and keep its own argument at the anchor.
