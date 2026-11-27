---
name: research/g0_cycles/coupled_height_excursions/diagnostics
desc: "Exact controls, scoped local failures, the integer repair through zero and the remaining source-closure interface."
tags: []
sources: []
created: 2026-10-26T06:48:30Z
updated: 2026-10-26T10:22:00Z
---

# research/g0_cycles/coupled_height_excursions/diagnostics

***

## Complete excursions and affine offsets

[[theory/g0_cycles/L2101_excursion_affine_boundary_equation/_index|L2101]] proves the complete returning-height defect. On the block
$\alpha=(1,2,1,1)$, $\beta=(2,1,1,1)$, $H=(3,4,3,3,3)$,
the unchanged averaged numerator is 101, outside the four literal numerators
of length four and total five. Nevertheless $N=17$, $d_0=0$, $c_0=4$ and
$v=(1,1,1,2)$ give a nonzero-offset correction, realized by the exact integer
table in the proof. This does not contradict
[[theory/g0_cycles/L1078_common_one_padding_obstruction/_index|L1078]],
which fixes the unchanged averaged boundary.

Keeping those repaired coefficients and retaining the source letters on a
height-three complement gives $c'=(3c-8)/2^e$. It cannot return from 4 to 4
over a nonempty complement. This refutes that gluing rule. It does not refute
the choice of another denominator, a complementary letter change, or global
scale transport.

The exact controls from
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|changing-height reconstruction]]
are retained as input words. These are comparison fixtures, not premises of
the universal return proofs.

| Word | Half totals $(t,a)$ | Reduced denominator of $S_0$ | Reduced denominator of $U_0$ | Source status |
|---|---|---:|---:|---|
| W1016 | $(10,16)$ | 6487 | 1 | Positive rational, not ordinary integer |
| W915 | $(9,15)$ | 2617 | 1 | Positive rational, not ordinary integer |
| W2337 | $(23,37)$ | 43295774645 | 1 | Positive rational, not ordinary integer |
| L1081 word | $(5,8)$ | 1 | 499 | Positive rational, not ordinary integer |
| L1077 example | $(11,18)$ | 84997 | 439291 | Positive rational fixture with an exact fold |

All five pass the coupled decomposition and every complete-block defect test.
The L1081 word is $(1,2,2,2,4,1,1,1,1,1)$; all 35 positive length-five,
total-eight target words fail divisibility of their numerator by 13.
It does not refute a selector consuming ordinary $U$-integrality.
Conversely, the first three words have integer $U$ but noninteger $S$.
Their ordinary rational source values exceed 1, so merely replacing
$S$-integrality by the bound $P_i\ge2^{H_i}$ loses a necessary global premise.

The L1077 example uses $u=1$, $z=2$ and $B=(1,1,1,1,1,1)$ in the family of
[[theory/g0_cycles/L1077_padded_excursion_integer_descent/_index|L1077]].
The finite divisor test of $B_S(i)=N\rho(v)$ finds nine cuts, all with
$N=9$ and $\gcd(9,D)=1$. The other four fixtures have no such zero-offset
divisor fold at any half cut. This exhaustive finite statement for the retained
words says nothing about nonzero offsets in the global boundary equation.

## Ordinary zero passages

At zero height $S=x+y$, $U=x-y$, with $S,U$ even and $S\equiv U+2\pmod4$.
Suppose a maximal zero-height passage starts with nonzero integral $U_0$,
contains $z$ steps including its departure, and has normalized total $A_0$. While it stays at
zero, the next $U$ must be even, so $\alpha<v_2(U)$; on departure the next
$U$ is odd, so $\alpha=v_2(U)$. Since the zero-height forcing is $C=0$,

$$
A_0=v_2(U_0),\qquad U_{\rm out}=3^z\operatorname{odd}(U_0),\qquad
2^{A_0}S_{\rm out}=3^zS_0+2\rho(\alpha_{\rm passage}),
$$

where the odd part retains its sign. This exact law supplies no odd-prime
divisibility on its own. The rational controls pass it while failing ordinary
$S$-integrality:

| Word | Zero phase | $U_0$ | $S_0$ | Zero letters | Output $(h,U)$ |
|---|---:|---:|---|---|---|
| W1016 | 5 | $-4$ | $882534/6487$ | $(1,1)$ | $(-3,-9)$ |
| W915 | 8 | $-2$ | $43908/2617$ | $(1)$ | $(-1,-3)$ |
| W2337 | 20 | $-4$ | $1806556074522/43295774645$ | $(1,1)$ | $(1,-9)$ |

