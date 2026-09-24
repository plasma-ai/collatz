Constructing Inﬁnite Words
of Intermediate Complexity

Julien Cassaigne

Institut de Math´ematiques de Luminy
CNRS UPR 9016 / FRUMAM
Case 907, 163 avenue de Luminy
F-13288 Marseille cedex 9

Abstract. We present two constructions of inﬁnite words with a com-
plexity function that grows faster than any polynomial, but slower than
any exponential. The ﬁrst one is rather simple but produces a word which
is not uniformly recurrent. The second construction, more involved, pro-
duces uniformly recurrent words and allows to choose the growth of the
complexity function in a large family.

1 Introduction

Let A be a ﬁnite alphabet, and u ∈ AN an inﬁnite word on A with indices
in N. A factor of u is a ﬁnite word that occurs as a block of consecutive letters
in u. The structure of the language F (u) of all factors of u plays an essential
role in the combinatorial and dynamical properties of u, and in particular the
rate of growth of the associated complexity function pu : N → N, where pu(n) is
the number of factors of u of length n (this function was introduced in [6], but
already appears under the name block growth in [10]; see also [1]).

The complexity function of an inﬁnite word is a nondecreasing function which
obviously satisﬁes the inequality 1 ≤ pu(n) ≤ #An. Moreover, its logarithm is
sub-additive, i.e., pu(m + n) ≤ pu(m)pu(n) for all m and n in N. Not all such
functions can be obtained as complexity functions, however, and characterizing
the set of possible complexity functions is a challenging and probably very
diﬃcult problem. Only partial results in this direction are known currently,
either explicit constructions of sequences having certain particular complexity
functions [1,4], or classes of functions that cannot be complexity functions [3].

The complexity function of numerous inﬁnite words has been computed,
many of which have low complexity , i.e., pu(n) grows at most as a polynomial
function of n. This is in particular the case of Sturmian words [9, Chapter 2], of
ﬁxed points of substitutions [6,11], of codings of dynamical systems like interval
exchanges and billiards [8], etc., see [1,9] for more examples. Other inﬁnite words
have high complexity , i.e., pu(n) grows exponentially; for instance, words of
topological entropy h for any h > 0 can be constructed [7] (the topological
entropy is the limit htop(u) = limn→∞ ln pu(n)/n). Another construction [2]
yields a word of complexity n(

2)n up to a bounded factor.

√

M. Ito and M. Toyama (Eds.): DLT 2002, LNCS 2450, pp. 173–184, 2003.
c(cid:3) Springer-Verlag Berlin Heidelberg 2003

174

Julien Cassaigne

√

However, not many examples are known which have intermediate complexity ,
i.e., for which htop(u) = 0 but ln pu(n)/ ln n is unbounded. Our purpose is to
construct such examples. A typical intermediate complexity function would for
n, so instead we
n. We were not able to achieve pu(n) ∼ 2
instance grow as 2
will take a weaker notion of growth rate and require only that log pu(n) ∼
n.
In the sequel, we shall denote by ln(t) the natural logarithm of t, and by
log(t) its logarithm in base 2. Most words considered here are on the alphabet
A2 = {0, 1}.

√

√

2 First Construction

It is easy to construct a language that contains exactly 2k words of length k2.
For instance, let Q be the set of all words of the form

x1x200x30000x4000000 . . . xk02k−2

where x1x2 . . . xk is any word in Ak
2. However, this language is not the language
of factors of an inﬁnite word. By concatenating all these words in a certain order,
we can obtain an inﬁnite word with a complexity at least equal to 2(cid:5)
n(cid:6), but we
have no guarantee that the complexity is not much higher due to new factors
that appear when concatenating elements of Q. It is nevertheless possible to
control these new factors.

√

Let c = c0c1c2 . . . be a binary inﬁnite word on A2 of maximal complexity,

i.e., pc(n) = 2n for all n, for instance the binary Champernowne word [5]:

c = 1.10.11.100.101.110.111.1000.1001.1010.1011.1100.1101.1110.1111 . . .

.

Consider the family of ﬁnite words (qk) deﬁned as follows:

qk = ck−1ck−200ck−30000 . . . c002k−2

so that |qk| = k2, and the inﬁnite word u = q1q2q3 . . . obtained by concatenating
them in order,

u = 1.1100.010010000.1000100001000000.1100000001000000100000000 . . .

.

Theorem 1. The complexity function of the inﬁnite word u deﬁned above sat-
isﬁes

for all n ≥ 1, and consequently log pu(n) ∼

n.

√
√
n(cid:6) ≤ pu(n) ≤ n22(cid:5)
2(cid:5)

n(cid:6)

√

