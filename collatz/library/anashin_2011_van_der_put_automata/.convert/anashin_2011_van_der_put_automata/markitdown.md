1
1
0
2
c
e
D
1
2

]
L
F
.
s
c
[

1
v
9
8
0
5
.
2
1
1
1
:
v
i
X
r
a

AUTOMATA FINITENESS CRITERION IN TERMS OF VAN
DER PUT SERIES OF AUTOMATA FUNCTIONS

VLADIMIR ANASHIN

To Professor Igor Volovich on the occasion of his 65-th birthday

Abstract. In the paper we develop the p-adic theory of discrete automata.
Every automaton A (transducer) whose input/output alphabets consist of p
symbols can be associated to a continuous (in fact, 1-Lipschitz) map from p-
adic integers to p integers, the automaton function fA. The p-adic theory (in
particular, the p-adic ergodic theory) turned out to be very eﬃcient in a study
of properties of automata expressed via properties of automata functions. In
the paper we prove a criterion for ﬁniteness of the number of states of automa-
ton in terms of van der Put series of the automaton function. The criterion
displays connections between p-adic analysis and the theory of automata se-
quences.

1. Introduction

The p-adic numbers, which appeared more than a century ago in Kurt Hensel’s
works as a pure mathematical construction, see e.g. [7], at the end of XX century
were recognized as a base for adequate descriptions of physical, biological, cogni-
tive and information processing phenomena. The pioneer papers in these studies
were works of Vladimirov and Volovich [12], [13], [15] followed by monograph [14].
Although the papers (and the monograph) are focused on application of the p-adic
theory to mathematical physics, the impact of these works was much wider than
physical models only: Inspired by these works, many scientists started applying
p-adic methods to their own areas of research. Now the p-adic theory, and wider,
ultrametric analysis and ultrametric dynamics, is a rapidly developing area that
ﬁnds applications to various sciences (physics, biology, genetics, cognitive sciences,
information sciences, computer science, cryptology, numerical methods, etc.). On
the contemporary state-of-the art, the interested reader is referred to the mono-
graph [2] and references therein. The current paper concerns application of p-adic
methods to automata theory, the both mathematical and applied science which has
numerous applications in engineering sciences, linguistics, computer science, etc.
The paper displays tight connections between the p-adic theory and the theory of
automata sequences. Note also that automata may be regarded as a mathematical
model of the ‘causality law’, [18]; so the present paper may have some relations to
physics as well.

2000 Mathematics Subject Classiﬁcation. Primary 11E95; Secondary 11B85, 68Q70.
Key words and phrases. Automaton, ﬁniteness conditions, p-adic numbers, van der Put series,

automata sequences.

Supported in parts by Russian Foundation for Basic Research grant No 09-01-00653-a and by
Chinese Academy of Sciences visiting professorship for senior international scientists grant No
2009G2-11.

1

2

VLADIMIR ANASHIN

By the deﬁnition, the (non-initial) automaton is 5-tuple A = hI, S, O, S, Oi where
I is a ﬁnite set, the input alphabet ; O is a ﬁnite set, the output alphabet ; S is a non-
empty (possibly, inﬁnite) set of states; S : I × S → S is a state transition function;
O : I × S → O is an output function. The automaton where both input alphabet
I and output alphabet O are non-empty is called the transducer, see e.g.
[1]; the
automaton where the input alphabet is empty whereas the output alphabet is not
empty is called the generator. The initial automaton A(s0) = hI, S, O, S, O, s0i is
an automaton A where one state s0 ∈ S is ﬁxed; it is called the initial state. We
stress that the deﬁnition of the initial automaton A(s0) is nearly the same as the
one of Mealy automaton (see e.g.
[4]) with the only important diﬀerence: the set
of states S of A(s0) is not necessarily ﬁnite.

Given a non-empty alphabet A, its elements are called symbols, or letters. By
the deﬁnition, a word of length n over alphabet A is a ﬁnite sequence (stretching
from right to left) αn−1 · · · α1α0, where αn−1, . . . , α1, α0 ∈ A. The empty word is
a sequence of length 0, that is, the one that contains no symbols. Hereinafter the
length of the word w is denoted via |w|. Given a word w = αn−1 · · · α1α0, any
word v = αk−1 · · · α1α0, k ≤ n, is called a preﬁx of the word w; whereas any word
u = αn−1 · · · αi+1αi, 0 ≤ i ≤ n − 1 is called a suﬃx of the word w. Given words
a = αn−1 · · · α1α0 and b = βk−1 · · · β1β0, the concatenation a ◦ b is the following
word (of length n + k):

a ◦ b = αn−1 · · · α1α0βk−1 · · · β1β0.
Given an input word w = χn−1 · · · χ1χ0 over the alphabet I, an initial transducer
A(s0) = hI, S, O, S, O, s0i transforms w to output word w′ = ξn−1 · · · ξ1ξ0 over the
output alphabet O as follows (cf. Figure 1): Initially the transducer A(s0) is at the
state s0; accepting the input symbol χ0 ∈ I, the transducer outputs the symbol ξ0 =
O(χ0, so) ∈ O and reaches the state s1 = S(χ0, s0) ∈ S; then the transducer accepts
the next input symbol χ1 ∈ I, reaches the state s2 = S(χ1, s1) ∈ S, outputs ξ1 =
O(χ1, s1) ∈ O, and the routine repeats. Throughout the paper, ‘automaton’ mostly

input
· · · χi+1χi

state transition

si+1 = S(χi, si)

S

si

O

ξi = O(χi, si)

output
ξiξi−1 · · · ξ0

Figure 1. Initial transducer, schematically

stands for ‘initial automaton’; we make corresponding remarks if not. Further in
the paper we mostly consider transducers. Furthermore, throughout the paper we
consider only reachable transducers; that is, we assume that all the states of an

AUTOMATA FINITENESS CRITERION

3

initial transducer A(s0) are reachable from s0: Given s ∈ S, there exists input word
w over alphabet I such that after the word w has been feeded to the automaton
A(s0), the automaton reaches the state s. A reachable transducer is called ﬁnite if
its set S of states is ﬁnite, and is called inﬁnite if otherwise.

To the initial automaton A(s0) we put into a correspondence a family F(A) of
all subautomata A(s) = hI, ˜S, O, ˜S, ˜O, si, s ∈ S, where ˜S = ˜S(s) ⊂ S is the set of all
states that are reachable from the state s and ˜S, ˜O are respective restrictions of the
state transition and output functions S, O on I × ˜S.

Hereinafter in the paper the word ‘automaton’ stands for an initial transducer
whose input and output alphabet consists of p symbols. We mostly assume that p is
a prime although many of further results (for instance, the following Theorem 2.2)
are true without this restriction and so we identify input/output symbols with the
p-element ﬁeld Fp = {0, 1, . . . , p − 1}. Thus, for every n = 1, 2, 3, . . . the automaton
A(s0) = hFp, S, Fp, S, O, s0i maps n-letter words over Fp to n-letter words over Fp
according to the procedure described above, cf. Figure 1.

We identify n-letter words over Fp with non-negative integers in a natural way:
Given an n-letter word w = χn−1χn−2 · · · χ0 (i.e., χi ∈ Fp for i = 0, 1, 2, . . . , n − 1),
we consider w as a base-p expansion of the number χ0 + χ1 · p + · · · + χn−1 · pn−1. In
turn, the latter number can be considered as an element of the residue ring Z/pnZ
modulo pn. Thus, to every automaton A there corresponds a map fn,A from Z/pnZ
to Z/pnZ, for every n = 1, 2, 3, . . ..

Note that when necessary we may also identify n-letter words over Fp with
elements of Fn
p , the n-th Cartesian power of Fp; so further we use these one-to-one
correspondences between n-letter words and residues modulo pn (as well as between
the words and elements from Fn

p ) without extra comments.

In a similar manner, every automaton A = A(s0) deﬁnes a map fA from Zp to
Zp: Given an inﬁnite word w = . . . χn−1χn−2 · · · χ0 (that is, an inﬁnite sequence)
over Fp we consider a p-adic integer whose p-adic canonical expansion is z = z(w) =
χ0 + χ1 · p + · · · + χn−1 · pn−1 + · · · ; so, by the deﬁnition, for every z ∈ Zp we put

(1.1)

δi(fA(z)) = O(δi(z), si)

(i = 0, 1, 2, . . .),

where si = S(δi−1(z), si−1), i = 1, 2, . . ., and δi(z) is the i-th ‘p-adic digit’ of
z; that is, the i-th term coeﬃcient in the p-adic canonical representation of z:
δi(z) = χi ∈ Fp, i = 0, 1, 2, . . .. The so deﬁned map fA is called the automaton
function (or, the automaton map) of the automaton A.

The point is that the class of all automata functions that correspond to automata
with p-letter input/output alphabets coincides with the class of all maps from
Zp to Zp that satisfy p-adic Lipschitz condition with a constant 1 (1-Lipschitz
maps, for brevity), see further Theorem 2.2. The claim of the theorem is not a
completely new result: Actually the claim can be derived from a more general result
on asynchronous automata [6, Proposition 3.7]; also, in a special case p = 2 the
claim was proved in [16]. Nonetheless, as we consider only synchronous automata,
however, for arbitrary p, further in Section 2 we present a direct ‘p-adic’ proof of
Theorem 2.2. Thus, to study automata functions one can apply various techniques
of p-adic analysis.

We note that the p-adic approach (and wider the non-Archimedean one) has
already been successfully applied to automata theory. Seemingly the paper [8] is
the ﬁrst one where the p-adic techniques is applied to study automata functions;

4

VLADIMIR ANASHIN

the paper deals with linearity conditions of automata maps. For application of
the non-Archimedean methods to automata and formal languages see expository
paper [10] and references therein; for applications to automata and group theory
see [6, 5]. In [16, 18, 17] the 2-adic methods are used to study binary automata
(the ones whose input/output alphabet is F2), in particular, to obtain the ﬁniteness
criterion for these automata. In monograph [2] the p-adic ergodic theory is studied
(see numerous references therein) aiming at applications to computer science and
cryptography (in particular, to automata theory, to pseudorandom number gener-
ation and to stream cipher design) as well as to applications in other areas like
quantum theory, cognitive sciences and genetics.

The central result of the paper is the ﬁniteness criterion for automata in terms
van der Put series of automata function, Theorem 4.2. Compared to the ﬁniteness
criterion from [17], our’s criterion

• is more general (p is arbitrary prime, and not only p = 2 as in [17]);
• is more convenient, as the criterion from [17] is in terms of values of func-
tions δi(fA), i = 0, 1, 2, . . ., which are diﬃcult (or even impossible) to
obtain from standard p-adic representations of functions; whereas our’s
directly uses one of these standard representations, the van der Put series.

The paper is organized as follows:

• In Section 2 we show that the class of all automata functions of au-
tomata with p-letter input/output alphabets coincides with the class of
all 1-Lipschitz functions deﬁned on Zp and valuated in Zp.

• In Section 3 we remind basic facts about van der Put series; for instance,
the criterion if a function is 1-Lipschitz, in terms of its van der Put series.
• In Section 4 we prove main result of the paper, the automaton ﬁniteness

criterion in terms of van der Put series of the automaton function.

• We conclude in Section 5.

2. Automata functions = 1-Lipschitz functions

In the section, we prove that automata functions constitutes the class of all
1-Lipschitz functions. We ﬁrst remind a characterization of 1-Lipschitz functions
f : Zp → Zp via properties of coordinate functions; the latter are functions δi(f (x))
deﬁned on Zp and valuated in Fp = {0, 1, . . . , p − 1}. The i-th coordinate function
is merely a value of coeﬃcient of the i-th term in a canonical p-adic expansion of
f (x).

Proposition 2.1 (cf. [2, Proposition 3.35]). A function f : Zp → Zp is 1-Lipschitz
if and only if for every i = 1, 2, . . . the i-th coordinate function δi(f (x)) does not
depend on δi+k(x), for all k = 1, 2, . . . .

Theorem 2.2. The automaton function fA(s0) : Zp → Zp of the automaton A(s0) =
hFp, S, Fp, S, O, s0i is 1-Lipschitz. Conversely, for every 1-Lipschitz function f : Zp →
Zp there exists an automaton A(s0) = hFp, S, Fp, S, O, s0i such that f = fA(s0).

Proof. As si = S(δi−1(z)), si−1) for every i = 1, 2 . . ., the i-th output symbol
ξi = δi(fA(z)) depends only on input symbols χ0, χ1, . . . , χi; that is

