Three distance theorems and combinatorics on
words

Pascal Alessandri, Val´erie Berth´e

Abstract

The aim of this paper is to investigate the connection between some
generalizations of the three distance theorem and combinatorics on
words for sequences deﬁned as codings of irrational rotations on the
unit circle. We also give some new results concerning the frequencies
of factors for such sequences.

1 Introduction

,

,

0

{

}

{

{

α
}

, . . . ,

2α
}

nα
For a given α in ]0, 1[, let us place the points
}
{
x
on the unit circle (we mean here the circle of perimeter 1), where
}
denotes the largest
denotes as usual, the fractional part of x (i.e., if
integer not exceeding x,
). These points partition the unit
x
⌋
circle into n + 1 intervals having at most three lengths, one being the
sum of the other two. This property is known as the three distance
theorem and can be seen as a geometric interpretation of good approx-
imation properties of the Farey partial convergents in the continued
fraction expansion of α.

x
}

x
⌋

= x

−⌊

{

{

⌊

The connection between this classical theorem in diophantine ap-
proximation and combinatorics on words is particularly apparent in
the following result, known as the three gap theorem, which is equiv-
alent to the three distance theorem and can be seen as its “dual”:
assume we are given α and β in the interval ]0, 1[, the gaps between
the successive n for which
< β take at most three values, one
being the sum of the other two. It is indeed natural to introduce the
binary sequence with values 0 and 1, deﬁned as the coding of the orbit
of a point of the unit circle under the rotation by angle α with respect
to the intervals [0, β[, [β, 1[ (in particular, if β equals 1
α or α, this
sequence is a Sturmian sequence): the lengths of strings consisting of
0’s and 1’s are thus directly connected with the three gaps. In fact, the
three distance and the three gap theorems have deep relations with the

αn

−

{

}

1

measure-theoretic and topological properties of the dynamical systems
associated with codings of rotations.

The aim of this paper is to review the diﬀerent generalizations of the
three distance and three gap theorems and to emphasize the relation-
ships with combinatorics on words. This paper is organized as follows.
We recall in Section 2 basic deﬁnitions and properties concerning cod-
ings of rotations. We emphasize the connections between frequencies
of factors of given length for such sequences and the lengths of the
intervals obtained by partitioning the unit circle by a set of points in
arithmetical progression. We prove in particular that the three dis-
tance theorem is equivalent to the fact that the frequencies of factors
of given length of a Sturmian sequence take at most three values. Fur-
thermore, this last statement is easily proved by using the notion of
graph of words, which gives us a very simple combinatorial proof of the
three distance theorem. Section 3 is devoted to the study of the three
distance theorem. We introduce the three gap theorem in Section 4.
We will deduce from these two theorems in Section 5 the expression of
the recurrence function of a Sturmian sequence, due to Hedlund and
Morse [40]. Section 6 deals with generalizations of the three distance
and the three gap theorems. We give in Section 7 a direct proof of
a particular case of the two-dimensional version of the three distance
theorem (i.e., that there are at most 5 lengths when the unit circle is
partitioned by the points
n). In Sec-
tion 8, we give a proof of the 3d distance theorem, proved by Chung
and Graham [18, 37] (i.e., that there are at most 3d lengths when the
unit circle is partitioned by the points
d and
0

ki ≤
In each case, we study the connection with frequencies of codings of
rotations. More precisely, we prove that the frequencies of a coding of
an irrational rotation with respect to a partition in two intervals take
ultimately at most 5 values and we deduce from the two-dimensional
version of the three distance theorem that the frequencies of a coding
of an irrational rotation with respect to a partition in d intervals of
the same length take ultimately at most d + 3 values; more generally,
we prove that the frequencies of a coding of an irrational rotation
with respect to a partition into d intervals (not necessarily of the same
length) take ultimately at most 3d values (this result corresponds to
the 3d distance theorem).

kiα + γi}

iα + β

, for 0

, for 0

iα
}

ni).

and

≤

≤

≤

≤

≤

{

}

{

{

i

i

Let us ﬁrst review some of the many related results and applications
of the three distance theorem. We will focus on the theorem itself and
its diﬀerent proofs in Section 3.

As one of the ﬁrst applications the theorem of Hartman [33] (which
answers an earlier question of Steinhaus concerning the circular dis-

2

persion spectrum) has been proved in [53].

Theorem 1 Let 0 < α < 1 be an irrational number and let n be a pos-
itive integer. Let Hn (respectively hn) denote the maximal (respectively
the minimal) length of the n + 1 intervals obtained by partitioning the
unit circle by the points of the set
. If the partial quo-
tients of the regular continued fraction expansion of α are unbounded,
then

iα, 0

≤

≤

−

n

}

1

{

i

lim inf
+
n
→
∞
lim sup
+
n

→
∞
lim inf
+
n
→
∞
lim sup
+
n

→

∞

n.hn = 0,

n.hn = 1,

n.Hn = 1,

n.Hn = +

.
∞

In [21] Del´eglise studies the length L(h) of the smallest closed in-
terval I of the unit circle such that I, 2I, . . . , hI cover the circle. More
precisely, he shows the following result.

Theorem 2 Let I be a closed interval of minimal length L such that
I, 2I, . . . , hI cover the circle; we have, for h

3

≥

L =

(cid:26)

3/(h(h + 2)),
3/(h(h + 2)

−

if h
2),

0 or 1 mod 3,
2 mod 3.

≡
if h

≡

In particular, the function L(h) is equivalent to 3/h2 when h tends
towards inﬁnity.

In [7], Bessi and Nicolas apply the three distance theorem to 2-
highly composite numbers, i.e., if
N2 denotes the set of integers having
only 2 and 3 as prime factors, an integer n in
N2 is said to be a 2-highly
composite number if for any m in
N2 such that m < n, then the number
of divisors of m is strictly less than n. They prove, in particular, that
there exists a constant c such that the number of 2-highly composite
numbers smaller than X is larger than c(log X)4/3.

In [8] Boshernitzan extends the three distance theorem to the case
of interval exchange maps in his proof of Keane’s conjecture, which
states the unique ergodicity of Lebesgue almost all minimal interval
exchange maps. Let us recall brieﬂy the deﬁnition of an interval ex-
change map. Assume we are given λ = (λ1, . . . , λr) in the positive cone
r
in IRr, i.e., λi > 0, for 1
1 λk[
r; it deﬁnes a segment I = [0,
i+1
P
of IR composed of r intervals Ii = [
1
r
i
1 λk[, for 0
≤
−
≤
.
1, 2, . . . , r
and by taking λ0 = 0. Let σ denote a permutation of
}
{
The interval exchange map T associated with λ and σ is deﬁned as

i
0 λk,

P

P

≤

≤

i

3

the map from I to I which exchanges the intervals Ii according to the
permutation σ:

T (x) = x + 

Xj<σ(i)



λσ−1(j) − Xj<i

λi

, for x

Ii.

∈



The n-fold iterate of T is also an interval exchange map of say r(n)
intervals I1, . . . , Ir(n). Boshernitzan proved the following.

Theorem 3 The number of intervals I1, . . . , Ir(n) of diﬀerent length
is not greater than 3(r

1), for all n

1.

−

≥

Let us note that a two interval exchange map is a rotation; hence when
r = 2, this theorem reduces to the three distance theorem.

As another ergodic application, we have the following. In [5] (see
also [12]) topological and measure-theoretic covering numbers (i.e., the
maximal measure of Rokhlin stacks having some prescribed regularity
properties) are computed ﬁrst for the symbolic dynamical systems as-
sociated to the rotation of argument α acting on the partition of the
circle by the point β and then to exchange of three intervals; in this
way, it is proved that every ergodic exchange of three intervals has sim-
ple spectrum, and a new class of exchanges of three intervals having
nondiscrete spectrum is built. Results for irrational rotations of the
torus TT2 can also be obtained, by replacing intervals by Vorono¨ı cells
(see [16]).

The connections between Beatty sequences and the three distance
and three gap theorems, and more precisely with the gaps in the in-
tersection of Beatty sequences, have been investigated by Fraenkel and
Holzman in [26]. We will discuss their results in Section 6.

J. Shallit introduces in [47] a measure of automaticity of a sequence.
This measure counts the number of states in a minimal deterministic
ﬁnite automaton which generates the preﬁx of size n of this sequence.
Let us recall that a sequence has a ﬁnite measure of automaticity if and
only if this sequence is a letter-to-letter projection of a ﬁxed point of a
constant length morphism of a free monoid. The author deduces in [47]
a measure of automaticity of Sturmian codings of rotations from the
three distance theorem, which are shown to have a high automaticity
measure, even when they are ﬁxed points of homomorphism.

Theorem 4 Let 0 < α < 1 be an irrational number with bounded par-
tial quotients. Let un =
1. The automaticity
of the sequence (un)n

, for n
⌊
1 has the same order of magnitude as n1/5.

(n+1)α

nα
⌋

⌋−⌊

≥

≥

Let us also note the following two applications of the three distance
theorem in theoretical computer science. The ﬁrst one deals with mul-
tiplicative hashing, as Fibonacci hashing, and is quoted in [34]. The

4

second one is due to Lef`evre and gives a fast algorithm for computing a
lower bound on the distance between a straight line and the points of a
regular grid. This algorithm is used to ﬁnd worst cases when trying to
round the elementary functions correctly in ﬂoating-point arithmetic
(see [36]).

Langevin studies in [35] the three distance theorem in connection
with a mathematical model of the ventricular parasystole. He proves
in particular the following generalization of the three distance theorem
to lattices.
Theorem 5 Let L be a lattice in IR2. Let I be a bounded interval of IR
L. For any point M of L(I), let S(M )
and let L(I) =
{
= M of L(I) such that M is smaller
denote the smallest point M ′
than M ′, in lexicographic order. Then there exists a basis (U, V ) of the
lattice L such that for any point M of L(I), the diﬀerence S(M )
M
is either equal to U , V or U + V .

(x, y), x

} ∩

−

∈

I

Let us note that this theorem has been generalized by Fried and V. T.
S´os to groups in [28].

Finally, Van Ravenstein studies in [43] the phenomenon of phyl-
lotaxis, i.e., the regular leaf arrangement, which is given by the Fi-
bonacci phyllotaxis for most plants (see also the work of Marzec and
Kappraﬀ in [38]). In [42] Van Ravenstein also applies the three distance
theorem to evaluate some values of the discrepancy of the sequence
(nα)n
∈

IN, for α irrational.

2 Codings of rotations

{

β0 < β1 < . . . < βp

The aim of this section is to introduce some deﬁnitions concern-
ing sequences deﬁned as codings of irrational rotations on the unit
circle, and more precisely measure-theoretic and topological proper-
ties of sequences with values in a ﬁnite alphabet. For p
2, let
F =
be a set of p consecutive points of
1}
the unit circle (identiﬁed in all that follows with [0, 1[ or with the
unidimensional torus IR/ZZ) and let βp = β0. Let α be an irrational
number in ]0, 1[ and let us consider the positive orbit of a point x of
the unit circle under the rotation by angle α, i.e., the set of points
. We denote by IN the set of non-negative integers.
{{
The coding of the orbit of x under the rotation by angle α with re-
is the sequence
spect to the partition
[β0, β1[, [β1, β2[, . . . , [βp
as follows:
1
(un)n
∈

IN deﬁned on the ﬁnite alphabet Σ =

1, βp[
}
−
0, . . . , p
−

αn + x
}

, n

IN

≥

∈

}

{

}

−

{
for 0

k

1.

p

−

≤

≤

un = k

x + nα

} ∈

⇔ {

[βk, βk+1[,

5

6
A coding of the rotation R means the coding of the orbit of a point x
of the unit circle under the rotation R with respect to a ﬁnite partition
of the unit circle consisting of left-closed and right-open intervals.

α
}

For instance, consider the case F =

0, 1

, i.e.,

=

[0, 1

{

{

P

P

−

−

−

−

′ =

]0, 1

α], ]1

α, 1[
}

−
{
α[, [1
, where α is an irrational number in ]0, 1[. We could also
choose to code the orbit of the rotation with respect to the following
. As α is irrational, the two se-
partition:
α, 1]
}
′ are ultimately
quences obtained by coding with respect to
equal. Such sequences are called Sturmian sequences (such a coding is
called a Sturmian coding). Sturmian sequences have received consider-
able attention in the literature. We refer the reader to the impressive
bibliography of [9]. A recent account on the subject can also be found
in [6]. The most famous Sturmian sequence is the Fibonacci sequence
1, x = α), where τ = (√5 + 1)/2 denotes the golden ratio;
(α = τ
this sequence is the ﬁxed point of the following substitution

or to

−

P

P

σ(1) = 10, σ(0) = 1.

is a
A
⋆, extended
⋆ by concatenation, or in other words, a homomorphism of the free

Let us recall that a substitution deﬁned on the ﬁnite alphabet
map from
to
A
monoid

to the set of words deﬁned on

, denoted by

A
⋆.

A

A

The results stated for codings of rotations with respect to left-
closed and right-open intervals are obviously true for left-open and
right-closed partitions.

A

2.1 Complexity and frequencies of codings of rota-
tions

w
|

A factor of the inﬁnite sequence u is a ﬁnite block w of consecutive
un+d; d is called the length of w, denoted
letters of u, say w = un+1 · · ·
by
. Let p(n) denote the complexity function of the sequence u with
|
values in a ﬁnite alphabet: it counts the number of distinct factors of
given length of the sequence u. For more information on the subject,
we refer the reader to the survey [2].

With the above notation, consider a coding u of the orbit of a
point x under the rotation by angle α with respect to the partition
[β0, β1[, [β1, β2[, . . . , [βp
. Let Ik = [βk, βk+1[ and let R denote
{
wn deﬁned on the alphabet
the rotation by angle α. A ﬁnite word w1 · · ·
Σ =
is a factor of the sequence u if and only if there
}
exists an integer k such that

1, βp[
}

0, 1, . . . , p

−

{

1

−

x + kα

} ∈

{

I(w1, . . . , wn) =

1

n

−

\j=0

R−

j(Iwj+1 ).

6

As α is irrational, the sequence (
IN is dense in the unit
{
circle, which implies that w1w2 . . . wn is a factor of u if and only if
I(w1, . . . , wn)
. In particular, the set of factors of a coding does
not depend on the initial point x of this coding. Furthermore, the
connected components of these sets are bounded by the points

x + nα
}

)n
∈

=

∅

k(1

α) + βi}

, for 0

k

n

1, 0

i

p

1.

{

−

≤

≤
Let us recall that the frequency f (B) of a factor B of a sequence is
the limit, if it exists, of the number of occurrences of this block in the
ﬁrst k terms of the sequence divided by k. Thus the frequency of the
factor w1 . . . wn exists and is equal to the density of the set

−

−

≤

≤

k

{

| {

x + kα

} ∈

I(w1, . . . , wn)
}

,

)n
∈

which is equal to the length of I(w1, . . . , wn), by uniform distribution
IN. These sets consist of ﬁnite unions of
of the sequence (
x + nα
{
}
intervals. More precisely, if for every k, βk+1 −
α),
then these sets are connected; if there exists K such that βK+1 −
α), then the sets are connected except for w1 . . . wn
βK > sup(α, 1
of the form an
K denotes the word of length
n obtained by successive concatenations of the letter aK). Let us
βK >
note that there exists at most one integer K satifying βK+1 −
sup(α, 1
α). We thus have the following lemma which links the three
distance theorem and related results to the frequencies of codings of
rotations.

K (see [1]) (the notation an

βk ≤

sup(α, 1

−

−

−

Lemma 1 Let u be a coding of a rotation by irrational angle α on the
unit circle with respect to the partition

[β0, β1[, [β1, β2[, . . . , [βp

−

1, βp[
}

,

{

such that the lengths of the intervals of the partition are less than or
equal to sup(α, 1
α). Then the frequencies of factors of length n of
the sequence u are equal to the lengths of the intervals bounded by the
points

−

k(1

α) + βi}

, for 0

k

n

1, 0

i

p

1.

{

−
In particular, if the partition is equal to

≤

≤

−

, i.e.,
if u is a Sturmian sequence, the intervals I(w1, . . . , wn) are exactly the
(n + 1) intervals bounded by the points

α, 1[
}

−

−

{

≤
−
α[, [1

≤
[0, 1

0,

(1

α)
}

−

{

, . . . ,

{

(n(1

.

α)
}

−

Therefore there are exactly n+1 factors of length n and the complexity
of a Sturmian sequence satisﬁes p(n) = n+1, for every n. Furthermore,

7

6
the lengths of these intervals are equal to the frequencies of factors of
length n.

In fact, this complexity function characterizes Sturmian sequences.
Indeed, any sequence of complexity p(n) = n + 1, for every n, is a
Sturmian sequence, i.e., there exists α irrational in ]0, 1[ and x such
that this sequence is the coding of the orbit of x under the rotation
α, 1[
by angle α with respect either to the partition
}
{
(see [40]) (the coding of the orbit of α is
or
called the characteristic sequence of α). Note that a sequence whose
complexity satisﬁes p(n)
n, for some n, is ultimately periodic (see
[19] and [39]). Sturmian sequences thus have the minimal complexity
among sequences not ultimately periodic. Sturmian sequences are also
characterized by the following properties.

α, 1]
}

α[, [1

α], ]1

]0, 1

[0, 1

≤

−

−

−

−

{

•

•

Sturmian sequences are exactly the non-ultimately periodic bal-
anced sequences over a two-letter alphabet. A sequence is bal-
anced if the diﬀerence between the number of occurrences of a
letter in any two factors of the same length is bounded by one in
absolute value.

Sturmian sequences are codings of trajectories of irrational initial
slope in a square billiard obtained by coding horizontal sides by
the letter 0 and vertical sides by the letter 1.

In the general case of a coding of an irrational rotation, the complexity
has the form p(n) = an + b, for n large enough (see Theorem 10 below
and [1], for the whole proof). The converse is not true: every sequence
of ultimately aﬃne complexity is not necessarily obtained as a coding of
rotation. Didier gives in [23] a characterization of codings of rotations.
See also [46], where Rote studies the case of sequences of complexity
p(n) = 2n, for every n. However, if the complexity of a sequence u has
the form p(n) = n + k, for n large enough, then u is the image of a
Sturmian sequence by a morphism, up to a preﬁx of ﬁnite length (see
for instance [22] or [1]).

2.2 The graph of words

The aim of this section is to introduce the Rauzy graph of words of
a sequence, in order to obtain results concerning the frequencies of
factors of this sequence. This follows an idea of Dekking who expressed
the block frequencies for the Fibonacci sequence, by using the graph of
words (see [20] and also [8]). Note that Boshernitzan also introduces
in [8] a graph for interval exchange maps (homeomorphic to the Rauzy
graph of words) in order to prove Theorem 3, which can be seen as a
result on frequencies.

8

O

O

A

A

IN and

Let us note that precise knowledge of the frequencies of a sequence
allows a precise description of the
with values in a ﬁnite alphabet
measure associated with the dynamical system (
(u), T ): T denotes
IN the
here the one-sided shift which associates to a sequence (un)n
∈
(u) is the orbit closure under the shift T
sequence (un+1)n
∈
IN, equipped with the product of the discrete
of the sequence u in
topologies (it is easily seen that
(u) is the set of sequences of factors
belonging to the set of factors of u). Indeed, we deﬁne a probability
(u) as follows: the measure µ is the
measure µ on the Borel sets of
unique T -invariant measure deﬁned by assigning to each cylinder [w]
(u) of preﬁx w, the frequency of
corresponding to the sequences of
. Let us note that a dy-
w, for any ﬁnite block w with letters from
namical system obtained via a coding of irrational rotation is uniquely
ergodic, i.e., there exists a unique T -invariant probability measure on
this dynamical system, which is thus determined by the block frequen-
cies.

A

O

O

O

The Rauzy graph Γn of words of length n of a sequence with values
in a ﬁnite alphabet is an oriented graph (see, for instance, [41]), which is
a subgraph of the de Bruijn graph of words. Its vertices are the factors
of length n of the sequence and the edges are deﬁned as follows: there is
an edge from U to V if V follows U in the sequence, i.e., more precisely,
if there exists a word W and two letters x and y such that U = xW ,
V = W y and xW y is a factor of the sequence (such an edge is labelled
by xW y). Thus there are p(n + 1) edges and p(n) vertices, where p(n)
denotes the complexity function. A sequence is said to be recurrent
if every factor appears at least twice, or equivalently if every factor
appears an inﬁnite number of times in this sequence. For instance,
codings of rotations are recurrent. Note that the Rauzy graphs of words
of a sequence are always connected; furthermore, they are strongly
connected if and only if this sequence is recurrent.

If B is a factor, then a letter x such that Bx (respectively xB) is
also a factor is called right extension (respectively left extension). Let
U be a vertex of the graph. Denote by U + the number of edges of
Γn with origin U and U − the number of edges of Γn which end vertex
U . In other words, U + (respectively U −) counts the number of right
(respectively left) extensions of U . Note that

p(n + 1)

p(n) =

−

(U +

1) =

−

(U −

1),

−

XU
∈

V (Γn)

XU
∈

V (Γn)

where V (Γn) is the vertex set of Γn.

In this section we restrict ourselves to sequences with values in a
ﬁnite alphabet, for which the frequencies exist. Note that the function
which associates to an edge labelled by xW y the frequency of the

9

factor xW y is a ﬂow. Indeed, it satisﬁes Kirchhoﬀ’s current law: the
total current ﬂowing into each vertex is equal to the total current
leaving the vertex. This common value is equal to the frequency of the
word corresponding to this vertex. Let us see how to deduce, from the
topology of a graph of words, information on the number of frequencies
for factors of given length. We will use the following obvious result.

Lemma 2 Let U and V be two vertices joined by an edge such that
U + = 1 and V − = 1. Then the two factors U and V have the same
frequency.

A branch of the graph Γn is a maximal directed path of consecutive

vertices (U1, . . . , Um) (possibly m = 1), satisfying

U +

i = 1,

for i < m, U −i = 1,

for i > 1.

Therefore, the vertices of a branch have the same frequency and the
number of frequencies of factors of given length is bounded by the
number of branches of the corresponding graph, as expressed below
(for a proof of this result due to Boshernitzan, see [8]).

Theorem 6 For a recurrent sequence of complexity function (p(n)),
the frequencies of factors of given length, say n, take at most 3(p(n +
1)

p(n)) values.

−

Remark In fact, on can prove the following: the frequencies of fac-
p(n) + rn + ln values, where rn
tors of length n take at most p(n + 1)
(respectively ln) denotes the number of factors having more than one
right (respectively left) extension.

−

We deduce from this theorem that if p(n + 1)

p(n) is uniformly
bounded with n, the frequencies of factors of given length take a ﬁnite
number of values. Indeed, using a theorem of Cassaigne quoted below
(see [10]), we can easily state the following corollary.

−

Theorem 7 If the complexity p(n) of a sequence with values in a ﬁnite
alphabet is sub-aﬃne then p(n + 1)

p(n) is bounded.

−

Corollary 1 If a sequence over a ﬁnite alphabet has a sub-aﬃne com-
plexity, then the frequencies of its factors of given length take a ﬁnite
number of values.

Examples of sequences with sub-aﬃne complexity function include the
ﬁxed point of a uniform substitution (i.e., of a substitution such that
the images of the letters have the same length), the coding of a rotation
or the coding of the orbit of a point under an interval exchange map
with respect to the intervals of the interval exchange map.

10

2.3 Frequencies of factors of Sturmian sequences

In particular, in the Sturmian case (p(n) = n + 1, for every integer n),
Theorem 6 implies the following result (see [3]).

Theorem 8 The frequencies of factors of given length of a Sturmian
sequence take at most three values.

Consider a Sturmian sequence of angle α. We have seen in Section 2.1
that the frequency of a factor w1 . . . wn of u is equal to the length of
the interval

I(w1, . . . , wn) =

R−

j(Iwj+1 ),

n

1

−

\j=0

and that these sets I(w1, . . . , wn) are exactly the intervals bounded by
the points

0,

1

{

−

α
}

, . . . ,

n(1

.

α)
}

−

{

We deduce from Theorem 8 that the lengths of the intervals
I(w1, . . . , wn), and thus the lengths of the intervals obtained by placing
the points 0,
on the unit circle, take at most
α)
}
three values. Hence Theorem 8 is equivalent to the three distance
theorem and provides a combinatorial proof of this result.

, . . . ,

α
}

n(1

−

−

{

1

{

Remarks
In fact this point of view, and more precisely the study
of the evolution of the graphs of words with respect to the length n of
the factors, allows us to give a proof of the most complete version of
the three distance theorem as given in [53] (for more details, the reader
is referred to [3]).

3 The three distance theorem

The three distance theorem was initially conjectured by Steinhaus, ﬁrst
proved V. T. S´os (see [53] and also [52]), and then by ´Swierczkowski
[56], Sur´anyi [55], Slater [51], Halton [31]. More recent proofs have also
been given by Van Ravenstein [44] and Langevin [35]. A survey of the
diﬀerent approaches used by these authors is to be found in [44, 51, 35].
In the literature this theorem is called the Steinhaus theorem, the three
In order to avoid any
length, three gap or the three step theorem.
ambiguity, we will always call it the three distance theorem, reserving
the name three gap for the theorem introduced in the next section.

Three distance theorem Let 0 < α < 1 be an irrational number
n, partition the
and n a positive integer. The points
unit circle into n + 1 intervals, the lengths of which take at most three
values, one being the sum of the other two.

, for 0

iα
}

≤

≤

{

i

11

)k

More precisely, let ( pk
qk

IN be the sequences of con-
IN and (ck)k
vergents and partial quotients associated to α in its continued frac-
tion expansion (if α = [0, c1, c2, . . .], then pn
= [0, c1, . . . , cn]). Let
qn
pk). Let n be a positive integer. There exists a
ηk = (
−
unique expression for n of the form

1)k(qkα

−

∈

∈

n = mqk + qk

1 + r,

−

with 1
≤
points 0,

ck+1 and 0
, . . . ,
2α
}

m
≤
,
α
{
}
qk of them have length ηk (which is the largest of the three

r < qk. Then, the circle is divided by the
into n + 1 intervals which satisfy:

≤
nα
}

{

{
n + 1
lengths),

−

•

•

r + 1 have length ηk
qk −
Remarks

•

(r + 1) have length ηk

mηk,

1 −

−

1 −

−

(m

−

1)ηk.

•

0, 1

One can reformulate this result in terms of n-Farey points. Let
us recall that an n-Farey point is a rational element p
q of [0, 1]
n and p, q are coprime (see [32] for
such that p
instance). Note that the two successive n-Farey points, say p(1)
q(1)
and p(2)
, with
the above notation. The three distance theorem states that the
lengths of the intervals belong to the set

q(2) , satisfying p(1)

q(1) < α < p(2)

and mpk+pk−1
mqk+qk−1

q(2) are pk

≤

≤

≥

qk

q

p(2)

{

−

αq(2), αq(1)

p(1), α(q(1)

q(2)) + p(2)

p(1)

.

}

−

−

−

•

As α is irrational, the three lengths are distinct. The third length
in the above theorem, which is the largest since it is the sum of
the two others, appears if and only if

n

= q(1) + q(2)

1 = (m + 1)qk + qk

1.

1 −

−

−

Thus there are inﬁnitely many integers n for which there are only
two lengths. The other two lengths do always appear.

•

The structure and the transformation rules for the partitioning in
two-length intervals are studied in details in [44]. Furthermore,
in [45] van Ravenstein, Winley and Tognetti prove the follow-
ing: for α having as sequence of partial quotients the constant
sequence aaaa
, label by large and small the lengths of inter-
1, where qn
vals of the partition
is the denominator of a reduced convergent of α (there are only
two lengths in this case); this binary ﬁnite sequence of lengths is

qn + qn

, for 0

iα
}

1 −

· · ·

≤

≤

{

−

i

12

6
a preﬁx after a permutation of the characteristic sequence of α
(i.e., the Sturmian coding of the orbit of α). For a precise study
of the limit points of these ﬁnite binary sequences (coresponding
to the two-length case), see [48].

In the two-length case, it is easily seen that the largest length
is less than or equal to twice the second one. In [14] (see also
[15, 16]) Chevallier extends this result to the two-dimensional
torus TT2, by studying the notion of best approximation.
The point
(n + 1)α
}
the partition of the unit circle by the points

belongs to an interval of largest length in
n.

, for 0

{

i

iα
}

{

≤

≤

The three distance theorem is a geometric illustration of the prop-
erties of good approximation of the n-Farey points. Indeed, the
two intervals containing 0 are of distinct lengths and their lengths
are the two smallest. We thus have

αq(1)

−

p(1) = inf

{

kα,

for 0

k

n

}

≤

≤

and

p(2)

αq(2) = 1

sup
{
For a deeper study of the rational case, the reader is referred for
instance to [51].

for 0

kα,

≤

−

≤

−

n

k

}

.

•

•

•

•

4 The three gap theorem

The following theorem, called the three gap theorem, is in some sense
the dual of the three distance theorem. This theorem was ﬁrst proved
by Slater (see [49] and see also [50, 51]), in the early ﬁfties, whereas
the ﬁrst proofs of the three distance theorem date back to the late
ﬁfties. For other proofs of the three-gap theorem, see also [25], and
more recently, [58] and [35].

The formulation of the three gap theorem quoted below is due to
Slater. Following the notation of [51], let ki be the sequence of integers
k satisfying kα < β. Then any diﬀerence ki+1 −
ki is called a gap.
Moreover, the frequency of a gap is deﬁned as its frequency in the
sequence of the successive gaps (ki+1 −
Three gap theorem Let α be an irrational number in ]0, 1[ and
let β
]0, 1/2[. The gaps between the successive integers j such that
∈
< β take at most three values, one being the sum of the other
αj
}
{
two.
More precisely, let ( pk
qk

IN be the sequences of the
IN and (ck)k
convergents and partial quotients associated to α in its continued frac-
1)k(qkα
pk). There exists a unique
tion expansion. Let ηk = (

ki)i
∈

IN.

)k

∈

∈

−

−

13

expression for β of the form

β = mηk + ηk+1 + ψ,

with k
m
1

≤
jα

{

} ∈

1, otherwise,
0, 0 < ψ
ck+1. Then, the gaps between two successive j such that

ηk, and if k = 0, 1

c1 −

m

≤

≤

≤

≥
≤
[0, β[ satisfy the following:

the gap qk has frequency (m
the gap qk+1 −
the gap qk+1 −

mqk has frequency ψ,
(m

1)qk has frequency ηk −

1)ηk + ηk+1 + ψ,

ψ.

−

−

Remarks

Suppose that α is an irrational number. By density of the se-
IN, this theorem still holds when considering the
quence (
{
gaps between the successive integers k such that
I, where
αk
I denotes any interval of the unit circle of length β.

nα
}

)n
∈

} ∈

{

Furthermore, the third gap, which is the largest, can have fre-
quency 0, when ηk = ψ, with the above notation. This means
that this gap does not appear at all, as a consequence of the
uniform distribution of the sequence (
{

IN in the circle.

The other two gaps do always appear (inﬁnitely often, in fact,
because of their positive frequencies) and are shown to be equal
to the smallest positive integers l1 and l2 such that
< β
and

β (see [51]).

l1α
}

nα
}

)n
∈

> 1

{

l2α
}

{

−

The study of the rational case proves the equivalence between
the three distance and the three gap theorems, as observed by
Slater [51] in the case of an open interval and by Langevin, for
any interval, in [35].

•

•

•

•

•

•

•

4.1 Connectedness index

Let u = (un)n
∈
with respect to the partition

IN be a coding of a rotation by irrational angle 0 < α < 1

=

[β0, β1[, [β1, β2[, . . . , [βp

{

P
in
seen
2.1
the
1
n
j(Iwj+1 ), where Ik = [βk, βk+1[, for 0
j=0 R−
−

Section

−

.

1, βp[
}
that

sets
j

1, are connected except for w1 . . . wn of the form an

≤
≤
K, where K
(if such an interval exists) of

have

We
I(w1, . . . , wn) =
p
T
denotes the index of the interval of
length greater than sup(α, 1

α).

−

P

−

Let us suppose that there exists an interval of

of length L greater
α and index K, say. We deduce from the three gap theorem

P

than 1

−

14

that the set of integers n such that an
K is a factor of the sequence u is
bounded. More precisely, let us deﬁne n(1) as the largest integer n such
K is a factor of the sequence u. We will call the integer n(1) the
that an
has
index of connectedness of the sequence u. (If every interval of
length smaller than or equal to sup(α, 1
α) then the connectedness
index of u is equal to 1.) The three gap theorem enables us to give an
exact expression for the connectedness index. Indeed n(1) + 1 is the
<
largest gap between the consecutive values of k for which 0 <
1

L. We thus have the following.

kα
}

−

P

{

−

Theorem 9 Let u = (un)n
IN be a coding of the rotation by irra-
∈
of length
tional angle α. Suppose that there exists an interval of
L > sup(α, 1
IN be the sequences of con-
IN and (ck)k
)k
vergents and partial quotients associated to α in its continued fraction
expansion. Let ηk = (

α). Let ( pk
qk

pk). Write

1)k(qkα

−

P

∈

∈

−

−
1

L = mηk + ηk+1 + ψ,

−
with k
ηk and 1
1, 0 < ψ
n(1) of the sequence u satisﬁes

≤

≥

m

≤

≤

ck+1. The connectedness index

n(1) = qk+1 −

(m

n(1) = qk+1 −

mqk −

n(1) = qk −

1)qk −

1, if ψ

= ηk,

−
1, if ψ = ηk and m < ck+1,

1, if ψ = ηk and m = ck+1.

4.2 Applications

Precise knowledge of the connectedness index is useful, as shown by
the following. Indeed Lemma 1 can be rephrased as follows.

Lemma 3 Let u be a coding of an irrational rotation on the unit cir-
cle with respect to the partition
. The
n(1), where n(1) denotes the
frequencies of factors of u of length n
connectedness index, are equal to the lengths of the intervals bounded
by the points

[β0, β1[, [β1, β2[, . . . , [βp

1, βp[
}

≥

{

−

k(1

{

α) + βi}

−

, for 0

k

n

−

≤

≤

1, 0

i

≤

≤

p

−

1.

The complexity of a coding on p letters of an irrational rotation
ultimately has the form p(n) = an + b, where a
p, and depends
on the algebraic relations between the angle and the lengths of the
intervals of the coding. More precisely, we have the following theorem
proved in [1].

≤

15

6
Theorem 10 Let u = (un)n
∈
R of irrational angle α with respect to the partition

IN be a coding of the irrational rotation

=

{

P

[β0, β1[, [β1, β2[, . . . , [βp

−

1, βp[
}

.

Let (kn)n
∈

IN be the sequence deﬁned by

k0 = p = card(F ),

k(βi) /
∈

F

.

kn = card
{

βi ∈

F ;

k

[1 . . . n], R−

∈
Let a be the limit of this sequence, n(2) the smallest index such that
kn = a, and let

∀

}

b =

n(2)

−

Xi=0

1

(ki −

a).

Let n(1) denote the connectedness index of u.

If n

≥

ﬁes

max(n(1), n(2)), then the complexity of the sequence u satis-

p(n) = an + b.

Remarks

•

•

Note that if 1, α, β1, . . . , βp are rationally independent, then
n(2) = 0, b = 0 and a = p.

Theorem 10 answers the question of the existence of sequences
of ultimately aﬃne complexity (for more details, the reader is
referred to [1], see also the result of Cassaigne in [11]).

4.3 Beatty sequences

⌋

⌊

αn + ρ

, where α and ρ are real numbers such that α

The connections between the three gap theorem and the Beatty se-
quences have been investigated by Fraenkel and Holzman in [26]. Let
IN of the
us recall that a Beatty sequence is a sequence u(α, ρ) = (un)n
∈
form un =
1.
The number α is called the modulus and ρ is called the residue or inter-
cept. For an impressive bibliography on the subject, we refer the reader
to [27] and [54]. Fraenkel and Holzman have noticed in [26] that the
three gap theorem answers the question of the gaps in the intersection
of a Beatty sequence and an arithmetical sequence (an + c)n
IN, for
∈
a a positive integer and c an integer. This result has been obtained
independently by Wolﬀ and Pitman in [58]. By intersection of the two

≥

16

Beatty sequences s = (sn)n
∈
increasing sequence u deﬁned as:

IN and t = (tn)n
∈

IN, we mean the strictly

un, n

IN

=

u,

k, l

{

∈

∈
Hence a gap in the intersection denotes the diﬀerence between two
distinct elements of the intersection.

∃

}

{

IN such that u = sk = tl}

.

Note that Beatty sequences and Sturmian sequences are related: let
u be a Beatty sequence of modulus α and residue ρ; the characteristic
sequence (vn)n
∈

IN of u deﬁned as

vn = 1 if and only if there exists m such that n =

αm + ρ

⌋

⌊

is the Sturmian sequence obtained as the coding of the orbit of
under the rotation by angle 1/α, with respect to the partition
1/α], ]1
m + 1 = 1 +
1/α(n + 1)

. Indeed, if n =
, and if

1/α(n + 1)
−
α(m + 1) + ρ

ρ/α
⌉
n/α
=

, then
< n <

⌋
⌋

⌈
⌊

−

.

αm + ρ
⌊
αm + ρ
⌊
ρ/α
⌉

1/α, 1]
}
n/α
−
ρ/α
⌉

⌈
−

−

⌈

⌈

⌋

ρ/α

−
]0, 1
−
{
=
ρ/α
⌉
, then

5 The recurrence function

Let us deduce now from the three distance and three gap theorems a
simple proof of the following result originally due to Morse and Hed-
lund concerning the recurrence function of a Sturmian sequence (see
[40]).

Recall that a sequence u is called minimal or uniformly recurrent
if every factor of u appears inﬁnitely often and with bounded gaps or,
equivalently, if for any integer n, there exists an integer m such that
every factor of u of length m contains every factor of u of length n.
Note that it is equivalent (see [30]) to the minimality of the dynamical
(u) is dense, or
system (
equivalently every sequence in the orbit closure of u has the same set
of factors as u.

(u), T ), i.e., the orbit of every element of

O

O

The recurrence function ϕ of a minimal sequence u is deﬁned by:

ϕ(n) = min
{

m

IN such that

B

Lm,

A

Ln, A is a factor of B

∈

}
∈
where Ln denotes the set of factors of u of length n, i.e., ϕ(n) is the size
of the smallest window that contains all factors of length n whatever
its position on the sequence.

∈

∀

∀

Theorem 11 Let u be a Sturmian sequence with angle α. Let (qk)k
IN
denote the sequence of denominators of the convergents of the continued
fraction expansion of α. The recurrence function ϕ of this sequence
satisﬁes for any non zero integer n:

∈

ϕ(n) = n

1 + qk + qk

−

−

1, where qk

n < qk.

1 ≤

−

17

0, 1

∈ {

IN be a Sturmian sequence.
Proof of Theorem 11 Let u
There exist a real number x and an irrational number α in ]0, 1[ such
that un = 0
I0, with I0 = [0, α[ or I0 =]0, α] (see Section
2.1). Let I1 = [α, 1[ (respectively ]α, 1]) if I0 = [0, α[ (respectively
I0 =]0, α]). Let us denote by R the rotation of the circle by angle α.
Assume we are given a positive integer n. We have seen in Section 2.1
appears in u if and only if
that the word w1w2 . . . wn deﬁned on

x+ nα

⇔ {

0, 1

} ∈

}

{

}

I(w1, . . . , wn) =

1

n

−

\j=0

R−

j(Iwj+1 )

=

.

∅

We deduce from this that every Sturmian sequence of angle α has the
same factors as u and thus belongs to the orbit closure of u. Conversely,
each sequence of the orbit closure of u is a Sturmian sequence of angle
α. Hence the closed orbit of any Sturmian sequence is equal to the set of
all Sturmian sequences of the same angle. This implies the minimality
of any Sturmian sequence and that Sturmian sequences of the same
angle have the same recurrence function; hence we can suppose here
that x = 0.

Theorem 11 can easily been deduced from the following two lem-

mata. We omit the proof of Lemma 5 which is straightforward.

Lemma 4 Let δn be the smallest length of the nonempty intervals
. Let ln be the greatest
I(w1, . . . , wn), where w1, . . . , wn belong to
}
[0, δn[. We have
kα
gap between the succesive integers k such that
{

0, 1

} ∈

{

ϕ(n) = n

1 + ln.

−

Lemma 5 Let (qk)k
IN denote the sequence of denominators of the
convergents of the continued fraction expansion of α. Let k be an
n < qk. Then we have
integer such that qk

∈

−

1 ≤
δn = ηk

1 and ln = qk + qk

1.

−

−

Proof of Lemma 4 A set of points is said to visit an interval if one
of these points belongs to this interval. By deﬁnition of ln, every set of
ln consecutive points of the sequence (
IN visits every interval of
{
length δn (see Remark 4). Therefore they visit every nonempty interval
of the form I(w1, . . . , wn), by deﬁnition of δn. Let B be a factor of u of
1 + ln; there exists an integer K such that B corresponds to
length n
the n
. The
, . . . ,
Kα
}
set of the ln ﬁrst points of this sequence of points visits every interval
of the form I(w1, . . . , wn), thus B contains every factor of u of length
1 + ln.
n. This implies that ϕ(n)

1+ln consecutive points

1+ln −

1)α
}

kα
}

(K +n

)k

−

−

−

n

{

{

∈

≤

−

18

6
1 points of the sequence (
{

By deﬁnition of ln and by density of (
{
kα
}

)k
IN, there exists a
IN which do not visit
sequence of ln −
an interval of the form I(w1, . . . , wn) of length δn; therefore, there
2 + n which does not contain the
exists a factor of u of length ln −
factor w1 . . . wn. This shows that ϕ(n)
1 + ln. The lemma is
thus proved.

kα
}
)k
∈

−

≥

n

∈

Remark Note that in the case of the Fibonacci sequence (α =
√5
−
2

), the recurrence function satisﬁes, for Fk

1 < n

Fk,

1

−

≤

ϕ(n) = n

1 + Fk+1,

−

where (Fn)n
∈
with F0 = 1 and F1 = 2.

IN denotes the Fibonacci sequence Fn+1 = Fn + Fn

1,

−

This result is extended in [13] to the ﬁxed point of the substitution
σ introduced by Rauzy which generalizes the Fibonacci substitution
and deﬁned by σ(0) = 01, σ(1) = 02, σ(2) = 0.

Theorem 12 Let Tn denote the so-called Tribonacci sequence deﬁned
as follows: Tk+3 = Tk+2 + Tk+1 + Tk, with T0 = 0, T1 = 0, T1 = 1. The
recurrence function ϕ of the ﬁxed point beginning with 0 of the Rauzy
substitution satisﬁes for any positive integer n:

ϕ(n) = n

−

1 + Tk+6, where

k+1

X0

Ti < n

k+2

≤

X0

Ti.

6 Higher dimensional generalisations

6.1 Two-dimensional generalisations and Beatty
sequences

Let us consider now some two-dimensional versions of the three dis-
tance and three gap theorems. Such generalisations were introduced by
Fraenkel and Holzman in [26] in order to give an upper bound for the
number of gaps in the intersection of two Beatty sequences. They ﬁrst
reduce this problem to a two-dimensional version of the three distance
theorem, conjectured by Simpson and Holzman and proved by Geelen
and Simpson (see [29]). Then they deduce from this theorem a bound
for the number of gaps in the intersection of two Beatty sequences,
when at least one of the moduli is rational.

Let us ﬁrst give the two-dimensional version of the three gap the-
orem introduced by Fraenkel and Holzman. We will use the same
means
notation as in [26]: for any pair of real numbers (x, y),

(x, y)
}

{

19

the equivalence class of (x, y) mod ZZ2, i.e.,
torus TT2.

(x, y)
}

{

belongs to the

Theorem 13 Let α1, α2, β1, β2, µ1 and µ2 be real numbers in [0, 1[.
The gaps between the successive values of the integers n such that the
following points of the torus TT2

belong to the rectangle

(nα1, nα2)
}

{

=

(x, y)
}

; µ1 −

{{

R

β1 < x

µ1, µ2 −

≤

β2 < y

µ2}

≤

take a ﬁnite number of values which depend only on α1, α2, β1 and β2.
Furthermore, if at least one of the two angles α1 and α2 is rational,
then the number of gaps is bounded by q + 3, where q is the minimum
of the denominators of α1 and α2 in lowest terms (the denominator of
an irrational number is considered as +

).

∞

Let us state now the two-dimensional version of the three distance

theorem proved in [29] by Geelen and Simpson.

Theorem 14 Assume we are given two real numbers α1, α2 and two
positive integers n1, n2. The set of points

{

iα1 + jα2 + ρ, 0

n2 −
≤
partitions the unit circle into intervals having at most min
lengths.

n1 −

1, 0

≤

≤

≤

j

i

1

}
n1, n2}

{

+ 3

Note that the bound min
+ 3 is not the best possible when n1
{
or n2 = 1. Indeed, in this case, the statement reduces to the three
distance theorem. For a discussion on the achievability of the bound,
the reader is referred to [29].

n1, n2}

Fraenkel and Holzman have proved in [26] that Theorems 13 and
14 together answer the question of the intersection of two Beatty se-
quences, when at least one modulus is rational. We deﬁne a gap in
the intersection of two Beatty sequences to be a diﬀerence between
two successive elements of the intersection, and an index-gap to be the
diﬀerence between the two corresponding indices in the same Beatty
sequence.

)n
∈

IN and (
⌊

nα1+ρ1⌋

Theorem 15 Let (
IN be two Beatty
⌊
sequences, with at least one of the two moduli α1 and α2 rational. Let q
denote the minimum of the denominators of α1 and α2 in lowest terms
). The
(the denominator of an irrational number is considered as +
number of gaps and index-gaps in the intersection is bounded by q + 3,
if q

2, and bounded by 3 otherwise.

nα2+ρ2⌋

)n
∈

∞

≥

20

Fraenkel and Holzman show furthermore that this bound is achievable
and that the number of gaps can be made arbitrarily large, when at
least one of the moduli is rational.

6.2 Combinatorial applications

Now let us review some applications of Theorems 13 and 14. For
instance we can deduce the following result for the intersection of two
Sturmian sequences.

Theorem 16 Let s = (sn)n
IN be two Sturmian
∈
sequences. The number of gaps between the successive integers n such
that sn = tn is ﬁnite.

IN and t = (tn)n
∈

IN and t = (tn)n
∈

Proof Let s = (sn)n
IN be two Sturmian sequences
∈
J0, J1}
.
and
of angles α and β, with corresponding partitions
{
in TT2
(nα, nβ)
The gaps between the integers n such that the points
}
J0 (respectively I1×
J1) take a ﬁnite number
belong to the rectangle I0×
of values, hence so do the gaps between the successive integers n such
in TT2 belong to the set I0 ×
J1.
(nα, nβ)
that the points
}

I1 ×
We also deduce from Theorem 14 and Lemma 3 the following.

I0, I1}
{

J0 ∪

{

{

Theorem 17 Let u be a coding of the irrational rotation by angle
0 < α < 1 with respect to a partition into d intervals of length 1/d.
n(1), d
take at most
The frequencies of factors of u of length n
}
d + 3 values, where n(1) denotes the connectedness index.

sup
{

≥

Proof This result is a direct application of Lemma 3 and Theorem
14. Indeed, the intervals I(w1, . . . , wn) (corresponding to the factors
w1 . . . wn of length n) are bounded by the points
1
i

α) + j/d, 0

1, 0

i(1

−

≤

n

d

{

j

.

≤

−

≤

≤

−

}

Vuillon has introduced in [57] two-dimensional generalisations of
Sturmian sequences obtained by considering the approximation of a
plane of irrational normal by square faces oriented along the three
coordinates planes. Theorem 14 can also be applied to give an upper
bound for the number of frequencies of blocks of a given size for such
double sequences (see [4]).

We will give in Section 7 a direct combinatorial proof of Theorem
14 in the particular case min
= 2, and give an interpretation
n1, n2}
in terms of frequencies of binary codings: the frequencies of the factors
of given length of a coding of an irrational rotation with respect to a
partition in two intervals take ultimately at most 5 values.

{

21

6.3 The 3d distance theorem

Let us consider another generalisation of the three distance theorem,
known as the 3d distance theorem. This result, conjectured by Graham
(see [17] and [34]), was ﬁrst proved by Chung and Graham in [18] and
secondly by Liang who gave a very nice proof in [37]. Geelen and
Simpson remark in [29] that their proof uses ideas from Liang’s proof.

The 3d distance theorem Assume we are given 0 < α < 1 irra-
tional, γ1,. . ., γd real numbers and n1, . . . , nd positive integers. The
n < ni and 1
points
d, partition the unit
, for 0
nα + γi}
≤
circle into at most n1 +
+ nd intervals, having at most 3d diﬀerent
lengths.

≤
· · ·

≤

{

i

We will give a combinatorial proof of this result in Section 8 and express
the coresponding result for frequencies of codings of rotations, i.e., that
the frequencies of the factors of given length of a coding of a rotation
by the unit circle under a partition in d intervals take ultimately at
most 3d values.

6.4 Other generalisations

Slater has studied in [50] the following generalisation of the three
gap theorem, which should be compared with Theorem 13: there is
a bounded number of gaps between the successive values of the in-
tegers n such that
C, where C is a closed convex
} ∈
region on the d-dimensional torus and where 1, η1 . . . , ηd are rationally
independent. However, Fraenkel and Holzman prove Theorem 13 even
in the case where α1, α2 and 1 are rationally independent.

n(η1, . . . , ηd)

{

Chevallier studies in [16] a d-generalization of the three distance
theorem to TTd, where intervals are replaced by Vorono¨ı cells: the
number of Vorono¨ı cells (up to isometries) is shown to be connected to
the number of sides of a Vorono¨ı cell. The notion of continued fraction
expansion is generalized by properties of best approximation.

Finally, note the unsolved problems quoted in [29] concerning fur-
ther generalisations of the three distance theorem. For instance, an
upper bound for the number of distinct lengths in the partition of the
unit circle by the points k1α1 + k2α2 +
1 and
ni −
d
i=1 ni, where cd is a
1
−
constant independent of n1,

d is conjectured to be of the form cd +

+ kdαd, for ki ≤

, nd.

· · ·

≤

≤

i

1

Q

· · ·

22

7 Frequencies of factors for binary codings
of rotations

We will prove in this section the following result, which corresponds to
the case min
= 2 in Theorem 14. The idea of using a reﬂection
of the unit circle can also be found in the original proof in [29].

n1, n2}

{

Theorem 18 Let α be an irrational number in ]0, 1[, β
0
number and n a non zero integer. The set of points

= 0 a real
,
,
,
α
}
divides the circle into a ﬁnite number of

β + nα
{
}
intervals, whose lengths take at most ﬁve values.

β + α
}

nα
}

, . . . ,

β

{

{

{

{

}

{

}

,

7.1 A combinatorial proof

,

,

,

,

,

0

{

{

}

}

{

{

β

α
}

β + α
}

We will prove Theorem 18 by introducing a coding of the rotation by
angle α with respect to the intervals of the unit circle bounded by the
points

nα
}
Let α be an irrational number, β a non-zero real number and n an
integer. Let I1,
, Ip denote the intervals of the unit circle bounded by
the points
α
,
,
IN
{
}
as the coding
be the sequence deﬁned on the alphabet Σ =
of the orbit of 0 under the rotation R of angle α under the partition
I1,

β+nα
}
a1, . . . , ap}

. Let u = (un)n
∈

β + nα
}

β+α
}

· · ·
β
}
{

nα
}

· · ·

· · ·

{

{

}

{

{

{

{

0

{

:

,

,

,

,

,

.

, Ip}

· · ·

{

un = ak ⇔ {

nα

} ∈

Ik.

}

or

{−

α
}

)n
∈

α + β

nα
}

The frequency of the letter ak in the sequence u is equal to the length
of the interval Ik, by uniform distribution of the sequence (
IN.
{
We must now prove that the frequencies of the letters of u take at
most ﬁve values Let us consider the graph Γ1 of words of u of length
1. There is one edge from ak to ak′ if Ik′ is the image of Ik by the
. Therefore the graph
rotation R or if Ik′ contains
{−
Γ1 contains p vertices (one for each letter) and p + 2 edges:
indeed,
every vertex has only one leaving edge, except the ones associated with
, which have two leaving
n
the intervals containing
{
edges (if both of these points belong to the same interval Ik, then ak
has three leaving edges and all the other intervals have only one edge).
In other words, we have p(1) = p and p(2) = p + 2. As in the proof
of Theorem 6, this implies that there are at most 6 branches in Γ1:
indeed, each branch starts with a vertex with more than one entering
edge (this provides at most two branches) or just after a vertex with
at least two leaving edges (at most four branches are of this kind). We
deduce from this that the frequencies of the letters in u take at most
6 values. Let us prove that at least two branches of Γ1 have the same
frequency, which will complete the proof.

α + β

α
}

{−

or

−

}

23

6
→ {

−
· · ·

Let s denote the reﬂection of the circle deﬁned by s : x

β +
x
. This reﬂection leaves invariant the endpoints of the intervals
nα
}
I1,
, Ip and thus induces a permutation σ of the interiors of the
intervals Ik, which can also be seen as a permutation of Σ. The length
of Ik is equal to the length of Iσ(k) = s(Ik). The frequency of the letter
ak is thus equal to the frequency of the letter σ(ak). Note that if aiaj is
a factor of u, then σ(aj)σ(ai) is also a factor. We deduce from this that
if there is an edge in Γ1 from ai to aj, then there is also an edge from
σ(aj) to σ(ai), or in other words, that Γ1 is invariant by the following
action of σ: the image of the vertex associated with the letter a is equal
to the vertex associated with σ(a) and the image of the edge a
b is
σ(a), i.e., each letter is replaced by its image and the
the edge σ(b)
direction of every edge is changed. Furthermore, the image of a branch
is a branch. Let us prove that at most four branches of the graph Γ1
Uq be an invariant
are invariant by σ. Let B = U1 →
→
branch of the graph. We have B = σ(B) = σ(Uq)
σ(U1). We
k.
thus get σ(Uk) = Uq+1

U2 →

. . .

. . .

→

→

→

→

−

•

•

Suppose that there exists i such that Ui = σ(Ui). Therefore
the interval Ii must contain a ﬁxed point for s. Since there are
only two such ﬁxed points, at most two branches can satisfy this
property.
q. We thus
Let us suppose that Ui 6
have q even and σ(Uq/2) = Uq/2+1. Let I (respectively I ′) be the
closure of the interval associated with Uq/2 (respectively Uq/2+1).
We thus get s(I) = I ′. Furthermore, I ′ is the image of I by the
Uq/2 + 1. This implies
rotation R, because of the edge Uq/2 →
1, which has
that I ′ contains a ﬁxed point of the symmetry s
at most two ﬁxed points. Hence, at most two branches are of this
kind.

= σ(Ui) for each 1

R−

≤

≤

◦

i

We have proved that at most four basic paths can be their own image by
σ. Therefore, there exist among the six branches at least two diﬀerent
branches, say A and B, such that B = σ(A). Thus A and B have
the same frequency, which implies that there are at most ﬁve possible
frequencies for the letters of u.

7.2 Application to binary codings

A more natural coding of the rotation R would have been with re-
spect to the partition [0, β[, [β, 1[. The points
β +
α
are the endpoints of the sets I(w1, . . . , wn),
}
following the notation of Section 2. But these sets might not be con-
nected. Thus the frequencies of factors of length n are the sums of the

β + nα
}

nα
}

, . . . ,

α
}

β

{

{

}

{

}

0

{

{

{

,

,

,

,

24

lengths of the connected components of the sets I(w1, . . . , wn). De-
spite this disandvantage, this coding allows us to deduce the following
result from Lemma 3.

Theorem 19 Let u be a coding of an irrational rotation with respect
to the partition into two intervals
, where 0 < β < 1. Let
{
n(1) denote the connectedness index of u. The frequencies of factors of
n(1) of u take at most 5 values. Furthermore, the set
given length n
≥
of factors of u is stable by mirror image, i.e., if the word a1 · · ·
an is a
a1 is also a factor and furthermore,
factor of the sequence u, then an · · ·
both words have the same frequency.

[0, β[, [β, 1[
}

Proof
It remains to prove the part of this theorem concerning the
stability by mirror image. Assume we are given a ﬁxed positive integer
n. Let sn be the reﬂection of the circle deﬁned by sn : x
−
n+1+k)(Ij ), for j = 0, 1,
(n
following the previous notation. The image of I(w1, . . . , wn) by sn is
, w1); they thus have the same length, which gives the result.
I(wn,

. We have sn(R−

k(Ij )) = R(

→ {

x
}

1)α

−

−

β

−

· · ·

Remark A study of the topology of the graph of words for a bi-
nary coding of an irrational rotation of complexity satisfying ultimately
p(n + 1)

p(n) = 2 can be found in [24] or in [46].

−

8 The 3d distance theorem

Following the idea of the above proof, let us give a combinatorial proof
of the 3d-distance theorem.

The 3d distance theorem Assume we are given 0 < α < 1 irra-
tional, γ1,. . ., γd real numbers and n1, . . . , nd positive integers. The
n < ni and 1
points
d, partition the unit
, for 0
nα + γi}
≤
circle into at most n1 +
+ nd intervals, having at most 3d diﬀerent
lengths.

≤
· · ·

≤

{

i

Proof Let us consider a coding of the rotation by angle α under
the left-closed and right-open partition of the unit circle bounded by
d;
all the points of the form
let β0, . . . , βp
1 denote these consecutive points. The letter associated
with the interval Ik = [βk, βk+1[ has a unique right extension, except
when Ik contains points of the form
2
pints of this form; the associated letter has q +1 right extensions. Since
d. We
there are at most d points of this type, we obtain p(2)
deduce from Theorem 6 that there are at most 3d diﬀerent frequencies

. Suppose there are q

nα + γi}

n < ni and 1

βi −

, for 0

α
}

p(1)

≤

≤

≤

−

≤

≥

{

{

−

i

25

for the letters of the coding, i.e., there are at most 3d diﬀerent lengths
for the intervals Ik.

Remark The start and ﬁnish intervals as introduced by Liang in
his proof in [37] correspond exactly to the beginning of the branches in
the graph of words. Indeed, Liang shows that any interval is associated
either with a start point
(i.e., with one extension of a factor having
γi}
1)α + γi}
more than one right extension) or with a ﬁnish point
(i.e., with a factor having more than one left extension). Counting
the ﬁnish and start points deﬁned in [37] (there are 3d such points) is
equivalent to counting the number of branches in the graph of words.

(ni −

{

{

As in the remark of the previous section, we can consider a cod-
α under the partition
−
. For such a coding, the 3d distance theorem can

ing of the rotation by irrational angle 1
[γ1, γ2[, . . . , [γd, γ1[
{
}
be rephrased as follows.

n(1)
Theorem 20 The frequencies of the factors of given length n
of a coding of a rotation by irrational angle under a partition in d
intervals take at most 3d values, where n(1) denotes the connectedness
index.

≥

Acknowledgements We would like to thank Arnoux, Berstel,
Daud´e, Dumont, Liardet and Shallit for their bibliographic help. Fur-
thermore, we are greatly indebted to Allouche for his many useful
comments and to Ferenczi and Jenkinson who read carefully a previ-
ous version of this paper.

References

[1] P. ALESSANDRI Codages de rotations et basses complexit´es, Uni-

versit´e Aix-Marseille II, Th`ese, 1996.

[2] J.-P. ALLOUCHE Sur la complexit´e des suites inﬁnies, Bull. Belg.

Math. Soc. 1 (1994), 133–143.

[3] V. BERTH´E Fr´equences des facteurs des suites sturmiennes, The-

oret. Comput. Sci. 165 (1996), 295–309.

[4] V. BERTH´E, L. VUILLON Tilings and rotations, Pr´etirage 97-19,

Institut de Math´ematiques de Luminy.

[5] V. BERTH´E, N. CHEKHOVA, S. FERENCZI, Covering numbers:
arithmetics and dynamics for rotations and interval exchanges,
Pr´etirage 97-20, Institut de Math´ematiques de Luminy.

26

[6] J. BERSTEL Recent results in Sturmian words, Developments in
language theory II (Magedburg 1995), World Scientiﬁc (96), 13–
24.

[7] G. BESSI, J.-L. NICOLAS Nombres 2-hautement compos´es, J.

Math. Pures Appl. 56 (1977), 307–326.

[8] M. BOSHERNITZAN A condition for minimal interval exchange
maps to be uniquely ergodic, Duke Math. J. 52 (1985), 723–752.
[9] T. C. BROWN Descriptions of the characteristic sequence of an

irrational, Canad. Math. Bull 36 (1993), 15–21.

[10] J. CASSAIGNE Special

factors of sequences with linear sub-
word complexity, Developments in language theory II (Magedburg
1995), World Scientiﬁc (96), 25–34.

[11] J. CASSAIGNE Complexit´e et facteurs sp´eciaux, Bull. Belg.

Math. Soc. 4 (1997), 67–88.

[12] N. CHEKHOVA Covering numbers of rotations, Theoret. Com-

put. Sci., to appear.

[13] N. CHEKHOVA, P. HUBERT, A. MESSAOUDI Propri´et´es com-
binatoires, ergodiques et arithm´etiques de la substitution de Tri-
bonacci, preprint.

[14] N. CHEVALLIER Distances dans la suite des multiples d’un point

du tore `a deux dimensions, Acta Arith. 74, 47–59.

[15] N. CHEVALLIER G´eom´etrie

des
Manuscripta Math. 94 (1997), 231–241.

suites

de Kronecker,

[16] N. CHEVALLIER Meilleures approximations d’un ´el´ement du tore
TT2 et g´eom´etrie de la suite des multiples de cet ´el´ement, Acta
Arith. 78 (1996), 19–35.

[17] V. CHV ´ATAL, D. A. KLARNER, D. E. KNUTH Selected combi-
natorial research problems, Stanford CS report 292 (1972).

[18] F. R. K. CHUNG, R. L. GRAHAM On the set of distances de-
termined by the union of arithmetic progressions, Ars Combin. 1
(1976), 57–76.

[19] E. M. COVEN, G. A. HEDLUND Sequences with minimal block

growth, Math. Systems Theory 7 (1973), 138–153.

[20] F. M. DEKKING On the Prouhet-Thue-Morse measure, Acta Uni-
versitatis Carolinae, Mathematica et Physica, 33 (1992), 35–40.
[21] M. DEL´EGLISE Recouvrement optimal du cercle par les multiples

d’un intervalle, Acta Arith. 59 (1991), 21–35.

[22] G. DIDIER Caract´erisation des N -´ecritures et applications `a
l’´etude des suites de complexit´e ultimement n+cste, Theoret. Com-
put. Sci, to appear.

27

[23] G. DIDIER Combinatoire des codages de rotations, Acta Arith.,

to appear.

[24] S. FERENCZI Les transformations de Chacon : combinatoire,
structure g´eom´etrique, lien avec les syst`emes de complexit´e 2n+1,
Bull. Soc. math. France 123 (1995), 271–292.

[25] K. FLOREK Une remarque sur la r´epartition des nombres nξ

(mod 1), Colloq. Math. Wroclaw 2 (1951), 323–324.

[26] A. S. FRAENKEL, R. HOLZMAN Gap problems for integer part
and fractional part sequences, J. Number Theory 50 (1995), 66–
86.

[27] A. S. FRAENKEL, M. MUSHKIN, U. TASSA Determination of
[nθ] by its sequence of diﬀerences, Canad. Math. Bull. 21 (1978),
441–446.

[28] E. FRIED, V. T. S ´OS A generalisation of the three-distance the-

orem for groups, Algebra Universalis 29 (1992), 136–149.

[29] A. S. GEELEN, R. J. SIMPSON A two dimensional Steinhaus

theorem, Australas. J. Combin. 8 (1993), 169–197.

[30] W. H. GOTSCHALK, G. HEDLUND Topological dynamics,

American Math Soc. Colloq., Public. 36 (1955).

[31] J. H. HALTON The distribution of the sequence

nξ

(n =

0, 1, 2,

), Proc. Cambridge Philos. Soc. 61 (1965), 665–670.

{

}

[32] G. H. HARDY et E. M. WRIGHT An introduction to the theory

of numbers, Oxford Science Publications (1979).

[33] S. HARTMAN ¨Uber die Abst¨ande von Punkten nξ auf der Kreis-

peripherie, Ann. Soc. Polon. Math. 25 (1952), 110–114.

[34] D. E. KNUTH The art of computer programming, Vol. 3, Ex.

6.4.10, Addison Wesley, New York, 1973.

[35] M. LANGEVIN Stimulateur cardiaque et suites de Farey, Period.

Math. Hung. 23 (1991), 75–86.

[36] V. LEF`EVRE An algorithm that computes a lower bound on the
distance between a segment and ZZ2, Rapport de recherche LIP
18, 1997.

[37] F. M. LIANG A short proof of the 3d distance theorem, Discrete

Math. 28 (1979), 325–326.

[38] C. MARZEC, J. KAPPRAFF Properties of maximal spacing on
a circle related to phyllotaxis and to the golden mean, J. Theor.
Biol. 103 (1983), 201–226.

[39] M. MORSE, G. A. HEDLUND Symbolic dynamics, Amer. J.

Math. 60 (1938), 815–866.

28

· · ·

[40] M. MORSE, G. A. HEDLUND Symbolic dynamics II: Sturmian

trajectories, Amer. J. Math. 62 (1940), 1–42.

[41] G. RAUZY Suites `a termes dans un alphabet ﬁni, S´em. de Th´eorie

des Nombres de Bordeaux (1983), 25-01–25-16.

[42] T. van RAVENSTEIN On the discrepancy of the sequence formed
from multiples of an irrational number, Bull. Austral. Math. Soc.
31 (1985), 329–338.

[43] T. van RAVENSTEIN Optimal spacing of points on a circle, Fi-

bonacci Quart. 27 (1989), 18–24.

[44] T. van RAVENSTEIN The three gap theorem (Steinhaus conjec-

ture), J. Austral. Math. Soc. Ser. A 45 (1988), 360–370.

[45] T. van RAVENSTEIN, G. WINLEY, K. TOGNETTI Character-
istics and the three gap theorem, Fibonacci Quarterly 28 (1990),
204–214.

[46] G. ROTE Sequences with subword complexity 2n, J. Number The-

ory 46 (1994), 196–213.

[47] J. SHALLIT Automaticity IV: Sequences, sets, and diversity, J.

Th´eor. Nombres Bordeaux 8 (1996), 347–367.

[48] A. SIEGEL Th´eor`eme des trois longueurs et suites sturmiennes :

mots d’agencement des longueurs, preprint.

[49] N. B. SLATER The distribution of the integers N for which

θN

< Φ, Proc. Cambridge Philos. Soc. 46 (1950), 525–534.

[50] N. B. SLATER Distribution problems and physical applications,

Compositio Math. 16 (1964), 176–183.

[51] N. B. SLATER Gaps and steps for the sequence nθ mod 1, Proc.

Cambridge Philos. Soc. 63 (1967), 1115–1123.

[52] V. T. S ´OS On the theory of diophantine approximations I, Acta

Math. Acad. Sci. Hungar. 8 (1957), 461–472.

[53] V. T. S ´OS On the distribution mod 1 of the sequence nα, Ann.
Univ. Sci. Budapest, E¨otv¨os Sect. Math. 1 (1958), 127–134.

[54] K. STOLARSKY Beatty sequences, continued frations, and cer-
tain shift operators, Canad. Math. Bull. 19 (1976), 473–482.
[55] J. SUR ´ANYI ¨Uber die Anordnung der Vielfachen einer reellen
Zahl mod 1, Ann. Univ. Sci. Budapest, E¨otv¨os Sect. Math. 1
(1958), 107–111.

[56] S. ´SWIERCZKOWSKI On successive settings of an arc on the
circumference of a circle, Fund. Math. 46 (1958), 187–189.

[57] L. VUILLON Contribution `a l’´etude des pavages et des surfaces

discr´etis´ees, Theoret. Comput. Sci., to appear.

29

{

}

[58] A. WOLFF, J. PITMAN Lattice points in strips, Tech. Rep., Uni-

versity of Adelaide, Australia, 1990.

30