Proof. First, let us check that Q ⊆ F (u), which implies the lower bound on
pu(n). Let x = x1x2 . . . xk be any word in Ak
2. Let ˜x = xkxk−1 . . . x2x1 be the
mirror image (also called retrograde) of x. Then ˜x occurs at some position j in c,
since c has maximal complexity, i.e., cj = xk, cj+1 = xk−1, ..., cj+k−1 = x1. Then

Constructing Inﬁnite Words of Intermediate Complexity

175

x1x200x30000x4000000 . . . xk02k−2 is a preﬁx of qj+k: every element of Q is a
preﬁx of some qi, therefore a factor of u.

We now have to establish the upper bound. First observe that when 1 ≤ n ≤

10,

√
pu(n) ≤ 2n ≤ n22(cid:5)

n(cid:6)

so that we can assume that n ≥ 11. Let us denote by ak the length of the preﬁx
q1q2 . . . qk, namely ak = |q1q2 . . . qk| = k(k + 1)(2k + 1)/6. Let w be any factor of
length n of u, and consider the position j of its ﬁrst occurrence in u. We discuss
on how the ﬁrst occurrence of w intersects the factorisation of u by the qi’s:
three cases are possible.

Case 1. First, if for some k ≥ 1 one has j ≤ ak−1 < ak ≤ j + n, i.e., if some qk
occurs entirely inside w, then n ≥ |qk| = k2 and j ≤ ak−1 ≤ k3/3 ≤
n3/2/3. Since w is entirely determined by n and j, the number of such
factors for ﬁxed n is at most n3/2/3 + 1.

Case 2. Assume now that for some k ≥ 1 one has ak−1 < j < ak < j + n < ak+1,
i.e., that the ﬁrst occurrence of w is across the boundary between qk and
qk+1. Then we can write w = w1w2, where w1 is a non-empty suﬃx of qk
and w2 is a non-empty preﬁx of qk+1. There are two subcases.

Case 2a. If k ≤ (n + 1)/2, then j < ak ≤ (n + 1)(n + 2)(n + 3)/24. As in case
1, since w is entirely determined by n and j, the number of such
factors is at most (n + 3)3/24.

Case 2b. If k > (n + 1)/2, then qk ends in 02k−2, and 2k − 2 ≥ n, therefore
w1 = 0h for some h. The word w2 is a preﬁx of length n − h of
some element of Q, and for ﬁxed n − h there are exactly 2(cid:5)
n−h(cid:6)
possibilities for such a preﬁx. As 0 < h < n, there are altogether
less than n2(cid:5)

n(cid:6) possibilities for w.

√

√

Case 3. Finally, if one has ak ≤ j < j + n ≤ ak+1 for some k ≥ 1, i.e., if w occurs

inside some qk, there are again two subcases.

Case 3a. If w contains at most one 1, then w = 0n or w = 0h10n−h−1, which

makes n + 1 possibilities.

Case 3b. If w contains at least two 1’s, then it can be written as

w = 0hck−i−102ick−i−202i+2 . . . ck−i−l0h(cid:1)

with 1 ≤ i + 1 < i + l ≤ k, and

n = h + (2i + 1) + (2i + 3) + · · · + (2i + 2l − 3) + 1 + h(cid:7)

= h + 2i(l − 1) + (l − 1)2 + 1 + h(cid:7) > (l − 1)2 ,

√

hence l ≤ (cid:8)
n(cid:9), and also 0 ≤ h < n and 0 ≤ i ≤ (n − 2)/2. As
w is completely determined by the choice of h, i, and by the word
√
ck−i−1ck−i−2 . . . ck−i−l, there are at most (n2/2)2(cid:5)
n(cid:6) possibilities
for w.

176

Julien Cassaigne

Summing all these bounds, we get

√
√
pu(n) ≤ n3/2/3 + 1 + (n + 3)3/24 + n2(cid:5)
n(cid:6) + n + 1 + (n2/2)2(cid:5)
√
n(cid:6) for n ≥ 11
≤ n22(cid:5)
√

√

n(cid:6)

√

n(cid:6), (n+3)3/24 ≤ (n2/8)2(cid:5)

n(cid:6), and n2(cid:5)

n(cid:6) ≤

since n3/2/3+1+n+1 ≤ (n2/8)2(cid:5)
n(cid:6) when n ≥ 11.
(n2/4)2(cid:5)

√

The construction in Theorem 1 has one major drawback: it is often desired,
especially for applications in ergodic theory, to have recurrent words (where every
factor occurs inﬁnitely often), and preferably uniformly recurrent words (where
every factor occurs inﬁnitely often with bounded gaps; the symbolic dynamical
systems generated by such words are also called minimal [9, Chapter 1]). Unfor-
tunately, the inﬁnite word u is not uniformly recurrent, and not even recurrent.