δi(fA(z)) = ψi(δ0(z), δ1(z), . . . , δi(z))

AUTOMATA FINITENESS CRITERION

5

for all i = 0, 1, 2, . . . and for suitable maps ψi : Fi+1
Zp is of the form

p → Fp. That is, f = fA(s0) : Zp →

(2.2)

f : x =

χipi 7→ f (x) =

ψi(χ0, . . . , χi)pi.

∞

∞

i=0
X

i=0
X

By Proposition 2.1 this means that the function fA(s0) is 1-Lipschitz.

Let F⋆

Conversely, let f : Zp → Zp be a 1-Lipschitz map; the by Proposition 2.1 f
p → Fp. We now

may be represented in the form (2.2) for suitable maps ψi : Fi+1
construct an automaton A(s0) = hFp, S, Fp, S, O, s0i such that fA(s0) = f .

p be a set of all non-empty words over the alphabet Fp. We consider these
words as base-p expansions of numbers from N = {1, 2, 3, . . .} and enumerate all
these words by integers 1, 2, 3, . . . in lexicographical order in accordance with the
natural order on Fp: 0 < 1 < 2 < · · · < p − 1. This way we establish a one-to-one
correspondence between the words w ∈ F⋆
P and integers i ∈ N: w ↔ ν(w), i ↔ ω(i)
(ν(w) ∈ N, ω(i) ∈ F⋆
p). Note that ν(ω(i)) = i, ω(ν(w)) = w for all i ∈ N and all
non-empty words from w ∈ F⋆

