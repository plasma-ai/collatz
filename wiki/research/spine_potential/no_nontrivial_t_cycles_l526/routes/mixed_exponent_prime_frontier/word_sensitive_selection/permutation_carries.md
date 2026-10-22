---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/permutation_carries
title: Complete permutation carries and combinations of differences
desc: |
  Actual adjacent swaps retain their full affine weights. A positive
  word defeats every single rotation-difference size certificate even
  after complete removal of factors 2 and 3. Combining two normalized
  differences repairs that example, with exact original-gcd and local
  valuation formulas; uniform extraction remains unresolved.
tags: []
sources: []
created: 2026-10-21T00:02:31Z
updated: 2026-10-21T00:02:31Z
---

# Complete permutation carries and combinations of differences

**Standing.** Author-recorded work by Plasma AI. The identities below
are elementary. The exhaustive pair calculation is a finite
counterexample to a proposed size bound on positive rational words.
The two-difference construction supplies sufficient certificates,
including on that counterexample. It supplies no new exclusion on
the unrestricted integral complement in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|whole-conductor
sketch]]. L526 remains open. No source theorem or proof promotion
is used here.

## What a complete permutation comparison retains

For a positive exponent word \(V\), put
\(K_V=|V|\), \(A_V=\sum V\), \(D_V=2^{A_V}-3^{K_V}\),
and use the original numerator \(\rho(V)\). For two blocks define

\[
 C(U,V)=D_U\rho(V)-D_V\rho(U).
\]

An adjacent interchange inside a literal word satisfies

\[
 \rho(RUVS)-\rho(RVUS)
       =2^{A_R}3^{K_S}C(U,V).                         \tag{1}
\]

This follows by expanding the concatenation formula. The combined
cell of \(UV\) equals that of \(VU\), so the terms from the
prefix and suffix cancel. Every sequence of adjacent interchanges
therefore gives the exact telescoping identity

\[
 \rho(w_i)-\rho(w_j)
       =\sum_h 2^{a_h}3^{k_h}C(U_h,V_h),               \tag{2}
\]

provided the endpoints are **actual rotations of the same word**.
Here \(a_h\) and \(k_h\) are the actual prefix sum and suffix
length at that interchange. An arbitrary rearrangement, such as a
synthetic balanced ordering, need not have a numerator divisible by
the original gcd. It cannot replace an endpoint in (2).

The sum is determined by the two endpoints. Choosing another
interchange sequence changes its expression, not its value. Complete
removal of the factors 2 and 3 from this value gives the strongest
size certificate obtainable by such removal from that pair. An
estimate of the sum of absolute term sizes can be weaker, but cannot
make the actual normalized value smaller.

For the unbalanced word \((2,2,2,1,2,1,2,1)\), compare rotations
at positions 1 and 6, with positions numbered from zero. The complete
single-letter interchange sum is

\[
 2\,2^2 3^5-2\,2^7 3^2-2\,2^{10}=-2408.
\]

Dividing by \(2^3\) gives \(-301=-7\cdot43\), retaining the
original factor 7. At the same cell \((8,13)\), the balanced word
\((1,2,1,2,2,1,2,2)\), compared at positions 0 and 5, gives
\(-2\,2^3 3^4=-1296\), whose prime-to-six part is 1.
Thus the actual weights distinguish the words. Replacing them by
the common commutator \(-2\) loses information.

The retained \((66,105)\) switching word and both \((17,27)\)
return-collapse controls also satisfy (2). Their prime-to-six
differences are respectively
\(1416335234496979288915400089\), 1753 and 215, with original
gcds 7, 1 and 5. These controls verify the formula beyond balanced
order and useful first contracting returns. They do not establish
a uniform size estimate for (2).

## A single completely normalized difference need not be small

Let \(w\) be primitive of length \(K\ge2\), let \(\rho_i\) be its rotated numerators,
and put \(\Delta=2^A-3^K\), \(D=|\Delta|>1\) and
\(g=\gcd(D,\rho_0)\). Distinct rotations have distinct numerators
by the deterministic itinerary argument on the
[repeated-factor page](repeated_factor_selector.md). Define

\[
 n_{ij}=
 \frac{|\rho_i-\rho_j|}
 {2^{v_2(\rho_i-\rho_j)}3^{v_3(\rho_i-\rho_j)}}
 \quad(0\le i<j<K).                                  \tag{3}
\]

Every \(n_{ij}\) is a positive integer divisible by the **whole**
\(g\). This uses \(\gcd(g,6)=1\). Formula (3) allows more
cancellation than merely stripping the powers forced by a common
literal factor.

The proposed assertion

\[
       \min_{i<j} n_{ij}<D
       \quad\text{for every primitive positive-conductor word}
                                                               \tag{4}
\]

is false. An exact counterexample is

\[
 w=(1,2,2,1,1,4,2,1,2,3,1,1,2,1,1,1,1),
\]

with