Proposition 1. The inﬁnite word u contains inﬁnitely many factors of the form
10h11, and each of them occurs only once.
Proof. Let j be the smallest index such that cj = 1. Then q1q2 . . . qj = 0aj , and
for any k > j, qk ends in 102(j+1)k−j2−2j−2. By construction, 11 can only occur
at the beginning of some qk, and it does occur at the beginning of inﬁnitely many
of them. Thus at each of these qk’s there is an occurrence of 102(j+1)k−j2−4j−211,
and this word occurs nowhere else.

It is however possible, with a little modiﬁcation of the construction, to ensure
recurrence. Uniform recurrence is much more diﬃcult to achieve, since it forbids
the use of spacer blocks like 0h: we shall see how to overcome this problem in
the next section.

Let us ﬁrst deﬁne a recurrent inﬁnite word v on the inﬁnite alphabet N.
This word, sometimes called the Inﬁnibonacci word , or dyadic valuation word ,
is a very useful tool to construct inﬁnite words with various properties. Deﬁne
ﬁrst a sequence of ﬁnite words zj on N (known as Zimin words or sesquipowers
[9, Chapters 3 and 4]) by z1 = 0 and zj+1 = zjjzj. Then v is the limit of
the sequence of words (zj). Alternatively, v = v1v2v3 . . . where vn is the dyadic
valuation of n, i.e., the largest integer h such that 2h divides n. A preﬁx of v is
as follows:

v = 01020103010201040102010301020105010201030102010401020103 . . .

.

Let now u(cid:7) = q1q2q1q3q1q2q1q4q1q2q1 . . . be the image of v under the substi-

tution ψ that maps j to qj+1, where qj+1 is deﬁned as before:

u(cid:7) = 1.1100.1.010010000.1.1100.1.1000100001000000.1.1100.1 . . .

.

Theorem 2. The inﬁnite word u(cid:7) deﬁned above is recurrent, and its complexity
function satisﬁes

for all n ≥ 1, and consequently log pu(cid:1) (n) ∼

n.

√
√
n(cid:6) ≤ pu(cid:1) (n) ≤ n22(cid:5)
2(cid:5)

n(cid:6)

√

Constructing Inﬁnite Words of Intermediate Complexity

177

Proof. The proof is very similar to that of Theorem 1. The lower bound is proved
by exactly the same argument. For the upper bound, we can again assume that
n ≥ 11.

Let w be any factor of length n of u(cid:7). We discuss again on how w intersects
the factorisation of u(cid:7) by the qi’s. This time, instead of the position of the ﬁrst
occurrence of w in u(cid:7), consider k, the smallest integer such that w is a factor
of ψ(zk). By hypothesis, w is not a factor of ψ(zk−1) so it intersects qk (recall
that ψ(zk) = ψ(zk−1)ψ(k − 1)ψ(zk−1) = ψ(zk−1)qkψ(zk−1)). There are now four
cases.

Case 1. Assume ﬁrst that w = w1qkw2, where w1 is a suﬃx of ψ(zk−1) and w2 is a
preﬁx of ψ(zk−1). Then w1 and w2 are entirely deﬁned by their length,
since ψ(zk−1) is both a preﬁx and a suﬃx of ψ(zj) for all j ≥ k − 1
(actually, w2 is a preﬁx of u(cid:7), and w1 a suﬃx of the leftward inﬁnite
word ψ(˜v)). So w itself is entirely deﬁned by h = |w1| and k (from
which |w2| can be deduced). As in case 1 of the proof of Theorem 1,
we have n ≥ |qk| = k2, so 1 ≤ k ≤
n, and 0 ≤ h < n, therefore the
number of possibilities for w is at most n3/2.

√

Case 2. Assume now that w occurs as a factor of qkψ(zk−1), without being a
factor of qk. Then w = w1w2, where w1 is a suﬃx of qk and w2 is a preﬁx
of ψ(zk−1). The factor w is entirely determined by k and h = |w2|, with
0 < h < n. There are two subcases.

Case 2a. If k ≤ (n+1)/2, then the number of possibilities is at most n(n+1)/2.
Case 2b. If k > (n + 1)/2, then qk ends in 02k−2, and 2k − 2 ≥ n, therefore
w1 = 0n−h. Then w is entirely determined by h and there are at
most n such factors.

Case 3. Assume now that w occurs as a factor of ψ(zk−1)qk, without being a
factor of qk. Then w = w1w2, where w1 is a suﬃx of ψ(zk−1) and w2 is
a preﬁx of qk. The factor w is entirely determined by w2 and h = |w1|,
with 0 < h < n. As in case 2b of the proof of Theorem 1, we have less
than n2(cid:5)

n(cid:6) possibilities for w.

√

Case 4. Finally, if w is a factor of qk, then as in case 3 of the proof of Theorem 1,

√

the number of possibilities is bounded by n + 1 + (n2/2)2(cid:5)

n(cid:6).

Summing all these bounds, we get

√
√
n(cid:6) + n + 1 + (n2/2)2(cid:5)
pu(cid:1) (n) ≤ n3/2 + n(n + 1)/2 + n + n2(cid:5)

