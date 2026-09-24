|     |     | INITIAL  |          | POWERS |         | OF STURMIAN |     |      | SEQUENCES  |
| --- | --- | -------- | -------- | ------ | ------- | ----------- | --- | ---- | ---------- |
|     |     | VALE´RIE | BERTHE´, |        | CHARLES | HOLTON,     | AND | LUCA | Q. ZAMBONI |
Abstract. WeinvestigatepowersofprefixesinSturmiansequences. Weobtainanexplicit
formula for ice(ω), the initial critical exponent of a Sturmian sequence ω, defined as the
supremum of all real numbers p>0 for which there exist arbitrary long prefixes of ω of the
form up, in terms of its S-adic representation. This formula is based on Ostrowski’s numer-
ation system. We characterize those irrational slopes α of which there exists a Sturmian
sequence ω beginning in only finitely many words of the form u2+ε for every fixed ε > 0,
that is for which ice(ω) = 2. In the process we recover the known results for the index (or
|     | critical | exponent) | of a | Sturmian | sequence. |               |     |     |     |
| --- | -------- | --------- | ---- | -------- | --------- | ------------- | --- | --- | --- |
|     |          |           |      |          | 1.        | Introduction. |     |     |     |
There are a number of recent papers on powers of words occurring in Sturmian sequences
(see for instance [1, 2, 3, 8, 9, 19, 18, 29, 34, 40, 43]). Quantities of interest include the
supremum of powers of factors of a sequence (the index or critical exponent of the sequence),
and the limit superior of powers of longer and longer factors of the sequence. It is well-known
that these numbers are finite if and only if the partial quotients of the continued fraction
expansion of the slope of the Sturmian sequence are bounded (see [33]). An explicit formula
for the index of a Sturmian sequence was given by Vandeth (see Theorem 16 in [43]) in terms
| of the | partial | quotients | of  | its slope. |     |     |     |     |     |
| ------ | ------- | --------- | --- | ---------- | --- | --- | --- | --- | --- |
This paper deals with powers of factors occurring at the beginning of Sturmian sequences,
whichwecallinitialpowers. Theworkismotivatedinpartbyasimpleobservationaboutthe
Fibonacci Sturmian shift, the shift space of all Sturmian sequences of slope 2 . This space
√
1+ 5
is infinite, minimal and uniquely ergodic; one might expect prefix powers to be somewhat
√
uniform. Yet its characteristic sequence begins in no 3+ 5 ≈ 2.62 power at all, while every
2
sequence outside the shift orbit of the characteristic sequence begins in arbitrarily long words
repeated 3 or more times. This example leads us to define the initial critical exponent of
a sequence ω over a finite alphabet, denoted ice(ω), as the supremum of all real numbers
up
p > 0 for which there exist arbitrarily long prefixes u of ω such that is also a prefix of
ω. We obtain an explicit formula for the initial critical exponent of a Sturmian sequence, in
terms of a particular S-adic expansion. For characteristic Sturmian sequences, our formula
for ice has probably been known since [36], though Hedlund and Morse did not address this
question specifically. One can also obtain the formula for ice of a characteristic sequence
using Cassaigne’s formula for the recurrence quotient in [14]. See also [9, 45].
Every Sturmian sequence ω on the alphabet {0,1} admits a unique S-adic representation
| as an | infinite | composition |     | of the | form |           |      |      |        |
| ----- | -------- | ----------- | --- | ------ | ---- | --------- | ---- | ---- | ------ |
|       |          |             | Tc1 | ◦τa1   | ◦Tc2 | ◦τa2 ◦Tc3 | ◦τa3 | ◦Tc4 | ◦τa4   |
|       |          |             | ω = |        |      |           |      |      | ◦··· , |
|       |          |             |     | 0      |      | 1         | 0    |      | 1      |
1991 Mathematics Subject Classification. Primary 37B10; Secondary 37A25,11J70,68R15.
| The | second | author     | was partially | supported |     | by NSF       | grant DMS-0091946. |     |     |
| --- | ------ | ---------- | ------------- | --------- | --- | ------------ | ------------------ | --- | --- |
| The | third  | author was | partially     | supported |     | by NSF grant | INT-9726708.       |     |     |
1

