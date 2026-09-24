| Decision |     |     | Algorithms |     |     | for |
| -------- | --- | --- | ---------- | --- | --- | --- |
Ostrowski-Automatic Sequences
by
|     | Aseem     |             | Raj            | Baranwal    |             |     |
| --- | --------- | ----------- | -------------- | ----------- | ----------- | --- |
|     |           |             | A              | thesis      |             |     |
|     | presented | to          | the University |             | of Waterloo |     |
|     |           | in          | fulfillment    | of          | the         |     |
|     | thesis    | requirement |                | for         | the degree  | of  |
|     |           | Master      | of             | Mathematics |             |     |
in
|     |           | Computer |          | Science  |      |      |
| --- | --------- | -------- | -------- | -------- | ---- | ---- |
|     | Waterloo, |          | Ontario, | Canada,  |      | 2020 |
|     | (cid:13)c | Aseem    | Raj      | Baranwal | 2020 |      |

Author’s Declaration
I hereby declare that I am the sole author of this thesis. This is a true copy of the thesis,
including any required final revisions, as accepted by my examiners.
I understand that my thesis may be made electronically available to the public.
ii

Abstract
In this thesis, we extend the notion of k-automatic sequences to Ostrowski-automatic
sequences. We develop a procedure for computationally deciding certain combinatorial
and enumeration questions about such sequences that can be expressed as predicates in
first-order logic.
InChapter1, webeginwithtopicsandideasthatarepreliminarytothiswork,including
a small introduction to non-standard positional numeration systems and the relationship
between words and automata. We also provide a brief history of previous work in this area
thatconcernsdecidabilityandautomatictheorem-proving. InChapter2, wedefinethethe-
oretical foundations for recognizing addition in a generalized Ostrowski numeration system
and formalize the general theory that develops our decision procedure. Next, in Chapter 3,
we show how to implement these ideas in practice, and provide the implementation as an
integration to the automatic theorem-proving software package – Walnut.
Further, we provide some applications of our work in Chapter 4. These applications
span several topics in combinatorics on words, including repetitions, pattern-avoidance,
critical exponents of special classes of words, properties of Lucas words, and so forth.
In Chapter 5, we close with open problems on decidability and higher-order numeration
systems, and discuss future directions for research.
iii

Acknowledgements
I thank my supervisor Professor Jeffrey Shallit for his assistance, encouragement and su-
pervision of the research presented in this thesis. For the many insightful discussions that
helped shape this thesis, I thank Luke Schaeffer, Hamoon Mousavi, Narad Rampersad
and Lucas Mol. I also thank my parents for their everlasting support and encouragement.
Finally, I thank Professors Jason Bell and Eric Blais for serving as readers for this thesis.
iv

Dedication
This is dedicated to Joe Petrik, who consistently puts appropriate comic strips from several
amazing sources in every email he sends out. Thanks, Joe for keeping us happy! Your
| emails always | bring a smile | to me. I wish | the best | for you. |
| ------------- | ------------- | ------------- | -------- | -------- |
v

| Table           | of Contents |      |
| --------------- | ----------- | ---- |
| List of Figures |             | viii |
| List of Tables  |             | ix   |
| 1 Introduction  |             | 1    |
1.1 Preliminaries . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2
1.1.1 Numeration Systems . . . . . . . . . . . . . . . . . . . . . . . . . . 2
1.1.2 Continued Fraction Expansion . . . . . . . . . . . . . . . . . . . . . 3
1.1.3 Automatic Sequences . . . . . . . . . . . . . . . . . . . . . . . . . . 4
1.1.4 Decision Procedures . . . . . . . . . . . . . . . . . . . . . . . . . . 6
1.2 Previous Work . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
1.2.1 Procedures for k-Automatic Sequences . . . . . . . . . . . . . . . . 6
1.2.2 Procedures for Fibonacci-Automatic Sequences . . . . . . . . . . . . 7
1.2.3 Applications to Combinatorics on Words . . . . . . . . . . . . . . . 8
| 2 Theoretical | Framework | 9   |
| ------------- | --------- | --- |
2.1 Ostrowski Numeration System . . . . . . . . . . . . . . . . . . . . . . . . . 9
2.2 Decidability . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10
2.3 Constructing the Framework . . . . . . . . . . . . . . . . . . . . . . . . . . 10
2.3.1 Recognizing the Canonical Representation . . . . . . . . . . . . . . 11
2.3.2 Recognizing the Addition Relation . . . . . . . . . . . . . . . . . . 12
2.3.3 States and Transitions of the Adder . . . . . . . . . . . . . . . . . . 12
2.3.4 Eliminating Redundant States . . . . . . . . . . . . . . . . . . . . . 15
vi

3 Implementation Details 17
3.1 Working with Walnut . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17
3.2 Generation Algorithm . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18
3.3 Mechanical Verification of the Adder . . . . . . . . . . . . . . . . . . . . . 20
3.4 Examples . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21
4 Applications 22
4.1 Repetition Threshold for Balanced Words . . . . . . . . . . . . . . . . . . 22
4.1.1 Definitions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22
4.1.2 Constructing Balanced Words from Sturmian Words . . . . . . . . 24
4.1.3 Determining the Critical Exponents of x . . . . . . . . . . . . . . . 25
k
4.2 Critical Exponent of Rich Words . . . . . . . . . . . . . . . . . . . . . . . 27
4.2.1 Building the Candidate Rich Word r . . . . . . . . . . . . . . . . . 28
4.2.2 Proof of Palindromic Richness . . . . . . . . . . . . . . . . . . . . . 31
4.2.3 Determining the Critical Exponent . . . . . . . . . . . . . . . . . . 33
4.3 Infinite Binary Words Avoiding Antisquares . . . . . . . . . . . . . . . . . 35
4.3.1 Construction of the Candidate Word . . . . . . . . . . . . . . . . . 36
4.3.2 Absence of Antisquares and the Critical Exponent . . . . . . . . . . 40
4.4 Properties of Lucas Words . . . . . . . . . . . . . . . . . . . . . . . . . . . 42
5 Open Problems 45
5.1 Stronger Decidability Results . . . . . . . . . . . . . . . . . . . . . . . . . 45
5.1.1 The Language of Quotients . . . . . . . . . . . . . . . . . . . . . . 45
5.1.2 Computing the Largest Special Point . . . . . . . . . . . . . . . . . 46
5.2 General Implementation for an Irrational Number . . . . . . . . . . . . . . 48
5.3 Higher-Order Numeration Systems . . . . . . . . . . . . . . . . . . . . . . 49
5.4 Repetition Threshold for Infinite Words . . . . . . . . . . . . . . . . . . . . 50
References 52
vii

List of Figures
1.1 DFAO computing the Thue-Morse sequence t. . . . . . . . . . . . . . . . . 6
1.2 DFAO computing the infinite Fibonacci word f. . . . . . . . . . . . . . . . 7
2.1 Automaton recognizing a canonical Ostrowski representation. . . . . . . . . 11
2.2 Automaton recognizing an Ostrowski addition relation. . . . . . . . . . . . 13
2.3 Minimized Ostrowski adder. . . . . . . . . . . . . . . . . . . . . . . . . . . 16
4.1 DFAO for the infinite rich word r. . . . . . . . . . . . . . . . . . . . . . . . 29
4.2 Significance of i,j,m,n in the predicate RichFactor. . . . . . . . . . . . . 33
4.3 Pairs (n,p) satisfying the predicate HighestPowersR. . . . . . . . . . . . . 34
4.4 DFAO computing the infinite word w avoiding antisquares. . . . . . . . . . 37
4.5 Periods associated with cubes and higher powers in w. . . . . . . . . . . . 40
4.6 Pairs (n,p) accepted by the predicate HighestPowersW. . . . . . . . . . . . 41
4.7 DFAO computing the infinite Lucas word. . . . . . . . . . . . . . . . . . . 43
viii

List of Tables
3.1 Global variables for the adder generation algorithm. . . . . . . . . . . . . . 18
3.2 Walnut commands to generate and verify an Ostrowski adder. . . . . . . . 21
4.1 Parameters α, y, and y(cid:48) for construction of balanced words x . . . . . . . . 24
k
4.2 Computational statistics for predicates involving x . . . . . . . . . . . . . . 27
k
ix

Chapter 1
Introduction
The goal of this thesis is to develop and explain a procedure for mechanically deciding
certain combinatorial and enumerative properties of sequences that are automatic in some
numeration system, that is, there exists a finite-state machine that, on input n expressed in
that numeration system, computes the nth symbol in the sequence. Our procedure works
for properties that can be expressed as predicates in first-order logic, and, in principle, is
applicable to any Ostrowski numeration system, which are a generalization of the standard
base-k number systems (defined in Section 2.1). We provide the fundamental decidability
result in Theorem 1.3. This is not a new result, but we apply it to a broader class of
automatic sequences, the Ostrowski-automatic sequences.
The primary contributions of this thesis are Theorems 2.1 and 2.2, where we provide
the main result about recognizing Ostrowski addition. This interesting result has led to
the application of these decision procedures to several problems in combinatorics on words.
For example, it enables us to decide certain combinatorial questions about a broad class
of sequences that was not possible computationally before this development. The second
contribution of this thesis is Section 3.2, where we provide an algorithm to implement the
decision procedure for the case of quadratic irrational numbers, as part of the software
package Walnut.
The third contribution is Chapter 4, where we discuss four different applications of the
developed procedures. First, we resolve a conjecture by Rampersad et al. [46] about the
repetitionthresholdforbalancedwords, foralphabetsofsize≤ 8. Second, wemakethefirst
progresson theproblem ofdetermining therepetitionthreshold forinfinite palindrome-rich
words. Third,weshowtheexistenceofaninfinitebinarywordthatavoidslargeantisquares.
Fourth, we determine certain properties of Lucas words, which is not a new result, but we
show that our procedure can retrieve several such results in a few milliseconds, purely with
1

machine computation.
The implementation, along with the command files required for all proofs and examples
in Chapters 3 and 4 are available on GitHub. Some of the text in Chapters 2 and 5 and
Sections 4.1 and 4.2 is taken verbatim from previous papers that have contributions by
the author [4, 5], and a paper that will be submitted to the journal Theoretical Computer
Science.
1.1 Preliminaries
We begin with some preliminary definitions and ideas essential to the work in this thesis.
| 1.1.1 Numeration |     | Systems |     |     |     |     |
| ---------------- | --- | ------- | --- | --- | --- | --- |
A numeration system (or a numeral system) is a method for expressing elements of N using
| a consistent | set of symbols. |     |     |     |     |     |
| ------------ | --------------- | --- | --- | --- | --- | --- |
Definition 1.1. A numeration system is a triple N = (Σ,L,f ) consisting of
N
| • a finite   | alphabet, | Σ;      |      |     |     |     |
| ------------ | --------- | ------- | ---- | --- | --- | --- |
| • a language | L ⊆       | Σ∗; and |      |     |     |     |
| • an onto    | function  | f : Σ∗  | → N. |     |     |     |
N
The elements of L are called representations, and we say w ∈ L is a representation for an
integer N ≥ 0 if f (w) = N. For convenience, we write f (w) as (cid:104)w(cid:105) , or sometimes as
|     | N   |     |     |     | N   | N   |
| --- | --- | --- | --- | --- | --- | --- |
[w] .
N
N
Remark. Every integer n ∈ has at least one representation ∈ L, and can have more than
one representation.
Below we list some of the most popular numeration systems in computer science and
mathematics.
• Base-b representation for b ≥ 2 is the most well known. It is defined by the triple
,Σ∗,f
| (Σ  | ) where |     |     |                |     |     |
| --- | ------- | --- | --- | -------------- | --- | --- |
| b   | b b     |     |     |                |     |     |
|     |         |     | Σ = | {0,1,...,b−1}, | and |     |
b
(cid:88)
|     |     |     | (cid:104)a a | ···a (cid:105) = | a bi. |     |
| --- | --- | --- | ------------ | ---------------- | ----- | --- |
|     |     |     | n−1          | n−2 0 b          | i     |     |
0≤i<n
2

For example, in base-3, (cid:104)1002(cid:105) = 29. This is the most significant digit (MSD) first
3
notation.
• Bijective base-b representation for b ≥ 1 is the triple ({1,...,b},{1,...,b}∗,f ) where
b
(cid:88)
(cid:104)a a ···a (cid:105) = a bi.
n−1 n−2 0 b i
0≤i<n
It is known that f : {1,...,b}∗ → N is a bijection [27].
b
• Fibonacci (Zeckendorf) representation is based on Fibonacci numbers [59]. It is
defined by the triple ({0,1},L ,f ), where L ⊂ {0,1}∗ is the set of words that do
F F F
not contain two consecutive 1’s, and
(cid:88)
(cid:104)a a ···a (cid:105) = a F ,
n−1 n−2 0 F i i+2
0≤i<n
where (F ) is the Fibonacci sequence.
i i≥0
The Zeckendorf representation is a special case of a more general class of numeration
systems, called the Ostrowski numeration systems, which we introduce in Section 2.1.
1.1.2 Continued Fraction Expansion
Definition 1.2. We say that a sequence of integers [d ;d ,d ,...] with d ≥ 1 for i ≥ 1 is
0 1 2 i
the simple continued fraction (or just continued fraction) expansion of a real number α if
1
α = d + .
0
1
d +
1
d +···
2
Here are some examples of the continued fraction expansion of real numbers. As usual,
an overline or vinculum denotes a repeating block.
• The golden ratio ϕ = [1;1].
√
• 2 = [1;2].
• The base of the natural logarithm, e has a noticeable pattern in its continued fraction
expansion: e = [2;1,2,1,1,4,1,1,6,...] (A003417).
3

• The continued fraction of π has no known simple pattern: π = [3;7,15,1,292,...]
(A001203).
It is known that a real number α is rational if and only if its continued fraction is
finite. Furthermore, α is an irrational root of a quadratic equation, or simply a quadratic
irrational, if its continued fraction is ultimately periodic. For example,
√
63− 10
|     |     |     | =   | 0.55923··· | = [0;1,1,3,1,2,1]. |     |     |     |     |
| --- | --- | --- | --- | ---------- | ------------------ | --- | --- | --- | --- |
107
Here we call the sequence 0,1,1,3 the preperiod, and 1,2,1 the period.
For a real number α = [d ;d ,d ,...], we say that p /q = [d ;d ,d ,...,d ] is a con-
|         |                |           | 0 1       | 2             |     | i          | i 0 1 2  | i   |       |
| ------- | -------------- | --------- | --------- | ------------- | --- | ---------- | -------- | --- | ----- |
| vergent | of α where the | p and     | q satisfy | the following |     | relations: |          |     |       |
|         |                | i         | i         |               |     |            |          |     |       |
|         | p = d          | , p       | = d d +1, |               | p   | = d p      | +p , and |     | (1.1) |
|         | 0              | 0 1       | 1 0       |               |     | i i        | i−1 i−2  |     |       |
|         | q =            | 1, q      | = d ,     |               | q   | = d q      | +q .     |     | (1.2) |
|         | 0              | 1         | 1         |               |     | i i        | i−1 i−2  |     |       |
| 1.1.3   | Automatic      | Sequences |           |               |     |            |          |     |       |
In this section, we formalize the definition of an automatic sequence and state some char-
| acterizations. | First, | we require | some | preliminary | definitions. |     |     |     |     |
| -------------- | ------ | ---------- | ---- | ----------- | ------------ | --- | --- | --- | --- |
Definition 1.3. A deterministic finite automaton with output or DFAO is defined by a
| 6-tuple | (Q,Σ,δ,q ,∆,τ), | where |     |     |     |     |     |     |     |
| ------- | --------------- | ----- | --- | --- | --- | --- | --- | --- | --- |
0
| • Q | is a nonempty      | set       | of states, |           |     |     |     |     |     |
| --- | ------------------ | --------- | ---------- | --------- | --- | --- | --- | --- | --- |
| • Σ | is the input       | alphabet, |            |           |     |     |     |     |     |
| • δ | : Q×Σ → Q          | is the    | transition | function, |     |     |     |     |     |
| • q | ∈ Q is the initial | state,    |            |           |     |     |     |     |     |
0
| • ∆ | is the output  | alphabet, | and      |     |     |     |     |     |     |
| --- | -------------- | --------- | -------- | --- | --- | --- | --- | --- | --- |
| • τ | : Q → ∆ is the | output    | mapping. |     |     |     |     |     |     |
Σ∗
The domain of δ is extended to Q × in the usual way, that is, for a word w = xa
where w,x ∈ Σ∗ and a ∈ Σ we define δ(q ,w) = δ(δ(q ,x),a). On input w, the DFAO
|     |     |     |     | 0   |     | 0   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
outputs τ(δ(q ,w)). When drawing a DFAO, we label the states q/b to denote that the
0
state q has output τ(q) = b associated with it. The function f : Σ∗ → ∆ is called a
finite-state function if it is computed by some DFAO M = (Q,Σ,∆,δ,q ,τ).
0
4

Theorem 1.1. ([1], Theorem 4.3.1) Let M = (Q,Σ,δ,q ,∆,τ) be a DFAO. Then the set
0
I (M) = {w ∈ Σ∗ : τ(δ(q ,w)) = d}
d 0
is a regular language for all d ∈ ∆.
Definition 1.4. A k-automatic sequence is an infinite sequence a = (a ) over a finite
n n≥0
alphabet such that there exists a DFAO that reaches some state q with output a after
n
completely processing the input n expressed in base k [1].
Automatic sequences appear in the literature as early as 1960 by Bu¨chi [14], and in
1969 by Cobham where he referred to them as uniform tag sequences [17, 18]. Eilenberg
also discussed these sequences in [26], where they are called k-recognizable. Since then,
there have been several characterizations of these sequences, and researchers have worked
onmanyproblemsassociatedwiththem[1]. InareviewofBu¨chi’spaper[35], McNaughton
pointed out that Theorem 4 in [14] is incorrect. Specifically, Bu¨chi falsely stated that the
system containing =,+, and the constant monadic predicate “is a power of 2” forms a first-
order arithmetic that is intertranslatable with weak second-order arithmetic. A version of
this claim is true, but relies instead on the function V (n): the highest power of k dividing
k
n, instead of v (n): the exponent of the highest power of k dividing n.
k
When talking about the automatic sequence corresponding to the DFAO M, the set
I (M) is sometimes also called a fiber. Thus, Theorem 1.1 shows that DFAOs, DFAs
d
and regular languages are closely related, and gives another characterization of automatic
sequences. We also note a crucial property of Definition 1.4: the property of being k-
automatic does not depend on whether the input is read MSD first or LSD first, due to
the following theorem.
Theorem 1.2. ([1, Theorem 4.3.3]) Let f : Σ∗ → ∆ be a finite state function. Then so is
the function fR defined by fR(w) = f(wR).
Cobham also described another characterization of k-automatic sequences, as images
of fixed points of k-uniform homomorphisms, i.e., morphisms h that map every symbol to
a word of k letters. In [16], Christol showed that for a sequence (a ) over the alphabet
n n≥0
Σ, it is k-automatic if and only if the formal power series (cid:80) g(a )Xn is algebraic over
n≥0 n
GF(k)[X] for an injective function g : Σ → GF(k). Following this result, Christol et al.
gave another characterization of these sequences for k = pn, a prime power.
Example 1.1. The Thue-Morse sequence t = t t t ··· = 01101001···, named after Axel
0 1 2
Thue [55], is given by the DFAO in Figure 1.1, where t is the output associated with the
n
state reached on completely reading n in base 2.
5