p. Assume that ω(0) is empty word.

Now put S = N0 = {0, 1, 2, 3, . . .}, the set of all states of the automaton A under
construction, and take the initial state s0 = 0. The state transition function S is
deﬁned as follows:

(2.3)

S(r, i) = ν(r ◦ ω(i)),

where i = 0, 1, 2, . . . and r ∈ Fp. That is, S(r, i) is the number of the word r ◦ ω(i)
that is a concatenation of the word ω(i) (the word that has number i), the preﬁx,
with the single-letter word r, the suﬃx.

Now consider a one-to-one map θn(χn−1 · · · χ1χ0) = (χ0, χ1, . . . , χn−1) from the
p and deﬁne the output function of the automaton A as follows:

n-letter words onto Fn

(2.4)

O(r, i) = ψ|ω(i)|(θ|ω(i)|+1(r ◦ ω(i))),

where i = 0, 1, 2, . . . and r ∈ Fp.

As both f and fA(s0) are 1-Lipschitz, thus continuous with respect to p-adic
metric, and as N0 is dense in Zp, to prove that f = fA(s0) is suﬃces to show that

(2.5)

fA(s0)( ˜w) ≡ f ( ˜w)

(mod p|w|))

for all ﬁnite non-empty words w ∈ F⋆
base-p expansion is w. We prove that (2.5) holds for all w ∈ F⋆
by induction on n.