n(cid:6)

√
n(cid:6) for n ≥ 11
≤ n22(cid:5)

since n3/2 + n(n + 1)/2 + n + n + 1 ≤ (n2/4)2(cid:5)
when n ≥ 11.

√

√

n(cid:6) and n2(cid:5)

n(cid:6) ≤ (n2/4)2(cid:5)

√

n(cid:6)

3 Second Construction

To get uniformly recurrent words, we need a new construction without arbi-
trarily long spacer blocks 0h. Instead, we will use preﬁxes of the inﬁnite word

178

Julien Cassaigne

itself, which will be constructed in a doubly recursive way, again based on the
Inﬁnibonacci word.

Also, we will choose a more general setting and construct not just one
complexity function of intermediate growth, but a whole family of such functions.
For simplicity, we shall use the notation f (t) (cid:10) g(t), or g(t) (cid:11) f (t), meaning

that g(t)/f (t) tends to 0 when t tends to +∞.
Theorem 3. Let ϕ : R+ → R+ be a function such that
(i) ϕ(t) (cid:10) log t;
(ii) ϕ is diﬀerentiable, except possibly at
(iii) ϕ(cid:7)(t) (cid:11) t−β for some positive constant β;
(iv) ϕ(cid:7) is decreasing.
Then there exists a uniformly recurrent inﬁnite word u ∈ AN

0;

2 such that

log pu(n) ∼ ϕ(n) .

√

In particular, ϕ(n) can be taken equal to nα for any α with 0 < α < 1,
which includes the case ϕ(n) =
n. This construction can also be used with
slower growing functions like ϕ(n) = (log(n + 3))2. More exotic functions are
also possible, for instance ϕ(n) = (n + 10)1/2+cos(ln(ln(n+10)))/4, which oscillates
very slowly between n1/4 and n3/4.
Proof. Without loss of generality, we can assume that ϕ(0) = 0, ϕ(1) = 1, and
ϕ(t) > log t for all t > 0. Note that ϕ is increasing and continuous, so that its
inverse function ϕ−1 is well-deﬁned.

We deﬁne inductively the substitution ψ : N∗ → A∗

2 and the family (xk)k∈N

of preﬁxes of the dyadic valuation word v (see Section 2) as follows:

– ψ(0) = 0, ψ(1) = 1;
– xk is the longest preﬁx of v such that

|ψ(xk)| ≤ max(ϕ−1(k + 1) − ϕ−1(k) − 1, 0) ;

– for all j ≥ 1, ψ(2j) = ψ(x(cid:10)log j(cid:11))0ψ(j) and ψ(2j + 1) = ψ(x(cid:10)log j(cid:11))1ψ(j).
Let then u = ψ(v). We have to prove that this indeed deﬁnes an inﬁnite word u
(see Lemma 1 below), and that u has the desired properties (see Lemmas 4 and 7
below).

Lemma 1. The inﬁnite word u is well-deﬁned.

Proof. We have to check that the inductive deﬁnition is correct. To determine xk,
we need to be able to compute the length of the image under ψ of long enough
preﬁxes of v. Obviously, the constructed substitution ψ will be non-erasing (the
image of a letter is never the empty word), so that |ψ(zi)| ≥ |zi| = 2i−1. Since we
assumed that ϕ(t) > log t, we have ϕ−1(k+1)−ϕ−1(k)−1 < 2k+1−1 ≤ |ψ(zk+1)|.
Therefore xk can only be a proper preﬁx of zk+1, and to determine it exactly we
need only the lengths of the images of letters occurring in zk+1, that is up to k.
In particular, x0 and x1 are readily deﬁned.

Constructing Inﬁnite Words of Intermediate Complexity

179

Now, assume that, for some j ≥ 1, ψ(i) is known for i < 2j. We can then
compute ψ(x(cid:10)log j(cid:11)) (since (cid:13)log j(cid:14) < 2j), and we know ψ(j), therefore we can
compute ψ(2j) and ψ(2j + 1).

Lemma 2. The sequence (|xk|) is nondecreasing and tends to inﬁnity.
Proof. Let bk = ϕ−1(k + 1) − ϕ−1(k) − 1. It can also be written as

bk = −1 +

k+1

k

1
ϕ(cid:7)(ϕ−1(t))

dt .

As ϕ(cid:7) is decreasing and tends to 0, ϕ is increasing and so is 1
◦ ϕ−1. Therefore
ϕ(cid:1)
the sequence (bk) is increasing, so that by construction xk is a preﬁx of xk+1
and thus (|xk|) is nondecreasing. Note that as b0 = 0, bk is never negative and
max(bk, 0) = bk.

The assumption ϕ(cid:7)(t) (cid:11) t−β implies that ϕ(t) (cid:11) t1−β (cid:11) t. If (bk) were