The W2337 zero passage does not itself reverse the inherited positive sign.
Departure from zero and a sign reversal must be distinguished.

The positive odd integer pairs

$$ (229,31)\longmapsto(43,47)\longmapsto(65,71)\longmapsto(49,107) $$

have exponent pairs $(4,1),(1,1),(2,1)$ and heights $(3,0,0,-1)$.
Every entry is prime to 3. Across the zero passage the selected ordinary
value grows from 47 to 49, and the weighted potential grows from 47 to 98.
Thus pointwise continuation through zero fails even with exact local integer
paths. These paths are not halves of a closed source cycle.

The local pair $(329,41)$ gives heights
$(3,3,3,3,1,0,-1,0,-1)$ and differences
$(1,-1,-5,-11,-5,-4,-3,-2,-3)$. It remains a nonreturning-height boundary
control; a source-independent complete-excursion formula cannot be applied
to its incomplete four-step height change.

## The two positive-height return domains

[[theory/g0_cycles/L2102_changing_height_floor_return/_index|L2102]] decreases $P=2^HY$ under $r+2s<L_*$, where $L_*$ is the minimum
pre-reversal forcing. Its proof needs the all-one prefix and the prefix ending
in 2 as separate exceptional cases. Its exact finite check has $n\le5$ and
$3\le H\le7$, starts with odd $r\le(2^{H_0}-1)/3$, and retains intermediate
$|U|<100000$. It finds 315 qualifying paths, 314 with changing height, and
15 small-numerator cases. This is a finite proof check, not a reduction to a
finite domain.

[[theory/g0_cycles/L2103_positive_height_small_endpoint_return/_index|L2103]] decreases the ordinary $Y$ with only small endpoints and $H_i\ge1$.
No height floor beyond positivity is required. Its first exceptional form
and possible second exceptional form are checked for $H\le12$; the exact
counts are 1024 and 346. The three explicit integer lifts are in its proof.
Neither theorem implies that all source reversal segments satisfy its
endpoint hypotheses. Their potentials and assumptions must remain distinct.

## Repeated zero pump and the discrete repair

The counterexample to the refuted assertion [[theory/g0_cycles/L2104_zero_height_reference_bound/_index|L2104]] is a zero-containing path with small endpoints and
$\nu+\eta>1$. Its ordinary integer lift still decreases. For a fixed path,
[[theory/g0_cycles/L2105_local_integer_return_residue/_index|L2105]] supplies the exact residue class $Y_0=b\pmod{2^m}$ and the criterion
$b_3>\eta/(1-\nu)$ when $\nu<1$. That theorem is the local consumer used
here; it supplies neither source closure nor global target selection.

Consider the same 31-step prefix and 22-step suffix, but repeat the 17-step
zero block any number $k\ge0$. The difference endpoints stay
$(H_0,r)=(3,1)$ and $(H_n,s)=(13,2727)$.
The block's contraction ratio and fixed heavy value are

$$q=129140163/134217728,\qquad X_*=866006063/5077565.$$

For starting light reference $Y_0=3$, composition of the three affine maps
gives the endpoint

$$3\nu_k+\eta_k=L+(E_0-L)q^k,$$

where

$$
L=\frac{214688960442408409}{174463804946513920},\qquad
E_0=\frac{17469840698385866428839635}{9671406556917033397649408}.
$$

Both satisfy $1<L<E_0<3$, and $0<q<1$. Therefore this entire repetition
family satisfies $3\nu_k+\eta_k<3$. Also
$\nu_k=\nu_0q^k$ with $0<\nu_0<1$.
This conclusion follows from the exact affine formula, not from a bounded
search over $k$. It is restricted to this prefix, block and suffix.

