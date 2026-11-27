---
name: research/g0_cycles/full_u_weighted_selection/constructions
desc: "Full-U path and quotient-tour constructions, the exact S-commutator criterion, near-square failures, and the live positive/mixed cut continuation."
tags: []
sources: []
created: 2026-10-28T16:25:57Z
updated: 2026-10-28T23:16:42Z
---

# research/g0_cycles/full_u_weighted_selection/constructions

***

A rational full-U source can be constructed through an integer path
$(h,u)\to(-h,-u)$ of $t$ steps and positive clock total $a$.
Each edge satisfies

$$
2^\alpha u'=3u+2^\ell-2^r,\qquad
e=\alpha+\ell'-\ell\ge1,\qquad
e'=\alpha+r'-r\ge1,
$$

where $\ell=\max(-h,0)$ and $r=\max(h,0)$. Concatenate the first
physical exponents $e$ and then the second exponents $e'$. Their total is
$2a$. The first-half sum is $a+h_0$, and their pointwise differences give
the prescribed height evolution, so this is the literal physical half
height, not an auxiliary path.

When $3^t<2^a$, the word has a unique positive rational closed solution.
Its normalized difference satisfies the displayed U recurrence with
antiperiodic boundary. That recurrence has a unique antiperiodic solution
because its boundary multiplier is $2^a+3^t\ne0$, so it is the prescribed
integer path. Primitivity, changing absolute height and the minimum bound
are separate checks. Ordinary S has not been supplied by this construction.

There is a local rigidity obstruction to short replacements. On a closed
segment with every $\alpha=1$, the two positivity inequalities force
$\ell$ and $r$ to be nondecreasing. Return to the same height forces
both to be constant. Then

$$
u'-(2^r-2^\ell)=\frac32\bigl(u-(2^r-2^\ell)\bigr).
$$

Return to the same $u$ forces this difference to vanish, so every edge
of the segment is fixed. Short replacements with the same endpoints,
length and clock total cannot remove the middle of such a run.

A tested repair removes a fixed edge of clock $\alpha$ from one state
and inserts it at another state satisfying
$(2^\alpha-3)u=2^\ell-2^r$. The same exponent is moved, so length,
total and antiperiodic endpoints are preserved. Rotating the physical word
between replacements allows the initial seam state to change as well.
These operations produced the inputs for
[[theory/g0_cycles/L2722_full_u_physical_pair_obstruction/_index|the physical-pair obstruction]]
and [[theory/g0_cycles/L2723_full_u_expanded_cut_obstruction/_index|the enlarged unweighted-family obstruction]].
The optional `evidence/produce.py` retains the finite search implementation;
its outputs require direct checking before mathematical use.

The local rigidity lemma does not say that a full-U source must have a
fixed edge. That proposed global supplier is false by
[[theory/g0_cycles/L2725_full_u_without_fixed_edges/_index|a primitive 612-letter source with no fixed edge in the entire U anticycle]].
It still has a strict physical cut. A theorem about longer return blocks
or matching contexts would need further structure; this example does not
refute such a theorem and does not prove one.

The search uses finite height and U bounds, omits zero-U transitions,
and may restrict remaining clock totals to a corridor. These are search
restrictions, not assertions covering every source. Counts or failure to
find a witness have no universal meaning. Meet-in-the-middle segment
tables join exact endpoints, lengths and sums; floating rankings only
select proposals. The claim evidence instead reconstructs the defining
closed sum independently of the search implementation.

There is also an exact obstruction to the simplest near-square construction.
For a positive half word $v$ of total $a$, replace
$(v_i,v_{i+1})$ by $(v_i+1,v_{i+1}-1)$, where $i<t-1$ and
$v_{i+1}\ge2$, obtaining $u$. Only one prefix sum in $\rho$ changes,
so

$$
\rho(u)-\rho(v)=3^{t-i-2}2^{v_0+\cdots+v_i}.
$$

For $w=uv$, the seam height is zero and

$$
x_0-x_t=-\frac{\rho(u)-\rho(v)}{M},\qquad
H_6(x_0-x_t)=\frac1M<1.
$$

