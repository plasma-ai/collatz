---
name: theory/models_computation/L12011_shadow_surplus_bound/_proof
title: "A fixed-surplus shadow obstruction \u2014 argument"
desc: "A positive rational shadow reduces bounded incoming odd surplus to finitely many terminating seeds and bounded terminal loops."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# A fixed-surplus shadow obstruction — argument

***

Let T be the shortcut 3x+1 map, halted at 1. Write v3 for the 3-adic valuation.

**Standing: author-recorded, tier 0.** The rational auxiliary state
below is computed from an already literal positive-integer path. It is not
an invented ordinary orbit or an independent realizer for the construction.

Suppose a literal word W maps 1<a<n to n>1, with D=v3(n-1)>=1. Let p be
its odd-letter count and k its length. L12008 gives p>D. Indeed if p<=D,
the same shadow b defined below would be a nonpositive integer with the
same literal parity word and W(b)=1, contradicting nonpositive invariance.
Set

    e=p-D>=1, lambda=2^k/3^p, b=a-lambda(n-1).

Then W(b)=1 in the unhalted extension to rationals with odd denominator.
The denominator of b is exactly 3^e. Also b<1: if lambda<1, the positive
affine carry gives b<=lambda<1; if lambda>=1, a<=n-1 gives
b<=(1-lambda)(n-1)<=0.

The difference a-b has 2-adic valuation k; after i common steps it has
valuation k-i. Thus all k parities of b agree with the actual source a.
Each odd step removes exactly one denominator factor 3, and even steps
remove none. At the e-th odd step the shadow first becomes an integer c.
This c is positive, since its remaining ordinary unhalted integer path ends
at 1, whereas nonpositive integers stay nonpositive under this map.

With A_e=(3/2)^e, starting below 1 and taking e odd steps with any number of
halvings gives

    1 <= c < 2 A_e - 1.                                    (2.1)

Indeed the upper bound after j odd steps is 2(3/2)^j-1; an even step
preserves this positive upper bound even when the current rational is
negative. Let o(c) count odd steps up to the first hit of 1. The remaining
word is that terminating word followed by ell copies of the unhalted 1,2
loop, whose parity word is 10. Therefore

    D=o(c)+ell.                                             (2.2)

Write the prefix to c as c=m_0 b+C_0 and the suffix to 1 with multiplier
m_1. Then m_0<=A_e, 0<=C_0<=A_e-1, m_1<=1/c, and the whole multiplier
m=m_0m_1=1/lambda satisfies m b>=-(A_e-1). Consequently
a>=lambda(n-A_e). If n>=2A_e, a<n forces lambda<2 and m>1/2. The first-hit
multiplier from c to 1 is at most 1/c, so m<=A_e(3/4)^ell. Hence

    (4/3)^ell < 2 A_e.                                     (2.3)

For fixed E>=1 define P_E as the largest o(c) among terminating integers
c<2(3/2)^E-1, and L_E as the largest integer ell>=0 with
(4/3)^ell<2(3/2)^E. P_E exists without assuming all integers in this finite
interval terminate; the defining subset includes 1. A smaller literal head
with p-D<=E and n>=2(3/2)^E must satisfy

    D <= P_E+L_E.                                          (2.4)

A fixed surplus of incoming odd letters therefore cannot repair arbitrarily
deep ternary divisibility, even with unrestricted length and even-letter
placement. This does NOT exclude a growing surplus or a later forward
endpoint. Direct replay of the small-seed intervals gives these first tests:

| E | largest c allowed by (2.1) | P_E | L_E | P_E+L_E |
|---|---:|---:|---:|---:|
|1|1|0|3|3|
|2|3|2|5|7|
|3|5|2|6|8|
|4|9|6|8|14|
|5|14|6|9|15|
|6|21|6|10|16|
|7|33|41|12|53|
|8|50|41|13|54|
|9|75|42|15|57|
|10|114|43|16|59|

### Exact one-extra-letter classification

For e=1, (2.1) forces c=1. Before the first odd step there are h halvings;
reaching 1 requires b=2^h/3. Since b<1, h=0 or 1. The entire word is

    0^h 1 (10)^D, h in {0,1}.

For D>=2, lambda>=32/27 and n>=10, giving
a>=32(n-1)/27+1/3>n, impossible. For D=1, h=1 also fails. The sole
possibility is W=110, n=4 mod 9, a=(8n-5)/9. This progression is literal
and sufficient for a smaller positive head, not necessarily a unit.
Thus **no n=1 mod 9 has a smaller head with p<=v3(n-1)+1 at any length**.
The classification concerns all literal words, not only a fixed template.

The proof was tested on 2,673 independently obtained literal ancestor pairs
from trajectories starting at 2,...,4096. The tests check the exact shadow
denominator, parity coupling, positive seed, loop decomposition and
one-extra-letter classification. They are not a universal termination test.

The related [[research/models_computation/relational_induction/crossing_grammar|bounded-extra-word anchor method]] supplies methodological context, not an additional premise. Growing surplus and later endpoints remain outside the obstruction.