bounded by a constant C, then for all k we would have

ϕ−1(k) =

k−1

i=0

(bi + 1) ≤ k(C + 1) ,

and consequently ϕ(k(C + 1)) ≥ k, in contradiction with ϕ(t) (cid:11) t. Therefore
(bk) tends to inﬁnity, and so does (|xk|).

Lemma 3. The sequence (|ψ(j)|) is nondecreasing. Moreover, for j ≥ 1, |ψ(j)|
depends only on (cid:13)log j(cid:14) and
1 + ϕ−1((cid:13)log j(cid:14)) − (cid:13)log j(cid:14)(1 + ϕ−1((cid:13)log(cid:13)log j(cid:14)(cid:14))) ≤ |ψ(j)| ≤ 1 + ϕ−1((cid:13)log j(cid:14)) .

Proof. By construction, for all j ≥ 1 we have |ψ(2j)| = |ψ(2j + 1)| > |ψ(j)|.
By induction on k ∈ N, we deduce that |ψ(j)| is constant for j between 2k and
2k+1 − 1, and that the sequence (|ψ(2k)|) is strictly increasing. More precisely,
|ψ(2k+1)| − |ψ(2k)| = |ψ(xk)| + 1 ≤ ϕ−1(k + 1) − ϕ−1(k), hence |ψ(j)| ≤ 1 +
ϕ−1((cid:13)log j(cid:14)).

Let a be the letter that follows xk in v. By deﬁnition of xk, |ψ(xka)| >
ϕ−1(k + 1) − ϕ−1(k) − 1. As xk is a proper preﬁx of zk+1 (see the proof of
Lemma 1), a is at most k so |ψ(a)| ≤ 1 + ϕ−1((cid:13)log k(cid:14)). Then

|ψ(xk)| = |ψ(xka)| − |ψ(a)|

≥ ϕ−1(k + 1) − ϕ−1(k) − 1 − (1 + ϕ−1((cid:13)log k(cid:14))) .

Summing, we get

|ψ(2k)| = 1 +

k−1

h=0

(|ψ(xh)| + 1)

≥ 1 + ϕ−1(k) − k(1 + ϕ−1((cid:13)log k(cid:14))) ,

hence the lower bound on |ψ(j)|.

(cid:1)
(cid:2)
(cid:2)
180

Julien Cassaigne

Lemma 4. The inﬁnite word u is uniformly recurrent.

Proof. Let w be a factor of u. We want to prove that w occurs in u with bounded
gaps.

By Lemma 2, there exists an index k0 such that the preﬁx ψ(xk0) of u is
long enough to contain the ﬁrst occurrence of w. Let j0 = 2k0+1. Then, for all
j ≥ j0, ψ(xk0) is a preﬁx of ψ(x(cid:10)log j(cid:11)−1), which in turn, by construction of ψ, is
a preﬁx of ψ(j). So w is a factor of ψ(j) for all j ≥ j0.

Let now L = |ψ(j0zj0j0)|. We claim that every factor of u of length L contains
an occurrence of w. Let y be such a factor, and consider the ﬁrst occurrence of y
in u. Two cases are possible:

Case 1. The ﬁrst occurrence of y intersects at least two images of letters. Then
y = sψ(r)p, where s is a suﬃx of ψ(j1), p is a preﬁx of ψ(j2), j1 and j2
are two letters, and j1rj2 is a factor of v. Since |y| = L, at least one of
the following three inequalities holds:

Case 1a. |s| ≥ |ψ(j0)|. Then, by Lemma 3, j1 ≥ j0. Let h be the largest integer
such that j1 ≥ 2hj0, and j = (cid:13)2−hj1(cid:14), so that |ψ(j)| = |ψ(j0)|. Both
s and ψ(j) are suﬃxes of ψ(j1), and s is longer, so ψ(j) is a suﬃx
of s. As ψ(j) contains w, so does y.

Case 1b. |p| ≥ |ψ(j0)|. Then, by Lemma 3, j2 ≥ j0. Both p and ψ(xk0) are
preﬁxes of ψ(j2), and p is longer, so ψ(xk0) is a preﬁx of p. As ψ(xk0)
contains w, so does y.

Case 1c. |ψ(r)| > |ψ(zj0)|. Then r cannot be a factor of zj0, so it must contain
some letter j ≥ j0 (indeed, all factors of v that do not contain any
letter larger than or equal to j0 are factors of zj0). Then y contains
ψ(r) which contains ψ(j) which in turn contains w.

Case 2. The ﬁrst occurrence of y is inside some ψ(j). Recall that

ψ(j) = ψ(x(cid:10)log j(cid:11)−1)eψ((cid:13)j/2(cid:14))

