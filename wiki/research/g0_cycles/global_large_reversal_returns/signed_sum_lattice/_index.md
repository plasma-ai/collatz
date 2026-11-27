---
name: research/g0_cycles/global_large_reversal_returns/signed_sum_lattice
desc: "Signed ordinary sums, exact local cost failures, and conditional finite-lattice control of complete reversal returns."
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T23:12:26Z
---

# research/g0_cycles/global_large_reversal_returns/signed_sum_lattice

[[research/g0_cycles/global_large_reversal_returns/_index|..]]

[[research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/evidence/_index|evidence/]]: Exact local counterexamples, signed-sum rational controls, winding families and a complete forcing-59 ordinary lattice component.

***

The full target is to exclude a positive ordinary-integer source at constant
nonzero absolute half-height, including the large reversal outputs that
[[theory/g0_cycles/L1084_constant_height_small_return_exclusion/_index|L1084 leaves outside its small-crossing exclusion]].
The signed-sum formulas are exact, but no general ordinary-integrality
contradiction is proved. The remaining problem is control of the *actual
integer return component*, followed by exclusion of its ordinary lattice
cycles. A rational minimum, a collection of local integer lifts, and a
closed difference walk are each insufficient.

This is a supplier for the constant-height case of the cycle argument.
Combined with the changing-height case and the held reduction, it would
exclude a globally least primitive countercycle only when its number of
odd phases and exponent total are both even. The bridge from primitive
sources with odd gcd, including coprime totals, remains open. No converse
from that restricted exclusion to the full cycle pillar is asserted.

## End-to-end sketch and exact gaps

Use raw $U=X-BY$, $B=2^H$, $c=B-1$, $h=B+1$, $S=X+BY$ and
$\sigma=S/h$. Here $c$ is not divided by its power of three, and $h$
denotes $B+1$, not the half-height discrepancy. A block contains normal
edges followed by one reversal. Its length is $n_i$, total $A_i$, actual
numerator $R_i$, and gain $\beta_i=3^{n_i}/2^{A_i}$.

1. **Held:** L2051 reconstructs the two ordinary branches and proves their
   positive cone, conductor arithmetic and exact integrality equivalence.
   L2056--L2062 remove stated families and give a necessary positive integer
   entry. Their hypotheses do not cover every possible block sequence.
2. **Held:** L2063 gives the positive coordinate $F=c\sigma+U$ and the
   exact return $F_{i+1}=\beta_iF_i+2U_{i+1}$. Negative outputs retain
   negative offsets; positive normal edges remain in the product gain.
3. **Held for a fixed return:** L2064 bounds the count of one normal winding
   by a divisor independent of that count. The remaining word must be fixed.
4. **[GAP 1] Actual component control:** either prove the needed unit-forcing
   return components finite with every cycle strictly contracting, or replace
   that premise by a bound valid for their unrestricted winding families.
   Neither finite reachability nor gain contraction is proved uniformly.
5. **Held conditional reduction:** under the finite contracting component
   hypotheses, L2063 bounds every ordinary value and leaves a finite literal
   integer graph, uniformly in period and winding count.
6. **[GAP 2] Integer exclusion:** show those unit-forcing graphs contain no
   odd-reversal cycle, with a uniform argument across heights. The reduction
   itself does not exclude integer cycles. The forcing-59 control retains one.
7. **Open alternative:** exclude the sum divisor directly. For the same
   reconstructed rational source, $D=2^a-3^t$, $M=2^a+3^t$ and the signed
   numerator $\widetilde\rho$ give the two necessary and sufficient conductor
   conditions $D\mid h\rho$ and $M\mid c\widetilde\rho$. No bound proves
   the first impossible after the second holds in the residual class.

The linked claims are author-recorded, tier 0. No referee has confirmed
that the hardest remaining link is strictly weaker than the full supplier.

