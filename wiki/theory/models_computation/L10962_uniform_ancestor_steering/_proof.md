---
name: theory/models_computation/L10962_uniform_ancestor_steering/_proof
title: "Length-cap telescoping and ordinary steering"
desc: "Uniform shrinkages, literal inverse paths, popcount construction, and the precise failure of rigid-gate edits."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T07:42:20Z
---

# Length-cap telescoping and ordinary steering

***

**Standing.** Author-recorded, tier 0. No independent adversarial
examination or formal verification is claimed. Finite checks have exactly
the scope described on the evidence page; the asymptotic conclusions rest
on the written argument and its explicit premises.

Let U={n>1:n odd and 3 does not divide n}, and let G(L) be the
maximum of the stated reader on U with binary length at most L. Rejected
words have value zero. All asymptotics refer to integer length caps L.

## Arithmetic boundaries and repaired inverse choices


### 3.1 The end-gadget premise is false

Consider f(y)=len(y)^k on words 1^ell with ell odd, and zero elsewhere.
The ordinary odd-unit gate accepts these words. This is a finite natural
reader. In the nonzero gate context, the only accepted word of any given
length is 1^ell. A same-length gadget containing zero kills its top-degree
value. Pigeonholing all gadgets does not put a collision in this particular
accepting class. A finite gate can indeed demand a rigid word of unbounded
length: the regular language 1* is enough.

This disproves the proposed unconditional proof, not every steering
input. It is also not a payer counterexample: for example its positive value
at 31 is not paid by the ordinary unit ancestor 41, whose binary word has zeros.

### 3.2 Length steering repairs this rigid example

For e>=1 put c=2 when e is odd and c=1 when e is even, and

    ell = 2*c*3^e-1,  y=2^ell-1,
    m=(4y-1)/3,
    n=2^e*(m+1)/3^e-1.

Then y is an exact U-shell maximizer. The elementary 3-adic identity

    (4^(c*3^e)-1)/3^(e+1) = c mod 3

shows m+1 is divisible by 2*3^e and n=1 mod 3. Hence one ordinary path from
n has e valuation-one edges to m, followed by the valuation-two edge to y.
For large e its source is shorter. Replacing c by suitable positive integers
in the same residue class gives infinitely many such lengths for each e.
Thus the missing gadget is not a reason to abandon steering: varying a long
period can do the job without an end gadget.

### 3.3 Two corrections to the claimed elementary links

The record inequality is valid only when its source is in U. The *minimal*
ancestor D(y) need not be in U: y=5 gives D(y)=3. Consequently the claimed
D-closure of the U-shell maxima does not follow as written. The minimal
alive ancestor repairs this: choose a in {1,3} for y=2 mod 3 or {2,4} for
y=1 mod 3, avoiding divisibility by 3. Of each pair at most one ancestor is
0 mod 3. This gives length at most len(y)+3, which suffices for a leading
comparison only after appropriate shell regularity is established.

The assertion that all-one inverse chains grow for 5x+1 is false. Its a=1
inverse is (2y-1)/5, and n+1/3=(2/5)(y+1/3). The same-kind chains shrink
even faster. This poses no conflict for a nonexistence argument, but it
cannot serve as the claimed map-specific distinction. Every rank assertion
still has to face the complete native cycles replayed on the evidence page.

### 3.4 What survives of the forced-prefix and ACS lemmas

The arithmetic forced-prefix lemma is repairable without any reader premise.
For a fixed odd unit class r modulo 2*3^A, A>=1, choose the first A-1 inverse
valuations in {1,2,3,4} so that every intermediate is a unit. The specified
class supplies the necessary remaining trits for these choices. Choose the
last valuation in {1,2} for integrality. Its output need not be a unit for
every member of the original class. As y runs over r+2*3^A*t, that final
output is m_0+2^(K+1)*t, which covers every odd class modulo 2*3^(e+1).
Select the class m=-1 modulo 2*3^(e+1). Now the final preparatory output is
a unit, its e all-one ancestors exist, and their top is 2 modulo 3. For
large positive y all vertices exceed one. This proves availability of a
suitable subclass, not that a near-maximizer occupies it.


## Uniform steering


Here is an exact replacement for the strong maximum asymptotic.

**Uniform-steering lemma.** Let k>=1, G nondecreasing, and
limsup G(L)/L^k>0. Suppose a putative payer has a constant B such that, for
arbitrarily large integer shrinkages s, for *every* L>=L_s it has a target
y in U with len(y)<=L and f(y)>=G(L)-B L^(k-1), and a literal nonempty
ancestor path from n in U to y with len(n)<=L-s. Then it cannot be a payer.