where e = j mod 2 ∈ A2. Since this is the ﬁrst occurrence of y, it is
neither inside ψ(x(cid:10)log j(cid:11)−1), nor inside ψ((cid:13)j/2(cid:14)), as both have already
occurred before. So y can be written as y = sψ(r)ep, where s is a suﬃx
of ψ(j1) for some letter j1, p is a preﬁx of ψ((cid:13)j/2(cid:14)), and j1r is a suﬃx of
x(cid:10)log j(cid:11)−1. Since |y| = L, at least one of the following three inequalities
hold:

Case 2a. |s| ≥ |ψ(j0)|. Then, as in case 1a above, w occurs in y.
Case 2b. |p| ≥ |ψ(j0)|. Then, as in case 1b above (with j2 = (cid:13)j/2(cid:14)), w occurs

in y.

Case 2c. |ψ(r)| > |ψ(zj0)|. Then, as in case 1c above, w occurs in y.

In all cases, we have found an occurrence of w in y.

For all n ∈ N, deﬁne the quantities

k(n) = min{k : |ψ(2k)| ≥ n}

Constructing Inﬁnite Words of Intermediate Complexity

181

and

m(n) = min{k : |ψ(xk−1)| ≥ n} .

Lemma 5. The functions k(n) and m(n) satisfy the following relations: k(n) ∼
ϕ(n) and m(n) (cid:11) nα for some α > 0.
Proof. Observe ﬁrst that |ψ(2k)| ≥ k + 1, and thus k(n) ≤ n − 1. Applying
Lemma 3 successively to j = 2k(n) and j = 2k(n)−1, we get

n ≤ |ψ(2k(n))| ≤ 1 + ϕ−1(k(n))

and

1 + ϕ−1(k(n) − 1) − (k(n) − 1)(1 + ϕ−1((cid:13)log(k(n) − 1)(cid:14))) ≤ |ψ(2k(n)−1)| ≤ n − 1 .

The ﬁrst line yields k(n) ≥ ϕ(n − 1), which is equivalent to ϕ(n) since ϕ(cid:7)(t) (cid:11)
ϕ(t). The second one yields

k(n) − 1 ≤ ϕ
≤ ϕ

n − 2 + (k(n) − 1)(1 + ϕ−1((cid:13)log(k(n) − 1)(cid:14)))
n + k(n)(1 + ϕ−1(log n))

.

Condition (iv), i.e., the concavity of ϕ, allows to replace ϕ with its order one
expansion at n:

k(n) − 1 ≤ ϕ(n) + ϕ(cid:7)(n)k(n)(1 + ϕ−1(log n)) .

By condition (iii), ϕ(cid:7)(n) (cid:11) n−β, and by condition (i), ϕ−1(log n) (cid:11) nη for any
η > 0, so the order one term is neglectable with respect to k(n), and we conclude
that k(n) ∼ ϕ(n).

In the proof of Lemma 3, we saw that

|ψ(xk)| ≥ ϕ−1(k + 1) − ϕ−1(k) − 1 − (1 + ϕ−1((cid:13)log k(cid:14))) .

A small computation using condition (iii) and the integral formula in the proof
of Lemma 2 shows that ϕ−1(k + 1) − ϕ−1(k) (cid:10) (ϕ−1(k))β (cid:10) kβ. Then

kβ (cid:11) |ψ(xk)| + 2 + ϕ−1((cid:13)log k(cid:14)) .

Let now k = m(n) − 2, so that |ψ(xk)| ≤ n − 1. We get

(m(n) − 2)β (cid:11) n + 1 + ϕ−1((cid:13)log(m(n) − 2)(cid:14))

where the term ϕ−1((cid:13)log(m(n) − 2)(cid:14)) is neglectable in front of m(n) by condi-
tion (i), so m(n) (cid:11) n1/β.

For n ∈ N, let π(n) be the total number of words of length n which are
preﬁxes of ψ(j) for some j, and similarly σ(n) be the total number of words of
length n which are suﬃxes of ψ(j) for some j.

(cid:3)
(cid:4)
(cid:3)
(cid:4)
182

Julien Cassaigne

Lemma 6. The functions π(n) and σ(n) satisfy the following relations: σ(n) =
2k(n) and π(n) ≤ 1 + m(n)2k(n+2).

Proof. If w is a suﬃx of length n of ψ(j), then j ≥ 2k(n) (otherwise ψ(j) would
be too short). Let j(cid:7) = (cid:13)2k(n)−(cid:10)log j(cid:11)j(cid:14), so that 2k(n) ≤ j(cid:7) < 2k(n)+1 and ψ(j(cid:7)) is
a suﬃx of ψ(j). Then w is the suﬃx of length n of ψ(j(cid:7)), and all these suﬃxes
are diﬀerent, so there are exactly 2k(n) possibilities for w.