The exact reductions are filed as
[[theory/g0_cycles/L2063_constant_height_contracting_lattice_reduction/_index|L2063's finite-component lattice theorem]]
and [[theory/g0_cycles/L2064_constant_height_fixed_winding_divisor/_index|L2064's fixed-return winding divisor]].
The failed local repairs are
[[theory/g0_cycles/L2065_constant_height_local_cost_potential/_index|L2065's endpoint-power counterexamples]]
and [[theory/g0_cycles/L2067_constant_height_finite_residue_cost_obstruction/_index|L2067's finite-residue obstruction]].
[[theory/g0_cycles/L2066_constant_height_letter_cost_bound/_index|L2066 supplies the necessary letter-cost bound]]
used in their comparison and the short height-31 certificate.

## What the complete signed sum says

Put $\beta=\prod_i\beta_i<1$. Relative to a block start $j$, define
$\Lambda_m=\prod_{\ell=m}^{k-1}\beta_{j+\ell}$, with
$\Lambda_k=1$. The number $k$ of reversals is odd. Unrolling the exact
return and using $F=2B(cY+U)/h$ gives

$$(1-\beta)(cY_j+U_j)=\frac hB\sum_{m=1}^kU_{j+m}\Lambda_m.\tag{1}$$

Pair the terms $m,m+1$ for odd $m\le k-2$. The block difference identity
$U_{i+1}+\beta_iU_i=cR_i/2^{A_i}$ implies

$$Bc(1-\beta)Y_j=(1+B\beta)U_j+hc\Sigma_j,\qquad
\Sigma_j=\sum_{\substack{1\le m\le k-2\\m\text{ odd}}}
\frac{\Lambda_{m+1}R_{j+m}}{2^{A_{j+m}}}.\tag{2}$$

Here $\Sigma_j>0$ when $k>1$ and is zero when $k=1$. Subtracting
$Bc(1-\beta)$ from (2) merely produces the exact multiple
$Bc(1-\beta)(Y_j-1)$. No contradiction follows from positivity alone.
The source inverse denominators are already odd, so integral $S,U$ give
integral ordinary coordinates by their dyadic inverse formulas. L2051's
inverse-$G$ congruence supplies no additional independent restriction.

## Failures that determine the surviving repair

| Proposed input | Exact standing | Information a repair must retain |
|---|---|---|
| Pay each positive-entry block by $K\ge1$, $K\ge v/u$, or $K\ge(v/u)^2$ | Refuted by L2065, including ordinary local lifts at $H=47$ | Actual global reachability or another endpoint function |
| A potential on finitely many residues modulo powers of two and three suffices | Refuted by L2067's locally liftable negative-cost cycle | Actual integer values or a globally constrained interval |
| An ordinary real minimum selects a contracting edge | False at the retained $H=37,k=41$ rational minimum | Integrality of the same orbit |
| Letter cost and real clock magnitudes force a long consecutive ones-run | False in the alternating family below | Exact integer difference and sum information |
| Apply a fixed-winding divisor repeatedly to settle all windings | Unproved: the constant changes with the remaining return | A common bound over simultaneous winding choices |
| Finite integer reachability implies the required contraction | Unproved | Control of every directed cycle's gain |
| A contracting finite component has no integral source | False for forcing 59 | Unit forcing and an integer cycle exclusion after the reduction |

For the first rational minimum test take $H=37,k=41$ and
$n_i=3H+(i\bmod3)$. Set $t=\sum_i n_i$ and
$a=\lceil t\log_2 3\rceil=7277$, computed as the bit length of $3^t$.
Distribute totals $A_i$ by successive differences of
$\lfloor a\sum_{j\le i}n_j/t\rfloor$. In a length-$n_i$ block, put
normal twos at the zero-based positions
$f_i=\lfloor H/2\rfloor+(i\bmod2)$ and $f_i+H+(i\bmod3)+1$,
normal ones elsewhere, and put the remaining exponent in the final
reversal. Exact reconstruction gives $t=4591$, minimum returned $Y>48$
at block zero, $\beta_0>1.9$ and $Y_1/Y_0>1.9$. Its $U$ is not integral.

For the second test use blocks $(1,2)^{m_i},38$ with

$$m_i=214+\lfloor(i+1)12/41\rfloor-\lfloor i12/41\rfloor,
\quad 0\le i<41.$$

They have $t=17613$, $a=27916$, all ordinary phases above 2515, all
consecutive normal ones-runs of length one, and at their starts
$|c-U|>693338736$. Every exact clock valuation and real lower bound holds,
as does $K\le1$, but $U$ is nonintegral. Between block starts a $(1,2)$
pair sends an ordinary value $x$ to $(9x+5)/8>x$, and its intermediate
one step increases $x$, so the minimum check needs only the block starts.
L2058 already excludes this motif family under integrality. It is not a
witness in the uncovered integer residual class or a refutation of a bound
on the largest excursion $|U|$.

## Complete tests of the winding and lattice repairs

For forcing $d=59$, $H=2$, put $c=3,h=5$. At $u=-93$, the normal cycle

$$C=(3,2,1,1,2,5,1,1,4,7,1)$$

has gain $\alpha=3^{11}/2^{28}=177147/268435456$. The fixed odd return
$P=(3,1,1)$ reverses first and has $N=27,Q=32,R=59\cdot49=2891$.
L2064 gives $A_0=8208$, $hA_0=41040$, $D_0=5$ and
$D_1=8585151623$. Monotone growth excludes every $m\ge1$ in $C^mP$;
the integral source at $m=0$ survives.

At the positive output $u=57$, every return formed by $(1,1)$, then $m$
copies of $C$, then the final reversal $3$, has
$\beta_m=(27/32)\alpha^m$ and $F'=\beta_mF+114$. The one-vertex
bound in L2063 gives $114<F\le3648/5$. Its ordinary lattice consists
of $Y=5,7,\ldots,133$, with first point $F=576/5$.

$$114+(27/32)\alpha(3648/5)<576/5$$

excludes every positive winding in every cyclic sequence of winding
counts, not only a repeated identical block. With no winding,
$Y'=(27Y+665)/32$ has only the fixed point $Y=133$ as a finite closed
orbit. The source pair $(589,133)$ remains.

The full reachable difference graph from all odd seeds $0<3u<177$ closes
at 99 vertices, 25 of them eligible for reversal. Exactly one strongly
connected component admits an odd-reversal closed walk. Its 36 vertices
have the retained rational weight certificate with $b=32/33$.
The exact maximum in L2063 is

$$A=\frac{9359042975629312}{31068844930233},\qquad
\frac A{1-b}=\frac{9359042975629312}{941480149401}.$$

Rebuilding every bounded ordinary candidate and literal edge gives
134250 states and 44520 edges. Its only odd-reversal cycle has
$(U,Y)=(57,133),(-3,229),(-93,373)$, the known six-phase cycle through
133. The component has nine reversal edges, including
$-1005\to399$, the positive normal continuation $399\to255\to147$,
and the negative reversal $147\to-33$, all with their exact exponents.
This tests the large-positive-output, positive-normal and negative-output
configuration while preserving its nonunit forcing.

## Height 31 is a check, not new coverage

[[theory/g0_cycles/L2002_height_31_walk_classification/_index|L2002 classifies the complete height-31 return graph]]
into passes $(t_0,a_0)=(11545611,23091106)$ and normal windings
$(t_C,a_C)=(23091222,46185374)$, with all reversal outputs equal to one.
L1084 together with this classification already excludes ordinary sources.
Neither argument below enlarges that height coverage or rechecks L2002's
complete graph computation.

The first 2435 normal steps from $U=1$ have 581 letters at least three,
end at $-1975826921$, and have no exponent exceeding 31. L2066 gives
$K(\mathrm{pass})^5>2$, while
$K(\mathrm{winding})\ge2^{2930}$. Any odd positive number of passes
and any number of windings therefore violate $K\le1$.

Alternatively, $3^5<2^8$ proves $3^{t_0}/2^{a_0}<1/2$ without giant
powers, and $a_C>2t_C$ proves the winding gain below one. The one-vertex
bound gives $2<F<4$ at $u=1$. Ordinary $Y\ge1$ instead requires
$F\ge2B^2/(B+1)>4$. Both short certificates explicitly consume L2002.

## Controls, limitations and next mathematical input

The literal affine identity for multiplier $m$ and forcing $d$ is
$x=d\rho_m(w)/(2^a-m^t)$. The evidence derives it from the actual
cycles of $3x-1$ through 5 and 17, $5x+1$ through 1, 13 and 17,
and negative $3x+1$ cycles through $-1,-5,-17$. Their primitive
$(t,a)$ are respectively $(2,3),(7,11)$, $(2,5),(3,7),(3,7)$,
and $(1,1),(2,3),(7,11)$. All are coprime: an even-even-only cycle
argument passes them vacuously. They check the formulas, not the missing
scope bridge. The forcing-59 cycle has primitive pair $(6,10)$ and
constant $H=2$, so its survival is a nonvacuous even-even control.

The exact local forcing-one reversals $(213,35)\to(53,5)$ and
$(213,23)\to(35,5)$ give $U:-67\to13$ and $29\to-5$ respectively.
They verify (1) of L2063 with both signs of output. The first is the
unreoriented transition $(213,35)\to(5,53)$.

The joint residual guards L2001, L2002, L2004 and L2007, on their stated
gcd scopes and qualifications, leave $H\ge37$, $H\notin\{39,43\}$ and
odd reversal count at least 19. Their uses of L328 retain its qualification:
the normalization is independently reviewed, while Rhin's published source
proof is not verified in this corpus. The new conditional lattice and
winding arguments do not use that logarithm bound.

The next decisive input is an actual **unit-forcing** return component
with a large positive reversal output and exact normal winding data, or
a symbolic family of such components. Its first test is to check every
cycle gain, then construct L2063's bound and ordinary graph while retaining
all outgoing reversals and negative offsets. A finite example calibrates
the method; it cannot replace GAP 1 or the uniform-height part of GAP 2.
The forcing-59 test proves this repair is executable and does not exclude
the required controls. Bounded inverse searches do not supply or rule out
the missing unit-forcing component.

The proposed stronger letter-cost potential may be unnecessary:
$(3/2^e)\kappa(e)$ is $3/4$ for $e=1,2$ and $1-2^{-e}$ for $e\ge3$.
Hence nonnegative letter cost on every cycle implies strict gain
contraction, but negative-cost contractive windings need not obstruct
the lattice reduction. If a unit-forcing component has an expanding
cycle, its exact interaction with the additive offsets and integer
lattice is the unresolved replacement input, not an automatic exclusion.

The [[research/g0_cycles/global_large_reversal_returns/winding_order/_index|winding-order analysis]]
retains a partial replacement for that mixed-gain case: two simultaneous
grouped counts and a symmetric two-run order admit exact divisors, while
an ordinary integer non-unit cycle refutes the tested unequal-run extension.
Its [[theory/g0_cycles/L2071_constant_height_finite_congruence_closure/_index|finite-congruence theorem]]
also shows why residue closure with unrestricted repetition cannot supply
the missing exact ordinary endpoint equality. The unit-forcing component
and unrestricted cyclic-order gaps remain open.
