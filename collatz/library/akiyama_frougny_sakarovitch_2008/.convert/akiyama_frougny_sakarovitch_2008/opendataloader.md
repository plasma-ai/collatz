ISRAEL JOURNAL OF MATHEMATICS 168 (2008), 53–91 DOI: 10.1007/s11856-008-1056-4

POWERS OF RATIONALS MODULO 1 AND RATIONAL BASE NUMBER SYSTEMS∗

BY

Shigeki Akiyama

Department of Mathematics, Niigata University, Japan e-mail: akiyama@math.sc.niigata-u.ac.jp

AND

Christiane Frougny

LIAFA, UMR 7089 CNRS and Universit´e Paris 8, France e-mail: Christiane.Frougny@liafa.jussieu.fr

AND

Jacques Sakarovitch

LTCI, UMR 5141, CNRS / ENST, 46, rue Barrault, 75634 Paris Cedex 13, France e-mail: sakarovitch@enst.fr

ABSTRACT

A new method for representing positive integers and real numbers in a rational base is considered. It amounts to computing the digits from right to left, least signiﬁcant ﬁrst. Every integer has a unique expansion. The set of expansions of the integers is not a regular language but nevertheless addition can be performed by a letter-to-letter ﬁnite right transducer. Every real number has at least one such expansion and a countable inﬁnite number of them have more than one. We explain how these expansions can be approximated and characterize the expansions of reals that have two expansions.

The results that we derive are pertinent on their own and also as they relate to other problems in combinatorics and number theory. A ﬁrst example is a new interpretation and expansion of the constant K(p) from the so-called “Josephus problem.” More important, these expansions in the base pq allow us to make some progress in the problem of the distribution of the fractional part of the powers of rational numbers.

∗ Work partially supported by the CNRS/JSPS contract 13 569, and by the “ACI Nouvelles Interfaces des Mathe´matiques”, contract 04 312. April 7, 2006 and in revised form January 7, 2007

53

- 1. Introduction