If w is a preﬁx of length n of ψ(j), then j ≥ 2k(n) as above. On the other
hand, if j ≥ 2m(n), then |ψ(x(cid:10)log j(cid:11)−1)| ≥ n and w is a preﬁx of ψ(x(cid:10)log j(cid:11)−1),
hence of u, so it is uniquely deﬁned. If 2k(n) ≤ j < 2m(n), then w is a preﬁx of
ψ(xk)e1ψ(xk−1)e2 . . . ψ(xk−h+1)ehψ(xk−h), where k = (cid:13)log j(cid:14) − 1 < m(n) − 1,
h is the largest integer such that |ψ(xk)e1ψ(xk−1)e2 . . . ψ(xk−h+1)eh| ≤ n, and
e1e2 . . . eh ∈ Ah
2 . The integer h is at most k + 1, with in that case the convention
x−1 = 1. By Lemma 2,

|ψ(xk)e1ψ(xk−1)e2 . . . ψ(xk−h+1)eh| ≥ |ψ(xh−1)e1ψ(xh−2)e2 . . . ψ(x0)eh|

= |ψ(2h)| − 1 ,

so |ψ(2h)| ≤ n + 1, which implies that h < k(n + 2). Since w is entirely deﬁned
by k and e1e2 . . . eh, there are at most m(n)2k(n+2) possibilities for such a w.

Lemma 7. The complexity function of u satisﬁes log pu(n) ∼ ϕ(n).

Proof. A lower bound is given by Lemmas 5 and 6: obviously p(n) ≥ σ(n) and
log σ(n) = k(n) ∼ ϕ(n).

Let w be a factor of length n ≥ 2 of u. As in the proof of Theorem 2, we
consider j, the smallest integer such that w is a factor of ψ(zj+1). By hypothesis,
w is not a factor of ψ(zj) so it intersects ψ(j). There are four cases, partly similar
to the four cases of Theorem 2:

Case 1. Assume ﬁrst that w = w1ψ(j)w2, where w1 is a suﬃx of ψ(zj) and w2 is
a preﬁx of ψ(zj). Then w1 and w2 are entirely deﬁned by their length,
and w itself is entirely deﬁned by h = |w1| and j. As |ψ(j)| ≤ n, we have
j < 2k(n+1), so the number of possibilities for w is at most n2k(n+1).

Case 2. Assume now that w occurs as a factor of ψ(jzj), without being a factor
of ψ(j). Then w = w1w2, where w1 is a suﬃx of ψ(j) and w2 is a preﬁx of
n
ψ(zj). The factor w is entirely determined by w1, so there are
h=1 σ(h)
possibilities. By Lemma 6, this is bounded by n2k(n).

Case 3. Assume now that w occurs as a factor of ψ(zjj), without being a factor
of ψ(j). Then w = w1w2, where w1 is a suﬃx of ψ(zj) and w2 is a
preﬁx of ψ(j). The factor w is entirely determined by w2, so there
n
h=1 π(h) possibilities. By Lemma 6, this is bounded by n(1 +
are
m(n)2k(n+2)).

Case 4. Finally, if w is a factor of ψ(j), necessarily (see case 2 in the proof of
Lemma 4) w can be written as w = w1ew2, where w1 is a suﬃx of
ψ(x(cid:10)log j(cid:11)−1), e = j mod 2 ∈ A2, and w2 is a preﬁx of ψ((cid:13)j/2(cid:14)). We now
discuss on j.

(cid:5)
(cid:5)
Constructing Inﬁnite Words of Intermediate Complexity

183

Case 4a. If j ≥ 2m(n)+1, then n ≤ |ψ(x(cid:10)log j(cid:11)−2)|, and w2 is a preﬁx of
ψ(x(cid:10)log j(cid:11)−2), hence also of u, so it is entirely determined by its
length. Let j(cid:7) be the largest letter such that ψ(j(cid:7)) intersects w1
(viewed as a suﬃx of ψ(x(cid:10)log j(cid:11)−1)): then there is a preﬁx r of zj(cid:1)
such that zj(cid:1) j(cid:7)r is a suﬃx of x(cid:10)log j(cid:11)−1, w1 is a suﬃx of ψ(zj(cid:1) j(cid:7)r),
and w1 is not a suﬃx of ψ(r). There are again two subcases.
Case 4a1. ψ(j(cid:7)r) is a proper suﬃx of w1. Then, as in case 1 above, w1 is
entirely deﬁned by its length, j(cid:7), and |r|. As |ψ(j(cid:7))| < n, we
have j(cid:7) < 2k(n), so the number of possibilities for w is at most
2n22k(n).

Case 4a2. w1 is a suﬃx of ψ(j(cid:7)r). Then w1 = w3ψ(r), where w3 is a suﬃx
of ψ(j(cid:7)), and w is entirely deﬁned by w3, |r|, and e (from which
|w2| can be deduced). The number of possibilities is therefore at
most 2n22k(n).