|       | Figure   | 1.1: DFAO computing | the Thue-Morse | sequence t. |     |
| ----- | -------- | ------------------- | -------------- | ----------- | --- |
| 1.1.4 | Decision | Procedures          |                |             |     |
Th(N,+),
The logical theory called Presburger arithmetic, is decidable [44]. Bu¨chi [14]
showed that the resulting theory from adding the function V (n) = ke, for some fixed
k
integer k ≥ 2, where e = max{i : ki|n} is also decidable. For more details on this topic,
see [12, 11, 53]. Therefore, we have the following theorem (see [53]).
Theorem 1.3. There exists an algorithm that, given a proposition P phrased using only the
universal and existential quantifiers, addition, subtraction, logical operations, comparisons,
and indexing into one or more automatic sequences, will decide the truth of P.
| 1.2 | Previous | Work |     |     |     |
| --- | -------- | ---- | --- | --- | --- |
In this section, we provide a survey of previous work related to decidability and decision
| procedures | for automatic | sequences.      |           |     |     |
| ---------- | ------------- | --------------- | --------- | --- | --- |
| 1.2.1      | Procedures    | for k-Automatic | Sequences |     |     |
It is known that several questions about an automatic sequence can be answered by per-
forming transformations on the corresponding DFAO. In his master’s thesis [50], Schaeffer
used a logical theory based on the first-order theory of N, by representing a sequence
w ∈ Σω as a finite set of unary predicates {P } , such that P (i) is true if w = a. These
|     |     |     | a a∈Σ | a   | i   |
| --- | --- | --- | ----- | --- | --- |
predicates enable indexing into the sequence w, and the logical theory is Th(N,{P } ).
a a∈Σ
Thus, if w is automatic in a numeration system then this theory is decidable.
Schaeffer also gave several applications of this result. These applications include com-
puting the supremum of a set of rational numbers described by an automaton, and thus,
deciding the critical exponent and related properties of k-automatic words (see [51]). We
discuss such properties in more detail for a different class of sequences in Chapter 4.
6

1.2.2 Procedures for Fibonacci-Automatic Sequences
The notion of k-automatic sequence extends naturally to other numeration systems. We
say an infinite sequence a = (a ) is N-automatic if it is computable by a DFAO that
n n≥0
reads (n) : the representation of integer n in the numeration system N, and produces
N
output a associated with the last state reached.
n
Example 1.2. The infinite Fibonacci word is given by f = hω(0) = 01001010···, where
the morphism h is defined as follows:
h: 0 (cid:55)→ 01
1 (cid:55)→ 0.
Here, hω(0) refers to the fixed point of the morphism h at 0, and is given by lim hn(0).
n→∞
The word f is Fibonacci-automatic, meaning that there exists a DFAO that reads in an
integer n in the Fibonacci representation and produces f[n] as the output associated with
the last state reached.
Figure 1.2: DFAO computing the infinite Fibonacci word f.
Note that the automaton only reads canonical (Zeckendorf) representations that do not
havetwoconsecutive1’s. In[37], theauthorsimplementaprocedurefordecidingproperties
of Fibonacci-automatic words. They also use the procedure to recover and improve several
results about the Fibonacci word from the literature, such as the existence of repetitions
and patterns, that is, squares, cubes, palindromes, and so on.
We can naturally extend Theorem 1.3 for k-automatic sequences to a broader class,
consisting of sequences that are automatic in a generalized numeration system, such that
addition in that numeration system can be performed by an automaton. It is known that
this is possible for the Fibonacci representation, and the authors in [37] provide an adder
automaton for the same. In Chapter 2, we provide an adder framework for the class of
Ostrowskinumerationsystems, whichis, inaway, ageneralizationoftheFibonaccisystem.
Then, in Chapter 3, we implement the adder for the quadratic case.
7

1.2.3 Applications to Combinatorics on Words
The decision procedures developed for both k-automatic and Fibonacci-automatic se-
quences have unlocked answers to several combinatorial questions on these sequences. In
[23], Du et al. show that there exists an aperiodic infinite binary word avoiding the pattern
xxxR, where xR denotes the reversal of the word x. This is the first result on pattern
avoidance involving a nonuniform morphism to be proved purely by machine computation.
In another paper by the same authors [24], they examine enumeration questions such as
the number of distinct squares that occur in an infinite word, and abelian properties of
Fibonacci-automatic sequences.
With the right set of procedures, a wide variety of combinatorial questions can be an-
swered. For example, using only machine computation, we can comment on the existence
of certain kinds of repetitions and patterns in a given automatic sequence, such as palin-
dromes, reversals, squares, overlaps, and so forth. In [52], Schaeffer and Shallit proved
some results about closed, palindromic, rich, privileged, trapezoidal, and balanced words
in automatic sequences. In [38], Mousavi and Shallit studied properties of the tribonacci
word. Currie et al. have recently solved three open problems concerning squarefree arith-
metic progressions in infinite words [19]. In [54], the authors proved various results about
the largest exponent of a repetition in a circularly considered factor of the Thue-Morse
word. They also generalized some previous results in this area. In [39], Ng et al. presented
some pattern-avoidance results concerning squares and antisquares. They also proved the
existence of an infinite binary word simultaneously avoiding all occurrences of xh(x) for
every nonerasing morphism h and all sufficiently large words x. Bonardo, Frid and Shallit
[9] showed several recurrence relations and an explicit formula for the number of factoriza-
tions of the length-n prefix of the Fibonacci word into a decreasing sequence of standard
Fibonacci words. Another interesting application involves the class of balanced words,
which are discussed further in Section 4.1. In [46], Rampersad et al. studied the critical
exponent of infinite balanced words. They also explored a computational approach to the
problem using the procedure developed by Du et al. in [37].
Similar procedures have been applied to problems in number theory as well. In [6], Bell
et al. proved some new theorems in additive number theory. Specifically, they showed that
every natural number greater than 25 is the sum of at most three natural numbers whose
base-2 representation has an equal number of 0’s and 1’s.
8

| Chapter     |     | 2   |           |     |     |     |     |
| ----------- | --- | --- | --------- | --- | --- | --- | --- |
| Theoretical |     |     | Framework |     |     |     |     |
In this chapter, we provide the formal definition of the fundamental framework that devel-
ops the decision procedure using automata theory. An implementation of the developed
procedure can then computationally decide certain questions about sequences automatic
in the corresponding numeration system. We start with a description of the Ostrowski
| numeration | system.   |     |            |     |        |     |     |
| ---------- | --------- | --- | ---------- | --- | ------ | --- | --- |
| 2.1        | Ostrowski |     | Numeration |     | System |     |     |
Named after the mathematician Alexander Markowich Ostrowski [40], the Ostrowski nu-
meration system is a representation system for integers, based on the continued fraction
of an irrational number α. Recall from Section 1.1.2 that the continued fraction of an
| irrational | number | is infinite. |     |     |     |     |     |
| ---------- | ------ | ------------ | --- | --- | --- | --- | --- |
Definition 2.1. Let α = [d ;d ,d ,...], and let (p ) and (q ) be the sequences de-
|     |     |     | 0   | 1 2 |     | i i≥0 | i i≥0 |
| --- | --- | --- | --- | --- | --- | ----- | ----- |
noting respectively, the numerator and denominator of the convergents of α. Then, the
Ostrowski-α numeration system is defined as a representation system for non-negative in-
tegers, such that any N ≥ 0 can be uniquely represented in MSD-first notation as
(cid:88)
|     |     |     | N = | [a a    | ···a ] | =   | a q , |
| --- | --- | --- | --- | ------- | ------ | --- | ----- |
|     |     |     |     | n−1 n−2 | 0      | α   | i i   |
0≤i<n
where
| 1. 0 | ≤ a < d | ,   |     |     |     |     |     |
| ---- | ------- | --- | --- | --- | --- | --- | --- |
0 1
9

| 2. 0 ≤ | a ≤ d , for | i ≥ 1, and |     |     |     |
| ------ | ----------- | ---------- | --- | --- | --- |
i i+1
| 3. for | all i ≥ 1, if a | = d then | a = 0. |     |     |
| ------ | --------------- | -------- | ------ | --- | --- |
|        |                 | i i+1    | i−1    |     |     |
We call such a unique representation a canonical representation of N in the correspond-
ingOstrowskiα-numerationsystemandwriteitasN = [a a ···a ] . Weobservethat
k−1 k−2 0 α
d plays no role in the representation. Therefore, for all practical purposes we can assume
0
d = 0, and hence 0 < α < 1. Furthermore, we observe that if d = 1 then q = q = 1,
| 0   |     |     |     | 1   | 0 1 |
| --- | --- | --- | --- | --- | --- |
implying that for every non-negative integer N, the least significant digit in the represen-
tation, a , is always 0. Thus, we can further assume that d ≥ 2, so that 0 < α < 1/2.
|     | 0   |     | 1   |     |     |
| --- | --- | --- | --- | --- | --- |
1/φ2
Example 2.1. Consider α = = [0;2,1], where φ is the golden ratio. The corre-
sponding Ostrowski numeration system is the Zeckendorf representation that we saw in
Section 1.1.1 defined by the Fibonacci sequence (q ) = 1,2,3,5,8,.... For example, the
n n≥0
| representation | for N = | 23 is [1000010] | .   |     |     |
| -------------- | ------- | --------------- | --- | --- | --- |
α
|     |     |     | √   | √   |     |
| --- | --- | --- | --- | --- | --- |
Example 2.2. Consider β = 1/δ = 2 − 1 = [0;2], where δ = 2 + 1 is the silver
|     |     |     | S   | S   |     |
| --- | --- | --- | --- | --- | --- |
ratio. The corresponding Ostrowski numeration system is based on the Pell sequence
(q ) = 1,2,5,12,.... For example, the representation for N = 27 is [2011] .
| n n≥0 |              |     |     |     | β   |
| ----- | ------------ | --- | --- | --- | --- |
| 2.2   | Decidability |     |     |     |     |
In Section 1.2 we discussed previous work on procedures developed for deciding properties
of k-automatic and Fibonacci-automatic sequences. We extend these results to a general-
ized Ostrowski numeration system by showing that addition in any Ostrowski numeration
| system can | be performed | using an | automaton. |     |     |
| ---------- | ------------ | -------- | ---------- | --- | --- |
Hieronymi and Terry [31] recently showed that addition for an Ostrowski-α numeration
system is recognizable when α is a quadratic irrational number. In Chapter 3, we provide
an implementation for this case. Frougny and Solomyak [28] have shown that addition is
computable in any of the Pisot numeration systems, and hence, a theorem analogous to
| Theorem | 1.3 holds for | these systems | as well.  |     |     |
| ------- | ------------- | ------------- | --------- | --- | --- |
| 2.3     | Constructing  | the           | Framework |     |     |
For a generalized Ostrowski-α numeration system with α = [0;d ,d ,...], let L denote the
1 2
language of canonical representations. To define the framework, we require two automata:
first, an automaton that accepts all canonical representations of non-negative integers and
10

rejects representations that do not obey the canonical rules, and second, an automaton
| that recognizes   | the addition | relation      | in this numeration | system. |     |     |
| ----------------- | ------------ | ------------- | ------------------ | ------- | --- | --- |
| 2.3.1 Recognizing |              | the Canonical | Representation     |         |     |     |
Recall the canonical rules for an Ostrowski-α numeration system. In this section, we
provide an automaton that recognizes the language L of valid canonical representations.
This automaton reads two inputs in parallel, in MSD-first notation — a representation
x = x x ···x , and the sequence of the continued fraction d = d d ···d — and
| k−1 k−2 | 0   |     |     |     | k k−1 | 1   |
| ------- | --- | --- | --- | --- | ----- | --- |
accepts if and only if the representation is canonical. For details on how two inputs are
read in parallel, see [37, Section 2]. Informally, to read m inputs over an alphabet Σ, we
project the ith symbols of all the inputs into an m-tuple, thereby extending the alphabet
to Σ×···×Σ.
| (cid:124) (cid:123)(cid:122) | (cid:125) |     |     |     |     |     |
| ---------------------------- | --------- | --- | --- | --- | --- | --- |
m-times
The input symbol being read by the automaton is denoted by the pair (d ,x ), where
i i−1
x is a symbol in x and d is the corresponding symbol in d (Figure 2.1). For example,
| i−1 |     | i   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
consider the Fibonacci numeration system where α = [0;2,1], and a representation x =
10010. The tuples read in order are (1,1),(0,1),(0,1),(1,1),(0,2).
Figure 2.1: Automaton recognizing a canonical Ostrowski representation.
Theorem 2.1. For α = [0;d ,d ,...], the automaton in Figure 2.1 accepts an input (x,d)
1 2
if and only if x is a canonical representation in the Ostrowski-α numeration system.
Proof. LetΣbethealphabetforallrepresentations. Accordingtothecanonicalrules,every
symbol in x that equals the corresponding symbol in the sequence of continued fraction d
must be followed by a 0. This rule is enforced by the transitions (d ,d ) for s → s and
|     |     |     |     |     | i i | 0 1 |
| --- | --- | --- | --- | --- | --- | --- |
(d ,0) for s → s . Furthermore, the least significant symbol in x must be less than d ,
| i 1 | 0   |     |     |     |     | 1   |
| --- | --- | --- | --- | --- | --- | --- |
which is enforced by the transition (d ,d ) ending in the non-accepting state s .
|     |     |     | i i |     |     | 1   |
| --- | --- | --- | --- | --- | --- | --- |
11

| 2.3.2 | Recognizing |     | the | Addition |     | Relation |     |     |     |     |
| ----- | ----------- | --- | --- | -------- | --- | -------- | --- | --- | --- | --- |
In order to recognize the addition relation, we require an automaton that reads three
integers represented in their canonical representation x,y,z, along with the sequence of
continued fraction d in parallel, and accepts if [x] + [y] = [z] . To construct this au-
|     |     |     |     |     |     |     | α α | α   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
tomaton, we use an idea given by Luke Schaeffer to encode information about the required
difference in values within the states of the automaton. Recall that (q ) is the sequence
n n≥0
of denominators of the convergents of α, and is used as place values for the numeration
system. To work on parallel inputs, we pad the smaller inputs with leading 0’s so that
| |x| = |y| | = |z| = | k. We | let |     |     |        |       |     |     |     |
| --------- | ------- | ----- | --- | --- | --- | ------ | ----- | --- | --- | --- |
|           |         |       |     | x = | x   | x ···x | ,     |     |     |     |
|           |         |       |     |     | k−1 | k−2    | 0     |     |     |     |
|           |         |       |     | y = | y   | y ···y | , and |     |     |     |
|           |         |       |     |     | k−1 | k−2    | 0     |     |     |     |
|           |         |       |     | z = | z   | z ···z | .     |     |     |     |
|           |         |       |     |     | k−1 | k−2    | 0     |     |     |     |
We also define w = w w ···w where w = z −(x +y ) for all 0 ≤ i < k. Note that
|     |     |     | k−1 k−2 |     | 0   | i   | i i i |     |     |     |
| --- | --- | --- | ------- | --- | --- | --- | ----- | --- | --- | --- |
the integer value represented by any sequence u = u ···u is [u] = (cid:80) q u .
|     |     |     |     |     |     |     | k−1 0 | α   | i   | i   |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- |
0≤i<k
For ease of notation, we say that the automaton reads a pair of parallel inputs (d,w)
instead of the 4-tuple (d,x,y,z). This does not affect the result as we are only concerned
| with the | difference | z   | −(x +y      | ) instead |     | of their | actual values. |     |     |     |
| -------- | ---------- | --- | ----------- | --------- | --- | -------- | -------------- | --- | --- | --- |
|          |            |     | i i         | i         |     |          |                |     |     |     |
| 2.3.3    | States     | and | Transitions |           |     | of the   | Adder          |     |     |     |
We label the states with a pair of integers (r,s). We denote the adder automaton by the
tupleA = (Q,∆,(r ,s ),F,δ),whereQisthesetofstates(r,s)forallr,s ∈ {−1,0,1},F =
|     |     | 0   | 0   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
{(r,s) ∈ Q : s = 0}isthesetoffinalstates,(r ,s )istheinitialstate,andδ isthetransition
|     |     |     |     |     |     | 0   | 0   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
function extended to the domain Q×∆∗ as usual. We construct the automaton such that
if we start from the state (r,s) and read the input (d ,w )(d ,w )···(d ,w ), then
|          |              |     |       |        |      |     | i i−1 | i−1 i−2 | 1   | 0   |
| -------- | ------------ | --- | ----- | ------ | ---- | --- | ----- | ------- | --- | --- |
| we reach | an accepting |     | state | if and | only | if  |       |         |     |     |
(cid:88)
|     |     |     |     |     | q   | w = rq | +sq . |     |     | (2.1) |
| --- | --- | --- | --- | --- | --- | ------ | ----- | --- | --- | ----- |
|     |     |     |     |     | j   | j      | i−1 i |     |     |       |
0≤j<i
Intuitively, we model the states (r,s) such that the remaining sequence of input eval-
uates to the difference rq +sq . Before we proceed, there are two crucial observations.
|     |     |     | i−1 | i   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
In the canonical representation, every non-negative integer has a unique representation.
Therefore, a representation of the form u = 10k evaluates to [u] = q , analogous to
α k
a representation in base b of the form 10∗ being a power of b. Hence, we have that
| −2q +2 | ≤ [w | w   | ···w ] | ≤ q −1. |     |     |     |     |     |     |
| ------ | ---- | --- | ------ | ------- | --- | --- | --- | --- | --- | --- |
| i      | i−1  | i−2 | 0      | α i     |     |     |     |     |     |     |
12

Furthermore, we note that r = s = 0, since we want A to accept if and only if
|     |     | 0   | 0   |
| --- | --- | --- | --- |
(cid:80)
q w = 0. For the same reason, we must have δ((0,0),0) = (0,0), that is, in the
| 0≤i<k i i |     |     |     |
| --------- | --- | --- | --- |
initial state the transition on reading the pair (d ,0) keeps the DFA in the same state.
i
Note that although the input being read is a pair (d ,w ), yet to decide the transition
i+1 i
we are only concerned with how w is related to d . Therefore, for ease of notation, we
i i+1
| write δ((r,s),w | ) instead | of δ((r,s),(d | ,w )). |
| --------------- | --------- | ------------- | ------ |
|                 | i         |               | i+1 i  |
Figure 2.2: Automaton recognizing an Ostrowski addition relation.
Theorem 2.2. If the automaton in Figure 2.2 is to process an input of length i: w ···w ,
i−1 0
starting in an arbitrary state (r,s) for r,s ∈ {−1,0,1}, then the transitions from state (r,s)
that may lead to an accepting state are of the form w = r +sd −t for t ∈ {−1,0,1},
i−1 i
| and the destination | state | is (s,t). |     |
| ------------------- | ----- | --------- | --- |
Proof. After reading in the first symbol w , the sum of the remaining input is bounded
i−1
13