| 2   |     |     | V. BERTHE´, | C. HOLTON, | AND | L.Q. | ZAMBONI |     |
| --- | --- | --- | ----------- | ---------- | --- | ---- | ------- | --- |
where T denotes the one-sided shift map, τ and τ are the morphisms on {0,1}∗ defined by
|     |     |     |     | 0          | 1     |       |     |     |
| --- | --- | --- | --- | ---------- | ----- | ----- | --- | --- |
|     |     |     |     | τ (0) = 0  | τ (0) | = 10, |     |     |
|     |     |     |     | 0          | 1     |       |     |     |
|     |     |     |     | τ (1) = 01 | τ (1) | = 1,  |     |     |
|     |     |     |     | 0          | 1     |       |     |     |
a ≥ c ≥ 0 for all k, a ≥ 1 for k ≥ 2, and if c = a then c = 0. The sequence (a )
| k   | k   | k   |     |     | k   | k   | k−1 | k k≥1 |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- |
turns out to be the sequence of partial quotients of the slope (defined as the density of the
symbol 1), while (c ) is the sequence of digits in the arithmetic Ostrowski expansion of
k k≥1
the intercept of the Sturmian sequence (see for instance [20, 21, 30, 31, 28, 37, 41, 42] and
the references in [10]). From this point of view, the characteristic (or standard) Sturmian
sequence of a particular slope is the one having c = 0 for all k. This expansion of ω is
k
just one of many possible expansions as an infinite composition of morphisms (see work of
Arnoux [39], Arnoux-Fisher [4], Arnoux-Ferenczi-Hubert [6]). In each case these expansions
| are intimately | linked | to the | Ostrowski | numeration |     | system. |     |     |
| -------------- | ------ | ------ | --------- | ---------- | --- | ------- | --- | --- |
In [3] it is shown that each Sturmian sequence begins in infinitely many squares (see
also [19]), and hence ice(ω) ≥ 2 for all Sturmian sequences ω. We show that the value 2
is attainable, and give the following characterization of those slopes for which there is a
| Sturmian | sequence | with | initial critical | exponent | equal | to  | 2 : |     |
| -------- | -------- | ---- | ---------------- | -------- | ----- | --- | --- | --- |
Theorem 1.1. Let α = [0;a ,a ,a ,...] be an irrational number and let X be the set of all
|     |     |     | 1 2 | 3   |     |     | α   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
Sturmian sequences of slope α. Then there is a Sturmian sequence ω ∈ X with ice(ω) = 2
α
if and only if for each pair of positive integers (s,t) with s > 1 there are only finitely many
| indices | k for which | (a ,a | ) = (s,t) | or (a ,a | ,a  | ) = | (1,1,t). |     |
| ------- | ----------- | ----- | --------- | -------- | --- | --- | -------- | --- |
|         |             | k     | k+1       | k        | k+1 | k+2 |          |     |
We also show how to explicitly construct a Sturmian sequence ω ∈ X with ice(ω) = 2 in
α
| case one | exists. |     |     |     |     |     |     |     |
| -------- | ------- | --- | --- | --- | --- | --- | --- | --- |
Write ind∗(ω) for the limit superior of powers of longer and longer words appearing in a
sequence ω. We prove the following relation between ice and ind∗ for characteristic Sturmian
sequences:
Theorem 1.2. Let ω be the characteristic Sturmian sequence of slope α. Then
|     |     |     |     | ind∗(α) = | 1+ice(ω). |     |     |     |
| --- | --- | --- | --- | --------- | --------- | --- | --- | --- |
The paper is organized as follows. After first recalling some basic facts on Sturmian
sequences and on ice, we introduce in Section 2 two S-adic representations of Sturmian se-
quences (additive and multiplicative versions) based on Ostrowski’s numeration system, and
conclude the section with a characterization of primitive substitutive Sturmian sequences.
We derive an explicit formula for the ice of a Sturmian sequence in Section 3. We study
general properties of ice in Section 4; special attention is given to the Fibonacci shift in
| Section | 4.4. We end | with | a proof | of Theorem        | 1.1 in | Section | 5.  |     |
| ------- | ----------- | ---- | ------- | ----------------- | ------ | ------- | --- | --- |
|         |             |      |         | 2. Preliminaries. |        |         |     |     |
2.1. Definitions and notation. Throughout the paper, α denotes an irrational number in
(0,1). Consider two two-interval exchange transformations, R : [−α,1−α) → [−α,1−α)
α
| and R ˜ | : (−α,1−α] | → (−α,1−α], |     | defined | by  |     |     |     |
| ------- | ---------- | ----------- | --- | ------- | --- | --- | --- | --- |
α
(
|     |     |     |       | z +α | if z ∈ | [−α,1−2α) |     |     |
| --- | --- | --- | ----- | ---- | ------ | --------- | --- | --- |
|     |     | R   | (z) = |      |        |           |     |     |
α
|     |     |     |     | z +α−1 | if z ∈ | [1−2α,1−α) |     |     |
| --- | --- | --- | --- | ------ | ------ | ---------- | --- | --- |

|     |     | INITIAL |     | POWERS | OF STURMIAN | SEQUENCES |     | 3   |
| --- | --- | ------- | --- | ------ | ----------- | --------- | --- | --- |
and
(
|     |     |     |     | z +α | if  | z ∈ (−α,1−2α] |     |     |
| --- | --- | --- | --- | ---- | --- | ------------- | --- | --- |
˜
R (z) =
α
|     |     |     |     | z +α−1 | if  | z ∈ (1−2α,1−α]. |     |     |
| --- | --- | --- | --- | ------ | --- | --------------- | --- | --- |
Both can be considered as rotations of angle 2πα, since these are conjugate, after identifi-
cation of points −α and 1 − α, to a circle rotation. A Sturmian sequence ω ∈ {0,1}N of
slope α is simply the forward itinerary (with respect to the natural partition) of a point
x ∈ [−α,1−α] (called the intercept of ω) under the action of one of these transformations,
i.e., either
|     |     |     | N   |      | Rk(x) |              |     |     |
| --- | --- | --- | --- | ---- | ----- | ------------ | --- | --- |
|     |     | ∀k  | ∈   | (ω = | 0 ⇐⇒  | ∈ [−α,1−2α)) |     |     |
|     |     |     |     | k    | α     |              |     |     |
or
|     |     | ∀k  | ∈ N (ω | =   | 0 ⇐⇒ R ˜k(x) | ∈ (−α,1−2α]). |     |     |
| --- | --- | --- | ------ | --- | ------------ | ------------- | --- | --- |
|     |     |     |        | k   | α            |               |     |     |
It is clear from this interpretation that the slope of a Sturmian sequence is the density of
| the symbol | 1.  |     |     |     |     |     |     |     |
| ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
Notation. In all that follows, the coding of the orbit of the point y with respect to the
partition (I,J) under the action of the two-interval exchange E means the sequence υ ∈
{0,1}N
| defined | by  |     |     |     |     |     |     |     |
| ------- | --- | --- | --- | --- | --- | --- | --- | --- |
N
|     |     |     | ∀k  | ∈ (υ | = 0 ⇐⇒ | Ek(y) ∈ I). |     |     |
| --- | --- | --- | --- | ---- | ------ | ----------- | --- | --- |
k
A factor of a sequence ω is a finite subsequence of the form ω[i,j) := ω ω ...ω , i.e.,
|     |     |     |     |     |     |     | i i+1 j−1 |     |
| --- | --- | --- | --- | --- | --- | --- | --------- | --- |
a finite word that appears in ω. The complexity function p : N → N for a sequence ω is given
by
|     | p(n) | =   | the number |     | of distinct | factors of ω of length | n.  |     |
| --- | ---- | --- | ---------- | --- | ----------- | ---------------------- | --- | --- |
Sturmian sequences are exactly those one-sided infinite sequences with complexity p(n) =
n+1 for every n (see [36, 15]). Write X for the set of all Sturmian sequences of slope α,
α
and denote by T the shift map on sequences, i.e., (T(ω)) = ω . Then X is a compact, T-
|     |     |     |     |     |     | i i+1 | α   |     |
| --- | --- | --- | --- | --- | --- | ----- | --- | --- |
invariantsubsetof{0,1}N
|     |     |     | andtherestrictionofT |     |     | toX (weshallabusenotationandcallitT |     |     |
| --- | --- | --- | -------------------- | --- | --- | ----------------------------------- | --- | --- |
α
also)givesusaninfinite,minimal,uniquelyergodic(one-sided)shiftspace. Recallthatamap
on a topological space is minimal if the only closed non-empty invariant subset is the whole
space, and is uniquely ergodic if there exists a unique invariant Borel probability measure
on the space. The characteristic sequence of slope α is the unique left-special sequence in
X , i.e., the sequence having more than one T-preimage in X ; this is the sequence with
α α
˜
intercept 0 (it is the same for R and R ) and its two shift preimages code respectively the
|     |     |     |     | α   | α   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
˜
orbits of −α under R and 1 − α under R . For more details on Sturmian sequences, see
|     |     | α   |     |     | α   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
[32, 39].
We shall use in Section 2.3 and 2.4 the notion of induction of a rotation. The induced
˜
transformation of the rotation R (or similarly of R ) on a subinterval I of [−α,1 − α] is
|     |     |     |     | α   |     | α   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
defined as follows. For x ∈ I, we call the first return time of x in I and denote by n (x) the
I
Rm(x)
smallest integer m > 0 such that ∈ I (m is finite since α is irrational). The induced
α
RnI(x)(x)
| transformation | of R | on I | is the | map | x 7→ | on I. |     |     |
| -------------- | ---- | ---- | ------ | --- | ---- | ----- | --- | --- |
|                |      | α    |        |     | α    |       |     |     |
A sequence is called recurrent if each of its factors appears infinitely many times, and
uniformly recurrent if each of its factor appears with bounded gaps. If a shift space is
minimal, then any of its sequences is uniformly recurrent, and any shift space generated by
a uniformly recurrent sequence, as the closure of the orbit of this sequence under the action
of the shift, is minimal. A shift space (X,T) is said to be linearly recurrent if there exists a
N,
constant K such that, for each n ∈ every factor of length n of a sequence of X appears

4 V. BERTHE´, C. HOLTON, AND L.Q. ZAMBONI
in every factor of length nK. If a shift space (X,T) is linearly recurrent, then it is minimal,
and it has sublinear complexity, that is, there exists C > 0 such that, for all n ∈ N, there
are at most Cn different factors of length n in sequences of X. For more details on these
notions, see for instance [39] and [23].
If i ∈ {0,1} we denote by ¯ı the other symbol in {0,1}. Thus ¯ı = 1 − i, τ (i) = i, and
√ i
τ (¯ı) = i¯ı. Throughout the paper we write θ for the golden mean, (1+ 5)/2. We use Greek
i
letters ω and υ for infinite sequences, and Roman letters u,v,w for finite words. The length
of a word w over the alphabet {0,1} is denoted by |w|. We write N for the set of nonnegative
integers (0 ∈ N) and N∗ for the set of positive integers.
2.2. Initial critical exponent. Positive integer powers of a finite word w are defined by
w1 = w and wn = wn−1w for n > 1.
We define w0 to be the empty word, i.e., the unique word of length 0, and for arbitrary
p ≥ 0, the pth power of w is given by
wp = wbpcu
where u is the prefix of w of length d(p−bpc)|w|e. Thus, wp has length dp|w|e. A word is
called primitive if it is not an integer power of some shorter word. The power of a word w
in a sequence ω is the largest p (possibly ∞) so that wp is a factor of ω. The prefix power
of a word w in a sequence ω is the largest p (possibly ∞) so that wp is a prefix of ω. We
define the initial critical exponent of ω, denoted by ice(ω), as the limit superior of the prefix
powers of the words ω[0,n) in ω. We similarly define ind∗(ω) for a sequence ω as the limit
superior as n tends to ∞ of the largest powers of the factors of length n appearing in ω. For
a minimal shift space X, we write ind∗(X) for the common value of ind∗ on sequences of X.
Let us prove some properties of ice and ind∗.
Proposition 2.1. Let (X,T) be a (one-sided) shift space. Then
(1) For any ω ∈ X one has ice(ω) ≤ ice(Tω), and if the inequality is strict then Tω is
the shift image of at least two different members of X, i.e., ω is a left-special element
of X.
(2) If (X,T) is minimal then max ice(ω) = ind∗(X).
ω∈X √
(3) If X is infinite and minimal then some ω ∈ X has ice(ω) ≤ 1+θ = (3+ 5)/2.
(4) If (X,T) is minimal with sublinear complexity then ice is shift invariant off of the
union of a finite set of orbits; hence ice is almost everywhere constant with respect to
any ergodic Borel measure.
(5) If (X,T) is linearly recurrent then ice is almost everywhere equal to ind∗(X) with
respect to any finite invariant Borel measure.
Proof. Let ω ∈ X. If w is a prefix of ω with prefix power p then the first right conjugate of w,
i.e., the word v obtained from w by moving the first letter to the end, is a prefix of Tω with
prefix power p− 1 . The inequality in (1) follows by taking limits as |w| tends to infinity.
|w|
Now suppose the inequality in (1) is strict. Then ice(Tω) > 1. Let v be an increasing
k
sequence of prefixes of Tω whose corresponding prefix powers q converge to ice(Tω). Let a
k
be the first letter of ω and let b be a common last letter for infinitely many of the v . By
k
passing to a subsequence we may assume that q > 1 and v ends in b for all k. Note that
k k

|     |     |     | INITIAL | POWERS | OF  | STURMIAN | SEQUENCES |     |     |     |     |     | 5   |
| --- | --- | --- | ------- | ------ | --- | -------- | --------- | --- | --- | --- | --- | --- | --- |
a 6= b, since otherwise, for all k, the first left conjugate of v is a prefix of ω with prefix
k
| power | q + 1 and | we  | obtain | a contradiction: |     |     |     |     |     |     |     |     |     |
| ----- | --------- | --- | ------ | ---------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
k
|v k |
1
|     |     |     | lim q | +   | ≤ ice(ω) | <   | ice(Tω) | = lim | q . |     |     |     |     |
| --- | --- | --- | ----- | --- | -------- | --- | ------- | ----- | --- | --- | --- | --- | --- |
|     |     |     | k     |     |          |     |         |       | k   |     |     |     |     |
|     |     |     | k→∞   | |v  | |        |     |         | k→∞   |     |     |     |     |     |
k
|     |     |     | vq  | −1  |     |     | avq |     | avq −1 |     | bvq −1 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ------ | --- | ------ | --- | --- |
For each k, Tω begins in v k and ω begins in k, hence k and k are both
|     |     |     | k   | k       |     |     | k   |     | k   |     | k   |     |     |
| --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     | |vq −1| |     |     | vq  | −1  |     |     |     |     |     |
factors of sequences of X. But k → ∞ and each k is a prefix of Tω, hence aTω and
|          |             |          |            | k   |     |     | k   |     |     |     |     |     |     |
| -------- | ----------- | -------- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bTω      | both belong | to X.    |            |     |     |     |     |     |     |     |     |     |     |
| To prove | (2) we      | need the | following: |     |     |     |     |     |     |     |     |     |     |
(20) For every p ∈ (0,ind∗(X)), every word which appears in sequences of X is a prefix of
| some | word whose | pth | power appears |     | in sequences |     | of X. |     |     |     |     |     |     |
| ---- | ---------- | --- | ------------- | --- | ------------ | --- | ----- | --- | --- | --- | --- | --- | --- |
(20).
Proof of By minimality, if w appears in sequences of X then it appears in bounded
gaps, i.e., there exists N = N(w) such that for all ω in X, at least one of ω,Tω,...,TN(w)−1ω
begins in w. Choose η > 0 such that p+η < ind∗(X), and let v be a word of length at least
N/η such that vp+η appears in sequences of X. Then one of the first N −1 right conjugates
| of v has | w as a prefix |     | and appears | to  | power | p in | sequences | of X. |     |     |     |     |     |
| -------- | ------------- | --- | ----------- | --- | ----- | ---- | --------- | ----- | --- | --- | --- | --- | --- |
(20)
Proof of (2). By we can find a sequence w of words which appear in sequences of X,
k
such that, for each k, wp is a prefix of w , where p ≥ 1 and p → ind∗(X) and |w | → ∞
|     |     |     | k   |     | k+1 |     | k   |     | k   |     |     | k   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
k
as k → ∞. There is a unique ω ∈ X having each w as a prefix, and the construction
k
guarantees ice(ω) ≥ ind∗(X). We always have ice ≤ ind∗(X), of course.
| Part | (3) follows | from | [35]. |     |     |     |     |     |     |     |     |     |     |
| ---- | ----------- | ---- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
To prove (4), we use Cassaigne’s result from [13]: The first difference of the complexity
function is bounded if complexity is sublinear. Let C > 0 be an upper bound for the first
difference of the complexity. By minimality, every word w in X of length n has at least
one left extension, that is, a word aw occurring in X for some letter a; hence there can be
no more than C words of length n which have two or more left extensions and the set of
sequences ω in X that have more than one shift preimage has at most C elements.
Assertion (5) holds trivially if X consists of a single periodic orbit, so let us assume that X
is an infinite set. Then (X,T) is minimal and has sublinear complexity, and ind∗(X) < ∞.
Let µ be a (nonzero) finite invariant Borel measure for (X,T). Suppose, for a contradiction,
ind∗(X)}
that µ{ω ∈ X : ice(ω) < > 0. For some ε > 0 we must have µ{ω ∈ X : ice(ω) <
ind∗(X) − ε} > 0. Fix such an ε, and set E = {ω ∈ X : ice(ω) < ind∗(X) − ε}. Let ν be
µ(E∩B).
the Borel probability measure defined by ν(B) = As in the proof of part (4), ice is
µE
invariant off a finite set of orbits. Thus, µ(T−1E \E) = 0, and ν is an invariant measure.
Choose a subsequence (n ) of the positive integers such that the sequence of maximal
k k≥0
powers p of words of length n converges to ind∗(X). Linear recurrence implies that the p
|     | k   |     |     | k   |     |     |     |     |     |     |     |     | k   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
are bounded and the ν-measure of the set of sequences beginning in a word of length n to
k
power at least p −ε is bounded away from 0 (see for instance [23]). But then we must have
k
|       |            | ind∗(X)−ε} |     |     |                     |     |     |     |     |     |     |     | (cid:3) |
| ----- | ---------- | ---------- | --- | --- | ------------------- | --- | --- | --- | --- | --- | --- | --- | ------- |
| ν{ω ∈ | X : ice(ω) | ≥          |     | >   | 0, a contradiction. |     |     |     |     |     |     |     |         |
The focus of this paper is on the values of ice on the set X of all Sturmian sequences of
α
some fixed irrational slope α. It follows from known results (see for instance [43]) that
|     |     | ind∗(α) |     | ind∗(X |     |          |     |       |        |     |     |     |     |
| --- | --- | ------- | --- | ------ | --- | -------- | --- | ----- | ------ | --- | --- | --- | --- |
|     |     |         | :=  |        | ) = | 2+limsup | [a  | ;a    | ,...,a | ],  |     |     |     |
|     |     |         |     |        | α   |          |     | k k−1 |        | 1   |     |     |     |
k→∞
where [a ;a ,...,a ] denotes the continued fraction of a ,a ,··· ,a . This implies in
|     | k k−1 | 1   |     |     |     |     |     | k   | k−1 | 1   |     |     |     |
| --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
particular that any Sturmian sequence contains cubes (see also [9]) and that a Sturmian

| 6   |     |     |     | V.  | BERTHE´, | C. HOLTON, |     | AND | L.Q. | ZAMBONI |     |
| --- | --- | --- | --- | --- | -------- | ---------- | --- | --- | ---- | ------- | --- |
sequence has finite index if and only if its slope has bounded partial quotients (this last
result is in [34]). See [14] for a study of the topological structure of the set of values taken
| by  | the | index. | Recall | that X | is uniquely |     | ergodic. |     |     |     |     |
| --- | --- | ------ | ------ | ------ | ----------- | --- | -------- | --- | --- | --- | --- |
α
Lemma 2.2. The almost everywhere value of ice on X is ind∗(α).
α
Proof. Suppose first that ind∗(α) = ∞. Let p > 2 and N ≥ 3. There is a primitive word u
of length at least N and a power p0 ≥ Np+1 such that up0 appears in X and the exponent
α
| p0  | is maximal |     | for words | having | the | same | length | as     | u.  |        |     |
| --- | ---------- | --- | --------- | ------ | --- | ---- | ------ | ------ | --- | ------ | --- |
|     |            |     | up0−1     |        |     |      |        | 0up0−1 |     | 1up0−1 |     |
We claim that is left special, i.e., both and appear in X . To see this,
α
aup0
let a be the last letter of u. Since is the same as the first left conjugate of u to power
| p0  | 1   |     |     | p0  |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
+ , maximality of implies that this word does not appear in X . One of the symbols
|u| α
b ∈ {0,1} is such that bup0 appears in X , and we have just shown that b 6= a. Thus aup0−1
α
|     | bup0−1 |     |     |     |     |     |     |     |     | up0 | bup0. |
| --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- |
and both appear in X , the former as a suffix of and the latter as a prefix of
α
A return word to a factor h in a sequence ω is a factor ω[i,j), where h occurs in ω starting
at the ith and jth places and nowhere between. Sturmian sequences have the following
| properties |     | (see         | for instance | [44]):   |         |        |        |         |         |     |     |
| ---------- | --- | ------------ | ------------ | -------- | ------- | ------ | ------ | ------- | ------- | --- | --- |
|            | -   | there is     | exactly      | one left | special | factor |        | of each | length; |     |     |
|            | -   | every factor | has          | exactly  | two     | return | words; |         |         |     |     |
- the sum of the lengths of the return words to a factor v is at least |v|+1; and
- the length of a return word to a left special factor v is bounded above by |v|+1.
We know that u is a return word for up0−1 because u is primitive and p0 > 3. The other
return word to up0−1 must be a prefix of up0−10 or up0−11 of length at least (p0 − 2)|u| + 1.
This implies that the set of points of X beginning in a suffix of up0−1 of length at least
α
| (p0 | −1)|u|/N |     | has measure | at  | least |     |     |     |     |     |     |
| --- | -------- | --- | ----------- | --- | ----- | --- | --- | --- | --- | --- | --- |
|     |          |     |             |     |       | l   |     | m   |     |     |     |
(N−1)(p0−1)|u|
N −1
N
≥
|     |     |     |     |     |     | (p0 −2)|u|+1 |     |     | N   |     |     |
| --- | --- | --- | --- | --- | --- | ------------ | --- | --- | --- | --- | --- |
and such points begin in a word of length |u| to power p. The result follows easily from this.
In case ind∗(α) < ∞, the partial quotients of α are bounded and X is linearly recurrent
α
(cid:3)
| following |     | [23]. | Part (5) | of Proposition |     | 2.1 | applies |     | directly. |     |     |
| --------- | --- | ----- | -------- | -------------- | --- | --- | ------- | --- | --------- | --- | --- |
ind∗(α)
Using this lemma and the formula for above, we see that the a.e. value of ice on
X is greater than 4 unless the partial quotients a are eventually 1. Lebesgue almost every
|     | α   |     |     |     |     |     |     |     | k   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
slope α ∈ (0,1) has unbounded partial quotients, and thus, for Lebesgue a.e. α, ice is a.e.
| infinite |     | on X | .   |     |     |     |     |     |     |     |     |
| -------- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
α
{0,1}N
2.3. An additive S-adic representation. Let ω ∈ be a Sturmian sequence of
slope α. Exactly one of the words ii (i ∈ {0,1}) is a factor of ω and there is a unique
sequence ω0 such that ω = Tb(τ (ω0)), where b = 0 if ω begins in i and b = 1 otherwise.
i
The map ω 7→ ω0 on X is really just induction on the longer of the two intervals in the
α
associated two-interval exchange. Specifically, suppose ω codes the orbit of a point x; if x is
in the longer interval then ω0 codes the orbit of x in the induced interval exchange, and if x
is in the other (shorter) interval then ω0 codes the orbit of the preimage of x (which is in the
longer interval) in the induced interval exchange. With this interpretation it is clear that ω0
is also Sturmian. Thus we may iterate this “desubstitution” process to obtain our additive
S-adic expansion:

|     |     |     |     | INITIAL | POWERS |     | OF STURMIAN |     | SEQUENCES |     |     |     | 7   |
| --- | --- | --- | --- | ------- | ------ | --- | ----------- | --- | --------- | --- | --- | --- | --- |
Proposition 2.3. Let ω be a Sturmian sequence. There exist a sequence of Sturmian se-
quences (ω(n)) and two sequences (b ) ,(i ) with values in {0,1} such that
|     |         | n≥1      |            |     |           |        | n n≥1 | n n≥1 |     |     |     |     |     |
| --- | ------- | -------- | ---------- | --- | --------- | ------ | ----- | ----- | --- | --- | --- | --- | --- |
|     |         | Tb1      | ◦···◦Tbn   |     |           | (ω(n)) |       |       |     |     |     |     |     |
|     | (1) ω = | ◦τ       |            |     | ◦τ        |        | for   | each  | n,  |     |     |     |     |
|     |         |          | i1         |     |           | in     |       |       |     |     |     |     |     |
|     | (2) (i  | ) is not | eventually |     | constant, |        |       |       |     |     |     |     |     |
n
|     | (3) if i | = i   | and  | b   | = 0   | then | b = 0,   |     |     |     |     |     |     |
| --- | -------- | ----- | ---- | --- | ----- | ---- | -------- | --- | --- | --- | --- | --- | --- |
|     |          | n n+1 |      | n+1 |       |      | n        |     |     |     |     |     |     |
|     | (4) if i | 6= i  | then | b   | and b | are  | not both | 1.  |     |     |     |     |     |
|     |          | n n+1 |      | n   | n+1   |      |          |     |     |     |     |     |     |
Proof. Theinductionprocessdescribedabovegivesusthethreesequencessatisfyingassertion
(1). If (i ) were eventually constant, say i = i for all n ≥ N, then ω would contain
|     | n   | n≥1 |     |     |     |     |     | n   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
arbitrary powers of τ ◦···◦τ (i), which is impossible since ω is Sturmian.
|     |     |     |     | i1  | iN  |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Assertions (3) and (4) are easily deduced from the facts that ω(n) is the first letter of
0
| Tbn+1 | ◦τ  | , i.e., |     |     |     |     |     |     |     |     |     |     |     |
| ----- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
in+1
(
|     |     |     |     |     |      |     | i   | if  | b = 0, |     |     |     |     |
| --- | --- | --- | --- | --- | ---- | --- | --- | --- | ------ | --- | --- | --- | --- |
|     |     |     |     |     |      |     | n+1 |     | n+1    |     |     |     |     |
|     |     |     |     |     | ω(n) | =   |     |     |        |     |     |     |     |
0
|     |     |     |     |     |     |     | ¯ı  | if  | b = 1, |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- |
|     |     |     |     |     |     |     | n+1 |     | n+1    |     |     |     |     |
and
|     |     |     |     |     |     | b   | = 1 =⇒ | ω(n) | =¯ı . |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ------ | ---- | ----- | --- | --- | --- | --- |
|     |     |     |     |     |     | n   |        |      | n     |     |     |     |     |
0
(cid:3)
It is helpful to think of Tb1◦τ ◦···◦Tbn◦τ as a composition of “inflations” (the τ ) and
|     |     |      |     |     | i1  |     | in  |     |     |      |     | im  |     |
| --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- |
|     |     | Tbm) |     |     |     |     |     |     |     | ω(m) |     |     |     |
“cuts” (the where the amount cut after applying τ to is less than the inflated
im
(ω(m))|.
image of the first letter of ω(m), i.e., b < |τ Extending this notion of T as the map
|     |     |     |     |     |     | m   | im  | 0   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
which cuts off the first letter of a sequence, we shall abuse notation slightly and write Tw for
the suffix of a word w obtained by deleting the first letter. Let us note that, by definition,
| (cid:12) |     |     |     | (cid:16) | (cid:17)(cid:12) |     |     |     |     |     |     |     |     |
| -------- | --- | --- | --- | -------- | ---------------- | --- | --- | --- | --- | --- | --- | --- | --- |
ω(n)
| (cid:12)Tb1 | ◦τ ◦···◦Tbn |     | ◦τ  |         | (cid:12) ≥ | 1 for | all n, | hence |                   |     |                   |          |          |
| ----------- | ----------- | --- | --- | ------- | ---------- | ----- | ------ | ----- | ----------------- | --- | ----------------- | -------- | -------- |
| (cid:12)    | i1          |     |     | in      | 0 (cid:12) |       |        |       |                   |     |                   |          |          |
|             |             |     |     |         |            |       |        |       | (cid:16) (cid:17) |     | (cid:18) (cid:16) | (cid:17) | (cid:19) |
|             |             |     |     | (cid:0) | (cid:1)    |       |        |       |                   |     |                   |          |          |
Tb1 ◦τ ◦···◦Tbn ◦τ ω(n) = Tb1 ◦τ ◦···◦Tbn ◦τ ω(n) ?τ ◦···◦τ ω(n) ,
|     | i1  |     |     | in  |     |     | i1  |     | in 0 | i1  | in  | k   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- |
k≥1
where, for clarity, we have written ? for concatenation. It is possible that
|      |          |     |          | (cid:12)    |          |     |       | (cid:16) | (cid:17)(cid:12) |        |     |     |     |
| ---- | -------- | --- | -------- | ----------- | -------- | --- | ----- | -------- | ---------------- | ------ | --- | --- | --- |
|      |          |     |          | (cid:12)Tb1 | ◦···◦Tbn |     |       | ω(n)     | (cid:12)         |        |     |     |     |
|      |          |     |          |             | ◦τ       |     | ◦τ    |          | = 1 for          | all n. |     |     |     |
|      |          |     |          | (cid:12)    | i1       |     |       | in       | 0 (cid:12)       |        |     |     |     |
| This | happens, | for | example, |             | when     | i = | b = n | mod      | 2 for all n.     |        |     |     |     |
|      |          |     |          |             |          | n   | n     |          |                  |        |     |     |     |
The following useful lemma can be proved by straightforward induction.
Lemma 2.4. If υ and υ0 are sequences in {0,1} beginning in different letters and τ is any
composition of the τ then the longest common prefix of τ(υ) and τ(υ0) has length |τ(01)|−2.
i
We next show that what we have is indeed an additive S-adic expansion in the sense of
[23, 25]. The important thing is that the sequences (i ) and (b ) entirely determine
|     |       |          |     |      |       |        |       |     | n n≥1 | n n≥1 |     |     |     |
| --- | ----- | -------- | --- | ---- | ----- | ------ | ----- | --- | ----- | ----- | --- | --- | --- |
| ω – | we do | not need | to  | keep | track | of the | ω(n). |     |       |       |     |     |     |
Proposition 2.5. Every pair of sequences (i ) ,(b ) with values in {0,1} satisfying
|     |     |     |     |     |     |     |     | n n≥1 | n n≥1 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- | ----- | --- | --- | --- | --- |
(2)–(4) of Proposition 2.3 is the additive S-adic expansion of a unique Sturmian sequence.
Proof. Suppose (i ),(b ) satisfy (2)–(4) of Proposition 2.3. If υ,υ0 ∈ {0,1}N then it follows
|     |     |     | n   | n   |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
fromLemma2.4andthepreviousremarksoncutsandinflationsthatTb1◦τ ◦···◦Tbn◦τ (υ)
|     |     |     |     |     |     |     |     |     |     |     | i1  |     | in  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
andTb1◦τ ◦···◦Tbn◦τ (υ0)haveacommonprefixoflengthatleast|τ ◦τ ◦···◦τ (i )|−1,
|     | i1  |     |     | in  |     |     |     |     |        | i1  | i2  | in n     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ------ | --- | --- | -------- | --- |
|     |     |     |     |     |     |     |     |     | ∩∞ Tb1 |     | Tbn | ({0,1}N) |     |
which tends to infinity as n tends to infinity. Thus ◦ τ ◦ ··· ◦ ◦ τ
|     |     |     |     |     |     |     |     |     | n=1 | i1  |     | in  |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

8 V. BERTHE´, C. HOLTON, AND L.Q. ZAMBONI
consists of a single point, ω. We claim that ω is Sturmian. Indeed, if υ is any Sturmian
sequence then
ω = lim Tb1 ◦τ ◦···◦Tbn ◦τ (υ).
n→∞
i1 in
The morphisms τ and τ are Sturmian (i.e., they take Sturmian sequences to Sturmian
0 1
sequences, see [32]) and the complexity of a limit is less than or equal to the limit of the
complexities, hence ω has complexity p(n) ≤ n + 1 and is therefore either Sturmian or
eventually periodic. It follows from the fact that (i ) is not eventually constant that ω is
n n≥1
not eventually periodic, so p(n) ≥ n+1 and ω is Sturmian. One checks by induction that ω
has (i ) ,(b ) as its S-adic expansion. (cid:3)
n n≥1 n n≥1
Such an expansion will be called the additive Ostrowski S-adic expansion associated with
the sequence ω. We will see below that Ostrowski expansions in the sense of [37] appear in
a natural way when one considers a multiplicative version of these expansions.
2.4. A multiplicative S-adic expansion. A more compact version of the additive S-adic
representation is desirable. As a sequence in {0,1} we can write
i i ... = 0a11a20a31a4...
1 2
with a ≥ 1 for i ≥ 2. Let s =
Pk
a and c =
Ps
k b . For all n ≥ 1 we have
i k j=1 j k n=s +1 n
k−1
0 ≤ c ≤ a and if c = a then c = 0. We also have
n n n+1 n+1 n
b b ... = 0a1−c11c10a2−c21c2...,
1 2
and for k > 0
ω = τa1−c1 ◦(T ◦τ )c1 ◦τa2−c2 ◦(T ◦τ )c2 ◦···◦τa k −c k ◦(T ◦τ )c k(ω(s k )).
0 0 1 1 k−1mod2 k−1mod2
To avoid cumbersome notation we shall henceforth write τ for τ . We can further
n nmod2
simplify to obtain
ω = Tc1τa1 ◦Tc2τa2 ◦Tc3τa3 ◦···◦Tc kτa k (ω(s k )).
0 1 0 k−1
Let α = [0;a +1,a ,a ,...]. Set
1 2 3
p = 0 q = 1
0 0
p = 1 q = a +1
1 1 1
and for k ≥ 2,
p = a p +p q = a q +q .
k k k−1 k−2 k k k−1 k−2
Set δ = 1−α, and for k ≥ 0 put δ = |q α−p | = (−1)k(q α−p ). One has
−1 k k k k k
∀k ∈ N, δ = a δ +δ .
k−1 k+1 k k+1
The continued fraction convergents of α are the rational numbers p /q , which, as the name
k k
suggests, converge to α. The convergents are, in a sense, the best possible rational approxi-
mations to α. The following lemma can be proved by straightforward induction.

INITIAL POWERS OF STURMIAN SEQUENCES 9
Lemma 2.6. Write |w| for the number of occurrences of the letter j in word w. Then for
j
i ∈ {0,1}
(
(q −p ,p ) i = k mod 2
(cid:0) |τa1 ◦···◦τa k (i)| ,|τa1 ◦···◦τa k (i)| (cid:1) = k k k
0 k−1 0 0 k−1 1 (q −p ,p ) i 6= k mod 2.
k−1 k−1 k−1
It follows that the slope of ω is equal to limp /q = α. This means that the a and hence
k k k
also the sequence (i ) are determined by the slope of ω. Translating the condition on
n n≥1
the sequences (i ) and (b ) to a condition on the c , we have shown how Sturmian
n n≥1 n n≥1 k
sequences of slope α = [0;a + 1,a ,...] are in one-to-one correspondence with sequences
1 2
(c ) such that 0 ≤ c ≤ a and if c = a then c = 0.
k k≥1 k k k+1 k+1 k
Proposition 2.7. Let α = [0;a +1,a ,a ,...]. Let ω be a Sturmian sequence which codes
1 2 3
˜
the orbit of the point x under the action of R or R . There exists a sequence of integers
α α
(c ) where
n n∈N
(
0 ≤ c ≤ a ,
n n
(1) ∀n,
c = a ⇒ c = 0,
n+1 n+1 n
and a sequence of Sturmian sequences (υ(k)) such that
(2) ∀k, ω = Tc1τa1 ◦Tc2τa2 ◦Tc3τa3 ◦···◦Tc kτa k (υ(k)),
0 1 0 k−1
and
∞ ∞
X X
x = c (−1)k−1δ = c (q α−p ).
k k−1 k k−1 k−1
k=1 k=1
Proof. Let us suppose that ω codes the orbit of x in [−α,1−α) under the rotation R with
α
˜
respect to the partition ([−α,1 − 2α),[1 − 2α,1 − α)) (the R case is similar). We define
α
two-interval exchanges E(n) for n ≥ 0 as follows:
If n is even then E(n) : [−δ ,δ ) → [−δ ,δ ) is given by
n n−1 n n−1
(
z +δ if z ∈ [−δ ,−δ +δ )
E(n)(z) = n n n n−1 .
z −δ if z ∈ [−δ +δ ,δ )
n−1 n n−1 n−1
If n is odd then E(n) : [−δ ,δ ) → [−δ ,δ ) is given by
n−1 n n−1 n
(
z +δ if z ∈ [−δ ,−δ +δ )
E(n)(z) = n−1 n−1 n−1 n .
z −δ if z ∈ [−δ +δ ,δ )
n n−1 n n
Note that E(0) equals R . We also define inductively a sequence of points (x(n)) where
α n≥0
(
[−δ ,δ ) if n is even
x(n) ∈ n n−1 ,
[−δ ,δ ) if n is odd
n−1 n
and a sequence of nonnegative integers (c ) by setting x(0) = x, and for n > 0 :
n n≥1
If n is even then
(
0 if x(n) ∈ [−δ ,δ )
n n+1
c = j k
n+1 x(n)−δn+1 +1 if x(n) ∈ [δ ,δ )
δn n+1 n−1

| 10  |     |     | V.  | BERTHE´, | C.  | HOLTON, | AND | L.Q. | ZAMBONI |     |     |     |     |
| --- | --- | --- | --- | -------- | --- | ------- | --- | ---- | ------- | --- | --- | --- | --- |
and
|         |     |      |     |     | x(n+1) | =   | x(n) −c | δ   | .   |     |     |     |     |
| ------- | --- | ---- | --- | --- | ------ | --- | ------- | --- | --- | --- | --- | --- | --- |
|         |     |      |     |     |        |     |         | n+1 | n   |     |     |     |     |
| If n is | odd | then |     |     |        |     |         |     |     |     |     |     |     |
(
|     |     |     |     | 0          |     |     | if x(n) | ∈   | [−δ | ,δ )  |     |     |     |
| --- | --- | --- | --- | ---------- | --- | --- | ------- | --- | --- | ----- | --- | --- | --- |
|     |     |     |     |            |     |     |         |     | n+1 | n     |     |     |     |
|     |     |     | c   | = l        |     | m   |         |     |     |       |     |     |     |
|     |     |     | n+1 | −x(n)+δn+1 |     |     | x(n)    |     |     |       |     |     |     |
|     |     |     |     |            |     |     | if      | ∈   | [−δ | ,−δ ) |     |     |     |
|     |     |     |     |            | δn  |     |         |     | n−1 | n+1   |     |     |     |
and
|     |     |     |     |     | x(n+1) | =   | x(n) +c | δ   | .   |     |     |     |     |
| --- | --- | --- | --- | --- | ------ | --- | ------- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |        |     |         | n+1 | n   |     |     |     |     |
Let us check that the admissibility condition (1) holds. We have easily that c ≤ a for all
|     |     |     |     |     |     |     |     |     |     |     | k   | k   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
k ≥ 1. If c 6= 0 then x(2k+1) ∈ [δ −δ ,δ ), and thus c 6= a . If c 6= 0
|              | 2k+1 |       |      |     | 2k+1 |     | 2k 2k+1 |      |      | 2k+2 | 2k+2 | 2k+2 |     |
| ------------ | ---- | ----- | ---- | --- | ---- | --- | ------- | ---- | ---- | ---- | ---- | ---- | --- |
| then x(2k+2) |      | ∈ [−δ | ,−δ  | +δ  | ),   | and | thus    | c    | 6= a | .    |      |      |     |
|              |      | 2k+2  | 2k+2 |     | 2k+1 |     |         | 2k+3 | 2k+3 |      |      |      |     |
Pn−1c
Furthermore, for all n ∈ N we have x = x(n) + (−1)kδ and thus
|     |     |     |     |     |     |     |     | k=0 | k+1 | k   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
∞
X
(−1)kδ
|     |     |     |     |     | x = |     | c   |     | .   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     | k+1 | k   |     |     |     |     |     |
k=0
We claim that if n is even then E(n+1) is the induced transformation of E(n) on the interval
| [−δ ,δ | ).  | Let us | check this. | If  | z ∈ [−δ | ,−δ | +δ  | )   | then |     |     |     |     |
| ------ | --- | ------ | ----------- | --- | ------- | --- | --- | --- | ---- | --- | --- | --- | --- |
| n      | n+1 |        |             |     |         | n   | n   | n+1 |      |     |     |     |     |
E(n)(z)
|     |     |     |     |     |     | = z | +δ  | ∈ [0,δ | )   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     | n   |        | n+1 |     |     |     |     |
and thus the induced transformation agrees with E(n+1) on [−δ ,−δ +δ ). If z ∈ [−δ +
|      |     |      |     |     |     |     |     |     |     | n n | n+1 |     | n   |
| ---- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| δ ,δ | )   | then |     |     |     |     |     |     |     |     |     |     |     |
n+1 n+1
|     |     |     | (cid:0) E(n) | (cid:1)k (z) | = z | +kδ | ≥ δ | for | 1 ≤ k | ≤ a |     |     |     |
| --- | --- | --- | ------------ | ------------ | --- | --- | --- | --- | ----- | --- | --- | --- | --- |
|     |     |     |              |              |     | n   | n+1 |     |       | n+1 |     |     |     |
and
|     |     | (cid:0) | (cid:1)an+1+1 |     |     |     |     |     |      |       |      |     |     |
| --- | --- | ------- | ------------- | --- | --- | --- | --- | --- | ---- | ----- | ---- | --- | --- |
|     |     | E(n)    |               | = z | +(a | )δ  | −δ  | =   | z −δ | ∈ [−δ | ,0), |     |     |
|     |     |         |               |     |     | n+1 | n   | n−1 |      | n+1   | n    |     |     |
as desired. One similarly checks that for n odd, E(n+1) is the induced transformation on the
E(n).
| interval | [−δ | ,δ ) | of the | map |     |     |     |     |     |     |     |     |     |
| -------- | --- | ---- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
n+1 n
|     |     |     | υ(n) |     |     |     |     |     |     | x(n) |     |     |     |
| --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- |
For n ≥ 1 we let be the Sturmian sequence coding the orbit of in the two-interval
exchange E(n) with respect to the partition ([−δ ,−δ + δ ),[−δ + δ ,δ )) if n is
|     |     |     |     |     |     |     |     | n   | n   | n−1 n | n−1 | n−1 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- |
even, and to the partition ([−δ ,−δ +δ ),[−δ +δ ,δ )) if n is odd. It follows that
|        |                    |     |       | n−1 |       | n−1 | n   | n−1 | n   | n   |     |     |         |
| ------ | ------------------ | --- | ----- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | ------- |
|        | Tcn+1τan+1(υ(n+1)) |     |       |     |       |     |     |     |     |     |     |     | (cid:3) |
| υ(n) = |                    |     | holds | for | every | n.  |     |     |     |     |     |     |         |
n+1
Remarks. Such an expansion will be called the (multiplicative) Ostrowski S-adic expansion
associated with the sequence ω. More generally, an expansion of the form
∞
X
|     |     |     |     |     | x = | c   | (q    | α−p | ),  |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     | k+1 k |     | k   |     |     |     |     |
k=0
where the sequence of integer digits (c ) satisfies the admissibility condition (1) is called
k k≥1
an Ostrowski expansion following [37] (see also [10, 20, 21, 30, 31, 28, 37, 41, 42]). Note that
the characteristic sequence of slope α corresponds to intercept x = 0, having all c equal to
k
0.

|       |               |          |           | INITIAL | POWERS |       | OF STURMIAN |      | SEQUENCES |     |     |            | 11  |
| ----- | ------------- | -------- | --------- | ------- | ------ | ----- | ----------- | ---- | --------- | --- | --- | ---------- | --- |
| 2.5.  | The Ostrowski |          | odometer. |         |        | Let α | = [0;a      | +1,a | ,...]     | and | set |            |     |
|       |               |          |           |         |        |       |             | 1    | 2         |     |     |            |     |
|       | K             | = {(c    | )         | | ∀k ≥  | 1 (c   | ∈ N,  | 0 ≤ c       | ≤ a  | ) and     | (c  | = a | ⇒ c = 0)}. |     |
|       | α             |          | k k≥1     |         | k      |       | k           |      | k         | k+1 | k+1 | k          |     |
| It is | easy to       | see that |           |         |        |       |             |      |           |     |     |            |     |
N,
|       |        | K   | = {(c   | )     | | ∀k ≥ | 1,c    | ∈      | c q | +···+c | q     | ≤ q  | −1}. |     |
| ----- | ------ | --- | ------- | ----- | ------ | ------ | ------ | --- | ------ | ----- | ---- | ---- | --- |
|       |        |     | α       | k k≥1 |        | k      |        | 1 0 |        | k k−1 | k    |      |     |
| Let c | = (c ) | ∈   | K , set |       |        |        |        |     |        |       |      |      |     |
|       | k      | k≥1 | α       |       |        |        |        |     |        |       |      |      |     |
|       |        |     | D(c)    | =     | {k ≥   | 1| c q | +···+c |     | q      | = q   | −1}, |      |     |
|       |        |     |         |       |        | 1      | 0      |     | k k−1  | k+1   |      |      |     |
and put m(c) = supD(c) if D(c) is nonempty, and m(c) = −1 otherwise. Note that m(c) =
| +∞  | if and  | only if  | c is | of the | form |         |     |     |         |     |     |     |     |
| --- | ------- | -------- | ---- | ------ | ---- | ------- | --- | --- | ------- | --- | --- | --- | --- |
|     |         |          |      |        | a    | 0a 0... | or  | 0a  | 0a ..., |     |     |     |     |
|     |         |          |      |        | 1    | 3       |     | 2   | 4       |     |     |     |     |
| and | if m(c) | > 0 then |      |        |      |         |     |     |         |     |     |     |     |
(
|     |     |     | a   | 0a 0...a |        | 0c  |        | c      | ... | if m(c) | is  | even |     |
| --- | --- | --- | --- | -------- | ------ | --- | ------ | ------ | --- | ------- | --- | ---- | --- |
|     |     | c   | =   | 1 3      | m(c)−1 |     | m(c)+1 | m(c)+2 |     |         |     |      |     |
|     |     |     | 0a  | 0a ...0a |        | 0c  |        | c      | ... | if m(c) | is  | odd. |     |
|     |     |     |     | 2 4      | m(c)−1 |     | m(c)+1 | m(c)+2 |     |         |     |      |     |
Following [26], one can define on the compact set K (endowed with the product of the
α
discrete topologies on the finite sets {0 ≤ d ≤ a }) the addition σ by 1,
k
(
|     |     |     |      | 0m(c)+1(c |     |        | +1)c |        | ... | if m(c)    | < ∞, |     |     |
| --- | --- | --- | ---- | --------- | --- | ------ | ---- | ------ | --- | ---------- | ---- | --- | --- |
|     |     |     |      |           |     | m(c)+1 |      | m(c)+2 |     |            |      |     |     |
|     |     |     | σ(c) | =         |     |        |      |        |     |            |      |     |     |
|     |     |     |      | 0∞        |     |        |      |        |     | otherwise. |      |     |     |
The map σ is called the Ostrowski α-odometer. The map σ : K → K is onto and
|             |     |        |     |            |     |           |          |     |     |           | α   | α   |     |
| ----------- | --- | ------ | --- | ---------- | --- | --------- | -------- | --- | --- | --------- | --- | --- | --- |
| continuous, |     | and (K | ,σ) | is minimal |     | (for more | details, |     | see | [26, 7]). |     |     |     |
α
Proposition 2.8. The dynamical systems (K ,σ) and (X ,T) are topologically conjugate.
|     |     |     |     |     |     |     | α   |     |     | α   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Proof. The sets X and K are in one-to-one correspondence via the map Ψ : X → K ,
|     |     |     | α   | α   |     |     |     |     |     |     |     | α   | α   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ω 7→ (c ) , where (c ) is the Ostrowski S-adic expansion of Proposition 2.7.
|     | k k≥1 |     | k   | k≥1 |     |     |     |     |     |     |     |     |     |
| --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Suppose ω ∈ X and Ψ(ω) = c does not have a tail in common with a 0a 0... or
|     |     |     | α   |     |     |     |     |     |     |     |     | 1 3 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
υ(k)
0a 0a .... Put m = maxD(c) and let be as in Proposition 2.7. Then c < a and
| 2   | 4   |     |      |     |                |             |               |     |              |                |     | m+1 m+1 |     |
| --- | --- | --- | ---- | --- | -------------- | ----------- | ------------- | --- | ------------ | -------------- | --- | ------- | --- |
|     |     |     |      |     | (cid:0) Tc1τa1 | ◦···◦Tcmτam |               |     | (cid:0) υ(m) | (cid:1)(cid:1) |     |         |     |
|     |     |     | T(ω) | =   | T              |             |               |     |              |                |     |         |     |
|     |     |     |      |     |                | 0           |               |     | m−1          |                |     |         |     |
|     |     |     |      |     | τa1 ◦···◦τam   |             | (cid:0) Tυ(m) |     | (cid:1)      |                |     |         |     |
=
|     |     |     |     |     | 0            |     | m−1           |     |     |                |         |     |     |
| --- | --- | --- | --- | --- | ------------ | --- | ------------- | --- | --- | -------------- | ------- | --- | --- |
|     |     |     |     |     | τa1 ◦···◦τam |     | ◦Tcm+1+1τam+1 |     |     | (cid:0) υ(m+1) | (cid:1) |     |     |
|     |     |     |     | =   |              |     |               |     |     |                | ,       |     |     |
|     |     |     |     |     | 0            |     | m−1           |     | m   |                |         |     |     |
(cid:3)
| whence | Ψ(Tω) | =   | σ(Ψ(ω)). | This | holds | for | a dense | set | of  | ω ∈ X | .   |     |     |
| ------ | ----- | --- | -------- | ---- | ----- | --- | ------- | --- | --- | ----- | --- | --- | --- |
α
2.6. A characterization of primitive substitutive Sturmian sequences. Let A be a
A∗
finite alphabet and denote by the free monoid generated by A with concatenation as
the multiplication, i.e, A∗ is the set of finite words over the alphabet A. A substitution
is a morphism of the free monoid A∗ taking each element of A to a nonempty word. A
substitution τ is primitive if there exists an integer k such that for all letters a,b in the
τk(b).
alphabet A, a is a factor of A sequence u is primitive substitutive if there exist a
primitive substitution τ over an alphabet B and a letter-to-letter morphism ϕ : B → A
such that u = ϕ(v), where v = τ(v) ∈ BN is fixed by τ. We shall characterize primitive
substitutive Sturmian sequences in this section. For characterizations of Sturmian sequences
that are fixed points of substitutions, see [16, 38, 46]. Let us recall a fact about Ostrowski’s
| numeration |     | (see for | instance |     | [28]): |     |     |     |     |     |     |     |     |
| ---------- | --- | -------- | -------- | --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |

| 12      |     |      |     | V. BERTHE´, |     | C. HOLTON, | AND | L.Q. | ZAMBONI |     |     |     |
| ------- | --- | ---- | --- | ----------- | --- | ---------- | --- | ---- | ------- | --- | --- | --- |
| Theorem |     | 2.9. | Let |             |     |            |     |      |         |     |     |     |
∞
X
|     |     |     |     |     |     | x = | c (q  | α−p | ),  |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     | k+1 k |     | k   |     |     |     |
k=1
where the sequence (c ) satisfies the admissibility conditions (1). Suppose α is quadratic.
|     |     |     |     | k k≥1 |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
Q(α).
| Then | (c ) | is  | eventually | periodic |     | if and only | if  | x ∈ |     |     |     |     |
| ---- | ---- | --- | ---------- | -------- | --- | ----------- | --- | --- | --- | --- | --- | --- |
k k≥1
Let ω be a uniformly recurrent sequence, and let h be a factor of ω. Recall that a return
word to h is a factor ω[i,j), where h occurs in ω starting at the ith and jth places and
nowhere between. Let A be the set of return words to h in ω. A sequence υ with the same
h
set of factors as ω and having h as a prefix can be recoded over the alphabet A . Indeed
h
we can naturally write the sequence υ as a concatenation of return words to h and this
decomposition is unique. We enumerate the elements of the set A of return words to h in
h
the order of their first appearance in the sequence ω, turning this set into a new alphabet.
We then can recode the sequence υ over this new alphabet. The recoded sequence, called a
derived sequence of υ, is denoted by D (υ). One can also associate a derived sequence with
h
a sequence υ not having h as a prefix as follows. Let p be a prefix of a return word in A
h
such that the sequence pυ starts with h and has the same set of factors as ω. We will also
call a derived sequence the sequence over A obtained by coding the sequence pυ. We will
h
| use the | following |     | result | [22, 27, | 24]: |     |     |     |     |     |     |     |
| ------- | --------- | --- | ------ | -------- | ---- | --- | --- | --- | --- | --- | --- | --- |
Theorem 2.10. A uniformly recurrent sequence is primitive substitutive if and only if the
set of derived sequences (up to the alphabet) over all its factors is finite.
| Note | that | an     | expansion | of  | the form |     |     |         |         |          |     |     |
| ---- | ---- | ------ | --------- | --- | -------- | --- | --- | ------- | ------- | -------- | --- | --- |
|      |      | τa1−c1 |           | )c1 | ◦τa2−c2  |     | )c2 | ◦···◦τa | −c      | )c k(ω(s | )). |     |
|      | ω    | =      | ◦(T       | ◦τ  |          | ◦(T | ◦τ  |         | k k ◦(T | ◦τ       | k   |     |
|      |      | 0      |           | 0   | 1        |     | 1   |         | k−1     | k−1      |     |     |
canexplicitlybewrittenasastandardS-adicexpansion, thatis, asalimitofthecomposition
of a finite number of substitutions following [25, 23], by introducing the morphisms τ0 for
i
i ∈ {0,1} defined by τ0(i) = i and τ0(j) = ji, for j 6= i. Indeed we have
|     |     |     |        | i       |         | i       |         |     |         |              |     |     |
| --- | --- | --- | ------ | ------- | ------- | ------- | ------- | --- | ------- | ------------ | --- | --- |
|     |     |     | τa1−c1 | ◦(τ0)c1 | ◦τa2−c2 | ◦(τ0)c2 | ◦···◦τa |     | −c ◦(τ0 | )c k(ω(s )). |     |     |
|     |     | ω   | =      |         |         |         |         |     | k k     | k            |     |     |
|     |     |     | 0      | 0       |         | 1       | 1       |     | k−1 k−1 |              |     |     |
Proposition 2.11. A Sturmian sequence ω of slope α which codes the orbit of x is primitive
Q(α).
| substitutive |     | if and | only | if α is | a quadratic |     | irrational | and | x ∈ |     |     |     |
| ------------ | --- | ------ | ---- | ------- | ----------- | --- | ---------- | --- | --- | --- | --- | --- |
Q(α),
Proof. If α is quadratic and x ∈ then (a ) and (c ) are eventually periodic. The
|     |     |     |     |     |     |     | k k≥1 |     | k k≥1 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- | ----- | --- | --- | --- |
τ0)
standard S-adic expansion above (using the τ and is eventually periodic, and ω is seen
i i
| to be | primitive |     | substitutive. |     |     |     |     |     |     |     |     |     |
| ----- | --------- | --- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Conversely,supposeω isprimitivesubstitutive. WewillusethenotationofProposition2.7.
The sequences υ(k) are derived sequences. More precisely, if k mod 2 denotes the letter in
| {0,1} | with | value | k mod | 2, then |     |             |     |     |               |     |     |     |
| ----- | ---- | ----- | ----- | ------- | --- | ----------- | --- | --- | ------------- | --- | --- | --- |
|       |      |       |       | υ(k+1)  |     |             |     |     | 2)c k+1υ(k)), |     |     |     |
|       |      |       |       |         | =   | D mod2)ak+1 | ((k | mod |               |     |     |     |
(k
where (k mod 2)c k+1υ(k) denotes the sequence made of the word (k mod 2)c k+1 concatenated
with the sequence υ(k). Indeed, (k mod 2)c k+11 and (k mod 2)c k+1 +11 are exactly the two
2)c
returnwordsof(k mod k+1 inω, thesecondonecorrespondingtotheintervalofinduction.
The derived sequence of a derived sequence is again a derived sequence (up to the alphabet).
Hence following Theorem 2.10, there are two sequences υ(k) and υ(‘) which are equal, hence
| (a )  | and | (c  | )   | are eventually |     | periodic. |     |     |     |     |     | (cid:3) |
| ----- | --- | --- | --- | -------------- | --- | --------- | --- | --- | --- | --- | --- | ------- |
| k k≥1 |     | k   | k≥1 |                |     |           |     |     |     |     |     |         |

|     |     |     |     | INITIAL | POWERS      | OF  | STURMIAN | SEQUENCES |     |     |     |     | 13  |
| --- | --- | --- | --- | ------- | ----------- | --- | -------- | --------- | --- | --- | --- | --- | --- |
|     |     |     |     | 3.      | Calculating |     | initial  | powers.   |     |     |     |     |     |
The paradigm for our study is that large initial powers of ω come from large initial powers
of the ω(n). Before giving a more precise statement let us prove a simpler fact. Let ω be a
Sturmian sequence and let i ,b ,ω(n) be defined as in the previous section. Recall that a
|      |              |     |           | n   | n       |       |              |     |       |     |     |     |     |
| ---- | ------------ | --- | --------- | --- | ------- | ----- | ------------ | --- | ----- | --- | --- | --- | --- |
| word | is primitive | if  | it is not | an  | integer | power | of a shorter |     | word. |     |     |     |     |
Lemma 3.1. If ω begins in a word wr where r > 1, |w| > 2, and w is primitive then there is
a prefix w(1) of ω(1) such that w is a cyclic permutation of τ (w(1)). Furthermore, |w(1)| ≥ 2
i1
| and | w(1) is | primitive. |     |     |     |     |     |     |     |     |     |     |     |
| --- | ------- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Proof. If b = 0 then ω = ω = i . The only place that i occurs in the image of a letter
|       |      | 1            | 0       | |w|  | 1   |         |      |        | 1    |         |     |            |        |
| ----- | ---- | ------------ | ------- | ---- | --- | ------- | ---- | ------ | ---- | ------- | --- | ---------- | ------ |
|       |      |              |         |      |     |         |      |        |      | (ω(1))τ |     | (ω(1))...τ | (ω(1)) |
| under | τ is | as the first | letter. | Thus | the | longest | word | of the | form | τ       |     |            |        |
|       | i1   |              |         |      |     |         |      |        |      | i1      | 0   | i1 1       | i1 j   |
which is a prefix of w must in fact be w, so that w(1) = ω(1)[0,j] does the job.
(ω(1))
In the case b = 1, we have τ = i ω, and ω = ω = ¯ı . Since no sequence in
|     |     | 1   |     |     | i1  |     | 1   | 0   | |w| |     | 1   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
the image of τ can have ¯ı ¯ı as a factor, it must be that ω = i . The same argument
|     |     | i1  |     | 1 1 |     |     |     |     | |w|−1 |     | 1   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- |
used in the first case produces a prefix w(1) of ω(1) for which τ (w(1)) = i w[0,|w|−2], and
|              |     |             |     |             |     |       |     |     |     | i1  |     | 1   |     |
| ------------ | --- | ----------- | --- | ----------- | --- | ----- | --- | --- | --- | --- | --- | --- | --- |
| i w[0,|w|−2] |     | is a cyclic |     | permutation |     | of w. |     |     |     |     |     |     |     |
1
Now |τ (u)| ≤ 2|u| for any word u, and |τ (w(1))| = |w| > 2, so we must have |w(1)| ≥ 2,
|     | i1  |     |     |     |     |     | i1  |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
and if w(1) were an integer power of some shorter word then w would be also, contrary to
(cid:3)
the hypothesis.
We are now prepared to prove an important fact about initial powers. Let us recall that
Pk
| for | all k > | 0, s = | a   | , and |     |     |     |     |     |     |     |     |     |
| --- | ------- | ------ | --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |         | k      | j=1 | j     |     |     |     |     |     |     |     |     |     |
ω = τa1−c1 ◦(T ◦τ )c1 ◦τa2−c2 ◦(T ◦τ )c2 ◦···◦τa k −c k ◦(T ◦τ )c k(ω(s k ))
|     |     | 0        |         | 0       | 1       |     | 1     |            | k−1 |     | k−1 |     |     |
| --- | --- | -------- | ------- | ------- | ------- | --- | ----- | ---------- | --- | --- | --- | --- | --- |
|     |     | = Tc1τa1 | ◦Tc2τa2 | ◦Tc3τa3 | ◦···◦Tc |     | kτa k | (ω(s k )). |     |     |     |     |     |
|     |     | 0        |         | 1       | 0       |     | k−1   |            |     |     |     |     |     |
Proposition 3.2. Suppose ω begins in a word w to power r ≥ 2, where |w| ≥ 2, and w
is primitive. Then there is a nonnegative integer m such that w is a cyclic permutation of
τ ◦···◦τ (01), and ω(m) begins in 01 or 10 to power > brc−1. Furthermore, m is one of
| i1  |     | im  |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
the numbers s −1 or s −c −1. If r ≥ 3 then m is one of the numbers s −1.
|     |     | k   | k   | k   |     |     |     |     |     |     |     | k   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Proof. Let w(1) be the prefix of ω(1) given by Lemma 3.1. If |w(1)| > 2 and the prefix power
of w(1) in ω(1) is > 1 then we can apply the lemma again to get a prefix w(2) of ω(2). Continue
|     |     |     |     |     |     |     |     |     |     |     | w(n) | ω(n) |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | ---- | --- |
in this way as long as possible, at the nth step obtaining a prefix of for which
τ (w(n)) is a cyclic permutation of w(n−1), stopping after m steps when either |w(m)| = 2 or
in
the prefix power r0 of w(m) in ω(m) is 1. We shall show that r0 > 1 and |w(m)| = 2, from which
it follows that w(m) is 01 or 10 since w(m) is primitive, and hence w is a cyclic permutation
| of τ | ◦···◦τ | (01). |     |     |     |     |     |     |     |     |     |     |     |
| ---- | ------ | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|      | i1     | im    |     |     |     |     |     |     |     |     |     |     |     |
Write (w(m))∞ for the infinite periodic word w(m)w(m)w(m).... The longest common prefix
(w(m))r0,
shared by (w(m))∞ and ω(m) is so by Lemma 2.4 the longest common prefix of
((w(m))∞)
|     |     |     |     |     | τ ◦···◦τ |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     | i1       |     | im  |     |     |     |     |     |     |
and
|     |     |     |     |     | τ   | ◦···◦τ | (ω(m)) |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ------ | ------ | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     | i1  |        | im     |     |     |     |     |     |     |
has length
|     |     |        | ((w(m))r0)|+|τ |     |        |     |         |     |     |        | ((w(m))r0+1)|, |     |     |
| --- | --- | ------ | -------------- | --- | ------ | --- | ------- | --- | --- | ------ | -------------- | --- | --- |
|     | |τ  | ◦···◦τ |                |     | ◦···◦τ |     | (01)|−2 | <   | |τ  | ◦···◦τ |                |     |     |
|     | i1  | im     |                |     | i1     |     | im      |     | i1  |        | im             |     |     |

14 V. BERTHE´, C. HOLTON, AND L.Q. ZAMBONI
since w(m) must contain both a 0 and a 1, by primitivity of w(m) and |w(m)| > 1 in view of
Lemma 3.1.
On the other hand,
Tb1 ◦τ ◦···◦Tbm ◦τ ((w(m))∞)
i1 im
and
Tb1 ◦τ ◦···◦Tbm ◦τ (ω(m))
i1 im
have wr as their longest common prefix and thus
τ ◦···◦τ ((w(m))∞)
i1 im
and
τ ◦···◦τ (ω(m))
i1 im
have a common prefix of length ≥ r|w|. Putting these inequalities together we have
|τ ◦···◦τ ((w(m))r0+1)| > r|τ ◦···◦τ (w(m))|
i1 im i1 im
from which we may deduce that br0c ≥ brc−1 and if r or r0 is an integer then r0 > r −1.
Thus r0 > 1 and hence |w(m)| = 2 as claimed. This shows that ω(m) begins in 01 or 10 to
power r0 > brc−1.
Let us now examine m more closely. We know that ω(m) begins in 010 or 101; indeed
w(m) = 01 or 10 and r0 > 1. By symmetry we need only to consider the former possibility.
Case 1: i = 0. Since ω(m) begins in 01, then b = 0 and ω(m+1) must begin in 1.
m+1 m+1
If i = 0 then this means b = 1, i.e., m is one of the numbers s − c − 1, where
m+2 m+2 k k
0 < c < a . Otherwise i = 1 and m is one of the s −1.
k k m+2 k
Case 2: i = 1. Then b = 1 and ω(m+1) begins in 00, which means i = 0, and hence
m+1 m+1 m+2
m is one of the s −1.
k
From the first case we see that if m is one of the numbers s −c −1 (0 < c < a ) then
k k k k
ω(m) = τ ◦T ◦τ (ω(m+2)) and ω(m+2) begins in 1, and thus in 10 since 11 does not occur as a
0 0
factor in ω(m+2) (one has i = 0), which is enough to guarantee that ω(m) begins in 0100,
m+2
i.e., r0 = 3/2. This cannot happen if r ≥ 3, since br0c ≥ brc−1. (cid:3)
Now that we know where prefix powers r ≥ 2 in ω come from we can compute them exactly.
Proposition 3.3. Let w and r be as in Proposition 3.2 and let m, ω(m), and w(m) be as in
its proof. Assume that r is the largest power of w which is a prefix of ω. Then

1 +
Pk
j=
+
1
1(aj−cj)qj−1
if m = s −1
r = a k+2 =c k+2 q k k
1+
Pk
j=1
(aj−cj)qj−1
if m = s −c −1 with 0 < c < a
q −c q k k k k
k k k−1
where 1 is 1 if a = c and 0 otherwise.
a =c k+2 k+2
k+2 k+2
Conversely, for each k, ω begins in a cyclic permutation of τa1 ◦τa2 ◦···◦τa k (01) with
0 1 k−1
prefix power 1 +
Pk
j=
+
1
1(aj−cj)qj−1
and for each k such that 0 < c < a , ω begins in a
a k+2 =c k+2 q k k k
cyclic permutation of the word τa1◦τa2◦···◦τa k −c k −1(01) with prefix power 1+ Pk j=1 (aj−cj)qj−1.
0 1 k−1 q −c q
k k k−1
Before proving the proposition let us state a lemma closely related to Lemma 2.6 to be
used in the calculation. It is proved easily by induction.

INITIAL POWERS OF STURMIAN SEQUENCES 15
Lemma 3.4. Let k > 0 and set i = k mod 2. Then
k
(cid:12) (cid:12)τa1 ◦τa2 ◦···◦τa k (i¯ı) (cid:12) (cid:12) = q +q = 2+ X a q ,
0 1 k−1 k k−1 j j−1
j=1
(cid:12) (cid:12)τa1 ◦τa2 ◦···◦τa k (i) (cid:12) (cid:12) = q ,
0 1 k−1 k
k
(cid:12) (cid:12)Tc1 ◦τa1 ◦···◦Tc k ◦τa k (i) (cid:12) (cid:12) = q − X c q ,
0 k−1 k j j−1
j=1
k
(cid:12) (cid:12)Tc1 ◦τa1 ◦···◦Tc k ◦τa k (i¯ı) (cid:12) (cid:12) = 2+ X (a −c )q .
0 k−1 j j j−1
j=1
Proof of Proposition 3.3. First suppose m = s − 1. Set i = k mod 2. The sequence ω(s k )
k
begins in i1ak+2=ck+2 +a k+1 −c k+1¯ı. Indeed, ω(s k ) = Tc k+1 ◦ τ
i
a k+1ω(s k+1 ); if a
k+2
6= c
k+2
, then
ω(s k+1 ) begins in¯ı and ω(s k ) begins in ia k+1 −c k+1¯ı; if a = c , ω(s k+1 ) begins in i¯ı and since
k+2 k+2
c = 0, ω(s k ) begins in i1+a k+1¯ı. The longest common prefix of
k+1
ω = Tc1 ◦τa1 ◦···◦Tc k ◦τa k (ω(s k ))
0 k−1
and
Tc1 ◦τa1 ◦···◦Tc k ◦τa k (i∞)
0 k−1
has the following length from Lemma 2.4:
(cid:12) (cid:12)Tc1 ◦τa1 ◦···◦Tc k ◦τa k (i1ak+2=ck+2 +a k+1 −c k+1) (cid:12) (cid:12)+ (cid:12) (cid:12)τa1 ◦τa2 ◦···◦τa k (i¯ı) (cid:12) (cid:12)−2
0 k−1 0 1 k−1
= (cid:0) 1 +a −c −1 (cid:1)(cid:12) (cid:12)τa1 ◦τa2 ◦···◦τa k (i) (cid:12) (cid:12)
a k+2 =c k+2 k+1 k+1 0 1 k−1
+|Tc1 ◦τa1 ◦···◦Tc k ◦τa k (i)|+ (cid:12) (cid:12)τa1 ◦···◦τa k (i¯ı) (cid:12) (cid:12)−2
0 k−1 0 k−1
= (cid:0) 1 +a −c ) (cid:1)(cid:12) (cid:12)τa1 ◦τa2 ◦···◦τa k (i) (cid:12) (cid:12)
a k+2 =c k+2 k+1 k+1 0 1 k−1
+ (cid:12) (cid:12)Tc1 ◦τa1 ◦···◦Tc k ◦τa k (i¯ı) (cid:12) (cid:12)−2
0 k−1
k
X
= (a −c )q +(1 +a −c )q
j j j−1 a =c k+1 k+1 k
k+2 k+2
j=1
k+1
X
= (a −c )q +q (1 ).
j j j−1 k a =c
k+2 k+2
j=1
Thus ω begins in a cyclic permutation of τa1 ◦τa2 ◦···◦τa k (i) to power
0 1 k−1
Pk+1(a
−c )q +q 1
Pk+1(a
−c )q
j=1 j j j−1 k a k+2 =c k+2 = 1 + j=1 j j j−1 .
(cid:12) (cid:12)τ 0 a1 ◦τ 1 a2 ◦···◦τ k a − k 1 (i) (cid:12) (cid:12) a k+2 =c k+2 q k
Since τ (i) =¯ıi, this power is exactly the value of r.
k−1
Next we consider the case m = s −c −1 with 0 < c < a . Again, set i = k mod 2. From
k k k k
ω = τa1−c1 ◦(T ◦τ )c1 ◦τa2−c2 ◦(T ◦τ )c2 ◦···◦τa k −c k ◦(T ◦τ )c k(ω(s k )),
0 0 1 1 k−1 k−1
it is easy to see that ω(s k −c k ) begins in i¯ı. Indeed, since c 6= 0, then c 6= a , and ω(s k )
k k+1 k+1
begins in i, which gives ω(s k −c k ) = (T ◦τ )c k(ω(s k )) begins in i, and then in i¯ı, since ii does
k−1

16 V. BERTHE´, C. HOLTON, AND L.Q. ZAMBONI
not occur in ω(s k −c k ). We thus deduce that the longest common prefix of
ω = Tc1 ◦τa1 ◦···◦Tc k−1 ◦τ a k−1 ◦τa k −c k(ω(s k −c k ))
0 k−2 k−1
and
Tc1 ◦τa1 ◦···◦Tc k−1 ◦τ a k−1 ◦τa k −c k(i∞)
0 k−2 k−1
has length
(cid:12) (cid:12)Tc1 ◦τa1 ◦···◦Tc k−1 ◦τ a k−1 ◦τa k −c k(i) (cid:12) (cid:12)
0 k−2 k−1
+ (cid:12) (cid:12)τa1 ◦τa2 ◦···◦τ a k−1 ◦τa k −c k(i¯ı) (cid:12) (cid:12)−2
0 1 k−2 k−1
= (cid:12) (cid:12)Tc1 ◦τa1 ◦···◦Tc k−1 ◦τ a k−1(¯ıa k −c ki) (cid:12) (cid:12)+ (cid:12) (cid:12)τa1 ◦τa2 ◦···◦τ a k−1(¯ı) (cid:12) (cid:12)
0 k−2 0 1 k−2
+ (cid:12) (cid:12)τa1 ◦τa2 ◦···◦τ a k−1 ◦τa k −c k(i) (cid:12) (cid:12)−2
0 1 k−2 k−1
= (cid:12) (cid:12)Tc1 ◦τa1 ◦···◦Tc k−1 ◦τ a k−1(i¯ı) (cid:12) (cid:12)+(a −c ) (cid:12) (cid:12)τa1 ◦τa2 ◦···◦τ a k−1(¯ı) (cid:12) (cid:12)
0 k−2 k k 0 1 k−2
+ (cid:12) (cid:12)τa1 ◦τa2 ◦···◦τ a k−1 ◦τa k −c k(i) (cid:12) (cid:12)−2
0 1 k−2 k−1
k−1
= X (a −c )q +(a −c )q + (cid:12) (cid:12)τa1 ◦τa2 ◦···◦τ a k−1 ◦τa k −c k(i) (cid:12) (cid:12)
j j j−1 k k k−1 0 1 k−2 k−1
j=1
k
= X (a −c )q + (cid:12) (cid:12)τa1 ◦τa2 ◦···◦τ a k−1 ◦τa k −c k(i) (cid:12) (cid:12).
j j j−1 0 1 k−2 k−1
j=1
We also have
(cid:12) (cid:12)τa1 ◦τa2 ◦···◦τ a k−1 ◦τa k −c k(i) (cid:12) (cid:12) = q −c q
0 1 k−2 k−1 k k k−1
and thus ω begins in a cyclic permutation of τa1 ◦τa2 ◦···◦τ a k−1 ◦τa k −c k(i) to power
0 1 k−2 k−1
Pk
(a −c )q
1+ j=1 j j j−1 .
q −c q
k k k−1
As in the first case, this is exactly the value of r.
To prove the “conversely” part of the proposition, simply note that the formulas for the
lengths above do not depend on r or m at all. (cid:3)
Corollary 3.5.
Pk+1(a
−c )q
Pk
(a −c )q
!
j=1 j j j−1 j=1 j j j−1
ice(ω) = limsupmax ,1+ .
q q −c q
k→∞ k k k k−1
Proof. Set x(k) = 1 +
Pk
j=
+
1
1(aj−cj)qj−1
and y(k) = 1+
Pk
j=1
(aj−cj)qj−1.
One has from
a k+2 =c k+2 q k q k −c k q k−1
Proposition 3.3,
ice(ω) = max(limsupx(k), limsup y(k)).
k→∞ k→∞, 0<c <a
k k
Observe that
• If c = a then y(k) = x(k −2). Thus, if c = a then x(k) = y(k +2).
k k k+2 k+2
• If c = 0 and c = a then y(k) < y(k +1) = x(k −1).
k k+1 k+1
• If c = 0 and c < a then y(k) ≤ x(k).
k k+1 k+1
The conclusion follows from these observations. (cid:3)

|                |     |        | INITIAL       | POWERS |         | OF STURMIAN |     | SEQUENCES  |     |     | 17  |
| -------------- | --- | ------ | ------------- | ------ | ------- | ----------- | --- | ---------- | --- | --- | --- |
|                |     | 4.     | ice for       | some   | special | Sturmian    |     | sequences. |     |     |     |
| 4.1. Notation. |     | In all | that follows, |        |         |             |     |            |     |     |     |
Pk+1(a
−c )q
|     |     |     |      |     |            | j=1 | j   | j   | j−1 |     |     |
| --- | --- | --- | ---- | --- | ---------- | --- | --- | --- | --- | --- | --- |
|     |     |     | x(k) | = 1 |            | +   |     |     | ,   |     |     |
|     |     |     |      | a   | k+2 =c k+2 |     | q   |     |     |     |     |
k
Pk+1(a
−c )q
|     |     |     |       |     | j=1 | j j j−1 |     |     |     |     |     |
| --- | --- | --- | ----- | --- | --- | ------- | --- | --- | --- | --- | --- |
|     |     |     | x0(k) | =   |     |         | ,   |     |     |     |     |
q
k
|     |     |     |      |      | Pk  | (a −c   | )q    |     |     |     |     |
| --- | --- | --- | ---- | ---- | --- | ------- | ----- | --- | --- | --- | --- |
|     |     |     |      |      |     | j       | j j−1 |     |     |     |     |
|     |     |     | y(k) | = 1+ | j=1 |         |       | .   |     |     |     |
|     |     |     |      |      |     | q −c q  |       |     |     |     |     |
|     |     |     |      |      |     | k k k−1 |       |     |     |     |     |
One has
limsupmax(x0(k),y(k)).
|     |     | ice(ω) | = limsupmax(x(k),y(k)) |     |     | =   |     |     |     |     |     |
| --- | --- | ------ | ---------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |        | k→∞                    |     |     |     | k→∞ |     |     |     |     |
4.2. Characteristic sequence. Recall that the characteristic sequence ω of slope α is the
sequence obtained by setting all of the c equal to 0. We prove now Theorem 1.2 that we
j
recall below.
Theorem 1.2 Let ω be the characteristic Sturmian sequence of slope α. Then
|     |     |     |     | ind∗(α) |     | = 1+ice(ω). |     |     |     |     |     |
| --- | --- | --- | --- | ------- | --- | ----------- | --- | --- | --- | --- | --- |
Proof. We can easily compute ice(ω) for such sequences from Corollary 3.5:
|     |     |        |             |     |  Pk+1a |       |     | Pk  |       | !   |     |
| --- | --- | ------ | ----------- | --- | ------ | ----- | --- | --- | ----- | --- | --- |
|     |     |        |             |     |        | q     |     |     | a q   |     |     |
|     |     |        |             |     |        | j=1 j | j−1 |     | j=1 j | j−1 |     |
|     |     | ice(ω) | = limsupmax |     |        |       | ,1+ |     |       |     |     |
|     |     |        |             |     |        | q     |     |     | q     |     |     |
|     |     |        |             | k→∞ |        | k     |     |     | k     |     |     |
Pk+1a
q
|     |     |     |          |     | j=1 | j j−1 |     |     |     |     |     |
| --- | --- | --- | -------- | --- | --- | ----- | --- | --- | --- | --- | --- |
|     |     |     | = limsup |     |     |       |     |     |     |     |     |
q
|     |     |     |          | k→∞ |     | k   |     |     |     |     |     |
| --- | --- | --- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |          | q   | +q  | −2  |     |     |     |     |     |
|     |     |     | = limsup |     | k+1 | k   |     |     |     |     |     |
q
|     |     |     |     | k→∞ |     | k   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
q
k+1
|     |     |     | = limsup1+ |     |     |     |     |     |     |     |     |
| --- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
q
|     |     |     |              | k→∞ |     | k         |     |     |     |     |     |
| --- | --- | --- | ------------ | --- | --- | --------- | --- | --- | --- | --- | --- |
|     |     |     | = 1+limsup[a |     |     | ;a ,...,a | ]   |     |     |     |     |
|     |     |     |              |     | k+1 | k         | 1   |     |     |     |     |
k→∞
ind∗(α)−1.
=
(cid:3)
This quantity is finite if and only if the a are bounded. One has ice(ω) ≤ 3 if and only
k
if all but finitely many of the a are equal to 1, in which case α ∈ Q(θ) and ice(ω) = 1+θ.
k
We can recover the shift invariance of ice off the orbit of ω as follows. Let ω(−α) be the
Sturmian sequence of slope α coding the orbit of −α under under R , and let ω(1−α) be
α
˜
the Sturmian sequence of slope α coding the orbit of 1−α under R . These sequences are
α
| the two shift | preimages |     | of the | characteristic |     | sequence | ω,     | i.e., |     |     |     |
| ------------- | --------- | --- | ------ | -------------- | --- | -------- | ------ | ----- | --- | --- | --- |
|               |           |     | ω(−α)  | = 0ω           |     | and      | ω(1−α) | =     | 1ω. |     |     |

| 18  |     |     |     | V. BERTHE´, | C.  | HOLTON, | AND | L.Q. ZAMBONI |     |     |     |     |
| --- | --- | --- | --- | ----------- | --- | ------- | --- | ------------ | --- | --- | --- | --- |
Since σ(0a 0a ...) = σ(a 0a 0...) = 0000··· = Ψ(ω), it follows from Proposition 2.8 that
|     | 2   | 4        |     | 1 3   |     |     |     |           |     |     |          |     |
| --- | --- | -------- | --- | ----- | --- | --- | --- | --------- | --- | --- | -------- | --- |
|     |     | Ψ(ω(−α)) | =   | 0a 0a | ... | and |     | Ψ(ω(1−α)) |     | = a | 0a 0.... |     |
|     |     |          |     | 2     | 4   |     |     |           |     | 1   | 3        |     |
Corollary 3.5 shows that for c ∈ K , ice(Ψ−1(c)) depends only on the tail of c, which is
α
by definition the same as that of σ(c) unless c ∈ {a 0a 0...,0a 0a ...}. Thus ice = ice◦T
|     |     |     |     |     |     |     |     | 1 3 |     | 2 4 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
on X \{ω(−α),ω(1−α)}.
α
By Corollary 3.5, one checks that for ω(−α), x0(2k) ≥ x0(2k +1) and y(2k) ≥ y(2k +1)
| for all | k, and |     |     |     |     |     |     |     |      |           |              |     |
| ------- | ------ | --- | --- | --- | --- | --- | --- | --- | ---- | --------- | ------------ | --- |
|         |        |     |     |     |     |     |     | P2  | k+ 1 | ajqj−1,1+ | P2 k ajqj−1) |     |
limsup max(x0(2k),y(2k)) = = limsup max( j= 1, odd j= 1,odd =
|     | k→∞ |     |     |     |     |        | k→∞ |         |      |        |        |     |
| --- | --- | --- | --- | --- | --- | ------ | --- | ------- | ---- | ------ | ------ | --- |
|     |     |     |     |     |     |        |     |         | q 2k |        | q 2k−2 |     |
|     |     |     |     |     |     |        |     | max(q   |      | q      |        |     |
|     |     |     |     |     | =   | limsup |     | 2k+1,1+ |      | 2k−1), |        |     |
|     |     |     |     |     |     |        | k→∞ | q       |      | q      |        |     |
|     |     |     |     |     |     |        |     |         | 2k   | 2k−2   |        |     |
hence
|     |     |            |     |               |     |      |     | q         |      |     | q       |     |
| --- | --- | ---------- | --- | ------------- | --- | ---- | --- | --------- | ---- | --- | ------- | --- |
|     |     | ice(ω(−α)) |     | = limsupmax(a |     |      | +   | 2k−1 ,1+a |      | +   | 2k−3 ), |     |
|     |     |            |     |               |     | 2k+1 |     |           | 2k−1 |     |         |     |
|     |     |            |     |               |     |      |     | q         |      |     | q       |     |
|     |     |            |     | k→∞           |     |      |     | 2k        |      |     | 2k−2    |     |
and similarly
|     |     |             |     |               |     |     |      | q    |      |     | q       |     |
| --- | --- | ----------- | --- | ------------- | --- | --- | ---- | ---- | ---- | --- | ------- | --- |
|     |     | ice(ω(1−α)) |     | = limsupmax(a |     |     |      | + 2k | ,1+a | +   | 2k−2 ). |     |
|     |     |             |     |               |     |     | 2k+2 |      |      | 2k  |         |     |
|     |     |             |     |               |     |     |      | q    |      |     | q       |     |
|     |     |             |     |               | k→∞ |     |      | 2k+1 |      |     | 2k−1    |     |
This implies ice(ω(−α)) ≤ ice(ω) and ice(ω(1−α)) ≤ ice(ω). One may have equality as in
the Fibonacci case (α = θ = [1;1,1,...]), as well as a strict inequality as, for instance, for
α = [0;3,1,3,1,...].
4.3. The “keep one” sequence. The aim of this section is to prove that there exists a
Sturmian sequence of slope α with very little repetition at the beginning, even if α has
unbounded partial quotients (and thus X has arbitrarily large powers in its language).
α
Proposition 4.1. For every irrational slope α there exists a Sturmian sequence ω ∈ X
α
| such that | ice(ω) | ≤ 1+θ. |     |     |     |     |     |     |     |     |     |     |
| --------- | ------ | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Proof. This is a special case of (3) of Proposition 2.1, but we find it interesting to specifically
give the S-adic expansion of such a point ω. Set c = a −1 for all k and let ω ∈ X be the
|     |     |     |     |     |     |     | k   | k   |     |     | α   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
corresponding Sturmian sequence. We claim that ice(ω) ≤ θ+1. By Corollary 3.5,
|     |     |     |     |     |     |  Pk+1q |     |     | Pk  |     | !   |     |
| --- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- | --- | --- |
q
|     |     |        |     |           |     | j=1 | j−1 |     | j=1 | j−1 |     |     |
| --- | --- | ------ | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     | ice(ω) | =   | limsupmax |     |     |     | ,1+ |     |     |     |     |
|     |     |        |     |           |     |     | q   | q   | +q  |     |     |     |
|     |     |        |     | k→∞       |     |     | k   |     | k−1 | k−2 |     |     |
|     |     |        |     |           |     |     | Pk  |     | Pk  |     | !   |     |
|     |     |        |     |           |     |     |     | q   |     | q   |     |     |
|     |     |        |     |           |     |     | j=1 | j−1 |     | j=1 | j−1 |     |
|     |     |        | =   | limsupmax |     | 1+  |     | ,1+ |     |     |     |     |
|     |     |        |     |           |     |     | q   |     | q   | +q  |     |     |
|     |     |        |     | k→∞       |     |     |     | k   | k−1 |     | k−2 |     |
Pk
q
|     |     |     |     |          |     | j=1 | j−1 |     |     |     |     |     |
| --- | --- | --- | --- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     | =   | 1+limsup |     |     |     | .   |     |     |     |     |
q +q
|          |       |               |     | k→∞        |             | k−1 | k−2 |           |     |     |     |         |
| -------- | ----- | ------------- | --- | ---------- | ----------- | --- | --- | --------- | --- | --- | --- | ------- |
| Our next | lemma | completes     |     | the proof. |             |     |     |           |     |     |     | (cid:3) |
| Lemma    | 4.2.  | The continued |     | fraction   | convergents |     |     | q satisfy |     |     |     |         |
j
Pk
q
|     |     |     |     |     |     | j=1 | j−1 < | θ.  |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- |
q +q
|     |     |     |     |     |     | k−1 | k−2 |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

INITIAL POWERS OF STURMIAN SEQUENCES 19
Proof. Our proof is far from elegant and requires consideration of several cases. Let f be
n
the Fibonacci sequence f = 0,f = 1 and f = f + f . Also, set a0 = a + 1 and
0 1 n+1 n n−1 1 1
a0 = a for n ≥ 2.
n n
If all of the a0, j = 1,...,k −1, are equal to 1 then q = f for 0 ≤ j ≤ k and
j j j+1
Pk
q f −1
j=1 j−1 k+2
= < θ,
q +q f
k−1 k−2 k+1
since f /f is one of the continued fraction convergents for θ.
k+2 k+1
Otherwise we let ‘ ∈ {1,2,...,k − 2} be the greatest index for which a0 6= 1, or we set
‘
‘ = 1 if a0 = ··· = a0 = 1 (and thus a0 > 1). We have
1 k−2 k−1
q = f q +f q for ‘ ≤ r ≤ k −2,
r r−‘+1 ‘ r−‘ ‘−1
and from the recursive definitions,
Pk
j=1
qj−1
=
(f
k−‘+2
−1)q
‘
+(f
k−‘+1
−1)q
‘−1
+(a0
k−1
−1)q
k−2
+P‘
j=1
qj−1
q +q f q +f q +(a0 −1)q
k−1 k−2 k−‘+1 ‘ k−‘ ‘−1 k−1 k−2
=
(f
k−‘+2
−1+(a0
k−1
−1)f
k−‘−1
)q
‘
+(f
k−‘+1
+(a0
k−1
−1)f
k−‘−2
)q
‘−1
+P‘
j
−
=
1
1
qj−1
(f +(a0 −1)f )q +(f +(a0 −1)f )q
k−‘+1 k−1 k−‘−1 ‘ k−‘ k−1 k−‘−2 ‘−1
=
(f
k−‘+2
+(a0
k−1
−1)f
k−‘−1
)q
‘
+(f
k−‘+1
−a0
‘
+(a0
k−1
−1)f
k−‘−2
)q
‘−1
+P‘
j
−
=
2
1
qj−1
(f +(a0 −1)f )q +(f +(a0 −1)f )q
k−‘+1 k−1 k−‘−1 ‘ k−‘ k−1 k−‘−2 ‘−1
(f +(a0 −1)f )q +(f −(a0 −1)+(a0 −1)f )q
≤ k−‘+2 k−1 k−‘−1 ‘ k−‘+1 ‘ k−1 k−‘−2 ‘−1 ,
(f +(a0 −1)f )q +(f +(a0 −1)f )q
k−‘+1 k−1 k−‘−1 ‘ k−‘ k−1 k−‘−2 ‘−1
since q +···+q < q . We shall use the fact that a+b is between a and b for any positive
0 ‘−3 ‘−1 c+d c d
real numbers a,b,c,d.
If a0 > 1 then, since fn+1+m < θ for any positive integers m,n,
k−1 fn+m
f +(a0 −1)f
k−‘+2 k−1 k−‘−1 < θ
f +(a0 −1)f
k−‘+1 k−1 k−‘−1
and
f −(a0 −1)+(a0 −1)f
k−‘+1 ‘ k−1 k−‘−2 < θ,
f +(a0 −1)f
k−‘ k−1 k−‘−2
and the desired inequality follows.
We are left to consider the possibility that a0 = 1 and a0 > 1. The inequality above
k−1 ‘
simplifies to
Pk
q f q +(f −(a0 −1))q
j=1 j−1 ≤ k−‘+2 ‘ k−‘+1 ‘ ‘−1 .
q +q f q +f q
k−1 k−2 k−‘+1 ‘ k−‘ ‘−1
If k −‘ is even then f k−‘+2 < θ and f k−‘+1 −(a0 ‘ −1) ≤ f k−‘+1 −1 < θ, and the desired inequality
f f f
k−‘+1 k−‘ k−‘
follows. Incasek−‘isodd,wehavek−‘ ≥ 3and f k−‘+1 < θ.Since(a0−1)q > a0 ‘ −1 q ≥ 1q ,
f ‘ ‘−1 a0+1 ‘ 3 ‘
k−‘ ‘
we have
Pk
q (f − 1)q +f q
j=1 j−1 ≤ k−‘+2 3 ‘ k−‘+1 ‘−1
q +q f q +f q
k−1 k−2 k−‘+1 ‘ k−‘ ‘−1
and the observation that fn−1 3 < θ for n ≥ 5 completes the proof. (cid:3)
fn−1

| 20  |     |     |     |     | V. BERTHE´, |     | C. HOLTON, | AND | L.Q. | ZAMBONI |     |     |
| --- | --- | --- | --- | --- | ----------- | --- | ---------- | --- | ---- | ------- | --- | --- |
Remarks. By Proposition 3.3, all prefix powers r ≥ 2 in the “keep one” Sturmian sequence
| of  | slope | α are | of the | form |     |     |     |       |     |     |     |     |
| --- | ----- | ----- | ------ | ---- | --- | --- | --- | ----- | --- | --- | --- | --- |
|     |       |       |        |      | Pk  |     |     |       | Pk  |     |     |     |
|     |       |       |        |      |     | q   |     |       |     | q   |     |     |
|     |       |       |        |      |     | j−1 |     |       |     |     | j−1 |     |
|     |       |       |        |      | 1+  | j=1 |     | or 1+ |     | j=1 | .   |     |
|     |       |       |        |      |     | q   |     |       | q   | +q  |     |     |
|     |       |       |        |      |     | k   |     |       | k−1 |     | k−2 |     |
We have q ≥ q +q for k ≥ 2 and thus, by Lemma 4.2, the Sturmian sequence obtained
|     |     | k   | k−1 | k−2 |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
this way begins in no 1+θ power at all. It is easy to see from the proof of Lemma 4.2 that
Pk
qj−1
limsup 1 + j=1 ≤ 1 + θ with equality if and only if (a ) has arbitrarily long
|     |     | k→∞ | q   | +q  |     |     |     |     |     |     | k k≥1 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- |
|     |     |     | k−1 | k−2 |     |     |     |     |     |     |       |     |
strings of consecutive ones. Thus, ice(“keep one”) ≤ 1+θ. One can show that equality holds
in this last expression if and only if every sequence of slope α has ice ≥ 1+θ.
4.4. The Fibonacci case. We prove some characteristic properties of the Fibonacci Stur-
mian shift X = X , which we henceforth denote by X . Let us recall that according to
|     |     |     | 1   | θ−1 |     |     |     |     |     | θ   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
θ
the results of Section 4.2, the function ice is shift invariant on X , and ice(ω) = 1+θ if ω
θ
belongs to the Z-orbit of the characteristic sequence. The first statement of the following
| proposition |     | also | occurs | in  | [9]. |     |     |     |     |     |     |     |
| ----------- | --- | ---- | ------ | --- | ---- | --- | --- | --- | --- | --- | --- | --- |
Proposition 4.3. Every ω in the Fibonacci shift X begins in arbitrarily large cubes except
θ
those ω in the shift orbit of the characteristic sequence. Furthermore, suppose ω ∈ X is
θ
not in the shift orbit of the characteristic sequence. Then ice(ω) = 2+θ if and only if the
Ostrowski expansion (c ) of ω contains arbitrarily long strings of consecutive 0s.
|     |     |     |     | k   | k≥1 |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Proof. Here we have a = 0 and a = 1 for all j ≥ 2. Observe that for ω ∈ X ,
|     |     |     |     | 1   |     | j      |     |             |     |     |     | θ   |
| --- | --- | --- | --- | --- | --- | ------ | --- | ----------- | --- | --- | --- | --- |
|     |     |     |     |     |     | ice(ω) | =   | limsupy(k). |     |     |     |     |
k→∞
| Indeed, |     | this is | an immediate |       | consequence |        | of     | the following: |          |        |      |     |
| ------- | --- | ------- | ------------ | ----- | ----------- | ------ | ------ | -------------- | -------- | ------ | ---- | --- |
|         | •   | if a    | = c          | = 1,  | then        | c =    | 0, and | y(k) =         | x0(k)+1; |        |      |     |
|         |     | k+1     | k+1          |       |             | k      |        |                |          |        |      |     |
|         | •   | if c    | = c          | = 0,  | then y(k)   | =      | x0(k); |                |          |        |      |     |
|         |     | k+1     | k            |       |             |        |        |                |          |        |      |     |
|         | •   | if c    | = 0          | and c | = 1,        | then c | = 0,   | and y(k)       | =        | 1+x0(k | −2). |     |
|         |     | k+1     |              | k     |             |        | k−1    |                |          |        |      |     |
Let ω be a Sturmian sequence of slope θ, with Ostrowski expansion (c ) , not belonging
k k≥1
totheshiftorbitofthecharacteristicsequence. Thatis,(c ) endswithneither0101010···
k k≥1
nor 00000···.
The pattern 001 must appear infinitely often in the sequence (c ) . Consider an integer
k k≥1
| k   | for which | (c  | ,c  | ,c   | ) = (0,0,1). |     | We have |            |     |     |     |     |
| --- | --------- | --- | --- | ---- | ------------ | --- | ------- | ---------- | --- | --- | --- | --- |
|     |           |     | k−2 | k−1  | k            |     |         |            |     |     |     |     |
|     |           |     |     |      |              | q   | +q      | + Pk−3(1−c |     | )q  |     |     |
|     |           |     |     |      |              | k−2 |         | k−3        |     | j   | j−1 |     |
|     |           |     |     | y(k) | =            | 1+  |         |            | j=2 |     | .   |     |
q
k−2
| One | easily | proves | by  | induction |     | that for | any | positive | integer | ‘,  |     |     |
| --- | ------ | ------ | --- | --------- | --- | -------- | --- | -------- | ------- | --- | --- | --- |
‘
X
|     |     |     |     |     |     | (1−c | )q  | ≥ q | −1, |     |     |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |      | j   | j−1 | ‘−1 |     |     |     |
j=2
with equality if and only if c ≡ ‘−i+1 mod 2, for j = 0,1,...,‘−1. Thus, if k is large
‘−i
)k−3
enough that (c contains two consecutive 0s, the prefix of ω of length q has prefix
|     |     |     | j j=1 |     |     |     |     |     |     |     |     | k−2 |
| --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
power
q +q
|     |     |     |     |     |     | y(k) | ≥ 2+ | k−3 | k−4 = | 3.  |     |     |
| --- | --- | --- | --- | --- | --- | ---- | ---- | --- | ----- | --- | --- | --- |
q
k−2

|          |     |        | INITIAL   |       | POWERS | OF   | STURMIAN | SEQUENCES |     | 21  |
| -------- | --- | ------ | --------- | ----- | ------ | ---- | -------- | --------- | --- | --- |
| Consider |     | now an | arbitrary | index | k.     | If c | = 0 then |           |     |     |
k
Pk−1(1−c
)q
|     |     |     |     |      |     |     | j=2 | j   | j−1 |     |
| --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
|     |     |     |     | y(k) | =   | 1+  |     |     |     |     |
q
k
Pk−1q
|     |     |     |     |     |     |     | j=2 | j−1 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     | ≤   | 1+  |     |     |     |     |
q
k
|     |     |     |     |     |     |     | q −2 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- |
k+1
|     |     |     |     |     | =   | 1+  |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
q
k
|     |      |          |     |     | <   | 1+θ, |     |     |     |     |
| --- | ---- | -------- | --- | --- | --- | ---- | --- | --- | --- | --- |
| and | if c | = 1 then |     |     |     |      |     |     |     |     |
k
Pk−2(1−c
)q
|     |     |     |     |      |     |     | j=2 | j j−1 |     |     |
| --- | --- | --- | --- | ---- | --- | --- | --- | ----- | --- | --- |
|     |     |     |     | y(k) | =   | 2+  |     |       |     |     |
q
k−2
Pk−2c
|     |     |     |     |     |     | q   | −   |       | q   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- |
|     |     |     |     |     |     |     | k−1 | j=2 j | j−1 |     |
|     |     |     |     |     | =   | 2+  |     |       | .   |     |
q
k−2
Since q k−1 → θ as k → ∞, we see that ice(ω) = 2+θ if and only if (c ) contains arbitrarily
k k≥1
|     | q k− 2 |     |     |     |     |     |     |     |     |     |
| --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
long str in gs of consecutive 0s and infinitely many 1s. (cid:3)
|     |     |     |     |     | Smallest |     | prefix | powers. |     |     |
| --- | --- | --- | --- | --- | -------- | --- | ------ | ------- | --- | --- |
5.
Now we turn our attention to minimizing ice over X and proving Theorem 1.1, which we
α
recall below.
Theorem 1.1 Let α = [0;a ,a ,a ,...] be an irrational number and X be the set of all
|     |     |     |     | 1   | 2 3 |     |     |     | α   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Sturmian sequences of slope α. Then there is a Sturmian sequence ω ∈ X with ice(ω) = 2
α
if and only if for each pair of positive integers (s,t) with s > 1 there are only finitely many
| k for | which | (a ,a | ) = (s,t) | or  | (a ,a | ,a  | )   | = (1,1,t). |     |     |
| ----- | ----- | ----- | --------- | --- | ----- | --- | --- | ---------- | --- | --- |
|       |       | k     | k+1       |     | k     | k+1 | k+2 |            |     |     |
We deduce from this theorem that if min(ice(X )) = 2 then α has unbounded partial
α
quotients and only finitely many strings of more than than two consecutive 1s in its sequence
of partial quotients (a ) . The set of α with this property has measure zero, since every
k k≥1
finite sequence of positive integers appears infinitely many times in the sequence of partial
quotients of almost every real number (see for instance [11]). In particular, no Sturmian shift
with a quadratic slope can contain a sequence of ice equal to 2, and by Proposition 2.11,
| there | are | no substitutive | Sturmian |     | sequences |     | ω   | with ice(ω) | = 2. |     |
| ----- | --- | --------------- | -------- | --- | --------- | --- | --- | ----------- | ---- | --- |
5.1. Some first restrictions. Given the partial quotients a of α we must choose the c
|     |     |     |     |     |     |     |     |     | k   | k   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(satisfying the admissibility condition (1)) so as to minimize the limsup in Corollary 3.5. A
| couple | of  | observations | will | help | narrow | the | playing | field: |     |     |
| ------ | --- | ------------ | ---- | ---- | ------ | --- | ------- | ------ | --- | --- |
• If a − c > 2 for infinitely many k then ice(ω) ≥ 3. Indeed if a − c ≥ 3, then
|     |      | k k   |          |       |     |     |     |     | k k |     |
| --- | ---- | ----- | -------- | ----- | --- | --- | --- | --- | --- | --- |
|     |      |       | (a −c )q |       |     |     |     |     |     |     |
|     | x0(k | −1) ≥ | k k      | k−1 ≥ | 3.  |     |     |     |     |     |
q
k−1
• Given a sequence (c ) we can define a new sequence c0 by setting
k
k
(
|     |     |     |     |     | c    | if         | a = | c or a | = c |     |
| --- | --- | --- | --- | --- | ---- | ---------- | --- | ------ | --- | --- |
|     |     |     | c0  | =   | k    |            | k   | k k+1  | k+1 |     |
|     |     |     |     | k   | a −1 | otherwise. |     |        |     |     |
k

22 V. BERTHE´, C. HOLTON, AND L.Q. ZAMBONI
The sequence c0 also satisfies the admissibility condition (1) and determines a Stur-
k
mian sequence of slope α, and the only quantities in the formula of Corollary 3.5
which are increased by substituting the c0 for the c are the ones of the form
k k
y(k) = 1 +
Pk
j=1
(aj−cj)qj−1
where k is an index for which c0 6= c , in which case
q −c q k k
k k k−1
c0 = a −1 > c and
k k k
Pk (a −c0)q Pk (a −c0)q
j=1 j j j−1 j=1 j j j−1
1+ = 1+
q −c0q q +q
k k k−1 k−1 k−2
Pk (a −c0)q
j=1 j j j−1
< 1+
q
k−1
Pk
(a −c )q
j=1 j j j−1
≤
q
k−1
so that ice of the new sequence is no greater than that of the given sequence.
Consequently, in our quest to minimize ice over X we need only consider sequences where
α
for each k
• c ∈ {0,a −1,a },
k k k
• if c = 0 or if c = a , then a = 1.
k k+1 k+1 k
5.2. Special slopes. We describe those slopes α for which X has a sequence with ice
α
equal to 2. First we rule out some of the noncontenders. As before, α = [0;a +1,a ,a ,...],
1 2 3
x(k) = 1 +
Pk
j=
+
1
1(aj−cj)qj−1,
x0(k) =
Pk
j=
+
1
1(aj−cj)qj−1
and y(k) = 1+
Pk
j=1
(aj−cj)qj−1.
a k+2 =c k+2 q k q k q k −c k q k−1
Proposition 5.1. If (s,t) is a pair of integers with s > 1 such that (a ,a ) = (s,t) for
k k+1
infinitely many k then every ω ∈ X has ice(ω) ≥ 2+ 1 .
α 2(s+1)(t+1)+1
Proof. From the results of the previous section, we can restrict ourselves to sequences (c )
k k≥1
which satisfy: for all k, if c = 0 then a = 1. Fix now an index k for which a > 1 (and
k k k
hence c ≥ 1). There are three cases to consider:
k
C1: c = a . Then c = 0. We have
k+2 k+2 k+1
Pk+1(a
−c )q
j=1 j j j−1
y(k +2) = 1+
q
k
a q
k−1 k−2
≥ 1+a +
k+1
q
k
1
≥ 1+a + .
k+1
2a +1
k
C2: c ≤ a −2. We have
k+2 k+2
Pk+1(a
−c )q
j=1 j j j−1
x(k +1) ≥ a −c +
k+2 k+2
q
k+1
a q
k k−1
≥ a −c +
k+2 k+2
q
k+1
1
≥ a −c + .
k+2 k+2
2a +1
k+1

|     |     |     |     | INITIAL |     | POWERS | OF  | STURMIAN |     | SEQUENCES |     |     | 23  |
| --- | --- | --- | --- | ------- | --- | ------ | --- | -------- | --- | --------- | --- | --- | --- |
C3: c = a − 1. Using the fact that c < a , which follows here from the
|     | k+2        |     | k+2  |     |      |         |     |     | k+1 | k+1 |     |     |     |
| --- | ---------- | --- | ---- | --- | ---- | ------- | --- | --- | --- | --- | --- | --- | --- |
|     | hypothesis |     | that | a   | > 1, | we have |     |     |     |     |     |     |     |
k
Pk+1(a
|     |     |     |     |     |     |      | q + |     |     | −c )q |     |     |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | ----- | --- | --- | --- |
|     |     |     |     |     |     |      | k+1 | j=1 | j   | j     | j−1 |     |     |
|     |     |     |     | y(k | +2) | = 1+ |     |     |     |       |     |     |     |
|     |     |     |     |     |     |      |     | q   | +q  |       |     |     |     |
k+1 k
Pk
|     |     |     |     |     |     |     | q +q | +   |     | (a  | −c )q |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | ----- | --- | --- |
|     |     |     |     |     |     |     | k+1  | k   | j=1 | j   | j j−1 |     |     |
≥ 1+
q +q
|     |     |     |     |     |     |     |     |     | k+1 | k   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     | a q |     |     |     |     |     |     |
|     |     |     |     |     |     |     | k−1 | k−2 |     |     |     |     |     |
≥ 2+
|     |     |     |     |     |     |     | q +q |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     | k+1  | k   |     |     |     |     |     |
1
|     |     |     |     |     |     | ≥ 2+ |           |     |       |     | .   |     |     |
| --- | --- | --- | --- | --- | --- | ---- | --------- | --- | ----- | --- | --- | --- | --- |
|     |     |     |     |     |     |      | 2(a +1)(a |     | +1)+1 |     |     |     |     |
|     |     |     |     |     |     |      | k         |     | k+1   |     |     |     |     |
1
In every case, one of x(k+1),y(k+1) and y(k+2) is at least 2+ . The result
|         |      |      |      |     |             |     |      |     |     |     | 2(a +1)(a +1)+1 |     |         |
| ------- | ---- | ---- | ---- | --- | ----------- | --- | ---- | --- | --- | --- | --------------- | --- | ------- |
|         |      |      |      |     |             |     |      |     |     |     | k k+1           |     | (cid:3) |
| follows | from | this | fact | and | Proposition |     | 3.3. |     |     |     |                 |     |         |
Proposition 5.2. If t is an integer such that (a ,a ,a ) = (1,1,t) for infinitely many
|        |       |     |     |     |        |      |     |     | k k+1 | k+2 |     |     |     |
| ------ | ----- | --- | --- | --- | ------ | ---- | --- | --- | ----- | --- | --- | --- | --- |
| k then | every | ω   | ∈ X | has | ice(ω) | ≥ 2+ | 1 . |     |       |     |     |     |     |
α
8t+1
Proof. Fix an index k for which a = a = 1, and set t = a . We can save ourselves
|     |     |     |     |     |     | k   | k+1 |     |     |     | k+2 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
some labor by noting that in our proof of Proposition 5.1 the assumption a > 1 was used
k
only in the third of the three cases, to deduce that c < a ; in the first two cases
|     |     |     |     |     |     |     |     |     |     | k+1 | k+1 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
the same estimates are valid and we see that one of x(k + 1) and y(k + 2) is at least
| 2+1/9 | ≥   | 2+1/(8a |     | +1) | =   | 2+1/(8t+1). |     |     |     |     |     |     |     |
| ----- | --- | ------- | --- | --- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- |
k+2
Inthecasethatc = a wemusthavec < a ;ifwereplacek withk+1inourproof
|     |     |     | k+1 |     | k+1 |     |     | k+2 | k+2 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ofProposition 5.1, we find thatoneofx(k+2) andy(k+3) isatleast2+1/(4(a +1)+1) ≥
k+2
| 2+1/(8a |     | +1) | =   | 2+1/(8t+1). |     |     |     |     |     |     |     |     | (cid:3) |
| ------- | --- | --- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- | ------- |
k+2
5.3. Proof of Theorem 1.1. Finally, we can prove the main theorem.
Proof of Theorem 1.1. One direction follows from the preceding propositions. Let us prove
the converse. Let α be as in the statement of the theorem,that is, for each pair of positive
integers (s,t) with s > 1 there are only finitely many indices k for which
| (3) |     |     |     | (a  | ,a  | ) = (s,t) | or (a | ,a    | ,a  | ) = | (1,1,t). |     |     |
| --- | --- | --- | --- | --- | --- | --------- | ----- | ----- | --- | --- | -------- | --- | --- |
|     |     |     |     | k   | k+1 |           |       | k k+1 |     | k+2 |          |     |     |
We shall define the sequence (c ) and check that the Sturmian sequence it represents
k k≥1
has ice equal to 2. Since ice does not depend on the first values of c , we will define the c for
|     |     |     |     |     |     |     |     |     |     |     | k   |     | k   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
k large enough such that the pattern 111 no longer appears in a ,a ,.... We just require
|     |     |     |     |     |     |     |     |     |     |     | k k+1 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- |
that the first values of (c ) satisfy the admissibility condition (1). Here it is:
|     |     |     |     | k   | k≥1 |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

|     |     |     |     |     | a   | −1  | if a | > 1, | a   | > 1, |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | ---- | --- | ---- | --- | --- | --- |
|     |     |     |     |     |    | k   | k    |      | k−1 |      |     |     |     |

|     |     |     |     |     |  a | −1  | if a | > 1, | a   | = a | = 1, |     |     |
| --- | --- | --- | --- | --- | ---- | --- | ---- | ---- | --- | --- | ---- | --- | --- |
|     |     |     |     |     |     | k   | k    |      | k−1 | k−2 |      |     |     |

|     |     |     |     | c   | = a |     | if a | > 1, | a   | = 1, | a > 1, |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | ---- | --- | ---- | ------ | --- | --- |
|     |     |     |     | k   |     | k   | k    |      | k−1 |      | k−2    |     |     |

|     |     |     |     |     |  0 |     | if a | = 1 and | a   | >   | 1   |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | ------- | --- | --- | --- | --- | --- |
|     |     |     |     |     |   |     | k    |         | k−1 |     |     |     |     |

|     |     |     |     |     |  a |     | if a | = 1 and | a   | =   | 1.  |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | ------- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     | k   | k    |         | k−1 |     |     |     |     |
We verify the admissibility condition: If c = a then either a > 1, a = 1 and a > 1
|      |      |     |     |          |     |     | k          | k     |     |      | k k−1  | k−2 |     |
| ---- | ---- | --- | --- | -------- | --- | --- | ---------- | ----- | --- | ---- | ------ | --- | --- |
| or a | = 1, | a   | = 1 | and thus | a   | >   | 1; in both | cases | we  | have | c = 0. |     |     |
|      | k    | k−1 |     |          |     | k−2 |            |       |     |      | k−1    |     |     |

24 V. BERTHE´, C. HOLTON, AND L.Q. ZAMBONI
Note that a −c ∈ {0,1} for all k ≥ 1, hence x0(k) ≤ y(k) for every k ≥ 1. Assume that
k k
ice(ω) > 2. Then there exists ε > 0 such that y(k) ≥ 2+ε holds for infinitely many integers
k; among those k, one of the following four possibilities holds for infinitely many of them:
A: a > 1 and c = a −1;
k k k
B: a > 1 and c = a ;
k k k
C: a = a = 1;
k k−1
D: a = 1 and a > 1.
k k−1
Case A: Suppose a > 1 and c = a −1. Then either a > 1 or a = a = 1. We thus
k k k k−1 k−1 k−2
get
Pk
(a −c )q
j=1 j j j−1
2+ε ≤ y(k) ≤ 1+ ,
q +q
k−1 k−2
therefore
k k−3
X X
(1+ε)(q +q ) ≤ q ≤ q +q +q + q .
k−1 k−2 j−1 k−1 k−2 k−3 j−1
j=1 j=1
Since
k−3 k−3
X X
q ≤ a q ≤ q +q ,
j−1 j j−1 k−3 k−4
j=1 j=1
we have
ε(q +q ) ≤ 2q +q ,
k−1 k−2 k−3 k−4
hence
ε(a q +a q ) ≤ 3q ≤ 3q .
k−1 k−2 k−2 k−3 k−3 k−2
In particular, ε(a q ) ≤ 3q and ε(a q ) ≤ 3q hold for infinitely many k,
k−1 k−2 k−2 k−2 k−3 k−3
therefore there exists a pair of integers (s,t) such that (a ,a ) = (s,t) for infinitely
k−2 k−1
many k. It follows from our assumption (3) on α that s = 1. There are two cases to consider:
• s = t = 1, and thus for infinitely many k,
(4) a > 1, a = a = 1, c = a −1, c = a ,
k k−1 k−2 k k k−1 k−1
a > 1, c = 0, c ≥ a −1,
k−3 k−2 k−3 k−3
and
q +q +q +
Pk−4(a
−c )q
k−1 k−3 k−4 j=1 j j j−1
2+ε ≤ y(k) ≤ 1+
q +q
k−1 k−2
q +q +
Pk−4(a
−c )q
k−1 k−2 j=1 j j j−1
= 1+ ,
q +q
k−1 k−2
and thus
ε(q +q ) ≤ 2q .
k−1 k−2 k−4
As
q +q = q +q +q +q = 3q +2q ≥ (3a +2)q ,
k−1 k−2 k−2 k−3 k−3 k−4 k−3 k−4 k−3 k−4
we see that
ε(3a +2)q ≤ 2q .
k−3 k−4 k−4

INITIAL POWERS OF STURMIAN SEQUENCES 25
Since this inequality holds for infinitely many k, there exists an integer s0 > 1 such
that a = s0, and a = t = 1 (by (4)) for infinitely many k, a contradiction with
k−3 k−2
(3).
• s = 1 and t > 1. We thus have a > 1, a = t > 1, a = 1, and c = a −1. One
k k−1 k−2 k k
can assume a > 1, by assumption (3) on α (the pattern 11t appears only finitely
k−3
many times). Hence c = a and c = 0. We thus obtain by arguing as in case
k−1 k−1 k−2
s = t = 1,
ε((t+2)a +(t+1))q ≤ 2q .
k−3 k−4 k−4
Since this inequality holds for infinitely many k, there exists an integer t0 such that
a = t0, a = 1 and a = t for infinitely many k, a contradiction with (3).
k−3 k−2 k−1
Case B: Suppose a > 1, c = a . Then a = 1, a > 1 and c = 0. We have
k k k k−1 k−2 k−1
q +
Pk−2(a
−c )q
Pk−2(a
−c )q
k−2 j=1 j j j−1 j=1 j j j−1
2+ε ≤ y(k) = 1+ = 2+ ,
q q
k−2 k−2
hence
k−3
X
εq ≤ q + (a −c )q ≤ 3q ,
k−2 k−3 j j j−1 k−3
j=1
and
εa q ≤ 3q .
k−2 k−3 k−3
Since this inequality holds for infinitely many k, there exists an integer s > 1 such that
a = 1 and a = s for infinitely many k, a contradiction with (3).
k−1 k−2
Case C: Suppose a = a = 1. Then, by hypothesis, a > 1, c = 1 and c = 0. We
k k−1 k−2 k k−1
have
q +q +
Pk−3(a
−c )q
k−2 k−3 j=1 j j j−1
2+ε ≤ y(k) = 1+ ,
q
k−2
that is,
εq ≤ 3q ,
k−2 k−3
and
εa q ≤ 3q .
k−2 k−3 k−3
Since this inequality holds for infinitely many k, there once again exists an integer s > 1
such that for a = 1 and a = s for infinitely many k, contrary to hypothesis (3).
k−1 k−2
Case D: Suppose a = 1 and a > 1. Then c = 0. One has
k k−1 k
q +q +
Pk−2(a
−c )q q +
Pk−2(a
−c )q
k−1 k−2 j=1 j j j−1 k j=1 j j j−1
2+ε ≤ y(k) ≤ 1+ = 1+ ,
q q
k k
hence
εq ≤ q +q ,
k k−2 k−3
and
ε(a +1)q ≤ ε(q +q ) ≤ 2q .
k−1 k−2 k−1 k−2 k−2
These inequalities hold for infinitely many k. It follows that for some s > 1 we have a = 1
k
and a = s for infinitely many k, a contradiction with (3). (cid:3)
k−1
Acknowledgements. We would like to thank Boris Adamczewski, Jean-Paul Allouche,
Fabien Durand and Alain R´emondi`ere for many stimulating discussions.

| 26  |     |     | V.  | BERTHE´, | C.  | HOLTON, | AND L.Q. ZAMBONI |
| --- | --- | --- | --- | -------- | --- | ------- | ---------------- |
References
[1] B. ADAMCZEWSKI, R´ep´etitions dans les codages de rotations, Adv. Appl. Math. 34 (2005), 1–29.
[2] B. ADAMCZEWSKI, Y. BUGEAUD, Transcendental continued fractions, preprint 2005.
QUEFFE´LEC,
[3] J.-P. ALLOUCHE, J. P. DAVISON, M. L. Q. ZAMBONI, Transcendence of Sturmian
| or morphic | continued |     | fractions, | J.  | Number | Theory | 91 (2001), 39–66. |
| ---------- | --------- | --- | ---------- | --- | ------ | ------ | ----------------- |
[4] P.ARNOUX,A.M.FISCHER,Thesceneryflowforgeometricstructuresonthetorus: thelinearsetting,
| Chin. Ann. | of  | Math. | 22B | (2001), | 1–44. |     |     |
| ---------- | --- | ----- | --- | ------- | ----- | --- | --- |
[5] P.ARNOUX,G.RAUZY,Repr´esentationg´eom´etriquedesuitesdecomplexit´e2n+1, Bull.Soc.Math.
| France | 119 (1991), | 199–215. |     |     |     |     |     |
| ------ | ----------- | -------- | --- | --- | --- | --- | --- |
[6] P. ARNOUX, S. FERENCZI, P. HUBERT, Trajectories of rotations, Acta. Arith. 87 (1999), 209–217.
[7] G.BARAT,P.LIARDET,DynamicalsystemsoriginatedintheOstrowskialpha-expansion,Publ.Math.
| Debrecen, | to  | appear. |     |     |     |     |     |
| --------- | --- | ------- | --- | --- | --- | --- | --- |
[8] J.BERSTEL,RecentresultsinSturmianwords,inDevelopmentsinLanguageTheory,(Eds.J.Dassow,
| A. Salomaa), |     | World | Scientific, | Singapore |     | (1996), | 13–24. |
| ------------ | --- | ----- | ----------- | --------- | --- | ------- | ------ |
[9] J. BERSTEL, On the index of Sturmian words, Jewels are Forever, Springer, Berlin (1999), 287–294.
[10] V. BERTHE´, Autour du syst`eme de num´eration d’Ostrowski, Bull. Belg. Math. Soc. Simon Stevin 8
| (2001), | 209–239. |     |     |     |     |     |     |
| ------- | -------- | --- | --- | --- | --- | --- | --- |
[11] P. BILLINGSLEY, Ergodic theory and information, John Wiley & Sons Inc., New York, 1965.
[12] W.-T. CAO, Z.-Y. WEN, Some properties of the factors of Sturmian sequences, Theoret. Comput. Sci.
| 304 (2003), | 365–385. |     |     |     |     |     |     |
| ----------- | -------- | --- | --- | --- | --- | --- | --- |
[13] J.CASSAIGNE,Specialfactorsofsequenceswithlinearsubwordcomplexity,DevelopmentsinLanguage
Theory II (DLT’95), Magdeburg (Allemagne), World Scientific (1996), 25–34.
[14] J. CASSAIGNE, Limit values of the recurrence quotient in Sturmian sequences, Theoret. Comput.
| Science | 218 (1999), |     | 3–12. |     |     |     |     |
| ------- | ----------- | --- | ----- | --- | --- | --- | --- |
[15] E. M. COVEN, G. A. HEDLUND, Sequences with minimal block growth, Math. Systems Theory 7
| (1973), | 138–153. |     |     |     |     |     |     |
| ------- | -------- | --- | --- | --- | --- | --- | --- |
[16] D. CRISP, W. MORAN, A. POLLINGTON, P. SHIUE, Substitution invariant cutting sequences, J.
| Th´eorie | des Nombres |     | de Bordeaux |     | 5 (1993), | 123–137. |     |
| -------- | ----------- | --- | ----------- | --- | --------- | -------- | --- |
[17] D. DAMANIK, D. LENZ, Uniform spectral properties of one-dimensional quasicrystals, I. Absence of
| eigenvalues, | Comm. |     | Math. | Phys. | 207 (1999), | 687–696. |     |
| ------------ | ----- | --- | ----- | ----- | ----------- | -------- | --- |
[18] D.DAMANIK,D.LENZ,TheindexofSturmiansequences,Europ.J.Combinatorics23(2002),23–29.
[19] D.DAMANIK,R.KILLIP,D.LENZ,Uniformspectralpropertiesofone-dimensionalquasicrystals,III.
| α-continuity, |     | Comm. | Math. | Phys. | 212 (2000), | 191–204. |     |
| ------------- | --- | ----- | ----- | ----- | ----------- | -------- | --- |
[20] I. R. DESCOMBES, Sur la r´epartition des sommets d’une ligne polygonale r´eguli`ere non ferm´ee, Ann.
| Sci. E´cole | Norm. | Sup. | 75 (1956), |     | 284–355. |     |     |
| ----------- | ----- | ---- | ---------- | --- | -------- | --- | --- |
Y.DUPAIN,V.T.SO´S,Ontheone-sidedboundednessofthediscrepancy-functionofthesequencenα,
[21]
| Acta Arith. | 27  | (1980), | 363–374. |     |     |     |     |
| ----------- | --- | ------- | -------- | --- | --- | --- | --- |
[22] F. DURAND, A characterization of substitutive sequences using return words, Discrete Math. 179
| (1998), | 89–101. |     |     |     |     |     |     |
| ------- | ------- | --- | --- | --- | --- | --- | --- |
[23] F.DURAND,Linearlyrecurrentsubshiftshaveafinitenumberofnon-periodicsubshiftfactors,Ergodic
| Theory | Dynam. | Systems | 20  | (2000), | 1061–1078. |     |     |
| ------ | ------ | ------- | --- | ------- | ---------- | --- | --- |
[24] F. DURAND, Combinatorial and Dynamical study of substitutions around the Theorem of Cobham,
Dynamics and Randomness, Nonlinear Phenomena and Complex Systems, Kluwer Acad. Pub (2002),
53–94.
[25] S. FERENCZI, Rank and symbolic complexity, Ergodic Theory Dynam. Systems 16 (1996), 663–682.
[26] P.J. GRABNER, P. LIARDET, R. TICHY, Odometers and systems of numeration, Acta Arith. 70
| (1995), | 103–123. |     |     |     |     |     |     |
| ------- | -------- | --- | --- | --- | --- | --- | --- |
[27] C. HOLTON, L. Q. ZAMBONI, Descendants of primitive substitutions, Theory Comput. Systems 32
| (1999), | 133–157. |     |     |     |     |     |     |
| ------- | -------- | --- | --- | --- | --- | --- | --- |
[28] S. ITO, H. NAKADA, Approximations of real numbers by the sequence nα and their metrical theory,
| Acta Math. | Hung. | 52  | (1988), | 91–100. |     |     |     |
| ---------- | ----- | --- | ------- | ------- | --- | --- | --- |

|     |     | INITIAL POWERS | OF STURMIAN | SEQUENCES | 27  |
| --- | --- | -------------- | ----------- | --------- | --- |
[29] J. JUSTIN, G. PIRILLO, Fractional powers in Sturmian words, Theoret. Comput. Science 223 (2001),
363–376.
[30] J.LESCA,Surlar´epartitionmodulo1dessuitesnα,S´eminaireDelange-Pisot-Poitou(1966-67),Th´eorie
| des Nombres, | Fasc. | 1, Exp. 15, 7 pp. |     |     |     |
| ------------ | ----- | ----------------- | --- | --- | --- |
[31] J. LESCA, Sur la r´epartition modulo 1 de la suite nα, Acta Arith. 20 (1972), 345–352.
[32] M. LOTHAIRE, Algebraic combinatorics on words, Cambridge University Press 2002.
[33] F. MIGNOSI, Infinite words with linear subword complexity, Theoret. Comput. Science 65 (1989),
221–242.
[34] F. MIGNOSI, G. PIRILLO, Repetitions in the Fibonacci infinite word, RAIRO Inform. Theor. Appl.
| 26 (1992), | 199–204. |     |     |     |     |
| ---------- | -------- | --- | --- | --- | --- |
[35] F. MIGNOSI, A. RESTIVO, S. SALEMI, Periodicity and the golden ratio, Theoret. Comput. Sci.
| 204(1988), | 153–167. |     |     |     |     |
| ---------- | -------- | --- | --- | --- | --- |
[36] M.MORSE,G.A.HEDLUND,SymbolicdynamicsII:Sturmiantrajectories,Amer.J.Math.62(1940),
1–42.
[37] A. OSTROWSKI, Bemerkungen zur Theorie der Diophantischen Approximationen, I, II, Abh. Math.
| Sem. Hamburg | I (1922), | 77–98 and 250–251. |     |     |     |
| ------------ | --------- | ------------------ | --- | --- | --- |
[38] B. PARVAIX, Substitution invariant Sturmian bisequences, J. Th´eorie des Nombres de Bordeaux 11
| (1999), 201–210. |     |     |     |     |     |
| ---------------- | --- | --- | --- | --- | --- |
[39] N. PYTHEAS FOGG, Substitutions in Dynamics, Arithmetics and Combinatorics, (Eds. V. Berth´e, C.
Mauduit, A. Siegel), Lecture Note in Mathematics 1794, Springer Verlag (2002).
[40] R. RISLEY, L.Q. ZAMBONI, A generalization of Sturmian sequences; combinatorial structure and
| transcendence, | Acta | Arith. 95 (2000), 167–184. |     |     |     |
| -------------- | ---- | -------------------------- | --- | --- | --- |
SO´S,
[41] V. T. On the distribution mod 1 of the sequence nα, Ann. Univ. Sci. Budapest, E¨otv¨os Sect.
| Math. 1 | (1958), 127–134. |     |     |     |     |
| ------- | ---------------- | --- | --- | --- | --- |
[42] M.STEWART,Irregularitiesofuniformdistribution,ActaMath.Acad.Sci.Hung.37(1981),185–221.
[43] D. VANDETH, Sturmian words and words with a critical exponent, Theoret. Comput. Science 242
| (2000), 283–300. |     |     |     |     |     |
| ---------------- | --- | --- | --- | --- | --- |
[44] L. VUILLON, A characterization of Sturmian words by return words, European J. Combin. 22 (2001),
263–275.
[45] Z.-X.WEN,Z.-Y.WEN,SomepropertiesofthesingularwordsoftheFibonacciword,Europ.J.Combin.
| 15 (1994), | 1–12. |     |     |     |     |
| ---------- | ----- | --- | --- | --- | --- |
[46] S.-i. YASUTOMI, Sturmian sequences which are invariant under some substitutions, Number theory
and its applications, (Eds. K. Gyory, S. Kanemitsu), Kluwer (1999), 347–373.
| LIRMM, 161      | rue Ada,        | F-34392 Montpellier | cedex | 5, France |     |
| --------------- | --------------- | ------------------- | ----- | --------- | --- |
| E-mail address: | berthe@lirmm.fr |                     |       |           |     |
Department of Mathematics, University of Texas, Austin TX 78712-0257, US
| E-mail address: | cholton@math.utexas.edu |     |     |     |     |
| --------------- | ----------------------- | --- | --- | --- | --- |
Department of Mathematics, University of North Texas, Denton, TX 76203-5116, US
| E-mail address: | luca@unt.edu |     |     |     |     |
| --------------- | ------------ | --- | --- | --- | --- |