\[
 (K,A)=(17,27),\quad D=5077565=5\cdot71\cdot14303,
 \quad \rho_0=2102850559,\quad g=1.
\]

It is nonconstant of prime length and hence primitive. The exact
[evidence](evidence/_index.md) checks all \(\binom{17}{2}=136\)
pairs. They give 81 distinct values and

\[
                  \min n_{ij}=6505951>D.              \tag{5}
\]

For instance \(\rho_1-\rho_0=1053964062
=2\,3^4\cdot6505951\). Several pairs give the same normalized
value; their difference is zero and is not a certificate.

This counterexample defeats the **single-pair size bound**, including
any reexpression by adjacent swaps followed by smooth cancellation.
It does not defeat local prime selection from a value exceeding
\(D\), or an integrality-dependent theorem. In fact 5 already fails
to divide the minimum in (5). The word is rational, not a member of
the surviving integral domain.

## A different selector combines normalized differences

The exact local transfer survives combining pairs with different
normalizations. Write \(E_i=\sum_{h<i}e_h\) and, in the original
quotient \(\mathbb Z/D\mathbb Z\), set

\[
 u_i=3^i2^{-E_i},\qquad
 \mu_{ij}=\operatorname{sgn}(\rho_i-\rho_j)
 (u_i-u_j)2^{-a_{ij}}3^{-b_{ij}},                       \tag{6}
\]

where \(a_{ij},b_{ij}\) are the two valuations in (3).
All inverses exist because \(D\) is prime to 6. The original
rotation identity gives \(\rho_i\equiv u_i\rho_0\pmod D\),
and therefore \(n_{ij}\equiv\mu_{ij}\rho_0\pmod D\).

Choose integer coefficients \(c_{ij}\) and form
\(R=\sum c_{ij}n_{ij}\). Require \(R\ne0\). Remove its
smooth part as well:

\[
 N=\frac{|R|}{2^a3^b},\qquad
 \mu=\operatorname{sgn}(R)2^{-a}3^{-b}
                   \sum c_{ij}\mu_{ij}\pmod D,
 \quad a=v_2(R),\quad b=v_3(R).
\]

For any integer representative of \(\mu\), the exact conclusions are

\[
 \boxed{N\equiv\mu\rho_0\pmod D,\qquad
 g\mid N,\qquad
 \gcd(D,N)=g\gcd(D/g,\mu).}                           \tag{7}
\]

The gcd identity follows by writing \(\rho_0=gz\), with
\(\gcd(z,D/g)=1\). Thus \(g\le\gcd(D,N)\le N\), with every
component retained. If \(\mu\) is a unit modulo \(D\), the first
inequality is equality. A nonunit cannot be canceled.

For a prime \(p\mid D\), put \(e=v_p(D)\), \(t=v_p(N)\),
and \(f=v_p(\mu)\). If \(t<e\), the congruence in (7) yields

\[
             v_p(\rho_0)=t-f,\qquad p^{t-f+1}\mid D,
             \quad p^{t-f+1}\nmid\rho_0.               \tag{8}
\]

It also forces \(0\le f\le t\), so the valuation of the chosen
representative is unambiguous below \(e\). There is no such
conclusion when \(t\ge e\). A nonzero \(N<D\) guarantees at
least one prime satisfying the strict hypothesis; (7) bounds all
the other prime-power components without factoring them.

On the counterexample to (4), two different pairs give

\[
 n_{0,3}=81230225,\qquad n_{8,11}=81196453,
 \qquad R=n_{0,3}-n_{8,11}=33772.
\]

Consequently

\[
                N=8443<D,\qquad \mu=18732\pmod D.
\]

This is a strict whole-gcd certificate unavailable from any single
pair of that word. It selects 5, with conductor valuation one and
numerator valuation zero. On the same-cell word
\((1,1,1,1,4)^2(1,1,1,1,1,4,2)\), the retained combination
instead gives \(R=30960\), \(N=215\), \(\mu=2000361\pmod D\).
It retains the original \(g=5\) and selects 71. The orders of
\((2,3,z_1,z_2)\), where each \(z_h\) is the actual forward gap
ratio \(3^{j-i}/2^{E_j-E_i}\) of a selected pair, are respectively
\((4,4,4,1)\) modulo 5 and \((35,35,35,35)\) modulo 71.
The exact pair positions and signs are retained with the evidence.

The original \((6,10)\) control gives \(N=5\), \(\mu=276\)
modulo 295, and selects 59 while retaining 5. The attained twin
\((1,1,1,2,1,1,4)\) gives \(N=139=D=g\), so the strict test
fails at its boundary. The nonunit lifting control
\((1,2,2)^5(2,1,2)^{20}\), using pair \((0,3)\), gives

\[
 (v_5(D),v_5(N),v_5(\mu),v_5(\rho_0))=(3,2,1,1).
\]