as follows:
(cid:88)
|     |     |     |     | −2q |     | +2 ≤ |     | q w | ≤ q | −1. |     |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     | i−1 |      |     | j   | j   | i−1 |     |     |
0≤j<i−1
The upper bound is achieved when all x ,y are 0 for j < i−1 and [z ···z ] = q −1,
|     |     |     |     |     |     |     | j j |     |     |     | i−2 0 α | i−1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- |
while the lower bound is achieved when all z are 0 and the x ’s and y ’s both evaluate
|     |     |     |     |     |     |     |     | j   |     | j   | j   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
to q −1. Combining these bounds with the definition of a state in Equation (2.1) and
i−1
| separating |     | out the | immediate |       | next  | transition, |     | we get |         |     |     |     |
| ---------- | --- | ------- | --------- | ----- | ----- | ----------- | --- | ------ | ------- | --- | --- | --- |
|            |     |         | −2q       |       | +2 ≤  | (rq         | +sq | )−w    | q       | ≤ q | −1. |     |
|            |     |         |           | i−1   |       | i−1         |     | i      | i−1 i−1 | i−1 |     |     |
| Therefore, |     | for     | the       | upper | bound | on w        | we  | have   |         |     |     |     |
i−1
|     |     |       |      | w q | ≤ rq    | +sq    | +2q  |     | −2   |     |     |     |
| --- | --- | ----- | ---- | --- | ------- | ------ | ---- | --- | ---- | --- | --- | --- |
|     |     |       |      | i−1 | i−1     | i−1    | i    | i−1 |      |     |     |     |
|     |     |       |      |     | ≤ rq    | +s(d   | q    | +q  | )+2q | −2  |     |     |
|     |     |       |      |     |         | i−1    | i    | i−1 | i−2  | i−1 |     |     |
|     |     |       |      |     | ≤ (r+sd |        | +2)q |     | +sq  | −2. |     |     |
|     |     |       |      |     |         |        | i    | i−1 | i−2  |     |     |     |
| For | s > | 0, we | have |     |         |        |      |     |      |     |     |     |
|     |     |       |      | w   | q       | ≤ (r+d | +2)q |     | +q   | −2. |     |     |
|     |     |       |      |     | i−1 i−1 |        | i    | i−1 |      | i−2 |     |     |
Since w = z −(x +y ), we also have that w ≤ d . Hence, in this case we get
|     | i−1 | i−1   |      | i−1 | i−1     |         |         |      | i−1  | i   |     |     |
| --- | --- | ----- | ---- | --- | ------- | ------- | ------- | ---- | ---- | --- | --- | --- |
|     |     |       |      |     | w       | q       | ≤ (r+sd |      | +1)q |     |     |     |
|     |     |       |      |     |         | i−1 i−1 |         |      | i    | i−1 |     |     |
|     |     |       |      |     | =⇒      | w       | ≤ (r+sd |      | +1). |     |     |     |
|     |     |       |      |     |         | i−1     |         |      | i    |     |     |     |
| For | s ≤ | 0, we | have |     |         |         |         |      |      |     |     |     |
|     |     |       |      | w   | q       | ≤ (r+sd |         | +2)q | +sq  | −2  |     |     |
|     |     |       |      |     | i−1 i−1 |         | i       |      | i−1  | i−2 |     |     |
|     |     |       |      |     |         | < (r+sd |         | +2)q |      |     |     |     |
|     |     |       |      |     |         |         | i       |      | i−1  |     |     |     |
|     |     |       |      | =⇒  | w       | ≤ (r+sd |         | +1). |      |     |     |     |
|     |     |       |      |     | i−1     |         | i       |      |      |     |     |     |
Hence, we get the upper bound w ≤ (r+sd +1). For the lower bound, consider
|     |     |     |     |     |     | i−1   |      |       | i   |       |     |     |
| --- | --- | --- | --- | --- | --- | ----- | ---- | ----- | --- | ----- | --- | --- |
|     |     |     |     | w   | q ≥ | rq    | +sq  | −q    | +1  |       |     |     |
|     |     |     |     | i−1 | i−1 | i−1   |      | i i−1 |     |       |     |     |
|     |     |     |     |     | ≥   | rq    | +sd  | q     | +sq | −q +1 |     |     |
|     |     |     |     |     |     | i−1   |      | i i−1 | i−2 | i−1   |     |     |
|     |     |     |     |     | ≥   | (r+sd | −1)q |       | +sq | +1    |     |     |
|     |     |     |     |     |     |       | i    | i−1   |     | i−2   |     |     |
|     |     |     |     | =⇒  | w ≥ | (r+sd | −1). |       |     |       |     |     |
|     |     |     |     |     | i−1 |       | i    |       |     |       |     |     |
14

|     | Therefore, | we  | have | the following |     | bounds | on w | .   |     |     |     |     |
| --- | ---------- | --- | ---- | ------------- | --- | ------ | ---- | --- | --- | --- | --- | --- |
i−1
|     |     |     |     | r+sd | −1  | ≤   | w ≤ | r+sd | +1. |     |     | (2.2) |
| --- | --- | --- | --- | ---- | --- | --- | --- | ---- | --- | --- | --- | ----- |
|     |     |     |     |      | i   |     | i−1 |      | i   |     |     |       |
Hence, all transitions are of the form r + sd − t for some t ∈ {−1,0,1}. Furthermore,
i
considerthetransitionr+sd −toriginatingatstate(r,s). Ifweseparateouttheimmediate
i
| next | transition, | we  | have | that |     |     |     |     |     |     |     |     |
| ---- | ----------- | --- | ---- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:88)
|     |     |     |     | q   | w +w | q   | =   | rq +sq |     |     |     |     |
| --- | --- | --- | --- | --- | ---- | --- | --- | ------ | --- | --- | --- | --- |
|     |     |     |     | j   | j    | i−1 | i−1 | i−1    | i   |     |     |     |
0≤j<i−1
(cid:88)
|     |     |     |     | q   | w = | rq  | +sq | −(r+sd | −t)q |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | ---- | --- | --- | --- |
|     |     |     |     | j   | j   | i−1 | i   |        | i    | i−1 |     |     |
0≤j<i−1
|      |             |       |              |                | =   | s(d q     | +q    | )−(sd   | −t)q          |     |     |       |
| ---- | ----------- | ----- | ------------ | -------------- | --- | --------- | ----- | ------- | ------------- | --- | --- | ----- |
|      |             |       |              |                |     | i         | i−1   | i−2     | i             | i−1 |     |       |
|      |             |       |              |                | =   | sq        | +tq   | .       |               |     |     |       |
|      |             |       |              |                |     | i−2       | i−1   |         |               |     |     |       |
| This | essentially | gives | us           | the transition |     | function, |       |         |               |     |     |       |
|      |             |       | δ((r,s),r+sd |                | −t) | =         | (s,t) | for all | t ∈ {−1,0,1}. |     |     | (2.3) |
i
The initial state is (0,0). From Theorem 2.2, it follows that there are only 9 states
required, for r,s ∈ {−1,0,1} and each of them has three transitions from it, of the form
r +sd −t for t ∈ {−1,0,1}. We provide this automaton in Figure 2.2, where states are
i
labeled (r,s) and a transition from state (r,s) to state (s,t) is labeled w = r +sd −t.
|     |     |     |     |     |     |     |     |     |     |     | i−1 | i   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
In the next section, we show that two of these states are never part of an accepting path,
| and   | hence,      | they can | be  | removed.  |     |     |        |     |     |     |     |     |
| ----- | ----------- | -------- | --- | --------- | --- | --- | ------ | --- | --- | --- | --- | --- |
| 2.3.4 | Eliminating |          |     | Redundant |     |     | States |     |     |     |     |     |
Observe that the bound in Equation (2.2) can be improved for specific values of r, s and
t. First, we have that w ≤ d . Therefore, all transitions labeled d +1 and d +2 can be
|     |     |     |     | i−1 | i   |     |     |     |     | i   | i   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
removed. Next, consider the initial state (0,0). From this state we cannot have a transition
with w < 0, because the maximum value that z ···z can take is q − 1 and the
|     | i−1 |     |     |     |     |     |     | i−2 | 0   |     | i−1 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
sum required to close the gap will be q , implying that it will never lead to an accepting
i−1
state. Hence, the transition −1 from (0,0) to (0,1) can also be removed.
After removing these transitions, the non-final state (1,1) does not have a transition to
any other state, so it can be removed along with all its transitions. Since w = 0 implies
i−1
15

thatz = d andz = 0, wenowconsiderstate(0,1). Theonlyoutgoingtransitionfrom
| i−1 | i i−2 |     |     |     |     |     |     |
| --- | ----- | --- | --- | --- | --- | --- | --- |
this state is to state (1,0) labeled d . In any canonical representation u = u u ···u ,
|     |     |     | i   |     |     | i−1 i−2 | 0   |
| --- | --- | --- | --- | --- | --- | ------- | --- |
we have u < d ; therefore, if we take the transition d from (0,1), there must exist another
|     | 0 1 |     |     | i   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
transition from (1,0) with w ≤ 0. The only such transition is 0, which takes us back
i−2
to (0,1). Therefore, there is no path from state (0,1) that leads to an accepting state,
implying that the state can be removed. The minimized adder is given in Figure 2.3.
|     |     | Figure | 2.3: Minimized | Ostrowski | adder. |     |     |
| --- | --- | ------ | -------------- | --------- | ------ | --- | --- |
In the next chapter, we present an implementation of the Ostrowski adder and integrate
itwithWalnut, automatictheorem-provingsoftwarewrittenbyHamoonMousavi[36]. Our
implementation considers the case where α is a quadratic irrational number. The more
general implementation for an arbitrary real α requires encoding the terms of the continued
fraction of α and reading it in parallel with the three inputs x,y,z of the addition relation.
| We discuss | this further | in Section | 5.2. |     |     |     |     |
| ---------- | ------------ | ---------- | ---- | --- | --- | --- | --- |
16

Chapter 3
Implementation Details
To decide properties of Ostrowski-automatic sequences that are expressible in first-order
logic, the adder must be expressed in a machine-readable format. Walnut has the feature
to generate a base-b adder for any b ≥ 2. In [37], Mousavi et al. extended Walnut by
providing an implementation of a Fibonacci adder. In this chapter, we extend it further
and generalize this feature to be able to generate any Ostrowski-α numeration system for
quadratic irrationals α.
An adder in Walnut is an automaton that takes in 3 inputs x,y,z in parallel, and
accepts if and only if x+y = z. Since the alphabet for the representations is finite, and
transitions in the constructed adder (see Figure 2.3) depend on w = z − x − y , we
i i i i
model the transitions as triples (x ,y ,z ). For example, for an alphabet {0,1} and w = 0,
i i i i
the transitions will be (0,0,0), (0,1,1) and (1,0,1). Since the current implementation
is restricted to a 3-input automaton, we implement the adder for the case where α is a
quadratic irrational.
3.1 Working with Walnut
To understand the preliminaries about Walnut and how it works, see [36]. We recall
that a custom numeration system can be introduced in Walnut by giving it the automata
recognizing a canonical representation in that system, and the addition relation. In theory,
the comparison automaton is also required, that is, recognizing (x,y) : x < y; however, if
representations are canonical then a simple lexicographical comparison suffices.
In this chapter, we write a module that generates the representation and addition au-
tomata for any Ostrowski-α numeration system for quadratic irrational α, using 3 input
17

parameters: a name for the numeration system, the preperiod, and the period of the con-
tinued fraction of α. The Walnut version equipped with this implementation supports a
new command ost. To create a numeration system based on some quadratic irrational α,
one can simply use the ost command with the desired parameters. An example is given
below.
Example 3.1. To generate the Fibonacci numeration system, we have α = 1/φ2 = [0;2,1].
So the preperiod is [0 2] and the period is [1]. Hence, we use the following command,
which generates the required representation and addition automata.
|          | ost  | fib [0 2]      | [1];       |               |        |     |               |                |      |     |     |
| -------- | ---- | -------------- | ---------- | ------------- | ------ | --- | ------------- | -------------- | ---- | --- | --- |
| Now      | one  | can use this   | numeration |               | system |     | in predicates | like usual:    |      |     |     |
|          | eval | test "?msd_fib |            | <predicate>"; |        |     |               |                |      |     |     |
| Variable |      | Initialized    | value      |               |        |     | Description   |                |      |     |     |
| q        |      | ((0,0),0,0)    |            |               |        |     | Denotes       | a state of the | NFA. |     |     |
0
| Q   |     | {q } |     |     |     |     | Denotes | the set of all | states | of the | NFA. |
| --- | --- | ---- | --- | --- | --- | --- | ------- | -------------- | ------ | ------ | ---- |
0
| F     |     | {}  |     |     |     |     | Denotes    | the set of final | states  | of the      | NFA. |
| ----- | --- | --- | --- | --- | --- | --- | ---------- | ---------------- | ------- | ----------- | ---- |
| queue |     | {}  |     |     |     |     | BFS queue  | used to          | explore | new states. |      |
| δ     |     | {}  |     |     |     |     | Transition | function         | for the | NFA.        |      |
η Specified by Figure 2.3 Transition function for the 4-input adder.
| d   |            | [d ,...,d | ,d          | ,...,d    |           | ]   | Continued     | fraction   | expansion  | of α. |     |
| --- | ---------- | --------- | ----------- | --------- | --------- | --- | ------------- | ---------- | ---------- | ----- | --- |
|     |            | 1         | m           | m+1       |           | m+n |               |            |            |       |     |
|     |            | Table     | 3.1: Global |           | variables |     | for the adder | generation | algorithm. |       |     |
| 3.2 | Generation |           |             | Algorithm |           |     |               |            |            |       |     |
To generate the 3-input adder for a given set of parameters: the preperiod and the period,
we start simultaneously in all states in the 4-input automaton (see Figure 2.3) and traverse
through the states that are reachable in a breadth-first fashion. This creates an NFA
M = (Q,Σ,δ,q ∈ Q,F ⊆ Q), which we later determinize and minimize to produce the
0
final adder.
Let α be a quadratic irrational number, and let the continued fraction of α have prepe-
riod [d ,...,d ] and period [d ,...,d ]. A node (state) in the NFA is defined as a
|     | 1   | m   |     |     | m+1 |     | m+n |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
18

triplet (b,i ,i ), where b = (r ,s ) represents one of the seven states in Figure 2.3, and
|     | s c |     | b b |     |     |
| --- | --- | --- | --- | --- | --- |
1 ≤ i ,i ≤ m+n represent respectively the starting index and current index of the cor-
| s   | c   |     |     |     |     |
| --- | --- | --- | --- | --- | --- |
responding value in the continued fraction of α. We denote the transition function of the
minimized 4-input adder by η, so that η((r,s),r + sd − t) = (s,t). For ease of nota-
i
tion, we denote by η((r,s),∗) the set of all states (s,t) such that there exists a transition
| (r,s) → | (s,t). |     |     |     |     |
| ------- | ------ | --- | --- | --- | --- |
We present the algorithm as a set of three procedures. Informally, the algorithm con-
structs an NFA that accepts the desired continued fraction and intersects it with the
GenerateStates,
automaton in Figure 2.3. The main procedure is Procedure 1 – which
AddTransition MarkFinalStates.
| calls two   | subroutines |           | and   | The NFA | is then mini- |
| ----------- | ----------- | --------- | ----- | ------- | ------------- |
| mized using | Hopcroft’s  | algorithm | [32]. |         |               |
Remark. The initial values of the global variables that are accessible by all procedures are
| given in | Table 3.1. |     |     |     |     |
| -------- | ---------- | --- | --- | --- | --- |
GenerateStates
Procedure 1 – — starts with the initial state, takes (cid:15) transitions to
all states where the input may start, and performs a breadth-first search over all possible
expected inputs, creating all the required states and adding all the transitions.
| Procedure | 1 GenerateStates |                |     |     |     |
| --------- | ---------------- | -------------- | --- | --- | --- |
| 1: for    | i ← 1 to m+n     | do             |     |     |     |
| 2: q      | ← ((0,0),i,i)    |                |     |     |     |
| 3: δ(q    | ,(cid:15)) ← δ(q | ,(cid:15))∪{q} |     |     |     |
|           | 0                | 0              |     |     |     |
| Q         | ← Q∪{q}          |                |     |     |     |
4:
queue.push(q)
5:
| end | for |     |     |     |     |
| --- | --- | --- | --- | --- | --- |
6:
| 7: while | queue (cid:54)= | {} do              |     |     |     |
| -------- | --------------- | ------------------ | --- | --- | --- |
| 8: q     | = ((r,s),i      | ,i ) ← queue.pop() |     |     |     |
|          |                 | s c                |     |     |     |
| 9: for   | (s,t) ∈         | η((r,s),∗) do      |     |     |     |
| 10:      | if i >          | 1 then             |     |     |     |
c
AddTransition(q,s,t,i
| 11: |     |     | −1) |     |     |
| --- | --- | --- | --- | --- | --- |
c
| 12: | end if |          |     |     |     |
| --- | ------ | -------- | --- | --- | --- |
|     | if i = | m+1 then |     |     |     |
| 13: | c      |          |     |     |     |
AddTransition(q,s,t,m+n)
14:
end if
15:
| 16: end | for   |     |     |     |     |
| ------- | ----- | --- | --- | --- | --- |
| 17: end | while |     |     |     |     |
MarkFinalStates
18:
19

Procedure 2 – AddTransition — adds a transition in the NFA. If the required desti-
nation state exists, then we only add the appropriate transition; otherwise, we also create
the new state and push it to the queue. This ensures that we explore all possible paths
| from the  | new      | state in the               | breadth-first |     |     | search. |     |     |
| --------- | -------- | -------------------------- | ------------- | --- | --- | ------- | --- | --- |
| Procedure | 2        | AddTransition(q,s,t,index) |               |     |     |         |     |     |
| 1: u ←    | ((s,t),i | ,idx)                      |               |     |     |         |     |     |
s
| 2: δ(q,r+sd |           | −t) ← | δ(q,r+sd |     | −t)∪{u} |     |     |     |
| ----------- | --------- | ----- | -------- | --- | ------- | --- | --- | --- |
|             |           | idx   |          |     | idx     |     |     |     |
| 3: if u     | ∈/ Q then |       |          |     |         |     |     |     |
|             | Q ← Q∪{u} |       |          |     |         |     |     |     |
4:
queue.push(u)
5:
| end | if  |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
6:
Procedure 3 – MarkFinalStates adds the final states to F. Recall from Section 2.3.2
that a state with label (r,s) is final if s = 0. Therefore, in the NFA, we mark those states
q = ((r,s),i ,i ) as final, for which s = 0 and i = 1. The latter condition is required in
|          | s    | c       |            |     |      | c          |     |     |
| -------- | ---- | ------- | ---------- | --- | ---- | ---------- | --- | --- |
| order to | make | sure we | completely |     | read | the input. |     |     |
MarkFinalStates
| Procedure | 3     |     |     |     |     |     |     |     |
| --------- | ----- | --- | --- | --- | --- | --- | --- | --- |
| for       | q ∈ Q | do  |     |     |     |     |     |     |
1:
|        | q = ((r,s),i | ,i      | )            |     |     |     |           |     |
| ------ | ------------ | ------- | ------------ | --- | --- | --- | --------- | --- |
| 2:     |              | s c     |              |     |     |     |           |     |
|        | if s =       | 0 and i | = 1 then     |     |     |     |           |     |
| 3:     |              | c       |              |     |     |     |           |     |
| 4:     | F ←          | F ∪{q}  |              |     |     |     |           |     |
| 5:     | end if       |         |              |     |     |     |           |     |
| 6: end | for          |         |              |     |     |     |           |     |
| 3.3    | Mechanical   |         | Verification |     |     | of  | the Adder |     |
In [37], the authors show that the generated adder can itself be verified mechanically. To
show that an adder A specifies a function A(x,y), we assert that there is exactly one sum
| of x and | y using        | the predicates |        |         |                     |              |           |       |
| -------- | -------------- | -------------- | ------ | ------- | ------------------- | ------------ | --------- | ----- |
|          |                |                |        | ∀x      | ∀ y                 | ∃z A(x,y,z), | and       | (3.1) |
|          |                | ∀x             | ∀ y ∀u | ∀v      | (A(x,y,u)∧A(x,y,v)) |              | =⇒ u = v. | (3.2) |
| To check | associativity, |                | we     | use the | predicate           |              |           |       |
∀x ∀y ∀z ∀w ∀r ∀s ∀t(A(x,y,r)∧A(r,z,t)∧A(y,z,s)) =⇒ A(x,s,t).
20

