---
name: research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/adaptive_excursions
desc: "Source-paid actual excursions, their adaptive residue floors, and the limits of return-rank selection."
tags: []
sources: []
created: 2026-10-29T17:03:17Z
updated: 2026-10-29T17:34:41Z
---

# research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/adaptive_excursions

These supporting derivations and finite tests belong to the
[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/_index|ordinary-source selection sketch]].
They are author-recorded. They neither prove an arbitrary source supplier
nor change the standing of its conditional consumers.

[[theory/g0_cycles/L12768_large_raw_seed_excursion/_index|L12768 records the complete raw-pair obstruction and excursion]],
[[theory/g0_cycles/L12769_paid_seed_conductor_transport/_index|L12769 records the conductor and full-prefix identities]],
and [[theory/g0_cycles/L12770_adaptive_dyadic_floor_criterion/_index|L12770 records the exact adaptive-floor criterion]].

Let a complete primitive positive word have length $K$, exponent sum $A$,
$D=2^A-3^K>0$, rotated numerators $N_i$, and $G=\gcd(N_0,D)$.
Its native odd phases are $X_i=N_i/G$ at forcing $c=D/G$.
Ordinarity means that this actual $c$ is one. For a distinct pair, put
$\Delta=|N_j-N_i|$, $Q=2^{v_2(\Delta)}3^{v_3(\Delta)}$,
$U=\Delta/Q$, and $Y=U/G$. The complete $G$ is prime to six, so it
divides $U$; this is an actual positive odd integer seed at unchanged
forcing. Every forward step below uses its exact valuation.

## A raw minimum above 35 does not prevent a useful excursion

Start with the literal word in `evidence/assets/mod12_word.json` and
interchange its letters at zero-based positions 15517 and 15576. The
result is primitive with

$$
(K,A,G)=(15601,24727,1),\qquad (E,b)=(9126,9126).
$$

All its phases exceed $c=D$. Its longest repeated cyclic factor has
length 46. The minimum over all 121687800 distinct unordered phase pairs is

$$
U=\frac{N_{15569}-N_{15583}}{2^{19}}
 =\frac{N_{15579}-N_{15593}}{2\cdot3^{10}},\qquad
35.84966651<U/D<35.84966652.
$$

Thus every fully stripped raw seed exceeds $35c$. The exact audit checks
418443 pairs directly. For an omitted pair, binary common future length
$f$, its exponent sum $s$, and common past length $p$ give
$v_2(\Delta)=s+1$, $v_3(\Delta)=p$, and $f+p\le46$. Hence
$Q\le2\cdot4^{46}$. The omitted numerical distance is at least
$192D(2\cdot4^{46})$, so its quotient is at least $192D$.
The minimum is therefore global. A separate prefix-tree residue scan
agrees with the audit; it is an author cross-check, not independent review.

Nevertheless the exact orbit from $Y_0=U/G$ begins with exponent word
$13122131324$. Its segment from $Y_5$ to $Y_8$ has word $131$ and
$(K_t,A_t,E_t,b_t)=(3,5,2,1)$. With $\epsilon=Y_8-Y_5$,

$$
5Y_5=31c-32\epsilon,\qquad
-1.85c<\epsilon<-1.84c,
$$

and all four segment states exceed $10c$. The error is even and nonzero
natively. At actual $c=1$, an even error of magnitude less than two
vanishes, so the
[[theory/g0_cycles/L12356_unit_near_transition_descent/_index|near-return consumer]]
would give a strict nontrivial return with excess $2<9126$.
The actual transient is permitted; its excess is not part of the target
cycle's rank. This witness refutes a fixed $12c$ raw-seed requirement
for the full certificate menu. It proves no uniform selection theorem.

The raw seed set is not forward invariant. Here
$Y_2=(9Y_0+5c)/16<21c$, while every raw seed exceeds $35c$.
A bound on raw differences therefore need not bound their subsequent
actual orbit states.

## Strict subunit crossing and complete transport

Suppose an actual prefix $f$ of length $h$, sum $F$, and numerator
$N(f)$ carries a paid seed $Y$ to $Y_h$. Its exact identity is

$$
QG2^F Y_h=3^h\Delta+QD N(f).
$$

If $0<Y_h<c$, the original source cannot be ordinary: at actual unit
forcing $Y_h$ would be a positive integer below one. This direct
integrality exclusion needs no target-rank charge. Equality $Y_h=c$
is allowed and supplies no contradiction.

For the displayed source, the first strict crossing is at $h=11$:
$F=23$, $N(f)=1860191$, and

$$
0.97880981<Y_{11}/c<0.97880982.
$$

All earlier states exceed $c$. For the unswapped word the pair
$(15549,15569)$, stripped by $2^{22}$, has first crossing at step 11
with word $31121313115$. These are separate exact witnesses, not a
claim that every paid orbit crosses. All 206 retained source
presentations from the binary-target fixtures already have a raw seed
in $(0,c)$; their 38 repetitions are checked with the full common
numerator, divisor and gcd factor. The same finite property holds for
$111111324$.

## The conductor identifies the exact unit branch

For a proper arc from $i$ to $j$, with length $p$, sum $s$ and
numerator $N_a$, subtract the composed rows to obtain

$$
2^s(X_j-X_i)=-(2^s-3^p)X_i+cN_a.
$$

