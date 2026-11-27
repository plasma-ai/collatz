---
name: research/g0_cycles/global_large_reversal_returns/joint_conductors
desc: "Joint ordinary-source conductors: exact return correction, fixed-word projective rigidity, and the open varying-itinerary coupling."
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:23:44Z
---

# research/g0_cycles/global_large_reversal_returns/joint_conductors

[[research/g0_cycles/global_large_reversal_returns/_index|..]]

[[research/g0_cycles/global_large_reversal_returns/joint_conductors/evidence/_index|evidence/]]: Exact reproducible author checks for conductor normalization, signed returns, projective periods and the retained failure witnesses.

[[research/g0_cycles/global_large_reversal_returns/joint_conductors/failures|failures]]: Exact failures of minimum placement, real-product floors and graph contraction, with the surviving joint-unit gap.

***

The constant-height positive ordinary-integer source exclusion remains
**open**. Its exact arithmetic condition is

$$q\mid2^H+1,\qquad d\mid2^H-1,\qquad
\min_{i\in R}f_i\ge H+1, \tag{1}$$

where $q,d$ are the reduced denominators of the unsigned and signed
cyclic coordinates and $R$ has odd cardinality. Either conductor alone
does not supply this joint condition.
The parent
[[research/g0_cycles/global_large_reversal_returns/_index|large-return sketch]]
states the inherited scope: this supplier treats one part of the
reduction for globally least primitive even-even countercycles.
The odd-gcd and coprime bridges to unrestricted cycle exclusion remain
open. No new height coverage, whole-pillar result or independently
confirmed keystone classification follows.

## Proof sketch and standings

