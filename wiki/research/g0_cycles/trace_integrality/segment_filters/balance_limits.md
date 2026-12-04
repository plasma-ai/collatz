---
name: research/g0_cycles/trace_integrality/segment_filters/balance_limits
desc: "Balance inequalities give a strict-width lemma but neither ordinary target selection nor the proposed one-core reduction."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/trace_integrality/segment_filters/balance_limits

***

[[theory/g0_cycles/L2673_balance_shape_limits/_index|L2673 proves the strict-width lemma and the two geometric counterexamples]].
These facts bound the balance-based route; they do not refute an ordinary
integer cycle theorem with additional arithmetic input. The
[[theory/g0_cycles/L2666_centered_segment_admission/_index|centered substitution law]]
and [[theory/g0_cycles/L2667_uniform_core_descent/_index|uniform-core descent]]
retain their exact hypotheses throughout the comparisons below.

## Exact width and mechanical shape

For an actual positive unit-forcing rational cycle, with m_0=min x_i and
M=max x_i, put

```text
C_i=sum_(j<i) log2(1+1/(3x_j)),
S_i-i log2(3)=C_i-log2(x_i/x_0),
C_K=A-K log2(3)>0.
```

The identity follows by summing the exact rows. Since 0<=C_i<=C_K and
C_K<=K/(3m_0 ln2), the range of S_i-i A/K is at most

```text
B=log2(M/m_0)+K/(3m_0 ln2).
```

Indeed the range of C_i-i C_K/K is at most C_K, and the logarithmic state
term has range log2(M/m_0). This proves a prefix-width bound, using
positivity but no integer-source admission.

If the exact width of H_i=S_i-i A/K is strictly below one, put
theta=max_i H_i. Then theta-H_i is in [0,1), so

```text
S_i=floor(i A/K+theta).
```

Thus the word is mechanical at its actual slope. This corrected
width-below-one statement is proved. The strict threshold matters:
the retained denominator-2617 word has exact width one and differs at
two letters from every closest mechanical word in its (9,15) cell.

## Positive slack does not force closeness

The phrase "within one letter" needs a metric. With Hamming distance
between same-length exponent words, the claim already fails at B<1.1.
A precise counterexample is generated as follows:

```text
K=306, A=485;
S_i=floor(485 i/306) for 0<=i<=306;
increase S_i by one at i=29,82,123,147,188,229,253,294;
e_i=S_(i+1)-S_i.
```

Its positive rational unit-forcing cycle is primitive, has minimum above
three, and has Hamming distance at least 14 from every mechanical word
at (306,485), with all 306 intercepts tested. Its diagnostic B is about
1.04456. The strict bound B<11/10 is certified without floating logs:

```text
(M/m_0)^100 < 2^109,
100K < 2m_0,
ln 2 > 2/3.
```

The first inequality bounds the logarithmic term by 109/100 and the
last two bound the correction by 1/100. The source is not integral.
It refutes the inference from the stated geometric bound alone, not a
theorem with an additional ordinary-source arithmetic hypothesis.

There is a second missing interface even for an exactly mechanical word.
The centered substitution law L2666 replaces each segment by a segment of the **same length and
sum**. Continued-fraction compression changes segment length and its
affine multiplier. It is not such a substitution. At (2,3), the minus
cycle through 5 is exactly mechanical and |D|=1, yet the same-class
mechanical targets are just its rotations. The shorter nontrivial target
does not exist. The failure is neither a shared denominator prime nor an
automatic admission step: no qualifying target was constructed.

**Repaired link: open.** Exact width below one supplies mechanical shape.
An arithmetic construction from that shape to a nonfixed positive ordinary
lower-rank target, with every new modulus justified, is still missing.
Neither a Christoffel renaming nor same-class scalar equality supplies it.

## Large bounds, spread and one-cores

First, a large value of the upper bound B need not mean a large spread.
The primitive positive rational cycles with words (122)^n(12)^2, for
n=4,16,64, have minimum above three and M/m_0<4, while the displayed B
values are about 2.077, 6.502 and 21.777. The length/minimum correction
can make the bound large. No reverse inference follows from the upper
bound itself.

Second, even large actual spread does not force a long consecutive-one
core. Let

```text
e=(12)^n 2^t,
t=min{u>=0 : 2^(3n+2u)>3^(2n+u)}.
```

These are primitive positive rational cycles for the tested n=4,16,64,
with minimum above three, and have no adjacent ones. Every 12 block maps
x to (9x+5)/8, so after n such blocks

```text
x_(2n)=(9/8)^n(x_0+5)-5 > (9/8)^n x_0.
```

Hence the state spread is unbounded with n while the longest one-core
remains one. The growth is spread among repeated 12 blocks. Clearing the
common odd denominator yields genuine changed-forcing integer controls.
This refutes the proposed positivity/size-to-one-core inference. It does
not refute an ordinary-only theorem using unconsumed arithmetic.

**Repaired link: open.** A rising block can contain intervening higher
letters. A local rewrite inside an arbitrary remainder needs its own
full cyclic defect identity, ordinary admission and rank proof. L2667's
uniform-core hypothesis supplies none of these for arbitrary remainders.

## The intermediate range remains open

The interval 1<=B<<K is not covered by either corrected link. No operation
turning its constrained words into an admitted lower-rank target is given.
An entropy estimate would count possible words; it would not select the
actual ordinary source or prove the required congruences. A proposed absence of correlations remains heuristic, not a
no-selector theorem.

## Source and control projections

Mechanical projection here means every intercept word at the same K,A.
The table uses the minimum Hamming distance to that set. For minus forcing,
the displayed B uses the valid bound with correction K/((3m_0-1)ln2),
not the positive-forcing formula with an incorrect sign. For multiplier 5,
replace 3 by 5 throughout the logarithmic bound.

| Source | K,A | B diagnostic | Distance | Mechanical target result |
| --- | --- | ---: | ---: | --- |
| retained denominator-2617 rational source | 9,15 | 2.1321 | 2 | primitive period 3, maximum 37/5, nonintegral |
| retained K=30 integer source at its b | 30,50 | 8.1744 | 10 | primitive period 3, maximum 1361612986627003/5, nonintegral |
| 3x-1 through 5 | 2,3 | 0.6915 | 0 | only source rotations |
| 3x-1 through 17 | 7,11 | 2.6223 | 3 | period 7, maximum 6805/139, nonintegral |
| 5x+1 through 13 | 3,7 | 2.7412 | 3 | period 3, maximum 97/3, nonintegral |
| 5x+1 through 17 | 3,7 | 1.3897 | 2 | the same nonintegral mechanical cycle |

For the first two rows the mechanical word is a repeat of a (3,5) word.
That is a genuine smaller primitive rational target, but not an admitted
integer one. The remaining cells have coprime counts and no smaller
primitive mechanical word at the same slope. The whole-word scalar ratio
at center one has denominator gcd 5, 5, 1, 139, 3 and 3 with |D|,
respectively. The shorter Christoffel-compression operation is not defined
by The centered substitution law L2666; it cannot be assigned an automatic certificate.


The [[research/g0_cycles/trace_integrality/segment_filters/evidence/_index|evidence contract]]
reconstructs the exact inputs and rational inequalities; decimal logarithms
are diagnostics only. The [[research/g0_cycles/trace_integrality/segment_filters/signed_profiles|signed-profile construction]]
supplies a successful source-conditioned repair in one cell while leaving
the ordinary existence quantifier open.