Next, we can show that the function A(x,y) indeed performs addition using induction.
First, we check that for all x, A(x,0) = x. This translates to the predicate
|     |     |     |     | ∀x ∀y | A(x,0,y) | ⇐⇒  | x = | y.  |     |     |
| --- | --- | --- | --- | ----- | -------- | --- | --- | --- | --- | --- |
We note that the successor can be defined in first-order logic. The following predicate
asserts that y is a successor of x if x < y and there do not exist any integers between x
and y.
|          |           | Succ(x,y) |     | :=         | (x < y)∧(∀z |               | z ≤ x∨z | ≥ y).  |     |     |
| -------- | --------- | --------- | --- | ---------- | ----------- | ------------- | ------- | ------ | --- | --- |
| Finally, | we induct | using     | the | definition | of          | the successor |         | above. |     |     |
∀x ∀y ∀z ∀u ∀v(Succ(y,u)∧Succ(z,v)) =⇒ (A(x,y,z) ⇐⇒ A(x,u,v)).
| 3.4 Examples |     |     |     |     |     |     |     |     |     |     |
| ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
We show how the commands work using the Fibonacci numeration system as an example.
We already saw how to generate this system in Example 3.1. Now we provide a more
complete set of commands to create and verify an adder. We copy the adder automaton
file Custom Bases/msd_fib_addition.txt in the Automata Library directory and name
| it Adder.txt | for | the below     | commands  |                | to work. |           |                |       |         |        |
| ------------ | --- | ------------- | --------- | -------------- | -------- | --------- | -------------- | ----- | ------- | ------ |
| Generation   |     | ost fib       | [0 2]     | [1];           |          |           |                |       |         |        |
|              |     | eval Function |           | "?msd_fib      |          |           |                |       |         |        |
|              |     | (Ax,y         | Ez        | $Adder(x,y,z)) |          | &         |                |       |         |        |
|              |     | (Ax,y,u,v     |           | ($Adder(x,y,u) |          | &         | $Adder(x,y,v)) |       | => u    | = v)"; |
|              |     | def Succ      | "?msd_fib |                | x        | < y & (Az | (z             | <= x) | | (z >= | y))";  |
Verification
|     |     | eval BaseCase  |     | "?msd_fib |            | Ax,z       | ((x     | + 0 = | z) <=> (x | = z))"; |
| --- | --- | -------------- | --- | --------- | ---------- | ---------- | ------- | ----- | --------- | ------- |
|     |     | eval Induction |     |           | "?msd_fib  | Ax,y,z,u,v |         |       |           |         |
|     |     | ($Succ(y,      |     | u)        | & $Succ(z, | v))        | =>      |       |           |         |
|     |     | ((x            | + y | = z)      | <=>        | (x + u     | = v))"; |       |           |         |
Table 3.2: Walnut commands to generate and verify an Ostrowski adder.
Both the predicates BaseCase and Induction evaluate to true, showing that the gen-
| erated automaton |     | indeed | recognizes |     | the addition | relation. |     |     |     |     |
| ---------------- | --- | ------ | ---------- | --- | ------------ | --------- | --- | --- | --- | --- |
21

| Chapter |     | 4   |     |     |     |
| ------- | --- | --- | --- | --- | --- |
Applications
In this chapter, we discuss several applications of our work in the area of combinatorics on
words.
| 4.1 | Repetition | Threshold |     | for Balanced | Words |
| --- | ---------- | --------- | --- | ------------ | ----- |
In a paper by Rampersad et al. [46], the authors conjectured that the smallest possible
critical exponent of an infinite balanced word over a k-letter alphabet is (k − 2)/(k − 3)
for all k ≥ 5. We resolve this result for all k ≤ 8, using a formulation of first-order logic
and machine computation supported by the decision procedure developed in Chapter 2.
| 4.1.1 | Definitions |     |     |     |     |
| ----- | ----------- | --- | --- | --- | --- |
We say that a word x is a factor of the word w if x appears as a contiguous subword inside
w. Let Fac(w) denote the set of all factors of w. We begin with some definitions that are
| used throughout | this | chapter. |     |     |     |
| --------------- | ---- | -------- | --- | --- | --- |
Definition 4.1. A word w over the alphabet Σ is balanced if for every symbol a ∈ Σ, and
every pair of words u, v ∈ Fac(w) with |u| = |v|, we have ||u| −|v| | ≤ 1.
a a
Definition 4.2. Sturmian words, denoted by c , can be defined in terms of two real
α,β
| parameters | α,β with | 0 ≤ α,β | < 1, and                                              | α irrational as follows: |     |
| ---------- | -------- | ------- | ----------------------------------------------------- | ------------------------ | --- |
|            |          | c       | [n] := (cid:98)α(n+1)+β(cid:99)−(cid:98)αn+β(cid:99). |                          |     |
α,β
22

A Sturmian word is called characteristic if β = 0, and is written as c . In this case, it
α
is well-known that an alternative characterization for these words can be given in terms of
the continued fraction expansion of α = [d ,d ,d ,...] where d ∈ N for i ≥ 0 and d ≥ 1
|     |     |     |     | 0 1 2 | i   | i   |
| --- | --- | --- | --- | ----- | --- | --- |
for i ≥ 1. Then c is produced as the limit of the sequence of standard words s defined
|     |     | α   |     |     | n   |     |
| --- | --- | --- | --- | --- | --- | --- |
as follows:
|     |     |        | 0d1−11, | sdn   |            |     |
| --- | --- | ------ | ------- | ----- | ---------- | --- |
|     |     | s = 0, | s =     | s = s | for n ≥ 2. |     |
|     |     | 0      | 1       | n n−1 | n−2        |     |
The class of Sturmian words and the class of infinite aperiodic balanced words coincide
over a binary alphabet. Vuillon [58] provides a survey on some previous work on balanced
| words, | and Berstel | et al. [7] provide | a survey | on Sturmian | words. |     |
| ------ | ----------- | ------------------ | -------- | ----------- | ------ | --- |
N
Definition 4.3. Let w = w w ···w be a finite word of length n. Then p ∈ is a
0 1 n−1
| period | of w if w | = w for all | i with 0 | ≤ i < n−p. |     |     |
| ------ | --------- | ----------- | -------- | ---------- | --- | --- |
|        | i         | i+p         |          |            |     |     |
We say that a word u has exponent e and write u = ze, where e = |u|/p is a positive
rational number, and z is the prefix of u of length p. A word may have multiple periods
and exponents. We say u is primitive if its only integer exponent is 1. If u is a finite
| nonempty | word, | then uω denotes | the infinite | word uuu···. |     |     |
| -------- | ----- | --------------- | ------------ | ------------ | --- | --- |
Example 4.1. The word w = alfalfa has three periods: p = 3, p = 6, and p = 7.
|     |     |     |     |     | 1 2 | 3   |
| --- | --- | --- | --- | --- | --- | --- |
The corresponding exponents are e = 7/3, e = 7/6, and e = 1. In this example, w is a
|           |            |          | 1                | 2     | 3   |     |
| --------- | ---------- | -------- | ---------------- | ----- | --- | --- |
| primitive | word since | its only | integer exponent | is 1. |     |     |
Rampersad et al. [46] gave a method to construct infinite balanced words from binary
Sturmian words, using a characterization of recurrent aperiodic balanced words given by
Hubert [33]. Their method is based on the notion of the constant gap property.
Definition 4.4. An infinite word w has the constant gap property if, for each symbol a,
there is a positive integer d such that the distance between successive occurrences of a in
| w is always | d.  |     |     |     |     |     |
| ----------- | --- | --- | --- | --- | --- | --- |
For example, (0102)ω = 010201020102··· has the constant gap property because the
distance between consecutive 0’s is always 2, while the distance between consecutive 1’s
| (resp., | 2’s) is always | 4.  |     |     |     |     |
| ------- | -------------- | --- | --- | --- | --- | --- |
Definition 4.5. The critical exponent of an infinite word w is defined to be the supremum
of the set of all rational numbers e such that there exists a finite nonempty factor of w
| with exponent | e.  |     |     |     |     |     |
| ------------- | --- | --- | --- | --- | --- | --- |
Definition 4.6. The repetition threshold on an alphabet of size k is the infimum of the set
of exponents e such that there exists an infinite word that avoids greater than e-powers.
23

| 4.1.2 | Constructing |     |     | Balanced |     | Words from | Sturmian | Words |     |
| ----- | ------------ | --- | --- | -------- | --- | ---------- | -------- | ----- | --- |
The authors of [46] constructed certain infinite balanced words over the alphabet Σ =
k
{0,...,k − 1}, denoted by x , for 3 ≤ k ≤ 10. Their construction uses characteristic
k
Sturmian words c and a pair of constant gap words y and y(cid:48), where α, y and y(cid:48) are
|     |     |     | α   |     |     | √   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
carefully chosen (see Table 4.1). Here ϕ = (1+ 5)/2 is the golden ratio. The authors also
√
proved that E(x ) = 2+ 2 and E(x ) = 1+ ϕ; furthermore, they showed that E(x ) is
|     |     | 3   |     |     | 4   |     |     |     | 3   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     | 2   |     | 2   |     |     |     |
the least possible critical exponent over an alphabet of 3 symbols. A proof that the critical
| exponent |     | for x is | actually | minimal | was given | by Peltoma¨ki. |     |     |     |
| -------- | --- | -------- | -------- | ------- | --------- | -------------- | --- | --- | --- |
4
|     | k c.f. |     |     | α   |     | y y(cid:48) |     |     |     |
| --- | ------ | --- | --- | --- | --- | ----------- | --- | --- | --- |
√
|     |        |     |     |         |     | (01)ω 2ω    |     |     |     |
| --- | ------ | --- | --- | ------- | --- | ----------- | --- | --- | --- |
|     | 3 2−1  |     |     | [0;2]   |     |             |     |     |     |
|     | 4 1/ϕ2 |     |     | [0;2,1] |     | (01)ω (23)ω |     |     |     |
√
|     | 5 2−1 |     |     | [0;2] |     | (0102)ω (34)ω |     |     |     |
| --- | ----- | --- | --- | ----- | --- | ------------- | --- | --- | --- |
√
|     | 6 (78−2 | 6)/101 |     | [0;1,2,1,1,1,1,1,2] |     | 0ω (123415321435)ω |     |     |     |
| --- | ------- | ------ | --- | ------------------- | --- | ------------------ | --- | --- | --- |
√
|     |        |         |     |                 |     | (01)ω (234526432546)ω |     |     |     |
| --- | ------ | ------- | --- | --------------- | --- | --------------------- | --- | --- | --- |
|     | 7 (63− | 10)/107 |     | [0;1,1,3,1,2,1] |     |                       |     |     |     |
√
|     | 8 (23+ | 2)/31 |     | [0;1,3,1,2] |     | (01)ω (234526732546237526432576)ω |     |     |     |
| --- | ------ | ----- | --- | ----------- | --- | --------------------------------- | --- | --- | --- |
√
|     | 9 (23− | 2)/31 |     | [0;1,2,3,2] |     | (01)ω (234567284365274863254768)ω |     |     |     |
| --- | ------ | ----- | --- | ----------- | --- | --------------------------------- | --- | --- | --- |
√
10 (109+ 13)/138 [0;1,4,2,3] (01)ω (234567284963254768294365274869)ω
Table 4.1: Parameters α, y, and y(cid:48) for construction of balanced words x .
k
To prove that these words x do indeed achieve the claimed critical exponent, we use
k
thecomputationalapproachbasedonthemethodsofDuetal.[24,37]. UsingTheorems4.1
and 4.2, we can construct a DFAO for each of the balanced words x . Due to the absence of
k
an implementation of numeration systems based on these irrational numbers, the authors
in [46] left the proofs for 5 ≤ k ≤ 10 as an open problem. We use our implementation
given in Chapter 3 to prove the results for 5 ≤ k ≤ 8. For k = 9 and 10, the memory
requirements made the computation infeasible on a machine with 400GB of memory. In
theory, the results might be provable on a machine with more memory.
Theorem 4.1. [1, Theorem 9.1.15] Let N ≥ 1 be an integer with Ostrowski-α representa-
tion b ···b . Then c [N] = 1 if and only if b ···b ends with an odd number of 0’s.
|     | j   | 0   | α   |     |     | j 0 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Theorem 4.2. [46, Theorem 12] Let α be a quadratic irrational and let c be the char-
α
acteristic Sturmian word with slope α. Let x be any word obtained by replacing the 0’s in
c with a periodic sequence y and replacing the 1’s with a periodic sequence y(cid:48). Then x is
α
| Ostrowski |     | α-automatic. |     |     |     |     |     |     |     |
| --------- | --- | ------------ | --- | --- | --- | --- | --- | --- | --- |
24

Proof. Let p and p(cid:48) be the periods of words y and y(cid:48) respectively. For a positive integer n,
| the value | of    | x[n] depends | on   |     |     |     |     |     |     |     |     |
| --------- | ----- | ------------ | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1. the    | value | of c         | [n], |     |     |     |     |     |     |     |     |
α
2. the number of 0’s modulo p in the length-n prefix of c [n], and
α
| 3. the | number | of  | 1’s modulo | p(cid:48) | in the | length-n | prefix | of c [n]. |     |     |     |
| ------ | ------ | --- | ---------- | --------- | ------ | -------- | ------ | --------- | --- | --- | --- |
α
Let b b ···b be the Ostrowski-α representation of n. By [1, Lemma 9.1.9 and The-
|               | j j−1 | 0          |     |       |     |        |         |         |     |       |       |
| ------------- | ----- | ---------- | --- | ----- | --- | ------ | ------- | ------- | --- | ----- | ----- |
| orem 9.1.13], |       | we have    |     |       |     |        |         |         |     |       |       |
|               |       | |c [1..n]| | = b | (q −p | )+b | (q     | −p      | )+···+b | (q  | −p ), | (4.1) |
|               |       | α          | 0 j | j     | j   | j−1    | j−1 j−1 |         | 0   | 0 0   |       |
|               |       | |c [1..n]| | = b | p +b  | p   | +···+b | p .     |         |     |       | (4.2) |
|               |       | α          | 1 j | j j−1 | j−1 |        | 0 0     |         |     |       |       |
Here p and q are the numerators and denominators of the convergents of α (see Equa-
i i
tions (1.1) and (1.2)). Since α is a quadratic irrational, its continued fraction is ultimately
periodic, implying that the sequences ((q −p ) mod p) and (p mod p(cid:48)) are ultimately
|     |     |     |     |     |     | i i | i≥0 |     | i   | i≥0 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
periodic. Basedonthisperiodicity, wecanconstructanautomatonthatcomputestheword
x .
k
| 4.1.3 | Determining |     | the | Critical |     | Exponents |     | of  | x   |     |     |
| ----- | ----------- | --- | --- | -------- | --- | --------- | --- | --- | --- | --- | --- |
k
For each of the words x constructed using the parameters in Table 4.1, we perform the
k
following procedure to determine its critical exponent. Note that the values of the critical
| exponents    | were | already      | conjectured |     | by the     | authors | in [46]. |     |     |     |     |
| ------------ | ---- | ------------ | ----------- | --- | ---------- | ------- | -------- | --- | --- | --- | --- |
| 1. Create    |      | the required | Ostrowski   |     | numeration |         | system   | N.  |     |     |     |
| 2. Construct |      | the          | N-automaton |     | producing  |         | x .      |     |     |     |     |
k
3. Assert with first-order predicates that the maximum possible exponent of a subword
| in  | x is | k−2. |     |     |     |     |     |     |     |     |     |
| --- | ---- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
k k−3
We observe that the DFAO for the words x for 6 ≤ k ≤ 10 are smaller in size if we
k
construct them in LSD-first notation instead of MSD-first. Therefore, all commands below
| follow | the LSD-first |     | notation. |     |     |     |     |     |     |     |     |
| ------ | ------------- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
We now present the commands that resolve the conjecture for 5 ≤ k ≤ 8. The bal-
anced word x is denoted by Xk in the following commands. First, we create the required
k
| numeration |     | systems | for 5 ≤ | k ≤ 10. |     |     |     |     |     |     |     |
| ---------- | --- | ------- | ------- | ------- | --- | --- | --- | --- | --- | --- | --- |
25

|     | ost ns5  | [0] [2];  |               |     |     |     |     |
| --- | -------- | --------- | ------------- | --- | --- | --- | --- |
|     | ost ns6  | [0 1 2 1  | 1] [1 1 1 2]; |     |     |     |     |
|     | ost ns7  | [0 1 1 3] | [1 2 1];      |     |     |     |     |
|     | ost ns8  | [0 1 3 1] | [2];          |     |     |     |     |
|     | ost ns9  | [0 1 2 3] | [2];          |     |     |     |     |
|     | ost ns10 | [0 1 4    | 2] [3];       |     |     |     |     |
Next, weshowthecommandstoverifythecriticalexponentforeachx . Asanexample,
k
weshowthecommandsforx . Forotherwords, thecommandsaresimilarandcanbefound
6
onGithub. Theclaimedvalueofthecriticalexponentistherationalnumber(k−2)/(k−3),
and so, we assert the following two statements using first-order predicates.
1. There exist integers i,p ≥ 1 such that for all j with (k−3)j < p, we have x[i+j] =
x[i+j+p]. In other words, there exists a subword that has exponent (k−2)/(k−3).
|     | In Walnut, | for x | we write: |     |     |     |     |
| --- | ---------- | ----- | --------- | --- | --- | --- | --- |
6
|     |     | eval CritExp | "?lsd_ns6    | Ei,p (i   | >= 1)  | & (p | >= 1) &   |
| --- | --- | ------------ | ------------ | --------- | ------ | ---- | --------- |
|     |     | (Aj          | (3*j < p) => | X6[i + j] | = X6[i | +    | j + p])"; |
2. There do not exist integers i,p ≥ 1 such that for all j with (k − 3)j ≤ p, we have
x[i + j] = x[i + j + p]. In other words, there does not exist a subword that has
exponent greater than (k −2)/(k −3). For x we write the predicate:
6
|     |     | eval CritExp | "?lsd_ns6  | ~Ei,p     | (i >=     | 1) & | (p >= 1) & |
| --- | --- | ------------ | ---------- | --------- | --------- | ---- | ---------- |
|     |     | (Aj          | (3*j <= p) | => X6[i + | j] = X6[i | +    | j + p])";  |
Boththesepredicatesproducethetrueautomatonforall5 ≤ k ≤ 8, provingtheresult.
For reference, in Table 4.2 we provide the number of states in the DFAO, the approximate
amount of memory consumed, and the time taken by the computation for each x . We
k
also provide below some specific factors of the words x for 6 ≤ k ≤ 8 that realize the
k
| critical | exponent | (k −2)/(k | −3) as their | exponent. |     |     |     |
| -------- | -------- | --------- | ------------ | --------- | --- | --- | --- |
• The factor of x = 1203410530214···, x [7..10] = 0530, has exponent 4/3.
|     |     | 6   |     | 6   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
• The factor of x = 2031405216041···, x [2..6] = 03140, has exponent 5/4.
|     |     | 7   |     | 7   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
• The factor of x = 2340526713254···, x [1..6] = 234052, has exponent 6/5.
|     |     | 8   |     | 8   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
26

