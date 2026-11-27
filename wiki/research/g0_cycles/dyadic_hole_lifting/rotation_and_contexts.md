---
name: research/g0_cycles/dyadic_hole_lifting/rotation_and_contexts
desc: "Coprime rotation hypotheses, a noncoprime counterexample, height parametrization, and a uniform distinct top-chain bound with explicit context counts."
tags: []
sources: []
created: 2026-10-26T21:35:00Z
updated: 2026-10-26T22:19:00Z
---

# research/g0_cycles/dyadic_hole_lifting/rotation_and_contexts

***

The [[research/g0_cycles/dyadic_hole_lifting/context_complexity|context-spacing consumer]]
needs actual restrictions on one ordinary closed cycle. The facts below
qualify several proposed suppliers. They are author-recorded elementary
arguments; none supplies the missing global complexity estimate.

## Coprimality and slots

For a positive q*x+c rational cycle write Lambda=E-K*log_2(q) and
epsilon_i=log_2(1+c/(q*x_i)). The epsilon_i have the same sign and
sum to Lambda. If gcd(K,E)=1 and |Lambda|<=1/K, the mantissa phase
order is the rational rotation with step E modulo K. Indeed the
displacement difference of two proper partial sums relative to the
E/K phase points has absolute value strictly less than |Lambda|.
Each neighboring phase separation is initially 1/K, hence remains
positive. This argument uses no integrality.

For q=3,c=1 another sufficient condition is a coprime Bezout choice
Eh-Ku=1, 1<=h<K, with 3^h>2^u. Extend exponent prefixes by
s_(i+K)=s_i+E and put C_i=floor(Ei/K), z_i=2^(s_i-C_i)*x_i.
The h-step affine row gives

\[
 z_i>2^{-\eta_i}z_{i-h},\qquad
 \eta_i=C_i-C_{i-h}-u\in\{0,1\}.
\]

Reading cyclic indices with the prefix extension, eta is one exactly
where the residues Ei modulo K wrap and zero elsewhere. Thus z_i
increase strictly in that residue order, with last below twice first.
Their mantissas have the same circular order, and the rank shift is
E modulo K. This conclusion must retain coprimality.

The primitive word (2,1,2,1,1,3), K=6,E=10, has states
(1391,1117,1823,1441,2309,3611)/295. It satisfies
10*2-6*3=2 and 3^2>2^3, but its annular rank increments are
{3,4,5}, not the constant four. Noncoprime near inequalities control
phase clusters and do not yield a transitive rank rotation. The full
return graph and the canonical circuit selector, refuted on other
grounds, retain these cases.

With one phase anchored, the drift formula places each other phase
in an interval of logarithmic width |Lambda|. Its unwrapped width
in [b,2b) is at most 2b*(2^|Lambda|-1). A bound O(b/K) requires
|Lambda|<=1/K; the weaker near inequality Lambda<1/h does not
automatically supply it. For normalized endpoint height t, the
incoming integer congruence modulus is 2^(t+1)*3^m, not universally
2*3^m. Width below that modulus gives joining if the common phase,
heights and image guards are retained. It supplies no empty slot.

## Height inequalities and distinct top chains

Fix a normalization word d_i in {1,2} with total E. The constraints
a_i=d_i+t_(i+1)-t_i>=1 and min(t)=0 parametrize exactly all positive
compositions a of E into K parts. Given a, integrate a-d and subtract
the minimum; conversely the equation recovers a. Downward steps are
at most one, and max(t)<=E-K because the total positive height
variation is at most sum(a_i-1). These inequalities alone therefore
do not restrict the exponent language beyond positivity and total.
Real annulus guards are extra conditions, not ordinary integrality.

There is a valid uniform top-chain bound. Let J>=2, b=2^J, and
consider L distinct ordinary odd states in [b,2b) whose consecutive
steps remain there. The real normalized map is (3x+1)/2 below
the cut (4b-1)/3 and (3x+1)/4 above it. Its two images are disjoint,
so it is injective. A length-m coding changes only at preimages of
the cut and seam. Each has at most one preimage at each depth;
there are at most 2m+1 interval cells. An admissible odd source
cannot hit a cut or seam during those steps.

Two ordinary odd sources with the same m-letter word are congruent
modulo 2^(A+1), A>=m. Set m=J-1. This spacing is at least b,
so each cell word has at most one ordinary source in the binade.
If L>m, there are L-m distinct starts with m future steps. Thus
L-m<=2m+1, giving L<=3J-2. If L<=m the same bound is immediate.
Distinctness is essential; the statement is not a bound on repeated
visits around a control cycle. The proof also explains why merely
pinning one integer by its 2-adic residue is insufficient without
the real coding count.

This bound and one drop followed by an all-ones ascent give a small
alphabet for that restricted family. They do not bound the number
of overlapping length-proportional-to-log-K contexts on every
ordinary closed cycle.

## Growing-depth first tests and their limit

Let L=min{l:3^l>2^14*K^23}, the depth in the qualified restricted
context consumer. The exact cyclic context counts are:

| Word | K | L | Distinct length-L contexts |
| --- | ---: | ---: | ---: |
| Mechanical P/R, n=105,c=43 | 253 | 125 | 128 |
| Mechanical P/R, n=32927,c=13481 | 79335 | 246 | 249 |
| (1,12,1^17,1,14,1^20) | 41 | 87 | 41 |
| seed_2 | 306 | 129 | 306 |

The mechanical words use R=(1,3,1) when
floor((i+1)c/n)-floor(ic/n)=1 and P=(1,2) otherwise. The exact
seed_2 input is held in the research evidence assets. The checker
recomputes every context, including cyclic wrap when L>K.

These counts distinguish finite low- and high-complexity examples.
They do not prove an entropy lower bound on ordinary cycles, nor
that only nearly periodic words could satisfy the needed estimate.
An upper bound permitting (log K)^O(log K) contexts is not a lower
bound. Arbitrary random P/Q/R strings need not obey all source
guards. The qualified size input also remains restricted to the
all-ones old suffix; it is not a bound for the complete return alphabet.

The exact evidence for this page is the research entry point and
its `util/structural.py` helper. The noncoprime counterexample is
checked from its six displayed exponents. No external theorem or
finite count supplies the still-open ordinary-closure restriction.
