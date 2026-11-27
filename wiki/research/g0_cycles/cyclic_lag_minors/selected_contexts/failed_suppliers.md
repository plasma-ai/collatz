---
name: research/g0_cycles/cyclic_lag_minors/selected_contexts/failed_suppliers
desc: "Exact failures of pair windows and two-ended real charges, correlated-tail costs and the remaining integral repairs."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:29:04Z
---

# research/g0_cycles/cyclic_lag_minors/selected_contexts/failed_suppliers

***

## Constant-five and short mixed-window covers: refuted structural statements

The two retained primitive positive rational unit words of totals
(A,K)=(24727,15601) have complete pair minima

| Input | Least norm display | Shortcut phases | v_2,v_3 | Maximum pair v_2,v_3 |
| --- | --- | --- | --- | --- |
| Long word 1 | 5.2578035294342795 | 24238,24157 | 4,11 | 30,25 |
| Long word 3 | 5.906290683709882 | 2,24678 | 12,1 | 38,33 |

The exact tree exhausts all classes, with no fixed valuation cutoff.
Their minima are about 93656.153 and 149891.841. Both are rooted at that
minimum, have all distinct shortcut labels, and have gap-free totals.
The complete L=1,2,3 mixed-window families have the same minima; their
winning window weights happen to agree. The separately retained 65/41
example proves that this coincidence is not a collapse identity.
The false statement is the constant-five structural supplier on this
rational class, not every possible constant or an ordinary-source theorem.
These are the exact witnesses for
[[theory/g0_cycles/L2973_constant_five_pair_cover/_index|L2973]].

The [[research/g0_cycles/cyclic_lag_minors/selected_contexts/local_certificates|paid balanced forms and growing residue lifts]]
repair these two first tests. No untested assertion that pair windows
alone should suffice is left as a premise.

## Two-ended real charges: false universal cover

At an odd maximum M_o let P(t)=B_t log2-t log3, cyclically extended,
and suppose 1<=t<K and P(-t)<0. With N=sum_{-t<=u<0}exp(P(u)), the actual backward
identity is

    x_(-t)=exp(-P(-t))(M_o-cN/3).

Maximality yields M_o<=cN/[3(1-exp(P(-t)))]. For a positive ordinary
unit source with distinct odd labels, M_o-x_(-t)>=2 forces the weak
charge N>6 exp(P(-t)). At a minimum, the analogous interior record
charge is 3(x_t-m/exp(P(t)))>6, and the strong real test is x_t-m>=2.
Gap-free totals have no maximum co-records. Merely adding the maximum
real test therefore does not supply an obstruction.

Two retained examples concatenate a maximal ballot half-word and a
minimum-rooted second half-word with the same totals, then rotate to the
actual minimum. They have totals (130,82) and (970,612), minima about
550.3502 and 37608.89. Their interior record phases are 41 and 306;
corresponding masses are about 29.6495 and 220.8688, and gaps about
3.61059 and 35.1973. Every weak and strong real charge passes; neither
has a maximum co-record. The exact rational words and all tested records
are retained. They refute only the real-relaxation supplier
[[theory/g0_cycles/L2975_two_ended_real_charge_cover/_index|L2975]].

The best integer repair keeps the full charges. For equal-total blocks
put a=3^k,b=2^A,d=b-a,h=b+a. If their affine numerators are S_1,S_2,
solving the two actual equations gives

    x+y=(S_1+S_2)/d,   y-x=(S_1-S_2)/h,   gcd(d,h)=1.

For ordinary odd endpoints the second quotient must be an even integer.
All ballot half-words with nearest upper A and 3<=k<=15 were exhausted;
no unequal S_1,S_2 collide modulo h, ending at 51033 words for (24,15).
This is a finite failure to produce the hard integral case, not a proof
of universal incompatibility. The coupled integer charge lattice and
its common minimum remain an open, distinct construction.

## Tails and unit pairs

Put lambda=3^K/2^A. Truncating a cyclic backward affine series after r
whole periods leaves the common tail lambda^r z_i. Any fixed linear
form is therefore multiplied by 1-lambda^r; its normalized remaining
pair error is lambda^r nu. For tolerance 1/8 the two long pair minima
require 205510 and 211902 whole periods, or 5081645770 and 5239700754
shortcut rows. Outward fixed-point interval arithmetic proves that each
stated r passes and r-1 fails. This is a cost for that truncation scheme,
not a lower bound for all algorithms: the exact geometric closure is
fast. Uniform real enclosure without assuming the desired congruence
is still missing.