|     |            | k States      | Memory     | Time           |           |     |
| --- | ---------- | ------------- | ---------- | -------------- | --------- | --- |
|     |            | 5 24          | 2 GB       | 30 seconds     |           |     |
|     |            | 6 210         | 40 GB      | 5 minutes      |           |     |
|     |            | 7 591         | 150 GB     | 45 minutes     |           |     |
|     |            | 8 781         | 360 GB     | 2 hours        |           |     |
|     |            | 9 780         | —          | —              |           |     |
|     |            | 10 1458       | —          | —              |           |     |
|     | Table 4.2: | Computational | statistics | for predicates | involving | x . |
k
We leave it as an open problem to compute the proofs for x and x . Ideally, we
|     |     |     |     |     | 9   | 10  |
| --- | --- | --- | --- | --- | --- | --- |
require a result that will prove or disprove the conjecture in its entirety. This conjecture
is analogous to Dejean’s conjecture about the repetition threshold of infinite words over
a k-letter alphabet [22], which was resolved in 2011 by Currie and Rampersad [20], and
| independently | by Rao | [47].    |         |       |     |     |
| ------------- | ------ | -------- | ------- | ----- | --- | --- |
| 4.2 Critical  |        | Exponent | of Rich | Words |     |     |
Palindromes are among the most widely studied repetitions in words. The class of rich
words — those words that contain, as factors, the maximum possible number of distinct
palindromes, was introduced in [10, 21, 29]. Since then, rich words have received much
attention in the combinatorics on words literature; see, for example, [13, 30, 56]. Yet, there
are still numerous interesting open problems concerning repetitions in rich words.
Example 4.2. The word 00010110 is rich because it contains 8 distinct nonempty palin-
dromes: 0,00,000,1,010,101,11, and 0110. The word 00101100 is not rich because it
| contains only | 7 distinct | palindromes. |     |     |     |     |
| ------------- | ---------- | ------------ | --- | --- | --- | --- |
In this section, we study lower bounds on the repetition threshold of infinite rich words
over 2 and 3-letter alphabets and construct a candidate √ infinite rich word over the binary
alphabet with a small critical exponent of 2+ 2/2. This construction utilizes the frame-
work developed in Chapter 2. Thus, our work is the first progress on an open problem
of Vesti from 2017. Recently, Rampersad et al. [45] have proved that our candidate word
indeed achieves the repetition threshold, and hence, the problem is completely resolved
for the binary case. Before presenting our results, we provide a brief overview of previous
| research in | this direction. |     |     |     |     |     |
| ----------- | --------------- | --- | --- | --- | --- | --- |
27

Definition 4.7. For a given alphabet Σ, a mapping ϕ on Σ∗ is an involutive antimorphism
| if ϕ(uv) | = ϕ(v)ϕ(u), | and | ϕ2(u) | = u for | all u,v | ∈ Σ∗. |     |
| -------- | ----------- | --- | ----- | ------- | ------- | ----- | --- |
Let the word w be the fixed point of a given involutive antimorphism Θ. We say w is
a Θ-palindrome if w = Θ(w). The set of Θ-palindromic factors of a word w is denoted by
Pal (w). In 2013, Pelantova´ and Starosta introduced the idea of Θ-palindromic defect.
Θ
Definition 4.8. The Θ-palindromic defect of a finite word w is defined as
|     |         |     | D (w) | = |w|+1−γ |     | (w)−|Pal | (w)|,   |
| --- | ------- | --- | ----- | --------- | --- | -------- | ------- |
|     |         |     | Θ     |           |     | Θ        | Θ       |
|     | (cid:8) |     |       |           |     |          | (cid:9) |
where γ (w) = | {a,Θ(a)} : a ∈ Σ, a occurs in w and a (cid:54)= Θ(a) |. For an infinite word
Θ
w, the Θ-palindromic defect is the supremum of the set of D (u), where u is a factor of w.
Θ
Pelantov´a and Starosta also proved that all recurrent words with a finite Θ-palindromic
defect contain infinitely many overlapping factors [41]. This result leads to the following
theorem.
| Theorem | 4.3. All | infinite | rich | words | contain | a square. |     |
| ------- | -------- | -------- | ---- | ----- | ------- | --------- | --- |
Theorem 4.3 provides a trivial lower bound on the repetition threshold for infinite rich
words over a k-letter alphabet; namely RT(k) ≥ 2. In [57], Vesti gave both upper and
lower bounds on the length of the longest square-free rich words, and proposed the open
problem of determining the repetition threshold for infinite rich words.
| 4.2.1 | Building | the | Candidate |     | Rich | Word | r   |
| ----- | -------- | --- | --------- | --- | ---- | ---- | --- |
We construct an infinite binary rich word and determine the value of its critical exponent.
The word r is defined as the image of a fixed point, r = τ(ϕω(0)) = 001001100100110···,
| where the | morphisms | ϕ   | and τ | are given | by   |        |      |
| --------- | --------- | --- | ----- | --------- | ---- | ------ | ---- |
|           |           |     | ϕ:    | 0 →       | 01   | τ: 0 → | 0    |
|           |           |     |       | 1 →       | 02   | 1 →    | 01   |
|           |           |     |       | 2 →       | 022, | 2 →    | 011. |
Observing the lengths L = |τ(ϕi(0))| for i ≥ 0, we note that L = 1, L = 3, and
i 0 1
L = 2L +L for i ≥ 2. This suggests that the word r might be Pell-automatic, that
| i   | i−1 i−2 |     |     |     |     |     |     |
| --- | ------- | --- | --- | --- | --- | --- | --- |
is, there exists a DFAO that takes as input an integer N represented in the Pell numeration
| system, | and outputs | the | symbol | in r at | index | N). |     |
| ------- | ----------- | --- | ------ | ------- | ----- | --- | --- |
28

|     |     | Figure | 4.1: DFAO | for the infinite | rich word | r.  |
| --- | --- | ------ | --------- | ---------------- | --------- | --- |
We guess the DFAO for the word r using a combination of membership and equivalence
queries as described in the L∗ algorithm given by Angluin [2]. Figure 4.1 represents the
constructed automaton. Before proceeding, we prove that this DFAO produces the same
| word as | τ(ϕω(0)). |     |     |     |     |     |
| ------- | --------- | --- | --- | --- | --- | --- |
Let f and g be the morphisms associated with the automaton in Figure 4.1. Then
g(fω(0)) denotes the infinite word produced. The morphisms f and g are given by
|     |     |     | f: 0 → 012 | g:  | 0 → 0        |     |
| --- | --- | --- | ---------- | --- | ------------ | --- |
|     |     |     | 1 → 304    |     | 1 → 0        |     |
|     |     |     | 2 → 0      |     | 2 → (cid:15) |     |
|     |     |     | 3 → 354    |     | 3 → 1        |     |
|     |     |     | 4 → 3      |     | 4 → (cid:15) |     |
|     |     |     | 5 → 032,   |     | 5 → 1.       |     |
Lemma 4.4. For all n ≥ 2, we have g(fn(0)) = g(fn−1(0))g(fn−2(3))g(fn−1(0)).
| Proof. We | prove this | by induction | on n.                  | For n = 2, | we have that |     |
| --------- | ---------- | ------------ | ---------------------- | ---------- | ------------ | --- |
|           |            | g(f2(0))     | = g(f1(0))g(3)g(f1(0)) |            | = 00100.     |     |
So the base case holds. Next, we construct the induction hypothesis,
|     | H   | : g(fk(0)) | = g(fk−1(0))g(fk−2(3))g(fk−1(0)),∀k |     |     | ≤ n. |
| --- | --- | ---------- | ----------------------------------- | --- | --- | ---- |
1
29

For the inductive step, consider g(fn+1(0)). Using the definition of the morphisms f and
| g, we have | that,      |     |                                                     |     |             |           |     |       |
| ---------- | ---------- | --- | --------------------------------------------------- | --- | ----------- | --------- | --- | ----- |
|            | g(fn+1(0)) |     | = g(fn(0))g(fn(1))g(fn(2))                          |     |             |           |     |       |
|            |            |     | = g(fn(0))g(fn−1(3))g(fn−1(0))g(fn−1(4))g(fn(2))    |     |             |           |     |       |
|            |            |     | = g(fn(0))g(fn−1(3))g(fn−1(0))g(fn−2(3))g(fn−1(0)). |     |             |           |     | (4.3) |
| Using the  | induction  |     | hypothesis                                          | H   | in Equation | (4.3), we | get |       |
1
|     |     |     | g(fn+1(0)) |     | = g(fn(0))g(fn−1(3))g(fn(0)). |     |     |     |
| --- | --- | --- | ---------- | --- | ----------------------------- | --- | --- | --- |
Lemma 4.5. For all n ≥ 2, we have g(fn(3)) = g(fn−1(3))g(fn−2(0))g(fn−1(3)).
Proof. The proof is similar to that of Lemma 4.4, by induction on n. For n = 2, we have
|        |           |        | g(f2(3))   |                                     | g(f1(3))g(0)g(f1(3)) |             |          |      |
| ------ | --------- | ------ | ---------- | ----------------------------------- | -------------------- | ----------- | -------- | ---- |
|        |           |        |            | =                                   |                      |             | = 11011. |      |
| So the | base case | holds. | We         | have the                            | induction            | hypothesis, |          |      |
|        |           | H      | : g(fk(3)) | = g(fk−1(3))g(fk−2(0))g(fk−1(3)),∀k |                      |             |          | ≤ n. |
2
For the inductive step, consider g(fn+1(3)). Using the definition of the morphisms f and
| g, we have | that       |     |                          |     |     |     |     |     |
| ---------- | ---------- | --- | ------------------------ | --- | --- | --- | --- | --- |
|            | g(fn+1(3)) |     | g(fn(3))g(fn(5))g(fn(4)) |     |     |     |     |     |
=
|     |     |     | = g(fn(3))g(fn−1(0))g(fn−1(3))g(fn−1(2))g(fn(4)) |     |     |     |     |     |
| --- | --- | --- | ------------------------------------------------ | --- | --- | --- | --- | --- |
g(fn(3))g(fn−1(0))g(fn−1(3))g(fn−2(0))g(fn−1(3)).
= (4.4)
| Using the | induction |     | hypothesis | H   | in Equation | (4.4), we | get |     |
| --------- | --------- | --- | ---------- | --- | ----------- | --------- | --- | --- |
2
|         |           |         | g(fn+1(3)) |        | = g(fn(3))g(fn−1(0))g(fn(3)). |              |            |     |
| ------- | --------- | ------- | ---------- | ------ | ----------------------------- | ------------ | ---------- | --- |
| The     | following | theorem |            | proves | the desired                   | equivalence. |            |     |
|         |           |         |            |        | τ(ϕω(0))                      | g(fω(0))     |            |     |
| Theorem | 4.6.      | The     | infinite   | words  |                               | and          | are equal. |     |
30

Proof. We prove this by a simultaneous induction on n with 3 hypotheses.
|     |     | τ(ϕk(0)) | g(fk(0))g(fk−1(3))   |     |     |       |
| --- | --- | -------- | -------------------- | --- | --- | ----- |
|     |     |          | =                    |     |     | (4.5) |
|     |     | τ(ϕk(1)) | = g(fk(0))g(fk(3))   |     |     | (4.6) |
|     |     | τ(ϕk(2)) | = g(fk(0))g(fk+1(3)) |     |     | (4.7) |
The base case k = 1 can be checked by hand. Assume that the hypotheses hold for k ≤ n.
Next, we consider the following inductive steps using the definitions of ϕ and τ.
| τ(ϕn+1(0)) | τ(ϕn(0))τ(ϕn(1)) |     |     |     |     |     |
| ---------- | ---------------- | --- | --- | --- | --- | --- |
=
= g(fn(0))g(fn−1(3))g(fn(0))g(fn(3)) using Equations (4.5) and (4.6)
g(fn+1(0))g(fn(3)).
|            | =                |     |     |     | using Lemma | 4.4. |
| ---------- | ---------------- | --- | --- | --- | ----------- | ---- |
| τ(ϕn+1(1)) | τ(ϕn(0))τ(ϕn(2)) |     |     |     |             |      |
=
= g(fn(0))g(fn−1(3))g(fn(0))g(fn+1(3)) using Equations (4.5) and (4.7)
g(fn+1(0))g(fn+1(3))
|     | =          |                          |     |     | using Lemma | 4.4. |
| --- | ---------- | ------------------------ | --- | --- | ----------- | ---- |
|     | τ(ϕn+1(2)) | τ(ϕn(0))τ(ϕn(2))τ(ϕn(2)) |     |     |             |      |
=
|     |     | = g(fn(0))g(fn−1(3))g(fn(0))g(fn+1(3))g(fn(0))g(fn+1(3)) |     |     |     |     |
| --- | --- | -------------------------------------------------------- | --- | --- | --- | --- |
g(fn+1(0))g(fn+2(3))
|     |     | =   |     | using Lemmas | 4.4 and 4.5. |     |
| --- | --- | --- | --- | ------------ | ------------ | --- |
This proves that the hypotheses are true. From Equation (4.5), we have
|     |     | τ(ϕk(0)) | g(fk(0))g(fk−1(3)). |     |     |     |
| --- | --- | -------- | ------------------- | --- | --- | --- |
=
| Letting | k → ∞, | we get |     |     |     |     |
| ------- | ------ | ------ | --- | --- | --- | --- |
τ(ϕω(0)) = g(fω(0)).
| 4.2.2 Proof | of  | Palindromic | Richness |     |     |     |
| ----------- | --- | ----------- | -------- | --- | --- | --- |
We claim that the infinite word r = g(fω(0)) = 001001100100110··· is rich1. The proof
is carried out using Walnut by constructing a set of predicates based on a characterization
1We
learned from Edita Pelantova´ that the word r is a complementary symmetric Rote word [48], and
hence by [8, 42] it follows that r is rich. Yet, our approach is important because it lets us compute the
| critical exponent | of the | word. |     |     |     |     |
| ----------------- | ------ | ----- | --- | --- | --- | --- |
31

of rich words given by Glen et al. in [29], that is also used by Schaeffer and Shallit in [52].
We say that a word w has a unioccurrent suffix s if s is not a factor of any proper prefix
of w. The following theorem provides the characterization.
Theorem 4.7. (Glen et al. [29]) A word w is rich if and only if every prefix of w has a
unioccurrent palindromic suffix.
All of the computations we describe were carried out in a few seconds on a Linux
machine with an AMD Fx-8370e processor. In the following predicates, R denotes the
automaton in Figure 4.1. First, we introduce the fundamental predicates that form the
building blocks for verification of the richness property.
1. ThepredicateFactorEqtakes3parametersi,j,nandevaluatestotrueifthelength-n
factors of r starting at indices i and j are equal.
def FactorEq "?msd_pell Ak (k < n) => (R[i + k] = R[j + k])";
2. The predicate Occurs takes 4 parameters i,j,m,n and evaluates to true if the length-
m factor of r starting at index i occurs in the length-n factor starting at index j, i.e.,
R[i..i+m−1] is a factor of R[j..j +n−1].
def Occurs "?msd_pell (m <= n) &
(Ek (k + m <= n) & $FactorEq(i, j + k, m))";
3. The predicate Palindrome takes 2 parameters i,n and evaluates to true if the length-
n factor of r starting at index i is a palindrome.
def Palindrome "?msd_pell Aj,k ((k < n) & (j + k + 1 = n)) =>
(R[i + k] = R[i + j])";
By Theorem 4.7, for any finite word to be rich, it is sufficient to check if all its prefixes
have a unioccurrent palindromic suffix. We use this property to construct the predicate
RichFactor which takes two parameters i,n, and evaluates to true if the length-n factor
of r starting at index i is rich. Figure 4.2 shows the significance of the variables in this
predicate.
def RichFactor "?msd_pell
Am ((m >= 1) & (m <= n)) =>
(Ej (i <= j) & (j < i + m) &
$Palindrome(j, i + m - j) &
~$Occurs(j, i, i + m - j, m - 1))";
32

|     | Figure | 4.2: | Significance |     | of i,j,m,n | in  | the predicate | RichFactor. |
| --- | ------ | ---- | ------------ | --- | ---------- | --- | ------------- | ----------- |
Now, we simply check that all prefixes of r are rich to show that the infinite word r is
rich. The following predicate, R_Is_Rich evaluates to true, which completes the proof.
| eval  | R_Is_Rich   |     | "?msd_pell |          | An $RichFactor(0, |          |     | n)"; |
| ----- | ----------- | --- | ---------- | -------- | ----------------- | -------- | --- | ---- |
| 4.2.3 | Determining |     | the        | Critical |                   | Exponent |     |      |
First, we observe that the critical exponent of r is < 3. This can be checked in Walnut
| with the | following    | command. |            |       |      |       |           |      |
| -------- | ------------ | -------- | ---------- | ----- | ---- | ----- | --------- | ---- |
| eval     | CheckCritExp |          | "?msd_pell |       | ~(E  | i, p  | (p >=     | 1) & |
|          | Aj (j        | < 2*p)   | =>         | R[i + | j] = | R[i + | j + p])"; |      |
Next, we compute the periods p such that a repetition with exponent ≥ 5/2 and period
p occurs in r. The language accepted by the produced automaton is 0∗1100∗, which is the
Pell-base representation of numbers of the form P +P , for t ≥ 3.
|      |                |      |         |            |     |        | t t−1 |           |
| ---- | -------------- | ---- | ------- | ---------- | --- | ------ | ----- | --------- |
| eval | HighPowPeriods |      |         | "?msd_pell |     | (p >=  | 1) &  |           |
|      | (Ei Aj         | (2*j | <= 3*p) | =>         | R[i | + j] = | R[i + | j + p])"; |
Next, we compute pairs of integers (n,p) such that r has a factor of length n+p with
period p, and this factor cannot be extended to a longer factor beginning at the same
| position, | of length   | n+p+1 |            | with the | same  | period | p.    |     |
| --------- | ----------- | ----- | ---------- | -------- | ----- | ------ | ----- | --- |
| def       | MaximalReps |       | "?msd_pell |          | Ei    |        |       |     |
|           | (Aj (j      | < n)  | => R[i     | + j]     | = R[i | + j    | + p]) | &   |
|           | (R[i +      | n] != | R[i        | + n +    | p])"; |        |       |     |
33

Finally, we compute the pairs (n,p) where p matches the regular expression 0∗1100∗ in
the Pell-base representation, and n+p is the maximum possible length of any factor with
period p.
| eval | HighestPowersR      | "?msd_pell |                  |               |                 |
| ---- | ------------------- | ---------- | ---------------- | ------------- | --------------- |
|      | $HighPowPeriods(p)  |            | &                |               |                 |
|      | $MaximalReps(n,     | p)         | &                |               |                 |
|      | (Am $MaximalReps(m, |            | p) => m          | <= n)";       |                 |
|      | Figure 4.3:         | Pairs      | (n,p) satisfying | the predicate | HighestPowersR. |
Figure 4.3 shows the automaton produced by the predicate HighestPowersR. It accepts
| pairs (n,p) | of the following | forms:                     |                                            |     |     |
| ----------- | ---------------- | -------------------------- | ------------------------------------------ | --- | --- |
|             |                  | (cid:18) (cid:19)∗(cid:18) | (cid:19)(cid:18) (cid:19)(cid:18) (cid:19) |     |     |
|             |                  | 0                          | 2 0 1                                      |     |     |
, (4.8)
|     |     | 0                          | 1 1 0                                              |                                           |                   |
| --- | --- | -------------------------- | -------------------------------------------------- | ----------------------------------------- | ----------------- |
|     |     | (cid:18) (cid:19)∗(cid:18) | (cid:19)(cid:18) (cid:19)(cid:18) (cid:19)(cid:18) | (cid:19)(cid:26)(cid:18) (cid:19)(cid:18) | (cid:19)(cid:27)∗ |
|     |     | 0                          | 2 0 2                                              | 0 2 0                                     |                   |
, or (4.9)
|     |     | 0                          | 1 1 0                                              | 0 0 0                                     |                                    |
| --- | --- | -------------------------- | -------------------------------------------------- | ----------------------------------------- | ---------------------------------- |
|     |     | (cid:18) (cid:19)∗(cid:18) | (cid:19)(cid:18) (cid:19)(cid:18) (cid:19)(cid:18) | (cid:19)(cid:26)(cid:18) (cid:19)(cid:18) | (cid:19)(cid:27)∗(cid:18) (cid:19) |
|     |     | 0                          | 2 0 2                                              | 0 2 0                                     | 1                                  |
. (4.10)
|     |     | 0   | 1 1 0 | 0 0 0 | 0   |
| --- | --- | --- | ----- | ----- | --- |
Here, the length of the words is n+p and the period is p. Equation (4.8) corresponds
| to n = | (201) = 11 | and p = (110) | = 7. Thus | we have   |     |
| ------ | ---------- | ------------- | --------- | --------- | --- |
|        | P          |               | P         |           |     |
|        |            |               | n+p       | 18        |     |
|        |            |               | e =       | = ≈ 2.57. |     |
|        |            |               | p         | 7         |     |
34