The least and next ordinary integer lifts are checked at $k=0,1,16,64,128$;
their least representatives have respectively 85, 112, 518, 1812 and 3538
binary digits. They all exceed the affine threshold. Hence repeating the
known pump does not refute the ordinary-value repair, even though it refutes
the reference-at-one bound.
[[theory/g0_cycles/L2106_integer_zero_height_return/_index|The uniform ordinary-lift repair]]
keeps the actual integer $X$ instead of the reference path. Its cone residual
obeys $2^\alpha(X'-3Yz')\le1$ and is an integer, hence is nonpositive.
Entry occurs before any zero, and the final physical value is
$X_n/2^{H_n}<Y$. This proves the least ordinary residue threshold for all
small-endpoint paths, without using full source closure or the stronger
real-reference-at-three bound. Full closure and earlier negative-height
excursions remain separate obligations.

The integer cone evidence checks 641 actual small returns with
$3\le H_0\le9$, all permitted positive odd $r$, and odd $1\le Y\le257$,
stopped at the first negative height or at 80 steps. Of these, 164 pass
through zero. It checks least and next lifts of the pump at counts
0, 1, 2, 16, 64 and 128. In the retained rational reference, the first cone
loss is at edge 298, landing at height zero with a positive rational
residual at most $2^{-\alpha}$. It therefore fails exactly the new integer
rounding premise.

An additional finite test follows 135000 actual integer starting pairs:
$H_0=3,\ldots,10$, odd $1\le r\le63$ with $3r<2^{H_0}-1$, and odd
$3\le Y_0\le2001$. It stops at a value 1, the first negative height, or
100 steps. There are 3600 small-endpoint returns, 792 through zero, and
1576 with both starting entries prime to 3. All pass the reference-at-three
estimate and actual descent. The largest actual ratio is $349/871$; its
starting pair is not prime to 3 in both entries. These counts support a first
test only and do not certify a uniform statement.

The [seed-return analysis](seed_returns.md) keeps the ordinary increasing
interval $639\to911$ outside the theorem's nonnegative-interior domain.
The [letter-transfer test](letter_moves.md) and
[closed macro calculation](two_run_macros.md) test two different repairs
of the remaining global link. The first loses word compatibility; the second
proves two grouped-family exclusions under L328. The passing separated-run
tests do not give a uniform cut-size bound: L2108 refutes that bound at every
cut of a compressed primitive rational source. Regrouping complete returns
excludes that whole counterfamily under L328. The
[recursive-pair argument](recursive_pairs.md) supplies a uniform invariant
and removes all finite exceptions in its stated grammar. Its rational
coverage is refuted even after power operations are added; ordinary-source
coverage remains open.

## Sign, multiplier, and forcing controls

| Map and start | Exact primitive exponent word | Excluded premise |
|---|---|---|
| $3x-1$, 5 | $(1,2)$ | Forcing sign; primitive totals $(2,3)$ |
| $3x-1$, 17 | $(1,1,1,2,1,1,4)$ | Forcing sign; primitive totals $(7,11)$ |
| $3x+1$, $-1$ | $(1)$ | Positive ordinary source values |
| $3x+1$, $-5$ | $(1,2)$ | Positive ordinary source values |
| $3x+1$, $-17$ | $(1,1,1,2,1,1,4)$ | Positive ordinary source values |
| $5x+1$, 13 | $(1,1,5)$ | Multiplier 3 |
| $5x+1$, 17 | $(1,3,3)$ | Multiplier 3 |

The multiplier-three sign controls have negative conductor. Doubling any of
these words gives zero half-discrepancy and a nonprimitive presentation, so it
cannot justify strict decrease from the doubled length.
For the nonzero-offset block, changing multiplier to $b$ leaves exact residual
$4(b-3)(b^3+b^2+3b+10)$, equal to 1400 at $b=5$.
For the cone proof, multiplier 5 changes the seed sum from
$4\cdot2^H/2^\alpha$ to $6\cdot2^H/2^\alpha$ and destroys the stated
residual. Under $3x-1$ the small positive seed has the wrong forcing sign for
the initial negative crossing. Negative cycles fail the lower bound on $Y$.

All six period-six $3x+59$ words from
[[theory/g0_cycles/L1075_forcing_59_short_cycle_control/_index|L1075]]
are replayed. They have full integer $S,U$ but forcing $59Q,59C$, not the
literal forcing used by the proofs. Their maximum $H$ is at most 2, so the
minimum forcing cannot exceed $r+2s$ for positive integer outputs.
Their half cell $(3,5)$ has no literal numerator divisible by $D=5$;
an apparent division by $N=5$ loses the required coprimality.
These controls identify the exact missing premises, rather than declaring a
general failure of affine correction or integer residue selection.
