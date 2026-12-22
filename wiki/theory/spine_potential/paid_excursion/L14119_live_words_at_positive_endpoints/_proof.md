---
name: theory/spine_potential/paid_excursion/L14119_live_words_at_positive_endpoints/_proof
desc: |
  Count distinct endpoints after a long path by the size
  of a short image. Select an endpoint with few live words.
tags: []
sources: []
created: 2026-12-19T13:25:20Z
updated: 2026-12-19T13:25:20Z
---

# theory/spine_potential/paid_excursion/L14119_live_words_at_positive_endpoints/_proof

[[theory/spine_potential/paid_excursion/L14119_live_words_at_positive_endpoints/_index|..]]

***

## 1. All later images of an interval

Use the shortcut map $T(2v)=v$, $T(2v+1)=3v+2$. Take
$X\ge4$, $m=\lceil\log_2 X\rceil$, $X'=2^m$ and
$t=\lfloor(\log_2 X)/2\rfloor$. All intervals of inputs
are on the positive integers. We bound the number of
distinct sites through $X$ reached at any date at least
$t$ from an input through $X$. The intervening path can
leave the interval and return arbitrarily often.

Put $B=T^t[1,X']$ and $F=|B|$. Each word of $t$ departure
parities occurs $2^{m-t}$ times on $[1,X']$. Indeed adding
$2^i$ preserves the first $i$ bits and changes the site at
date $i$ by $3^j$ if those bits contain $j$ ones. This
toggles the next bit and proves the assertion by induction.
For $x\le X'$ with $j$ odd departures through these $t$
steps,
$$
                     T^t x\le 2^{m-t}3^j .
$$
Just before each of the $t$ updates the current upper
bound is even. Thus an odd input is at least one below
it, allowing the factor $3/2$ without an additive error.

The $F$ distinct images are positive integers. Integrating
$\sqrt u$ up to $F$ and then counting with multiplicity gives
$$
 \frac23 F^{3/2}
 \le \sum_{x=1}^{X'}\sqrt{T^t x}
 \le (X')^{3/2}\rho^t,\qquad
 \rho=\frac{1+\sqrt3}{2\sqrt2}<\frac{483}{500}.
$$
The last comparison follows by squaring twice. Since
$2\cdot483^{21}<500^{21}$, this gives
$F\ll X2^{-2t/63}$.

Let $A$ consist of the sites through $X$ on the forward
orbits from $B$, including date zero. Take a finite union
$U$ of initial stretches of these orbits covering $A$,
one stretch per start. This is possible since $A$ is finite.
Except for the first $t$ positions on each stretch, every
site belongs to $T^t U$. Also deleting a site loses at most
one image. Hence
$$
 |A|-|T^t A|\le |U|-|T^t U|\le tF.
$$
As $T^t A\subseteq B$, the number in question is at most
$$
 |A|\le(t+1)F\ll (1+\log_2 X)X^{1-1/63}
                  \ll X^{1-1/64}.
$$
The argument counts sites even when paths merge or repeat.

## 2. The full list of live words

For a word $W$ of length $l$ with $h$ odd letters write
its affine map as $(3^h x+B_W)/2^l$. Call $W$ live if
every nonempty prefix has multiplier strictly above one.
List the live words admitted at $z\in\mathbb Z_3$ by
$$
                        2^l z\equiv B_W\pmod{3^h}.
$$
Include the empty word and keep each word separately,
even when several give the same endpoint class. Use order
of length and then lexicographic order.

At a positive integer $z$ this is exactly the list of
incoming live words. Peel off the last letter. An even
inverse doubles $z$. An odd inverse requires $z=2\bmod3$,
so $(2z-1)/3$ is a positive odd integer. In each case
substitution gives the remaining congruence, dividing out
one factor of three in the odd case. Conversely each
actual word gives the congruence by its affine formula.

Every nonempty live word starts at some $x<z$ since
$3^h>2^l$ and $B_W\ge0$. For each such $x$ the visits
to $z$ give only finitely many live words. Indeed a
second visit puts $z$ on a positive cycle. A lap there
has at least one odd departure, so the lap map
$v\mapsto\lambda v+b$ has $b>0$. Since $z=\lambda z+b$,
we have $\lambda<1$. Successive laps multiply the first arrival's
coefficient by powers of $\lambda$, eventually violating
liveness. This proves finiteness without excluding any
positive cycles. Different live visits from the same
source remain separate entries.

For a uniform positive endpoint through $X$, a word with
more than $t$ odd letters gives an arrival after at least
$t$ steps from an input through $X$. By Section 1 the
probability of even one such word is $O(X^{-1/64})$.
Under normalized Haar measure on $\mathbb Z_3$ the
expected number of such words is at most
$$
                   \frac{(483/500)^{t+1}}{1-483/500}
                          \ll X^{-1/42}
$$
by the word tail in
[[theory/spine_potential/paid_excursion/L9024_conditional_live_ancestry_mean/_index|L9024]].
In particular the Haar list is almost surely finite.

Truncate both lists at $t$ odd letters. Each remaining
nonempty word has $l<h\log_2 3$, and the entire truncated
list is determined by one residue modulo $3^t$. The counts
in these classes through $X$ differ from their mean by
at most one. Thus the truncated laws differ in total
variation by at most $3^t/\lfloor X\rfloor\ll X^{-1/5}$,
using $3^5<2^8$. Restoring the two tails costs at most
the probabilities that the lists change. The full laws
therefore differ in total variation by $O(X^{-1/64})$.
This bounds probabilities of arbitrary events on the lists.
It does not estimate the mean number of words discarded
at the positive integers.

## 3. Selecting a positive realization

Use the prefixes of length $4r$ of
[[theory/spine_potential/paid_excursion/L9025_complete_payment_avoidance/_index|L9025]].
Each prefix $W$ has $3r$ odd letters, $N=2r$ primitive
factors and
$$
             \max(R_W,O_W)\le K(27/16)^r
$$
for an absolute $K$, on every positive realization.
It prescribes one endpoint class modulo $3^{3r}$.
By Section 2 each positive member realizes the word.

Take $X=2^{384r}$ and $t=192r$. Among members of the
class through $X$ the fraction with any live word
having more than $t$ odd letters is at most
$$
             O(3^{3r}X^{-1/64})=o(1)
$$
since $384/64>3\log_2 3$. At any remaining endpoint
$z$, L9024 gives $H(z)\le F(t)=O((1+r)^3)$. Thus
$(8/5)^N=(64/25)^r$ exceeds every fixed multiple of
the larger of the two payments and $H(z)$ for
sufficiently large $r$. The distinct ancestors are
at most $H(z)$ since each has at least one listed word.