| Equation | (4.9) | corresponds |     | to  |     |     |     |     |     |     |
| -------- | ----- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:88)
|     |     |     |     | n = | 2P  | = P  | −1, p = | P +P    | .   |     |
| --- | --- | --- | --- | --- | --- | ---- | ------- | ------- | --- | --- |
|     |     |     |     |     | 2i  | 2k+1 |         | 2k 2k−1 |     |     |
1≤i≤k
| Equation | (4.10) | corresponds |     |     | to  |     |     |     |     |     |
| -------- | ------ | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:88)
|     |     |     | n = | 1+  | 2P   | = P | −1, p | = P  | +P . |     |
| --- | --- | --- | --- | --- | ---- | --- | ----- | ---- | ---- | --- |
|     |     |     |     |     | 2i+1 |     | 2k+2  | 2k+1 | 2k   |     |
1≤i≤k
Putting m = 2k−1 for Equation (4.9), and m = 2k for Equation (4.10), we notice that
| the expressions |     | for | n and | p coincide. |     |     |       |     |     |     |
| --------------- | --- | --- | ----- | ----------- | --- | --- | ----- | --- | --- | --- |
|                 |     |     |       |             | P   | +P  | +P    | −1  |     |     |
|                 |     |     |       |             |     | m+2 | m+1 m |     |     |     |
e =
P +P
|     |     |     |     |     |      |     | m+1 m |     |     |     |
| --- | --- | --- | --- | --- | ---- | --- | ----- | --- | --- | --- |
|     |     |     |     |     |      | P   | −1    |     |     |     |
|     |     |     |     |     | = 2+ | m+1 | .     |     |     |     |
|     |     |     |     |     |      | P   | +P    |     |     |     |
|     |     |     |     |     |      | m+1 | m     |     |     |     |
√
Since Pell numbers are the convergents of 2 − 1, and the ratio P /P converges to
| √    |         |     |      |     |      |          |      |     | m+1 m |     |
| ---- | ------- | --- | ---- | --- | ---- | -------- | ---- | --- | ----- | --- |
| 2+1, | we have |     | that |     |      |          |      |     |       |     |
|      |         |     |      |     |      | P        | −1   |     |       |     |
|      |         |     |      | e   | = 2+ | m+1      |      |     |       |     |
|      |         |     |      |     | P    | +P       |      |     |       |     |
|      |         |     |      |     | √m+1 |          | m    |     |       |     |
|      |         |     |      |     |      | 2+1+1/P2 | −1/P |     |       |     |
m
|     |     |     |     |     | < 2+ | √   | m   | .   |     | (4.11) |
| --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | ------ |
2+2−1/P2
m
√
Form ≥ 4, asm → ∞, thevalueinEquation(4.11)isincreasing, andtendsto2+ 2/2.
√
Thus, the critical exponent of the word r is 2+ 2/2. All Walnut commands for verifying
richness and computing the critical exponent are available on GitHub.
In [5], we conjectured using computational evidence that the word r achieves the repe-
tition threshold for rich words over the binary alphabet. Very recently, Rampersad et al.
√
[45] proved our conjecture by giving a lower bound of 2+ 2/2 on the repetition threshold.
We leave it as an open problem to determine the exact value of the threshold for larger
| alphabets | and      | construct |        | candidate | words | that | achieve  | the same.   |     |     |
| --------- | -------- | --------- | ------ | --------- | ----- | ---- | -------- | ----------- | --- | --- |
| 4.3       | Infinite |           | Binary |           | Words |      | Avoiding | Antisquares |     |     |
In this section, we explore another application of our work to pattern avoidance. We con-
struct an infinite binary word with critical exponent = 2+φ, which avoids all antisquares
35

other than 01 and 10. Here φ is the golden ratio. We also claim that this is the mini-
mum possible critical exponent that can be achieved by any infinite binary word with this
property.
An antisquare is defined as a finite word w = xx(cid:48) where x(cid:48) is the binary complement of
x. For example, 00101101 is an antisquare since 1101 is the binary complement of 0010.
Naturally, studying antisquare avoidance is meaningful only for the binary alphabet.
| 4.3.1 Construction |           | of the | Candidate       | Word                |
| ------------------ | --------- | ------ | --------------- | ------------------- |
| Consider the       | morphisms | below: |                 |                     |
|                    |           | ϕ:     | 0 (cid:55)→ 001 | τ: 0 (cid:55)→ 0001 |
|                    |           |        | 1 (cid:55)→ 01  | 1 (cid:55)→ 01.     |
We claim that the infinite word w = τ(ϕω(0)) does not have antisquares other than 01
and 10, and has the critical exponent 2+φ. To prove this, we follow an approach similar to
that in Section 4.2. First, we build the DFAO producing this word (see Figure 4.4). Then,
we show that the word avoids all antisquares other than 01 and 10 and also compute its
critical exponent. Let f and g be the morphisms associated with this automaton. Then
g(fω(0)) denotes the infinite word produced. These morphisms are defined as follows:
|     |     | f:  | 0 (cid:55)→ 01 | g: 0 (cid:55)→ 0 |
| --- | --- | --- | -------------- | ---------------- |
|     |     |     | 1 (cid:55)→ 2  | 1 (cid:55)→ 0    |
|     |     |     | 2 (cid:55)→ 34 | 2 (cid:55)→ 0    |
|     |     |     | 3 (cid:55)→ 56 | 3 (cid:55)→ 1    |
|     |     |     | 4 (cid:55)→ 3  | 4 (cid:55)→ 0    |
|     |     |     | 5 (cid:55)→ 27 | 5 (cid:55)→ 0    |
|     |     |     | 6 (cid:55)→ 8  | 6 (cid:55)→ 0    |
|     |     |     | 7 (cid:55)→ 5  | 7 (cid:55)→ 1    |
|     |     |     | 8 (cid:55)→ 9a | 8 (cid:55)→ 0    |
|     |     |     | 9 (cid:55)→ 81 | 9 (cid:55)→ 0    |
|     |     |     | a (cid:55)→ 2, | a (cid:55)→ 1.   |
Before we proceed, we show that the set of morphisms (ϕ,τ) produce the same word
| as that produced | by (f,g). | First,         | we need a | lemma.       |
| ---------------- | --------- | -------------- | --------- | ------------ |
| Lemma 4.8.       | For all   | n ≥ 0, we have | g(f2n(8)) | = g(f2n(0)). |
36

Figure 4.4: DFAO computing the infinite word w avoiding antisquares.
Proof. We prove this by induction on n. For the base case, we have g(8) = g(0) = 0.
Assume that the hypothesis is true for all k ≤ n. Consider the inductive step:
| g(f2n+2(8)) | g(f2n+1(9))g(f2n+1(a)) |     |     |     |     |     |     |
| ----------- | ---------------------- | --- | --- | --- | --- | --- | --- |
=
= g(f2n+1(9))g(f2n(2))
= g(f2n(8))g(f2n(1))g(f2n(2))
|     | = g(f2n(0))g(f2n(1))g(f2n(2)) |     |     |     | (using induction | hypothesis) |     |
| --- | ----------------------------- | --- | --- | --- | ---------------- | ----------- | --- |
= g(f2n+1(0))g(f2n+1(1))
= g(f2n+2(0)).
| Lemma 4.9. | Given | the definitions  | of f and | g above,            | we have |     |        |
| ---------- | ----- | ---------------- | -------- | ------------------- | ------- | --- | ------ |
|            |       | g(fn(1))g(fn(2)) |          | = g(fn(5))g(fn(6)), |         |     | (4.12) |
|            |       | g(fn(6))g(fn(3)) |          | = g(fn(9))g(fn(a)). |         |     | (4.13) |
Proof. We prove this by a simultaneous induction on n. For n = 0 and n = 1, we have the
37

| following | base cases. |                |          |                  |        |     |     |
| --------- | ----------- | -------------- | -------- | ---------------- | ------ | --- | --- |
|           |             |                | g(1)g(2) | = g(5)g(6)       | = 00,  |     |     |
|           |             | g(f(1))g(f(2)) |          | = g(f(5))g(f(6)) | = 010, |     |     |
|           |             |                | g(6)g(3) | = g(9)g(a)       | = 01,  |     |     |
|           |             | g(f(6))g(f(3)) |          | = g(f(9))g(f(a)) | = 000. |     |     |
Assume that the hypothesis is true for all k ≤ n. Consider the inductive steps:
| g(fn+1(1))g(fn+1(2)) |     | = g(fn(234)) |     |     |     |     |     |
| -------------------- | --- | ------------ | --- | --- | --- | --- | --- |
g(fn(2))g(fn−1(563))
=
= g(fn(2))g(fn(7))g(fn−1(63))
g(fn(2))g(fn(7))g(fn−1(9a))
|     |     | =   |     |     | using induction | hypothesis |     |
| --- | --- | --- | --- | --- | --------------- | ---------- | --- |
= g(fn(2))g(fn(7))g(fn(8))
g(fn(27))g(fn(8))
=
= g(fn+1(5))g(fn+1(6)).
| g(fn+1(6))g(fn+1(3)) |     |     | g(fn(856)) |     |     |     |     |
| -------------------- | --- | --- | ---------- | --- | --- | --- | --- |
=
= g(fn(8))g(fn(5))g(fn(6))
g(fn(8))g(fn(1))g(fn(2))
|     |     | =   |     |     | using induction | hypothesis |     |
| --- | --- | --- | --- | --- | --------------- | ---------- | --- |
= g(fn+1(9))g(fn(2))
g(fn+1(9))g(fn+1(a)).
=
| Theorem    | 4.10. The | word     | w = τ(ϕω(0)) | = g(fω(0)).               |     |     |        |
| ---------- | --------- | -------- | ------------ | ------------------------- | --- | --- | ------ |
| Proof. For | n > 0,    | we claim | that         |                           |     |     |        |
|            |           | τ(ϕn(0)) |              | = g(f2n+1(0))g(f2n+1(5)), |     |     | (4.14) |
|            |           | τ(ϕn(1)) |              | = g(f2n−2(0))g(f2n+1(5)). |     |     |        |
The proof is again by a simultaneous induction on n. The base case for n = 1 can be
checked by hand. Assume that the hypothesis is true for all k ≤ n. For the inductive step,
38

we have the first statement of the claim,
τ(ϕn+1(0)) = τ(ϕn(001))
= g(f2n+1(05))2g(f2n−2(0))g(f2n+1(5))
= g(f2n(0127))2g(f2n−2(0))g(f2n(27))
= g(f2n−1(012345))2g(f2n−2(0))g(f2n−1(345))
= g(f2n−2(0123456327))g(f2n−2(0123456327))g(f2n−2(0))g(f2n−2(56327))
= g(f2n−2(0123456327))g(f2n−2(8563459a27))g(f2n−2(8))g(f2n−2(56327)).
Using Lemmas 4.8 and 4.9, we get
τ(ϕn+1(0)) = g(f2n−2(0123456327856))g(f2n−2(3459a27856327))
= g(f2n−1(01234563))g(f2n−1(27856345))
= g(f2n(01234))g(f2n(56327))
= g(f2n+1(012))g(f2n+1(345))
= g(f2n+2(01))g(f2n+2(27))
= g(f2n+3(0))g(f2n+3(5)).
For the inductive step on the second statement of the claim, we have
τ(ϕn+1(1)) = τ(ϕn(01))
= g(f2n+1(0))g(f2n+1(5))g(f2n−2(0))g(f2n+1(5))
= g(f2n(0))g(f2n(1))g(f2n+1(5))g(f2n−2(0))g(f2n+1(5))
= g(f2n(0))g(f2n−2(34))g(f2n−2(56327))g(f2n−2(0))g(f2n−2(56327))
= g(f2n(0))g(f2n−2(3456327056327)).
Using Lemmas 4.8 and 4.9, we get
τ(ϕn+1(1)) = g(f2n(0))g(f2n−2(3459a27856327))
= g(f2n(0))g(f2n−1(27856345))
= g(f2n(0))g(f2n(56327))
= g(f2n(0))g(f2n+1(345))
= g(f2n(0))g(f2n+2(27))
= g(f2n(0))g(f2n+3(5)).
Now we let n → ∞ in Equation (4.14) to get τ(ϕω(0)) = g(fω(0)).
39

| 4.3.2 | Absence | of  | Antisquares |     | and | the | Critical | Exponent |     |
| ----- | ------- | --- | ----------- | --- | --- | --- | -------- | -------- | --- |
We now prove that the word w does not contain antisquares other than 01 and 10, and
has the critical exponent 2+φ. In the commands below, FASQ denotes the automaton in
Figure 4.4.
| eval | AntisqLengths |      | "?msd_fib   |     | Ei     |        |       |        |     |
| ---- | ------------- | ---- | ----------- | --- | ------ | ------ | ----- | ------ | --- |
|      | (p >=         | 1) & |             |     |        |        |       |        |     |
|      | (Aj (j        | < p) | => ~(FASQ[i |     | + j] = | FASQ[i | + j + | p]))"; |     |
The predicate AntisqLengths produces an automaton accepting only 1 as the input. This
shows that only antisquares of length 2 are present in the word, and they are 01 and 10.
We now compute the periods that are associated with factors that have exponent >= 3.
| eval | HighPowPeriods |         | "?msd_fib |     | Ei     |        |     |         |     |
| ---- | -------------- | ------- | --------- | --- | ------ | ------ | --- | ------- | --- |
|      | (p >=          | 1) &    |           |     |        |        |     |         |     |
|      | (Aj (j         | <= 2*p) | => FASQ[i |     | + j] = | FASQ[i | + j | + p])"; |     |
Figure 4.5: Periods associated with cubes and higher powers in w.
The predicate above produces the automaton in Figure 4.5, which shows that these
periods are of the form 0*10010* in Fibonacci representation. Next, we compute the pairs
(n,p) such that w contains a factor of length n + p with period p of the form 0*10010*
| and n+p | is the          | longest | length of   | any   | factor with     | this | period.    |      |         |
| ------- | --------------- | ------- | ----------- | ----- | --------------- | ---- | ---------- | ---- | ------- |
| reg     | Pows msd_fib    |         | "0*10010*"; |       |                 |      |            |      |         |
| def     | MaximalReps     |         | "?msd_fib   | Ei    |                 |      |            |      |         |
|         | (Aj (j          | < n)    | => FASQ[i   | +     | j] = FASQ[i     |      | + j + p])  | &    |         |
|         | (FASQ[i         | + n]    | != FASQ[i   | +     | n + p])";       |      |            |      |         |
| eval    | HighestPowersW  |         | "?msd_fib   |       | (p >=           | 1)   | & $Pows(p) | &    |         |
|         | $MaximalReps(n, |         | p)          | & (Am | $MaximalReps(m, |      | p)         | => m | <= n)"; |
40

Figure 4.6: Pairs (n,p) accepted by the predicate HighestPowersW.
The automaton produced by the predicate HighestPowersW is given in Figure 4.6.
| The larger | pairs | (n,p) | accepted | by  | this automaton |     | have the | form |     |
| ---------- | ----- | ----- | -------- | --- | -------------- | --- | -------- | ---- | --- |
(cid:18) (cid:19)∗(cid:18) (cid:19)(cid:18) (cid:19)(cid:18) (cid:19)(cid:18) (cid:19)(cid:18) (cid:19)(cid:18) (cid:19)(cid:26)(cid:18) (cid:19)(cid:18) (cid:19)(cid:27)∗(cid:18) (cid:19)(cid:26) (cid:18) (cid:19)(cid:27)(cid:18) (cid:19)
|     | 0   | 1 0 | 0 0 | 1   | 0   | 1   | 0 0 | 1         | 0   |
| --- | --- | --- | --- | --- | --- | --- | --- | --------- | --- |
|     |     |     |     |     |     |     |     | (cid:15), | .   |
|     | 0   | 0 0 | 1 0 | 0   | 1   | 0   | 0 0 | 0         | 0   |
From this format, we can deduce the following values for n and p. Consider the Fibonacci
numbers denoted by F , where F = 0,F = 1, and F = F +F for k ≥ 2.
|         |           | k   | 0    |     | 1   |        | k k−1 | k−2  |     |
| ------- | --------- | --- | ---- | --- | --- | ------ | ----- | ---- | --- |
| We have | two cases | for | n,   |     |     |        |       |      |     |
|         |           | n = | F +F |     | +F  | +...+F | +F ,  | or   |     |
|         |           |     | k+2  | k−2 | k−4 |        | 7 5   |      |     |
|         |           | n = | F +F |     | +F  | +...+F | +F    | +F . |     |
|         |           |     | k+2  | k−2 | k−4 |        | 8 6   | 3    |     |
41

Both these expressions sum up to 2F −3. We have p = 2F . Thus, the exponent is
k+1 k−1
|     |     | n+p | 2F  | +2F −3 |        |
| --- | --- | --- | --- | ------ | ------ |
|     |     |     | k+1 | k−1    |        |
|     |     |     | =   |        | (4.15) |
|     |     | p   |     | 2F     |        |
k−1
|     |     |     | 2F +4F | −3  |        |
| --- | --- | --- | ------ | --- | ------ |
|     |     |     | k      | k−1 |        |
|     |     |     | =      |     | (4.16) |
2F
k−1
|     |     |     | 2F  | −3  |     |
| --- | --- | --- | --- | --- | --- |
k
|     |     |     | = 2+ | .   | (4.17) |
| --- | --- | --- | ---- | --- | ------ |
2F
k−1
Dividing the numerator and denominator in Equation (4.17) by 2F and taking the limit
k−1
k → ∞, we see that the critical exponent is 2+φ, since the ratio of consecutive Fibonacci
| numbers | converges to | φ.       |       |     |     |
| ------- | ------------ | -------- | ----- | --- | --- |
| 4.4     | Properties   | of Lucas | Words |     |     |
In [3], the authors introduced what they called periodic words (or LLP-words) connected
with the Lucas numbers and investigated their properties. In this section, we show how
our decision procedure lets us study the same properties purely by machine computation.
Analogous to the definition of Fibonacci numbers, the Lucas numbers are given by L =
0
2, L = 1, and L = L +L for n ≥ 2. Similarly, analogous to the infinite Fibonacci
| 1   | n   | n−1 n−2 |     |     |     |
| --- | --- | ------- | --- | --- | --- |
word, the infinite Lucas word u is given by the limit of u at n → ∞, where u = 10,
n 0
u = 1, and u = u u for n ≥ 2. The combinatorial properties of the Fibonacci and
| 1   | n n−1 | n−2 |     |     |     |
| --- | ----- | --- | --- | --- | --- |
Lucas infinite words are of great interest in mathematics and physics, including topics like
number theory, fractal geometry, cryptography, and quasicrystals. For details, we refer to
| Lothaire | and Pirillo | [34, 43]. |     |     |     |
| -------- | ----------- | --------- | --- | --- | --- |
Theorem 4.11. ([3, Theorem 3]) The infinite Lucas word u and the finite Lucas words
| u satisfy | the following | properties. |     |     |     |
| --------- | ------------- | ----------- | --- | --- | --- |
n
| 1. The | words 1111 | and 00 are | not subwords | of u. |     |
| ------ | ---------- | ---------- | ------------ | ----- | --- |
2. For all n > 1, if ab are the last two symbols of u , then ab = 10 if n is even, and
n
| ab     | = 01 if n is | odd.  |     |     |     |
| ------ | ------------ | ----- | --- | --- | --- |
| 3. For | all n, |u |  | = L . |     |     |     |
|        | n            | n     |     |     |     |
The authors also state the hypothesis that the infinite Lucas word is aperiodic. We
prove statements 1 and 2 in Theorem 4.11 along with this hypothesis purely mechanically
42

