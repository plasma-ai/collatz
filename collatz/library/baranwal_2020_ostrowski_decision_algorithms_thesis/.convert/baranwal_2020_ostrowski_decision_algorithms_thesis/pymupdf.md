# **Decision Algorithms for** **Ostrowski-Automatic Sequences**

by

## Aseem Raj Baranwal


A thesis
presented to the University of Waterloo

in fulfillment of the
thesis requirement for the degree of

Master of Mathematics

in
Computer Science


Waterloo, Ontario, Canada, 2020


_⃝_ c Aseem Raj Baranwal 2020


**Author’s** **Declaration**


I hereby declare that I am the sole author of this thesis. This is a true copy of the thesis,
including any required final revisions, as accepted by my examiners.


I understand that my thesis may be made electronically available to the public.


ii


**Abstract**


In this thesis, we extend the notion of _k_ -automatic sequences to Ostrowski-automatic
sequences. We develop a procedure for computationally deciding certain combinatorial
and enumeration questions about such sequences that can be expressed as predicates in
first-order logic.


In Chapter 1, we begin with topics and ideas that are preliminary to this work, including
a small introduction to non-standard positional numeration systems and the relationship
between words and automata. We also provide a brief history of previous work in this area
that concerns decidability and automatic theorem-proving. In Chapter 2, we define the theoretical foundations for recognizing addition in a generalized Ostrowski numeration system
and formalize the general theory that develops our decision procedure. Next, in Chapter 3,
we show how to implement these ideas in practice, and provide the implementation as an
integration to the automatic theorem-proving software package - `Walnut` .


Further, we provide some applications of our work in Chapter 4. These applications
span several topics in combinatorics on words, including repetitions, pattern-avoidance,
critical exponents of special classes of words, properties of Lucas words, and so forth.
In Chapter 5, we close with open problems on decidability and higher-order numeration
systems, and discuss future directions for research.


iii


**Acknowledgements**


I thank my supervisor Professor Jeffrey Shallit for his assistance, encouragement and supervision of the research presented in this thesis. For the many insightful discussions that
helped shape this thesis, I thank Luke Schaeffer, Hamoon Mousavi, Narad Rampersad
and Lucas Mol. I also thank my parents for their everlasting support and encouragement.
Finally, I thank Professors Jason Bell and Eric Blais for serving as readers for this thesis.


iv


**Dedication**


This is dedicated to Joe Petrik, who consistently puts appropriate comic strips from several
amazing sources in every email he sends out. Thanks, Joe for keeping us happy! Your
emails always bring a smile to me. I wish the best for you.


v


# **Table of Contents**

**List** **of** **Figures** **viii**


**List** **of** **Tables** **ix**


**1** **Introduction** **1**

1.1 Preliminaries . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2

1.1.1 Numeration Systems . . . . . . . . . . . . . . . . . . . . . . . . . . 2

1.1.2 Continued Fraction Expansion . . . . . . . . . . . . . . . . . . . . . 3

1.1.3 Automatic Sequences . . . . . . . . . . . . . . . . . . . . . . . . . . 4

1.1.4 Decision Procedures . . . . . . . . . . . . . . . . . . . . . . . . . . 6

1.2 Previous Work . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6

1.2.1 Procedures for _k_ -Automatic Sequences . . . . . . . . . . . . . . . . 6

1.2.2 Procedures for Fibonacci-Automatic Sequences . . . . . . . . . . . . 7

1.2.3 Applications to Combinatorics on Words . . . . . . . . . . . . . . . 8


**2** **Theoretical** **Framework** **9**

2.1 Ostrowski Numeration System . . . . . . . . . . . . . . . . . . . . . . . . . 9

2.2 Decidability . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10

2.3 Constructing the Framework . . . . . . . . . . . . . . . . . . . . . . . . . . 10

2.3.1 Recognizing the Canonical Representation . . . . . . . . . . . . . . 11

2.3.2 Recognizing the Addition Relation . . . . . . . . . . . . . . . . . . 12

2.3.3 States and Transitions of the Adder . . . . . . . . . . . . . . . . . . 12

2.3.4 Eliminating Redundant States . . . . . . . . . . . . . . . . . . . . . 15


vi


**3** **Implementation** **Details** **17**

3.1 Working with Walnut . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17

3.2 Generation Algorithm . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18

3.3 Mechanical Verification of the Adder . . . . . . . . . . . . . . . . . . . . . 20

3.4 Examples . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21


**4** **Applications** **22**

4.1 Repetition Threshold for Balanced Words . . . . . . . . . . . . . . . . . . 22

4.1.1 Definitions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22

4.1.2 Constructing Balanced Words from Sturmian Words . . . . . . . . 24

4.1.3 Determining the Critical Exponents of **x** _k_ . . . . . . . . . . . . . . . 25

4.2 Critical Exponent of Rich Words . . . . . . . . . . . . . . . . . . . . . . . 27

4.2.1 Building the Candidate Rich Word **r** . . . . . . . . . . . . . . . . . 28

4.2.2 Proof of Palindromic Richness . . . . . . . . . . . . . . . . . . . . . 31

4.2.3 Determining the Critical Exponent . . . . . . . . . . . . . . . . . . 33

4.3 Infinite Binary Words Avoiding Antisquares . . . . . . . . . . . . . . . . . 35

4.3.1 Construction of the Candidate Word . . . . . . . . . . . . . . . . . 36

4.3.2 Absence of Antisquares and the Critical Exponent . . . . . . . . . . 40

4.4 Properties of Lucas Words . . . . . . . . . . . . . . . . . . . . . . . . . . . 42


**5** **Open** **Problems** **45**

5.1 Stronger Decidability Results . . . . . . . . . . . . . . . . . . . . . . . . . 45

5.1.1 The Language of Quotients . . . . . . . . . . . . . . . . . . . . . . 45

5.1.2 Computing the Largest Special Point . . . . . . . . . . . . . . . . . 46

5.2 General Implementation for an Irrational Number . . . . . . . . . . . . . . 48

5.3 Higher-Order Numeration Systems . . . . . . . . . . . . . . . . . . . . . . 49

5.4 Repetition Threshold for Infinite Words . . . . . . . . . . . . . . . . . . . . 50


**References** **52**


vii


# **List of Figures**

1.1 DFAO computing the Thue-Morse sequence **t** . . . . . . . . . . . . . . . . . 6

1.2 DFAO computing the infinite Fibonacci word **f** . . . . . . . . . . . . . . . . 7


2.1 Automaton recognizing a canonical Ostrowski representation. . . . . . . . . 11

2.2 Automaton recognizing an Ostrowski addition relation. . . . . . . . . . . . 13

2.3 Minimized Ostrowski adder. . . . . . . . . . . . . . . . . . . . . . . . . . . 16


4.1 DFAO for the infinite rich word **r** . . . . . . . . . . . . . . . . . . . . . . . . 29

4.2 Significance of _i, j, m, n_ in the predicate `RichFactor` . . . . . . . . . . . . . 33

4.3 Pairs ( _n, p_ ) satisfying the predicate `HighestPowersR` . . . . . . . . . . . . . 34

4.4 DFAO computing the infinite word **w** avoiding antisquares. . . . . . . . . . 37

4.5 Periods associated with cubes and higher powers in **w** . . . . . . . . . . . . 40

4.6 Pairs ( _n, p_ ) accepted by the predicate `HighestPowersW` . . . . . . . . . . . . 41

4.7 DFAO computing the infinite Lucas word. . . . . . . . . . . . . . . . . . . 43


viii


# **List of Tables**

3.1 Global variables for the adder generation algorithm. . . . . . . . . . . . . . 18

3.2 `Walnut` commands to generate and verify an Ostrowski adder. . . . . . . . 21


4.1 Parameters _α_, _y_, and _y_ _[′]_ for construction of balanced words **x** _k_ . . . . . . . . 24
4.2 Computational statistics for predicates involving **x** _k_ . . . . . . . . . . . . . . 27


ix


# **Chapter 1** **Introduction**

The goal of this thesis is to develop and explain a procedure for mechanically deciding
certain combinatorial and enumerative properties of sequences that are automatic in some
numeration system, that is, there exists a finite-state machine that, on input _n_ expressed in
that numeration system, computes the _n_ [th] symbol in the sequence. Our procedure works
for properties that can be expressed as predicates in first-order logic, and, in principle, is
applicable to any Ostrowski numeration system, which are a generalization of the standard
base- _k_ number systems (defined in Section 2.1). We provide the fundamental decidability
result in Theorem 1.3. This is not a new result, but we apply it to a broader class of
automatic sequences, the Ostrowski-automatic sequences.


The primary contributions of this thesis are Theorems 2.1 and 2.2, where we provide
the main result about recognizing Ostrowski addition. This interesting result has led to
the application of these decision procedures to several problems in combinatorics on words.
For example, it enables us to decide certain combinatorial questions about a broad class
of sequences that was not possible computationally before this development. The second
contribution of this thesis is Section 3.2, where we provide an algorithm to implement the
decision procedure for the case of quadratic irrational numbers, as part of the software
package `Walnut` .


The third contribution is Chapter 4, where we discuss four different applications of the
developed procedures. First, we resolve a conjecture by Rampersad et al. [46] about the
repetition threshold for balanced words, for alphabets of size _≤_ 8. Second, we make the first
progress on the problem of determining the repetition threshold for infinite palindrome-rich
words. Third, we show the existence of an infinite binary word that avoids large antisquares.
Fourth, we determine certain properties of Lucas words, which is not a new result, but we
show that our procedure can retrieve several such results in a few milliseconds, purely with


1


machine computation.