Indeed payment gives

    G(L)-G(L-s) <= B L^(k-1).

Fix s and sum this on any arithmetic progression of lengths with step s.
For k>=1, elementary power sums give

    limsup_(L->infinity) G(L)/L^k <= B/(k*s).

There are only s progressions, so the bound holds for the whole limsup.
Let s tend to infinity. This contradicts the positive limsup. No expansion
cL^k+O(L^(k-1)), finite optimizer, or differential shell estimate was used.

This is an actual repair of the failed step: it trades next-order regularity
for uniformity of the steering lengths. It is not supplied by an arbitrary
infinite subsequence. Sparse lengths cannot be silently substituted.

**Boundary of the bounded-prefix mechanism.** The all-one reader above
refutes unconditional uniform steering by a fixed bounded preparatory
prefix followed by an arbitrarily long all-one inverse run. For fixed B, its near-maximal targets
have lengths ell in a bounded-width interval [L-C,L], with C independent of
e. Fix a bound A on the number of preparatory ancestors with valuations <=4.
There are finitely many such prefixes. A prefix of length a has form

    m=(2^K y-b)/3^a,  a<=A, K<=4a.

To follow it by e all-one ancestors requires m+1=0 mod 3^e. Substituting
y=2^ell-1 gives

    2^(K+ell) = 2^K+b-3^a  mod 3^(a+e).                  (5)

If the right side is not a 3-adic unit, there is no solution. Otherwise
ell belongs to one residue class modulo 2*3^(a+e-1), because 2 has precisely
that order and generates the units modulo 3^(a+e). For a=0 the right side
is zero, again giving no solution. The union over the finitely many prefixes
and the C+1 possible length offsets has density O_(A,C)(3^(-e)) among L.
For large e this leaves infinitely many large shells uncovered. Therefore
this bounded-prefix version of uniform steering is false for general finite
natural series. The calculation does not refute the lemma's unrestricted
ancestor-path hypothesis: other, adaptively chosen paths are outside it.

The surviving exact question is: does *literal payment* force uniform
near-maximal steering, perhaps after a bounded ordinary residue partition?
Neither the nonpayer cubic construction nor the rigid gate refutes it.
Degree transfer alone does not prove it: it does not transfer maximal mass.

## 5. First test of the repaired mechanism: a uniform construction

For the reader f_k(n)=binomial(popcount(n),k), k fixed and positive, uniform
steering holds by a bounded number of digit changes. This is an analytic
first test, with exact literal replays; it is not inferred from a scan.

Fix e and let h=2*3^e, the order of 2 modulo 3^(e+1). For every
L>=2h+3 choose

    p=L-1-h, q=L-1-2h,
    y=2^L-1-2^p-2^q.

Then 1<=q<p<L-1, so y is positive, odd, has length L and popcount L-2.
Both removed powers equal 2^(L-1) modulo 3^(e+1). Thus y+1 is divisible
by 2*3^(e+1), and

    n=2^e*(y+1)/3^e-1

is a positive odd unit, n=2 mod 3. It has e literal valuation-one edges to y,
with all intermediate vertices positive units. Its binary length is at most
L-(log_2(3)-1)e+1.

The shell maximum is at most binomial(L,k), whereas f_k(y)=binomial(L-2,k).
Their difference is at most B_k L^(k-1), with B_k independent of e. For k=2
the exact upper deficit is 2L-3. The maximum also has positive leading
growth, using the longest odd-length all-one word of length at most L.
The uniform-steering lemma therefore excludes these readers without maximum regularity.
It also covers fixed nonnegative polynomial combinations of these counts.

The difficult extension is to interacting regular mark contexts and terminal
gates. A bounded digit edit can erase Theta(L^k) there. Payment would have
to force a replacement or a sufficiently rich near-maximal family; the
present construction does not prove that it does.


## The version with an explicit regularity premise

An alternative conditional argument assumes |G(L)-cL^k|<=K L^(k-1),
c>0, together with B-close targets and shortening s_e tending to infinity
on infinitely many length caps for each fixed e. Payment gives the upper
increment bound B L^(k-1), while regularity gives
(c*k*s_e-2K-o(1))*L^(k-1). Choose e first, then those length caps tending
to infinity. This contradicts payment. This variant requires both premises;
the regularity premise is false unconditionally by
[[theory/models_computation/L10961_fractional_maximum_deficit/_index|the cubic maximum counterexamples]].