Case 4b. If j < 2m(n)+1, then 1 ≤ (cid:13)log j(cid:14) ≤ m(n). Given its length, the word
w1 is entirely determined by (cid:13)log j(cid:14), so there are at most m(n) pos-
sibilities for it. There are π(|w2|) possibilities for w2 given its length,
and by Lemma 6 this is bounded by 1 + m(n)2k(n+2). Consequently
the number of possibilities for w is at most 2nm(n)(1+m(n)2k(n+2)).

Summing all these bounds, we get

pu(n) ≤ n2k(n+1) + n2k(n) + n(1 + m(n)2k(n+2)) +

2n22k(n) + 2n22k(n) + 2nm(n)(1 + m(n)2k(n+2))

≤ 12n2m(n)22k(n+2) .

By Lemma 5, m(n)2 (cid:11) n2α so log(12n2m(n)2) grows logarithmically in n, which
is neglectable with respect to ϕ(n). It remains

log pu(n) ∼ k(n + 2) ∼ ϕ(n) .

Lemmas 1, 4, and 7 conclude the proof of Theorem 3.

√

Example. Let ϕ(n) =
2k. The ﬁrst values of ψ(j) and xk are computed below:

n. Then xk is the longest preﬁx of v such that |ψ(xk)| ≤

– by deﬁnition, ψ(0) = 0 and ψ(1) = 1;
– x0 = ε, ψ(x0) = ε,

x1 = 01, ψ(x1) = 01;
– ψ(2) = ψ(x0)0ψ(1) = 01,
ψ(3) = ψ(x0)1ψ(1) = 11,
ψ(4) = ψ(x1)0ψ(2) = 01001,
ψ(5) = ψ(x1)1ψ(2) = 01101,
ψ(6) = ψ(x1)0ψ(3) = 01011,
ψ(7) = ψ(x1)1ψ(3) = 01111;

– x2 = 010, ψ(x2) = 010 (as ψ(0102) = 01001 is too long),

x3 = 01020, ψ(x3) = 010010,

184

Julien Cassaigne

x4 = 0102010, ψ(x4) = 01001010,
x5 = 01020103, ψ(x5) = 0100101011,
x6 = 0102010301, ψ(x6) = 010010101101,
x7 = 01020103010, ψ(x7) = 0100101011010,
x8 = 0102010301020, ψ(x8) = 0100101011010010,
x9 = 010201030102010, ψ(x9) = 010010101101001010,
x10 = x11 = x9 (as |ψ(x94)| = 23 is too long),
x12 = 01020103010201040, ψ(x12) = 010010101101001010010010,
etc. (the knowledge of ψ(0) to ψ(7) is enough to compute up to x181);

– ψ(8) = ψ(x2)0ψ(4) = 010001001, etc.

Then the inﬁnite word u = ψ(v), which starts as follows:

u = 0.1.0.01.0.1.0.11.0.1.0.01.0.1.0.01001.0.1.0.01.0.1.0.11.0.1.0.01 . . .
√

is uniformly recurrent and log pu(n) ∼

n.

References

1. Jean-Paul Allouche, Sur la complexit´e des suites inﬁnies, Bull. Belg. Math. Soc.

1 (1994), 133–143.

2. Georges Blanc and No¨elle Bleuzen-Guernalec, Production en temps r´eel
et complexit´e de structure de suites inﬁnies, RAIRO Inf. Th´eor. Appl. 23 (1989),
195–216.

3. Julien Cassaigne, Special factors of sequences with linear subword complexity,
in Developments in Language Theory II (DLT’95), pages 25–34, World Scientiﬁc,
1996.

4. Julien Cassaigne, Complexit´e et facteurs sp´eciaux, Bull. Belg. Math. Soc. 4

(1997), 67–88.

5. David G. Champernowne, The construction of decimals normal in the scale of

ten, J. London Math. Soc. 8 (1933), 254–260.

6. Andrzej Ehrenfeucht, K. P. Lee, and Grzegorz Rozenberg, Subword
complexities of various classes of deterministic developmental languages without
interaction, Theoret. Comput. Sci. 1 (1975), 59–75.

7. Christian Grillenberger, Constructions of strictly ergodic systems — I. Given

entropy, Z. Wahr. verw. Geb. 25 (1973), 323–334.

8. Pascal Hubert, Complexit´e des suites d´eﬁnies par des billards rationnels, Bull.

Soc. Math. France 123 (1995), 257–270.

9. M. Lothaire, Algebraic Combinatorics on Words, Cambridge University Press,

2002.

10. Marston Morse and Gustav A. Hedlund, Symbolic dynamics, Amer. J. Math.

60 (1938), 815–866.

11. Jean-Jacques Pansiot, Complexit´e des facteurs des mots inﬁnis engendr´es par
morphismes it´er´es, in ICALP ’84, pages 380–389, Lect. Notes Comp. Sci. 172,
Springer-Verlag, 1984.