The implementation, along with the command files required for all proofs and examples
in Chapters 3 and 4 are available on [GitHub.](https://github.com/aseemrb/Walnut/) Some of the text in Chapters 2 and 5 and
Sections 4.1 and 4.2 is taken verbatim from previous papers that have contributions by
the author [4, 5], and a paper that will be submitted to the journal _Theoretical_ _Computer_
_Science_ .

## **1.1 Preliminaries**


We begin with some preliminary definitions and ideas essential to the work in this thesis.

### **1.1.1 Numeration Systems**


A numeration system (or a numeral system) is a method for expressing elements of N using
a consistent set of symbols.


**Definition** **1.1.** A numeration system is a triple _N_ = (Σ _, L, fN_ ) consisting of


_•_ a finite alphabet, Σ;


_•_ a language _L ⊆_ Σ _[∗]_ ; and


_•_ an onto function _fN_ : Σ _[∗]_ _→_ N.


The elements of _L_ are called _representations_, and we say _w_ _∈_ _L_ is a representation for an
integer _N_ _≥_ 0 if _fN_ ( _w_ ) = _N_ . For convenience, we write _fN_ ( _w_ ) as _⟨w⟩N_, or sometimes as

[ _w_ ] _N_ .


_Remark._ Every integer _n ∈_ N has at least one representation _∈_ _L_, and can have more than
one representation.


Below we list some of the most popular numeration systems in computer science and
mathematics.


_•_ Base- _b_ representation for _b_ _≥_ 2 is the most well known. It is defined by the triple
(Σ _b,_ Σ _[∗]_ _b_ _[, f][b]_ [)] [where]

Σ _b_ = _{_ 0 _,_ 1 _, . . ., b −_ 1 _}_, and



_⟨an−_ 1 _an−_ 2 _· · · a_ 0 _⟩b_ =


2





_aib_ _[i]_ _._

0 _≤i<n_


For example, in base-3, _⟨_ 1002 _⟩_ 3 = 29. This is the most significant digit (MSD) first
notation.


_•_ Bijective base- _b_ representation for _b ≥_ 1 is the triple ( _{_ 1 _, . . ., b}, {_ 1 _, . . ., b}_ _[∗]_ _, fb_ ) where



_⟨an−_ 1 _an−_ 2 _· · · a_ 0 _⟩b_ =





_aib_ _[i]_ _._

0 _≤i<n_



It is known that _fb_ : _{_ 1 _, . . ., b}_ _[∗]_ _→_ N is a bijection [27].


_•_ Fibonacci (Zeckendorf) representation is based on Fibonacci numbers [59]. It is
defined by the triple ( _{_ 0 _,_ 1 _}, LF_ _, fF_ ), where _LF_ _⊂{_ 0 _,_ 1 _}_ _[∗]_ is the set of words that do
not contain two consecutive 1’s, and



_⟨an−_ 1 _an−_ 2 _· · · a_ 0 _⟩F_ =


where ( _Fi_ ) _i≥_ 0 is the Fibonacci sequence.





_aiFi_ +2 _,_

0 _≤i<n_



The Zeckendorf representation is a special case of a more general class of numeration
systems, called the Ostrowski numeration systems, which we introduce in Section 2.1.

### **1.1.2 Continued Fraction Expansion**


**Definition** **1.2.** We say that a sequence of integers [ _d_ 0; _d_ 1 _, d_ 2 _, . . ._ ] with _di_ _≥_ 1 for _i ≥_ 1 is
the simple continued fraction (or just _continued_ _fraction_ ) expansion of a real number _α_ if



1
_α_ = _d_ 0 +



~~_._~~



1
_d_ 1 +
_d_ 2 + _· · ·_



Here are some examples of the continued fraction expansion of real numbers. As usual,
an overline or vinculum denotes a repeating block.




_•_ The golden ratio _ϕ_ = [1; 1].



_√_

_•_



2 = [1; 2].




_•_ The base of the natural logarithm, _e_ has a noticeable pattern in its continued fraction
expansion: _e_ = [2; 1 _,_ 2 _,_ 1 _,_ 1 _,_ 4 _,_ 1 _,_ 1 _,_ 6 _, . . ._ ] [(A003417).](https://oeis.org/A003417)


3


_•_ The continued fraction of _π_ has no known simple pattern: _π_ = [3; 7 _,_ 15 _,_ 1 _,_ 292 _, . . ._ ]
[(A001203).](https://oeis.org/A001203)


It is known that a real number _α_ is rational if and only if its continued fraction is
finite. Furthermore, _α_ is an irrational root of a quadratic equation, or simply a _quadratic_
_irrational_, if its continued fraction is ultimately periodic. For example,

_√_
63 _−_ 10

= 0 _._ 55923 _· · ·_ = [0; 1 _,_ 1 _,_ 3 _,_ 1 _,_ 2 _,_ 1] _._
107


Here we call the sequence 0 _,_ 1 _,_ 1 _,_ 3 the _preperiod_, and 1 _,_ 2 _,_ 1 the _period_ .


For a real number _α_ = [ _d_ 0; _d_ 1 _, d_ 2 _, . . ._ ], we say that _pi/qi_ = [ _d_ 0; _d_ 1 _, d_ 2 _, . . ., di_ ] is a _con-_
_vergent_ of _α_ where the _pi_ and _qi_ satisfy the following relations:


_p_ 0 = _d_ 0 _,_ _p_ 1 = _d_ 1 _d_ 0 + 1 _,_ _pi_ = _dipi−_ 1 + _pi−_ 2 _,_ and (1.1)
_q_ 0 = 1 _,_ _q_ 1 = _d_ 1 _,_ _qi_ = _diqi−_ 1 + _qi−_ 2 _._ (1.2)

### **1.1.3 Automatic Sequences**


In this section, we formalize the definition of an automatic sequence and state some characterizations. First, we require some preliminary definitions.


**Definition** **1.3.** A deterministic finite automaton with output or DFAO is defined by a
6-tuple ( _Q,_ Σ _, δ, q_ 0 _,_ ∆ _, τ_ ), where


_•_ _Q_ is a nonempty set of states,


_•_ Σ is the input alphabet,


_•_ _δ_ : _Q ×_ Σ _→_ _Q_ is the transition function,


_•_ _q_ 0 _∈_ _Q_ is the initial state,


_•_ ∆ is the output alphabet, and


_•_ _τ_ : _Q →_ ∆ is the output mapping.


The domain of _δ_ is extended to _Q ×_ Σ _[∗]_ in the usual way, that is, for a word _w_ = _xa_
where _w, x_ _∈_ Σ _[∗]_ and _a_ _∈_ Σ we define _δ_ ( _q_ 0 _, w_ ) = _δ_ ( _δ_ ( _q_ 0 _, x_ ) _, a_ ). On input _w_, the DFAO
outputs _τ_ ( _δ_ ( _q_ 0 _, w_ )). When drawing a DFAO, we label the states _q/b_ to denote that the
state _q_ has output _τ_ ( _q_ ) = _b_ associated with it. The function _f_ : Σ _[∗]_ _→_ ∆ is called a
_finite-state_ _function_ if it is computed by some DFAO _M_ = ( _Q,_ Σ _,_ ∆ _, δ, q_ 0 _, τ_ ).


4


**Theorem** **1.1.** _([1],_ _Theorem_ _4.3.1)_ _Let_ _M_ = ( _Q,_ Σ _, δ, q_ 0 _,_ ∆ _, τ_ ) _be_ _a_ _DFAO._ _Then_ _the_ _set_


_Id_ ( _M_ ) = _{w_ _∈_ Σ _[∗]_ : _τ_ ( _δ_ ( _q_ 0 _, w_ )) = _d}_


_is_ _a_ _regular_ _language_ _for_ _all_ _d ∈_ ∆ _._


**Definition** **1.4.** A _k_ -automatic sequence is an infinite sequence **a** = ( _an_ ) _n≥_ 0 over a finite
alphabet such that there exists a DFAO that reaches some state _q_ with output _an_ after
completely processing the input _n_ expressed in base _k_ [1].


Automatic sequences appear in the literature as early as 1960 by B¨uchi [14], and in
1969 by Cobham where he referred to them as _uniform_ _tag_ _sequences_ [17, 18]. Eilenberg
also discussed these sequences in [26], where they are called _k-recognizable_ . Since then,
there have been several characterizations of these sequences, and researchers have worked
on many problems associated with them [1]. In a review of B¨uchi’s paper [35], McNaughton
pointed out that Theorem 4 in [14] is incorrect. Specifically, B¨uchi falsely stated that the
system containing = _,_ +, and the constant monadic predicate “is a power of 2” forms a firstorder arithmetic that is intertranslatable with weak second-order arithmetic. A version of
this claim is true, but relies instead on the function _Vk_ ( _n_ ): the highest power of _k_ dividing
_n_, instead of _vk_ ( _n_ ): the exponent of the highest power of _k_ dividing _n_ .


When talking about the automatic sequence corresponding to the DFAO _M_, the set
_Id_ ( _M_ ) is sometimes also called a _fiber_ . Thus, Theorem 1.1 shows that DFAOs, DFAs
and regular languages are closely related, and gives another characterization of automatic
sequences. We also note a crucial property of Definition 1.4: the property of being _k_ automatic does not depend on whether the input is read MSD first or LSD first, due to
the following theorem.


**Theorem** **1.2.** _([1,_ _Theorem_ _4.3.3])_ _Let_ _f_ : Σ _[∗]_ _→_ ∆ _be_ _a_ _finite_ _state_ _function._ _Then_ _so_ _is_
_the_ _function_ _f_ _[R]_ _defined_ _by_ _f_ _[R]_ ( _w_ ) = _f_ ( _w_ _[R]_ ) _._


Cobham also described another characterization of _k_ -automatic sequences, as images
of fixed points of _k_ -uniform homomorphisms, i.e., morphisms _h_ that map every symbol to
a word of _k_ letters. In [16], Christol showed that for a sequence ( _an_ ) _n≥_ 0 over the alphabet
Σ, it is _k_ -automatic if and only if the formal power series [�] _n≥_ 0 _[g]_ [(] _[a][n]_ [)] _[X]_ _[n]_ [is] [algebraic] [over]

_GF_ ( _k_ )[ _X_ ] for an injective function _g_ : Σ _→_ _GF_ ( _k_ ). Following this result, Christol et al.
gave another characterization of these sequences for _k_ = _p_ _[n]_, a prime power.


**Example** **1.1.** The Thue-Morse sequence **t** = _t_ 0 _t_ 1 _t_ 2 _· · ·_ = `01101001` _· · ·_, named after Axel
Thue [55], is given by the DFAO in Figure 1.1, where _tn_ is the output associated with the
state reached on completely reading _n_ in base 2.


5


Figure 1.1: DFAO computing the Thue-Morse sequence **t** .

### **1.1.4 Decision Procedures**


The logical theory Th(N _,_ +), called Presburger arithmetic, is decidable [44]. B¨uchi [14]
showed that the resulting theory from adding the function _Vk_ ( _n_ ) = _k_ _[e]_, for some fixed
integer _k_ _≥_ 2, where _e_ = max _{i_ : _k_ _[i]_ _|n}_ is also decidable. For more details on this topic,
see [12, 11, 53]. Therefore, we have the following theorem (see [53]).


**Theorem 1.3.** _There exists an algorithm that, given a proposition P_ _phrased using only the_
_universal and_ _existential_ _quantifiers,_ _addition,_ _subtraction,_ _logical operations,_ _comparisons,_
_and_ _indexing_ _into_ _one_ _or_ _more_ _automatic_ _sequences,_ _will_ _decide_ _the_ _truth_ _of_ _P._

## **1.2 Previous Work**


In this section, we provide a survey of previous work related to decidability and decision
procedures for automatic sequences.

### 1.2.1 Procedures for k -Automatic Sequences


It is known that several questions about an automatic sequence can be answered by performing transformations on the corresponding DFAO. In his master’s thesis [50], Schaeffer
used a logical theory based on the first-order theory of N, by representing a sequence
_w_ _∈_ Σ _[ω]_ as a finite set of unary predicates _{Pa}a∈_ Σ, such that _Pa_ ( _i_ ) is true if _wi_ = _a_ . These
predicates enable indexing into the sequence _w_, and the logical theory is Th(N _, {Pa}a∈_ Σ).
Thus, if _w_ is automatic in a numeration system then this theory is decidable.


Schaeffer also gave several applications of this result. These applications include computing the supremum of a set of rational numbers described by an automaton, and thus,
deciding the critical exponent and related properties of _k_ -automatic words (see [51]). We
discuss such properties in more detail for a different class of sequences in Chapter 4.


6


### **1.2.2 Procedures for Fibonacci-Automatic Sequences**

The notion of _k_ -automatic sequence extends naturally to other numeration systems. We
say an infinite sequence **a** = ( _an_ ) _n≥_ 0 is _N_ -automatic if it is computable by a DFAO that
reads ( _n_ ) _N_ : the representation of integer _n_ in the numeration system _N_, and produces
output _an_ associated with the last state reached.


**Example** **1.2.** The infinite Fibonacci word is given by **f** = _h_ _[ω]_ (0) = `01001010` _· · ·_, where
the morphism _h_ is defined as follows:


_h_ : 0 _�→_ 01
1 _�→_ 0.


Here, _h_ _[ω]_ (0) refers to the fixed point of the morphism _h_ at 0, and is given by lim _n→∞_ _h_ _[n]_ (0).
The word **f** is Fibonacci-automatic, meaning that there exists a DFAO that reads in an
integer _n_ in the Fibonacci representation and produces **f** [ _n_ ] as the output associated with
the last state reached.


Figure 1.2: DFAO computing the infinite Fibonacci word **f** .


Note that the automaton only reads canonical (Zeckendorf) representations that do not
have two consecutive 1’s. In [37], the authors implement a procedure for deciding properties
of Fibonacci-automatic words. They also use the procedure to recover and improve several
results about the Fibonacci word from the literature, such as the existence of repetitions
and patterns, that is, squares, cubes, palindromes, and so on.


We can naturally extend Theorem 1.3 for _k_ -automatic sequences to a broader class,
consisting of sequences that are automatic in a generalized numeration system, such that
addition in that numeration system can be performed by an automaton. It is known that
this is possible for the Fibonacci representation, and the authors in [37] provide an adder
automaton for the same. In Chapter 2, we provide an adder framework for the class of
Ostrowski numeration systems, which is, in a way, a generalization of the Fibonacci system.
Then, in Chapter 3, we implement the adder for the quadratic case.


7


### **1.2.3 Applications to Combinatorics on Words**

The decision procedures developed for both _k_ -automatic and Fibonacci-automatic sequences have unlocked answers to several combinatorial questions on these sequences. In

[23], Du et al. show that there exists an aperiodic infinite binary word avoiding the pattern
_xxx_ _[R]_, where _x_ _[R]_ denotes the reversal of the word _x_ . This is the first result on pattern
avoidance involving a nonuniform morphism to be proved purely by machine computation.
In another paper by the same authors [24], they examine enumeration questions such as
the number of distinct squares that occur in an infinite word, and abelian properties of
Fibonacci-automatic sequences.


With the right set of procedures, a wide variety of combinatorial questions can be answered. For example, using only machine computation, we can comment on the existence
of certain kinds of repetitions and patterns in a given automatic sequence, such as palindromes, reversals, squares, overlaps, and so forth. In [52], Schaeffer and Shallit proved
some results about closed, palindromic, rich, privileged, trapezoidal, and balanced words
in automatic sequences. In [38], Mousavi and Shallit studied properties of the tribonacci
word. Currie et al. have recently solved three open problems concerning squarefree arithmetic progressions in infinite words [19]. In [54], the authors proved various results about
the largest exponent of a repetition in a circularly considered factor of the Thue-Morse
word. They also generalized some previous results in this area. In [39], Ng et al. presented
some pattern-avoidance results concerning squares and antisquares. They also proved the
existence of an infinite binary word simultaneously avoiding all occurrences of _xh_ ( _x_ ) for
every nonerasing morphism _h_ and all sufficiently large words _x_ . Bonardo, Frid and Shallit

[9] showed several recurrence relations and an explicit formula for the number of factorizations of the length- _n_ prefix of the Fibonacci word into a decreasing sequence of standard
Fibonacci words. Another interesting application involves the class of balanced words,
which are discussed further in Section 4.1. In [46], Rampersad et al. studied the critical
exponent of infinite balanced words. They also explored a computational approach to the
problem using the procedure developed by Du et al. in [37].


Similar procedures have been applied to problems in number theory as well. In [6], Bell
et al. proved some new theorems in additive number theory. Specifically, they showed that
every natural number greater than 25 is the sum of at most three natural numbers whose
base-2 representation has an equal number of 0’s and 1’s.


8


# **Chapter 2** **Theoretical Framework**

In this chapter, we provide the formal definition of the fundamental framework that develops the decision procedure using automata theory. An implementation of the developed
procedure can then computationally decide certain questions about sequences automatic
in the corresponding numeration system. We start with a description of the Ostrowski
numeration system.

## **2.1 Ostrowski Numeration System**


Named after the mathematician Alexander Markowich Ostrowski [40], the Ostrowski numeration system is a representation system for integers, based on the continued fraction
of an irrational number _α_ . Recall from Section 1.1.2 that the continued fraction of an
irrational number is infinite.


**Definition** **2.1.** Let _α_ = [ _d_ 0; _d_ 1 _, d_ 2 _, . . ._ ], and let ( _pi_ ) _i≥_ 0 and ( _qi_ ) _i≥_ 0 be the sequences denoting respectively, the numerator and denominator of the convergents of _α_ . Then, the
_Ostrowski-α_ _numeration_ _system_ is defined as a representation system for non-negative integers, such that any _N_ _≥_ 0 can be uniquely represented in MSD-first notation as





_aiqi,_

0 _≤i<n_



where


1. 0 _≤_ _a_ 0 _< d_ 1,



_N_ = [ _an−_ 1 _an−_ 2 _· · · a_ 0] _α_ =


9


2. 0 _≤_ _ai_ _≤_ _di_ +1, for _i ≥_ 1, and


3. for all _i ≥_ 1, if _ai_ = _di_ +1 then _ai−_ 1 = 0.


We call such a unique representation a _canonical_ representation of _N_ in the corresponding Ostrowski _α_ -numeration system and write it as _N_ = [ _ak−_ 1 _ak−_ 2 _· · · a_ 0] _α_ . We observe that
_d_ 0 plays no role in the representation. Therefore, for all practical purposes we can assume
_d_ 0 = 0, and hence 0 _<_ _α_ _<_ 1. Furthermore, we observe that if _d_ 1 = 1 then _q_ 0 = _q_ 1 = 1,
implying that for every non-negative integer _N_, the least significant digit in the representation, _a_ 0, is always 0. Thus, we can further assume that _d_ 1 _≥_ 2, so that 0 _< α <_ 1 _/_ 2.


**Example** **2.1.** Consider _α_ = 1 _/φ_ [2] = [0; 2 _,_ 1], where _φ_ is the golden ratio. The corresponding Ostrowski numeration system is the Zeckendorf representation that we saw in
Section 1.1.1 defined by the Fibonacci sequence ( _qn_ ) _n≥_ 0 = 1 _,_ 2 _,_ 3 _,_ 5 _,_ 8 _, . . ._ . For example, the
representation for _N_ = 23 is [1000010] _α_ .



_√_
2 _−_ 1 = [0; 2], where _δS_ =



**Example** **2.2.** Consider _β_ = 1 _/δS_ = 2 _−_ 1 = [0; 2], where _δS_ = 2 + 1 is the silver

ratio. The corresponding Ostrowski numeration system is based on the Pell sequence
( _qn_ ) _n≥_ 0 = 1 _,_ 2 _,_ 5 _,_ 12 _, . . ._ . For example, the representation for _N_ = 27 is [2011] _β_ .



**Example** **2.2.** Consider _β_ = 1 _/δS_ =



_√_


## **2.2 Decidability**

In Section 1.2 we discussed previous work on procedures developed for deciding properties
of _k_ -automatic and Fibonacci-automatic sequences. We extend these results to a generalized Ostrowski numeration system by showing that addition in any Ostrowski numeration
system can be performed using an automaton.


Hieronymi and Terry [31] recently showed that addition for an Ostrowski- _α_ numeration
system is recognizable when _α_ is a quadratic irrational number. In Chapter 3, we provide
an implementation for this case. Frougny and Solomyak [28] have shown that addition is
computable in any of the Pisot numeration systems, and hence, a theorem analogous to
Theorem 1.3 holds for these systems as well.

## **2.3 Constructing the Framework**


For a generalized Ostrowski- _α_ numeration system with _α_ = [0; _d_ 1 _, d_ 2 _, . . ._ ], let _L_ denote the
language of canonical representations. To define the framework, we require two automata:
first, an automaton that accepts all canonical representations of non-negative integers and


10


rejects representations that do not obey the canonical rules, and second, an automaton
that recognizes the addition relation in this numeration system.

### **2.3.1 Recognizing the Canonical Representation**


Recall the canonical rules for an Ostrowski- _α_ numeration system. In this section, we
provide an automaton that recognizes the language _L_ of valid canonical representations.
This automaton reads two inputs in parallel, in MSD-first notation - a representation
_x_ = _xk−_ 1 _xk−_ 2 _· · · x_ 0, and the sequence of the continued fraction _d_ = _dkdk−_ 1 _· · · d_ 1 - and
accepts if and only if the representation is canonical. For details on how two inputs are
read in parallel, see [37, Section 2]. Informally, to read _m_ inputs over an alphabet Σ, we
project the _i_ [th] symbols of all the inputs into an _m_ -tuple, thereby extending the alphabet
to Σ _× · · · ×_ Σ.

  - ��  _m_ -times

The input symbol being read by the automaton is denoted by the pair ( _di, xi−_ 1), where
_xi−_ 1 is a symbol in _x_ and _di_ is the corresponding symbol in _d_ (Figure 2.1). For example,
consider the Fibonacci numeration system where _α_ = [0; 2 _,_ 1], and a representation _x_ =
10010. The tuples read in order are (1 _,_ 1) _,_ (0 _,_ 1) _,_ (0 _,_ 1) _,_ (1 _,_ 1) _,_ (0 _,_ 2).


Figure 2.1: Automaton recognizing a canonical Ostrowski representation.


**Theorem** **2.1.** _For_ _α_ = [0; _d_ 1 _, d_ 2 _, . . ._ ] _,_ _the_ _automaton_ _in_ _Figure_ _2.1_ _accepts_ _an_ _input_ ( _x, d_ )
_if_ _and_ _only_ _if_ _x_ _is_ _a_ _canonical_ _representation_ _in_ _the_ _Ostrowski-α_ _numeration_ _system._


_Proof._ Let Σ be the alphabet for all representations. According to the canonical rules, every
symbol in _x_ that equals the corresponding symbol in the sequence of continued fraction _d_
must be followed by a 0. This rule is enforced by the transitions ( _di, di_ ) for _s_ 0 _→_ _s_ 1 and
( _di,_ 0) for _s_ 1 _→_ _s_ 0. Furthermore, the least significant symbol in _x_ must be less than _d_ 1,
which is enforced by the transition ( _di, di_ ) ending in the non-accepting state _s_ 1.


11


### **2.3.2 Recognizing the Addition Relation**

In order to recognize the addition relation, we require an automaton that reads three
integers represented in their canonical representation _x, y, z_, along with the sequence of
continued fraction _d_ in parallel, and accepts if [ _x_ ] _α_ + [ _y_ ] _α_ = [ _z_ ] _α_ . To construct this automaton, we use an idea given by Luke Schaeffer to encode information about the required
difference in values within the states of the automaton. Recall that ( _qn_ ) _n≥_ 0 is the sequence
of denominators of the convergents of _α_, and is used as place values for the numeration
system. To work on parallel inputs, we pad the smaller inputs with leading 0’s so that
_|x|_ = _|y|_ = _|z|_ = _k_ . We let


_x_ = _xk−_ 1 _xk−_ 2 _· · · x_ 0 _,_

_y_ = _yk−_ 1 _yk−_ 2 _· · · y_ 0 _,_ and
_z_ = _zk−_ 1 _zk−_ 2 _· · · z_ 0 _._


We also define _w_ = _wk−_ 1 _wk−_ 2 _· · · w_ 0 where _wi_ = _zi −_ ( _xi_ + _yi_ ) for all 0 _≤_ _i < k_ . Note that
the integer value represented by any sequence _u_ = _uk−_ 1 _· · · u_ 0 is [ _u_ ] _α_ = [�] 0 _≤i<k_ _[q][i][u][i]_ [.]

For ease of notation, we say that the automaton reads a pair of parallel inputs ( _d, w_ )
instead of the 4-tuple ( _d, x, y, z_ ). This does not affect the result as we are only concerned
with the difference _zi −_ ( _xi_ + _yi_ ) instead of their actual values.

### **2.3.3 States and Transitions of the Adder**


We label the states with a pair of integers ( _r, s_ ). We denote the adder automaton by the
tuple _A_ = ( _Q,_ ∆ _,_ ( _r_ 0 _, s_ 0) _, F, δ_ ), where _Q_ is the set of states ( _r, s_ ) for all _r, s ∈{−_ 1 _,_ 0 _,_ 1 _}_, _F_ =
_{_ ( _r, s_ ) _∈_ _Q_ : _s_ = 0 _}_ is the set of final states, ( _r_ 0 _, s_ 0) is the initial state, and _δ_ is the transition
function extended to the domain _Q ×_ ∆ _[∗]_ as usual. We construct the automaton such that
if we start from the state ( _r, s_ ) and read the input ( _di, wi−_ 1)( _di−_ 1 _, wi−_ 2) _· · ·_ ( _d_ 1 _, w_ 0), then
we reach an accepting state if and only if


     
_qjwj_ = _rqi−_ 1 + _sqi._ (2.1)

0 _≤j<i_


Intuitively, we model the states ( _r, s_ ) such that the remaining sequence of input evaluates to the difference _rqi−_ 1 + _sqi_ . Before we proceed, there are two crucial observations.
In the canonical representation, every non-negative integer has a unique representation.
Therefore, a representation of the form _u_ = `10` _[k]_ evaluates to [ _u_ ] _α_ = _qk_, analogous to
a representation in base _b_ of the form `10` _[∗]_ being a power of _b_ . Hence, we have that

_−_ 2 _qi_ + 2 _≤_ [ _wi−_ 1 _wi−_ 2 _· · · w_ 0] _α_ _≤_ _qi −_ 1.


12


Furthermore, we note that _r_ 0 = _s_ 0 = 0, since we want _A_ to accept if and only if
�0 _≤i<k_ _[q][i][w][i]_ [=] [0][.] [For] [the] [same] [reason,] [we] [must] [have] _[δ]_ [((0] _[,]_ [ 0)] _[,]_ [ 0)] [=] [(0] _[,]_ [ 0)][,] [that] [is,] [in] [the]

initial state the transition on reading the pair ( _di,_ 0) keeps the DFA in the same state.
Note that although the input being read is a pair ( _di_ +1 _, wi_ ), yet to decide the transition
we are only concerned with how _wi_ is related to _di_ +1. Therefore, for ease of notation, we
write _δ_ (( _r, s_ ) _, wi_ ) instead of _δ_ (( _r, s_ ) _,_ ( _di_ +1 _, wi_ )).


Figure 2.2: Automaton recognizing an Ostrowski addition relation.


**Theorem 2.2.** _If the automaton in Figure 2.2 is to process an input of length i:_ _wi−_ 1 _· · · w_ 0 _,_
_starting in an arbitrary state_ ( _r, s_ ) _for r, s ∈{−_ 1 _,_ 0 _,_ 1 _}, then the transitions from state_ ( _r, s_ )
_that_ _may_ _lead_ _to_ _an_ _accepting_ _state_ _are_ _of_ _the_ _form_ _wi−_ 1 = _r_ + _sdi −_ _t_ _for_ _t_ _∈{−_ 1 _,_ 0 _,_ 1 _},_
_and_ _the_ _destination_ _state_ _is_ ( _s, t_ ) _._


_Proof._ After reading in the first symbol _wi−_ 1, the sum of the remaining input is bounded


13


as follows:




_−_ 2 _qi−_ 1 + 2 _≤_




 
_qjwj_ _≤_ _qi−_ 1 _−_ 1 _._

0 _≤j<i−_ 1



The upper bound is achieved when all _xj, yj_ are 0 for _j_ _< i_ _−_ 1 and [ _zi−_ 2 _· · · z_ 0] _α_ = _qi−_ 1 _−_ 1,
while the lower bound is achieved when all _zj_ are 0 and the _xj_ ’s and _yj_ ’s both evaluate
to _qi−_ 1 _−_ 1. Combining these bounds with the definition of a state in Equation (2.1) and
separating out the immediate next transition, we get


_−_ 2 _qi−_ 1 + 2 _≤_ ( _rqi−_ 1 + _sqi_ ) _−_ _wi−_ 1 _qi−_ 1 _≤_ _qi−_ 1 _−_ 1 _._


Therefore, for the upper bound on _wi−_ 1 we have


_wi−_ 1 _qi−_ 1 _≤_ _rqi−_ 1 + _sqi_ + 2 _qi−_ 1 _−_ 2

_≤_ _rqi−_ 1 + _s_ ( _diqi−_ 1 + _qi−_ 2) + 2 _qi−_ 1 _−_ 2
_≤_ ( _r_ + _sdi_ + 2) _qi−_ 1 + _sqi−_ 2 _−_ 2 _._


For _s >_ 0, we have


_wi−_ 1 _qi−_ 1 _≤_ ( _r_ + _di_ + 2) _qi−_ 1 + _qi−_ 2 _−_ 2 _._


Since _wi−_ 1 = _zi−_ 1 _−_ ( _xi−_ 1 + _yi−_ 1), we also have that _wi−_ 1 _≤_ _di_ . Hence, in this case we get


_wi−_ 1 _qi−_ 1 _≤_ ( _r_ + _sdi_ + 1) _qi−_ 1
= _⇒_ _wi−_ 1 _≤_ ( _r_ + _sdi_ + 1) _._


For _s ≤_ 0, we have


_wi−_ 1 _qi−_ 1 _≤_ ( _r_ + _sdi_ + 2) _qi−_ 1 + _sqi−_ 2 _−_ 2

_<_ ( _r_ + _sdi_ + 2) _qi−_ 1
= _⇒_ _wi−_ 1 _≤_ ( _r_ + _sdi_ + 1) _._


Hence, we get the upper bound _wi−_ 1 _≤_ ( _r_ + _sdi_ + 1). For the lower bound, consider


_wi−_ 1 _qi−_ 1 _≥_ _rqi−_ 1 + _sqi −_ _qi−_ 1 + 1

_≥_ _rqi−_ 1 + _sdiqi−_ 1 + _sqi−_ 2 _−_ _qi−_ 1 + 1
_≥_ ( _r_ + _sdi −_ 1) _qi−_ 1 + _sqi−_ 2 + 1
= _⇒_ _wi−_ 1 _≥_ ( _r_ + _sdi −_ 1) _._


14


Therefore, we have the following bounds on _wi−_ 1.


_r_ + _sdi −_ 1 _≤_ _wi−_ 1 _≤_ _r_ + _sdi_ + 1 _._ (2.2)


Hence, all transitions are of the form _r_ + _sdi_ _−_ _t_ for some _t_ _∈{−_ 1 _,_ 0 _,_ 1 _}_ . Furthermore,
consider the transition _r_ + _sdi−t_ originating at state ( _r, s_ ). If we separate out the immediate
next transition, we have that


    
_qjwj_ + _wi−_ 1 _qi−_ 1 = _rqi−_ 1 + _sqi_

0 _≤j<i−_ 1


    
_qjwj_ = _rqi−_ 1 + _sqi −_ ( _r_ + _sdi −_ _t_ ) _qi−_ 1

0 _≤j<i−_ 1

= _s_ ( _diqi−_ 1 + _qi−_ 2) _−_ ( _sdi −_ _t_ ) _qi−_ 1
= _sqi−_ 2 + _tqi−_ 1 _._


This essentially gives us the transition function,


_δ_ (( _r, s_ ) _, r_ + _sdi −_ _t_ ) = ( _s, t_ ) for all _t ∈{−_ 1 _,_ 0 _,_ 1 _}._ (2.3)


The initial state is (0 _,_ 0). From Theorem 2.2, it follows that there are only 9 states
required, for _r, s_ _∈{−_ 1 _,_ 0 _,_ 1 _}_ and each of them has three transitions from it, of the form
_r_ + _sdi −_ _t_ for _t_ _∈{−_ 1 _,_ 0 _,_ 1 _}_ . We provide this automaton in Figure 2.2, where states are
labeled ( _r, s_ ) and a transition from state ( _r, s_ ) to state ( _s, t_ ) is labeled _wi−_ 1 = _r_ + _sdi −_ _t_ .
In the next section, we show that two of these states are never part of an accepting path,
and hence, they can be removed.

### **2.3.4 Eliminating Redundant States**


Observe that the bound in Equation (2.2) can be improved for specific values of _r_, _s_ and
_t_ . First, we have that _wi−_ 1 _≤_ _di_ . Therefore, all transitions labeled _di_ + 1 and _di_ + 2 can be
removed. Next, consider the initial state (0 _,_ 0). From this state we cannot have a transition
with _wi−_ 1 _<_ 0, because the maximum value that _zi−_ 2 _· · · z_ 0 can take is _qi−_ 1 _−_ 1 and the
sum required to close the gap will be _qi−_ 1, implying that it will never lead to an accepting
state. Hence, the transition _−_ 1 from (0 _,_ 0) to (0 _,_ 1) can also be removed.


After removing these transitions, the non-final state (1 _,_ 1) does not have a transition to
any other state, so it can be removed along with all its transitions. Since _wi−_ 1 = 0 implies


15


that _zi−_ 1 = _di_ and _zi−_ 2 = 0, we now consider state (0 _,_ 1). The only outgoing transition from
this state is to state (1 _,_ 0) labeled _di_ . In any canonical representation _u_ = _ui−_ 1 _ui−_ 2 _· · · u_ 0,
we have _u_ 0 _< d_ 1; therefore, if we take the transition _di_ from (0 _,_ 1), there must exist another
transition from (1 _,_ 0) with _wi−_ 2 _≤_ 0. The only such transition is 0, which takes us back
to (0 _,_ 1). Therefore, there is no path from state (0 _,_ 1) that leads to an accepting state,
implying that the state can be removed. The minimized adder is given in Figure 2.3.


Figure 2.3: Minimized Ostrowski adder.


In the next chapter, we present an implementation of the Ostrowski adder and integrate
it with `Walnut`, automatic theorem-proving software written by Hamoon Mousavi [36]. Our
implementation considers the case where _α_ is a quadratic irrational number. The more
general implementation for an arbitrary real _α_ requires encoding the terms of the continued
fraction of _α_ and reading it in parallel with the three inputs _x, y, z_ of the addition relation.
We discuss this further in Section 5.2.


16


# **Chapter 3** **Implementation Details**

To decide properties of Ostrowski-automatic sequences that are expressible in first-order
logic, the adder must be expressed in a machine-readable format. `Walnut` has the feature
to generate a base- _b_ adder for any _b_ _≥_ 2. In [37], Mousavi et al. extended `Walnut` by
providing an implementation of a Fibonacci adder. In this chapter, we extend it further
and generalize this feature to be able to generate any Ostrowski- _α_ numeration system for
quadratic irrationals _α_ .


An adder in `Walnut` is an automaton that takes in 3 inputs _x, y, z_ in parallel, and
accepts if and only if _x_ + _y_ = _z_ . Since the alphabet for the representations is finite, and
transitions in the constructed adder (see Figure 2.3) depend on _wi_ = _zi_ _−_ _xi_ _−_ _yi_, we
model the transitions as triples ( _xi, yi, zi_ ). For example, for an alphabet _{_ 0 _,_ 1 _}_ and _wi_ = 0,
the transitions will be (0 _,_ 0 _,_ 0), (0 _,_ 1 _,_ 1) and (1 _,_ 0 _,_ 1). Since the current implementation
is restricted to a 3-input automaton, we implement the adder for the case where _α_ is a
quadratic irrational.

## **3.1 Working with Walnut**


To understand the preliminaries about `Walnut` and how it works, see [36]. We recall
that a custom numeration system can be introduced in `Walnut` by giving it the automata
recognizing a canonical representation in that system, and the addition relation. In theory,
the comparison automaton is also required, that is, recognizing ( _x, y_ ) : _x_ _<_ _y_ ; however, if
representations are canonical then a simple lexicographical comparison suffices.


In this chapter, we write a module that generates the representation and addition automata for any Ostrowski- _α_ numeration system for quadratic irrational _α_, using 3 input


17


parameters: a name for the numeration system, the _preperiod_, and the _period_ of the continued fraction of _α_ . The Walnut version equipped with this implementation supports a
new command `ost` . To create a numeration system based on some quadratic irrational _α_,
one can simply use the `ost` command with the desired parameters. An example is given
below.


**Example 3.1.** To generate the Fibonacci numeration system, we have _α_ = 1 _/φ_ [2] = [0; 2 _,_ 1].
So the preperiod is `[0` `2]` and the period is `[1]` . Hence, we use the following command,
which generates the required representation and addition automata.

```
  ost fib [0 2] [1];

```

Now one can use this numeration system in predicates like usual:

```
  eval test "?msd_fib <predicate>";

|Variable|Initialized value|Description|
|---|---|---|
|_q_0<br>_Q_<br>_F_<br>queue<br>_δ_<br>_η_<br>_d_|((0_,_ 0)_,_ 0_,_ 0)<br>_{q_0_}_<br>_{}_<br>_{}_<br>_{}_<br>Speciﬁed by Figure 2.3<br>[_d_1_, . . ., dm, dm_+1_, . . ., dm_+_n_]|Denotes a state of the NFA.<br>Denotes the set of all states of the NFA.<br>Denotes the set of ﬁnal states of the NFA.<br>BFS queue used to explore new states.<br>Transition function for the NFA.<br>Transition function for the 4-input adder.<br>Continued fraction expansion of _α_.|


```

Table 3.1: Global variables for the adder generation algorithm.

## **3.2 Generation Algorithm**


To generate the 3-input adder for a given set of parameters: the preperiod and the period,
we start simultaneously in all states in the 4-input automaton (see Figure 2.3) and traverse
through the states that are reachable in a breadth-first fashion. This creates an NFA
_M_ = ( _Q,_ Σ _, δ, q_ 0 _∈_ _Q, F_ _⊆_ _Q_ ), which we later determinize and minimize to produce the
final adder.


Let _α_ be a quadratic irrational number, and let the continued fraction of _α_ have preperiod [ _d_ 1 _, . . ., dm_ ] and period [ _dm_ +1 _, . . ., dm_ + _n_ ]. A node (state) in the NFA is defined as a


18


triplet ( _b, is, ic_ ), where _b_ = ( _rb, sb_ ) represents one of the seven states in Figure 2.3, and
1 _≤_ _is, ic_ _≤_ _m_ + _n_ represent respectively the starting index and current index of the corresponding value in the continued fraction of _α_ . We denote the transition function of the
minimized 4-input adder by _η_, so that _η_ (( _r, s_ ) _, r_ + _sdi_ _−_ _t_ ) = ( _s, t_ ). For ease of notation, we denote by _η_ (( _r, s_ ) _, ∗_ ) the set of all states ( _s, t_ ) such that there exists a transition
( _r, s_ ) _→_ ( _s, t_ ).


We present the algorithm as a set of three procedures. Informally, the algorithm constructs an NFA that accepts the desired continued fraction and intersects it with the
automaton in Figure 2.3. The main procedure is Procedure 1 - GenerateStates, which
calls two subroutines AddTransition and MarkFinalStates. The NFA is then minimized using Hopcroft’s algorithm [32].


_Remark._ The initial values of the global variables that are accessible by all procedures are
given in Table 3.1.


Procedure 1  - GenerateStates  - starts with the initial state, takes _ϵ_ transitions to
all states where the input may start, and performs a breadth-first search over all possible
expected inputs, creating all the required states and adding all the transitions.


**Procedure** **1** GenerateStates

1: **for** _i ←_ 1 to _m_ + _n_ **do**
2: _q_ _←_ ((0 _,_ 0) _, i, i_ )
3: _δ_ ( _q_ 0 _, ϵ_ ) _←_ _δ_ ( _q_ 0 _, ϵ_ ) _∪{q}_
4: _Q ←_ _Q ∪{q}_
5: queue.push( _q_ )
6: **end** **for**
7: **while** queue = _{}_ **do**
8: _q_ = (( _r, s_ ) _, is, ic_ ) _←_ queue _._ pop()
9: **for** ( _s, t_ ) _∈_ _η_ (( _r, s_ ) _, ∗_ ) **do**
10: **if** _ic_ _>_ 1 **then**
11: AddTransition( _q, s, t, ic −_ 1)
12: **end** **if**
13: **if** _ic_ = _m_ + 1 **then**
14: AddTransition( _q, s, t, m_ + _n_ )
15: **end** **if**
16: **end** **for**
17: **end** **while**

18: MarkFinalStates


19


Procedure 2  - AddTransition  - adds a transition in the NFA. If the required destination state exists, then we only add the appropriate transition; otherwise, we also create
the new state and push it to the queue. This ensures that we explore all possible paths
from the new state in the breadth-first search.


**Procedure** **2** AddTransition( _q, s, t, index_ )

1: _u ←_ (( _s, t_ ) _, is, idx_ )
2: _δ_ ( _q, r_ + _sdidx −_ _t_ ) _←_ _δ_ ( _q, r_ + _sdidx −_ _t_ ) _∪{u}_
3: **if** _u_ _∈/_ _Q_ **then**
4: _Q ←_ _Q ∪{u}_
5: queue.push( _u_ )
6: **end** **if**


Procedure 3 – MarkFinalStates adds the final states to _F_ . Recall from Section 2.3.2
that a state with label ( _r, s_ ) is final if _s_ = 0. Therefore, in the NFA, we mark those states
_q_ = (( _r, s_ ) _, is, ic_ ) as final, for which _s_ = 0 and _ic_ = 1. The latter condition is required in
order to make sure we completely read the input.


**Procedure** **3** MarkFinalStates

1: **for** _q_ _∈_ _Q_ **do**
2: _q_ = (( _r, s_ ) _, is, ic_ )
3: **if** _s_ = 0 and _ic_ = 1 **then**
4: _F_ _←_ _F_ _∪{q}_
5: **end** **if**
6: **end** **for**

## **3.3 Mechanical Verification of the Adder**


In [37], the authors show that the generated adder can itself be verified mechanically. To
show that an adder _A_ specifies a function _A_ ( _x, y_ ), we assert that there is exactly one sum
of _x_ and _y_ using the predicates


_∀x_ _∀_ _y_ _∃z_ _A_ ( _x, y, z_ ) _,_ and (3.1)

_∀x_ _∀_ _y_ _∀u_ _∀v_ ( _A_ ( _x, y, u_ ) _∧A_ ( _x, y, v_ )) = _⇒_ _u_ = _v._ (3.2)


To check associativity, we use the predicate


_∀x_ _∀y_ _∀z_ _∀w_ _∀r_ _∀s_ _∀t_ ( _A_ ( _x, y, r_ ) _∧A_ ( _r, z, t_ ) _∧A_ ( _y, z, s_ )) = _⇒A_ ( _x, s, t_ ) _._


20


Next, we can show that the function _A_ ( _x, y_ ) indeed performs addition using induction.
First, we check that for all _x_, _A_ ( _x,_ 0) = _x_ . This translates to the predicate


_∀x_ _∀y_ _A_ ( _x,_ 0 _, y_ ) _⇐⇒_ _x_ = _y._


We note that the _successor_ can be defined in first-order logic. The following predicate
asserts that _y_ is a successor of _x_ if _x_ _<_ _y_ and there do not exist any integers between _x_
and _y_ .

Succ( _x, y_ ) := ( _x < y_ ) _∧_ ( _∀z_ _z_ _≤_ _x ∨_ _z_ _≥_ _y_ ) _._


Finally, we induct using the definition of the successor above.


_∀x_ _∀y_ _∀z_ _∀u_ _∀v_ (Succ( _y, u_ ) _∧_ Succ( _z, v_ )) = _⇒_ ( _A_ ( _x, y, z_ ) _⇐⇒A_ ( _x, u, v_ )) _._

## **3.4 Examples**


We show how the commands work using the Fibonacci numeration system as an example.
We already saw how to generate this system in Example 3.1. Now we provide a more
complete set of commands to create and verify an adder. We copy the adder automaton
file `Custom` `Bases/msd_fib_addition.txt` in the `Automata` `Library` directory and name
it `Adder.txt` for the below commands to work.






|Generation|ost fib [0 2] [1];|
|---|---|
|Veriﬁcation|`eval Function "?msd_fib`<br>`(Ax,y Ez $Adder(x,y,z)) &`<br>`(Ax,y,u,v ($Adder(x,y,u) & $Adder(x,y,v)) => u = v)";`<br>`def Succ "?msd_fib x < y & (Az (z <= x) | (z >= y))";`<br>`eval BaseCase "?msd_fib Ax,z ((x + 0 = z) <=> (x = z))";`<br>`eval Induction "?msd_fib Ax,y,z,u,v`<br>`($Succ(y, u) & $Succ(z, v)) =>`<br>`((x + y = z) <=> (x + u = v))";`|



Table 3.2: `Walnut` commands to generate and verify an Ostrowski adder.


Both the predicates `BaseCase` and `Induction` evaluate to true, showing that the generated automaton indeed recognizes the addition relation.


21


# **Chapter 4** **Applications**

In this chapter, we discuss several applications of our work in the area of combinatorics on
words.

## **4.1 Repetition Threshold for Balanced Words**


In a paper by Rampersad et al. [46], the authors conjectured that the smallest possible
critical exponent of an infinite balanced word over a _k_ -letter alphabet is ( _k −_ 2) _/_ ( _k −_ 3)
for all _k_ _≥_ 5. We resolve this result for all _k_ _≤_ 8, using a formulation of first-order logic
and machine computation supported by the decision procedure developed in Chapter 2.

### **4.1.1 Definitions**


We say that a word _x_ is a _factor_ of the word _w_ if _x_ appears as a contiguous subword inside
_w_ . Let Fac( _w_ ) denote the set of all factors of _w_ . We begin with some definitions that are
used throughout this chapter.


**Definition** **4.1.** A word _w_ over the alphabet Σ is _balanced_ if for every symbol _a ∈_ Σ, and
every pair of words _u_, _v_ _∈_ Fac( _w_ ) with _|u|_ = _|v|_, we have _||u|a −|v|a| ≤_ 1.


**Definition** **4.2.** _Sturmian_ _words_, denoted by **c** _α,β_, can be defined in terms of two real
parameters _α, β_ with 0 _≤_ _α, β_ _<_ 1, and _α_ irrational as follows:


**c** _α,β_ [ _n_ ] := _⌊α_ ( _n_ + 1) + _β⌋−⌊αn_ + _β⌋._


22


A Sturmian word is called _characteristic_ if _β_ = 0, and is written as **c** _α_ . In this case, it
is well-known that an alternative characterization for these words can be given in terms of
the continued fraction expansion of _α_ = [ _d_ 0 _, d_ 1 _, d_ 2 _, . . ._ ] where _di_ _∈_ N for _i_ _≥_ 0 and _di_ _≥_ 1
for _i_ _≥_ 1. Then **c** _α_ is produced as the limit of the sequence of _standard_ _words_ _sn_ defined
as follows:

_s_ 0 = 0 _,_ _s_ 1 = 0 _[d]_ [1] _[−]_ [1] 1 _,_ _sn_ = _s_ _[d]_ _n_ _[n]_ _−_ 1 _[s][n][−]_ [2] [for] _[n][ ≥]_ [2] _[.]_


The class of Sturmian words and the class of infinite aperiodic balanced words coincide
over a binary alphabet. Vuillon [58] provides a survey on some previous work on balanced
words, and Berstel et al. [7] provide a survey on Sturmian words.


**Definition** **4.3.** Let _w_ = _w_ 0 _w_ 1 _· · · wn−_ 1 be a finite word of length _n_ . Then _p_ _∈_ N is a
_period_ of _w_ if _wi_ = _wi_ + _p_ for all _i_ with 0 _≤_ _i < n −_ _p_ .


We say that a word _u_ has _exponent_ _e_ and write _u_ = _z_ _[e]_, where _e_ = _|u|/p_ is a positive
rational number, and _z_ is the prefix of _u_ of length _p_ . A word may have multiple periods
and exponents. We say _u_ is _primitive_ if its only integer exponent is 1. If _u_ is a finite
nonempty word, then _u_ _[ω]_ denotes the infinite word _uuu · · ·_ .


**Example** **4.1.** The word _w_ = `alfalfa` has three periods: _p_ 1 = 3, _p_ 2 = 6, and _p_ 3 = 7.
The corresponding exponents are _e_ 1 = 7 _/_ 3, _e_ 2 = 7 _/_ 6, and _e_ 3 = 1. In this example, _w_ is a
primitive word since its only integer exponent is 1.


Rampersad et al. [46] gave a method to construct infinite balanced words from binary
Sturmian words, using a characterization of recurrent aperiodic balanced words given by
Hubert [33]. Their method is based on the notion of the constant gap property.


**Definition** **4.4.** An infinite word **w** has the _constant_ _gap_ _property_ if, for each symbol _a_,
there is a positive integer _d_ such that the distance between successive occurrences of _a_ in
**w** is always _d_ .


For example, (0102) _[ω]_ = 010201020102 _· · ·_ has the constant gap property because the
distance between consecutive 0’s is always 2, while the distance between consecutive 1’s
(resp., 2’s) is always 4.


**Definition** **4.5.** The _critical_ _exponent_ of an infinite word _w_ is defined to be the supremum
of the set of all rational numbers _e_ such that there exists a finite nonempty factor of _w_
with exponent _e_ .


**Definition** **4.6.** The _repetition_ _threshold_ on an alphabet of size _k_ is the infimum of the set
of exponents _e_ such that there exists an infinite word that avoids greater than _e_ -powers.


23


### **4.1.2 Constructing Balanced Words from Sturmian Words**



The authors of [46] constructed certain infinite balanced words over the alphabet Σ _k_ =
_{_ 0 _, . . ., k_ _−_ 1 _}_, denoted by **x** _k_, for 3 _≤_ _k_ _≤_ 10. Their construction uses characteristic
Sturmian words **c** _α_ and a pair of constant gap _√_ words **y** and **y** _[′]_, where _α_, **y** and **y** _[′]_ are
carefully chosen (see Table 4.1). Here _ϕ_ = (1+ 5) _/_ 2 is the golden ratio. The authors also



_√_



carefully chosen (see Table 4.1). Here _ϕ_ = (1+ 5) _/_ 2 is the golden ratio. The authors also

_√_

proved that _E_ ( **x** 3) = 2 + 2 _[E]_ [(] **[x]** [4][)] [=] [1 +] _[ϕ]_ [furthermore,] [they] [showed] [that] _[E]_ [(] **[x]** [3][)] [is]

[and] [;]



_√_



proved that _E_ ( **x** 3) = 2 + 22 [and] _[E]_ [(] **[x]** [4][)] [=] [1 +] _[ϕ]_ 2 [;] [furthermore,] [they] [showed] [that] _[E]_ [(] **[x]** [3][)] [is]

the least possible critical exponent over an alphabet of 3 symbols. A proof that the critical
exponent for **x** 4 is actually minimal was given by Peltom¨aki.


































|k|c.f.<br>√|α|y|y′|
|---|---|---|---|---|
|3<br>4<br>5<br>6<br>7<br>8<br>9<br>10|2_ −_1<br>1_/ϕ_2<br>_√_<br>2_ −_1<br>(78_ −_2<br>_√_<br>6)_/_101<br>(63_ −_<br>_√_<br>10)_/_107<br>(23 +<br>_√_<br>2)_/_31<br>(23_ −_<br>_√_<br>2)_/_31<br>(109 +<br>_√_<br>13)_/_138|[0; 2]<br>[0; 2_,_ 1]<br>[0; 2]<br>[0; 1_,_ 2_,_ 1_,_ 1_,_ 1_,_ 1_,_ 1_,_ 2]<br>[0; 1_,_ 1_,_ 3_,_ 1_,_ 2_,_ 1]<br>[0; 1_,_ 3_,_ 1_,_ 2]<br>[0; 1_,_ 2_,_ 3_,_ 2]<br>[0; 1_,_ 4_,_ 2_,_ 3]|(01)_ω_<br>(01)_ω_<br>(0102)_ω_<br>0_ω_<br>(01)_ω_<br>(01)_ω_<br>(01)_ω_<br>(01)_ω_|2_ω_<br>(23)_ω_<br>(34)_ω_<br>(123415321435)_ω_<br>(234526432546)_ω_<br>(234526732546237526432576)_ω_<br>(234567284365274863254768)_ω_<br>(234567284963254768294365274869)_ω_|



Table 4.1: Parameters _α_, _y_, and _y_ _[′]_ for construction of balanced words **x** _k_ .


To prove that these words **x** _k_ do indeed achieve the claimed critical exponent, we use
the computational approach based on the methods of Du et al. [24, 37]. Using Theorems 4.1
and 4.2, we can construct a DFAO for each of the balanced words **x** _k_ . Due to the absence of
an implementation of numeration systems based on these irrational numbers, the authors
in [46] left the proofs for 5 _≤_ _k_ _≤_ 10 as an open problem. We use our implementation
given in Chapter 3 to prove the results for 5 _≤_ _k_ _≤_ 8. For _k_ = 9 and 10, the memory
requirements made the computation infeasible on a machine with 400GB of memory. In
theory, the results might be provable on a machine with more memory.


**Theorem** **4.1.** _[1,_ _Theorem_ _9.1.15]_ _Let_ _N_ _≥_ 1 _be_ _an_ _integer_ _with_ _Ostrowski-α_ _representa-_
_tion_ _bj · · · b_ 0 _._ _Then_ **c** _α_ [ _N_ ] = 1 _if_ _and_ _only_ _if_ _bj · · · b_ 0 _ends_ _with_ _an_ _odd_ _number_ _of_ 0 _’s._


**Theorem** **4.2.** _[46,_ _Theorem_ _12]_ _Let_ _α_ _be_ _a_ _quadratic_ _irrational_ _and_ _let_ **c** _α_ _be_ _the_ _char-_
_acteristic_ _Sturmian_ _word_ _with_ _slope_ _α._ _Let_ **x** _be_ _any_ _word_ _obtained_ _by_ _replacing_ _the_ 0 _’s_ _in_
**c** _α_ _with_ _a_ _periodic_ _sequence_ **y** _and_ _replacing_ _the_ 1 _’s_ _with_ _a_ _periodic_ _sequence_ **y** _[′]_ _._ _Then_ **x** _is_
_Ostrowski_ _α-automatic._


24


_Proof._ Let _p_ and _p_ _[′]_ be the periods of words _y_ and _y_ _[′]_ respectively. For a positive integer _n_,
the value of **x** [ _n_ ] depends on


1. the value of **c** _α_ [ _n_ ],


2. the number of 0’s modulo _p_ in the length- _n_ prefix of **c** _α_ [ _n_ ], and


3. the number of 1’s modulo _p_ _[′]_ in the length- _n_ prefix of **c** _α_ [ _n_ ].


Let _bjbj−_ 1 _· · · b_ 0 be the Ostrowski- _α_ representation of _n_ . By [1, Lemma 9.1.9 and Theorem 9.1.13], we have


_|_ **c** _α_ [1 _..n_ ] _|_ 0 = _bj_ ( _qj_ _−_ _pj_ ) + _bj−_ 1( _qj−_ 1 _−_ _pj−_ 1) + _· · ·_ + _b_ 0( _q_ 0 _−_ _p_ 0) _,_ (4.1)
_|_ **c** _α_ [1 _..n_ ] _|_ 1 = _bjpj_ + _bj−_ 1 _pj−_ 1 + _· · ·_ + _b_ 0 _p_ 0 _._ (4.2)


Here _pi_ and _qi_ are the numerators and denominators of the convergents of _α_ (see Equations (1.1) and (1.2)). Since _α_ is a quadratic irrational, its continued fraction is ultimately
periodic, implying that the sequences (( _qi_ _−_ _pi_ ) mod _p_ ) _i≥_ 0 and ( _pi_ mod _p_ _[′]_ ) _i≥_ 0 are ultimately
periodic. Based on this periodicity, we can construct an automaton that computes the word
**x** _k_ .

### 4.1.3 Determining the Critical Exponents of x k


For each of the words **x** _k_ constructed using the parameters in Table 4.1, we perform the
following procedure to determine its critical exponent. Note that the values of the critical
exponents were already conjectured by the authors in [46].


1. Create the required Ostrowski numeration system _N_ .


2. Construct the _N_ -automaton producing **x** _k_ .


3. Assert with first-order predicates that the maximum possible exponent of a subword
in **x** _k_ is _[k]_ _k_ _[−]_ _−_ [2] 3 [.]


We observe that the DFAO for the words **x** _k_ for 6 _≤_ _k_ _≤_ 10 are smaller in size if we
construct them in LSD-first notation instead of MSD-first. Therefore, all commands below
follow the LSD-first notation.


We now present the commands that resolve the conjecture for 5 _≤_ _k_ _≤_ 8. The balanced word **x** _k_ is denoted by `Xk` in the following commands. First, we create the required
numeration systems for 5 _≤_ _k_ _≤_ 10.


25


```
  ost ns5 [0] [2];
  ost ns6 [0 1 2 1 1] [1 1 1 2];
  ost ns7 [0 1 1 3] [1 2 1];
  ost ns8 [0 1 3 1] [2];
  ost ns9 [0 1 2 3] [2];
  ost ns10 [0 1 4 2] [3];

```

Next, we show the commands to verify the critical exponent for each **x** _k_ . As an example,
we show the commands for **x** 6. For other words, the commands are similar and can be found
[on Github.](https://github.com/aseemrb/Walnut/) The claimed value of the critical exponent is the rational number ( _k−_ 2) _/_ ( _k−_ 3),
and so, we assert the following two statements using first-order predicates.


1. There exist integers _i, p ≥_ 1 such that for all _j_ with ( _k −_ 3) _j_ _< p_, we have **x** [ _i_ + _j_ ] =
**x** [ _i_ + _j_ + _p_ ]. In other words, there exists a subword that has exponent ( _k −_ 2) _/_ ( _k −_ 3).
In `Walnut`, for **x** 6 we write:

```
       eval CritExp "?lsd_ns6 Ei,p (i >= 1) & (p >= 1) &
         (Aj (3*j < p) => X6[i + j] = X6[i + j + p])";

```

2. There do not exist integers _i, p_ _≥_ 1 such that for all _j_ with ( _k −_ 3) _j_ _≤_ _p_, we have
**x** [ _i_ + _j_ ] = **x** [ _i_ + _j_ + _p_ ]. In other words, there does not exist a subword that has
exponent greater than ( _k −_ 2) _/_ ( _k −_ 3). For **x** 6 we write the predicate:

```
       eval CritExp "?lsd_ns6 ~Ei,p (i >= 1) & (p >= 1) &
         (Aj (3*j <= p) => X6[i + j] = X6[i + j + p])";

```

Both these predicates produce the `true` automaton for all 5 _≤_ _k_ _≤_ 8, proving the result.
For reference, in Table 4.2 we provide the number of states in the DFAO, the approximate
amount of memory consumed, and the time taken by the computation for each **x** _k_ . We
also provide below some specific factors of the words **x** _k_ for 6 _≤_ _k_ _≤_ 8 that realize the
critical exponent ( _k −_ 2) _/_ ( _k −_ 3) as their exponent.


_•_ The factor of **x** 6 = 1203410530214 _· · ·_, **x** 6[7 _.._ 10] = 0530, has exponent 4/3.


_•_ The factor of **x** 7 = 2031405216041 _· · ·_, **x** 7[2 _.._ 6] = 03140, has exponent 5/4.


_•_ The factor of **x** 8 = 2340526713254 _· · ·_, **x** 8[1 _.._ 6] = 234052, has exponent 6/5.


26


|k|States|Memory|Time|
|---|---|---|---|
|5<br>6<br>7<br>8<br>9<br>10|24<br>210<br>591<br>781<br>780<br>1458|2 GB<br>40 GB<br>150 GB<br>360 GB<br>—<br>—|30 seconds<br>5 minutes<br>45 minutes<br>2 hours<br>—<br>—|


Table 4.2: Computational statistics for predicates involving **x** _k_ .


We leave it as an open problem to compute the proofs for **x** 9 and **x** 10. Ideally, we
require a result that will prove or disprove the conjecture in its entirety. This conjecture
is analogous to Dejean’s conjecture about the repetition threshold of infinite words over
a _k_ -letter alphabet [22], which was resolved in 2011 by Currie and Rampersad [20], and
independently by Rao [47].

## **4.2 Critical Exponent of Rich Words**


Palindromes are among the most widely studied repetitions in words. The class of rich
words - those words that contain, as factors, the maximum possible number of distinct
palindromes, was introduced in [10, 21, 29]. Since then, rich words have received much
attention in the combinatorics on words literature; see, for example, [13, 30, 56]. Yet, there
are still numerous interesting open problems concerning repetitions in rich words.


**Example** **4.2.** The word 00010110 is rich because it contains 8 distinct nonempty palindromes: 0 _,_ 00 _,_ 000 _,_ 1 _,_ 010 _,_ 101 _,_ 11, and 0110. The word 00101100 is not rich because it
contains only 7 distinct palindromes.



In this section, we study lower bounds on the repetition threshold of infinite rich words
over 2 and 3-letter alphabets and construct a candidate infinite rich word over the binary

_√_

alphabet with a small critical exponent of 2 + 2 _/_ 2. This construction utilizes the frame


_√_



alphabet with a small critical exponent of 2 + 2 _/_ 2. This construction utilizes the frame
work developed in Chapter 2. Thus, our work is the first progress on an open problem
of Vesti from 2017. Recently, Rampersad et al. [45] have proved that our candidate word
indeed achieves the repetition threshold, and hence, the problem is completely resolved
for the binary case. Before presenting our results, we provide a brief overview of previous
research in this direction.



27


**Definition** **4.7.** For a given alphabet Σ, a mapping _ϕ_ on Σ _[∗]_ is an _involutive_ _antimorphism_
if _ϕ_ ( _uv_ ) = _ϕ_ ( _v_ ) _ϕ_ ( _u_ ), and _ϕ_ [2] ( _u_ ) = _u_ for all _u, v_ _∈_ Σ _[∗]_ .


Let the word _w_ be the fixed point of a given involutive antimorphism Θ. We say _w_ is
a Θ _-palindrome_ if _w_ = Θ( _w_ ). The set of Θ-palindromic factors of a word _w_ is denoted by
PalΘ( _w_ ). In 2013, Pelantov´a and Starosta introduced the idea of Θ-palindromic defect.


**Definition** **4.8.** The Θ _-palindromic_ _defect_ of a finite word _w_ is defined as


_D_ Θ( _w_ ) = _|w|_ + 1 _−_ _γ_ Θ( _w_ ) _−|_ PalΘ( _w_ ) _|,_



where _γ_ Θ( _w_ ) = _|_ - _{a,_ Θ( _a_ ) _}_ : _a_ _∈_ Σ, a occurs in _w_ and _a_ = Θ( _a_ )� _|_ . For an infinite word

_w_, the Θ-palindromic defect is the supremum of the set of _D_ Θ( _u_ ), where _u_ is a factor of _w_ .




- _{a,_ Θ( _a_ ) _}_ : _a_ _∈_ Σ, a occurs in _w_ and _a_ = Θ( _a_ )



where _γ_ Θ( _w_ ) = _|_



Pelantov´a and Starosta also proved that all recurrent words with a finite Θ-palindromic
defect contain infinitely many overlapping factors [41]. This result leads to the following
theorem.


**Theorem** **4.3.** _All_ _infinite_ _rich_ _words_ _contain_ _a_ _square._


Theorem 4.3 provides a trivial lower bound on the repetition threshold for infinite rich
words over a _k_ -letter alphabet; namely _RT_ ( _k_ ) _≥_ 2. In [57], Vesti gave both upper and
lower bounds on the length of the longest square-free rich words, and proposed the open
problem of determining the repetition threshold for infinite rich words.

### **4.2.1 Building the Candidate Rich Word r**


We construct an infinite binary rich word and determine the value of its critical exponent.
The word **r** is defined as the image of a fixed point, **r** = _τ_ ( _ϕ_ _[ω]_ (0)) = 001001100100110 _· · ·_,
where the morphisms _ϕ_ and _τ_ are given by


_ϕ_ : 0 _→_ 01 _τ_ : 0 _→_ 0
1 _→_ 02 1 _→_ 01
2 _→_ 022, 2 _→_ 011.


Observing the lengths _Li_ = _|τ_ ( _ϕ_ _[i]_ (0)) _|_ for _i_ _≥_ 0, we note that _L_ 0 = 1, _L_ 1 = 3, and
_Li_ = 2 _Li−_ 1 + _Li−_ 2 for _i ≥_ 2. This suggests that the word **r** might be _Pell-automatic_, that
is, there exists a DFAO that takes as input an integer _N_ represented in the Pell numeration
system, and outputs the symbol in **r** at index _N_ ).


28


Figure 4.1: DFAO for the infinite rich word **r** .


We guess the DFAO for the word **r** using a combination of membership and equivalence
queries as described in the _L∗_ algorithm given by Angluin [2]. Figure 4.1 represents the
constructed automaton. Before proceeding, we prove that this DFAO produces the same
word as _τ_ ( _ϕ_ _[ω]_ (0)).


Let _f_ and _g_ be the morphisms associated with the automaton in Figure 4.1. Then
_g_ ( _f_ _[ω]_ (0)) denotes the infinite word produced. The morphisms _f_ and _g_ are given by


_f_ : 0 _→_ 012 _g_ : 0 _→_ 0
1 _→_ 304 1 _→_ 0
2 _→_ 0 2 _→_ _ϵ_
3 _→_ 354 3 _→_ 1
4 _→_ 3 4 _→_ _ϵ_
5 _→_ 032 _,_ 5 _→_ 1.


**Lemma** **4.4.** _For_ _all_ _n ≥_ 2 _,_ _we_ _have_ _g_ ( _f_ _[n]_ (0)) = _g_ ( _f_ _[n][−]_ [1] (0)) _g_ ( _f_ _[n][−]_ [2] (3)) _g_ ( _f_ _[n][−]_ [1] (0)) _._


_Proof._ We prove this by induction on _n_ . For _n_ = 2, we have that


_g_ ( _f_ [2] (0)) = _g_ ( _f_ [1] (0)) _g_ (3) _g_ ( _f_ [1] (0)) = 00100 _._


So the base case holds. Next, we construct the induction hypothesis,


_H_ 1 : _g_ ( _f_ _[k]_ (0)) = _g_ ( _f_ _[k][−]_ [1] (0)) _g_ ( _f_ _[k][−]_ [2] (3)) _g_ ( _f_ _[k][−]_ [1] (0)) _, ∀k_ _≤_ _n._


29


For the inductive step, consider _g_ ( _f_ _[n]_ [+1] (0)). Using the definition of the morphisms _f_ and
_g_, we have that,


_g_ ( _f_ _[n]_ [+1] (0)) = _g_ ( _f_ _[n]_ (0)) _g_ ( _f_ _[n]_ (1)) _g_ ( _f_ _[n]_ (2))

= _g_ ( _f_ _[n]_ (0)) _g_ ( _f_ _[n][−]_ [1] (3)) _g_ ( _f_ _[n][−]_ [1] (0)) _g_ ( _f_ _[n][−]_ [1] (4)) _g_ ( _f_ _[n]_ (2))
= _g_ ( _f_ _[n]_ (0)) _g_ ( _f_ _[n][−]_ [1] (3)) _g_ ( _f_ _[n][−]_ [1] (0)) _g_ ( _f_ _[n][−]_ [2] (3)) _g_ ( _f_ _[n][−]_ [1] (0)) _._ (4.3)


Using the induction hypothesis _H_ 1 in Equation (4.3), we get


_g_ ( _f_ _[n]_ [+1] (0)) = _g_ ( _f_ _[n]_ (0)) _g_ ( _f_ _[n][−]_ [1] (3)) _g_ ( _f_ _[n]_ (0)) _._


**Lemma** **4.5.** _For_ _all_ _n ≥_ 2 _,_ _we_ _have_ _g_ ( _f_ _[n]_ (3)) = _g_ ( _f_ _[n][−]_ [1] (3)) _g_ ( _f_ _[n][−]_ [2] (0)) _g_ ( _f_ _[n][−]_ [1] (3)) _._


_Proof._ The proof is similar to that of Lemma 4.4, by induction on _n_ . For _n_ = 2, we have


_g_ ( _f_ [2] (3)) = _g_ ( _f_ [1] (3)) _g_ (0) _g_ ( _f_ [1] (3)) = 11011 _._


So the base case holds. We have the induction hypothesis,


_H_ 2 : _g_ ( _f_ _[k]_ (3)) = _g_ ( _f_ _[k][−]_ [1] (3)) _g_ ( _f_ _[k][−]_ [2] (0)) _g_ ( _f_ _[k][−]_ [1] (3)) _, ∀k_ _≤_ _n._


For the inductive step, consider _g_ ( _f_ _[n]_ [+1] (3)). Using the definition of the morphisms _f_ and
_g_, we have that


_g_ ( _f_ _[n]_ [+1] (3)) = _g_ ( _f_ _[n]_ (3)) _g_ ( _f_ _[n]_ (5)) _g_ ( _f_ _[n]_ (4))

= _g_ ( _f_ _[n]_ (3)) _g_ ( _f_ _[n][−]_ [1] (0)) _g_ ( _f_ _[n][−]_ [1] (3)) _g_ ( _f_ _[n][−]_ [1] (2)) _g_ ( _f_ _[n]_ (4))
= _g_ ( _f_ _[n]_ (3)) _g_ ( _f_ _[n][−]_ [1] (0)) _g_ ( _f_ _[n][−]_ [1] (3)) _g_ ( _f_ _[n][−]_ [2] (0)) _g_ ( _f_ _[n][−]_ [1] (3)) _._ (4.4)


Using the induction hypothesis _H_ 2 in Equation (4.4), we get


_g_ ( _f_ _[n]_ [+1] (3)) = _g_ ( _f_ _[n]_ (3)) _g_ ( _f_ _[n][−]_ [1] (0)) _g_ ( _f_ _[n]_ (3)) _._


The following theorem proves the desired equivalence.


**Theorem** **4.6.** _The_ _infinite_ _words_ _τ_ ( _ϕ_ _[ω]_ (0)) _and_ _g_ ( _f_ _[ω]_ (0)) _are_ _equal._


30


_Proof._ We prove this by a simultaneous induction on _n_ with 3 hypotheses.


_τ_ ( _ϕ_ _[k]_ (0)) = _g_ ( _f_ _[k]_ (0)) _g_ ( _f_ _[k][−]_ [1] (3)) (4.5)

_τ_ ( _ϕ_ _[k]_ (1)) = _g_ ( _f_ _[k]_ (0)) _g_ ( _f_ _[k]_ (3)) (4.6)

_τ_ ( _ϕ_ _[k]_ (2)) = _g_ ( _f_ _[k]_ (0)) _g_ ( _f_ _[k]_ [+1] (3)) (4.7)


The base case _k_ = 1 can be checked by hand. Assume that the hypotheses hold for _k_ _≤_ _n_ .
Next, we consider the following inductive steps using the definitions of _ϕ_ and _τ_ .


_τ_ ( _ϕ_ _[n]_ [+1] (0)) = _τ_ ( _ϕ_ _[n]_ (0)) _τ_ ( _ϕ_ _[n]_ (1))

= _g_ ( _f_ _[n]_ (0)) _g_ ( _f_ _[n][−]_ [1] (3)) _g_ ( _f_ _[n]_ (0)) _g_ ( _f_ _[n]_ (3)) using Equations (4.5) and (4.6)
= _g_ ( _f_ _[n]_ [+1] (0)) _g_ ( _f_ _[n]_ (3)) _._ using Lemma 4.4 _._


_τ_ ( _ϕ_ _[n]_ [+1] (1)) = _τ_ ( _ϕ_ _[n]_ (0)) _τ_ ( _ϕ_ _[n]_ (2))

= _g_ ( _f_ _[n]_ (0)) _g_ ( _f_ _[n][−]_ [1] (3)) _g_ ( _f_ _[n]_ (0)) _g_ ( _f_ _[n]_ [+1] (3)) using Equations (4.5) and (4.7)
= _g_ ( _f_ _[n]_ [+1] (0)) _g_ ( _f_ _[n]_ [+1] (3)) using Lemma 4.4 _._


_τ_ ( _ϕ_ _[n]_ [+1] (2)) = _τ_ ( _ϕ_ _[n]_ (0)) _τ_ ( _ϕ_ _[n]_ (2)) _τ_ ( _ϕ_ _[n]_ (2))

= _g_ ( _f_ _[n]_ (0)) _g_ ( _f_ _[n][−]_ [1] (3)) _g_ ( _f_ _[n]_ (0)) _g_ ( _f_ _[n]_ [+1] (3)) _g_ ( _f_ _[n]_ (0)) _g_ ( _f_ _[n]_ [+1] (3))
= _g_ ( _f_ _[n]_ [+1] (0)) _g_ ( _f_ _[n]_ [+2] (3)) using Lemmas 4.4 and 4.5 _._


This proves that the hypotheses are true. From Equation (4.5), we have


_τ_ ( _ϕ_ _[k]_ (0)) = _g_ ( _f_ _[k]_ (0)) _g_ ( _f_ _[k][−]_ [1] (3)) _._


Letting _k_ _→∞_, we get

_τ_ ( _ϕ_ _[ω]_ (0)) = _g_ ( _f_ _[ω]_ (0)) _._

### **4.2.2 Proof of Palindromic Richness**


We claim that the infinite word **r** = _g_ ( _f_ _[ω]_ (0)) = 001001100100110 _· · ·_ is rich [1] . The proof
is carried out using `Walnut` by constructing a set of predicates based on a characterization


1We learned from Edita Pelantov´a that the word **r** is a complementary symmetric Rote word [48], and
hence by [8, 42] it follows that **r** is rich. Yet, our approach is important because it lets us compute the
critical exponent of the word.


31


of rich words given by Glen et al. in [29], that is also used by Schaeffer and Shallit in [52].
We say that a word _w_ has a _unioccurrent_ suffix _s_ if _s_ is not a factor of any proper prefix
of _w_ . The following theorem provides the characterization.


**Theorem** **4.7.** _(Glen_ _et_ _al._ _[29])_ _A_ _word_ _w_ _is_ _rich_ _if_ _and_ _only_ _if_ _every_ _prefix_ _of_ _w_ _has_ _a_
_unioccurrent_ _palindromic_ _suffix._


All of the computations we describe were carried out in a few seconds on a Linux
machine with an AMD Fx-8370e processor. In the following predicates, `R` denotes the
automaton in Figure 4.1. First, we introduce the fundamental predicates that form the
building blocks for verification of the richness property.


1. The predicate `FactorEq` takes 3 parameters _i, j, n_ and evaluates to true if the length- _n_
factors of **r** starting at indices _i_ and _j_ are equal.

```
     def FactorEq "?msd_pell Ak (k < n) => (R[i + k] = R[j + k])";

```

2. The predicate `Occurs` takes 4 parameters _i, j, m, n_ and evaluates to true if the length_m_ factor of **r** starting at index _i_ occurs in the length- _n_ factor starting at index _j_, i.e.,
`R` [ _i..i_ + _m −_ 1] is a factor of `R` [ _j..j_ + _n −_ 1].

```
     def Occurs "?msd_pell (m <= n) &
       (Ek (k + m <= n) & $FactorEq(i, j + k, m))";

```

3. The predicate `Palindrome` takes 2 parameters _i, n_ and evaluates to true if the length_n_ factor of **r** starting at index _i_ is a palindrome.

```
     def Palindrome "?msd_pell Aj,k ((k < n) & (j + k + 1 = n)) =>
       (R[i + k] = R[i + j])";

```

By Theorem 4.7, for any finite word to be rich, it is sufficient to check if all its prefixes
have a unioccurrent palindromic suffix. We use this property to construct the predicate
`RichFactor` which takes two parameters _i, n_, and evaluates to true if the length- _n_ factor
of **r** starting at index _i_ is rich. Figure 4.2 shows the significance of the variables in this
predicate.

```
  def RichFactor "?msd_pell
    Am ((m >= 1) & (m <= n)) =>
      (Ej (i <= j) & (j < i + m) &
       $Palindrome(j, i + m - j) &
       ~$Occurs(j, i, i + m - j, m - 1))";

```

32


Figure 4.2: Significance of _i, j, m, n_ in the predicate `RichFactor` .


Now, we simply check that all prefixes of **r** are rich to show that the infinite word **r** is
rich. The following predicate, `R_Is_Rich` evaluates to true, which completes the proof.

```
  eval R_Is_Rich "?msd_pell An $RichFactor(0, n)";

### **4.2.3 Determining the Critical Exponent**

```

First, we observe that the critical exponent of **r** is _<_ 3. This can be checked in `Walnut`
with the following command.

```
  eval CheckCritExp "?msd_pell ~(E i, p (p >= 1) &
    Aj (j < 2*p) => R[i + j] = R[i + j + p])";

```

Next, we compute the periods _p_ such that a repetition with exponent _≥_ 5 _/_ 2 and period
_p_ occurs in **r** . The language accepted by the produced automaton is 0 _[∗]_ 1100 _[∗]_, which is the
Pell-base representation of numbers of the form _Pt_ + _Pt−_ 1, for _t ≥_ 3.

```
  eval HighPowPeriods "?msd_pell (p >= 1) &
    (Ei Aj (2*j <= 3*p) => R[i + j] = R[i + j + p])";

```

Next, we compute pairs of integers ( _n, p_ ) such that **r** has a factor of length _n_ + _p_ with
period _p_, and this factor cannot be extended to a longer factor beginning at the same
position, of length _n_ + _p_ + 1 with the same period _p_ .

```
  def MaximalReps "?msd_pell Ei
    (Aj (j < n) => R[i + j] = R[i + j + p]) &
    (R[i + n] != R[i + n + p])";

```

33


Finally, we compute the pairs ( _n, p_ ) where _p_ matches the regular expression 0 _[∗]_ 1100 _[∗]_ in
the Pell-base representation, and _n_ + _p_ is the maximum possible length of any factor with
period _p_ .

```
  eval HighestPowersR "?msd_pell
    $HighPowPeriods(p) &
    $MaximalReps(n, p) &
    (Am $MaximalReps(m, p) => m <= n)";

```

Figure 4.3: Pairs ( _n, p_ ) satisfying the predicate `HighestPowersR` .


Figure 4.3 shows the automaton produced by the predicate `HighestPowersR` . It accepts
pairs ( _n, p_ ) of the following forms:




- _∗_ �2

1

- _∗_ �2

1

- _∗_ �2

1



��1

0

��2

0

��2

0



�0� �2��0��1�

_,_ (4.8)

0 1 1 0

�0� _∗_ �2��0��2��0���2��0�� _∗_

_,_ or (4.9)

0 1 1 0 0 0 0



���2

0

���2

0



��0

0

��0

0



�0

0



��0

1

��0

1

��0

1



�0� _∗_ �2��0��2��0���2��0�� _∗_

_,_ or (4.9)

0 1 1 0 0 0 0

�0� _∗_ �2��0��2��0���2��0�� _∗_ �1�

_._ (4.10)

0 1 1 0 0 0 0 0



��0

0

��0

0



�� _∗_ �1

0




_._ (4.10)



Here, the length of the words is _n_ + _p_ and the period is _p_ . Equation (4.8) corresponds
to _n_ = (201) _P_ = 11 and _p_ = (110) _P_ = 7. Thus we have



_e_ = _[n]_ [ +] _[ p]_



7 _[≈]_ [2] _[.]_ [57] _[.]_




_[ p]_

= [18]
_p_ 7



34


Equation (4.9) corresponds to



_n_ =





2 _P_ 2 _i_ = _P_ 2 _k_ +1 _−_ 1 _,_ _p_ = _P_ 2 _k_ + _P_ 2 _k−_ 1 _._

1 _≤i≤k_



Equation (4.10) corresponds to



_n_ = 1 +





2 _P_ 2 _i_ +1 = _P_ 2 _k_ +2 _−_ 1 _,_ _p_ = _P_ 2 _k_ +1 + _P_ 2 _k._

1 _≤i≤k_



Putting _m_ = 2 _k −_ 1 for Equation (4.9), and _m_ = 2 _k_ for Equation (4.10), we notice that
the expressions for _n_ and _p_ coincide.

_e_ = _[P][m]_ [+2][ +] _[ P][m]_ [+1][ +] _[ P][m][ −]_ [1]

_Pm_ +1 + _Pm_



= 2 + _[P][m]_ [+1] _[ −]_ [1]

_Pm_ +1 + _Pm_



_._



Si _√_ nce Pell numbers are the convergents of 2 _−_ 1, and the ratio _Pm_ +1 _/Pm_ converges to



Since Pell numbers are the convergents of



_√_



2 + 1, we have that



_e_ = 2 + _[P][m]_ [+1] _[ −]_ [1]



_Pm_ +1 + _Pm_



_√_



2 + 1 + 1 ~~_√_~~ _/Pm_ [2] _[−]_ [1] _[/P][m]_

2 + 2 _−_ 1 _/Pm_ [2]



_<_ 2 +



_._ (4.11)



For _m ≥_ 4, as _m →∞_, the value in Equation (4.11) is increasing, and tends to 2+



_√_



For _m ≥_ 4, as _m →∞_, the value in Equation (4.11) is increasing, and tends to 2+ 2 _/_ 2.

_√_

Thus, the critical exponent of the word **r** is 2 + 2 _/_ 2. All `Walnut` commands for verifying



_√_



Thus, the critical exponent of the word **r** is 2 + 2 _/_ 2. All `Walnut` commands for verifying

richness and computing the critical exponent are available on [GitHub.](https://github.com/aseemrb/Walnut/blob/master/Command Files/rich2.txt)


In [5], we conjectured using computational evidence that the word **r** achieves the repetition threshold for rich words over the binary alphabet. Very recently, Rampersad et al.

_√_

[45] proved our conjecture by giving a lower bound of 2+ 2 _/_ 2 on the repetition threshold.



_√_




[45] proved our conjecture by giving a lower bound of 2+ 2 _/_ 2 on the repetition threshold.

We leave it as an open problem to determine the exact value of the threshold for larger
alphabets and construct candidate words that achieve the same.


## **4.3 Infinite Binary Words Avoiding Antisquares**

In this section, we explore another application of our work to pattern avoidance. We construct an infinite binary word with critical exponent = 2 + _φ_, which avoids all antisquares


35


other than 01 and 10. Here _φ_ is the golden ratio. We also claim that this is the minimum possible critical exponent that can be achieved by any infinite binary word with this
property.

An _antisquare_ is defined as a finite word _w_ = _xx_ _[′]_ where _x_ _[′]_ is the binary complement of
_x_ . For example, 00101101 is an antisquare since 1101 is the binary complement of 0010.
Naturally, studying antisquare avoidance is meaningful only for the binary alphabet.

### **4.3.1 Construction of the Candidate Word**


Consider the morphisms below:


_ϕ_ : 0 _�→_ 001 _τ_ : 0 _�→_ 0001
1 _�→_ 01 1 _�→_ 01.


We claim that the infinite word **w** = _τ_ ( _ϕ_ _[ω]_ (0)) does not have antisquares other than 01
and 10, and has the critical exponent 2+ _φ_ . To prove this, we follow an approach similar to
that in Section 4.2. First, we build the DFAO producing this word (see Figure 4.4). Then,
we show that the word avoids all antisquares other than 01 and 10 and also compute its
critical exponent. Let _f_ and _g_ be the morphisms associated with this automaton. Then
_g_ ( _f_ _[ω]_ (0)) denotes the infinite word produced. These morphisms are defined as follows:


_f_ : 0 _�→_ 01 _g_ : 0 _�→_ 0
1 _�→_ 2 1 _�→_ 0
2 _�→_ 34 2 _�→_ 0
3 _�→_ 56 3 _�→_ 1
4 _�→_ 3 4 _�→_ 0
5 _�→_ 27 5 _�→_ 0
6 _�→_ 8 6 _�→_ 0
7 _�→_ 5 7 _�→_ 1
8 _�→_ 9 _a_ 8 _�→_ 0
9 _�→_ 81 9 _�→_ 0
_a �→_ 2 _,_ _a �→_ 1.


Before we proceed, we show that the set of morphisms ( _ϕ, τ_ ) produce the same word
as that produced by ( _f, g_ ). First, we need a lemma.


**Lemma** **4.8.** _For_ _all_ _n ≥_ 0 _,_ _we_ _have_ _g_ ( _f_ [2] _[n]_ (8)) = _g_ ( _f_ [2] _[n]_ (0)) _._


36


Figure 4.4: DFAO computing the infinite word **w** avoiding antisquares.


_Proof._ We prove this by induction on _n_ . For the base case, we have _g_ (8) = _g_ (0) = 0.
Assume that the hypothesis is true for all _k_ _≤_ _n_ . Consider the inductive step:


_g_ ( _f_ [2] _[n]_ [+2] (8)) = _g_ ( _f_ [2] _[n]_ [+1] (9)) _g_ ( _f_ [2] _[n]_ [+1] ( _a_ ))

= _g_ ( _f_ [2] _[n]_ [+1] (9)) _g_ ( _f_ [2] _[n]_ (2))
= _g_ ( _f_ [2] _[n]_ (8)) _g_ ( _f_ [2] _[n]_ (1)) _g_ ( _f_ [2] _[n]_ (2))
= _g_ ( _f_ [2] _[n]_ (0)) _g_ ( _f_ [2] _[n]_ (1)) _g_ ( _f_ [2] _[n]_ (2)) (using induction hypothesis)
= _g_ ( _f_ [2] _[n]_ [+1] (0)) _g_ ( _f_ [2] _[n]_ [+1] (1))
= _g_ ( _f_ [2] _[n]_ [+2] (0)) _._


**Lemma** **4.9.** _Given_ _the_ _definitions_ _of_ _f_ _and_ _g_ _above,_ _we_ _have_


_g_ ( _f_ _[n]_ (1)) _g_ ( _f_ _[n]_ (2)) = _g_ ( _f_ _[n]_ (5)) _g_ ( _f_ _[n]_ (6)) _,_ (4.12)
_g_ ( _f_ _[n]_ (6)) _g_ ( _f_ _[n]_ (3)) = _g_ ( _f_ _[n]_ (9)) _g_ ( _f_ _[n]_ ( _a_ )) _._ (4.13)


_Proof._ We prove this by a simultaneous induction on _n_ . For _n_ = 0 and _n_ = 1, we have the


37


following base cases.


_g_ (1) _g_ (2) = _g_ (5) _g_ (6) = 00 _,_

_g_ ( _f_ (1)) _g_ ( _f_ (2)) = _g_ ( _f_ (5)) _g_ ( _f_ (6)) = 010 _,_


_g_ (6) _g_ (3) = _g_ (9) _g_ ( _a_ ) = 01 _,_

_g_ ( _f_ (6)) _g_ ( _f_ (3)) = _g_ ( _f_ (9)) _g_ ( _f_ ( _a_ )) = 000 _._


Assume that the hypothesis is true for all _k_ _≤_ _n_ . Consider the inductive steps:


_g_ ( _f_ _[n]_ [+1] (1)) _g_ ( _f_ _[n]_ [+1] (2)) = _g_ ( _f_ _[n]_ (234))

= _g_ ( _f_ _[n]_ (2)) _g_ ( _f_ _[n][−]_ [1] (563))
= _g_ ( _f_ _[n]_ (2)) _g_ ( _f_ _[n]_ (7)) _g_ ( _f_ _[n][−]_ [1] (63))
= _g_ ( _f_ _[n]_ (2)) _g_ ( _f_ _[n]_ (7)) _g_ ( _f_ _[n][−]_ [1] (9 _a_ )) using induction hypothesis
= _g_ ( _f_ _[n]_ (2)) _g_ ( _f_ _[n]_ (7)) _g_ ( _f_ _[n]_ (8))
= _g_ ( _f_ _[n]_ (27)) _g_ ( _f_ _[n]_ (8))
= _g_ ( _f_ _[n]_ [+1] (5)) _g_ ( _f_ _[n]_ [+1] (6)) _._


_g_ ( _f_ _[n]_ [+1] (6)) _g_ ( _f_ _[n]_ [+1] (3)) = _g_ ( _f_ _[n]_ (856))

= _g_ ( _f_ _[n]_ (8)) _g_ ( _f_ _[n]_ (5)) _g_ ( _f_ _[n]_ (6))
= _g_ ( _f_ _[n]_ (8)) _g_ ( _f_ _[n]_ (1)) _g_ ( _f_ _[n]_ (2)) using induction hypothesis
= _g_ ( _f_ _[n]_ [+1] (9)) _g_ ( _f_ _[n]_ (2))
= _g_ ( _f_ _[n]_ [+1] (9)) _g_ ( _f_ _[n]_ [+1] ( _a_ )) _._


**Theorem** **4.10.** _The_ _word_ **w** = _τ_ ( _ϕ_ _[ω]_ (0)) = _g_ ( _f_ _[ω]_ (0)) _._


_Proof._ For _n >_ 0, we claim that


_τ_ ( _ϕ_ _[n]_ (0)) = _g_ ( _f_ [2] _[n]_ [+1] (0)) _g_ ( _f_ [2] _[n]_ [+1] (5)) _,_ (4.14)
_τ_ ( _ϕ_ _[n]_ (1)) = _g_ ( _f_ [2] _[n][−]_ [2] (0)) _g_ ( _f_ [2] _[n]_ [+1] (5)) _._


The proof is again by a simultaneous induction on _n_ . The base case for _n_ = 1 can be
checked by hand. Assume that the hypothesis is true for all _k_ _≤_ _n_ . For the inductive step,


38


we have the first statement of the claim,


_τ_ ( _ϕ_ _[n]_ [+1] (0)) = _τ_ ( _ϕ_ _[n]_ (001))

= _g_ ( _f_ [2] _[n]_ [+1] (05)) [2] _g_ ( _f_ [2] _[n][−]_ [2] (0)) _g_ ( _f_ [2] _[n]_ [+1] (5))
= _g_ ( _f_ [2] _[n]_ (0127)) [2] _g_ ( _f_ [2] _[n][−]_ [2] (0)) _g_ ( _f_ [2] _[n]_ (27))
= _g_ ( _f_ [2] _[n][−]_ [1] (012345)) [2] _g_ ( _f_ [2] _[n][−]_ [2] (0)) _g_ ( _f_ [2] _[n][−]_ [1] (345))
= _g_ ( _f_ [2] _[n][−]_ [2] (0123456327)) _g_ ( _f_ [2] _[n][−]_ [2] (0123456327)) _g_ ( _f_ [2] _[n][−]_ [2] (0)) _g_ ( _f_ [2] _[n][−]_ [2] (56327))
= _g_ ( _f_ [2] _[n][−]_ [2] (0123456327)) _g_ ( _f_ [2] _[n][−]_ [2] (8563459 _a_ 27)) _g_ ( _f_ [2] _[n][−]_ [2] (8)) _g_ ( _f_ [2] _[n][−]_ [2] (56327)) _._


Using Lemmas 4.8 and 4.9, we get


_τ_ ( _ϕ_ _[n]_ [+1] (0)) = _g_ ( _f_ [2] _[n][−]_ [2] (0123456327856)) _g_ ( _f_ [2] _[n][−]_ [2] (3459 _a_ 27856327))

= _g_ ( _f_ [2] _[n][−]_ [1] (01234563)) _g_ ( _f_ [2] _[n][−]_ [1] (27856345))
= _g_ ( _f_ [2] _[n]_ (01234)) _g_ ( _f_ [2] _[n]_ (56327))
= _g_ ( _f_ [2] _[n]_ [+1] (012)) _g_ ( _f_ [2] _[n]_ [+1] (345))
= _g_ ( _f_ [2] _[n]_ [+2] (01)) _g_ ( _f_ [2] _[n]_ [+2] (27))
= _g_ ( _f_ [2] _[n]_ [+3] (0)) _g_ ( _f_ [2] _[n]_ [+3] (5)) _._


For the inductive step on the second statement of the claim, we have


_τ_ ( _ϕ_ _[n]_ [+1] (1)) = _τ_ ( _ϕ_ _[n]_ (01))

= _g_ ( _f_ [2] _[n]_ [+1] (0)) _g_ ( _f_ [2] _[n]_ [+1] (5)) _g_ ( _f_ [2] _[n][−]_ [2] (0)) _g_ ( _f_ [2] _[n]_ [+1] (5))
= _g_ ( _f_ [2] _[n]_ (0)) _g_ ( _f_ [2] _[n]_ (1)) _g_ ( _f_ [2] _[n]_ [+1] (5)) _g_ ( _f_ [2] _[n][−]_ [2] (0)) _g_ ( _f_ [2] _[n]_ [+1] (5))
= _g_ ( _f_ [2] _[n]_ (0)) _g_ ( _f_ [2] _[n][−]_ [2] (34)) _g_ ( _f_ [2] _[n][−]_ [2] (56327)) _g_ ( _f_ [2] _[n][−]_ [2] (0)) _g_ ( _f_ [2] _[n][−]_ [2] (56327))
= _g_ ( _f_ [2] _[n]_ (0)) _g_ ( _f_ [2] _[n][−]_ [2] (3456327056327)) _._


Using Lemmas 4.8 and 4.9, we get


_τ_ ( _ϕ_ _[n]_ [+1] (1)) = _g_ ( _f_ [2] _[n]_ (0)) _g_ ( _f_ [2] _[n][−]_ [2] (3459 _a_ 27856327))

= _g_ ( _f_ [2] _[n]_ (0)) _g_ ( _f_ [2] _[n][−]_ [1] (27856345))
= _g_ ( _f_ [2] _[n]_ (0)) _g_ ( _f_ [2] _[n]_ (56327))
= _g_ ( _f_ [2] _[n]_ (0)) _g_ ( _f_ [2] _[n]_ [+1] (345))
= _g_ ( _f_ [2] _[n]_ (0)) _g_ ( _f_ [2] _[n]_ [+2] (27))
= _g_ ( _f_ [2] _[n]_ (0)) _g_ ( _f_ [2] _[n]_ [+3] (5)) _._


Now we let _n →∞_ in Equation (4.14) to get _τ_ ( _ϕ_ _[ω]_ (0)) = _g_ ( _f_ _[ω]_ (0)).


39


### **4.3.2 Absence of Antisquares and the Critical Exponent**

We now prove that the word **w** does not contain antisquares other than 01 and 10, and
has the critical exponent 2 + _φ_ . In the commands below, `FASQ` denotes the automaton in
Figure 4.4.

```
  eval AntisqLengths "?msd_fib Ei
    (p >= 1) &
    (Aj (j < p) => ~(FASQ[i + j] = FASQ[i + j + p]))";

```

The predicate `AntisqLengths` produces an automaton accepting only 1 as the input. This
shows that only antisquares of length 2 are present in the word, and they are 01 and 10.


We now compute the periods that are associated with factors that have exponent _>_ = 3.

```
  eval HighPowPeriods "?msd_fib Ei
    (p >= 1) &
    (Aj (j <= 2*p) => FASQ[i + j] = FASQ[i + j + p])";

```

Figure 4.5: Periods associated with cubes and higher powers in **w** .


The predicate above produces the automaton in Figure 4.5, which shows that these
periods are of the form `0*10010*` in Fibonacci representation. Next, we compute the pairs
( _n, p_ ) such that **w** contains a factor of length _n_ + _p_ with period _p_ of the form `0*10010*`
and _n_ + _p_ is the longest length of any factor with this period.

```
  reg Pows msd_fib "0*10010*";
  def MaximalReps "?msd_fib Ei
    (Aj (j < n) => FASQ[i + j] = FASQ[i + j + p]) &
    (FASQ[i + n] != FASQ[i + n + p])";
  eval HighestPowersW "?msd_fib (p >= 1) & $Pows(p) &
    $MaximalReps(n, p) & (Am $MaximalReps(m, p) => m <= n)";

```

40


Figure 4.6: Pairs ( _n, p_ ) accepted by the predicate `HighestPowersW` .


The automaton produced by the predicate `HighestPowersW` is given in Figure 4.6.

The larger pairs ( _n, p_ ) accepted by this automaton have the form




- _∗_ �1

0



��0

1



�0

0



��0

0



��0

0



��1

0



��0

1



���1

0



��0

0



�� _∗_ �0

0



��
_ϵ,_



�1

0



���0

0




_._



From this format, we can deduce the following values for _n_ and _p_ . Consider the Fibonacci
numbers denoted by _Fk_, where _F_ 0 = 0 _, F_ 1 = 1, and _Fk_ = _Fk−_ 1 + _Fk−_ 2 for _k_ _≥_ 2.

We have two cases for _n_,


_n_ = _Fk_ +2 + _Fk−_ 2 + _Fk−_ 4 + _. . ._ + _F_ 7 + _F_ 5, or
_n_ = _Fk_ +2 + _Fk−_ 2 + _Fk−_ 4 + _. . ._ + _F_ 8 + _F_ 6 + _F_ 3 _._


41


Both these expressions sum up to 2 _Fk_ +1 _−_ 3. We have _p_ = 2 _Fk−_ 1. Thus, the exponent is



_p_

= [2] _[F][k]_ [+1][ + 2] _[F][k][−]_ [1] _[ −]_ [3]
_p_ 2 _Fk−_ 1



_n_ + _p_



(4.15)
2 _Fk−_ 1



= [2] _[F][k]_ [ + 4] _[F][k][−]_ [1] _[ −]_ [3] (4.16)

2 _Fk−_ 1



= 2 + [2] _[F][k][ −]_ [3] _._ (4.17)

2 _Fk−_ 1



Dividing the numerator and denominator in Equation (4.17) by 2 _Fk−_ 1 and taking the limit
_k_ _→∞_, we see that the critical exponent is 2 + _φ_, since the ratio of consecutive Fibonacci
numbers converges to _φ_ .

## **4.4 Properties of Lucas Words**


In [3], the authors introduced what they called periodic words (or LLP-words) connected
with the Lucas numbers and investigated their properties. In this section, we show how
our decision procedure lets us study the same properties purely by machine computation.


Analogous to the definition of Fibonacci numbers, the Lucas numbers are given by _L_ 0 =
2, _L_ 1 = 1, and _Ln_ = _Ln−_ 1 + _Ln−_ 2 for _n ≥_ 2. Similarly, analogous to the infinite Fibonacci
word, the infinite Lucas word **u** is given by the limit of _un_ at _n_ _→∞_, where _u_ 0 = 10,
_u_ 1 = 1, and _un_ = _un−_ 1 _un−_ 2 for _n_ _≥_ 2. The combinatorial properties of the Fibonacci and
Lucas infinite words are of great interest in mathematics and physics, including topics like
number theory, fractal geometry, cryptography, and quasicrystals. For details, we refer to
Lothaire and Pirillo [34, 43].


**Theorem** **4.11.** _([3,_ _Theorem_ _3])_ _The_ _infinite_ _Lucas_ _word_ **u** _and_ _the_ _finite_ _Lucas_ _words_
_un_ _satisfy_ _the_ _following_ _properties._


_1._ _The_ _words_ 1111 _and_ 00 _are_ _not_ _subwords_ _of_ **u** _._


_2._ _For_ _all_ _n_ _>_ 1 _,_ _if_ _ab_ _are_ _the_ _last_ _two_ _symbols_ _of_ _un,_ _then_ _ab_ = 10 _if_ _n_ _is_ _even,_ _and_
_ab_ = 01 _if_ _n_ _is_ _odd._


_3._ _For_ _all_ _n,_ _|un|_ = _Ln._


The authors also state the hypothesis that the infinite Lucas word is aperiodic. We
prove statements 1 and 2 in Theorem 4.11 along with this hypothesis purely mechanically


42


using our decision procedure. To enable working in `Walnut`, we begin by constructing an
automaton that produces the Lucas word. Since the recurrence relation associated with
Lucas numbers is the same as Fibonacci numbers, the infinite Lucas word is Fibonacciautomatic, that is, the corresponding DFAO reads in as input an integer _N_ in the Fibonacci
numeration system and outputs the symbol **u** [ _N_ ]. Figure 4.7 shows the DFAO producing
**u** = _h_ ( _g_ _[ω]_ (0)), where morphisms _g_ and _h_ are defined as follows:


_g_ : 0 _�→_ 01 _h_ : 0 _�→_ 1
1 _�→_ 2 1 _�→_ 1
2 _�→_ 43 2 _�→_ 0
3 _�→_ 0 3 _�→_ 1
4 _�→_ 65 4 _�→_ 1
5 _�→_ 4 5 _�→_ 0
6 _�→_ 87 6 _�→_ 1
7 _�→_ 8 7 _�→_ 0
8 _�→_ 29 8 _�→_ 1
9 _�→_ 6, 9 _�→_ 1.


Figure 4.7: DFAO computing the infinite Lucas word.


In the following `Walnut` commands, `LUCAS` denotes the automaton in Figure 4.7. The
hypothesis about the infinite Lucas word being aperiodic can be proved with a simple


43


predicate that negates the existence of any pair of integers _n_ _≥_ 0 _, p_ _≥_ 1 such that **u** [ _i_ ] =
**u** [ _i_ + _p_ ] for all _i ≥_ _n_ . In other words, the predicate asserts that **u** is not ultimately periodic,
and hence, aperiodic. It produces the `true` automaton, showing that **u** is indeed aperiodic.

```
  eval LucasAperiodic "?msd_fib
    ~En,p (p>=1) & (Ai (i>=n) => (LUCAS[i] = LUCAS[i+p]))";

```

Next, we show that 1111 and 00 are not subwords of **u** . Both the following commands
produce a `true` automaton, proving the statement.

```
  eval AbsetZero2 "?msd_fib ~Ei LUCAS[i]=@0 & LUCAS[i+1]=@0";
  eval AbsentOne4 "?msd_fib ~Ei
    LUCAS[i]=@1 & LUCAS[i+1]=@1 &
    LUCAS[i+2]=@1 & LUCAS[i+3]=@1";

```

To prove statement 2 of Theorem 4.11, we use the fact that _|un|_ = _Ln_ . Notice that
Lucas numbers _Ln_ are related to Fibonacci numbers _Fn_, and the following relation between
them is known.

_Ln_ = _Fn−_ 1 + _Fn_ +1


The Fibonacci numeration system uses _F_ 2 as the least significant value, so we prove
the statement for _L_ 2 separately, and for _Ln, n_ _≥_ 3 together. For even _n_ _≥_ 3, _Ln_ is of the
form 1010(00) _[∗]_ in the Fibonacci numeration system, while for odd _n ≥_ 3, it is of the form
101(00) _[∗]_ . First, we define these two regular expressions to denote _Ln_ for even and odd _n_ .

```
  reg LnEven msd_fib "0*1010(00)*";
  reg LnOdd msd_fib "0*101(00)*";

```

Next, we use the command below to assert the required statement, which produces the
`true` automaton, and hence, proves the result.

```
  eval Alternate01 "?msd_fib An
    ($LnEven(n) => (LUCAS[n-2]=@1 & LUCAS[n-1]=@0)) &
    ($LnOdd(n) => (LUCAS[n-2]=@0 & LUCAS[n-1]=@1))";

```

44


# **Chapter 5** **Open Problems**

## **5.1 Stronger Decidability Results**

We can decide any first-order predicate concerning addition, comparison, and indexing into
an Ostrowski-automatic word using our procedure. However, these decision procedures
work for a predicate only if all sequences in the predicate are automatic in the same
numeration system. We also propose that stronger decidability results are obtainable.
In [51], the authors showed that for standard base- _k_ automatic sequences, the critical
exponent is always either a rational number or infinite, and its value is computable. A
similar result for Ostrowski-automatic sequences should be obtainable, as suggested by
several examples in Chapter 4.

### **5.1.1 The Language of Quotients**


Consider an Ostrowski numeration system based on the irrational number _α_ . Given a
finite word _w_ _∈_ (Σ [2] _α_ [)] _[∗]_ [, the] _[ projections]_ _[π][i]_ [(] _[w]_ [)][ for] _[ i]_ [ = 1] _[,]_ [ 2][ are defined onto the] _[ i]_ [th] [coordinate.]

For example, consider the pair of integers (6 _,_ 3), which has the following 2-dimensional
representation in the Fibonacci base:


_x_ = [ `1` _,_ `0` ][ `0` _,_ `1` ][ `0` _,_ `0` ][ `1` _,_ `0` ] _._


Here, _π_ 1( _x_ ) = `1001` and _π_ 2( _x_ ) = `0101` . Note that [ _π_ 1( _x_ )] _α_ = 6 and [ _π_ 2( _x_ )] _α_ = 3. For a
finite word _w_ with [ _π_ 2( _w_ )] _α_ = 0, we define the _quotient_ as



quo _α_ ( _w_ ) = [[] [ _π_ _[π]_ [1] 2( [(] _w_ _[w]_ )] [)]] _α_ _[α]_


45



_._


In [51, Section 4], the authors showed that for a standard base- _k_ number system, there
exists an algorithm that, given a DFA accepting _L ⊆_ (Σ [2] _k_ [)] _[∗]_ [, will compute] _[ γ]_ [= sup quo] _k_ [(] _[L]_ [)][.]

They also introduce the idea of a _special_ _point_ . We present an equivalent definition with
respect to the Fibonacci number system.

Let _L ⊆_ ( _{_ 0 _,_ 1 _}_ [2] ) _[∗]_ be a language. We define the set


_S_ = _{_ ( _x, y_ ) : _x_ = [ _π_ 1( _w_ )] _F_ _, y_ = [ _π_ 2( _w_ )] _F_ for all _w_ _∈_ _L}._


Then the language of quotients over _L_ is defined as follows:



quo _F_ ( _L_ ) =




- _x_
_y_ [: (] _[x, y]_ [)] _[ ∈]_ _[S]_




_._


### **5.1.2 Computing the Largest Special Point**

First, we define a special point in the Fibonacci number system for a language, analogous
to the definition given by Schaeffer and Shallit in [51] for base- _k_ number systems.


**Definition** **5.1.** Let _L ⊆_ (Σ [2] 2 [)] _[∗]_ [be] [a] [language.] [We] [say] [a] [real] [number] _[β]_ [is] [a] [special] [point]

of quo _F_ ( _L_ ) if there exists an infinite sequence ( _xj_ ) _j≥_ 1 of distinct words of _L_ such that
lim _j→∞_ quo _F_ ( _xj_ ) = _β_ .


Note that every infinite language _L_ has a special point, and indeed, the largest special
point. Schaeffer and Shallit showed that when the integer values are expressed in a standard
base- _k_ number system, then the largest special point is computable. In fact, they proved
something more general, that the largest special point is computable if the integer values
are expressed as a sum of the powers of a constant. We extend this idea to the Fibonacci
number system. The irrational number associated with this system is _φ_ _−_ 1, and the
corresponding alphabet is _{_ 0 _,_ 1 _}_ . Consider a finite word _z_ _∈{_ 0 _,_ 1 _}_ _[∗]_ in the Fibonacci
representation. We can express [ _z_ ] _F_ as the sum of a finite set of Fibonacci numbers. Let

[ _z_ ] _F_ = [�] 2 _≤i≤k_ _[a][i][F][i]_ [,] [where] _[a][i]_ _[∈{]_ [0] _[,]_ [ 1] _[}]_ [and] [the] _[F][i]_ [are] [the] [Fibonacci] [numbers.] [We] [define] [a]

function _f_ : N _→_ R such that



_f_ ([ _z_ ] _F_ ) = ~~_√_~~ [1]

5





_aiφ_ _[i]_ _._

2 _≤i≤k_



Note that _f_ ([ _z_ ] _F_ ) is a real-valued approximation for the integer [ _z_ ] _F_ since we have that




[ _z_ ] _F_ = ~~_√_~~ [1]

5





_ai_ ( _φ_ _[i]_ _−_ (1 _−_ _φ_ ) _[i]_ ) _._

2 _≤i≤k_


46


We now define another set and the corresponding set of quotients as follows:


_S_ _[′]_ = _{_ ( _u, v_ ) : _u_ = _f_ ( _x_ ) _, v_ = _f_ ( _y_ ) for all ( _x, y_ ) _∈_ _S},_ (5.1)



quo _φ_ ( _L_ ) =




- _x_

_._ (5.2)

_y_ [: (] _[x, y]_ [)] _[ ∈]_ _[S][′]_ [�]



**Lemma** **5.1.** _Let_ _w_ _∈{_ 0 _,_ 1 _}_ _[∗]_ _be_ _a_ _word._ _Then_

_|_ [ _w_ ] _F_ _−_ _f_ ([ _w_ ] _F_ ) _| ≤_ ~~_√_~~ [1]

5 _[.]_



_Proof._ Let [ _w_ ] _F_ = [�] 2 _≤i≤k_ _[a][i][F][i]_ [,] [where] _[a][i]_ _[∈{]_ [0] _[,]_ [ 1] _[}]_ [.] [We] [have] [that]




[ _w_ ] _F_ = ~~_√_~~ [1]

5





_ai_ ( _φ_ _[i]_ _−_ (1 _−_ _φ_ ) _[i]_ )

2 _≤i≤k_



= ~~_√_~~ [1]

5




- _aiφ_ _[i]_ _−_ ~~_√_~~ [1]


2 _≤i≤k_



5









_ai_ (1 _−_ _φ_ ) _[i]_

2 _≤i≤k_



= _f_ ([ _w_ ] _F_ ) _−_ ~~_√_~~ [1]

5





_ai_ (1 _−_ _φ_ ) _[i]_ _._

2 _≤i≤k_



Therefore, we have that





_ai_ (1 _−_ _φ_ ) _[i]_

2 _≤i≤k_



�����



_|_ [ _w_ ] _F_ _−_ _f_ ([ _w_ ] _F_ ) _|_ =



1
~~_√_~~

5

�����







_≤_ ~~_√_~~ [1]

5





_ai|_ 1 _−_ _φ|_ _[i]_

2 _≤i≤k_



_≤_ ~~_√_~~ [1]

5




- _|_ 1 _−_ _φ|_ _[i]_


2 _≤i≤∞_



_≤_ ~~_√_~~ [1]

5




- (1 _−_ _φ_ )2

1 _−|_ 1 _−_ _φ|_







_≤_ ~~_√_~~ [1]

5 _[.]_



For any _w_ _∈{_ 0 _,_ 1 _}_ _[∗]_, we observe that the ratio of _f_ ([ _w_ ] _F_ ) and [ _w_ ] _F_ is bounded as follows:




_[−]_ _[f]_ [([] _[w]_ []] _[F]_ [)] _[|]_
= 1 _±_ _[|]_ [[] _[w]_ []] _[F]_

[ _w_ ] _F_



_f_ ([ _w_ ] _F_ )

[ _w_ ] _F_




_[± |]_ [[] _[w]_ []] _[F]_ _[−]_ _[f]_ [([] _[w]_ []] _[F]_ [)] _[|]_
= [[] _[w]_ []] _[F]_

[ _w_ ] _F_


47



_._ (5.3)


Using Lemma 5.1 on Equation (5.3), we obtain



lim

[ _w_ ] _F →∞_



_f_ ([ _w_ ] _F_ )

[ _w_ ] _F_



= 1 _._ (5.4)



As a result, we have the following theorem.


**Theorem** **5.2.** _Let L ⊆_ (Σ [2] 2 [)] _[∗]_ _[be a language.]_ _[A real number][ β]_ _[is a special point of]_ [ quo] _F_ [(] _[L]_ [)]

_if_ _and_ _only_ _if_ _it_ _is_ _also_ _a_ _special_ _point_ _of_ quo _φ_ ( _L_ ) _._


_Proof._ Consider the special point _β_ of quo _F_ ( _L_ ). By definition, there exists an infinite
sequence of distinct pairs of words ( _xj, yj_ ) _j≥_ 1 in _L_, such that lim _j→∞_ ([ _xj_ ] _F_ _/_ [ _yj_ ] _F_ ) = _β_ . We
now consider the corresponding quotient of the approximated real numbers for [ _x_ ] _F_ and

[ _y_ ] _F_ . We have, using Equation (5.4):




[ _xj_ ] _F_

[ _yj_ ] _F_



lim
_j→∞_



_f_ ([ _xj_ ] _F_ )

[lim]
_f_ ([ _yj_ ] _F_ ) [=] _j→∞_



= _β._



A similar argument in the other direction shows that the special points of both the languages quo _F_ ( _L_ ) and quo _φ_ ( _L_ ) coincide.


Thus, we have shown that the special points of the language quo _F_ ( _L_ ) remain the same
if the language is replaced by its real approximation quo _φ_ ( _L_ ). The methods of Schaeffer
and Shallit in [51] can now be used to compute the largest special point if the language _L_
is Fibonacci-automatic, as the values in quo _φ_ ( _L_ ) are expressed as a sum of powers of the
constant _φ_ . We leave it as an open problem to determine if the critical exponent is also
computable in the Fibonacci number system and other Ostrowski systems in general.

## **5.2 General Implementation for an Irrational Number**


Our implementation in Chapter 3 can only generate automata recognizing the addition
relation for Ostrowski numeration systems based on quadratic irrational numbers. Recall
that this implementation generates an automaton that takes three inputs _x, y, z_ in the corresponding Ostrowski numeration system, and accepts if and only if _x_ + _y_ = _z_ . The crucial
problem with a more general implementation is that the continued fraction expansion of
an arbitrary irrational number _α_ may have unbounded partial quotients, and hence, may
not be ultimately periodic.


To work around this problem, a 4-input implementation is required such that all the
four inputs: the partial quotients of the continued fraction, _x_, _y_, and _z_ are encoded in a


48


common numeration system that the underlying framework understands. For example, if
all the four inputs are encoded in binary and are read in parallel, then we can simulate
the adder given in Figure 2.3 in its entirety without the restriction of _α_ being a quadratic
irrational.


Note that the adder automaton in Figure 2.3 decides a transition only based on how
the difference _zi−_ 1 _−_ ( _xi−_ 1 + _yi−_ 1) compares to _di_, the corresponding term in the continued
fraction. To compare the two quantities, the only requirement is that both are expressed in
the same numeration system, hence, in principle, we can encode the four inputs in binary
and replace the transitions in the automaton in Figure 2.3 with automata that recognize
the corresponding set of four inputs in binary.

## **5.3 Higher-Order Numeration Systems**


Ostrowski numeration systems are characterized by an irrational number _α_ (see Section 2.1). We can introduce more irrational numbers to extend this idea to a broader
class of numeration systems. Consider an order- _m_ numeration system characterized by a
sequence of _m_ irrational numbers, Γ = ( _α_ 1 _, α_ 2 _, . . ., αm_ ). For 1 _≤_ _k_ _≤_ _m_, let [0; _dk,_ 1 _, dk,_ 2 _, . . ._ ]
be the continued fraction of _αk_ . We define a sequence ( _qi_ ) _i≥_ 0 as follows:



_qi_ =









0 _,_ if _i <_ 0;

1 _,_ if _i_ = 0;









1 _≤k≤m_ _[d][k,i][q][i][−][k][,]_ otherwise _._



We can now represent an arbitrary integer _N_ in this order- _m_ numeration system defined
by the sequence Γ as follows:



_N_ = [ _an−_ 1 _an−_ 2 _· · · a_ 0]Γ =





_aiqi._

0 _≤i<n_



However, to have any practical utility, we also require the following rules for enforcing
a canonical representation:


1. _a_ 0 _< d_ 1 _,_ 1;


2. 0 _≤_ _ai_ _≤_ _d_ 1 _,i_ +1, for _i ≥_ 1; and


3. for all _i ≥_ 1, if _ai_ = _d_ 1 _,i_ +1 then there exists a _k_ _≤_ _m_ such that _ai−k_ _< dk,i_ +1.


49


Clearly, the Ostrowski numeration system is an example of an order-2 numeration

_√_

system with Γ = ( _α, φ_ _−_ 1), where _φ_ = (1 + 5) _/_ 2 is the golden ratio. The second



_√_



system with Γ = ( _α, φ_ _−_ 1), where _φ_ = (1 + 5) _/_ 2 is the golden ratio. The second

irrational number is _φ −_ 1 because the continued fraction for _φ −_ 1 = [0; 1]; therefore,
if _α_ = [ _d_ 0; _d_ 1 _, . . ._ ], then we have that _qi_ = _diqi−_ 1 + _qi−_ 2. We propose the open problem
to construct an adder for a generalized order- _m_ numeration system. A possible direction
to explore is to design an automaton with _m_ -dimensional states and produce a result
analogous to Theorem 2.2.


## **5.4 Repetition Threshold for Infinite Words**

Another open problem is to determine the repetition threshold for several classes of infinite
words. In Section 4.1, we resolved a previous conjecture by Rampersad et al. for infinite
balanced words for alphabets of size _≤_ 8, but the problem remains unsolved in general. For
infinite rich words, we resolved the problem for the binary case, but it remains unsolved
for larger alphabets.


Before Rampersad et al. [45] proved our conjecture about infinite rich words, we relied
on a backtracking search to obtain the lower bound and construct the candidate infinite
word. Our backtracking algorithm utilizes the `EERTREE` data structure given by Rubinchik
and Shur [49]. Using this data structure, if we are given the number of distinct palindromes
for a word _w_ over an alphabet Σ, we can find the number of distinct palindromes in the
word _wa_ for all _a_ _∈_ Σ in constant amortized time. Our computation suggests that the
repetition threshold for rich words, _RRT_ ( _k_ ), for larger alphabets might have the following
lower bounds:


_RRT_ (3) _≥_ [9]

4 _[,]_

_RRT_ (4) _≥_ [11]

5 _[,]_ [ and]

_RRT_ (5) _≥_ [13]

6 _[.]_


In general, for an alphabet of size _k_ _≥_ 3, it seems that _RRT_ ( _k_ ) _≥_ (2 _k_ +3) _/_ ( _k_ +1), which
agrees with Theorem 4.3. We leave it as an open problem to prove this and determine the
exact value.


In [15], Chen et al. gave a survey of fast space-efficient algorithms for computing all
maximal runs in a string. They also proposed some new and faster algorithms for this task.
A possible direction for future work is to implement these algorithms in the backtracking


50


search. Faster computation of maximal runs will help us to efficiently reject those paths
in the backtracking search that violate the critical exponent threshold. Thus, we may be
able to compute tighter lower bounds on the repetition threshold for larger alphabets.


Based on a suggestion by Edita Pelantov´a, we note another interesting direction to
explore in this regard. The word we constructed in Figure 4.1 is a complementary symmetric Rote word [48]. We say that an infinite word _u_ = _u_ 0 _u_ 1 _u_ 2 _· · ·_ over the alphabet
_{_ 0 _,_ 1 _}_ is a complementary symmetric Rote word if and only if there exists a Sturmian word
_v_ = _v_ 0 _v_ 1 _v_ 2 _· · ·_, such that _vi_ = _ui_ + _ui_ +1 mod 2 for all _i_ . The Sturmian word associated
with our word **r** is the one fixed by the Sturmian substitution:


_ξ_ : 0 _�→_ 011
1 _�→_ 01.


It is known that complementary symmetric Rote words are rich in palindromes [8].
Therefore, a possible direction to explore the construction of infinite rich words using
Sturmian words over larger alphabets. These words could serve as good candidates for
achieving the repetition threshold. There has been a very recent development in this
regard by Dvoˇr´akov´a et al. [25], where the authors determine the critical exponent and
the recurrence function of complementary symmetric Rote sequences based on the study
of return words to _bispecial_ factors of Sturmian sequences. A factor _w_ of a word **u** is called
right-special if there exist two distinct characters _a, b_ such that _wa, wb_ are factors of **u** .
Left-special is defined symmetrically. Bispecial words are those that are both left and right
special.


Another natural extension to the problem is to ask the same question on several other
classes of infinite words; e.g., words avoiding certain patterns. We explore such a class in
Section 4.3 where we study repetitions in infinite binary words avoiding large antisquares.


51


# **References**


[1] J. P. Allouche and J. Shallit. _Automatic_ _Sequences—Theory,_ _Applications,_ _General-_

_izations_ . Cambridge University Press, 2003.


[2] D. Angluin. Learning regular sets from queries and counterexamples. _Information_

_and_ _Computation_, 75(2):87–106, 1987.


[3] G. Barabash, Y. Kholyavka, and I. Tytar. Periodic words connected with the Lu
cas numbers. _Вiсник_ _Львiвського_ _унiверситету._ _Серiя_ _механiко-математична_,
84:62–66, 2017.


[4] A. R. Baranwal and J. Shallit. Critical exponent of infinite balanced words via the Pell

number system. In Robert Merca¸s and Daniel Reidenbach, editors, _Combinatorics_ _on_
_Words_, pages 80–92, Cham, 2019. Springer International Publishing.


[5] A. R. Baranwal and J. Shallit. Repetitions in infinite palindrome-rich words. In
Robert Merca¸s and Daniel Reidenbach, editors, _Combinatorics_ _on_ _Words_, pages 93–
105, Cham, 2019. Springer International Publishing.


[6] J. P. Bell, T. F. Lidbetter, and J. Shallit. Additive number theory via approxima
tion by regular languages. In _International_ _Conference_ _on_ _Developments_ _in_ _Language_
_Theory_, pages 121–132. Springer, 2018.


[7] J. Berstel and P. S´e´ebold. Sturmian words. In M. Lothaire, editor, _Algebraic_ _Combi-_

_natorics_ _on_ _Words_, volume 90 of _Encyclopedia_ _of_ _Mathematics_ _and_ _Its_ _Applications_,
pages 45–110. Cambridge University Press, 2002.


[8] A. Blondin Mass´e, S. Brlek, S. Labb´e, and L. Vuillon. Palindromic complexity of

codings of rotations. _Theoret._ _Comput._ _Sci._, 412:6455–6463, 2011.


[9] P. Bonardo, A. E. Frid, and J. Shallit. The number of valid factorizations of Fibonacci

prefixes. _Theoret._ _Comput._ _Sci._, 775:68–75, 2019.


52


[10] S. Brlek, S. Hamel, M. Nivat, and C. Reutenauer. On the palindromic complexity of

infinite words. _Internat._ _J._ _Found._ _Comp._ _Sci._, 15:293–306, 2004.


[11] V. Bruy`ere and G. Hansel. Recognizable sets of numbers in nonstandard bases. In

R. Baeza-Yates, E. Goles, and P. V. Poblete, editors, _LATIN_ _’95:_ _Theoretical_ _Infor-_
_matics_, volume 911 of _Lecture_ _Notes_ _in_ _Computer_ _Science_, pages 167–179. SpringerVerlag, 1995.


[12] V. Bruy`ere, G. Hansel, C. Michaux, and R. Villemaire. Logic and _p_ -recognizable sets

of integers. _Bull._ _Belg._ _Math._ _Soc._, 1:191–238, 1994. Corrigendum, _Bull._ _Belg._ _Math._
_Soc._ **1** (1994), 577.


[13] M. Bucci, A. De Luca, A. Glen, and L. Q. Zamboni. A new characteristic property of

rich words. _Theoret._ _Comput._ _Sci._, 410:2860–2863, 2009.


[14] J. R. B¨uchi. Weak secord-order arithmetic and finite automata. _Zeitschrift_ _f¨ur_ _math-_

_ematische_ _Logik_ _und_ _Grundlagen_ _der_ _Mathematik_, 6:66–92, 1960. Reprinted in S. Mac
Lane and D. Siefkes, eds., _The_ _Collected_ _Works_ _of_ _J._ _Richard_ _B¨uchi_, Springer-Verlag,
1990, pp. 398–424.


[15] G. Chen, S. J. Puglisi, and W. F. Smyth. Fast & practical algorithms for computing

all the runs in a string. In B. Ma and K. Zhang, editors, _CPM_ _07_, volume 4580 of
_Lecture_ _Notes_ _in_ _Computer_ _Science_, pages 307–315. Springer-Verlag, 2007.


[16] G. Christol. Ensembles presque p´eriodiques _k_ -reconnaissables. _Theoret._ _Comput._ _Sci._,

9:141–145, 1979.


[17] A. Cobham. On the base-dependence of sets of numbers recognizable by finite au
tomata. _Math._ _Systems_ _Theory_, 3:186–192, 1969.


[18] A. Cobham. Uniform tag sequences. _Math._ _Systems_ _Theory_, 6:164–192, 1972.


[19] J. Currie, T. Harju, P. Ochem, and N. Rampersad. Some further results on squarefree

arithmetic progressions in infinite words. _Theoret._ _Comput._ _Sci._, 799:140–148, 2019.


[20] J. Currie and N. Rampersad. A proof of Dejean’s conjecture. _Math._ _Comp._,
80(274):1063–1070, 2011.


[21] A. de Luca, A. Glen, and L. Q. Zamboni. Rich, Sturmian, and trapezoidal words.

_Theoret._ _Comput._ _Sci._, 407:569–573, 2008.


[22] F. Dejean. Sur un th´eor`eme de Thue. _J._ _Combin._ _Theory._ _Ser._ _A_, 13(1):90–99, 1972.


53


[23] C. F. Du, H. Mousavi, E. Rowland, L. Schaeffer, and J. Shallit. Decision algorithms for

Fibonacci-automatic words, II: related sequences and avoidability. _Theoret._ _Comput._
_Sci._, 657:146–162, 2017.


[24] C. F. Du, H. Mousavi, L. Schaeffer, and J. Shallit. Decision algorithms for Fibonacci

automatic words, III: enumeration and abelian properties. _Internat._ _J._ _Found._ _Comp._
_Sci._, 27(8):943–963, 2016.


[25] L. Dvoˇr´akov´a, K. Medkov´a, and E. Pelantov´a. Complementary symmetric Rote
sequences: the critical exponent and the recurrence function. _arXiv_ _preprint_
_arXiv:2003.06916_, 2020.


[26] S. Eilenberg. _Automata,_ _Languages,_ _and_ _Machines_, volume A. Academic Press, 1974.


[27] J. E. Foster. A number system without a zero-symbol. _Math. Mag._, 21(1):39–41, 1947.


[28] C. Frougny and B. Solomyak. On representation of integers in linear numeration sys
tems. In M. Pollicott and K. Schmidt, editors, _Ergodic Theory of_ Z _[d]_ _Actions (Warwick,_
_1993–1994)_, volume 228 of _London_ _Mathematical_ _Society_ _Lecture_ _Note_ _Series_, pages
345–368. Cambridge University Press, 1996.


[29] A. Glen, J. Justin, S. Widmer, and L. Q. Zamboni. Palindromic richness. _European_

_J._ _Combinatorics_, 30:510–531, 2009.


[30] C. Guo, J. Shallit, and A. M. Shur. Palindromic rich words and run-length encodings.

_Inform._ _Process._ _Lett._, 116:735–738, 2016.


[31] P. Hieronymi and A. Terry Jr. Ostrowski numeration systems, addition, and finite

automata. _Notre_ _Dame_ _J._ _Formal_ _Logic_, 59(2):215–232, 2018.


[32] J. Hopcroft. An _n_ log _n_ algorithm for minimizing states in a finite automaton. In

_Theory_ _of_ _Machines_ _and_ _Computations_, pages 189–196. Elsevier, 1971.


[33] P. Hubert. Suites ´equilibr´ees. _Theoret._ _Comput._ _Sci._, 242:91–108, 2000.


[34] M. Lothaire. _Algebraic_ _Combinatorics_ _on_ _Words_, volume 90 of _Encyclopedia_ _of_ _Math-_

_ematics_ _and_ _Its_ _Applications_ . Cambridge University Press, 2002.


[35] R. McNaughton. Reviewed works: Weak second-order arithmetic and finite automata

by J. Richard B¨uchi; on a decision method in restricted second order arithmetic by J.
Richard B¨uchi. _J._ _Symbolic_ _Logic_, 28(1):100–102, 1963.


54


[36] H. Mousavi. Automatic theorem proving in Walnut. _arXiv preprint arXiv:1603.06017_,

2016.


[37] H. Mousavi, L. Schaeffer, and J. Shallit. Decision algorithms for fibonacci-automatic

words, I: basic results. _RAIRO_ _Inform._ _Th´eor._ _App._, 50(1):39–66, 2016.


[38] H. Mousavi and J. Shallit. Mechanical proofs of properties of the Tribonacci word. In

_International_ _Conference_ _on_ _Combinatorics_ _on_ _Words_, pages 170–190. Springer, 2015.


[39] T. Ng, P. Ochem, N. Rampersad, and J. Shallit. New results on pseudosquare
avoidance. In _International_ _Conference_ _on_ _Combinatorics_ _on_ _Words_, pages 264–274.
Springer, 2019.


[40] A. Ostrowski. Bemerkungen zur Theorie der Diophantischen Approximationen. _Abh._

_Math._ _Sem._ _Hamburg_, 1:77–98, 250–251, 1922. Reprinted in _Collected_ _Mathematical_
_Papers_, Vol. 3, pp. 57–80.


[41] E. Pelantov´a and S. Starosta. Languages invariant under more symmetries: Overlap
ping factors versus palindromic richness. _Discrete_ _Math._, 313:2432–2445, 2013.


[42] E. Pelantov´a and S. [ˇ] Starosta. Constructions of words rich in palindromes and pseu
dopalindromes. _Discrete_ _Math._ _&_ _Theoret._ _Comput._ _Sci._, 18:Paper #16, 2016. Available at `[https://dmtcs.episciences.org/2202](https://dmtcs.episciences.org/2202)` .


[43] G. Pirillo. Fibonacci numbers and words. In _S´eminaire_ _Lotharingien_ _de_ _Combina-_

_toire_ _(Gerolfingen,_ _1993)_, number 34 in Pr´epubl. Inst. Rech. Math. Av., Univ. Louis
Pasteur, Strasbourg, 1993, pages 77–85, 1993.


[44] M. Presburger and D. Jacquette. On the completeness of a certain system of arith
metic of whole numbers in which addition occurs as the only operation. _History_ _and_
_Philosophy_ _of_ _Logic_, 12(2):225–233, 1991.


[45] N. Rampersad, L. Mol, and J. D. Currie. The repetition threshold for binary rich

words. _Discrete_ _Mathematics_ _&_ _Theoretical_ _Computer_ _Science_, 22(1), 2020.


[46] N. Rampersad, J. Shallit, and E. [´] Vandomme. Critical exponents of infinite balanced

words. _Theoret._ _Comput._ _Sci._, 777:454–463, 2019.


[47] M. Rao. Last cases of Dejean’s conjecture. _Theoret._ _Comput._ _Sci._, 412(27):3010–3018,

2011.


55


[48] G. Rote. Sequences with subword complexity 2 _n_ . _J._ _Number_ _Theory_, 46:196–213,

1994.


[49] M. Rubinchik and A. M. Shur. EERTREE: an efficient data structure for processing

palindromes in strings. In _International Workshop on Combinatorial Algorithms_, pages
321–333. Springer, 2015.


[50] L. Schaeffer. Deciding properties of automatic sequences. Master’s thesis, University

of Waterloo, 2013.


[51] L. Schaeffer and J. Shallit. The critical exponent is computable for automatic se
quences. _Internat._ _J._ _Found._ _Comp._ _Sci._, 23(08):1611–1626, 2012.


[52] L. Schaeffer and J. Shallit. Closed, palindromic, rich, privileged, trapezoidal, and

balanced words in automatic sequences. _Electronic_ _J._ _Combinatorics_, 23, 2016.


[53] J. Shallit. Decidability and enumeration for automatic sequences: A survey. In An
drei A. Bulatov and Arseny M. Shur, editors, _Computer_ _Science_ _–_ _Theory_ _and_ _Appli-_
_cations_, pages 49–63, Berlin, Heidelberg, 2013. Springer Berlin Heidelberg.


[54] J. Shallit and R. Zarifi. Circular critical exponents for thue-morse factors. _RAIRO_

_Inform._ _Th´eor._ _App._, 53(1-2):37–49, 2019.


[55] A. Thue. Uber die gegenseitige Lage gleicher Teile gewisser Zeichenreihen. [¨] _Norske vid._

_Selsk._ _Skr._ _Mat._ _Nat._ _Kl._, 1:1–67, 1912. Reprinted in _Selected_ _Mathematical_ _Papers_ _of_
_Axel_ _Thue_, T. Nagell, editor, Universitetsforlaget, Oslo, 1977, pp. 413–478.


[56] J. Vesti. Extensions of rich words. _Theoret._ _Comput._ _Sci._, 548:14–24, 2014.


[57] J. Vesti. Rich square-free words. _Theoret._ _Comput._ _Sci._, 687:48–61, 2017.


[58] L. Vuillon. Balanced words. _Bull._ _Belg._ _Math._ _Soc._, 10(5):787–805, 12 2003.


[59] E. Zeckendorf. Repr´esentation des nombres naturels par une somme de nombres de

Fibonacci ou de nombres de Lucas. _Bull._ _Soc._ _Roy._ _Li`ege_, 41:179–182, 1972.


56