1. **Proved reconstruction.**
   [[theory/g0_cycles/L2073_joint_word_denominator/_index|L2073 identifies the exact ordinary denominator]]
   as $q/\gcd(q,2^H+1)$ times $d/\gcd(d,2^H-1)$.
   This is the word formulation of the requirement in
   [[theory/g0_cycles/L1069_half_arc_conductor_split/_index|L1069's half-arc conductor split]].
   The product $G_{\rm den}=qd$ and the height factor
   $G_H=\gcd(2^a-3^t,2^H+1)\gcd(2^a+3^t,2^H-1)$ must remain
   distinct. Clearing $qd$ makes auxiliary slot cores integral for
   every rational word.
2. **Proved complete return.**
   [[theory/g0_cycles/L2074_odd_return_signed_correction/_index|L2074 retains the order-sensitive correction]]
   $C_-\ge0$ in
   $(1-\mu)Y=(\mu+1/B)v+(B+1)C_-/B$ at an odd closed return.
   **Gap:** control $C_-$, or obtain an arithmetic contradiction from
   this exact equation, under all three conditions (1).
   A positive rational minimum, even with every phase above one,
   supplies neither the missing seed placement nor this control.
3. **Open stronger cancellation estimate.**
   [[theory/g0_cycles/L2078_joint_conductor_product_bound/_index|L2078 proposes $qd\ge4^{L-1}$]],
   where $L=\min_R f$. Since (1) implies $qd\mid B^2-1<4^{L-1}$,
   this would prove the full scoped supplier. It is not a strictly
   weaker keystone for that supplier. The
   [[theory/g0_cycles/L2075_repeated_base_conductor_bound/_index|repeated-base theorem]]
   proves the estimate for every odd reversal schedule on repetitions
   of $(1,L)$, $L\ge3$, including arbitrarily many normal copies.
   **Gap:** uniform cancellation across changing blocks and their
   actual cyclic order.
4. **Proved finite reduction for each fixed scalar cycle.**
   The graph below retains every sign permitted by literal valuations
   and the threshold $L$. It covers all repetitions of the scalar
   word, not only a prescribed reversal count.
   **Gap:** uniformly exclude its odd cycles under (1), as the
   primitive scalar cycle itself varies.
5. **Proved removal of the free primitive repetition count.**
   [[theory/g0_cycles/L2076_projective_odd_period_rigidity/_index|L2076 fixes that count exactly]]
   as the projective order of $2^A3^{-\ell}$ modulo $d$.
   It uses integer comparisons of two lifts with the same projective
   residue. Under $d\mid2^H-1$ the count is below $2^{H-1}$.
   **Gap:** this does not bound the primitive exponent word.
   [[theory/g0_cycles/L2077_varying_primitive_itinerary/_index|L2077 gives unbounded primitive lengths with $d=7$]]
   on positive rational coupled words. Its plus conductor fails (1),
   pinpointing what a joint-unit repair must use.
6. **Open alternative seed route.** The uniform bound on the reachable
   output and eligible valuation remains unproved.
   [[research/g0_cycles/global_large_reversal_returns/winding_order/seed_shadow|The seed-shadow argument]]
   identifies where an independent minus shadow stops sharing the
   source's binary clock. No uniform joint high/low invariant beyond
   that point is supplied here.

## A finite graph over one scalar cycle

Fix a primitive positive integer cycle $s_i$ of $3x+q$, with
$\gcd(s_i,q)=1$, literal exponent word $f_i$ of period $\ell$,
and $\bar x_i=s_i/q$. Fix $d$ prime to 6 and coprime to $q$.
Its finite graph has vertices

$$(i,r),\quad r\ {\rm odd},\quad\gcd(r,d)=1,\quad
|qr|<ds_i,\quad\nu_2(3r-d)=f_i. \tag{2}$$

Let $y=(3r-d)/2^{f_i}$. The normal candidate is $(i+1,y)$;
the reversed candidate is $(i+1,-y)$, permitted only when $f_i\ge L$.
Keep a candidate exactly when its endpoint satisfies (2).
The cone gives positive slots. Every odd graph cycle reconstructs
the rational source of L2073; on (1) it is an ordinary integer source.

There is at most one outgoing edge: for odd $y,d$, $3y-d$ and
$-3y-d$ have different 2-valuations, one exactly one and the other
at least two (or zero numerator). They cannot both match the next
exponent. There is at most one incoming edge: a predecessor of $r'$
is $(2^f\epsilon r'+d)/3$, and since $3\nmid d$ at most one sign
makes it integral. The graph is a partial permutation.

An odd cycle must visit $0<3r<d$. The sign of $3r-d$ differs from
that of nonzero odd $r$ exactly in this interval. Multiplying signs
around a closed walk shows that these crossings have the parity of
its reversal count. It therefore suffices to follow forward paths
from the finitely many eligible seeds, stopping at a missing edge
or a repeated state. No conjectured boundedness of a free $3x+d$
orbit is used: this graph's cone bounds its vertices.

Modulo $d$, an odd cycle covering $m$ scalar periods requires
$\tau^m=-1$, where $\tau=2^{\sum f_i}3^{-\ell}$.
L2076 strengthens this by identifying $m$ with the least projective
order. This is a finite decision problem for each fixed
$(s_i,q,d,L)$ even with initially unbounded reversal count.
Finiteness is not uniform absence.

## Why the sum conductor does not yet close the argument

The comparison in L2076 requires both a common exponent itinerary and
a common projective unit residue. With different itineraries, subtraction
no longer gives the bounded digit $(1-\sigma)/2\in\{0,1\}$.
L2077 exhibits the failure of a $d$-only primitive-length bound.

The negative unsigned return $-\bar x$ shares the exponent word but
has even reversal parity and reduced denominator $q$, coprime to $d$.
Clearing both denominators gives $qr$ and $-ds$ modulo $qd$:
they are not in a common projective unit class.
In rational coordinates, $\bar x\pm v$ cannot be integral unless both
denominators are one. The height conditions make the weighted
combinations $X$ and $BY$ integral instead. Those weights interchange
the comparisons after an odd half-return; a closed two-half comparison
has even parity. Neither required premise of L2076 transfers automatically.

The remaining input must use the varying primitive itinerary, both
divisibilities in (1), and reversal eligibility together. It could be
weaker than L2078, which ranges over all rational words, but no such
uniform estimate is proved. No concrete tested repair of this final
coupling is supplied here.

Ordinary integrality enters through L2073 and the requirement that
$X,Y$ are phases of one closed orbit. L2076 separately uses
$(r-\sigma r')/(2d)\in\mathbb Z$ and does not establish ordinary
integrality. The
[[research/g0_cycles/global_large_reversal_returns/joint_conductors/failures|exact failure log]]
retains the real-floor and minimum failures, the non-unit cycles and
the literal signed-map controls.
