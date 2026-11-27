---
name: research/g0_cycles/dyadic_hole_lifting/reset_height/paired_count_transfer
desc: "Count-changing literal phases, complementary slope classes and the unresolved ordinary cyclic selector."
tags: []
sources: []
created: 2026-10-27T20:14:54Z
updated: 2026-10-27T21:03:00Z
---

# research/g0_cycles/dyadic_hole_lifting/reset_height/paired_count_transfer

***

L526 remains open. The target of this construction is a positive ordinary
cycle of smaller original primitive rank, selected from one hypothetical
least countercycle. The complete-offset construction in
[[theory/g0_cycles/L2933_unbounded_paired_offset_envelopes/_index|L2933]]
admits source rotations or the identity on its ordinary domain. Changing
the local odd counts and division counts allows genuinely different
literal outputs, but does not itself close their cyclic seams.

## The exact count-transfer interface

Write a grouped source row as $2^{A_i}w_{i+1}=3^{K_i}w_i+D_i$.
With $Z_i=C2^{h_i}3^{j_i}w_i+b_i$, a literal target word has exactly

$$
\begin{aligned}
k_i&=K_i+j_{i+1}-j_i, &a_i&=A_i+h_i-h_{i+1},\\
\rho_i&=2^{a_i}b_{i+1}-3^{k_i}b_i+
C2^{h_i}3^{j_{i+1}}D_i.
\end{aligned}
$$

Require $k_i\ge1$, $a_i\ge k_i$ and actual positive-word decoding of
$\rho_i$. The two count changes telescope on a closed phase path.
All terms, including the whole forcing numerator and both incident
phases, belong to the same source.

For an ordinary source and $b_i\in\mathbb Z[1/6]$, closed reconstruction
puts every boundary both in $\mathbb Z[1/6]$ and over the conductor
$\Delta=2^A-3^K$, prime to six. Thus the target is ordinary. Literal
positive numerators give positivity and exact odd valuations. A one-lap
target with an exponent at least three lowers the block component of
$(A-K,b)$ for a binary source; primitive target reduction instead lowers
$A-K$. Arbitrary powers do not inherit this block comparison.

The unrestricted interface is complete but supplies no selection. Given
an already existing ordinary target with the same global counts, partition
it into nonempty chunks, define $h_i,j_i$ by cumulative count differences,
and add common constants until both phases are nonnegative. Then
$b_i=Y_i-C2^{h_i}3^{j_i}w_i$ are integers. This represents that target;
it does not prove that a second, strictly smaller target exists. A bounded
intercept dictionary or a uniform positivity condition is an additional
restriction, not a consequence of this parametrization.

## A complementary construction

[[theory/g0_cycles/L2934_paired_count_transfer_component/_index|L2934]]
gives an eight-state component with $C=14$, 37 exact literal edges and
the same full-conductor and primitive-rank consumer. It accepts arbitrary
cyclic concatenations of $0$, $1$, $2^a0$, $2^a12$ and
$2^a110^b1$, for $a,b\ge1$, when a nonzero label occurs. It also
supplies the displayed S2 path that the C29 component does not supply.
These are conditional ordinary descents; the targets can leave the source
language.

The two finite components still reject the primitive positive rational
word

$$
V_7=(1,1,1,2,2,0,1,1,2,2,1,1,2,2,1,2,2).
$$

It has $(K,A)=(58,92)$,
$\Delta=241631459895276264674893207$, and
$\gcd(\Delta,\rho)=7$. Its minimum is

$$
\frac{6560937629413540667099215063}
     {34518779985039466382127601}>190.
$$

It is not ordinary. Its rejection refutes a rational or height-only
coverage assertion for these dictionaries, not an ordinary-only supplier.
The odd-total test word $(0,1,1,2,2,1,1,2,2,1,2,2)$ is a different
guard: its $(41,65)$ totals already leave the seven-normalizer residual.
Failure there cannot be counted as a surviving gap in that residual.

## Why the two slope classes do not splice locally