using our decision procedure. To enable working in Walnut, we begin by constructing an
automaton that produces the Lucas word. Since the recurrence relation associated with
Lucas numbers is the same as Fibonacci numbers, the infinite Lucas word is Fibonacci-
automatic, thatis, thecorrespondingDFAOreadsinasinputanintegerN intheFibonacci
numeration system and outputs the symbol u[N]. Figure 4.7 shows the DFAO producing
h(gω(0)),
| u = | where morphisms | g and h           | are defined | as follows:          |
| --- | --------------- | ----------------- | ----------- | -------------------- |
|     |                 | g: 0 (cid:55)→ 01 | h:          | 0 (cid:55)→ 1        |
|     |                 | 1 (cid:55)→ 2     |             | 1 (cid:55)→ 1        |
|     |                 | 2 (cid:55)→ 43    |             | 2 (cid:55)→ 0        |
|     |                 | 3 (cid:55)→ 0     |             | 3 (cid:55)→ 1        |
|     |                 | 4 (cid:55)→ 65    |             | 4 (cid:55)→ 1        |
|     |                 | 5 (cid:55)→ 4     |             | 5 (cid:55)→ 0        |
|     |                 | 6 (cid:55)→ 87    |             | 6 (cid:55)→ 1        |
|     |                 | 7 (cid:55)→ 8     |             | 7 (cid:55)→ 0        |
|     |                 | 8 (cid:55)→ 29    |             | 8 (cid:55)→ 1        |
|     |                 | 9 (cid:55)→ 6,    |             | 9 (cid:55)→ 1.       |
|     | Figure 4.7:     | DFAO computing    | the         | infinite Lucas word. |
In the following Walnut commands, LUCAS denotes the automaton in Figure 4.7. The
hypothesis about the infinite Lucas word being aperiodic can be proved with a simple
43

predicate that negates the existence of any pair of integers n ≥ 0,p ≥ 1 such that u[i] =
u[i+p] for all i ≥ n. In other words, the predicate asserts that u is not ultimately periodic,
and hence, aperiodic. It produces the true automaton, showing that u is indeed aperiodic.
| eval | LucasAperiodic |        |     | "?msd_fib |        |              |                  |     |     |
| ---- | -------------- | ------ | --- | --------- | ------ | ------------ | ---------------- | --- | --- |
|      | ~En,p          | (p>=1) |     | & (Ai     | (i>=n) | => (LUCAS[i] | = LUCAS[i+p]))"; |     |     |
Next, we show that 1111 and 00 are not subwords of u. Both the following commands
| produce | a true        | automaton, |           | proving           | the | statement.  |                   |     |     |
| ------- | ------------- | ---------- | --------- | ----------------- | --- | ----------- | ----------------- | --- | --- |
| eval    | AbsetZero2    |            | "?msd_fib |                   | ~Ei | LUCAS[i]=@0 | & LUCAS[i+1]=@0"; |     |     |
| eval    | AbsentOne4    |            | "?msd_fib |                   | ~Ei |             |                   |     |     |
|         | LUCAS[i]=@1   |            | &         | LUCAS[i+1]=@1     |     | &           |                   |     |     |
|         | LUCAS[i+2]=@1 |            |           | & LUCAS[i+3]=@1"; |     |             |                   |     |     |
To prove statement 2 of Theorem 4.11, we use the fact that |u | = L . Notice that
n n
Lucas numbers L are related to Fibonacci numbers F , and the following relation between
|      |           | n   |     |     |     |         | n   |     |     |
| ---- | --------- | --- | --- | --- | --- | ------- | --- | --- | --- |
| them | is known. |     |     |     |     |         |     |     |     |
|      |           |     |     |     | L   | = F +F  |     |     |     |
|      |           |     |     |     | n   | n−1 n+1 |     |     |     |
The Fibonacci numeration system uses F as the least significant value, so we prove
2
the statement for L separately, and for L ,n ≥ 3 together. For even n ≥ 3, L is of the
|     |     |     | 2   |     |     | n   |     |     | n   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
form 1010(00)∗ in the Fibonacci numeration system, while for odd n ≥ 3, it is of the form
101(00)∗.
First, we define these two regular expressions to denote L for even and odd n.
n
| reg | LnEven | msd_fib |     | "0*1010(00)*"; |     |     |     |     |     |
| --- | ------ | ------- | --- | -------------- | --- | --- | --- | --- | --- |
| reg | LnOdd  | msd_fib |     | "0*101(00)*";  |     |     |     |     |     |
Next, we use the command below to assert the required statement, which produces the
| true automaton, |             | and | hence, | proves         | the | result.             |     |     |     |
| --------------- | ----------- | --- | ------ | -------------- | --- | ------------------- | --- | --- | --- |
| eval            | Alternate01 |     |        | "?msd_fib      | An  |                     |     |     |     |
|                 | ($LnEven(n) |     | =>     | (LUCAS[n-2]=@1 |     | & LUCAS[n-1]=@0))   |     | &   |     |
|                 | ($LnOdd(n)  |     | =>     | (LUCAS[n-2]=@0 |     | & LUCAS[n-1]=@1))"; |     |     |     |
44

| Chapter |          | 5            |     |         |     |     |
| ------- | -------- | ------------ | --- | ------- | --- | --- |
| Open    | Problems |              |     |         |     |     |
| 5.1     | Stronger | Decidability |     | Results |     |     |
We can decide any first-order predicate concerning addition, comparison, and indexing into
an Ostrowski-automatic word using our procedure. However, these decision procedures
work for a predicate only if all sequences in the predicate are automatic in the same
numeration system. We also propose that stronger decidability results are obtainable.
In [51], the authors showed that for standard base-k automatic sequences, the critical
exponent is always either a rational number or infinite, and its value is computable. A
similar result for Ostrowski-automatic sequences should be obtainable, as suggested by
| several | examples in  | Chapter | 4.           |     |     |     |
| ------- | ------------ | ------- | ------------ | --- | --- | --- |
| 5.1.1   | The Language |         | of Quotients |     |     |     |
Consider an Ostrowski numeration system based on the irrational number α. Given a
finite word w ∈ (Σ2)∗, the projections π (w) for i = 1,2 are defined onto the ith coordinate.
|     |     | α   |     | i   |     |     |
| --- | --- | --- | --- | --- | --- | --- |
For example, consider the pair of integers (6,3), which has the following 2-dimensional
| representation | in the | Fibonacci | base: |     |     |     |
| -------------- | ------ | --------- | ----- | --- | --- | --- |
x = [1,0][0,1][0,0][1,0].
Here, π (x) = 1001 and π (x) = 0101. Note that [π (x)] = 6 and [π (x)] = 3. For a
|             | 1      |                   | 2            |              | 1 α | 2 α |
| ----------- | ------ | ----------------- | ------------ | ------------ | --- | --- |
| finite word | w with | [π (w)] (cid:54)= | 0, we define | the quotient | as  |     |
2 α
[π (w)]
|     |     |     |     | 1     | α   |     |
| --- | --- | --- | --- | ----- | --- | --- |
|     |     |     | quo | (w) = | .   |     |
α
[π (w)]
|     |     |     |     | 2   | α   |     |
| --- | --- | --- | --- | --- | --- | --- |
45

In [51, Section 4], the authors showed that for a standard base-k number system, there
exists an algorithm that, given a DFA accepting L ⊆ (Σ2)∗, will compute γ = supquo (L).
k k
They also introduce the idea of a special point. We present an equivalent definition with
| respect  | to the    | Fibonacci |              | number      | system.       |            |         |                |       |
| -------- | --------- | --------- | ------------ | ----------- | ------------- | ---------- | ------- | -------------- | ----- |
| Let      | L ⊆       | ({0,1}2)∗ | be           | a language. | We            | define     | the     | set            |       |
|          |           | S         | = {(x,y)     |             | : x = [π (w)] | ,y         | = [π    | (w)] for all w | ∈ L}. |
|          |           |           |              |             | 1             | F          |         | 2 F            |       |
| Then the | language  |           | of quotients |             | over L        | is defined | as      | follows:       |       |
|          |           |           |              |             |               | (cid:110)x |         | (cid:111)      |       |
|          |           |           |              |             | quo (L)       | =          | : (x,y) | ∈ S .          |       |
|          |           |           |              |             | F             | y          |         |                |       |
| 5.1.2    | Computing |           |              | the         | Largest       | Special    |         | Point          |       |
First, we define a special point in the Fibonacci number system for a language, analogous
to the definition given by Schaeffer and Shallit in [51] for base-k number systems.
(Σ2)∗
Definition 5.1. Let L ⊆ be a language. We say a real number β is a special point
2
of quo (L) if there exists an infinite sequence (x ) of distinct words of L such that
j j≥1
F
| lim | quo | (x ) = | β.  |     |     |     |     |     |     |
| --- | --- | ------ | --- | --- | --- | --- | --- | --- | --- |
| j→∞ |     | j      |     |     |     |     |     |     |     |
F
Note that every infinite language L has a special point, and indeed, the largest special
point. SchaefferandShallitshowedthatwhentheintegervaluesareexpressedinastandard
base-k number system, then the largest special point is computable. In fact, they proved
something more general, that the largest special point is computable if the integer values
are expressed as a sum of the powers of a constant. We extend this idea to the Fibonacci
number system. The irrational number associated with this system is φ − 1, and the
corresponding alphabet is {0,1}. Consider a finite word z ∈ {0,1}∗ in the Fibonacci
representation. We can express [z] as the sum of a finite set of Fibonacci numbers. Let
F
(cid:80)
[z] = a F , where a ∈ {0,1} and the F are the Fibonacci numbers. We define a
| F   | 2≤i≤k | i   | i   | i   |     |     | i   |     |     |
| --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
N R
| function | f : | →   | such | that |     |     |     |     |     |
| -------- | --- | --- | ---- | ---- | --- | --- | --- | --- | --- |
1 (cid:88)
|     |     |     |     |     | f([z] | ) = √ |     | a φi. |     |
| --- | --- | --- | --- | --- | ----- | ----- | --- | ----- | --- |
|     |     |     |     |     | F     |       |     | i     |     |
5
2≤i≤k
Note that f([z] ) is a real-valued approximation for the integer [z] since we have that
|     |     | F   |     |     |     |     |     |     | F   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1
(cid:88)
|     |     |     |     | [z] | = √ |     | a (φi −(1−φ)i). |     |     |
| --- | --- | --- | --- | --- | --- | --- | --------------- | --- | --- |
|     |     |     |     |     | F   |     | i               |     |     |
5
2≤i≤k
46

We now define another set and the corresponding set of quotients as follows:
S(cid:48)
|     |     |     | =     | {(u,v)     | : u   | = f(x),v    | =   | f(y) | for all (x,y) | ∈   | S}, | (5.1) |
| --- | --- | --- | ----- | ---------- | ----- | ----------- | --- | ---- | ------------- | --- | --- | ----- |
|     |     |     |       | (cid:110)x |       | (cid:111)   |     |      |               |     |     |       |
|     |     | quo | (L) = | :          | (x,y) | ∈ S(cid:48) | .   |      |               |     |     | (5.2) |
φ
y
| Lemma | 5.1. | Let w | ∈ {0,1}∗ | be  | a word. | Then |     |     |     |     |     |     |
| ----- | ---- | ----- | -------- | --- | ------- | ---- | --- | --- | --- | --- | --- | --- |
1
|     |     |     |     |     | |[w] | −f([w] | )|  | ≤ √ | .   |     |     |     |
| --- | --- | --- | --- | --- | ---- | ------ | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     | F    |        | F   |     |     |     |     |     |
5
(cid:80)
| Proof. Let | [w] | =   |       | a F , where |     | a ∈ {0,1}. |     | We have | that |     |     |     |
| ---------- | --- | --- | ----- | ----------- | --- | ---------- | --- | ------- | ---- | --- | --- | --- |
|            |     | F   | 2≤i≤k | i i         |     | i          |     |         |      |     |     |     |
1
(cid:88)
|     |     |     | [w] | = √ |     | a (φi | −(1−φ)i) |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ----- | -------- | --- | --- | --- | --- | --- |
|     |     |     |     | F   |     | i     |          |     |     |     |     |     |
5
2≤i≤k
|     |     |     |     |         | 1 (cid:88) |      | 1        | (cid:88)  |          |     |     |     |
| --- | --- | --- | --- | ------- | ---------- | ---- | -------- | --------- | -------- | --- | --- | --- |
|     |     |     |     | = √     |            | a φi | − √      |           | a (1−φ)i |     |     |     |
|     |     |     |     |         |            | i    |          |           | i        |     |     |     |
|     |     |     |     |         | 5          |      |          | 5         |          |     |     |     |
|     |     |     |     |         | 2≤i≤k      |      |          | 2≤i≤k     |          |     |     |     |
|     |     |     |     |         |            | 1    | (cid:88) |           |          |     |     |     |
|     |     |     |     | = f([w] |            | )− √ |          | a (1−φ)i. |          |     |     |     |
|     |     |     |     |         | F          |      |          | i         |          |     |     |     |
5
2≤i≤k
| Therefore, | we  | have that |     |     |     |     |            |     |     |          |     |     |
| ---------- | --- | --------- | --- | --- | --- | --- | ---------- | --- | --- | -------- | --- | --- |
|            |     |           |     |     |     |     | (cid:12)   |     |     | (cid:12) |     |     |
|            |     |           |     |     |     |     | (cid:12) 1 |     |     | (cid:12) |     |     |
(cid:88)
|     |     |     | |[w] | −f([w] |     | )| = | (cid:12)√  | a   | (1−φ)i(cid:12) |          |     |     |
| --- | --- | --- | ---- | ------ | --- | ---- | ---------- | --- | -------------- | -------- | --- | --- |
|     |     |     |      | F      |     | F    | (cid:12)   |     | i              | (cid:12) |     |     |
|     |     |     |      |        |     |      | (cid:12) 5 |     |                | (cid:12) |     |     |
2≤i≤k
1 (cid:88)
|     |     |     |     |     |     | ≤   | √   | a   | |1−φ|i |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ------ | --- | --- | --- |
i
5
2≤i≤k
1 (cid:88)
|     |     |     |     |     |     |     | √   | |1−φ|i |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- |
≤
5
2≤i≤∞
|     |     |     |     |     |     |     | 1 (cid:18) | (1−φ)2  | (cid:19) |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---------- | ------- | -------- | --- | --- | --- |
|     |     |     |     |     |     | ≤   | √          |         |          |     |     |     |
|     |     |     |     |     |     |     | 5          | 1−|1−φ| |          |     |     |     |
1
|     |     |     |     |     |     | ≤   | √ . |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
5
Foranyw ∈ {0,1}∗, weobservethattheratiooff([w] )and[w] isboundedasfollows:
|     |     |       |     |           |     |        |     |      | F    | F      |     |       |
| --- | --- | ----- | --- | --------- | --- | ------ | --- | ---- | ---- | ------ | --- | ----- |
|     |     | f([w] | )   | [w] ±|[w] |     | −f([w] | )|  |      | |[w] | −f([w] | )|  |       |
|     |     |       | F   | F         | F   |        | F   |      | F    |        | F   |       |
|     |     |       | =   |           |     |        |     | = 1± |      |        | .   | (5.3) |
|     |     | [w]   |     |           | [w] |        |     |      |      | [w]    |     |       |
|     |     |       | F   |           |     | F      |     |      |      | F      |     |       |
47

| Using Lemma | 5.1 | on Equation | (5.3), | we obtain |     |     |     |     |
| ----------- | --- | ----------- | ------ | --------- | --- | --- | --- | --- |
|             |     |             |        | f([w]     | )   |     |     |     |
F
|     |     |     |     | lim | = 1. |     |     | (5.4) |
| --- | --- | --- | --- | --- | ---- | --- | --- | ----- |
[w]
|              |         |               |     | [w]F→∞   | F   |     |     |     |
| ------------ | ------- | ------------- | --- | -------- | --- | --- | --- | --- |
| As a result, | we have | the following |     | theorem. |     |     |     |     |
Theorem 5.2. Let L ⊆ (Σ2)∗ be a language. A real number β is a special point of quo (L)
|             |          |                | 2     |        |      |     |     | F   |
| ----------- | -------- | -------------- | ----- | ------ | ---- | --- | --- | --- |
| if and only | if it is | also a special | point | of quo | (L). |     |     |     |
φ
Proof. Consider the special point β of quo (L). By definition, there exists an infinite
F
sequence of distinct pairs of words (x ,y ) in L, such that lim ([x ] /[y ] ) = β. We
|     |     |     |     | j j j≥1 |     | j→∞ j | F j F |     |
| --- | --- | --- | --- | ------- | --- | ----- | ----- | --- |
now consider the corresponding quotient of the approximated real numbers for [x] and
F
| [y] . We | have, using | Equation | (5.4): |     |     |     |     |     |
| -------- | ----------- | -------- | ------ | --- | --- | --- | --- | --- |
F
|     |     |     |     | f([x ] ) | [x ]     |      |     |     |
| --- | --- | --- | --- | -------- | -------- | ---- | --- | --- |
|     |     |     | lim | j F =    | lim j F  | = β. |     |     |
|     |     |     | j→∞ | f([y ] ) | j→∞ [y ] |      |     |     |
|     |     |     |     | j F      | j F      |      |     |     |
A similar argument in the other direction shows that the special points of both the lan-
| guages quo | (L) and | quo | (L) coincide. |     |     |     |     |     |
| ---------- | ------- | --- | ------------- | --- | --- | --- | --- | --- |
|            | F       | φ   |               |     |     |     |     |     |
Thus, we have shown that the special points of the language quo (L) remain the same
F
if the language is replaced by its real approximation quo (L). The methods of Schaeffer
φ
and Shallit in [51] can now be used to compute the largest special point if the language L
is Fibonacci-automatic, as the values in quo (L) are expressed as a sum of powers of the
φ
constant φ. We leave it as an open problem to determine if the critical exponent is also
computable in the Fibonacci number system and other Ostrowski systems in general.
| 5.2 | General | Implementation |     |     | for an | Irrational | Number |     |
| --- | ------- | -------------- | --- | --- | ------ | ---------- | ------ | --- |
Our implementation in Chapter 3 can only generate automata recognizing the addition
relation for Ostrowski numeration systems based on quadratic irrational numbers. Recall
that this implementation generates an automaton that takes three inputs x,y,z in the cor-
responding Ostrowski numeration system, and accepts if and only if x+y = z. The crucial
problem with a more general implementation is that the continued fraction expansion of
an arbitrary irrational number α may have unbounded partial quotients, and hence, may
| not be ultimately |     | periodic. |     |     |     |     |     |     |
| ----------------- | --- | --------- | --- | --- | --- | --- | --- | --- |
To work around this problem, a 4-input implementation is required such that all the
four inputs: the partial quotients of the continued fraction, x, y, and z are encoded in a
48

common numeration system that the underlying framework understands. For example, if
all the four inputs are encoded in binary and are read in parallel, then we can simulate
the adder given in Figure 2.3 in its entirety without the restriction of α being a quadratic
irrational.
Note that the adder automaton in Figure 2.3 decides a transition only based on how
the difference z −(x +y ) compares to d , the corresponding term in the continued
|     | i−1 | i−1 | i−1 |     | i   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
fraction. To compare the two quantities, the only requirement is that both are expressed in
the same numeration system, hence, in principle, we can encode the four inputs in binary
and replace the transitions in the automaton in Figure 2.3 with automata that recognize
| the corresponding | set | of four | inputs     | in binary. |     |         |     |     |
| ----------------- | --- | ------- | ---------- | ---------- | --- | ------- | --- | --- |
| 5.3 Higher-Order  |     |         | Numeration |            |     | Systems |     |     |
Ostrowski numeration systems are characterized by an irrational number α (see Sec-
tion 2.1). We can introduce more irrational numbers to extend this idea to a broader
class of numeration systems. Consider an order-m numeration system characterized by a
sequenceofmirrationalnumbers, Γ = (α ,α ,...,α ). For1 ≤ k ≤ m, let[0;d ,d ,...]
|     |     |     |     | 1   | 2   | m   |     | k,1 k,2 |
| --- | --- | --- | --- | --- | --- | --- | --- | ------- |
be the continued fraction of α . We define a sequence (q ) as follows:
|     |     |     | k   |     |     |     | i i≥0 |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- |

