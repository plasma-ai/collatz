---
name: research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction
desc: |
  Signed consecutive-block telescopes and bounded polynomial Mahler
  relations for THEOREM T's literal tower are excluded by L781's
  exponent/valuation argument. Exact seed diagnostics and reduced-height
  quality estimates accompany the obstruction. Value-only and other
  explicitly untested representations remain open; no seed kill follows.
tags: []
sources: []
created: 2026-10-20T01:14:12Z
updated: 2026-10-20T01:14:12Z
---

# research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction

[[research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction/evidence/_index|evidence/]]: Exact reconstruction of eleven tower blocks, all run telescopes,
seed factors and kernel ranks, pd and carry-mutation controls,
reduced-height comparisons, ten block groupings, and the dyadic
polynomial relation probe with a known Mahler positive control.

[[research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction/quality|quality]]: On the literal tower, raw seed truncations have quality tending to
1/log2(3), while maximal one-tail completions have limsup
5/(4log2(3)), still below one. Unit zero gaps preclude 3-adic
height cancellation. Exact finite intervals distinguish the strata.

***

The two investigated repackaging classes fail for the literal tower:
signed telescopes of consecutive blocks with a finite common-base affine
grammar, and polynomial linear Mahler equations. The all-level reason is
[[theory/g1_tower/L781_tower_mahler_linear_obstruction/_index|L781's exponent/valuation obstruction]],
an independently verified proof at tier 1. No conclusion about the rationality
or integrality of the tower's 2-adic seed follows.

The target is the word defined by
[[research/spine_potential/g1_tower_kill_l527/leads/reanchor_realizer_pinch/_index|THEOREM T's floor recurrence]],
with `L_i=2^(i+4)` and `kappa_i=25(i+1)`. Neither an automatic word nor
L614's linear ray is substituted for it. THEOREM T's H1 and DIV*
assertions remain candidate material; the obstruction needs only its
literal construction. L601's tape equivalence and L696--L699 retain
their tier-0 qualifications and are not premises of L781.

## The attempted arithmetic link

In word-order run notation, `S_j=sum_(h<=j)d_h` and
`H_*(x)=sum_(j>=0)2^j x^(S_j)`. The route would have had three links:

1. Derive an exact series representation and the evaluation identity
   `-nu(w*)/2-1=H_*(2/3)`, preserving the odd-branch constant.
2. Repackage into a finite integer Mahler grammar to which a value
   theorem actually applies.
3. Obtain irrationality, hence nonintegrality, after checking that value
   theorem's hypotheses and standing.

Link 1 holds by exact telescoping with its finite terminal correction,
proved in L781. Link 2 is false in the classes defined below. Link 3 is
therefore not reached. In particular no conclusion of L699 is consumed
and its staged dependency audit is not triggered by this investigation.
A polynomial relation alone would in any case need a further bridge to
L699's specific first-order constant-coefficient grammar.

## Consecutive-block telescopes: all ten starts

Write `a_i` for block `i`'s first run index and `b_i=a_(i+1)-1`.
The non-termwise block sum is

\[
 F_i=\sum_{j=a_i}^{b_i}2^j(x^{S_{j-1}}-x^{S_j})
 =2^{a_i}x^{S_{a_i-1}}
    +\sum_{j=a_i}^{b_i-1}2^jx^{S_j}-2^{b_i}x^{S_{b_i}}.
\]

For `q=1,2,3,4`, and each `1<=a<=q`, put
`B_m=sum_(i=a+mq)^(a+(m+1)q-1)F_i`. Its signed exponent family is
exactly the displayed family over the full run interval of the group:
one positive initial boundary, positive internal coefficients `2^j`,
and one negative final boundary. Internal boundaries have been combined,
not discarded. The total is

\[
 \sum_{m\ge0} B_m=1+H_*(x)-\sum_{i<a}F_i(x).          \tag{G}
\]

This identity is formal and also valid at `x=2/3` in `Q_2`.
The tested finite closure class allows any fixed number of auxiliary
series, fixed rational-function coefficients, and one integer base:

\[
 G(x)=P(x)+A(x)G(x^b),\qquad
 \sum_m B_m=r(x)+R(x)G(x),\qquad b\ge2.              \tag{C}
\]

This includes integer signed affine exponent maps `E -> bE+t`, fixed
Laurent shifts, finite rational normalizations, and a finite collection
of powers of the same base. The proof gives the conversion for the last
case. The weights and (G) are required: a visual correspondence between
exponent sets is insufficient.

| `q` | Starts `a` | Finite groups checked per start | All-level disposition |
|---:|---|---|---|
| 1 | 1 | 24 | (C) excluded by L781 |
| 2 | 1, 2 | 12, 11 | (C) excluded for each start |
| 3 | 1, 2, 3 | 8, 7, 7 | (C) excluded for each start |
| 4 | 1, 2, 3, 4 | 6, 5, 5, 5 | (C) excluded for each start |

The finite checks compare each collected signed polynomial with its
uncollected run telescope. The proof, not the count of checks, excludes
(C) for every level and even every fixed `q>=1`.

## Polynomial relations and the source grammar

The second tested class is exactly

\[
 \sum_{a=0}^4 P_a(x)H_*(x^{2^a})=Q(x),\qquad
 \deg P_a,\deg Q\le64,\qquad P_a,Q\in\mathbb Q[x].  \tag{P}
\]

Above degree 64, coefficient equations remove `Q`. The 325 remaining
columns are the coefficients of the five `P_a`. Exact row reduction
modulo the prime 65521, using support coefficients through degree 20000,
gives rank 325; the final pivot already occurs at exponent 400. The
retained pivot exponents specify the finite matrix. The positive control
`K(x)=sum_(j>=0)2^j x^(2^j)`, satisfying `K-2K(x^2)=x`, has sampled
rank 73 under the identical convention. These are finite diagnostics.
L781 supplies a separate proof for every polynomial degree, finite
order, and integer base, without extrapolating this rank calculation.

The source comparison is with
[[../library/bugeaud_yao_2017_padic_irrationality_exponents/_index|Bugeaud--Yao's Theorem 3.1 and its rational-argument remark]].
Its required equation `f=A/B+(C/D)f(x^b)` would, after clearing
denominators, be an order-one instance excluded here. Thus the missing
hypothesis is the functional equation itself. No Hankel determinant or
value theorem can supply it. The source statements were read; their
proofs are not verified or consumed. A different auxiliary function
connected only at its evaluated value is in the untested complement.

## Why cancellation does not repair the exponent defect

At the first run index `k_i` of block `i`, every fixed number of following
run lengths totals `O_R(i)`, while earlier anchors already contribute
`L_i-32` ones. Thus `S_(k_i+R)/S_(k_i)->1`, and consecutive support
gaps tend to infinity. In a putative polynomial relation choose its
largest dilation `b^J` and a nonzero multiplier coefficient `c x^ell`.
The coefficient at `b^J S_(k_i)+ell` has precisely one contribution
from that dilation. A smaller dilation can collide only by satisfying

\[
 b^a S_h+t=b^J S_{k_i}+\ell,\qquad a<J.
\]

This forces `h-k_i->infinity`. Since the series coefficient at `S_h`
is `2^h`, its valuation eventually exceeds that of `c2^(k_i)`, even
after any fixed multiplier coefficient. The selected term cannot cancel.
Finite affine systems reduce by forward substitution and linear
dependence to a forbidden scalar relation. No matrix inverse is needed.
This is the new obstruction beyond the door's raw sorted-support ray
test: it admits polynomial shifts, signed cancellation, and finite
auxiliary states.

## Exact finite reconstruction

The evidence rebuilds eleven blocks, 162988 parity letters and 80
one-runs. At each of the 80 completed-run cutoffs it checks the rational
telescope, by integer denominator clearing against the bitwise carry
recurrence. It replays the shortcut orbit of every block's least
nonnegative cylinder representative. The first nine pairs `(N,beta)`
are

```text
(64,63), (190,189), (470,464), (1061,1058), (2282,2281),
(4772,4771), (9807,9806), (19945,19943), (40302,40300).
```

The next two are `(81174,81173)` and `(162988,162987)`. These values
do not prove any asymptotic beta growth.

Padding by a future block yields the finite pd minima for blocks 1--10:
`14,16,20,24,28,34,41,50,36,43`. Cutting at block 9 instead gives its
spurious terminal minimum 1. No floor is asserted for the final built
block. Deleting the growing slack reproduces the depth-2 pd witness at
position 233. Deleting the odd-branch deposit rebuilds zero carry.

For the seed's first 162988 low-to-high binary digits, every length
`1<=n<=12` has `2^n` factors. The retained asset gives a position for
each of the 4096 length-12 factors. For the parity prefix itself,
`p(n)=n+1` holds through 12, but `p(13)=15`; the factor
`0 1^11 0` already explains the extra factor. The global minimal-input
complexity assertion is therefore false, not an established property
of this word.

The cumulative kernel convention uses all streams
`(bit_(2^a k+r))_(0<=k<512)` with `0<=a<=e`, `0<=r<2^a`, as vectors
over `F_2`. For `e=0,...,7` their ranks are
`1,3,7,15,31,63,127,255`; Thue--Morse gives `1,2,2,2,2,2,2,2`.
The old unretained measurement did not fix this convention, so this is
an explicit reconstruction, not a claimed recovery of its missing code.

At precision 162988 the mutation `C -> C+2^17` first changes seed bit
17, next changes bit 18, and changes 81856 bits in total. The guaranteed
law is preservation below 17 and a flip at 17, since the residue
difference is `-2^17 (3^O)^(-1)` modulo `2^N`. Higher-bit invariance is
false. All of these observations are finite; a low factor count on a
finite prefix would not establish eventual periodicity of the full seed.

## Quality screen and route disposition

The
[[research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction/quality|reduced-height analysis]]
uses the
[[research/spine_potential/g1_tower_kill_l527/leads/transfer_gap_complement_atlas/_index|atlas's quality dial]]
on the actual tower. Raw truncations have limiting quality
`1/log_2(3)`; the maximal one-tail completions have uniform limsup
`5/(4log_2(3))<1`, attained along the anchors. The first-window,
near-anchor, and anchor strata have different limits. Every raw and
one-tail row after block 2 in the finite run is below 1. The three
one-tail rows of block 1 are finite exceptions, not cofinal witnesses.

The corresponding two-coordinate Liouville/Ridout attempt lacks a
positive valuation-versus-height margin. The
[[research/spine_potential/g1_tower_kill_l527/routes/sunit_alignment_bridge/_index|S-unit attempt]]
instead lacks a finiteness theorem with growing term count; applying
fixed-dimensional bounds at successively larger dimensions supplies
no common exceptional set. The
[[research/spine_potential/g1_tower_kill_l527/routes/complexity_amplification_floor/_index|complexity floor]]
for this one seed is equivalent to irrationality by the one-sided
complexity theorem and the rational/eventually-periodic digit lemma.
Adamczewski--Bugeaud Theorem 1B assumes irrationality; its conclusion
does not prove it. None of these screens supplies an arithmetic input
beyond the existing seed-tail obligation.

## Post-mortem and exact complement

The signed regrouping attempt sought a new finite grammar by retaining
cancellations across several blocks. Collection does create negative
boundary terms, but its full total differs from `H_*` only by a finite
polynomial. Finite auxiliary states cannot evade scalar elimination.
The failure is proved for class (C), not inferred from an unsuccessful
search for a small system. Increasing `q` or adding finitely many states
inside that class does not reopen it.

The polynomial attempt allowed a larger grammar than L699 requires,
with shifts and up to four iterates. Its finite matrix has no candidate,
and the valuation proof excludes every larger finite order and degree
at a common base. A larger matrix or a different integer base therefore
does not repair this attempt. The failed link is still the production
of a useful arithmetic representation, not the value theorem's margin.

The quality screen likewise needs a different approximant construction;
more raw cutoffs do not change its asymptotic deficit. The complexity
diagnostics give no uniform information about the unread tail. There is
no surviving proof link within these tested classes to justify repeating
the same investigation.

Precisely untested are: identities that hold only after evaluation at
`2/3`; unrelated auxiliary functions joined to this value by a new
arithmetic identity; nonlinear or non-rational recovery from auxiliary
series; substitutions outside the stated power-dilation class;
noncommensurable multiple-base systems; and infinite-state or
level-dependent coefficient/shift rules. Methods outside Mahler
repackaging also remain untested. None is asserted to work.

Reopening requires an explicit construction in that complement and its
exact evaluation identity, or a defect in L781's proof. The next useful
mathematical decision is whether such a different representation can be
named with a tractable missing link. The present result closes the two
specified route classes and leaves `nu(w*) notin Z_(>=0)` open.