Thus $U_0=x_0-x_t$ is nonintegral. All 109 legal adjacent transfers of
the exact $(306,485)$ seed retained with
[[theory/g0_cycles/L1057_uniform_weighted_pair_certificate/_index|L1057's rational weighted-family control]]
are checked as primitive even-even words with this exact antipodal cut.
Only the input word is reused; L1057's theorem is not a premise here.

Replacing a block $B$ by another block $C$ of the same length and total
changes $\rho$ by a smooth prefix/suffix factor times $\rho(C)-\rho(B)$.
The antipodal norm is then $H_6(\rho(C)-\rho(B))/M$. Any such
defect with smooth core below $M$ fails full U. This does not cover
arbitrary extensive replacements. A repaired near-square search must impose
M-divisibility and defeat that explicit core bound.

A distinct tested construction imposes M-divisibility through half-word
collisions, without an imposed U bound. At half cell $(29,46)$, split a
half into blocks $A,B$ of lengths 14,15 and totals 22,24. Then
$\rho(AB)=3^{15}\rho(A)+2^{22}\rho(B)$. Equal residues modulo $M$
of different halves give a full-U seam and hence full U along the orbit.
The finite collision test found firing physical cuts, not a uniform bound
or a counterexample. Its selected modular buckets and representatives do
not support statistical independence of the conductor and the cuts.
The exact collision word in `evidence/assets/modular_collision.json`
provides a reproducible test of equal half residues, full U and a strict
physical cut without replaying a large search. A different retained word
at half cell $(94,149)$ has $1\le |h_i|\le13$ at every phase;
`evidence/assets/nonzero_height.json` and the driver check this fact.
Full U therefore does not justify choosing a zero-height seam. Ordinary S
is missing in both controls.

## Signed quotient tours and the missing S conductor

[[theory/g0_cycles/L2727_quotient_tours_and_s_conductor/_index|The quotient-tour theorem supplies a wider exact rearrangement and its conductor criterion]].
Identify $(h,U)$ with $(-h,-U)$, keeping each edge's alpha and sign
transport. Every Euler tour of the same directed edge multiset retains
the total sign transport $-1$, hence lifts to an integer U anticycle
with the same length, clock total and absolute-height multiset. Reconstruct
both physical half words from the displayed edge inequalities. Primitivity
and the minimum bound are separate checks; ordinary S is not preserved
automatically.

For a quotient block X write
$F_X(S)=(3^{k_X}S+N_X)/2^{b_X}$ and $D_X=2^{b_X}-3^{k_X}$.
Swapping adjacent closed quotient blocks A and B changes the full S
numerator by

$$
N'_S-N_S=3^r2^p(D_BN_A-D_AN_B),
$$

where p is the preceding alpha total and r the following edge count.
If ordinary S was present, it survives exactly when
$D\mid D_BN_A-D_AN_B$. A zero commutator reconstructs the identical
rooted physical word. Thus a nontrivial swap preserving ordinary S needs
a nonzero multiple of D; this is a concrete additional requirement on a
full-U rearrangement.

The retained small controls lose conductor factors 419 and 32435 under
explicit swaps. The large L2726 control has 242 adjacent-return triples:
55 swaps give the identical word, and all other commutators have absolute
value strictly between zero and D. Another of those swaps changes the
S-numerator gcd from 1 to 929, and its reverse loses 929, while both
physical words remain primitive with minimum above 3. Full-U preservation
therefore does not justify S-conductor preservation. Coordinated changes
with compensating residue contributions remain outside this local failure.

Quotient-tour rearrangement supplies
[[theory/g0_cycles/L2726_full_u_all_weighted_pair_obstruction/_index|a primitive full-U example defeating all same-type signed smooth-weight pairs]].
Its complete positive-triple test and mixed x/S repair still succeed over
every surviving minimum-root interval. The live continuation includes those
enlarged forms in the replacement objective while retaining the exact S
residue equation. The finite examples do not prove a universal enlarged
supplier, nor do they refute the ordinary conjunction. The goal remains
the [main sketch's](_index.md) strict inequality or admitted half target.

## One exceptional block and its exact limit

[[theory/g0_cycles/L2729_one_exception_s_conductor/_index|The one-exception theorem supplies an ordinary-S obstruction for a complete structured family]].
Write the S maps of two quotient blocks as
$A(z)=(pz+q)/r$ and $B(z)=(Pz+Q)/R$, with the multipliers powers of
3 and denominators powers of 2. For a circuit $A^kB$, set

$$
\delta=Rr^k-Pp^k,\qquad
\kappa=(p-r)Q-(P-R)q.
$$

If $z_0$ is its closed initial S and $z_1=A(z_0)$, direct elimination
gives $z_1-z_0=r^{k-1}\kappa/\delta$. Ordinary S therefore requires
$\delta\mid\kappa$. For nonzero kappa the normalized difference is
$\operatorname{core}_6(\kappa)/|\delta|$.

The claim's integer U anticycle with eleven or twelve fixed edges prepended
gives an infinite primitive positive all-odd family $A^{J-1}B$, odd
$J\ge3$, of half totals $(27J+1,43J+1)$. Every phase exceeds six.
Its commutator core is 26852353 and its conductor is larger. Thus this
entire family lacks ordinary S. The first member is L2728's positive-triple
obstruction, which is independently repaired by mixed cuts.

Multiple exceptional blocks change the identity. In the same construction,
the order A,A,B,A,A,A,B contributes a nontrivial order factor to the
smooth numerator. The selected S difference still has norm below one,
but it no longer has the single fixed commutator core. A separate positive
integral affine comparison in the claim refutes unconditional extension
of $\delta\mid\kappa$ to arbitrary block order; its forcing is changed,
so it does not refute a unit-source theorem.

For arbitrary affine block order, write $b_i(z)=(p_i z+q_i)/r_i$,
$\delta=\prod r_i-\prod p_i\ne0$, and distinguish $b_0=(p,q,r)$.
Direct unrolling and telescoping give

$$
\delta(z_1-z_0)=\sum_{l=1}^{J-1}
\bigl((p-r)q_l-(p_l-r_l)q\bigr)
\prod_{0<i<l}r_i\prod_{l<i<J}p_i.
$$

Indeed closure gives $\delta z_0=\sum_l q_l\prod_{i<l}r_i\prod_{i>l}p_i$.
Substitute into $r\delta(z_1-z_0)=(p-r)\delta z_0+q\delta$ and use
the product-difference telescoping identity. This proof includes $p=r$.
For literal S maps, delta is prime to six. Ordinary S therefore transfers
every forced 2- and 3-factor of the displayed sum to the nonzero integer
difference. A common block run on either side supplies such factors;
additional valuations of the sum are possible. No exact characterization
by repetition alone is asserted.

[[theory/g0_cycles/L11055_bounded_spread_block_exclusion/_index|The bounded-spread theorem excludes every primitive order of this alphabet when boundary S values differ by at most a factor of five]],
conditional on the retained author ordinary-cycle minimum bounds. It uses
longer repeated contexts and the full two-symbol language count, rather
than a bounded number of exceptional blocks. Every mechanical balanced
order of the alphabet meets the spread condition, so that entire family
is excluded at unbounded lengths. The theorem keeps the minimum premises
explicit and makes no new independent verification claim.

[[theory/g0_cycles/L11056_local_context_minimum/_index|The local-context theorem supplies a strict difference without a global spread bound in a conditional finite period range]].
Its elementary minimum lower bounds hold over every primitive block order;
the period corollary keeps the retained ordinary minimum premise explicit.
The [local selection analysis](local_contexts.md) identifies the finite
ceiling of the uniform growth estimate and the unbounded-period gap.

The remaining link is source-dependent control of the selected difference
at unbounded periods. Reordering into a balanced
word must also preserve the full S conductor; the adjacent-swap criterion
does not supply that preservation. No decomposition into this block
language has been supplied for arbitrary physical words. These gaps leave
the complete ordinary half-target implication open.