The distribution modulo 1 of the powers of a rational number, indeed the problem of proving whether they form a dense set or not, is a frustrating question: “This very old problem of Pisot and Vijayaraghavan is still unanswered” writes Michel Mend´es France in [16] and he goes on: “Pisot, Vijayaraghavan and Andr´e Weil did however show that there are inﬁnitely many limit points” (cf. [25], for instance.) With this problem as a background, Mahler asked in [15] whether there exists a nonzero real z such that the fractional part of z(3/2)n for n = 0,1,... fall into [0,1/2[. It is not known whether such a real, called Z-number, does exist but Mahler showed that the set of Z-numbers is at most countable. His proof is based on the fact that the fractional part of a Z-number (if it exists) has an expansion in base 3/2 which is entirely determined by its integral part.

In this paper, we introduce and study a new method for representing positive

integers and real numbers in the base pq, where p &gt; q 2 are coprime integers. While this new method does not solve Mahler’s original problem, it sheds a new

light on the question and allows us to make some progress on the commonly studied generalization of Mahler’s problem — as we explain at the end of this introduction.

The idea of nonstandard representation systems of numbers is far from being original and there have been extensive studies of these, from a theoretical standpoint as well as for improving computation algorithms. It is worth (brieﬂy) recalling ﬁrst the main features of these systems in order to clearly put in perspective and in contrast the results we have obtained on rational base systems.

Many nonstandard numeration systems have been considered in the literature: [13, Vol. 2, Chap. 4] or [14, Chap. 7], for instance, give extensive references. Representation in integer base with signed digits was popularized in computer arithmetic by Avizienis [2] and can even be found earlier in a work of Cauchy [4]. When the base is a noninteger real number β &gt; 1, any nonnegative real number is given an expansion on the canonical alphabet {0,1,..., β } by the greedy algorithm of R´enyi [21]; a number may have several β-representations on the canonical alphabet, but the greedy one is the greatest in the lexicographical order. The set of greedy β-expansions of numbers of [0,1[ is shift-invariant, and

its closure forms a symbolic dynamical system called the β-shift. The properties of the β-shift are well-understood, using the so-called “β-expansion of 1”, see [18, 14].

When β is a Pisot number1, the β number system shares many properties with the integer base case: the set of greedy representations is recognizable by a ﬁnite automaton; the conversion between two alphabets of digits (in particular addition) is realized by a ﬁnite transducer [10].

In this work, we ﬁrst deﬁne the pq-expansion of an integer N: it is a way of

writing N in the base pq by an algorithm which produces least signiﬁcant digits ﬁrst. We prove

- Theorem 1: Every non-negative integer N has a pq-expansion which is an integer representation. It is the unique ﬁnite pq-representation of N.

The pq-expansions are not the pq-representations that would be obtained by

the classical “greedy algorithm” in base pq. They are written on the alphabet A = {0,1,...,p − 1}, and not every word of A∗ is admissible. These

- p

- q-expansions share some properties with the expansions in an integer base digit set conversion is realized by a ﬁnite automaton, for instance — and are completely diﬀerent as far as other aspects are concerned. Above all, the set


Lp

q

of all pq-expansions is not a regular language (not even a context-free one). By construction, the set Lp

q

is preﬁx-closed and any element can be extended (to the right) in Lp

q

. Hence, Lp

q

is the set of labels of the ﬁnite paths in an inﬁnite subtree Tp

q

of the inﬁnite full p-ary tree of the free monoid A∗. The tree Tp

q

contains a maximal inﬁnite word tp

q

— maximal in the lexicographic ordering — whose numerical value is ω

- p

- q


. We consider the set of inﬁnite words Wp

q

, subset of AN, that label the inﬁnite paths of Tp

q

as the admissible pq-expansions of real numbers and we prove

- Theorem 2: Every real in [0,ω


] has exactly one pq-expansion, but for an inﬁnite countable subset of reals which have more than one such expansion.

- p

- q


If p 2q − 1 then no real has more than two pq-expansions. It is noteworthy as well that no pq-expansion is eventually periodic and thus in particular — and in contrast with the expansion of reals in an integer base — no pq-expansion ends with 0ω or, which is the same, is ﬁnite. This is a very remarkable feature

- 1 An algebraic integer &gt; 1 whose Galois conjugates are all less than 1 in modulus.


of the pq number system for reals and we explain how the pq-expansion of a real number can be computed (in fact, approximated).

We shall give here two examples of the relations of the pq-expansions of reals with other problems in combinatorics and number theory. The ﬁrst one is the so-called “Josephus problem” in which a certain constant K(p) is deﬁned (cf. [17, 11, 24]) which is a special case of our constant ω

(with q = p − 1) and this deﬁnition yields a new method for computing K(p).

- p

- q


The connection with the second problem, namely, the distribution of the powers of a rational number modulo 1 with which we opened this introduction, is even more striking. In order to describe this connection, let us ﬁrst set the framework of this deeply intriguing problem.2

Koksma proved that for almost every real number θ &gt; 1 the sequence {θn} is uniformely distributed in [0,1], but very few results are known for speciﬁc values of θ. One of these is that if θ is a Pisot number, then the above sequence converges to 0 if we identify [0,1[ with R/Z.

Experimental results show that the distribution of pq n for coprime positive integers p &gt; q 2 looks more “chaotic” than the distribution of the fractional part of the powers of a transcendental number like e or π (cf. [26]).

The next step in attacking this problem has been to ﬁx the rational pq and to study the distribution of the sequence

fn(z) = z

- p

- q


n

according to the value of the Once again, the sequence fn(z) is uniformly distributed for almost all z &gt; 0, but nothing is known for speciﬁc values of z.

In the search for z’s for which the sequence fn(z) is not uniformly distributed, and as already explained, Mahler considered those for which the sequence is eventually contained in 0, 12 . Mahler’s notation is generalized as follow: let I be a (strict) subset of 0,1 — indeed I will be a ﬁnite union of semi-closed intervals — and write

Zp

q

I = z ∈ R : z

- p

- q


n

stays eventually in I .

Mahler’s problem is to ask whether Z3

2

0, 12 is empty or not.

2 This presentation is based on the introduction of [3]. The fractional part of a number x is denoted by {x}.

Mahler’s work has been developed in two directions: the search for subsets I as large as possible such that Zp

I is empty and conversely the search for subsets I as small as possible such that Zp

q

I is nonempty.

q

Along the ﬁrst line, remarkable progress has been made by Flatto et al. ([8]) who proved that the set of reals s such that Zp

s,s + p1 is empty, is dense

q

in [0,1 − 1p]. Recently Bugeaud [3] proved that its complement is of Lebesgue measure 0. Along the other line, Pollington [20] showed that Z3

65, 6165 is nonempty.

4

2

Our contribution to the problem can be seen as an improvement of this last result.

- Theorem 3: If p 2q − 1, there exists a subset Yp


of 0,1 , of Lebesgue measure pq, such that Zp

q

is countably inﬁnite. The elements of Zp

Yp

q

q

are indeed the reals which have two pq-expansions

Yp

q

q

(cf. Theorem 49) and this is the reason why the consideration of the pq number system allowed to make some progress in Mahler’s problem. Coming back to

the historical 3/2 case, we have Corollary 4: The set of positive numbers z such that

z

3 2

n

∈ [0,1/3[∪[2/3,1[ for n = 0,1,2,...

is countably inﬁnite. It is noteworthy that the expansion ‘computed’ by Mahler for his Z-numbers

happens to be exactly one of our 23-expansions — if it exists. Another way to state Corollary 4 is the following. Let us denote by x the distance between

x and the closest integer. Corollary 4 assures that there are (inﬁnitely many) positive numbers x such that x(3/2)n &lt; 1/3 for n = 0,1,.... This is to be compared with a recent result of Dubickas [6] who showed that x(3/2)n &lt; 0.238117 ...(n = 0,1,...) implies that x = 0 — hence extending his result [5] on the distribution of {xαn} which works basically for any algebraic number α. Though there is a distance between 1/3 and 0.238117 ..., we expect that our Yp

which is a ﬁnite union of half open intervals, Zp

is minimal in the sense that for any proper subset X of Yp

q

q

X is empty, an even stronger statement than Mahler’s conjecture (cf. (17) at the very end of this paper). Further study on

q

the connection between Mahler’s problem and pq number system is carried out in [1].

∗

We have introduced and studied here a fascinating object which can be seen from many sides, which raises many diﬃcult questions and whose further study will certainly mix techniques from word combinatorics, automata theory, and number theory.

- 2. Preliminaries


- 2.1. Finite and infinite words. An alphabet A is a ﬁnite set. Here we consider alphabets of digits, that is, subsets of the integers. A ﬁnite sequence of elements of A is called a word, and the set of words on A, equipped with concatenation is the free monoid A∗. The empty word, denoted by ε, is the identity element of A∗.


The length of a word w is equal to the length of the sequence w and is denoted by |w|. The set of words on A of length n (resp., of length smaller than or equal to n) is denoted by An (resp., A n); the concatenation of w repeated n times is denoted by wn. A word u is a factor of a word w if there exist words x and y such that w = x u y. If x (resp., y) is the empty word, then u is a preﬁx (resp., a suﬃx) of w. A subset of A∗ is preﬁx-closed (resp., suﬃx-closed) if it contains all preﬁxes (resp., all suﬃxes) of any of its elements.

Let us suppose that A is ordered by a total order written , which is rather natural as our alphabets are subsets of N or Z. The set A∗ is totally ordered by the radix order deﬁned as follows3: v ≺ w if |v| &lt; |w|, or |v| = |w| and there exist letters a &lt; b such that v = u a v and w = u b w . The set A∗ is also totally ordered by the lexicographic order deﬁned as follows: v w if v is

- a preﬁx of w, or there exist letters a &lt; b such that v = u a v and w = u b w . The radix order is a well order whereas the lexicographic order is not (if A has more than one letter). Both orders coincide for pair of words of equal length.


An inﬁnite word over A is an inﬁnite sequence of elements of A. In this work, inﬁnite words can be indexed by positive, or negative, integers, depending on the context; in both cases, we denote by AN the set of inﬁnite words on A

3 It is easier to describe the nonreﬂexive part of the order.

and whenever it is possible we denote inﬁnite words by bold letters. The preﬁx of length n of a is denoted a[n], but its n-th letter is more lightly written an.

The lexicographic order is deﬁned on AN as follows: a b if there exist letters a &lt; b such that a = u a a and b = u b b . An inﬁnite word is said to be eventually periodic if it is of the form u vω = u v v v v v ··· where u and v belong to A∗.

The set AN is equipped with the distance δ deﬁned by: if a = (an)n∈N and

- b = (bn)n∈N, then δ(a,b) = 2−r if a = b and r = min{n : an = bn}, and δ(a,b) = 0 if a = b. The topology on the set AN is then the product topology (of the discrete topology on A), and it makes AN a compact metric space.


- 2.2. Automata and transducers. An automaton on A, A= Q,A,E,I,T , is a labeled graph: Q is the set of vertices, traditionally called states; I and T are two subsets of Q, the sets of initial and ﬁnal states respectively; and E, the set of edges, traditionally called transitions, labeled in A, is (or can be seen as) a subset of Q × A × Q. The transposed of A is the automaton At = Q,A,Et,T,I where (q,a,p) is in Et if, and only if, (p,a,q) is in E. The automaton A is deterministic if it has only one initial state, and if for every pair (p,a) in Q × A, there exists at most one q such that (p,a,q) is in E; the automaton A is co-deterministic if its transposed is deterministic. A state q is accessible if there exists a path from an initial state to q, the accessible part of A is the subgraph induced by the set of accessible states.


A successful path in A is a path whose origin is in I and its end in T. A word in A∗ is accepted by A if it is the label of a successful path. Figure 1 (a) shows how automata are depicted; in particular, initial states are marked with incoming arrows and ﬁnal states with outgoing arrows.

An automaton (on a ﬁnite alphabet) is ﬁnite if it has a ﬁnite set of states. A language on A, that is, a subset of A∗, is regular if it is the set of words accepted by a ﬁnite automaton on A.

Indeed, we shall consider automata whose transitions are labeled in A∗ × B∗ — where B is another alphabet — rather than in A, and which we call transducers. Pairs of words are multiplied component wise, that is, A∗ × B∗ is a monoid, and the label of a (successful) path in such a transducer is a pair of words. A transducer realizes then a relation from A∗ into B∗. Figure 1 (b) shows a transducer Q that realizes the integral division by 3 on binary representations of numbers: (f,g) is accepted by Q if f is the binary representation of

0 1

1

0

0 1 2

1

0

(a) An automaton for the numbers divisible by 3

(0,0) (1,1)

- (1,0)

- (1,1)


- (0,0)

- (0,1)


0 1 2

(b) A transducer for the quotient by 3

Figure 1. An automaton on {0,1} and another one on {0,1}× {0,1} that read, and write, numbers written in the binary system.

an n divisible by 3 and g is the binary representation of n/3, possibly preﬁxed with some 0’s.

For more deﬁnitions and results on automata theory the reader is referred to [7], [12], or [22], to quote a few. Three more things should be added though. First, the transitions of the transducers we shall consider are labeled in A×B we call these transducers letter-to-letter. If one retains the ﬁrst component of the labels of a letter-to-letter transducer T one gets an automaton (on A): the underlying input automaton of T . A transducer is sequential (resp., co-sequential) if its underlying input automaton is deterministic (resp., codeterministic).

Second, we shall consider automata where the outgoing arrows are labeled, with pairs of the form (ε,h); this means that if a path in A from i in I to t in T is labeled with (f,g) and if the outgoing arrow from t is labeled with (ε,h), then f is associated with g h by the relation realized by A.

Finally, the label of a path has been implicitly understood as the concatenation from left to right of the label of transitions that constitute the path. But one could consider automata which read (and write) words from right to left; we call them right automata, or right transducers. An example of a transducer with these two further characteristics is the one shown at Figure 2 that

realizes the addition in the binary system or, more precisely, the conversion of representations written in the digit alphabet {0,1,2} into representations written in the classical binary alphabet {0,1}.

- (1,0)
- (2,1)


- (0,0)
- (1,1)


(2,0)

(0,1)

(ε,1)

Figure 2. The converter from {0,1,2}∗ in the binary system.

- 2.3. Representation of numbers. Let U = {ui : i ∈ Z} be a strictly increas-


ing sequence of positive real numbers such that for any k 0, k i −∞ ui &lt; +∞. A representation in the system U of a nonnegative real number x on

a ﬁnite alphabet of digits D is an inﬁnite sequence (di)k i −∞, with k in Z and every di in D, such that

i=k

diui. It is denoted by

x =

−∞

x U = dk ···d0.d−1d−2 ···, most signiﬁcant digit ﬁrst.

When a representation ends in inﬁnitely many zeroes, it is said to be ﬁnite, and the trailing zeroes are omitted. When all the di at the right of the radix point are zeroes, the representation is said to be an integer representation.

Conversely, the numerical value in the system U of a word on an alphabet of digits D is given by the evaluation map π:

i=k

π: DZ −→ R, d = (di)k i −∞  −→ π(d) =

diui.

−∞

- 3. Representation of the integers


- 3.1. The Modified Division algorithm and the pq number system. Let


- p &gt; q 1 be two co-prime integers. Let N be any positive integer; let us write


N0 = N and, for i 0, write

- (1) qNi = pNi+1 + ai

where ai is the remainder of the division of qNi by p, and thus belongs to A = {0,...,p − 1}. Since Ni+1 is strictly smaller than Ni, the division (1) can be repeated only a ﬁnite number of times, until eventually Nk+1 = 0 for some k. The sequence of successive divisions (1) for i = 0 to i = k is thus an algorithm — that in the sequel is referred to as the Modiﬁed Division, or MD algorithm — which, given N, produces the digits a0, a1, ..., ak, and it holds

- (2) N =


k

i

- p

- q


ai q

.

i=0

We will say that the word ak ···a0, computed from N from right to left, that is to say least signiﬁcant digit ﬁrst, is a pq-representation of N. Since we will show that this representation is unique in Theorem 1, it will be called the

. By convention, the pq-expansion of 0 is the empty word ε.

- p

- q-expansion of N and written N p


q

Example 1: Let p = 3 and q = 2, then A = {0,1,2} — this will be our main running example. Table 1 gives the 32-expansions of the eleven ﬁrst non negative integers.

ε 0 2 1

21 2 210 3 212 4

2101 5 2120 6 2122 7

21011 8 21200 9 21202 10

Table 1. Following the notations of Section 2.3, let U be the sequence deﬁned by:

1 q

U = {ui =

- p

- q


i

: i ∈ Z}.

We will say that U, together with the alphabet A = {0,...,p − 1}, is the

- p

- q number system. If q = 1, it is exactly the classical number system in base p.


It is to be stressed that this deﬁnition is not the classical one, the so-called beta-expansions, see [21] and [14, Chapter 7], for the numeration system in base pq: U is not the sequence of powers of pq but rather these powers divided by q and the digits are not the integers smaller than pq but rather the integers whose quotient by q is smaller than pq. If, on the contrary, q = 1 the MD algorithm gives the same expansion as the one given by the classical greedy algorithm, since the expansion is unique.

As stated in the following lemma, one of the main properties of the classical integer base system is nevertheless retained.

- Lemma 5: Let π: A∗ → Q be the evaluation map associated with the pq number system. The restriction of π to Ak, for any k, is injective.


- Proof. Let u = ak−1ak−2 ···a0 and v = bk−1bk−2 ···b0 be two words of A∗ of length k such that π(u) = π(v). Hence


k−1

ai

i=0

- p

- q


k−1

i

−

bi

i=0

- p

- q


i

= 0

and therefore ki=0−1(ai − bi)Xi is a polynomial in Z[X] vanishing at X = pq. By Gauss Lemma on primitive polynomials, it is then divisible by the minimal

polynomial qX −p. Contradiction, since the absolute value of the constant term a0 − b0 is strictly smaller than p.

It is not true that π is injective on the whole A∗ since for any u in A∗ and any integer h it holds that: π(0hu) = π(u). On the other hand, Lemma 5 implies that this is the only possibility and we have:

- (3) π(u) = π(v) and |u| &gt; |v| =⇒ u = 0hv with h = |u| − |v|.


Theorem 1: Every nonnegative integer N has a pq-expansion which is an integer representation. It is the unique ﬁnite pq-representation of N.

Proof. Let ak−1 ···a0 be the pq-expansion given to N by the MD algorithm, and suppose that there exists another ﬁnite representation of N in the system U,

of the form e −1e −2 ···e0.e−1 ···e−m with e−m = 0. Then

q

- p

- q


m

N =

ei

i=−m

p q

k

m+i

=

ai

i=0

- p

- q


m+i

and therefore π(e ···e0e−1e−2 ···e−m) = π(ak−1ak−2 ···a00m). Contradiction between (3) and e−m = 0.

Thus the word ak ···a0 of A∗ is the unique ﬁnite pq-representation of N (with the condition that ak = 0) and we denote

= ak ···a0.

N p

q

- 3.2. The set of pq-expansions of the integers. Let us denote by Lp


the set of pq-expansions of the nonnegative integers. If q = 1, then Lp

q

is the set of all words of A∗ which do not begin with a 0; if we release this last condition, we then get the whole A∗.

q

is preﬁx-closed; the observation of Table 1 shows that it is not suﬃx-closed if q = 1. In the sequel we assume that

- 3.2.1. Right contexts. By construction, Lp


q

- q = 1, unless it is stated otherwise. Let n and k be natural integers and let us denote by RCk(n) the set of words


of length smaller than k + 1 that can be suﬃxed to the pq-expansion of n and still form words of Lp

: RCk(n) = {w ∈ A k : n p

q

w ∈ Lp

}.

q

q

- Lemma 6: Let n and m be two nonnegative integers. A word w of length k belongs to both RCk(n) and RCk(m) if and only if n and m are congruent modulo qk and in this case RCk(n) = RCk(m). That is:


⇒ n ≡ m (mod qk) ⇒ RCk(n) = RCk(m). Proof. The word n p

w ∈ Lp

w ∈ Lp

n p

and m p

q

q

q

q

if and only if (pq)kn + π(w) is in N, and similarly for m. Thus:

w belongs to Lp

q

q

w ∈ Lp

w ∈ Lp

n p

and m p

q

q

q

q

⇒

- p

- q


k

(n−m) ∈ Z ⇒ n ≡ m (mod qk)

since p and q are coprime. Conversely, suppose that n ≡ m (mod qk) then n ≡ m (mod qh) for any h k. Hence for every word w of length h k such that (pq)hn + π(w) is in N, so is (pq)km + π(w), and RCk(n) = RCk(m).

Lemma 6 implies immediately that the coarsest right regular equivalence that saturates Lp

is the identity, hence, in particular, is not of ﬁnite index. A classical statement in formal language theory (see [12]) then implies Corollary 7: If q = 1 then Lp

q

is not a regular language.

q

Along the same line as Lemma 6, one can give a more precise statement on suﬃxes that are powers of a given word. Lemma 8: Let w be in Lp

and w = uv be a proper factorization of w. Then uvk belongs to Lp

q

only if q(k−1)|v| divides π(w) − π(u). Proof. The word uvk belongs to Lp

q

only if

q

π(uvk) − π(uvk−1) =

=

p q

- p

- q


|v|

(π(uvk−1) − π(uvk−2)) = ···

(k−1)|v|

(π(uv) − π(u))

is in Z. And this is possible only if q(k−1)|v| divides π(uv) − π(u).

does not contain eventually periodic inﬁnite words; combined with the classical “pumping lemma” (see [12]), it implies another statement related to formal language theory:

Lemma 8 will be used in the sequel to show that the closure of Lp

q

Corollary 9: If q = 1, then Lp

is not a context-free language.

q

is not suﬃx-closed. In fact, every word of A∗ is a suﬃx of some words in Lp

- 3.2.2. Suﬃxes. We observed that Lp


q

. More precisely, we have the following statement.

q

- Proposition 10: For every integer k and every word w in Ak, there exists a unique integer n, 0 n &lt; pk such that w is the suﬃx of length k of the


- p

- q-expansion of all integers m congruent to n modulo pk.


Proof. Given any integer n = n0, the repetition k times of the division4 (1) yields

- (4) qkn0 = pknk + qkπ(ak−1ak−2 ···a0).

If we do the same for another integer m = m0 and subtract the equation we get from (4),

qk (n0 − m0) = pk (nk − mk) + qk (π(ak−1ak−2 ···a0) − π(bk−1bk−2 ···b0)). As qk is prime with pk, and using Lemma 5, we get

- (5) n − m ≡ 0 (mod pk) ⇐⇒ ak−1ak−2 ···a0 = bk−1bk−2 ···b0.


Since there are exactly pk words in Ak, each of them must appear once and only once when n ranges from 0 to pk − 1 and (5) gives the second part of the statement.

- 3.2.3. The odometer. Proposition 10 can be interpreted, or reformulated, with the construction of a machine that could be called “a boosted Pascal machine” and would be described as follows.


The main feature of the “Pascaline”, the famous adding machine invented by young Blaise Pascal is a series of toothed wheels linked together by a special mechanism: when a wheel ﬁnishes a full rotation, it sends to the next wheel on the left an impulse that makes the latter move by one unit.

Think of the Pascal machine as a series — virtually extending inﬁnitely to the left — of wheels with a dial in front of each wheel and every dial is marked with p digits. The original Pascaline used 10 digits, from 0 to 9, since young Pascal was counting in base 10, but any p will be as good. Let us take p = 3 as in our running example for the remaining of this description; the digits are 0, 1 and 2. There is an arm, attached to the wheel and moving in front of the corresponding dial.

And let us consider the machine as Pascal designed it, but somewhat turned into a clock. In the beginning, every arm is vertical and points to 0. Imagine that at every second the rightmost wheel moves by one unit: the arm passes in front of 1, 2, 0 again, 1, 2, etc. When that arm comes to 0 again, the arm of the second wheel goes to 1, and so on. After n seconds, one reads on the machine a

4 If n is large enough, this amounts to the ﬁrst k steps of the MD algorithm. Otherwise, ni = 0 and ai = 0 for i greater than a certain j and this is not, strictly speaking, the MD algorithm.

certain word written on the alphabet A = {0,1,2} which is exactly the writing of n in base 3 — if we forget all the 0’s on the left — and conversely every word w of A∗ appears exactly once, at time π(w), where π(w) is the number whose writing in base 3 is w.

Imagine now that the machine is so to speak “boosted” and that every quantum of rotation of the wheels is 2 units instead of 1: the rightmost wheel goes every second from 0 to 2, from 2 to 1, from 1 to 0, etc. and every time the arm of one wheel passes in front of 0 of its dial — whether it stops there or not — it sends an impulse to the next wheel to the left that makes it moving by 2 units.

The sequence of words that will then turn up on the dials of the machine is exactly the pq-expansions of integers that is the words of Lp

, ordered by length, and within the same length by the lexicographic order. If a ﬁnite such machine were constructed (which is more realistic than an inﬁnite one) with, say, k wheels, the above result states that its behavior is periodic, of period pk, and that every possible conﬁguration of the k wheels will appear once (and only once) during the cycle.

q

The transformation of words witnessed on the boosted Pascal machine at every impulse is the one that is realized by the machine that is usually called the odometer of the number system: it takes as input a word v representing a number n and outputs the word w representing the number n + 1.

From the description of the boosted Pascal machine, it is easy to build a

digit-to-digit right sequential transducer that realizes the odometer for the pq number system. It is represented at Figure 3 for our running example.

(2,1) (1,0)

- (0,0)
- (1,1)
- (2,2)


(2,1) (0,2) (1,0)

2 1 0 (ε,2) (ε,2)

(0,2)

Figure 3. The odometer for the 32 number system.

- 3.2.4. Order on numbers, order on words. In an integer base, the order on integers and the radix order on the words (on the canonical alphabet) that represent the numbers coincide, and this is also true of the lexicographic order on words of the same length (and with a possible preﬁx in 0∗). The same


properties hold for the pq number system, provided only the words in Lp

are considered.

q

- Proposition 11: Let v and w be in Lp


. Then v w if, and only if, π(v) π(w).

q

- Proof. Let v = ak−1 ···a0 and w = b −1 ···b0 be the pq-expansions of the integers m = π(v) and n = π(w), respectively. By Theorem 1, we already know that v = w if, and only if, π(v) = π(w). The proof goes by induction on , which is (by hypothesis) greater than or equal to k. The proposition holds for


= 1.

Let us write v = ak−1 ···a1 and w = b −1 ···b1, and m = π(v ) and n = π(w ) are integers. It holds:

n − m =

- p

- q


(n − m ) +

1 q

(b0 − a0)

Now v ≺ w implies that either v ≺ w or v = w and a0 &lt; b0. If v ≺ w , then n −m 1 by induction hypothesis and thus n−m &gt; 0 since b0−a0 −(p−1). If v = w , then n − m = 1q(b0 − a0) &gt; 0. Corollary 12: Let v and w be in 0∗Lp

and of equal length. Then v w if, and only if, π(v) π(w).

q

It is to be noted also that these statements do not hold without the hypothesis that v and w belong to Lp

(to 0∗Lp

respectively). For instance, π(10) = 3/4 &lt; π(2) = 1 and π(2000) = 27/8 &lt; π(0212) = 4.

q

q

- 3.3. Conversion between alphabets. Another property of the integer base


systems that carries over to the pq number system is the fact that the conversion of digits can be realized by a ﬁnite (right) transducer.

Let D be a ﬁnite alphabet of (positive or negative) digits that contains A. The digit-set conversion is a map χD : D∗ → A∗ which commutes to the evaluation map π, that is, a map which preserves the numerical value:

∀w ∈ D∗ π(χD(w)) = π(w).

Proposition 13: For any alphabet D the conversion χD is realizable by a ﬁnite letter-to-letter sequential right transducer CD. Proof. Let UD = Z,D × A,E,{0},ω be the (inﬁnite) transducer whose set of transitions E is deﬁned by:

- (6) z,(d,a),z ∈ E ⇐⇒ qz + d = pz + a.


As z and a are uniquely determined for a given z and d, UD is sequential. If the ﬁnal function is deﬁned as ω(z) = z p

for every z in N (and ω(z) = ∅, that is, z is not ﬁnal, if z &lt; 0), it is immediate to verify, by induction on the length of the input words, that UD, seen as a right transducer, realizes the digit conversion of any word w whose numerical value is positive. Thus, it remains to show that the accessible part CD of UD is ﬁnite.

q

Without loss of generality, one can suppose that D is an interval: what matters is the largest digit e and the smallest digit f in D, e p − 1 and f 0, at least one of the two inequalities being strict. It follows from (6) that from a state z it is possible to reach the state z +1 (resp., the state z −1) in UD if there exist d in D and a in A such that z = (d − a) − p /(p − q) (resp., such that z = (d − a) + p /(p − q)).

Thus the largest accessible positive state and the smallest accessible state in UD are:

zmax =

e − p p − q

+ 1 and zmin =

f − (p − 1) + p p − q

− 1 =

f + 1 p − q

− 1

and hence CD is ﬁnite.

The integer addition may be seen — after digit-wise addition — as a particular case of a digit-set conversion χD with D = {0,1,...,2(p − 1)} and Figure 4 (a) shows the converter that realizes addition in the 32 number system. For reasons which will be explained in Section 5.2, we also give at Figure 4 (b) the converter on the alphabet {−1,0,1,2} in the 23 number system (the signed digit −d is denoted d¯).

- Remark 14: Let us stress that χD is deﬁned on the whole set D∗ even for word v such that π(v) is not an integer, and also that, if π(v) is in N, then χD(v) is the unique pq-representation of π(v).


- (2,0)
- (3,1)
- (4,2)


- (1,0)
- (2,1)
- (3,2)


- (0,0)
- (1,1)
- (2,2)


- (0,1)
- (1,2)


(0,2)

2 1 0

(4,0)

- (3,0)
- (4,1)


21 2

(1,0)

- (0,0)
- (1,1)
- (2,2)


- (0,1)
- (1,2)


(1,2)

0 1 (2,0)

(a) The converter for the addition.

(b) The converter on {−1, 0, 1, 2}.

Figure 4. Two converters for the 32 number system.

- Remark 15: As pq is not a Pisot number (when q = 1), the conversion from any representation onto the representation computed by the greedy algorithm is not realized by a ﬁnite transducer (see [14, Ch. 7]).


- 4. The tree Tp


q

The free monoid A∗ is classically represented as the nodes of the (inﬁnite) full p-ary tree: every node is labeled by a word in A∗ and has p children, every edge between a node and each of its children is labeled by one of the letter of A and the label of a node is precisely the label of the (unique) path that goes from the root to that node.

As the language Lp

is preﬁx-closed, it can naturally be seen as a subtree of the full p-ary tree, obtained by cutting some edges. This will form the tree Tp

q

(after we have changed the label of nodes from words to the numbers represented by these words). This tree, or, more precisely, its inﬁnite paths, will be the basis for the representation of reals in the pq number system. We give now an ‘internal’ description of Tp

q

, based on the deﬁnition of a family of maps from N to N, which will proved to be eﬀective for the study of inﬁnite paths.

q

- 4.1. Construction of the tree Tp


. Deﬁnition 16: (i) For each a in A, let τa: N → N be the partial map

q

deﬁned by:

∀n ∈ N τa(n) =   

1 q(pn + a) if 1

q(pn + a) ∈ N undeﬁned otherwise

We write d(n) = {a ∈ A : τa(n) is deﬁned}, Md(n) = max{d(n)} for the largest digit for which τa(n) is deﬁned, and md(n) = min{d(n)} for the smallest digit with the same property.

- (ii) The tree Tp

q

is the labeled inﬁnite tree (where both nodes and edges are labeled) constructed as follows. The nodes are labeled in N, and the edges in A, the root is labeled by 0. The children of a node labeled by n are nodes labeled by τa(n) for a in d(n), and the edge from n to τa(n) is labeled by a.

- (iii) We call path label of a node s of Tp


, and write p(s), the label of the path from the root of Tp

q

made of nodes whose path label does not begin with a 0.

to s. We denote by Ip

the subtree of Tp

q

q

q

For example, the ﬁrst six levels of T3

are shown at Figure 5. The very way Tp

and I3

2

2

is deﬁned implies that if two nodes have the same label, they are the root of two isomorphic subtrees of Tp

q

and it follows from Lemma 6 that the converse is true, that is, two nodes which hold distinct labels are the root of two distinct subtrees of Tp

q

. As no two nodes of Ip

have the same label,

q

q

we have Proposition 17: If q = 1 no two subtrees of Ip

are isomorphic.

q

Deﬁnition 16 and the MD algorithm imply directly the following facts that will be used in the sequel, most often without explicit reference. Lemma 18: For every n in N, it holds:

- (i) md(n) = d(n) ∩ {0,1,...,q − 1} and Md(n) = d(n) ∩ {p − q,...,p − 1}.
- (ii) a ∈ d(n) and a + q ∈ A =⇒ a + q ∈ d(n).
- (iii) a,a + q ∈ d(n) =⇒ τa+q(n) = τa(n) + 1.
- (iv) md(n + 1) = Md(n) + q − p and τmd(n+1)(n + 1) = τMd(n)(n) + 1. And ﬁnally:
- (v) The label of every node s of Tp


is π(p(s)). In particular, it follows:

q

Corollary 19: ∀n ∈ N d = md(n) ⇐⇒ τd(n) =

- p

- q


n .

1

1

2

2

0 0

0

0

17

16

15

1

14

2

0

13

11

1

12

10

2

11

1

0

9

10

2

1

8

7

9

0

2

7

8

1

0

6

2

1

7

6

2

0

5

6

2

0

4

5

1

4

0

5

1

2

4

1

3

2

4

3

2

0

3

2

0

2

3

2

0

2

0

1

2

1

1

2

1

1

1

1

1

1

2

2

2

2

0

0

0

0

0

0

0

0

0

Figure 5. The tree T3

, the tree I3

2

2

in grey and double edge.

This statement induces the deﬁnition of the following sequence. Deﬁnition 20: Let (Gk)k∈N be the sequence of integers deﬁned by:

- p

- q


Gk , ∀k ∈ N. It then comes, by induction on k:

G0 = 1 and Gk+1 =

- Proposition 21: The nodes of depth k in Tp

q

, ordered by their path label in the lexicographic (or radix) order, are labeled by integers from 0 to Gk − 1.

We shall return to the computation of the Gk’s at Section 4.4.

- 4.2. Minimal and maximal words. The inﬁnite paths in the tree Tp


q

will be used in Section 5 to deﬁne the representations of real numbers. Here we consider only some particular inﬁnite paths (or words) in Tp

q

.

We denote by W(n) (resp., by w(n)) the label of the inﬁnite path that starts from a node with label n and that follows always the edges with the maximal (resp., minimal) digit label. Such a word is said to be a maximal word (resp., a minimal word) in Tp

q

. The following is a direct consequence of Lemma 18 (i).

- Proposition 22:


- (i) For all n ∈ N,W(n) ∈ {p − q,...,p − 1}N and w(n) ∈ {0,...,q − 1}N.
- (ii) Conversely let u be the label of an inﬁnite path in Tp

q

.

If u is in {p−q,...,p−1}N, then there exists an n such that u = W(n) and if u is in {0,...,q−1}N, then there exists an n such that u = w(n).

- (iii) For every n, the digit-wise diﬀerence between w(n + 1) and W(n) is (p − q)ω.


Two special cases are worth special notations; we note: tp

= w(1). The inﬁnite word tp

= W(0) and gp

q

q

is the maximal element with respect to the lexicographic order of the label of all inﬁnite paths of Tp

q

that start from the root. Since τq(0) = 1, the inﬁnite word q gp

q

is the minimal element with respect to the lexicographic order of the label of all inﬁnite paths of Ip

q

that start from the

q

root. Notice that, for any rational pq, 0ω is the minimal element with respect to the lexicographic order of the label of all inﬁnite paths of Tp

and that, if q = 1, that is, in an integer base, W(n) = (p − 1)ω, and w(n) = 0ω for every n in N.

q

- Example 2: For pq = 32,


= 2 1 2 2 1 1 1 2 2 1 2 1 1 2 2 1 2 1 2 1 1 2 2 1 ··· and g3

t3

2

= 1 0 1 1 0 0 0 1 1 0 1 0 0 1 1 0 1 0 1 0 0 1 1 0 ···. which illustrates, in particular, Proposition 22 (iii).

2

, were indexed from right to left or, if one prefers, from left to right by decreasing nonnegative integers, always ending with 0; the possibility of extending the indexation to the right after the ‘radix’ point, and of using decreasing negative integers, up to minus inﬁnity, for indexing the ‘fractional’ part of a writing was mentioned at Section 2.3. When we deal with inﬁnite words that will correspond to representations of numbers with only fractional part — as it will be the case in the next section — we ﬁnd it much more convenient to change the convention of indexing and use the positive indices in the increasing order (and starting from 1) from left to right.

In Section 3, words of Lp

, and thus labels of ﬁnite paths of Tp

q

q

In particular, we write

= g1 g2 g3 ···, and by induction and using Corollary 19 and the fact that the label of a node is the value of its path label it then comes:

gp

q

Corollary 23: G0 = π(q) = 1 and Gk = π(qg1g2 ···gk) for all k ∈ N.

. According to the convention we have just taken on the indexing of inﬁnite words, the evaluation map takes the following form:

- 4.3. Evaluation of infinite words in Tp


q

1 q i 1

- (7) ∀a = a1 a2 ··· ∈ AN π(. a) =


ai

q p

i

.

We use the radix point ‘.’ on the left of the inﬁnite word in order to mark the position of the index 0 and distinguish clearly between the use of the evaluation map π in equations such as Corollary 23 and (7). Let a = a1a2 ··· be in AN and x = π(. a). With these notations we clearly have:

h

- p

- q


(8) x = π(a1 a2 ···ah.ah+1 ah+2 ···), for all h ∈ N

h

h

q p

q p

π(a1 a2 ···ah) = lim

- (9) π(a[h]) As in an integer base system, we have: Proposition 24: [7] The map π: AN → R is continuous.


x = lim

h→∞

h→∞

the subset of AN that consists of the labels of inﬁnite paths starting from the root of Tp

Notation 25: Let us denote by Wp

q

.

q

are the words in 0∗Lp

Note that the ﬁnite preﬁxes of the elements of Wp

. A

q

q

direct consequence of Lemma 8 is the following. Proposition 26: If q &gt; 1, then no element of Wp

, but 0ω, is eventually periodic.

q

From (8), it then follows:

- Lemma 27: Let a = a1 a2 ··· be in Wp

q

and x = π(.a). Then, for every k ∈ N,

- p

- q


k

x =π(a1 a2 ···ak)+ ρk(x) with ρk(x)= π(. ak+1 ak+2 ···) &lt;

p − 1 p − q

.

Proof. The statement holds because π(a1 a2 ···ak) is an integer as a is in Wp

q

and the inequality is strict as no word of Wp

q

may end in (p − 1)ω.

We call branching a node v of Tp

q

if it has at least two children, that is, if d(π(p(v))) has at least two elements.

- Lemma 28: Let v be any branching node in Tp

q

, and n = π(p(v)) its label. Let a1 and b1 = a1+q be in d(n) and let m1 = τa

1

(n) and m2 = τb

1

(n) = m1+1. Write W(m1) = a2 a3 ··· and w(m2) = b2 b3 ···. Then, it holds

(10) π(. a1 a2 a3 ···) = π(. b1 b2 b3 ···). Proof. Proposition 22 (iii) directly yields the computation:

π(. a1 a2 a3 ···) − π(. b1 b2 b3 ···) =

1 q

(−q)

q p

+ (p − q)

i 2

q p

i

and the right member is clearly equal to 0.

We then deﬁne the two real numbers ω

p q

and γ p

q

by:

(11) ω

p q

= π(. tp

q

) and γ p

q

= π(. q gp

q

), and Lemma 28 implies: γ p

q

= π(. 0 tp

q

) = qp ω

- p

- q


. The next property is a kind of a converse of Lemma 28 but a bit more technical.

- Lemma 29: Suppose q 2 and let k and r be two integers, k &gt; qp−−1q and r = p q−−2q . Let n be any non negative integer and u and v two words of the


same length such that π(u) = n and π(v) = n + k. Then

+r

q p

π(.v w(n + k)) − π(.u w(n))

. Proof. The following notation, inspired by Corollary 19, will be convenient: µ(n) = τmd(n)(n) =

- p

- q


ω

- p

- q


n

for n in N, and of course µi+1(n) = µ(µi(n)). The proof goes in three steps. Since pq n − q−q1 pq n, the choice of k implies, for every n in N,

q − 1 q

p q

p q

p q

p q

(n + k) −

(n + k) −

&gt; k. Thus, since the left handside is an integer,

n

n +

- (12) ∀n ∈ N µ(n+k) µ(n)+k+1 and ∀i ∈ N µi(n+k) µi(n)+k+i . It then holds, for every n, m, and z in N:

- p

- q


(n + m + z)

- p

- q


n +

- p

- q


m +

- p

- q


z − 2

q − 1 q

. The choice of r implies then

- p

- q


(k + r)− 2

q − 1 q

k + 1 +

- p

- q


r − 2

q − 1 q

= k + r +

(p − q)r − (q − 2) q

k + r. And it then follows, by induction on j,

- (13) µj(n + k + r) µj(n) + Gj−1 + k + r, an inequality that follows from (12) for j = 1. Indeed, it holds:


- p

- q


p q

- p

- q


µj(n) +

µ µj(n) + Gj−1 + k + r =

Gj−1 +

(k + r)

q − 1 q

- p

- q


µj+1(n) + Gj +

(k + r) − 2

µj+1(n) + Gj + k + r.

For sake of brevity let us write now a = uw(n) and b = vw(n+k). By deﬁnition of w(n) and of µi(n), it comes π(a[h].) = µi(n) for h = +i. Equation (13) may then be rewritten as

∀j ∈ N π(b[h].) − π(a[h].) Gj−1 + k + r with h = + r + (j − 1),

and from (9) it follows

π(.b) − π(.a) lim

j→+∞

=

q p

+r+j−1

q p

(Gj−1 + k + r)

+r p q

j

q p

lim

Gj−1 .

j→+∞

again. But this time every node s is given an ordinate equal to π(p(s)); nodes at the same level in the tree are given the same abscissa (as in Figure 5) and the distance between two levels of the tree is multiplied by pq when the level increases, which gives the fractal aspect.

Figure 6 shows the tree T3

2

- 4.4. The Josephus Problem. The above deﬁnitions and notations allow us to give another expression for the integer sequence (Gk)k∈N.


Proposition 30: For every k in N, there exists an integer ek, 0 ek &lt; pq−−1q, such that

k+1

- p

- q


− ek. Proof. From the deﬁnition of γ p

Gk = γ p

q

and as in Lemma 27, it follows:

q

γ p

q

- p

- q


k+1

= π(q g1 ···gk.) + π(.gk+1gk+2 ···) = Gk + ek,

where ek is an integer strictly smaller than pq−−1q since gi is in {0,...,q − 1} for every i 1.

k+1 . Remark 32: Still in the case where p 2q − 1, then for every k 1, the digit gk of the pq-expansion of γ p

p q

Corollary 31: If p 2q − 1 then, for every k in N, Gk = γ p

q

is obtained as follows: (i) compute Gk+1 = pqGk (ii) gk+1 = q Gk+1 (mod p). The deﬁnition of the sequence Gk and the computation of γ p

q

have been developed not only because they are important for the description of Tp

q

but also as they relate to a classical problem in combinatorics.

q

Inspired by the so-called “Josephus problem”, Odlyzko and Wilf consider, for

- a real α &gt; 1, the iterates of the function f(x) = α x : f0 = 1 and fn+1 = α fn for n 0. They show (in [17]) that in the cases where α 2, or α = 2−1/q for


ω3

2

1.5

1

17

1

11

2

1

16

0

7

2

1

10

15

0

2

2

2

14

0

1

4

6

9

0

0

1

13

2

2

2

8

12

0

0

1

1

5

1

11

1

1

7

2

2

3

0

10

0

2

2

1

1

4

6

9

0

0

2

2

8

0

1

1

5

1

1

7

2

3

0

2

2

1

4

6

0

0

0.5

2

1

1

5

1

2

3

0

2

1

2

4

0

2

1

1

2

3

0

2

1

2

1

2

0

2

1

1

2

1

1

2

2

2

0

0 0

0

0

0

0

0

0

0

0

0

0

0

0

(with four more levels)

Figure 6. Another view on T3

2

some integer q 2, then there exists a constant H(α) such that fn = H(α)αn for all n 0.

Thus, we obtain the same result as in [17] for any rational α = pq, with p 2q − 1, and we ﬁnd H(pq) = pq γ p

. Our method does not yield an “independent” way of computing this constant, as was called for in [17], but the pq-expansion of ω

= ω

- p

- q


q

gives at least an easy algorithm. In the case where q = p − 1 (the Josephus case), the constant ω

- p

- q


is the constant K(p) in [17]. In this case the integer ek of Proposition 30 is less than

- p

- q


- p − 2, and this is the same bound as in [17].


- Example 3: For pq = 32, the constant ω3


is the constant K(3) already discussed in [17, 11, 24]. Its decimal expansion:

2

= 1.6 2 2 2 7 0 5 0 2 8 8 4 7 6 7 3 1 5 9 5 6 9 5 0 9 8 2 ··· is recorded as Sequence A083286 in [23]. Observe that, in the same case, the sequence (Gk)k 1 is Sequence A061419 in [23].

ω3

2

- 5. Representation of the reals Every inﬁnite word a in AN is given a real value x by π:


x = π(.a), and a is called a pq-representation of x. Our purpose here is to associate with every real number a pq-representation which will be as canonical as possible. In contrast with what is done in Pisot base number systems, where the canonical representation, the greedy expansion, is deﬁned by an algorithm which computes it for every real, we set these canonical pq-expansions a priori. Then we have to prove: ﬁrst, that they represent indeed the reals and, second, to what extent they are canonical.

In a second part, we give an algorithmic way to compute a pq-representation

which we call the companion pq-representation. This representation is not on the alphabet A anymore but on a larger alphabet with negative digits. We

investigate then how one can recover the pq-expansion from the companion pqrepresentation and it is from their relationships that we shall derive in the next

section the new results on the power of rational numbers.

- 5.1. The pq-expansions of real numbers. As announced, the set of pqexpansions is deﬁned a priori and not algorithmically.


Deﬁnition 33: The set of expansions in the pq number systems is Wp

.

q

is a pq-expansion of the real x = π(.a) and conversely any element of AN which does not belong to Wp

In other words, an element a of Wp

q

is not a pq-expansion.

q

The following Lemma 34 and Theorem 2 tell respectively that pq-expansions are not too many nor too few and vindicate the deﬁnition.

→ R is order preserving. Proof. Let a and b be in Wp

Lemma 34: The map π: Wp

q

. If a b then, for every k in N, a1 a2 ···ak

q

- b1 b2 ···bk and then, by Corollary 12, π(a1 a2 ···ak) π(b1 b2 ···bk). By (9), π(. a) π(. b).

By contrast, it follows from the examples given after Corollary 12 that the map π: AN → R is not order preserving. Let Xp

q

= π(Wp

q

). The elements of Xp

q

are nonnegative real numbers less than or equal to ω

- p

- q


: Xp

q

⊆ [0,ω

- p

- q


] (note that ω

- p

- q


&lt; pp−−1q).

- Theorem 2: Every real in [0,ω


- p

- q


] has at least one pq-expansion, that is, Xp

q

= [0,ω

p q

]. Proof. By deﬁnition, the set Wp

q

is the set of inﬁnite words w in AN such that any preﬁx of w is in 0∗ Lp

q

. As 0∗ Lp

q

is preﬁx-closed — since Lp

q

is preﬁxclosed and the empty word belongs to Lp

q

— Wp

q

is closed (see [19]) in the compact set AN, hence compact. Since π is continuous, Xp

q

is closed. Suppose that [0,ω

- p

- q


] \ Xp

q

is a nonempty open set, containing a real u. Let y = sup{x ∈ Xp

q

: x &lt; u} and z = inf{x ∈ Xp

q

: x &gt; u}. Since Xp

q

is closed, y and z both belong to Xp

q

. Let a = a1 a2 ··· be the largest pq-expansion of y and b = b1 b2 ··· the smallest pq-expansion of z (in the lexicographic order). Of course, a b since a = b. Let a1 ···aN be the longest common preﬁx of a and b (with the convention that N can be 0). Set m = π(a1 ···aN.), n = π(a1 ···aNaN+1.) and p = π(a1 ···aNbN+1.). Then

a a1 ···aNaN+1W(n) a1 ···aNbN+1w(p) b.

By the choice of b, π(.a1 ···aNaN+1W(n)) &lt; z, and by the choice of a, a = a1 ···aNaN+1W(n). Symmetrically, b = a1 ···aNbN+1w(p).

If aN+1 + q &lt; bN+1, then there exists a digit c in d(m) such that aN+1 + q

- c &lt; bN+1. For any c in AN such that c = a1 ···aN c c is in Wp


(and there exist some), we have

q

a c b.

Whatever the value of π(.c), y or z, we have a contradiction with the extremal choice of a and b.

If aN+1 + q = bN+1, then p = n + 1 and z = y by Lemma 28, hence a contradiction. And thus Xp

= [0,ω

].

p q

q

is said to be eventually maximal (resp., eventually minimal) if it has a suﬃx which is a maximal (resp., minimal) word. From Lemma 28, follows

A word in Wp

q

is eventually maximal, then x = π(.a) has another

Proposition 35: If a in Wp

q

p q-expansion which is eventually minimal, and conversely.

that have more than one pq-expansion is

Theorem 36: The set of reals in Xp

q

countably inﬁnite. The pq-expansions of such reals are eventually maximal or eventually minimal.

We have seen, with Lemma 28, that to every branching node in Tp

cor-

q

responds a real with at least two pq-expansions. The theorem will thus be established when the following proposition will be proved.

], with more than one pq-expansion. Then x has at most k + 1 pq-expansions, where k is the least integer strictly greater than pq−−1q, and can be associated with at most k branching nodes of Tp

Proposition 37: Let x be a real in [0,ω

- p

- q


. The smallest of these expansions is eventually maximal and the largest eventually minimal; the others, if any, are both eventually maximal and eventually minimal.

q

be the (closed) set of pq-expansions of x. Let a = a1 a2 ··· be the smallest and b = b1 b2 ··· the largest pq-expansion of x (in the lexicographic order) and, as above, let a1 ···aN be the longest common preﬁx of a and b (with the convention that N can be 0).

Proof. Let R = π−1(x) ∩ Wp

q

Let c = c1c2 ··· be in R and diﬀerent from (and thus smaller than) b. We ﬁrst claim that it does not exist any integer h such that π(b[h].) − π(c[h].) k + 1. Suppose the contrary, write π(c[h].) = n − 1, π(b[h].) = m n + k and let d be the word of 0∗Lp

of length h such that π(d) = n. It then holds

q

c d w(n) b[h]w(m) b,

and thus, by Lemma 29,

π(.c) π(.d w(n)) &lt; π(.b[h]w(m)) π(.b),

which contradicts π(.c) = π(.b) = x. This directly implies that R, which consists of the c in Wp

such that a c b, contains at most k + 1 elements and the corresponding subtree of Tp

q

at most k branching nodes. Suppose now that for an integer h greater than N, ch+1 is not the ‘maximal’

q

digit, that is, ch+1 is smaller than Md(π c[h]. ). Let us write c h = W(π c[h] ). It then holds:

c c[h] c h b.

From this we deduce that the sequence of integers h such that ch+1 is not the ‘maximal’ digit is ﬁnite (and smaller than k) and thus that c is eventually

maximal. Symmetrically, any pq-expansion in R that is diﬀerent from (and thus larger than) a is eventually minimal.

It follows in particular that if p 2q then no real number has more than two

p q-expansions. A simple combinatorial argument allows to widen the condition

— and to recover the case pq = 32. Corollary 38: If p 2q − 1, then no real number has more than two pqexpansions.

Proof. Suppose p = 2q − 1 since the other cases are already settled by Proposition 37. If x has more than two pq-expansions, then by Proposition 37 one is both eventually maximal and eventually minimal and thus eventually written (cf. Proposition 22) on the alphabet:

{0,...,q − 1} ∩ {p − q,...,p − 1} = {q − 1}

reduced to one letter, since p − q = q − 1. Contradiction, since no pq-expansion is eventually periodic.

Remark 39: In contrast with the classical representations of reals, the ﬁnite preﬁxes of a pq-expansion of a real number, completed by zeroes, are not pqexpansions of real numbers (though they can be given a value by the function π of course), that is to say, if a non empty word w is in Lp

, then the word w 0ω does not belong to Wp

q

.

q

- 5.2. The companion pq-representation and the co-converter. A fea-


ture of the pq-expansion of the integers is that it is computed ‘least signiﬁcant digit ﬁrst’, that is, from right to left. This is quite a reasonable process for

integers, and becomes problematic when it comes to the reals and to the computation from right to left of a representation which is inﬁnite to the right.5 This diﬃculty is somewhat overcome with the deﬁnition of another pq-representation for the reals; it can be computed with any prescribed precision (provided we can compute in Q with the same precision) and somehow from left to right. The price we have to pay for this is that we use a larger alphabet of digits, containing negative digits, exactly in the same way as the Avizienis representation of reals which uses negative digits and allows to perform addition from left to right (cf. [2]).

Let ψ: R+ → Z be the function deﬁned by:

ψ(x) = q

p q

x − p x .

Lemma 40: The function ψ is periodic of period q and for all x in R+, ψ(x) belongs to the digit alphabet

C = {−(q − 1),...,0,1,...,p − 1}. Proof. The function ψ is clearly periodic, of period q. It holds:

p q

- p

- q


x −

&lt;

- p

- q


x

- p

- q


x &lt;

p q

x + 1.

This line being multiplied by q, the two rightmost inequalities give −q &lt; ψ(x) and considering that q pq x −px is nonpositive, the leftmost inequality gives ψ(x) &lt; p.

Deﬁnition 41: For every x in R+, the inﬁnite sequence ϕ(x) deﬁned by:

ϕ(x) = c = c1c2 ···cn ··· with cn = ψ

- p

- q


n−1

x for every n ≥ 1

is called the companion pq-representation of x.

- 5 As W. Allen said: “The inﬁnite is pretty far, especially towards the end.”


ψ(x)

−1

2

1

0

x

1 2

6

ψ(x)

5

4

3

2

1

0

x

1 2 3

- −1
- −2


(a) pq = 32

(b) pq = 73

Figure 7. The function ψ

If q = 1, cn is precisely the n-th digit after the radix point in the expansion of x in base p. An obvious computation yields, with the notation of Deﬁnition 41,

- (14) π(c1 ···cn.) =

p q

n

x −

- p

- q


n

x

from which the name ‘companion representation’ is easily justiﬁed (recall that {x} denote the fractional part of the number x: {x} = x − x ):

Proposition 42: For every x in R+, ϕ(x) is a pq-representation of {x}. Proof. From (9), it comes:

π(.ϕ(x)) = lim

n→∞

q p

n

π(c1 ···cn.) = lim

n→∞

q p

n p q

n

x − x = x − x

since the limit when n tends to inﬁnity of p q n pq

n

x is x.

Let x be in [0,ω

- p

- q


], x p

q

= a = a1a2 ··· its pq-expansion, and ϕ(x) = c = c1c2 ··· its companion representation. As in Lemma 27, we note ρn(x) =

π(.an+1an+2 ···) and it holds: 0 ≤ ρn(x) &lt; pp−−q1. From the same lemma, for k = n and k = n − 1, and from the deﬁnition of cn:

cn = ψ

- p

- q


n−1

x = q

p q

n

x − p

p q

n−1

x ,

it comes, since q π(a1 ···an) = p π(a1 ···an−1) + an:

- (15) cn + p ρn−1(x) = an + q ρn(x).


Deﬁnition 43: Let Ap

= H,C × A,F,H,H be the letter-to-letter (left) trans-

q

ducer with set of states H = {h ∈ N | 0 h &lt; pp−−1q} and whose set of transitions F is deﬁned by:

- (16) h,(c,a),h ∈ F ⇐⇒ p h + c = q h + a. By comparison with (6):


(6) z,(d,a),z ∈ E ⇐⇒ q z + d = p z + a. we recognize that Ap

is the transposed automaton of the converter CC (once the label of the states have been changed to their opposite). Equation (15) amounts then to the proof of the following.

q

], c its companion representation and a

Theorem 44: Let x be a real in [0,ω

p q

a pq-expansion of x. Then (c,a) is the label of an inﬁnite path which begins in the state ρ0(x) = x in the transducer Ap

.

q

Let us write the digit alphabet C = {−(q − 1),...,0,1,...,p − 1}, the image of the function ψ, as the disjoint union C = C1 ∪ C2 ∪ C3 with C1 = {−(q − 1),...,−1}, C2 = {0,...,q − 1} and C3 = {q,...,p − 1}.

If p 2 q − 1, the interesting case which we have already considered, Ap

has then only two states. The transducer Ap

q

is drawn at Figure 8 (a) and the case

q

- p

- q = 32 at Figure 8 (b) (compare with Figure 4 (b) above).


- ∀a ∈ C2 ∪ C3
- ∀b ∈ C3
- ∀c ∈ C1 ∪ C2
- ∀d ∈ C1


(c,c + p − q)

(a,a)

(d,d + p)

0 1

(b,b − q)

- (0,0)
- (1,1)
- (2,2)


(1,0)

- (0,1)
- (1,2)


(1,2)

0 1 (2,0)

(a) The general case Ap q

, p 2 q − 1.

(b) The transducer A3 2

.

Figure 8. The transducer that converts the companion representation into a pq-expansion.

The computation of the companion representation is the ﬁrst step of the “algorithm” for the computation of pq-expansions of the real numbers. Let x be

in [0,ω

], and let c be its companion representation. Let n be a ﬁxed (large) positive integer and v = c1 ···cn be the preﬁx of length n of c. When v is read from right to left by the converter CC, which is the transposed of Ap

p q

, and taking a state s as initial state, the output is a word f(s) of length n on the alphabet A and which depends upon s. The maximal common preﬁx of all these words f(s) is the beginning of all the pq-expansions of x.

q

To get longer preﬁxes one has to make the computation again with an n larger than n, but it is not possible to know in advance how large this n has to be in order to get a better approximation.

A characterization of the companion representation of the reals that have multiple pq-expansions is given now. Proposition 45: Suppose that p ≥ 2q − 1. A real x has two pq-expansions if and only if its companion representation is eventually in C2N. Proof. Under the hypothesis, Ap

has only two states, labeled with 0 and 1, and if a digit c belongs to C1 (resp., to C3), then a transition labeled (c,a) goes out from state 1 (resp., from state 0).

q

Let x be a real and c its companion representation. By Theorem 2, x has

at least one pq-expansion a and by Theorem 44, (c,a) is the label of an inﬁnite path in Ap

.

q

If c is not eventually in C2N, then there is an increasing sequence of indices (ni) such that cn

belongs to C1 ∪ C3. The state from which the transition starts labeled (cn

i

,.) is uniquely determined. As the transducer Ap

is codeterministic, i.e. input co-deterministic, this implies — by reading backwards from the indices where the state is determined — that the inﬁnite path labeled by (c,a) is unique and x can have only one pq-expansion.

i

q

Assume now that c is eventually in C2N, that is, there exists N &gt; 0 such that for any n ≥ N, cn belongs to C2. In the transducer Ap

there are no transitions from state 0 to state 1, or from state 1 to state 0, with input label in C2. Thus the path with label (c,a) stays eventually in state 0 or in state 1. Suppose it stays eventually in state 0, that is a stays eventually in C2N as well, hence is a minimal word. By Proposition 35, x has another pq-expansion. Conversely if the path labeled by (c,a) stays eventually in state 1, then a stays eventually in C3N, hence is a maximal word, and for the same reason x has another pq-expansion.

q

- 6. On the fractional part of the powers of rational numbers


We are now in a position to explain how the characterization of the pq-expansions of the reals applies to the study of the distribution of the powers of a rational

number as presented in the introduction, how it allows to prove Theorem 3 and how close it is from the original description of the ‘conjectured’ Z-numbers. For that purpose, we ﬁrst give the description of the inverse of the function ψ — in the case that really interest us, namely, when p 2 q − 1 — and for easiness of writing, of the function ψ(q x) indeed.

Lemma 46: Suppose p ≥ 2q − 1. For every c in C2 = {0,...,q − 1} let kc be the unique integer in A = {0,...,p − 1} such that q kc = c (mod p). Then ψ(q x) = c if, and only if, {x} belongs to the interval p 1kc, p1(kc + 1) .

Proof. The uniqueness of kc follows from the fact that p and q are coprime:

- q (k − k ) = 0 (mod p) implies k = k (mod p) and thus k = k if k and k are both in A. For the same reason


ψ(q x) = q p x − p q x = c

implies that there exists a unique pair (kc,jc) such that px = kc and qx = jc and with kc in A and jc in C2.

Hence ψ(q x) = c if, and only if, x ∈ q 1jc, 1q(jc + 1) 1pkc, 1p(kc + 1) . By hypothesis on c, and on p and q, it holds

0 q kc − p jc q − 1 p − q.

Dividing these inequalities by p q it comes 1qjc 1pkc and p1(kc + 1) 1q(jc + 1) and the lemma holds.

Notation 47: For a ﬁxed rational pq we denote by Yp

q

the subset:

Yp

=

q

0 c q−1

1 p

kc,

1 p

(kc + 1)

where the kc’s are deﬁned as in Lemma 46. The set Yp

is a subset of 0,1 that consists of the union of q intervals of length p1. For instance:

q

1 3

- 2

- 3


∪

Y3

,1 . Lemma 46 may be reworded as ψ(q x) ∈ C2 if and only if {x} ∈ Yp

= 0,

2

.

q

Remark 48: Loosely speaking, the set Yp

corresponds to the way of distributing

q

as evenly as possible q intervals of length p1 inside 0,1 . Another way to describe Yp

is, as we try to represent at Figure 9, to consider the Christoﬀel word that connects the origin to the point (p,q): this word contains q occurrences of b’s and q runs of a’s with p a’s in total. If the abscissa is scaled by p1, the ﬁrst a in each of the q runs corresponds to one of the intervals that compose Yp

q

. (For Christoﬀel words, see [14], for instance.)

q

ψ(q x)

2

1

0

−1

| | | |
|---|---|---|
| | | |


x

1

6

ψ(q x)

5

4

3

2

1

0

- −1
- −2


| | | | | | | |
|---|---|---|---|---|---|---|
| | | | | | | |
| | | | | | | |


x

1

(a) pq = 32 k0 = 0, k1 = 2.

(b) pq = 73 k0 = 0, k1 = 5, k2 = 3.

Figure 9. The function ψ and the subset Yp

.

q

The generalized Mahler’s notation is then:

Zp

q

Yp

q

= z ≥ 0 ∃N ∈ N ∀n N z

These notations being given, Theorem 3 reads then:

- p

- q


n

∈ Yp

q

.

- Theorem 3: If p 2q − 1, Zp


is countably inﬁnite. It is indeed a direct consequence of the following:

Yp

q

q

Theorem 49: Let p ≥ 2q − 1. A positive real z belongs to Zp

if and only if q z has two pq-expansions.

Yp

q

q

Proof. From Proposition 45 follows that a real x has two pq-expansions if and only if, there exists N &gt; 0 such that for any n &gt; N, cn = ψ x pq n−1 belongs

to C2, and by Lemma 46, if, and only if,

p q

n−1 x q

1 p

∈

[

0 c q−1

and this concludes the proof.

kc,

1 p

(kc + 1)[= Yp

q

As one can consider arbitrarily large rationals pq that meet the condition p ≥ 2q − 1, it then comes: Corollary 50: For any ε &gt; 0, there exists a rational pq and a subset Yp

⊆ 0,1 of Lebesgue measure less than ε such that Zp

q

is countably inﬁnite. Let us now come back to the original paper of Mahler. A so-called Z-number

Yp

q

q

is a real number z such that for every n, z 32 n ∈ 0, 12 . With slight changes in Mahler’s original notation, we write the decomposition into integer/fractional

parts as

n

3 2

z

= hn + rn.

As rn+1 is in 0, 21 , it follows that if hn is even, then rn is in 0, 13 , and if hn is odd, then rn is in 13, 12 . This implies that either

n

3 2

hn 2

rn 2

rn 2

1 6

z 2

∈ 0,

=

+

with

or

n

hn − 1 2

z 2

3 2

rn + 1 2

rn + 1 2

- 2

- 3


3 4

∈

=

+

with

,

holds according to the parity of hn. In other words:

n

z 2

3 2

1 6

- 2

- 3


- 3

- 4


∈ 0,

- (17)


,

holds for all n and Theorem 49 implies that z has two 32-expansions. Furthermore, under the assumption that z is a Z-number, Mahler computes

an ‘expansion’ in base 23 of r0 = {z}, which is a sequence of 0’s and 1’s and shows it is unique for a given h0 = z . In our setting, this sequence is w(h0), the minimal word in T3

which starts at a node labelled by h0. Mahler noticed that his expansion of the fractional part of a Z-number must meet further constraints — such as to contain no factor 11. The proof of the nonexistence of Z-numbers is now transferred to the study of the minimal words, which exist, and to the proof that no integer n exists such that w(n) meets the above mentioned constraints.

2

References

- [1] S. Akiyama, Mahler’s Z-number and 3/2-number system, preprint.
- [2] A. Avizienis, Signed-digit number representations for fast parallel arithmetic, IRE Transactions on electronic computers 10 (1961), 389–400.
- [3] Y. Bugeaud, Linear mod one transformations and the distribution of fractional parts {ξ(pq )n}, Acta Arithmetica 114 (2004), 301–311.

- [4] A. Cauchy, Sur les moyens d’´eviter les erreurs dans les calculs num´eriques, Comptes Rendus de l’Acad´emie des Sciences, S´erie A 11 (1840), 789–798.
- [5] A. Dubickas, Arithmetic properties of powers of algebraic numbers, The Bulletin of the London Mathematical Society 38 (2006), 70–80.
- [6] A. Dubickas, On the distance from a rational power to the nearest integer, Journal of Number Theory 117 (2006), 222–239.
- [7] S. Eilenberg, Automata, Languages and Machines, Vol. A, Academic Press, New York, 1974.
- [8] L. Flatto, J. C. Lagarias and A.D. Pollington, On the range of fractional parts {ξ(p/q)n}, Acta Arithmetica 70 (1995) 125–147.
- [9] A. S. Fraenkel, Systems of numeration, The American Mathematical Monthly 92 (1985), 105–114.
- [10] Ch. Frougny, Representation of numbers and ﬁnite automata, Mathematical Systems Theory 25 (1992), 37–60.
- [11] L. Halbeisen and N. Hungerbu¨ler, The Josephus problem, Journal de Th´eorie des Nombres de Bordeaux 9 (1997), 303–318.
- [12] J. E. Hopcroft, R. Motwani and J. D. Ullman, Introduction to Automata Theory, Languages, and Computation, Addison-Wesley Longham Publishing Co., Inc. Boston, MA, 2000.
- [13] D. Knuth, The Art of Computer Programming, Addison Wesley publishing Co., Reading Mass.-London-Don Mills, Ont, 1969.
- [14] M. Lothaire, Algebraic Combinatorics on Words, Cambridge University Press, Cambridge, 2002.
- [15] K. Mahler, An unsolved problem on the powers of 3/2, Journal of the Australian Mathematical Society 8 (1968), 313–321.
- [16] M. Mend`es France, Remarks and problems on ﬁnite and periodic continued fractions, L’Enseignement Math´ematique 39 (1993), 249–257.
- [17] A. Odlyzko and H. Wilf, Functional iteration and the Josephus problem, Glasgow Mathematical Journal 33 (1991), 235–240.
- [18] W. Parry, On the β-expansions of real numbers, Acta Mathematica Academial Scientiarum Hungaricae 11 (1960), 401–416.
- [19] D. Perrin and J.-E. Pin, Inﬁnite words, Pure and Applied Mathematics Vol. 141, Elsevier, Amsterdam, 2004.
- [20] A. D. Pollington, Progressions arithm´etiques g´en´eralis´ees et le probl`eme des (3/2)n, Comptes Rendus de l’Acad´emie des Sciences S´erie A 292 (1981), 383–384.
- [21] A. R´enyi, Representations for real numbers and their ergodic properties, Acta Mathematica Academiae Scientarium Hungaricae 8 (1957), 477–493.


- [22] J. Sakarovitch, El´ements de th´eorie des automates, Vuibert, (2003). English translation: Elements of Automata Theory, Cambridge University Press, to appear.
- [23] N. J. A. Sloane, The On-Line Encyclopedia of Integer Sequences, http://www.research.att.com/~njas/sequences/.
- [24] R. Stephan, On a sequence related to the Josephus problem, http://arxiv.org/abs/math.CO/0305348 (2003).
- [25] T. Vijayaraghavan, On the fractional parts of the powers of a number, I, Journal of the London Mathematical Society 15 (1940), 159–160.
- [26] E. Weisstein, Power fractional parts, from MathWorld, http://mathworld.wolfram.com/PowerFractionalParts.html