p, where ˜w ∈ N0 stands for a integer whose
p once |w| = n > 0

If n = 1 then ˜w ∈ Fp; so once w is feeded to A, the automaton reaches the state
S(w, 0) = ν(w) (cf. (2.3)) and outputs O(w, 0) = ψ0(θ1(w)) = f ( ˜w) mod p (cf.
(2.4)), see (2.2). Thus, (2.5) holds in this case.
Now assume that (2.5) holds for all w ∈ F⋆

p such that |w| = n < k and prove
that (2.5) holds also when |w| = n = k. Represent w = r ◦ v, where r ∈ Fp and
|v| = n − 1. By the induction hypothesis, after the word v has been feeded to A,
the automaton reaches the state ν(v) and outputs the word v1 of length n − 1 such
that ˜v1 ≡ f (˜v) mod pn−1. Next, being feeded by the letter r, the automaton (which
is in the state ν(v) now) outputs the letter O(r, ν(v)) = ψ|ω(ν(v))|(θ|ω(ν(v))|+1(r ◦
ω(ν(v)))) = ψ|v|(θ|v|+1(r ◦ v)). This means that once feeded by w, the automaton
A(s0) outputs the word v2 = (ψ|v|(θ|v|+1(r◦v)))◦v1. However, ˜v2 ≡ f ( ˜w) (mod pn),
(cid:3)
cf. (2.2).

6

VLADIMIR ANASHIN

Note 2.3. From the proof of Theorem 2.2 it is clear that the mapping

fn,A(s0) : Z/pnZ → Z/pnZ
is just a reduction modulo pn of the automaton function fA(s0): fn,A(s0) = fA(s0)mod
pn for all n = 1, 2, 3, . . ..

P

We remind that the reduction map modulo pn is the map modpn : Zp → Z/pnZ
n−1
such that x mod pn =
i=0 δi(x)pi; that is, the map modpn just deletes all terms
starting with the n-th one in the canonical p-adic expansion of x. Note that modpn
is a continuous ring epimorphism of Zp onto the residue ring Z/pnZ. Thus, given a
1-Lipschitz map f : Zp → Zp, the reduction modulo pn f mod pn : Z/pnZ → Z/pnZ
such that (f mod pn)(x) = f (x) mod pn is well deﬁned by Proposition 2.1; that is,
the so deﬁned map f mod pn does not depend on the choice of representatives in
co-sets with respect to the ideal pnZp.

Further, given a 1-Lipschitz function f : Zp → Zp via Af we denote an initial
transducer hFp, S, Fp, S, O, soi whose automaton function is f ; that is, fAf = f .
Note that the automaton Af is not unique: There are many automata that has
the same automaton function. However, this non-uniqueness will not cause misun-
derstanding since in the paper we are mostly interested with automata functions
rather than with ‘internal structure’ (e.g., with state sets, state transition and
output functions, etc.) of automata themselves.