Since $\gcd(X_i,c)=1$ and $c$ is prime to six, the stripped raw seed
satisfies

$$
\gcd(Y,c)=\gcd(2^s-3^p,c).
$$

Every actual step preserves $\gcd(Y,c)$. Thus arrival at $Y_h=c$
requires $c\mid2^s-3^p$. If $Y=cz$, its entire orbit is $c$ times
the ordinary orbit of the positive odd integer $z$, with identical
valuations; arrival at $c$ is exactly arrival of $z$ at one. No
convergence assumption is made. For a binary adjacent arc, the right
side is one because $2^s-3$ is $-1$ or $1$. This prohibits exact unit
arrival when $c>1$ and becomes vacuous at actual $c=1$.

The finite check reconstructs 1070 proper oriented arcs in 22 retained
native binary records. These records are not an exhaustive native census.
The complete nonbinary source $113$ has $c=5$, phases $(19,31,49)$,
and raw seed $\operatorname{strip}_{23}(49-19)=5=c$; unit arrival
cannot be omitted from the general alternative.

## Smaller seeds do not automatically give smaller cycles

The binary source $122$ has $c=5$, phases $(23,37,29)$, and rank
$(E,b)=(2,2)$. Its paid seed 7 has exact orbit

$$7,13,11,19,31,49,19.$$

The loop is $113$, rank $(2,1)$, and is strict. Charging the whole
transient-plus-loop excess of three against the source excess of two
would wrongly discard it. Compare the primitive loop's full rank with
the original source rank, even after an actual transient.

Conversely $11222$ has $c=13$, phases
$(283,431,653,493,373)$ and source rank $(3,3,283)$. The seed
$\operatorname{strip}_{23}(493-283)=35<283$ has orbit

$$
35,59,95,149,115,179,275,419,635,959,1445,1087,
1637,1231,1853,1393,131,203,311,473,179.
$$

It never goes below $c$ and enters a primitive cycle of rank $(9,5,131)$,
higher in the first coordinate. Complete payment and a seed below the
source minimum do not imply a strict eventual cycle. Other seeds and
residue exclusions remain available, so this is not a full-menu failure.
Here $283/13<33$, so this particular example does not meet the stronger
guard $\min X_i\ge33c$. The
[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/guarded_returns|complete source $1^7 2^{10}$ defeats that native guarded per-seed inference]]:
its minimum exceeds $33c$, but a paid coprime seed below the minimum
enters a cycle with excess 40 rather than the source's excess 10.
Another pair of that same source supplies a strict same-cell full-gcd
target. Selection across seeds remains necessary, and neither example
refutes an ordinary-only selector.

## Adaptive dyadic floors and their exact limitation

For odd positive $Y,c$, let $r_n\in[1,2^n)$ be the odd representative
of $Yc^{-1}\pmod{2^n}$. Then

$$\exists n\ge1:\ r_n>Y/c\quad\Longleftrightarrow\quad c\nmid Y.$$

If $Y/c$ is an integer, every $r_n$ is its remainder and is at most
$Y/c$. Otherwise choose $2^n>Y$. If $r_n\le Y/c$, the integer
$Y-cr_n$ is nonnegative, smaller than $2^n$, and divisible by $2^n$.
It must be zero, a contradiction. Thus a finite precision exists,
but this proof gives no source-independent precision bound.

A strict subunit crossing supplies a particular floor. If its prefix
has sum $F$, $r_{F+1}$ has the same exact prefix at unit forcing: the
prefix cylinder is determined modulo $2^{F+1}$. Its positive integer
endpoint is at least one, whereas the endpoint from $Y/c$ is below
one. The composed affine map is increasing, so $r_{F+1}>Y/c$.
The converse for an individual seed is false: the seed $7/5$ above
has $r_2=3>7/5$ but stays above the unit forever.

| Source | First dyadic floor $(n,r_n)$ | Floor from the crossing $(F+1,r_{F+1})$ |
| --- | --- | --- |
| Unswapped word | $(4,13)$ | $(23,2424253)$ |
| Two-swap word | $(10,531)$ | $(24,1779219)$ |

The check tests all smaller precisions and the exact integer prefix.
The earlier modulus-twelve failure concerns modulus 12, not twelve bits.

Any positive word with $A<2K$ contains an exponent one. Its adjacent
raw seed is nonzero and coprime to $c$ by the arc identity. Hence,
on these complete sources, existence of an arbitrary-precision raw-pair
floor is exactly equivalent to $c>1$. This includes nonbinary words.
Merely computing $c>1$ and increasing precision certifies nonordinarity
already known for that input; it does not prove all candidate words
nonordinary. The missing theorem must select from a hypothesized
ordinary source using its complete rows, size and original rank.

Native signed $3x-1$ cycles through 5 and 17, $5x+1$ cycles through
13 and 17, negative $3x+1$ cycles through $-1,-5,-17$, positive one,
and the $22$ boundary are retained. Transport alone is not specific to
positive unit three. Its strict uses here are positive integer values,
the even-error threshold at actual unit forcing, and the original
nontrivial-cycle rank comparison.

All finite witnesses are reconstructed by the `excursions` section of
[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence/_index|the local evidence entry point]].
No cached arithmetic or discovery output is a required input.