It selects 25. The orders of \((2,3,z_1)\) are \((20,20,5)\)
modulo 25 and \((100,100,25)\) modulo 125. The nonunit \(\mu\)
has no multiplicative order there. Here \(g=3841105\), while
\(\gcd(D,N)=19205525=5g\), displaying the exact loss in (7).

## Why unrestricted subtraction does not supply the missing estimate

Let \(H=\gcd_{i<j}n_{ij}\), and assume the exponents are not
all equal. Put
\[
 d=\gcd_{i,j}|e_i-e_j|>0,\qquad
 \operatorname{sf}_6(v)=v/(2^{v_2(v)}3^{v_3(v)})
 \quad(v>0).
\]
Then
\[
           \boxed{g\mid H,\qquad H/g\mid
                         \operatorname{sf}_6(2^d-1).}   \tag{9}
\]
In particular, \(H=g\) when \(d=1\) or \(d=2\).

For the proof, write \(L=\gcd_{i<j}|\rho_i-\rho_j|\).
The gcd of all rotated numerators is exactly \(g\): it divides
\(\Delta=2^{e_i}\rho_{i+1}-3\rho_i\), and the converse
divisibility follows from rotation. Hence
\(\gcd(L,\rho_0)=g\). Modulo \(L\), all rotated numerators
equal \(\rho_0\), so
\[
 \Delta\equiv(2^{e_i}-3)\rho_0\pmod L,
 \qquad L\mid(2^{e_i}-2^{e_j})\rho_0.
\]
Write \(L=gh\) and \(\rho_0=gz\). Since \(\gcd(h,z)=1\),
\(h\) divides every difference \(2^{e_i}-2^{e_j}\). Their
gcd is \(2^{\min e_i}(2^d-1)\), by the Euclidean identity
for differences of powers of 2. Taking prime-to-six parts gives
(9), because \(H=\operatorname{sf}_6(L)\) and \(g\) is
prime to 6.

The extra factor is real. For \(w=(1,1,1,4)\), the rotated
numerators are \((65,121,205,331)\), with \(D=47\), \(g=1\),
\(d=3\) and \(H=7\). This word is primitive and lies in the
strict positive corridor. Thus even the entire normalized-difference
gcd is not always the original gcd without its stated qualification.

Repeatedly replacing the larger of two distinct positive prime-to-six
integers by the prime-to-six part of their difference preserves
the collective gcd and strictly decreases their sum. Together
with deletion of duplicates this is a subtractive Euclidean
algorithm that reaches \(H\). For \(d=1\) or 2, therefore,
the assertion that this unrestricted procedure reaches a positive
integer smaller than \(D\) is exactly \(g<D\). Termination
of subtraction is not a proof of that strict bound. An additional
quantitative estimate or a constrained extraction theorem is needed;
unrestricted closure merely computes the gcd whose size is at issue.

## Consequence for the extraction argument

The first attempted compression kept all affine permutation carries,
then tried to select a small single normalized rotation difference.
The carry expansion is valid, but the size assertion fails even at
\((17,27)\). The obstruction is numerical, not a missing constant
in a two-logarithm valuation theorem: every fully normalized pair
exceeds the actual conductor. Changing the interchange order cannot
alter that fact.

Combining two differently normalized pairs is a real enlargement of
the available certificates, as (5)--(8) show. It is not yet a uniform
extractor. Computing all the values in (3) still uses the full word.
An estimate of their number alone is insufficient: one must control
the span of **distinct** values, or their actual spacing. In an
interval of width \(W\) containing \(M\ge2\) distinct values,
some nonzero difference is at most \(W/(M-1)\); this gives the
desired strict comparison only when \(W<(M-1)D\). No such
inequality has been derived on the original integral complement.
Equal values give zero, so a count of pair occurrences cannot
substitute for \(M\).

Allowing indefinitely many subtractions does not resolve this
counting gap: (9) identifies the result with the original hard gcd
in the common \(d=1,2\) cases. The proposed unrestricted descent
therefore fails as an independent proof of the needed bound. This
is a reason to require a quantitative estimate on the actual branch
transitions, rather than infer a strict bound from algebraic closure.

The resulting choice is precise. A universal one-pair size argument
on rational words is unavailable. Multi-pair cancellation survives
these tests but lacks an extraction theorem. Neither a finite
search for successful combinations nor the exact multiplier formula
advances that missing all-word estimate. In particular, this account
does not remove a new subset from the qualified integral complement.

A further attack can use the transition of this normalized carry
set under the **actual** branches. Equal-exponent pairs preserve
their prime-to-six difference under a step; unequal-exponent pairs
instead satisfy
\(2^{e_i}\rho_{i+1}-2^{e_j}\rho_{j+1}=3(\rho_i-\rho_j)\).
The latter relation retains two different multipliers and does not
close on ordinary differences alone. A useful inequality would have
to exploit their complete cyclic matching and the positive conductor
to force a nonzero small combination, with (8) as its consumer.
This is an unproved research question, not a replacement proof of
L526. The existing failed signed carry-mass decrease supplies no
such inequality.