3. Van der Put series of 1-Lipschitz functions

Now we remind deﬁnition and some properties of van der Put series, see e.g.
[9, 11] for details. Given a continuous function f : Zp → Zp, there exists a unique
sequence B0, B1, B2, . . . of p-adic integers such that

(3.6)

for all x ∈ Zp, where

∞

f (x) =

Bmχ(m, x)

m=0
X

χ(m, x) =

(cid:26)

if |x − m|p ≤ p−n

1,
0, otherwise

and n = 1 if m = 0; n is uniquely deﬁned by the inequality pn−1 ≤ m ≤ pn − 1
otherwise. The right side series in (3.6) is called the van der Put series of the
function f . Note that the sequence B0, B1, . . . , Bm, . . . of van der Put coeﬃcients of
the function f tends p-adically to 0 as m → ∞, and the series converges uniformly
on Zp. Vice versa, if a sequence B0, B1, . . . , Bm, . . . of p-adic integers tends p-
adically to 0 as m → ∞, then the the series in the right part of (3.6) converges
uniformly on Zp and thus deﬁne a continuous function f : Zp → Zp.

The number n in the deﬁnition of χ(m, x) has a very natural meaning; it is just

the number of digits in a base-p expansion of m ∈ N0:

logp m

= (the number of digits in a base-p expansion for m) − 1;

therefore n =

(cid:4)

(cid:5)
logp m

+ 1 for all m ∈ N0 (that is why we assume

logp 0

= 0).

Note that coeﬃcients Bm are related to the values of the function f in the
following way: Let m = m0 + . . . + mn−2pn−2 + mn−1pn−1 be a base-p expansion

(cid:5)

(cid:5)

(cid:4)

(cid:4)

AUTOMATA FINITENESS CRITERION

7

for m, i.e., mj ∈ {0, . . . , p − 1}, j = 0, 1, . . . , n − 1 and mn−1 6= 0, then

(3.7)

Bm =