|     |     |     | 0,  |     |     | if  | i < 0; |     |
| --- | --- | --- | --- | --- | --- | --- | ------ | --- |


|     |     |     | q = 1, |     |     | if  | i = 0; |     |
| --- | --- | --- | ------ | --- | --- | --- | ------ | --- |
i

|     |     |     | (cid:80) | d   | q       | , otherwise. |     |     |
| --- | --- | --- | --------- | --- | ------- | ------------ | --- | --- |
|     |     |     |           |     | k,i i−k |              |     |     |
1≤k≤m
WecannowrepresentanarbitraryintegerN inthisorder-mnumerationsystemdefined
| by the sequence | Γ as | follows: |     |     |     |     |     |     |
| --------------- | ---- | -------- | --- | --- | --- | --- | --- | --- |
(cid:88)
|     |     |     | N = [a | a ···a  | ]   | =   | a q . |     |
| --- | --- | --- | ------ | ------- | --- | --- | ----- | --- |
|     |     |     |        | n−1 n−2 | 0 Γ |     | i i   |     |
0≤i<n
However, to have any practical utility, we also require the following rules for enforcing
| a canonical | representation: |         |        |     |     |     |     |     |
| ----------- | --------------- | ------- | ------ | --- | --- | --- | --- | --- |
| 1. a < d    | ;               |         |        |     |     |     |     |     |
| 0           | 1,1             |         |        |     |     |     |     |     |
| 2. 0 ≤ a    | ≤ d ,           | for i ≥ | 1; and |     |     |     |     |     |
i 1,i+1
3. for all i ≥ 1, if a = d then there exists a k ≤ m such that a < d .
|     |     | i   | 1,i+1 |     |     |     | i−k | k,i+1 |
| --- | --- | --- | ----- | --- | --- | --- | --- | ----- |
49

Clearly, the Ostrowski numeration system is an example of an order-2 numeration
√
system with Γ = (α,φ − 1), where φ = (1 + 5)/2 is the golden ratio. The second
irrational number is φ − 1 because the continued fraction for φ − 1 = [0;1]; therefore,
if α = [d ;d ,...], then we have that q = d q + q . We propose the open problem
0 1 i i i−1 i−2
to construct an adder for a generalized order-m numeration system. A possible direction
to explore is to design an automaton with m-dimensional states and produce a result
analogous to Theorem 2.2.
5.4 Repetition Threshold for Infinite Words
Another open problem is to determine the repetition threshold for several classes of infinite
words. In Section 4.1, we resolved a previous conjecture by Rampersad et al. for infinite
balanced words for alphabets of size ≤ 8, but the problem remains unsolved in general. For
infinite rich words, we resolved the problem for the binary case, but it remains unsolved
for larger alphabets.
Before Rampersad et al. [45] proved our conjecture about infinite rich words, we relied
on a backtracking search to obtain the lower bound and construct the candidate infinite
word. Our backtracking algorithm utilizes the EERTREE data structure given by Rubinchik
and Shur [49]. Using this data structure, if we are given the number of distinct palindromes
for a word w over an alphabet Σ, we can find the number of distinct palindromes in the
word wa for all a ∈ Σ in constant amortized time. Our computation suggests that the
repetition threshold for rich words, RRT(k), for larger alphabets might have the following
lower bounds:
9
RRT(3) ≥ ,
4
11
RRT(4) ≥ ,and
5
13
RRT(5) ≥ .
6
Ingeneral, foranalphabetofsizek ≥ 3, itseemsthatRRT(k) ≥ (2k+3)/(k+1), which
agrees with Theorem 4.3. We leave it as an open problem to prove this and determine the
exact value.
In [15], Chen et al. gave a survey of fast space-efficient algorithms for computing all
maximal runs in a string. They also proposed some new and faster algorithms for this task.
A possible direction for future work is to implement these algorithms in the backtracking
50

search. Faster computation of maximal runs will help us to efficiently reject those paths
in the backtracking search that violate the critical exponent threshold. Thus, we may be
able to compute tighter lower bounds on the repetition threshold for larger alphabets.
Based on a suggestion by Edita Pelantova´, we note another interesting direction to
explore in this regard. The word we constructed in Figure 4.1 is a complementary sym-
metric Rote word [48]. We say that an infinite word u = u u u ··· over the alphabet
0 1 2
{0,1} is a complementary symmetric Rote word if and only if there exists a Sturmian word
v = v v v ···, such that v = u + u mod 2 for all i. The Sturmian word associated
0 1 2 i i i+1
with our word r is the one fixed by the Sturmian substitution:
ξ: 0 (cid:55)→ 011
1 (cid:55)→ 01.
It is known that complementary symmetric Rote words are rich in palindromes [8].
Therefore, a possible direction to explore the construction of infinite rich words using
Sturmian words over larger alphabets. These words could serve as good candidates for
achieving the repetition threshold. There has been a very recent development in this
regard by Dvoˇra´kova´ et al. [25], where the authors determine the critical exponent and
the recurrence function of complementary symmetric Rote sequences based on the study
of return words to bispecial factors of Sturmian sequences. A factor w of a word u is called
right-special if there exist two distinct characters a,b such that wa,wb are factors of u.
Left-special is defined symmetrically. Bispecial words are those that are both left and right
special.
Another natural extension to the problem is to ask the same question on several other
classes of infinite words; e.g., words avoiding certain patterns. We explore such a class in
Section 4.3 where we study repetitions in infinite binary words avoiding large antisquares.
51

References
[1] J. P. Allouche and J. Shallit. Automatic Sequences—Theory, Applications, General-
| izations. | Cambridge | University |     | Press, | 2003. |     |
| --------- | --------- | ---------- | --- | ------ | ----- | --- |
[2] D. Angluin. Learning regular sets from queries and counterexamples. Information
| and Computation, |     | 75(2):87–106, |     | 1987. |     |     |
| ---------------- | --- | ------------- | --- | ----- | --- | --- |
[3] G. Barabash, Y. Kholyavka, and I. Tytar. Periodic words connected with the Lu-
cas numbers. Вiсник Львiвського унiверситету. Серiя механiко-математична,
| 84:62–66, | 2017. |     |     |     |     |     |
| --------- | ----- | --- | --- | --- | --- | --- |
[4] A. R. Baranwal and J. Shallit. Critical exponent of infinite balanced words via the Pell
number system. In Robert Merca¸s and Daniel Reidenbach, editors, Combinatorics on
Words, pages 80–92, Cham, 2019. Springer International Publishing.
[5] A. R. Baranwal and J. Shallit. Repetitions in infinite palindrome-rich words. In
Robert Merca¸s and Daniel Reidenbach, editors, Combinatorics on Words, pages 93–
| 105, Cham, | 2019. | Springer | International |     |     | Publishing. |
| ---------- | ----- | -------- | ------------- | --- | --- | ----------- |
[6] J. P. Bell, T. F. Lidbetter, and J. Shallit. Additive number theory via approxima-
tion by regular languages. In International Conference on Developments in Language
| Theory, | pages | 121–132. | Springer, |     | 2018. |     |
| ------- | ----- | -------- | --------- | --- | ----- | --- |
[7] J. Berstel and P. S´e´ebold. Sturmian words. In M. Lothaire, editor, Algebraic Combi-
natorics on Words, volume 90 of Encyclopedia of Mathematics and Its Applications,
| pages 45–110. |     | Cambridge | University |     | Press, | 2002. |
| ------------- | --- | --------- | ---------- | --- | ------ | ----- |
[8] A. Blondin Mass´e, S. Brlek, S. Labb´e, and L. Vuillon. Palindromic complexity of
codings of rotations. Theoret. Comput. Sci., 412:6455–6463, 2011.
[9] P. Bonardo, A. E. Frid, and J. Shallit. The number of valid factorizations of Fibonacci
| prefixes. | Theoret. | Comput. | Sci., | 775:68–75, |     | 2019. |
| --------- | -------- | ------- | ----- | ---------- | --- | ----- |
52

[10] S. Brlek, S. Hamel, M. Nivat, and C. Reutenauer. On the palindromic complexity of
| infinite words. | Internat. | J. Found. | Comp. Sci., | 15:293–306, | 2004. |
| --------------- | --------- | --------- | ----------- | ----------- | ----- |
[11] V. Bruy`ere and G. Hansel. Recognizable sets of numbers in nonstandard bases. In
R. Baeza-Yates, E. Goles, and P. V. Poblete, editors, LATIN ’95: Theoretical Infor-
matics, volume 911 of Lecture Notes in Computer Science, pages 167–179. Springer-
Verlag, 1995.
[12] V. Bruy`ere, G. Hansel, C. Michaux, and R. Villemaire. Logic and p-recognizable sets
of integers. Bull. Belg. Math. Soc., 1:191–238, 1994. Corrigendum, Bull. Belg. Math.
| Soc. 1 (1994), | 577. |     |     |     |     |
| -------------- | ---- | --- | --- | --- | --- |
[13] M. Bucci, A. De Luca, A. Glen, and L. Q. Zamboni. A new characteristic property of
| rich words. | Theoret. Comput. | Sci., | 410:2860–2863, | 2009. |     |
| ----------- | ---------------- | ----- | -------------- | ----- | --- |
[14] J. R. Bu¨chi. Weak secord-order arithmetic and finite automata. Zeitschrift fu¨r math-
ematische Logik und Grundlagen der Mathematik, 6:66–92, 1960. Reprinted in S. Mac
Lane and D. Siefkes, eds., The Collected Works of J. Richard Bu¨chi, Springer-Verlag,
| 1990, pp. | 398–424. |     |     |     |     |
| --------- | -------- | --- | --- | --- | --- |
[15] G. Chen, S. J. Puglisi, and W. F. Smyth. Fast & practical algorithms for computing
all the runs in a string. In B. Ma and K. Zhang, editors, CPM 07, volume 4580 of
Lecture Notes in Computer Science, pages 307–315. Springer-Verlag, 2007.
[16] G. Christol. Ensembles presque p´eriodiques k-reconnaissables. Theoret. Comput. Sci.,
| 9:141–145, | 1979. |     |     |     |     |
| ---------- | ----- | --- | --- | --- | --- |
[17] A. Cobham. On the base-dependence of sets of numbers recognizable by finite au-
| tomata. | Math. Systems | Theory, 3:186–192, | 1969. |     |     |
| ------- | ------------- | ------------------ | ----- | --- | --- |
[18] A. Cobham. Uniform tag sequences. Math. Systems Theory, 6:164–192, 1972.
[19] J. Currie, T. Harju, P. Ochem, and N. Rampersad. Some further results on squarefree
arithmetic progressions in infinite words. Theoret. Comput. Sci., 799:140–148, 2019.
[20] J. Currie and N. Rampersad. A proof of Dejean’s conjecture. Math. Comp.,
| 80(274):1063–1070, | 2011. |     |     |     |     |
| ------------------ | ----- | --- | --- | --- | --- |
[21] A. de Luca, A. Glen, and L. Q. Zamboni. Rich, Sturmian, and trapezoidal words.
| Theoret. | Comput. Sci., 407:569–573, |     | 2008. |     |     |
| -------- | -------------------------- | --- | ----- | --- | --- |
[22] F. Dejean. Sur un th´eor`eme de Thue. J. Combin. Theory. Ser. A, 13(1):90–99, 1972.
53

[23] C.F.Du, H.Mousavi, E.Rowland, L.Schaeffer, andJ.Shallit. Decisionalgorithmsfor
Fibonacci-automatic words, II: related sequences and avoidability. Theoret. Comput.
| Sci., 657:146–162, |     | 2017. |     |     |     |     |     |     |
| ------------------ | --- | ----- | --- | --- | --- | --- | --- | --- |
[24] C. F. Du, H. Mousavi, L. Schaeffer, and J. Shallit. Decision algorithms for Fibonacci
automatic words, III: enumeration and abelian properties. Internat. J. Found. Comp.
| Sci., 27(8):943–963, |     |     | 2016. |     |     |     |     |     |
| -------------------- | --- | --- | ----- | --- | --- | --- | --- | --- |
[25] L. Dvoˇr´akova´, K. Medkov´a, and E. Pelantova´. Complementary symmetric Rote
sequences: the critical exponent and the recurrence function. arXiv preprint
| arXiv:2003.06916, |     | 2020. |     |     |     |     |     |     |
| ----------------- | --- | ----- | --- | --- | --- | --- | --- | --- |
[26] S. Eilenberg. Automata, Languages, and Machines, volume A. Academic Press, 1974.
[27] J. E. Foster. A number system without a zero-symbol. Math. Mag., 21(1):39–41, 1947.
[28] C. Frougny and B. Solomyak. On representation of integers in linear numeration sys-
Zd
tems. InM.PollicottandK.Schmidt, editors,Ergodic Theory of Actions (Warwick,
1993–1994), volume 228 of London Mathematical Society Lecture Note Series, pages
| 345–368. | Cambridge |     | University | Press, |     | 1996. |     |     |
| -------- | --------- | --- | ---------- | ------ | --- | ----- | --- | --- |
[29] A. Glen, J. Justin, S. Widmer, and L. Q. Zamboni. Palindromic richness. European
| J. Combinatorics, |     | 30:510–531, |     | 2009. |     |     |     |     |
| ----------------- | --- | ----------- | --- | ----- | --- | --- | --- | --- |
[30] C. Guo, J. Shallit, and A. M. Shur. Palindromic rich words and run-length encodings.
| Inform. | Process. | Lett., | 116:735–738, |     | 2016. |     |     |     |
| ------- | -------- | ------ | ------------ | --- | ----- | --- | --- | --- |
[31] P. Hieronymi and A. Terry Jr. Ostrowski numeration systems, addition, and finite
| automata. | Notre | Dame | J.  | Formal | Logic, | 59(2):215–232, |     | 2018. |
| --------- | ----- | ---- | --- | ------ | ------ | -------------- | --- | ----- |
[32] J. Hopcroft. An nlogn algorithm for minimizing states in a finite automaton. In
Theory of Machines and Computations, pages 189–196. Elsevier, 1971.
[33] P. Hubert. Suites ´equilibr´ees. Theoret. Comput. Sci., 242:91–108, 2000.
[34] M. Lothaire. Algebraic Combinatorics on Words, volume 90 of Encyclopedia of Math-
| ematics | and Its | Applications. |     | Cambridge |     | University |     | Press, 2002. |
| ------- | ------- | ------------- | --- | --------- | --- | ---------- | --- | ------------ |
[35] R. McNaughton. Reviewed works: Weak second-order arithmetic and finite automata
by J. Richard Bu¨chi; on a decision method in restricted second order arithmetic by J.
| Richard | Bu¨chi. | J. Symbolic |     | Logic, | 28(1):100–102, |     | 1963. |     |
| ------- | ------- | ----------- | --- | ------ | -------------- | --- | ----- | --- |
54

[36] H. Mousavi. Automatic theorem proving in Walnut. arXiv preprint arXiv:1603.06017,
2016.
[37] H. Mousavi, L. Schaeffer, and J. Shallit. Decision algorithms for fibonacci-automatic
words, I: basic results. RAIRO Inform. Th´eor. App., 50(1):39–66, 2016.
[38] H. Mousavi and J. Shallit. Mechanical proofs of properties of the Tribonacci word. In
International Conference on Combinatorics on Words, pages 170–190. Springer, 2015.
[39] T. Ng, P. Ochem, N. Rampersad, and J. Shallit. New results on pseudosquare
avoidance. In International Conference on Combinatorics on Words, pages 264–274.
Springer, 2019.
[40] A. Ostrowski. Bemerkungen zur Theorie der Diophantischen Approximationen. Abh.
Math. Sem. Hamburg, 1:77–98, 250–251, 1922. Reprinted in Collected Mathematical
Papers, Vol. 3, pp. 57–80.
[41] E. Pelantov´a and S. Starosta. Languages invariant under more symmetries: Overlap-
ping factors versus palindromic richness. Discrete Math., 313:2432–2445, 2013.
ˇ
[42] E. Pelantov´a and S. Starosta. Constructions of words rich in palindromes and pseu-
dopalindromes. Discrete Math. & Theoret. Comput. Sci., 18:Paper #16, 2016. Avail-
able at https://dmtcs.episciences.org/2202.
[43] G. Pirillo. Fibonacci numbers and words. In S´eminaire Lotharingien de Combina-
toire (Gerolfingen, 1993), number 34 in Pr´epubl. Inst. Rech. Math. Av., Univ. Louis
Pasteur, Strasbourg, 1993, pages 77–85, 1993.
[44] M. Presburger and D. Jacquette. On the completeness of a certain system of arith-
metic of whole numbers in which addition occurs as the only operation. History and
Philosophy of Logic, 12(2):225–233, 1991.
[45] N. Rampersad, L. Mol, and J. D. Currie. The repetition threshold for binary rich
words. Discrete Mathematics & Theoretical Computer Science, 22(1), 2020.
´
[46] N. Rampersad, J. Shallit, and E. Vandomme. Critical exponents of infinite balanced
words. Theoret. Comput. Sci., 777:454–463, 2019.
[47] M. Rao. Last cases of Dejean’s conjecture. Theoret. Comput. Sci., 412(27):3010–3018,
2011.
55

[48] G. Rote. Sequences with subword complexity 2n. J. Number Theory, 46:196–213,
1994.
[49] M. Rubinchik and A. M. Shur. EERTREE: an efficient data structure for processing
palindromesinstrings. InInternational Workshop on Combinatorial Algorithms,pages
321–333. Springer, 2015.
[50] L. Schaeffer. Deciding properties of automatic sequences. Master’s thesis, University
of Waterloo, 2013.
[51] L. Schaeffer and J. Shallit. The critical exponent is computable for automatic se-
quences. Internat. J. Found. Comp. Sci., 23(08):1611–1626, 2012.
[52] L. Schaeffer and J. Shallit. Closed, palindromic, rich, privileged, trapezoidal, and
balanced words in automatic sequences. Electronic J. Combinatorics, 23, 2016.
[53] J. Shallit. Decidability and enumeration for automatic sequences: A survey. In An-
drei A. Bulatov and Arseny M. Shur, editors, Computer Science – Theory and Appli-
cations, pages 49–63, Berlin, Heidelberg, 2013. Springer Berlin Heidelberg.
[54] J. Shallit and R. Zarifi. Circular critical exponents for thue-morse factors. RAIRO
Inform. Th´eor. App., 53(1-2):37–49, 2019.
¨
[55] A. Thue. Uber die gegenseitige Lage gleicher Teile gewisser Zeichenreihen. Norske vid.
Selsk. Skr. Mat. Nat. Kl., 1:1–67, 1912. Reprinted in Selected Mathematical Papers of
Axel Thue, T. Nagell, editor, Universitetsforlaget, Oslo, 1977, pp. 413–478.
[56] J. Vesti. Extensions of rich words. Theoret. Comput. Sci., 548:14–24, 2014.
[57] J. Vesti. Rich square-free words. Theoret. Comput. Sci., 687:48–61, 2017.
[58] L. Vuillon. Balanced words. Bull. Belg. Math. Soc., 10(5):787–805, 12 2003.
[59] E. Zeckendorf. Repr´esentation des nombres naturels par une somme de nombres de
Fibonacci ou de nombres de Lucas. Bull. Soc. Roy. Li`ege, 41:179–182, 1972.
56