The unit norm exception is real: on word (1,1,3), the minimum 19/5 and
odd phase 49/5 differ by 6, with norm one although the source is not
ordinary. If a block of length l with k odd rows gives an integer phase
difference, its ordinary affine equation forces q | (3^k-2^l). Here
5 divides 9-4. The pair need not be adjacent in sorted order.

For any ordinary cyclic shortcut source with both parities,
gcd(all label differences)=gcd(all labels,c). If all labels are equal
modulo g, an even row forces that common residue to be zero and an odd
row forces c=0 modulo g; the converse follows immediately. In a
primitive denominator clearing this gcd is one, yielding alpha=q in
L2970. This identifies a conductor but does not force it to exceed one.

An ordinary-conditional upper bound does not constrain the numerical
value of a form on a nonordinary rational source. For a/q nonintegral,
one can even choose integers a b=1 mod q to obtain the affine value
b(a/q)-(ab-1)/q=1/q. That is only a paid existence statement with possibly
large coefficients, not a bounded or source-uniform selector.

## Mechanical-word repair and its limit

At gap-free totals, the strict one-bit condition -log2<P(t)<0 forces
B_t=floor(t log_2 3)=floor(tA/K). The shortcut word is
ceil((s+1)K/A)-ceil(sK/A), with at most L+1 cyclic factors of length L.
The balanced-profile argument excludes this case without a global height
bound. The following complete alternative explains what the repetition
method actually pays, under the qualified height premise H.

For K>1, comparison with (2,1) gives exp(Lambda)<4/3. Put
Z=sum_(u<K)exp(P(u)) and Z_t=sum_(u<t)exp(P(u)). The actual rows and
closure give m=Z/[3(exp(Lambda)-1)] and
x_t=exp(-P(t))(m+Z_t/3)<(8/3)m. Every even shortcut label is below
(3 max_odd x+1)/2<4m+1/2<5m for an ordinary positive source. Thus
M<5m is derived from this profile, not inferred from H alone.

Choose L=18436+6 ceil(log_2 K). Then 2^L>5H>5m. For K>=32768,
L+1<A: on 2^r<=K<2^(r+1), r>=15, it suffices that
18443+6r<3*2^(r-1), true initially and preserved by induction. Among
A phases, at most L+1 factors force a repeated length-L parity window.
The distinct integer phase labels then differ by a nonzero multiple of
2^L but by less than M<2^L, a contradiction. The factor count follows
by partitioning rotation phases at the L+1 points -jK/A, with half-open
intervals accounting for the ceiling endpoints. Primitivity gives
nonvanishing; both the actual rows and the height are charged.

Below 32768 the exact record scanner gives 33 nontrivial records, ending
at (24727,15601), and reconstructs their unique one-bit profile with
D not dividing S. K=1 has only the positive ordinary unit case A=2.
The general balanced-profile proof makes this conditional alternative
unnecessary for the exclusion, but its repetition and maximum bounds
identify precisely what fails in a wider strip. H is not assumed for
negative, offset or multiplier-five sources.

The analogous width-two complexity assertion is false. The retained
65/41 word has factor counts for L=1,...,15

    2,4,7,11,16,23,31,39,45,51,56,61,63,64,65.

Every proper prefix satisfies 2^B<3^t<2^(B+2), yet the L+1 bound fails.
An annulus size or support count alone supplies no divisibility: abstract
integers p^2+i demonstrate that such numerical hypotheses, without the
actual affine rows, need not give useful 2- or 3-adic collisions. This is
not a Collatz-source counterexample. A repair must retain ordered rows,
not infer arithmetic from a count.

## Remaining gap

The tested choices are a boundary filter, a balanced selected form, a
growing residue lift, and the full integer interior charge. Each retains
its precise first-test result above. There is no theorem that every
ordinary positive source supplies a successful nonzero choice with a
ceiling exceeding an independently justified upper bound on the same
minimum. No weaker keystone statement is asserted. The target is neither
proved nor refuted.