(

f (m) − f (m − mn−1pn−1),
f (m),

if m ≥ p;
if otherwise.

It worth noticing also that χ(m, x) is merely a characteristic function of the ball
p−⌊logp m⌋−1(m) = m + p⌊logp m⌋−1Zp of radius p−⌊logp m⌋−1 centered at m ∈ N0:
B
(3.8)

χ(m, x) =

1,
0,

(

if x ≡ m (mod p⌊logp m⌋+1);
if otherwise

=

1,

if x ∈ B

p−⌊logp m⌋−1(m);

0,

(

if otherwise

Theorem 3.1 (Anashin-Khrennikov-Yurova, [3]). The function f : Zp → Zp is
1-Lipschitz if and only if it can be represented as

(3.9)

∞

f (x) =

bmp⌊logp m⌋χ(m, x),

where bm ∈ Zp for m = 0, 1, 2, . . .

m=0
X

We ﬁrst remind some notions and facts from the theory of automata sequences

4. Main theorem

following [1].

An inﬁnite sequence a = (ai)∞

i=0 over a ﬁnite alphabet A, #A = L < ∞, is
called p-automatic if there exists a ﬁnite transducer T = hFp, S, A, S, O, s0i such
that for all n = 0, 1, 2, . . ., if T is feeded by the word χkχk−1 · · · χ0 which is a base-p
expansion of n = χ0 + χ1p + · · · χkpk, χk 6= 0 if n 6= 0, then the k-th output symbol
of T is an; or, in other words, such that δA
k (fT(n)) = an for all n ∈ N0, where
k = ⌊logp n⌋ and δA

k (r) stands for the k-th digit in the base-L expansion of r.

The p-kernel of the sequence a is the set kerp(a) of all subsequences (ajpm +t)∞

j=0,

m = 0, 1, 2, . . ., 0 ≤ t < pm.

Theorem 4.1 (Automaticity criterion, cf. [1, Theorem 6.6.2]). Let p ≥ 2; then the
sequence a is p-automatic if and only if its p-kernel is ﬁnite.

Now we are able to state the main result of the paper:

Theorem 4.2 (Automata ﬁniteness criterion). Given a 1-Lipschitz function f : Zp →
Zp represented by van der Put series (3.9),

∞

f (x) =

bmp⌊logp m⌋χ(m, x),

the function f is the automaton function of a ﬁnite automaton if and only if the
following conditions hold simultaneously:

m=0
X

(i) all coeﬃcients bm, m = 0, 1, 2, . . ., constitute a ﬁnite subset Bf ⊂ Q ∩ Zp,

and

(ii) the p-kernel of the sequence (bm)∞

m=0 is ﬁnite.

Note 4.3. Condition (ii) of the theorem is equivalent to the condition that the
sequence (bm)∞

m=0 is p-automatic, cf. Theorem 4.1.

8

VLADIMIR ANASHIN

Now we are going to present equivalent statement of Theorem 4.2, in terms of

formal power series.

Given a q-element ﬁeld Fq, denote via Fq[[X]] the ring of formal power series in

variable X over Fq:

∞

denote via Fq((X)) the ring of formal Laurent series over Fq:

Fq[[X]] =

(

aiX i : ai ∈ Fq

;

)

i=0
X

Fq((X)) =

(

∞

aiX i : n0 ∈ N0, ai ∈ Fq

.

)

i=−n0
X
Denote via Fq(X) the ﬁeld of (univariate) rational functions over Fq:

Fq(X) =

: u(X), v(X) ∈ Fp[X], u(X) 6= 0

,

(cid:27)

u(X)
v(X)

(cid:26)

where Fp[X] is the ring of polynomials in variable X over Fq. As the ﬁeld Fq((X))
contains a subﬁeld Fq(X), it is possible to deﬁne algebraicity over Fq(X): A formal
aiX i is algebraic over Fp(X) if and only if there
Laurent series F (X) =
exist d ∈ N and polynomials u0(X), . . . , ud(X) ∈ Fp[X], not all zero, such that in
the ﬁeld Fq((X)) the following identity holds:

∞
i=−n0

P

u0(X) + u1(X) · F (X) + · · · + ud(X) · (F (X))d = 0.

Now we remind Christol’s theorem, [1, Theorem 12.2.5]:

Theorem 4.4 (Christol). Let p be a prime, and let a = (ai)∞
i=0 be inﬁnite sequence
over a ﬁnite non-empty alphabet A. The sequence a is p-automatic if and only if
there exists an integer ℓ ∈ N and an injection τ : A → Fpℓ such that the formal
power series

∞
i=0 τ (ai)X i is algebraic over Fpℓ(X).

By Christol’s theorem, we now may replace condition (ii) from the statement of

P

Theorem 4.2 by equivalent one, thus getting an equivalent ﬁniteness criterion:

Theorem 4.5 (Automata ﬁniteness criterion, equivalent). Given a 1-Lipschitz
function f : Zp → Zp represented by van der Put series (3.9), the function f is
the automaton function of a ﬁnite automaton if and only if the following conditions
hold simultaneously:

(i) all coeﬃcients bm, m = 0, 1, 2, . . ., constitute a ﬁnite subset Bf ⊂ Q ∩ Zp,

and

(ii) under a suitable injection τ : Bf → Fpℓ, the formal power series

∞

τ (bm)X m

over Fpℓ is algebraic over Fpℓ(X).

m=0
X

Proof of Theorem 4.2. Given a 1-Lipschitz function f , for n ∈ N0, k ≥ ⌊logp n⌋ + 1
consider functions fn,k : Zp → Zp deﬁned as follows:
1
pk

f (n + pkz) − (f (n) mod pk)

; z ∈ Zp.

fn,k(z) =

The function f is an automaton function of a ﬁnite automaton if and only if in the
collection F of functions fn,k (n ∈ N0, k ∈ N, k ≥ ⌊logp n⌋+1) contains only ﬁnitely

(cid:0)

(cid:1)

AUTOMATA FINITENESS CRITERION

9

many pairwise distinct functions: Note that fn,k is the automaton function that
corresponds to the automaton A(s(nk)) = hFp, S, Fp, S, O, s(nk)i, where s(nk) ∈ S
is the state the automaton A = Af = hFp, S, Fp, S, O, s0i reaches after it has been
feeded with the input word nk (of length pk) that corresponds to a base-p expansion
of n (so the word nk may contain some leading zeros that correspond to higher order
digits of the expansion).

Note that by Theorem 3.1, bn+pks = 1

pk (f (n + pks) −
(f (n) mod pk)) − 1
pk (f (n) − (f (n) mod pk)) = fn,k(s) − fn,k(0) if n ≤ pk − 1 and
s ∈ {1, 2, . . . , p − 1}, cf. (3.7); so the ﬁniteness of F implies that in the sequence
(bm)∞
m=0 there are only ﬁnitely many pairwise distinct terms. We proceed with this
in mind.

pk (f (n + pks) − f (n)) = 1

Take n ∈ N0 and k ≥ ⌊logp n⌋ + 1. By (3.9), the value f (n + pkz) can be

represented as f (n + pkz) = An,k(z) + Bn,k(z), where

(4.10)

(4.11)

An,k(z) =

pk−1

m=0
X
∞

bmp⌊logp m⌋χ(m, n + pkz);

Bn,k(z) =

bmp⌊logp m⌋χ(m, n + pkz).

Xm=pk

By (3.8), once m ≤ pk − 1, the equality χ(m, n+ pkz) = 0 holds if and only if m 6≡ n
(mod p⌊logp m⌋+1); and once m ≥ pk, the equality χ(m, n + pkz) = 0 holds if and
only if m 6≡ n (mod p⌊logp m⌋+1) (note that ⌊logp m⌋ + 1 ≥ k + 1 under conditions
of the latter case); thus

(4.12)

An,k(z) =

(4.13)

pk−1

m=0
X

∞

bmp⌊logp m⌋χ(m, n);

∞

Bn,k(z) =

bn+pktpk+⌊logp t⌋χ(n + pkt, n + pkz) =

bn+pktpk+⌊logp t⌋χ(t, z).

t=1
X

t=1
X

From here in particular it follows that An,k(z) does not depend on z and that
Bn,k(z) ≡ 0 (mod pk) for all z ∈ Zp; consequently,

(4.14)

fn,k(z) =

1
pk

An,k(0) + Bn,k(z) − (An,k(0) mod pk)

= Cn,k + Dn,k(z),

where

(4.15)

(4.16)

(cid:0)

Cn,k =

1
pk
∞

Dn,k(z) =

(cid:1)

An,k(0) − (An,k(0) mod pk)

;

(cid:0)
bn+pktp⌊logp t⌋χ(t, z).

(cid:1)

t=1
X

Note that from (4.16) it follows that Dn,k(0) = 0 (cf. (3.8)), so from (4.14) we
deduce that fn,k(0) = Cn,k.

Thus, we have obtained the following criterion of the ﬁniteness of the number
of distinct functions in the collection F: There are only ﬁnite number of pairwise

10

VLADIMIR ANASHIN

distinct functions fn,k ∈ F, n ∈ N0, k ≥ ⌊logp n⌋ + 1, if and only if the following
two conditions hold simultaneously:

1. There are only ﬁnitely many pairwise distinct constants Cn,k ∈ Zp, n ∈ N0,

k ≥ ⌊logp n⌋ + 1.

2. There are only ﬁnitely many pairwise distinct functions Dn,k : Zp → Zp,

n ∈ N0, k ≥ ⌊logp n⌋ + 1.

However, since representation (4.16) is a (unique) van der Put expansion of the
function Dn,k, condition 2 is equivalent to the condition that in the sequence (bn)∞
n=0
there are only ﬁnitely many pairwise distinct subsequences (bn+pkt)∞
t=1, where k ≥
⌊logp n⌋+ 1, n ∈ N0. In turn, the latter condition is equivalent to the condition that
there are only ﬁnitely many pairwise distinct subsequences (bn+pkt)∞
t=0, n ∈ N0,
k ∈ N. Note that if the condition holds, there are only ﬁnitely many pairwise
distinct terms bm in the sequence (bm)∞
m=0.

Consider condition 1. Note that for k ≥ ⌊logp n⌋ + 1 we have that

(4.17)

pk−1

m=0
X

bmp⌊logp m⌋χ(m, n) =

bmp⌊logp m⌋χ(m, n)

p⌊logp n⌋+1−1

m=0
X

since χ(m, n) = 0 once ⌊logp m⌋ > ⌊logp n⌋, cf.
(3.8). Thus, An,k(z) does not
depend on k (and on z as we have already shown); so denoting the right hand side
in (4.17) via A(n), we have that Cn,k = p−k(A(n) − ((A(n)) mod pk)), cf. (4.15)
and (4.12).

From here by (3.8) we get that Cn,k = p−k(bn − (bn mod pk)) once n is such that
⌊logp n⌋ = 0. Consequently, given n ∈ {0, 1, . . . , p − 1}, the ﬁniteness of the number
of pairwise distinct Cn,k, where k ≥ ⌊logp 0⌋ + 1 = 1, is equivalent to the condition
that the sequence (δi(bn))∞
i=0 is eventually periodic, that is, to the condition that
bn ∈ Q ∩ Zp. Using this as a base for induction on ⌊logp n⌋, assuming that all bn ∈
Q∩Zp for n such that ⌊logp n⌋ < N , we see that, given n such that ⌊logp n⌋ = N , the
ﬁniteness of the number of pairwise distinct Cn,k = p−k(A(n) − ((A(n)) mod pk))
for k ≥ ⌊logp n⌋ + 1 = N + 1 is equivalent to the condition that A(n) ∈ Q ∩ Zp.
However, in view of (3.8) from the deﬁnition of A(n) it follows that

A(n) = bnp⌊logp n⌋ +

bmp⌊logp m⌋χ(m, n).

p⌊logp n⌋−1

m=0
X
The left side sum is in Q ∩ Zp by induction hypothesis; so bnp⌊logp n⌋ ∈ Q ∩ Zp and
whence bn ∈ Q ∩ Zp since bn ∈ Zp.

We ﬁnally have prowed that conditions 1–2 hold simultaneously if and only if

the following conditions hold simultaneously:

1′. All coeﬃcients bm, m = 0, 1, 2, . . ., constitute a non-empty ﬁnite subset

(denoted as Bf ) in Q ∩ Zp.

2′. There are only ﬁnitely many pairwise distinct subsequences (bn+pkt)∞

t=0,
n ∈ N0, k ∈ N, k ≥ ⌊logp n⌋ + 1; that is, the p-kernel of the sequence
(bm)∞

m=0 is ﬁnite.

This ends the proof.

(cid:3)

AUTOMATA FINITENESS CRITERION

11

5. Discussion

In the paper, we found ﬁniteness conditions for an automaton in terms of van der
Put series of the automaton function. Any automaton function of a transducer with
p-letter input/output alphabets can be considered as a continuous (with respect to
the p-adic distance) map from p-adic integers to p-adic integers. The van der Put
series is a standard representation for continuous p-adic maps. The paper discloses
relations between the p-adic theory and the theory of automata sequences.

References

[1] J.-P. Allouche and J. Shallit. Automatic Sequences. Theory, Applications, Generalizations.

Cambridge Univ. Press, 2003.

[2] V. Anashin and A. Khrennikov. Applied Algebraic Dynamics, volume 49 of de Gruyter Ex-

positions in Mathematics. Walter de Gruyter GmbH & Co., Berlin—N.Y., 2009.

[3] V. S. Anashin, A. Yu. Khrennikov, and E. I. Yurova. Characterization of ergodicity of p-adic
dynamical systems by using van der Put basis. Doklady Mathematics, 83(3):306–308, 2011.

[4] W. Brauer. Automatentheorie. B. G. Teubner, Stuttgart, 1984.
[5] R. I. Grigorchuk. Some topics in the dynamics of group actions on rooted trees. Proc. Steklov

Institute of Mathematics, 273:64–175, 2011.

[6] R. I. Grigorchuk, V. V. Nekrashevich, and V. I. Sushchanskii. Automata, dynamical systems,

and groups. Proc. Steklov Institute Math., 231:128–203, 2000.

[7] K. Hensel. ¨Uber eine neue Begr¨undung der Theorie der algebraischen Zahlen. Jahresbericht

der Deutschen Mathematiker-Vereinigung, 6(3):83–88, 1897.

[8] A. G. Lunts. The p-adic apparatus in the theory of ﬁnite automata. Problemy Kibernetiki,

14:17–30, 1965. In Russian.

[9] K. Mahler. p-adic numbers and their functions. Cambridge Univ. Press, 1981. (2nd edition).
[10] J.-E. Pin. Proﬁnite methods in automata theory. In Symposium on Theoretical Aspects of

Computer Science — STACS 2009, pages 31–50, Freiburg, 2009.

[11] W. H. Schikhof. Ultrametric calculus. Cambridge University Press, 1984.
[12] V. S. Vladimirov and I. V. Volovich. Superanalysis 1. Diﬀerential calculus. Teoret. Mat. Fiz.,

59:3–27, 1984.

[13] V. S. Vladimirov and I. V. Volovich. Superanalysis 2. Integral calculus. Teoret. Mat. Fiz.,

60:169–198, 1984.

[14] V. S. Vladimirov, I. V. Volovich, and E. I. Zelenov. p-adic Analysis and Mathematical Physics.

Scientiﬁc, Singapore, 1994.

[15] I. V. Volovich. p-adic string. Class. Quant. Grav., 4:83–87, 1987.
[16] J. Vuillemin. On circuits and numbers. IEEE Trans. on Computers, 43(8):868–879, 1994.
[17] J. Vuillemin. Finite digital synchronous circuits are characterized by 2-algebraic truth tables.
In Advances in computing science - ASIAN 2000, volume 1961 of Lecture Notes in Computer
Science, pages 1–7, 2000.

[18] J. Vuillemin. Digital algebra and circuits. In Veriﬁcation:Theory and Practice, volume 2772

of Lecture Notes in Computer Science, pages 733–746, 2003.

Institute for Information Security, Moscow State University, Leninskie Gory, 1,

119991 Moscow, Russia

E-mail address: anashin@iisi.msu.ru; vladimir.anashin@u-picardie.fr