Matching affine slopes on any literal source and target row gives
$p_{i+1}/p_i=3^{k_i-K_i}2^{A_i-a_i}$. Therefore the class of $p_i$
modulo multiplication by powers of two and three is invariant under
uniform affine identities. The C14 and C29 classes are distinct.

At a particular source value a switch could still happen if the two
affine values coincide. Comparing all eight C14 states with the 182
states of
[[theory/g0_cycles/L2930_paired_phase_state_descent/_index|L2930's declared component]]
gives exactly 53 state-pair coincidences at integral $w\ge2$. Their
ordinary values $18w+1$ are at most 577 and all have explicitly checked
orbits reaching one. Hence no hypothetical nontrivial ordinary cycle
can switch between these exact finite dictionaries by equality at a cut.
The evidence recomputes every pair and each ordinary orbit. This does
not obstruct larger intercept families or a source-dependent nonlinear
transition; it identifies precisely what a mixed construction must add.

## Ordinary local repairs and their remaining debt

For the ordinary open label windows 1011 and 1012, source boundary
coordinates are respectively

$$
(173037,146000,82125,69293,58466),\qquad
(664557,560720,315405,266123,336812).
$$

At C29 the following integer-intercept paths restore both phase counts
and have fewer target blocks, but fail to restore the intercept:

| Window | Successive states $(h,j,b)$ | Output chunks |
|---|---|---|
| 1011 | $(0,0,46),(1,0,77),(2,-1,29),(2,0,73),(0,0,15)$ | $112\mid3\mid2111\mid322$ |
| 1012 | $(0,0,-56),(0,0,-47),(2,-1,-35),(2,0,-89),(0,0,-29)$ | $221\mid2\mid2111\mid1511$ |

Their counts are respectively $(11,19)$ and $(12,20)$. These are
ordinary paths, not cycles; the endpoint mismatch is essential.

There is a stronger obstruction at the original C29 start $(0,0,-2)$.
On an ordinary 101 prefix followed by a nonzero label, write the cut
after zero as $w=9t$. The actual target begins 11411, ending at
$522t-1$. The next source row is $32w'=243t+1$ and the next
nonzero label makes $w'$ odd and prime to three, so $t=37\pmod {64}$.
The following target exponents are two, at least five, then at least one.
Its first eight odd steps therefore use at least sixteen divisions.
An integral endpoint $29\,2^h3^j w'+b$ with integral $b$ forces
$h,j\ge0$. The source 101 has $(K,A)=(8,14)$, requiring at least
eight target steps and at most fourteen divisions. This is impossible,
regardless of phase bounds. It is a failure of that start and intercept
lattice, not of all count transfers.

Dyadic intercepts bypass that obstruction. Starting at $29w-2$ in the
two displayed ordinary windows and following their actual target for
the source's odd count ends at states $(-7,0,51/64)$ and
$(-8,0,33/64)$. The respective target division counts are 26 and 28,
against source counts 19 and 20. Exact ordinary integrality survives,
but the resulting phase deficit still needs repayment around the cycle.

A different exact interface crosses three zeros from C14 state
$(1,1,7)$ to $(2,0,1)$, with output 11234. At $w=16^3t$ it says
$F_{11234}(84w+7)=56\,9^3t+1$. Its counts are $(5,11)$ against
$(6,12)$, so it too leaves a nonzero phase difference. Merely following
the small intercept's known orbit to one does not restore the source
counts.

## Whole-lap and carry repairs

At the least boundary of $V_7$, the entire one-lap relation is empty in
each of the two declared finite graphs. A powered closed walk would
concatenate edges of that relation, so repeating the source word any number
of times does not repair either graph. This is still a dictionary statement
on a rational source.

One can also drop all intermediate dictionary constraints and follow the
actual odd map from $14w+1$ or $29w-2$ for exactly $K$ source odd steps.
At all cuts of $V_7$, none of the 33 positive odd admissible starts closes.
The same test has five closing starts on S2 and twelve on
$S_1=(1,0,2,1,1,1,2,1,2,2,1,2,2,1,2,2,1)$, recovering the two positive
calibrations. The odd-total guard has 23 admissible starts and none closes.
These tests do not exhaust fractional starts or later returns. Their exact
reconstruction is retained with
[[theory/g0_cycles/L2935_unbounded_ordinary_carry/evidence/_index|the carry evidence]].

A moving ordinary cylinder $w=r+Mt$ transports its quotient unchanged,
but its modulus changes to $3^KM/2^A$ over a source lap. It is not a
cyclic chart. Fixing a dyadic modulus $Q$ instead gives

$$
w_i=r_i+Qt_i,\qquad
2^{A_i}t_{i+1}=3^{K_i}t_i+\kappa_i,
\quad
\kappa_i=\frac{3^{K_i}r_i+D_i-2^{A_i}r_{i+1}}Q.
$$

For an aligned target write $Y_i=p_iw_i+b_i=L_it_i+c_i$, with
$L_i=p_iQ$ integral. Its exact integer seam is

$$
2^{a_i}c_{i+1}=3^{K_i}c_i+\rho_i-L_i\kappa_i.
$$

This preserves the full equation. It does not bound the relative carry
$m_i=\lfloor c_i/L_i\rfloor$. In fact
[[theory/g0_cycles/L2935_unbounded_ordinary_carry/_index|L2935]]
gives positive ordinary prefixes
$2^{6r+10}0\,022102\,0^{2r}2^r$ starting from $Y=14w+1$ and ending at

$$
p=112\,4^{3r},\qquad
\frac bp=-\frac5{17}\left((81/64)^r-1\right)
         -\frac1{112\,4^{3r}}.
$$

Every subsequent odd source state exceeds its initial one. Nevertheless
the relative carry tends to minus infinity for every fixed $Q$, even
faster than any polynomial in the dyadic phase $h=3+6r$. Thus ordinary
local integrality and a minimum cut do not supply a fixed carry domain.
The examples are open segments; full cyclic ordinary conditioning remains
an additional possible restriction. They use aligned odd counts at every
source boundary and do not rule out a bounded-carry selector that chooses
different target count allocations or another initial chart.

The source-height repair $u=(b+1)/p$ has exact transfer
$u'=(3^Ku-D+J/p)/2^A$, where $J=\rho+2^a-3^K\ge0$ for every legal
aligned target chunk. The ratio $(w+u)/(w+5/17)$ is constant through
the final run of twos in the displayed family and stays in $(0,1)$.
However, requiring it to give a complete phase-closed target reproduces
the original equation $\Delta Y_0=\rho_{\rm target}$. Nonnegative
defects alone do not select that target or its strict rank.

## The next closing obligation

The hardest unrestricted ordinary supplier is equivalent to L526 by
well-ordering and vacuity. The restricted paired supplier has no proved
strict-weakness classification. The acting tool is the complete literal
count-transfer equation with source-conditioned fractional intercepts,
including a genuine cyclic return of both phases and the offset. The
proved local repairs make such transitions available but do not select
an orbit of that relation with a strict original rank.

A concrete continuation uses a source-height-dependent domain and compresses
the maximal target exponent-one stretches exactly before studying returns
at the next non-one target row. The all-length family and its bounded
projective invariant are a first control for that compression. Appending
one source two gives the exact first target return $1113$, with the phase
$3+6r$ unchanged and intercept $-(1+7D_{r+1})/4$. Thus returning to a
non-one target row alone does not repay the phase. The construction must
retain the source residues through a switch and repay the actual phase,
not infer closure from projective boundedness. The ordinary 101 windows
with zero relative carry but negative phase, the three-zero count change,
S2 and the seven-residual V7 remain separate controls. A legal complete
return with strict original rank is still missing. The unrestricted
positive-defect equation is only the original numerator condition.
Arbitrary source grammars and the ordinary half-target problem remain
separate missing parts of the whole cycle argument.
