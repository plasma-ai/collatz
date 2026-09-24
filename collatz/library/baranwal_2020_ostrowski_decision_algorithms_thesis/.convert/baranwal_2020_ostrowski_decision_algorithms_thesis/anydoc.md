# Decision Algorithms for Ostrowski-Automatic Sequences

by

## Aseem Raj Baranwal

A thesis presented to the University of Waterloo in fulfillment of the thesis requirement for the degree of Master of Mathematics in Computer Science

Waterloo, Ontario, Canada, 2020

c Aseem Raj Baranwal 2020

#### Author’s Declaration

I hereby declare that I am the sole author of this thesis. This is a true copy of the thesis, including any required final revisions, as accepted by my examiners.

I understand that my thesis may be made electronically available to the public.

ii

Abstract

In this thesis, we extend the notion of *k*-automatic sequences to Ostrowski-automatic sequences. We develop a procedure for computationally deciding certain combinatorial and enumeration questions about such sequences that can be expressed as predicates in first-order logic. In Chapter1, we begin with topics and ideas that are preliminary to this work, including a small introduction to non-standard positional numeration systems and the relationship between words and automata. We also provide a brief history of previous work in this area that concerns decidability and automatic theorem-proving. In Chapter2, we define the the- oretical foundations for recognizing addition in a generalized Ostrowski numeration system and formalize the general theory that develops our decision procedure. Next, in Chapter3, we show how to implement these ideas in practice, and provide the implementation as an integration to the automatic theorem-proving software package – Walnut. Further, we provide some applications of our work in Chapter4. These applications span several topics in combinatorics on words, including repetitions, pattern-avoidance, critical exponents of special classes of words, properties of Lucas words, and so forth. In Chapter5, we close with open problems on decidability and higher-order numeration systems, and discuss future directions for research.

iii

Acknowledgements

I thank my supervisor Professor Jeffrey Shallit for his assistance, encouragement and su- pervision of the research presented in this thesis. For the many insightful discussions that helped shape this thesis, I thank Luke Schaeffer, Hamoon Mousavi, Narad Rampersad and Lucas Mol. I also thank my parents for their everlasting support and encouragement. Finally, I thank Professors Jason Bell and Eric Blais for serving as readers for this thesis.

iv

Dedication

This is dedicated to Joe Petrik, who consistently puts appropriate comic strips from several amazing sources in every email he sends out. Thanks, Joe for keeping us happy! Your emails always bring a smile to me. I wish the best for you.

v

# Table of Contents

List of Figuresviii

List of Tablesix

1 Introduction1

1.1 Preliminaries................................. .2
1.1.1 Numeration Systems......................... .2
1.1.2 Continued Fraction Expansion.................... .3
1.1.3 Automatic Sequences......................... .4
1.1.4 Decision Procedures......................... .6
1.2 Previous Work................................ .6
1.2.1 Procedures for *k*-Automatic Sequences............... .6
1.2.2 Procedures for Fibonacci-Automatic Sequences........... .7
1.2.3 Applications to Combinatorics on Words.............. .8
2 Theoretical Framework9

2.1 Ostrowski Numeration System........................ .9
2.2 Decidability.................................. .10
2.3 Constructing the Framework......................... .10
2.3.1 Recognizing the Canonical Representation............. .11
2.3.2 Recognizing the Addition Relation................. .12
2.3.3 States and Transitions of the Adder................. .12
2.3.4 Eliminating Redundant States.................... .15
vi

3 Implementation Details17

3.1 Working with Walnut............................. .17
3.2 Generation Algorithm............................ .18
3.3 Mechanical Verification of the Adder.................... .20
3.4 Examples................................... .21
4 Applications22

4.1 Repetition Threshold for Balanced Words................. .22
4.1.1 Definitions............................... .22
4.1.2 Constructing Balanced Words from Sturmian Words....... .24
4.1.3 Determining the Critical Exponents of x*k*.............. .25
4.2 Critical Exponent of Rich Words...................... .27
4.2.1 Building the Candidate Rich Word r................ .28
4.2.2 Proof of Palindromic Richness.................... .31
4.2.3 Determining the Critical Exponent................. .33
4.3 Infinite Binary Words Avoiding Antisquares................ .35
4.3.1 Construction of the Candidate Word................ .36
4.3.2 Absence of Antisquares and the Critical Exponent......... .40
4.4 Properties of Lucas Words.......................... .42
5 Open Problems45

5.1 Stronger Decidability Results........................ .45
5.1.1 The Language of Quotients..................... .45
5.1.2 Computing the Largest Special Point................ .46
5.2 General Implementation for an Irrational Number............. .48
5.3 Higher-Order Numeration Systems..................... .49
5.4 Repetition Threshold for Infinite Words................... .50
References52

vii

# List of Figures

1.1 DFAO computing the Thue-Morse sequence t................ .6
1.2 DFAO computing the infinite Fibonacci word f............... .7
2.1 Automaton recognizing a canonical Ostrowski representation........ .11
2.2 Automaton recognizing an Ostrowski addition relation........... .13
2.3 Minimized Ostrowski adder.......................... .16
4.1 DFAO for the infinite rich word r....................... .29
4.2 Significance of *i;j;m;n* in the predicate RichFactor............ .33
4.3 Pairs (*n;p*) satisfying the predicate HighestPowersR............ .34
4.4 DFAO computing the infinite word w avoiding antisquares......... .37
4.5 Periods associated with cubes and higher powers in w........... .40
4.6 Pairs (*n;p*) accepted by the predicate HighestPowersW........... .41
4.7 DFAO computing the infinite Lucas word.................. .43
viii

# List of Tables

3.1 Global variables for the adder generation algorithm............. .18
3.2 Walnut commands to generate and verify an Ostrowski adder....... .21
4.1 Parameters, *y*, and *y⁰* for construction of balanced words x*k*....... .24
4.2 Computational statistics for predicates involving x*k*............. .27
ix

# Chapter 1

# Introduction

The goal of this thesis is to develop and explain a procedure for mechanically deciding certain combinatorial and enumerative properties of sequences that are automatic in some numeration system, that is, there exists a finite-state machine that, on input *n* expressed in that numeration system, computes the *n* th symbol in the sequence. Our procedure works for properties that can be expressed as predicates in first-order logic, and, in principle, is applicable to any Ostrowski numeration system, which are a generalization of the standard base-*k* number systems (defined in Section2.1). We provide the fundamental decidability result in Theorem1.3. This is not a new result, but we apply it to a broader class of automatic sequences, the Ostrowski-automatic sequences. The primary contributions of this thesis are Theorems2.1and2.2, where we provide the main result about recognizing Ostrowski addition. This interesting result has led to the application of these decision procedures to several problems in combinatorics on words. For example, it enables us to decide certain combinatorial questions about a broad class of sequences that was not possible computationally before this development. The second contribution of this thesis is Section3.2, where we provide an algorithm to implement the decision procedure for the case of quadratic irrational numbers, as part of the software package Walnut. The third contribution is Chapter4, where we discuss four different applications of the developed procedures. First, we resolve a conjecture by Rampersad et al. [46] about the repetition threshold for balanced words, for alphabets of size 8. Second, we make the first progress on the problem of determining the repetition threshold for infinite palindrome-rich words. Third, we show the existence of an infinite binary word that avoids large antisquares. Fourth, we determine certain properties of Lucas words, which is not a new result, but we show that our procedure can retrieve several such results in a few milliseconds, purely with

machine computation. The implementation, along with the command files required for all proofs and examples in Chapters3and4are available onGitHub. Some of the text in Chapters2and5and Sections4.1and4.2is taken verbatim from previous papers that have contributions by the author [4,5], and a paper that will be submitted to the journal *Theoretical Computer* *Science*.

## 1.1 Preliminaries

We begin with some preliminary definitions and ideas essential to the work in this thesis.

### 1.1.1 Numeration Systems

A numeration system (or a numeral system) is a method for expressing elements of N using a consistent set of symbols.

Definition 1.1. A numeration system is a triple *N* = (*;L;fN*) consisting of

a finite alphabet,;

a language *L*; and

#### an onto function fN: ! N.

The elements of *L* are called *representations*, and we say *w 2 L* is a representation for an integer *N* 0 if *fN*(*w*) = *N*. For convenience, we write *fN*(*w*) as *hwiN*, or sometimes as [*w*]*N*.

*Remark.* Every integer *n 2* N has at least one representation *2 L*, and can have more than one representation.

Below we list some of the most popular numeration systems in computer science and mathematics.

Base-*b* representation for *b* 2 is the most well known. It is defined by the triple (*b;* *b* *;fb*) where *b*= *f*0*;* 1*;:::;b* 1*g*, and X *han* 1*an* 2*a₀ib*= *aib* *i* *:* 0 *i<n*

For example, in base-3, *h*1002*i₃* = 29. This is the most significant digit (MSD) first notation.

Bijective base-*b* representation for *b* 1 is the triple (*f*1*;:::;bg; f*1*;:::;bg ;fb*) where X *han* 1*an* 2*a₀ib*= *aib* *i* *:* 0 *i<n*

It is known that *fb*: *f*1*;:::;bg!* N is a bijection [27].

Fibonacci (Zeckendorf) representation is based on Fibonacci numbers [59]. It is defined by the triple (*f*0*;* 1*g;LF;fF*), where *LF f*0*;* 1*g* is the set of words that do not contain two consecutive 1’s, and X *han* 1*an* 2*a₀iF*= *aiFi*+2*;* 0 *i<n*

#### where (Fi)i 0is the Fibonacci sequence.

The Zeckendorf representation is a special case of a more general class of numeration systems, called the Ostrowski numeration systems, which we introduce in Section2.1.

### 1.1.2 Continued Fraction Expansion

Definition 1.2. We say that a sequence of integers [*d₀*;*d₁;d₂;:::*] with *di*1 for *i* 1 is the simple continued fraction (or just *continued fraction*) expansion of a real number if

<u>1</u> = *d₀* + *:* <u>1</u> *d₁* + *d₂* +

Here are some examples of the continued fraction expansion of real numbers. As usual, an overline or vinculum denotes a repeating block.

The golden ratio *’* = [1; 1]. *p* 2 = [1; 2].

The base of the natural logarithm, *e* has a noticeable pattern in its continued fraction expansion: *e* = [2; 1*;* 2*;* 1*;* 1*;* 4*;* 1*;* 1*;* 6*;:::*] (A003417).

The continued fraction of has no known simple pattern: = [3; 7*;*15*;* 1*;*292*;:::*] (A001203).

It is known that a real number is rational if and only if its continued fraction is finite. Furthermore, is an irrational root of a quadratic equation, or simply a *quadratic* *irrational*, if its continued fraction is ultimately periodic. For example, *p* <u>63 10</u> = 0*:* 55923 = [0; 1*;* 1*;* 3*;* 1*;* 2*;*1]*:* 107

Here we call the sequence 0*;* 1*;* 1*;*3 the *preperiod*, and 1*;* 2*;*1 the *period*. For a real number = [*d₀*;*d₁;d₂;:::*], we say that *pi=qi*= [*d₀*;*d₁;d₂;:::;di*] is a *con-* *vergent* of where the *pi*and *qi*satisfy the following relations:

*p₀* = *d₀; p₁* = *d₁d₀* + 1*; pi*= *dipi* 1+ *pi* 2*;* and (1.1) *q₀* = 1*; q₁* = *d₁; qi*= *diqi* 1+ *qi* 2*:* (1.2)

### 1.1.3 Automatic Sequences

In this section, we formalize the definition of an automatic sequence and state some char- acterizations. First, we require some preliminary definitions.

Definition 1.3. A deterministic finite automaton with output or DFAO is defined by a 6-tuple (*Q;;;q₀;;*), where

*Q* is a nonempty set of states,

is the input alphabet,

: *Q! Q* is the transition function,

*q₀ 2 Q* is the initial state,

is the output alphabet, and

: *Q !* is the output mapping.

The domain of is extended to *Q* in the usual way, that is, for a word *w* = *xa* where *w;x 2* and *a 2* we define (*q₀;w*) = ( (*q₀;x*)*;a*). On input *w*, the DFAO outputs ( (*q₀;w*)). When drawing a DFAO, we label the states *q=b* to denote that the state *q* has output (*q*) = *b* associated with it. The function *f* :*!* is called a *finite-state function* if it is computed by some DFAO *M* = (*Q;;;;q₀;*).

Theorem 1.1. *([1], Theorem 4.3.1) Let M* = (*Q;;;q₀;;*) *be a DFAO. Then the set*

*Id*(*M*) = *fw 2* : ( (*q₀;w*)) = *dg*

*is a regular language for all d 2.*

Definition 1.4. A *k*-automatic sequence is an infinite sequence a = (*an*)*n* 0over a finite alphabet such that there exists a DFAO that reaches some state *q* with output *an*after completely processing the input *n* expressed in base *k* [1].

Automatic sequences appear in the literature as early as 1960 by B¨uchi [14], and in 1969 by Cobham where he referred to them as *uniform tag sequences* [17,18]. Eilenberg also discussed these sequences in [26], where they are called *k-recognizable*. Since then, there have been several characterizations of these sequences, and researchers have worked on many problems associated with them [1]. In a review of B¨uchi’s paper [35], McNaughton pointed out that Theorem 4 in [14] is incorrect. Specifically, B¨uchi falsely stated that the system containing =*;*+, and the constant monadic predicate “is a power of 2” forms a first- order arithmetic that is intertranslatable with weak second-order arithmetic. A version of this claim is true, but relies instead on the function *Vk*(*n*): the highest power of *k* dividing *n*, instead of *vk*(*n*): the exponent of the highest power of *k* dividing *n*. When talking about the automatic sequence corresponding to the DFAO *M*, the set *Id*(*M*) is sometimes also called a *fiber*. Thus, Theorem1.1shows that DFAOs, DFAs and regular languages are closely related, and gives another characterization of automatic sequences. We also note a crucial property of Definition1.4: the property of being *k*- automatic does not depend on whether the input is read MSD first or LSD first, due to the following theorem.

Theorem 1.2. *([1, Theorem 4.3.3]) Let f* : *! be a finite state function. Then so is* *the function f* *R* *defined by f* *R*

(*w*) = *f* (*w*
*R* )*.*

Cobham also described another characterization of *k*-automatic sequences, as images of fixed points of *k*-uniform homomorphisms, i.e., morphisms *h* that map every symbol to a word of *k* letters. In [16], Christol showed that for a sequence (*an*)*n* 0over the alphabet P *n*, it is *k*-automatic if and only if the formal power series *n* 0 *g*(*an*)*X* is algebraic over *GF*(*k*)[*X*] for an injective function *g* : *! GF*(*k*). Following this result, Christol et al. gave another characterization of these sequences for *k* = *p* *n*, a prime power.

Example 1.1. The Thue-Morse sequence t = *t₀t₁t₂* = 01101001, named after Axel Thue [55], is given by the DFAO in Figure1.1, where *tn*is the output associated with the state reached on completely reading *n* in base 2.

Figure 1.1: DFAO computing the Thue-Morse sequence t.

### 1.1.4 Decision Procedures

The logical theory Th(N*;*+), called Presburger arithmetic, is decidable [44]. B¨uchi [14] showed that the resulting theory from adding the function *Vk*(*n*) = *k* *e*, for some fixed integer *k* 2, where *e* = max*fi* : *k* *i* *jng* is also decidable. For more details on this topic, see [12,11,53]. Therefore, we have the following theorem (see [53]).

Theorem 1.3. *There exists an algorithm that, given a proposition P phrased using only the* *universal and existential quantifiers, addition, subtraction, logical operations, comparisons,* *and indexing into one or more automatic sequences, will decide the truth of P.*

## 1.2 Previous Work

In this section, we provide a survey of previous work related to decidability and decision procedures for automatic sequences.

### 1.2.1 Procedures for k-Automatic Sequences

It is known that several questions about an automatic sequence can be answered by per- forming transformations on the corresponding DFAO. In his master’s thesis [50], Schaeffer used a logical theory based on the first-order theory of N, by representing a sequence *w 2* *!* as a finite set of unary predicates *fPaga2*, such that *Pa*(*i*) is true if *wi*= *a*. These predicates enable indexing into the sequence *w*, and the logical theory is Th(N*; fPaga2*). Thus, if *w* is automatic in a numeration system then this theory is decidable. Schaeffer also gave several applications of this result. These applications include com- puting the supremum of a set of rational numbers described by an automaton, and thus, deciding the critical exponent and related properties of *k*-automatic words (see [51]). We discuss such properties in more detail for a different class of sequences in Chapter4.

### 1.2.2 Procedures for Fibonacci-Automatic Sequences

The notion of *k*-automatic sequence extends naturally to other numeration systems. We say an infinite sequence a = (*an*)*n* 0is *N*-automatic if it is computable by a DFAO that reads (*n*)*N*: the representation of integer *n* in the numeration system *N*, and produces output *an*associated with the last state reached.

Example 1.2. The infinite Fibonacci word is given by f = *h* *!*

(0) = 01001010, where
the morphism *h* is defined as follows:

*h*: 0*7!* 01 1*7!* 0.

Here, *h* *!*

(0) refers to the fixed point of the morphism *h* at 0, and is given by lim*n!1h*
*n*

(0).
The word f is Fibonacci-automatic, meaning that there exists a DFAO that reads in an integer *n* in the Fibonacci representation and produces f [*n*] as the output associated with the last state reached.

Figure 1.2: DFAO computing the infinite Fibonacci word f.

Note that the automaton only reads canonical (Zeckendorf) representations that do not have two consecutive 1’s. In [37], the authors implement a procedure for deciding properties of Fibonacci-automatic words. They also use the procedure to recover and improve several results about the Fibonacci word from the literature, such as the existence of repetitions and patterns, that is, squares, cubes, palindromes, and so on. We can naturally extend Theorem1.3for *k*-automatic sequences to a broader class, consisting of sequences that are automatic in a generalized numeration system, such that addition in that numeration system can be performed by an automaton. It is known that this is possible for the Fibonacci representation, and the authors in [37] provide an adder automaton for the same. In Chapter2, we provide an adder framework for the class of Ostrowski numeration systems, which is, in a way, a generalization of the Fibonacci system. Then, in Chapter3, we implement the adder for the quadratic case.

### 1.2.3 Applications to Combinatorics on Words

The decision procedures developed for both *k*-automatic and Fibonacci-automatic se- quences have unlocked answers to several combinatorial questions on these sequences. In [23], Du et al. show that there exists an aperiodic infinite binary word avoiding the pattern *xxx* *R*, where *x* *R* denotes the reversal of the word *x*. This is the first result on pattern avoidance involving a nonuniform morphism to be proved purely by machine computation. In another paper by the same authors [24], they examine enumeration questions such as the number of distinct squares that occur in an infinite word, and abelian properties of Fibonacci-automatic sequences. With the right set of procedures, a wide variety of combinatorial questions can be an- swered. For example, using only machine computation, we can comment on the existence of certain kinds of repetitions and patterns in a given automatic sequence, such as palin- dromes, reversals, squares, overlaps, and so forth. In [52], Schaeffer and Shallit proved some results about closed, palindromic, rich, privileged, trapezoidal, and balanced words in automatic sequences. In [38], Mousavi and Shallit studied properties of the tribonacci word. Currie et al. have recently solved three open problems concerning squarefree arith- metic progressions in infinite words [19]. In [54], the authors proved various results about the largest exponent of a repetition in a circularly considered factor of the Thue-Morse word. They also generalized some previous results in this area. In [39], Ng et al. presented some pattern-avoidance results concerning squares and antisquares. They also proved the existence of an infinite binary word simultaneously avoiding all occurrences of *xh*(*x*) for every nonerasing morphism *h* and all sufficiently large words *x*. Bonardo, Frid and Shallit [9] showed several recurrence relations and an explicit formula for the number of factoriza- tions of the length-*n* prefix of the Fibonacci word into a decreasing sequence of standard Fibonacci words. Another interesting application involves the class of balanced words, which are discussed further in Section4.1. In [46], Rampersad et al. studied the critical exponent of infinite balanced words. They also explored a computational approach to the problem using the procedure developed by Du et al. in [37]. Similar procedures have been applied to problems in number theory as well. In [6], Bell et al. proved some new theorems in additive number theory. Specifically, they showed that every natural number greater than 25 is the sum of at most three natural numbers whose base-2 representation has an equal number of 0’s and 1’s.

# Chapter 2

# Theoretical Framework

In this chapter, we provide the formal definition of the fundamental framework that devel- ops the decision procedure using automata theory. An implementation of the developed procedure can then computationally decide certain questions about sequences automatic in the corresponding numeration system. We start with a description of the Ostrowski numeration system.

## 2.1 Ostrowski Numeration System

Named after the mathematician Alexander Markowich Ostrowski [40], the Ostrowski nu- meration system is a representation system for integers, based on the continued fraction of an irrational number. Recall from Section1.1.2that the continued fraction of an irrational number is infinite.

Definition 2.1. Let = [*d₀*;*d₁;d₂;:::*], and let (*pi*)*i* 0and (*qi*)*i* 0be the sequences de- noting respectively, the numerator and denominator of the convergents of. Then, the *Ostrowski-numeration system* is defined as a representation system for non-negative in- tegers, such that any *N* 0 can be uniquely represented in MSD-first notation as X *N* = [*an* 1*an* 2*a₀*] = *aiqi;* 0 *i<n*

where

1. 0 *a₀ < d₁*,

2. 0 *aidi*+1, for *i* 1, and
3.for all *i* 1, if *ai*= *di*+1then *ai* 1= 0. We call such a unique representation a *canonical* representation of *N* in the correspond-
ing Ostrowski-numeration system and write it as *N* = [*ak* 1*ak* 2*a₀*]. We observe that *d₀* plays no role in the representation. Therefore, for all practical purposes we can assume *d₀* = 0, and hence 0 *< <* 1. Furthermore, we observe that if *d₁* = 1 then *q₀* = *q₁* = 1, implying that for every non-negative integer *N*, the least significant digit in the represen- tation, *a₀*, is always 0. Thus, we can further assume that *d₁* 2, so that 0 *< <* 1*=*2.

Example 2.1. Consider = 1*=* 2 = [0; 2*;*1], where is the golden ratio. The corre- sponding Ostrowski numeration system is the Zeckendorf representation that we saw in Section1.1.1defined by the Fibonacci sequence (*qn*)*n* 0= 1*;* 2*;* 3*;* 5*;* 8*;:::*. For example, the representation for *N* = 23 is [1000010]. *p p* Example 2.2. Consider = 1*=S*= 2 1 = [0; 2], where*S*= 2 + 1 is the silver ratio. The corresponding Ostrowski numeration system is based on the Pell sequence (*qn*)*n* 0= 1*;* 2*;* 5*;*12*;:::*. For example, the representation for *N* = 27 is [2011].

## 2.2 Decidability

In Section1.2we discussed previous work on procedures developed for deciding properties of *k*-automatic and Fibonacci-automatic sequences. We extend these results to a general- ized Ostrowski numeration system by showing that addition in any Ostrowski numeration system can be performed using an automaton. Hieronymi and Terry [31] recently showed that addition for an Ostrowski-numeration system is recognizable when is a quadratic irrational number. In Chapter3, we provide an implementation for this case. Frougny and Solomyak [28] have shown that addition is computable in any of the Pisot numeration systems, and hence, a theorem analogous to Theorem1.3holds for these systems as well.

## 2.3 Constructing the Framework

For a generalized Ostrowski-numeration system with = [0; *d₁;d₂;:::*], let *L* denote the language of canonical representations. To define the framework, we require two automata: first, an automaton that accepts all canonical representations of non-negative integers and

rejects representations that do not obey the canonical rules, and second, an automaton that recognizes the addition relation in this numeration system.

### 2.3.1 Recognizing the Canonical Representation

Recall the canonical rules for an Ostrowski-numeration system. In this section, we provide an automaton that recognizes the language *L* of valid canonical representations. This automaton reads two inputs in parallel, in MSD-first notation — a representation *x* = *xk* 1*xk* 2*x₀*, and the sequence of the continued fraction *d* = *dkdk* 1*d₁* — and accepts if and only if the representation is canonical. For details on how two inputs are read in parallel, see [37, Section 2]. Informally, to read *m* inputs over an alphabet, we project the *i* th symbols of all the inputs into an *m*-tuple, thereby extending the alphabet to. | {z} *m*-times The input symbol being read by the automaton is denoted by the pair (*di;xi* 1), where *xi* 1is a symbol in *x* and *di*is the corresponding symbol in <u>d</u> (Figure2.1). For example, consider the Fibonacci numeration system where = [0; 2*;*1], and a representation *x* = 10010. The tuples read in order are (1*;*1)*;*(0*;*1)*;*(0*;*1)*;*(1*;*1)*;*(0*;*2).

Figure 2.1: Automaton recognizing a canonical Ostrowski representation.

Theorem 2.1. *For* = [0; *d₁;d₂;:::*]*, the automaton in Figure2.1accepts an input* (*x;d*) *if and only if x is a canonical representation in the Ostrowski-numeration system.*

*Proof.* Let be the alphabet for all representations. According to the canonical rules, every symbol in *x* that equals the corresponding symbol in the sequence of continued fraction *d* must be followed by a 0. This rule is enforced by the transitions (*di;di*) for *s₀! s₁* and (*di;*0) for *s₁! s₀*. Furthermore, the least significant symbol in *x* must be less than *d*<u>1,</u> which is enforced by the transition (*di;di*) ending in the non-accepting state *s₁*.

### 2.3.2 Recognizing the Addition Relation

In order to recognize the addition relation, we require an automaton that reads three integers represented in their canonical representation *x;y;z*, along with the sequence of continued fraction *d* in parallel, and accepts if [*x*] + [*y*] = [*z*]. To construct this au- tomaton, we use an idea given by Luke Schaeffer to encode information about the required difference in values within the states of the automaton. Recall that (*qn*)*n* 0is the sequence of denominators of the convergents of, and is used as place values for the numeration system. To work on parallel inputs, we pad the smaller inputs with leading 0’s so that *jxj* = *jyj* = *jzj* = *k*. We let

*x* = *xk* 1*xk* 2*x₀;* *y* = *yk* 1*yk* 2*y₀;* and *z* = *zk* 1*zk* 2*z₀:*

We also define *w* = *wk* 1*wk* 2*w₀* where *wi*= *zi*(*xi*+ *yi*) for all 0 *i < k*. Note that P the integer value represented by any sequence *u* = *uk* 1*u₀* is [*u*] = 0 *i<k* *qiui*. For ease of notation, we say that the automaton reads a pair of parallel inputs (*d;w*) instead of the 4-tuple (*d;x;y;z*). This does not affect the result as we are only concerned with the difference *zi*(*xi*+ *yi*) instead of their actual values.

### 2.3.3 States and Transitions of the Adder

We label the states with a pair of integers (*r;s*). We denote the adder automaton by the tuple *A* = (*Q;;* (*r₀;s₀*)*;F;*), where *Q* is the set of states (*r;s*) for all *r;s 2f*1*;* 0*;* 1*g*, *F* = *f*(*r;s*) *2 Q* : *s* = 0*g* is the set of final states, (*r₀;s₀*) is the initial state, and is the transition function extended to the domain *Q* as usual. We construct the automaton such that if we start from the state (*r;s*) and read the input (*di;wi* 1)(*di* 1*;wi* 2) (*d₁;w₀*), then we reach an accepting state if and only if X *qjwj*= *rqi* 1+ *sqi:* (2.1) 0 *j<i*

Intuitively, we model the states (*r;s*) such that the remaining sequence of input eval- uates to the difference *rqi* 1+ *sqi*. Before we proceed, there are two crucial observations. In the canonical representation, every non-negative integer has a unique representation. Therefore, a representation of the form *u* = 10 *k* evaluates to [*u*] = *qk*, analogous to a representation in base *b* of the form 10 being a power of *b*. Hence, we have that 2*qi*+ 2 [*wi* 1*wi* 2*w₀*] *qi*1.

Furthermore, we note that *r₀* = *s₀* = 0, since we want *A* to accept if and only if P 0 *i<k* *qiwi*= 0. For the same reason, we must have ((0*;*0)*;*0) = (0*;*0), that is, in the initial state the transition on reading the pair (*di;*0) keeps the DFA in the same state. Note that although the input being read is a pair (*di*+1*;wi*), yet to decide the transition we are only concerned with how *wi*is related to *di*+1. Therefore, for ease of notation, we write ((*r;s*)*;wi*) instead of ((*r;s*)*;* (*di*+1*;wi*)).

Figure 2.2: Automaton recognizing an Ostrowski addition relation.

Theorem 2.2. *If the automaton in Figure2.2is to process an input of length i: wi* 1*w₀,* *starting in an arbitrary state* (*r;s*) *for r;s 2f*1*;* 0*;* 1*g, then the transitions from state* (*r;s*) *that may lead to an accepting state are of the form wi* 1= *r* + *sdit for t 2f*1*;* 0*;* 1*g,* *and the destination state is* (*s;t*)*.*

*Proof.* After reading in the first symbol *wi* 1, the sum of the remaining input is bounded

as follows: X 2*qi* 1+ 2 *qjwjqi* 11*:* 0 *j<i* 1

The upper bound is achieved when all *xj;yj*are 0 for *j < i* 1 and [*zi* 2*z₀*] = *qi* 11, while the lower bound is achieved when all *zj*are 0 and the *xj*’s and *yj*’s both evaluate to *qi* 11. Combining these bounds with the definition of a state in Equation (2.1) and separating out the immediate next transition, we get

2*qi* 1+ 2 (*rqi* 1+ *sqi*) *wi* 1*qi* 1*qi* 11*:*

Therefore, for the upper bound on *wi* 1we have

*wi* 1*qi* 1*rqi* 1+ *sqi*+ 2*qi* 12 *rqi* 1+ *s*(*diqi* 1+ *qi* 2) + 2*qi* 12 (*r* + *sdi*+ 2)*qi* 1+ *sqi* 22*:*

For *s >* 0, we have

*wi* 1*qi* 1(*r* + *di*+ 2)*qi* 1+ *qi* 22*:*

Since *wi* 1= *zi* 1(*xi* 1+ *yi* 1), we also have that *wi* 1*di*. Hence, in this case we get

*wi* 1*qi* 1(*r* + *sdi*+ 1)*qi* 1 =*) wi* 1(*r* + *sdi*+ 1)*:*

For *s* 0, we have

*wi i*+ 2)*q*

|q (r + sd|+ sq|2|
|---|---|---|
|1 i 1|i 1|i 2|
||i 1||
|i 1|||
|i 1|i||
|1 i 1|1||
|i 1|i 2|i 1|

*<* (*r* + *sdi*+ 2)*q* =*) w* (*r* + *sdi*+ 1)*:*

Hence, we get the upper bound *w* (*r* + *sd* + 1). For the lower bound, consider

*wi* 1*qirq* + *sqiqi*+ 1 *rq* + *sdiqi* 1+ *sq q* + 1 (*r* + *sdi*1)*qi* 1+ *sqi* 2+ 1 =*) wi* 1(*r* + *sdi*1)*:*

Therefore, we have the following bounds on *wi* 1.

*r* + *sdi*1 *wi* 1*r* + *sdi*+ 1*:* (2.2)

Hence, all transitions are of the form *r* + *sdit* for some *t 2 f*1*;* 0*;* 1*g*. Furthermore, consider the transition *r*+*sdit* originating at state (*r;s*). If we separate out the immediate next transition, we have that X *qjwj*+ *wi* 1*qi* 1= *rqi* 1+ *sqi* 0 *j<i* 1 X *qjwj*= *rqi* 1+ *sqi*(*r* + *sdit*)*qi* 1 0 *j<i* 1 = *s*(*diqi* 1+ *qi* 2) (*sdit*)*qi* 1 = *sqi* 2+ *tqi* 1*:*

This essentially gives us the transition function,

((*r;s*)*;r* + *sdit*) = (*s;t*) for all *t 2f*1*;* 0*;* 1*g:* (2.3)

The initial state is (0*;*0). From Theorem2.2, it follows that there are only 9 states required, for *r;s 2f*1*;* 0*;* 1*g* and each of them has three transitions from it, of the form *r* + *sdit* for *t 2f*1*;* 0*;* 1*g*. We provide this automaton in Figure2.2, where states are labeled (*r;s*) and a transition from state (*r;s*) to state (*s;t*) is labeled *wi* 1= *r* + *sdit*. In the next section, we show that two of these states are never part of an accepting path, and hence, they can be removed.

### 2.3.4 Eliminating Redundant States

Observe that the bound in Equation (2.2) can be improved for specific values of *r*, *s* and

*t*. First, we have that *wi* 1*di*. Therefore, all transitions labeled *di*+ 1 and *di*+ 2 can be removed. Next, consider the initial state (0*;*0). From this state we cannot have a transition with *wi* 1*<* 0, because the maximum value that *zi* 2*z₀* can take is *qi* 11 and the sum required to close the gap will be *qi* 1, implying that it will never lead to an accepting state. Hence, the transition 1 from (0*;*0) to (0*;*1) can also be removed. After removing these transitions, the non-final state (1*;*1) does not have a transition to any other state, so it can be removed along with all its transitions. Since *wi* 1= 0 implies

that *zi* 1= *di*and *zi* 2= 0, we now consider state (0*;*1). The only outgoing transition from this state is to state (1*;*0) labeled *di*. In any canonical representation *u* = *ui* 1*ui* 2*u₀*, we have *u₀ < d₁*; therefore, if we take the transition *di*from (0*;*1), there must exist another transition from (1*;*0) with *wi* 20. The only such transition is 0, which takes us back to (0*;*1). Therefore, there is no path from state (0*;*1) that leads to an accepting state, implying that the state can be removed. The minimized adder is given in Figure2.3.

Figure 2.3: Minimized Ostrowski adder.

In the next chapter, we present an implementation of the Ostrowski adder and integrate it with Walnut, automatic theorem-proving software written by Hamoon Mousavi [36]. Our implementation considers the case where is a quadratic irrational number. The more general implementation for an arbitrary real requires encoding the terms of the continued fraction of and reading it in parallel with the three inputs *x;y;z* of the addition relation. We discuss this further in Section5.2.

# Chapter 3

# Implementation Details

To decide properties of Ostrowski-automatic sequences that are expressible in first-order logic, the adder must be expressed in a machine-readable format. Walnut has the feature to generate a base-*b* adder for any *b* 2. In [37], Mousavi et al. extended Walnut by providing an implementation of a Fibonacci adder. In this chapter, we extend it further and generalize this feature to be able to generate any Ostrowski-numeration system for quadratic irrationals. An adder in Walnut is an automaton that takes in 3 inputs *x;y;z* in parallel, and accepts if and only if *x* + *y* = *z*. Since the alphabet for the representations is finite, and transitions in the constructed adder (see Figure2.3) depend on *wi*= *zixiyi*, we model the transitions as triples (*xi;yi;zi*). For example, for an alphabet *f*0*;* 1*g* and *wi*= 0, the transitions will be (0*;* 0*;*0), (0*;* 1*;*1) and (1*;* 0*;*1). Since the current implementation is restricted to a 3-input automaton, we implement the adder for the case where is a quadratic irrational.

## 3.1 Working with Walnut

To understand the preliminaries about Walnut and how it works, see [36]. We recall that a custom numeration system can be introduced in Walnut by giving it the automata recognizing a canonical representation in that system, and the addition relation. In theory, the comparison automaton is also required, that is, recognizing (*x;y*) : *x < y*; however, if representations are canonical then a simple lexicographical comparison suffices. In this chapter, we write a module that generates the representation and addition au- tomata for any Ostrowski-numeration system for quadratic irrational, using 3 input

parameters: a name for the numeration system, the *preperiod*, and the *period* of the con- tinued fraction of. The Walnut version equipped with this implementation supports a new command ost. To create a numeration system based on some quadratic irrational, one can simply use the ost command with the desired parameters. An example is given below.

Example 3.1. To generate the Fibonacci numeration system, we have = 1*=* 2 = [0; 2*;*1]. So the preperiod is [0 2] and the period is [1]. Hence, we use the following command, which generates the required representation and addition automata.

ost fib [0 2] [1];

Now one can use this numeration system in predicates like usual:

eval test "?msd_fib <predicate>";

|Variable|Initialized value|Description|
|---|---|---|
|q₀|((0; 0); 0; 0)|Denotes a state of the NFA.|
|Q|fq₀ g|Denotes the set of all states of the NFA.|
|F|fg|Denotes the set of final states of the NFA.|
|queue|fg fg|BFS queue used to explore new states. Transition function for the NFA.|
||Specified by Figure2.3|Transition function for the 4-input adder.|
|d|[ d₁ ;:::;d m ;d m +1|;:::;d m + n] Continued fraction expansion of.|

Table 3.1: Global variables for the adder generation algorithm.

## 3.2 Generation Algorithm

To generate the 3-input adder for a given set of parameters: the preperiod and the period, we start simultaneously in all states in the 4-input automaton (see Figure2.3) and traverse through the states that are reachable in a breadth-first fashion. This creates an NFA *M* = (*Q;;;q₀ 2 Q;F Q*), which we later determinize and minimize to produce the final adder. Let be a quadratic irrational number, and let the continued fraction of have prepe- riod [*d₁;:::;dm*] and period [*dm*+1*;:::;dm*+*n*]. A node (state) in the NFA is defined as a

triplet (*b;is;ic*), where *b* = (*rb;sb*) represents one of the seven states in Figure2.3, and 1 *is;icm* + *n* represent respectively the starting index and current index of the cor- responding value in the continued fraction of. We denote the transition function of the minimized 4-input adder by, so that ((*r;s*)*;r* + *sdit*)=(*s;t*). For ease of nota- tion, we denote by ((*r;s*)*;*) the set of all states (*s;t*) such that there exists a transition (*r;s*)*!* (*s;t*). We present the algorithm as a set of three procedures. Informally, the algorithm con- structs an NFA that accepts the desired continued fraction and intersects it with the automaton in Figure2.3. The main procedure is Procedure1– GenerateStates, which calls two subroutines AddTransition and MarkFinalStates. The NFA is then mini- mized using Hopcroft’s algorithm [32].

*Remark.* The initial values of the global variables that are accessible by all procedures are given in Table3.1.

Procedure1– GenerateStates — starts with the initial state, takes transitions to all states where the input may start, and performs a breadth-first search over all possible expected inputs, creating all the required states and adding all the transitions.

Procedure 1 GenerateStates 1:

|for i|1 to m + n do|
|---|---|
|q (q₀;)|((0; 0);i;i)|
|Q|Q [fqg|

2: 3: (*q₀;*) *[fqg* 4: 5: queue.push(*q*) 6: end for 7: while queue *6*= *fg* do 8: *q* = ((*r;s*)*;is;ic*) queue*:* pop() 9: for (*s;t*) *2* ((*r;s*)*;*) do 10: if *ic>* 1 then 11: AddTransition(*q;s;t;ic*1) 12: end if 13: if *ic*= *m* + 1 then 14: AddTransition(*q;s;t;m* + *n*) 15: end if 16: end for 17: end while 18: MarkFinalStates

Procedure2– AddTransition — adds a transition in the NFA. If the required desti- nation state exists, then we only add the appropriate transition; otherwise, we also create the new state and push it to the queue. This ensures that we explore all possible paths from the new state in the breadth-first search.

Procedure 2 AddTransition(*q;s;t;index*) 1: *u* ((*s;t*)*;is;idx*) 2: (*q;r* + *sdidxt*) (*q;r* + *sdidxt*) *[fug* 3: if *u =2 Q* then 4: *Q Q [fug* 5: queue.push(*u*) 6: end if

Procedure3– MarkFinalStates adds the final states to *F*. Recall from Section2.3.2 that a state with label (*r;s*) is final if *s* = 0. Therefore, in the NFA, we mark those states *q* = ((*r;s*)*;is;ic*) as final, for which *s* = 0 and *ic*= 1. The latter condition is required in order to make sure we completely read the input.

Procedure 3 MarkFinalStates 1: for *q 2 Q* do 2: *q* = ((*r;s*)*;is;ic*) 3: if *s* = 0 and *ic*= 1 then 4: *F F [fqg* 5: end if 6: end for

## 3.3 Mechanical Verification of the Adder

In [37], the authors show that the generated adder can itself be verified mechanically. To show that an adder *A* specifies a function *A*(*x;y*), we assert that there is exactly one sum of *x* and *y* using the predicates

*8x 8 y 9z A*(*x;y;z*)*;* and (3.1) *8x 8 y 8u 8v* (*A*(*x;y;u*) *^A*(*x;y;v*)) =*) u* = *v:* (3.2)

To check associativity, we use the predicate

*8x 8y 8z 8w 8r 8s 8t*(*A*(*x;y;r*) *^A*(*r;z;t*) *^A*(*y;z;s*)) =*) A*(*x;s;t*)*:*

Next, we can show that the function *A*(*x;y*) indeed performs addition using induction. First, we check that for all *x*, *A*(*x;* 0) = *x*. This translates to the predicate

*8x 8y A*(*x;*0*;y*) *() x* = *y:*

We note that the *successor* can be defined in first-order logic. The following predicate asserts that *y* is a successor of *x* if *x < y* and there do not exist any integers between *x* and *y*. Succ(*x;y*) := (*x < y*) *^* (*8z z x _ z y*)*:*

Finally, we induct using the definition of the successor above.

*8x 8y 8z 8u 8v*(Succ(*y;u*) *^* Succ(*z;v*)) =*)* (*A*(*x;y;z*) *() A*(*x;u;v*))*:*

## 3.4 Examples

We show how the commands work using the Fibonacci numeration system as an example. We already saw how to generate this system in Example3.1. Now we provide a more complete set of commands to create and verify an adder. We copy the adder automaton file Custom Bases/msd_fib_addition.txt in the Automata Library directory and name it Adder.txt for the below commands to work.

|Generation|ost|fib|[0|2]|[1];|
|---|---|---|---|---|---|
||eval def|Function (Ax,y (Ax,y,u,v Succ|Ez|$Adder(x,y,z)) "?msd_fib|"?msd_fib & ($Adder(x,y,u) & $Adder(x,y,v)) => u = v)"; x < y & (Az (z <= x) | (z >= y))";|
|Verification|eval eval|BaseCase Induction ($Succ(y, ((x|+|y|"?msd_fib Ax,z ((x + 0 = z) <=> (x = z))"; "?msd_fib Ax,y,z,u,v u) & $Succ(z, v)) => = z) <=> (x + u = v))";|

Table 3.2: Walnut commands to generate and verify an Ostrowski adder.

Both the predicates BaseCase and Induction evaluate to true, showing that the gen- erated automaton indeed recognizes the addition relation.

# Chapter 4

# Applications

In this chapter, we discuss several applications of our work in the area of combinatorics on words.

## 4.1 Repetition Threshold for Balanced Words

In a paper by Rampersad et al. [46], the authors conjectured that the smallest possible critical exponent of an infinite balanced word over a *k*-letter alphabet is (*k* 2)*=*(*k* 3) for all *k* 5. We resolve this result for all *k* 8, using a formulation of first-order logic and machine computation supported by the decision procedure developed in Chapter2.

### 4.1.1 Definitions

We say that a word *x* is a *factor* of the word *w* if *x* appears as a contiguous subword inside

*w*. Let Fac(*w*) denote the set of all factors of *w*. We begin with some definitions that are used throughout this chapter. Definition 4.1. A word *w* over the alphabet is *balanced* if for every symbol *a 2*, and every pair of words *u*, *v 2* Fac(*w*) with *juj* = *jvj*, we have *jjujajvjaj* 1. Definition 4.2. *Sturmian words*, denoted by c*;*, can be defined in terms of two real parameters*;* with 0*; <* 1, and irrational as follows:
c*;*[*n*] := *b* (*n* + 1) + *cbn* + *c:*

A Sturmian word is called *characteristic* if = 0, and is written as c. In this case, it is well-known that an alternative characterization for these words can be given in terms of the continued fraction expansion of = [*d₀;d₁;d₂;:::*] where *di2* N for *i* 0 and *di*1 for *i* 1. Then c is produced as the limit of the sequence of *standard words sn*defined as follows: *d* 11 *dn* *s₀* = 0*; s₁* = 0 1*; sn*= *sn* 1*sn* 2for *n* 2*:*

The class of Sturmian words and the class of infinite aperiodic balanced words coincide over a binary alphabet. Vuillon [58] provides a survey on some previous work on balanced words, and Berstel et al. [7] provide a survey on Sturmian words.

Definition 4.3. Let *w* = *w₀w₁ wn* 1be a finite word of length *n*. Then *p 2* N is a *period* of *w* if *wi*= *wi*+*p*for all *i* with 0 *i < n p*.

We say that a word *u* has *exponent e* and write *u* = *z* *e*, where *e* = *juj=p* is a positive rational number, and *z* is the prefix of *u* of length *p*. A word may have multiple periods and exponents. We say *u* is *primitive* if its only integer exponent is 1. If *u* is a finite nonempty word, then *u* *!* denotes the infinite word *uuu*.

Example 4.1. The word *w* = alfalfa has three periods: *p₁* = 3, *p₂* = 6, and *p₃* = 7. The corresponding exponents are *e₁* = 7*=*3, *e₂* = 7*=*6, and *e₃* = 1. In this example, *w* is a primitive word since its only integer exponent is 1.

Rampersad et al. [46] gave a method to construct infinite balanced words from binary Sturmian words, using a characterization of recurrent aperiodic balanced words given by Hubert [33]. Their method is based on the notion of the constant gap property.

Definition 4.4. An infinite word w has the *constant gap property* if, for each symbol *a*, there is a positive integer *d* such that the distance between successive occurrences of *a* in w is always *d*.

For example, (0102) *!* = 010201020102 has the constant gap property because the distance between consecutive 0’s is always 2, while the distance between consecutive 1’s (resp., 2’s) is always 4.

Definition 4.5. The *critical exponent* of an infinite word *w* is defined to be the supremum of the set of all rational numbers *e* such that there exists a finite nonempty factor of *w* with exponent *e*.

Definition 4.6. The *repetition threshold* on an alphabet of size *k* is the infimum of the set of exponents *e* such that there exists an infinite word that avoids greater than *e*-powers.

### 4.1.2 Constructing Balanced Words from Sturmian Words

The authors of [46] constructed certain infinite balanced words over the alphabet*k*= *f*0*;:::;k* 1*g*, denoted by x*k*, for 3 *k* 10. Their construction uses characteristic Sturmian words c and a pair of constant gap words *p* y and y⁰, where, y and y⁰ are carefully chosen (see Table *p*

4.1). Here *’* = (1 + 5)*=*2 is the golden ratio. The authors also <u>2 ’</u>
proved that *E*(x₃) = 2 + 2 and *E*(x₄) = 1 + 2; furthermore, they showed that *E*(x₃) is the least possible critical exponent over an alphabet of 3 symbols. A proof that the critical exponent for x₄ is actually minimal was given by Peltom¨aki.

|k|c.f.|y|y⁰|
|---|---|---|---|
||p|!|!|
|3|2 1 [0; 2] 2|(01) !|2 !|
|4|1 =’ [0; 2|; 1] (01)|(23)|
||p|||
||||! !|
|5|2 1 [0; 2]|(0102)|(34)|
||p|!|!|
|6|(78 2 6) = 101 [0; 1|; 2; 1; 1; 1; 1; 1; 2] 0|(123415321435)|
||p|!|!|
|7|(63 10) = 107 [0; 1|; 1; 3; 1; 2; 1] (01)|(234526432546)|
||p|!|!|
|8|(23 + 2) = 31 [0; 1|; 3; 1; 2] (01)|(234526732546237526432576)|
||p|!|!|
|9|(23 2) = 31 [0; 1|; 2; 3; 2] (01)|(234567284365274863254768)|
||p|!|!|
|10|(109 + 13) = 138 [0; 1|; 4; 2; 3] (01)|(234567284963254768294365274869)|

Table 4.1: Parameters, *y*, and *y⁰* for construction of balanced words x*k*.

To prove that these words x*k*do indeed achieve the claimed critical exponent, we use the computational approach based on the methods of Du et al. [24,37]. Using Theorems4.1 and4.2, we can construct a DFAO for each of the balanced words x*k*. Due to the absence of an implementation of numeration systems based on these irrational numbers, the authors in [46] left the proofs for 5 *k* 10 as an open problem. We use our implementation given in Chapter3to prove the results for 5 *k* 8. For *k* = 9 and 10, the memory requirements made the computation infeasible on a machine with 400GB of memory. In theory, the results might be provable on a machine with more memory.

Theorem 4.1. *[1, Theorem 9.1.15] Let N* 1 *be an integer with Ostrowski-representa-* *tion bjb₀. Then* c [*N*] = 1 *if and only if bjb₀ ends with an odd number of* 0*’s.*

Theorem 4.2. *[46, Theorem 12] Let be a quadratic irrational and let* c *be the char-* *acteristic Sturmian word with slope. Let* x *be any word obtained by replacing the* 0*’s in* c *with a periodic sequence* y *and replacing the* 1*’s with a periodic sequence* y⁰*. Then* x *is* *Ostrowski-automatic.*

*Proof.* Let *p* and *p⁰* be the periods of words *y* and *y⁰* respectively. For a positive integer *n*, the value of x[*n*] depends on

1.the value of c [*n*],
2.the number of 0’s modulo *p* in the length-*n* prefix of c [*n*], and
3.the number of 1’s modulo *p⁰* in the length-*n* prefix of c [*n*]. Let *bjbj* 1*b₀* be the Ostrowski-representation of *n*. By [1, Lemma 9.1.9 and The-
orem 9.1.13], we have

*j*c [1*::n*]*j₀* = *bj*(*qjpj*) + *bj* 1(*qj* 1*pj* 1) + + *b₀*(*q₀ p₀*)*;* (4.1) *j*c [1*::n*]*j₁* = *bjpj*+ *bj* 1*pj* 1+ + *b₀p₀:* (4.2)

Here *pi*and *qi*are the numerators and denominators of the convergents of (see Equa- tions (1.1) and (1.2)). Since is a quadratic irrational, its continued fraction is ultimately periodic, implying that the sequences ((*qipi*) mod *p*)*i* 0and (*pi*mod *p⁰*)*i* 0are ultimately periodic. Based on this periodicity, we can construct an automaton that computes the word x*k*.

### 4.1.3 Determining the Critical Exponents of xk

For each of the words x*k*constructed using the parameters in Table4.1, we perform the following procedure to determine its critical exponent. Note that the values of the critical exponents were already conjectured by the authors in [46].

1.Create the required Ostrowski numeration system *N*.
2.Construct the *N*-automaton producing x*k*.
3.Assert with first-order predicates that the maximum possible exponent of a subword in x*k*is
<u>k</u> *k* <u>2</u> 3.

We observe that the DFAO for the words x*k*for 6 *k* 10 are smaller in size if we construct them in LSD-first notation instead of MSD-first. Therefore, all commands below follow the LSD-first notation. We now present the commands that resolve the conjecture for 5 *k* 8. The bal- anced word x*k*is denoted by Xk in the following commands. First, we create the required numeration systems for 5 *k* 10.

ost ns5 [0] [2]; ost ns6 [0 1 2 1 1] [1 1 1 2]; ost ns7 [0 1 1 3] [1 2 1]; ost ns8 [0 1 3 1] [2]; ost ns9 [0 1 2 3] [2]; ost ns10 [0 1 4 2] [3];

Next, we show the commands to verify the critical exponent for each x*k*. As an example, we show the commands for x₆. For other words, the commands are similar and can be found onGithub. The claimed value of the critical exponent is the rational number (*k* 2)*=*(*k* 3), and so, we assert the following two statements using first-order predicates.

1.There exist integers *i;p* 1 such that for all *j* with (*k* 3)*j < p*, we have x[*i* + *j*] = x[*i* + *j* + *p*]. In other words, there exists a subword that has exponent (*k* 2)*=*(*k* 3). In Walnut, for x₆ we write:
eval CritExp "?lsd_ns6 Ei,p (i >= 1) & (p >= 1) & (Aj (3*j < p) => X6[i + j] = X6[i + j + p])";

2.There do not exist integers *i;p* 1 such that for all *j* with (*k* 3)*j p*, we have x[*i* + *j*] = x[*i* + *j* + *p*]. In other words, there does not exist a subword that has exponent greater than (*k* 2)*=*(*k* 3). For x₆ we write the predicate:
eval CritExp "?lsd_ns6 ~Ei,p (i >= 1) & (p >= 1) & (Aj (3*j <= p) => X6[i + j] = X6[i + j + p])";

Both these predicates produce the true automaton for all 5 *k* 8, proving the result. For reference, in Table4.2we provide the number of states in the DFAO, the approximate amount of memory consumed, and the time taken by the computation for each x*k*. We also provide below some specific factors of the words x*k*for 6 *k* 8 that realize the critical exponent (*k* 2)*=*(*k* 3) as their exponent.

The factor of x₆ = 1203410530214, x₆[7*::* 10] = 0530, has exponent 4/3.

The factor of x₇ = 2031405216041, x₇[2*::* 6] = 03140, has exponent 5/4.

The factor of x₈ = 2340526713254, x₈[1*::* 6] = 234052, has exponent 6/5.

|k|States|Memory|Time|
|---|---|---|---|
|5|24|2 GB|30 seconds|
|6|210|40 GB|5 minutes|
|7|591|150 GB|45 minutes|
|8|781|360 GB|2 hours|
|9|780|—|—|
|10|1458|—|—|

Table 4.2: Computational statistics for predicates involving x*k*.

We leave it as an open problem to compute the proofs for x₉ and x₁₀. Ideally, we require a result that will prove or disprove the conjecture in its entirety. This conjecture is analogous to Dejean’s conjecture about the repetition threshold of infinite words over a *k*-letter alphabet [22], which was resolved in 2011 by Currie and Rampersad [20], and independently by Rao [47].

## 4.2 Critical Exponent of Rich Words

Palindromes are among the most widely studied repetitions in words. The class of rich words — those words that contain, as factors, the maximum possible number of distinct palindromes, was introduced in [10,21,29]. Since then, rich words have received much attention in the combinatorics on words literature; see, for example, [13,30,56]. Yet, there are still numerous interesting open problems concerning repetitions in rich words.

Example 4.2. The word 00010110 is rich because it contains 8 distinct nonempty palin- dromes: 0*;*00*;*000*;* 1*;*010*;*101*;*11, and 0110. The word 00101100 is not rich because it contains only 7 distinct palindromes.

In this section, we study lower bounds on the repetition threshold of infinite rich words over 2 and 3-letter alphabets and construct a candidate infinite rich word over the binary *p* alphabet with a small critical exponent of 2 + 2*=*2. This construction utilizes the frame- work developed in Chapter2. Thus, our work is the first progress on an open problem of Vesti from 2017. Recently, Rampersad et al. [45] have proved that our candidate word indeed achieves the repetition threshold, and hence, the problem is completely resolved for the binary case. Before presenting our results, we provide a brief overview of previous research in this direction.

Definition 4.7. For a given alphabet, a mapping *’* on is an *involutive antimorphism* if *’*(*uv*) = *’*(*v*)*’*(*u*), and *’* 2

(*u*) = *u* for all *u;v 2*.
Let the word *w* be the fixed point of a given involutive antimorphism. We say *w* is a*-palindrome* if *w* = (*w*). The set of-palindromic factors of a word *w* is denoted by Pal (*w*). In 2013, Pelantov´a and Starosta introduced the idea of-palindromic defect.

Definition 4.8. The*-palindromic defect* of a finite word *w* is defined as

*D* (*w*) = *jwj* + 1 (*w*) *j*Pal (*w*)*j;*

where (*w*) = *j fa;*(*a*)*g* : *a 2*, a occurs in *w* and *a 6*= (*a*) *j*. For an infinite word *w*, the-palindromic defect is the supremum of the set of *D* (*u*), where *u* is a factor of *w*.

Pelantov´a and Starosta also proved that all recurrent words with a finite-palindromic defect contain infinitely many overlapping factors [41]. This result leads to the following theorem.

Theorem 4.3. *All infinite rich words contain a square.*

Theorem4.3provides a trivial lower bound on the repetition threshold for infinite rich words over a *k*-letter alphabet; namely *RT*(*k*) 2. In [57], Vesti gave both upper and lower bounds on the length of the longest square-free rich words, and proposed the open problem of determining the repetition threshold for infinite rich words.

### 4.2.1 Building the Candidate Rich Word r

We construct an infinite binary rich word and determine the value of its critical exponent. The word r is defined as the image of a fixed point, r = (*’* *!*

(0)) = 001001100100110,
where the morphisms *’* and are given by

*’*: 0*!* 01 : 0*!* 0 1*!* 02 1*!* 01 2*!* 022, 2*!* 011.

Observing the lengths *Li*= *j* (*’* *i*

(0))*j* for *i* 0, we note that *L₀* = 1, *L₁* = 3, and
*Li*= 2*Li* 1+ *Li* 2for *i* 2. This suggests that the word r might be *Pell-automatic*, that is, there exists a DFAO that takes as input an integer *N* represented in the Pell numeration system, and outputs the symbol in r at index *N*).

Figure 4.1: DFAO for the infinite rich word r.

We guess the DFAO for the word r using a combination of membership and equivalence queries as described in the *L* algorithm given by Angluin [2]. Figure4.1represents the constructed automaton. Before proceeding, we prove that this DFAO produces the same word as (*’* *!*

(0)).
Let *f* and *g* be the morphisms associated with the automaton in Figure4.1. Then *g*(*f* *!*

(0)) denotes the infinite word produced. The morphisms *f* and *g* are given by
*f* : 0*!* 012 *g*: 0*!* 0 1*!* 304 1*!* 0 2*!* 0 2*!* 3*!* 354 3*!* 1 4*!* 3 4*!* 5*!* 032*;* 5*!* 1.

Lemma 4.4. *For all n* 2*, we have g*(*f* *n*

(0)) = *g*(*f*
*n* 1

(0))*g*(*f* *n* 2
(3))*g*(*f* *n* 1
(0))*.*
*Proof.* We prove this by induction on *n*. For *n* = 2, we have that

#### g(f²(0)) = g(f¹(0))g(3)g(f¹(0)) = 00100:

So the base case holds. Next, we construct the induction hypothesis,

*H₁* : *g*(*f* *k*

(0)) = *g*(*f*
*k* 1

(0))*g*(*f* *k* 2
(3))*g*(*f* *k* 1
(0))*; 8k n:*

*n*+1 For the inductive step, consider *g*(*f* (0)). Using the definition of the morphisms *f* and *g*, we have that,

*n*+1 *n n n* *g*(*f* (0)) = *g*(*f* (0))*g*(*f* (1))*g*(*f* (2)) *n n* 1 *n* 1 *n* 1 *n* = *g*(*f* (0))*g*(*f* (3))*g*(*f* (0))*g*(*f* (4))*g*(*f* (2)) *n n* 1 *n* 1 *n* 2 *n* 1 = *g*(*f* (0))*g*(*f* (3))*g*(*f* (0))*g*(*f* (3))*g*(*f* (0))*:* (4.3)

Using the induction hypothesis *H₁* in Equation (4.3), we get

*n*+1 *n n* 1 *n* *g*(*f* (0)) = *g*(*f* (0))*g*(*f* (3))*g*(*f* (0))*:*

*n n* 1 *n* 2 *n* 1 Lemma 4.5. *For all n* 2*, we have g*(*f* (3)) = *g*(*f* (3))*g*(*f* (0))*g*(*f* (3))*.*

*Proof.* The proof is similar to that of Lemma4.4, by induction on *n*. For *n* = 2, we have

#### g(f²(3)) = g(f¹(3))g(0)g(f¹(3)) = 11011:

So the base case holds. We have the induction hypothesis,

*k k* 1 *k* 2 *k* 1 *H₂* : *g*(*f* (3)) = *g*(*f* (3))*g*(*f* (0))*g*(*f* (3))*; 8k n:*

*n*+1 For the inductive step, consider *g*(*f* (3)). Using the definition of the morphisms *f* and *g*, we have that

*n*+1 *n n n* *g*(*f* (3)) = *g*(*f* (3))*g*(*f* (5))*g*(*f* (4)) *n n* 1 *n* 1 *n* 1 *n* = *g*(*f* (3))*g*(*f* (0))*g*(*f* (3))*g*(*f* (2))*g*(*f* (4)) *n n* 1 *n* 1 *n* 2 *n* 1 = *g*(*f* (3))*g*(*f* (0))*g*(*f* (3))*g*(*f* (0))*g*(*f* (3))*:* (4.4)

Using the induction hypothesis *H₂* in Equation (4.4), we get

*n*+1 *n n* 1 *n* *g*(*f* (3)) = *g*(*f* (3))*g*(*f* (0))*g*(*f* (3))*:*

The following theorem proves the desired equivalence.

*!!* Theorem 4.6. *The infinite words* (*’* (0)) *and g*(*f* (0)) *are equal.*

*Proof.* We prove this by a simultaneous induction on *n* with 3 hypotheses.

(*’* *k*

(0)) = *g*(*f*
*k*

(0))*g*(*f* *k* 1
(3)) (4.5)
(*’* *k*

(1)) = *g*(*f*
*k*

(0))*g*(*f* *k*
(3)) (4.6)
(*’* *k*

(2)) = *g*(*f*
*k*

(0))*g*(*f* *k*+1
(3)) (4.7)
The base case *k* = 1 can be checked by hand. Assume that the hypotheses hold for *k n*. Next, we consider the following inductive steps using the definitions of *’* and.

(*’* *n*+1

(0)) = (*’*
*n*

(0)) (*’* *n*
(1))
= *g*(*f* *n*

(0))*g*(*f* *n* 1
(3))*g*(*f* *n*
(0))*g*(*f* *n*
(3)) using Equations (4.5) and (4.6)
= *g*(*f* *n*+1

(0))*g*(*f* *n*
(3))*:* using Lemma4.4*:*
(*’* *n*+1

(1)) = (*’*
*n*

(0)) (*’* *n*
(2))
= *g*(*f* *n*

(0))*g*(*f* *n* 1
(3))*g*(*f* *n*
(0))*g*(*f* *n*+1
(3)) using Equations (4.5) and (4.7)
= *g*(*f* *n*+1

(0))*g*(*f* *n*+1
(3)) using Lemma4.4*:*
(*’* *n*+1

(2)) = (*’*
*n*

(0)) (*’* *n*
(2)) (*’* *n*
(2))
= *g*(*f* *n*

(0))*g*(*f* *n* 1
(3))*g*(*f* *n*
(0))*g*(*f* *n*+1
(3))*g*(*f* *n*
(0))*g*(*f* *n*+1
(3))
= *g*(*f* *n*+1

(0))*g*(*f* *n*+2
(3)) using Lemmas4.4and4.5*:*
This proves that the hypotheses are true. From Equation (4.5), we have

(*’* *k*

(0)) = *g*(*f*
*k*

(0))*g*(*f* *k* 1
(3))*:*
Letting *k !1*, we get (*’* *!*

(0)) = *g*(*f*
*!*

(0))*:*
### 4.2.2 Proof of Palindromic Richness

We claim that the infinite word r = *g*(*f* *!*

(0)) = 001001100100110 is rich¹. The proof
is carried out using Walnut by constructing a set of predicates based on a characterization 1 We learned from Edita Pelantov´a that the word r is a complementary symmetric Rote word [48], and hence by [8,42] it follows that r is rich. Yet, our approach is important because it lets us compute the critical exponent of the word.

of rich words given by Glen et al. in [29], that is also used by Schaeffer and Shallit in [52]. We say that a word *w* has a *unioccurrent* suffix *s* if *s* is not a factor of any proper prefix of *w*. The following theorem provides the characterization.

Theorem 4.7. *(Glen et al. [29]) A word w is rich if and only if every prefix of w has a* *unioccurrent palindromic suffix.*

All of the computations we describe were carried out in a few seconds on a Linux machine with an AMD Fx-8370e processor. In the following predicates, R denotes the automaton in Figure4.1. First, we introduce the fundamental predicates that form the building blocks for verification of the richness property.

1.The predicate FactorEq takes 3 parameters *i;j;n* and evaluates to true if the length-*n* factors of r starting at indices *i* and *j* are equal. def FactorEq "?msd_pell Ak (k < n) => (R[i + k] = R[j + k])";
2.The predicate Occurs takes 4 parameters *i;j;m;n* and evaluates to true if the length- *m* factor of r starting at index *i* occurs in the length-*n* factor starting at index *j*, i.e., R[*i::i* + *m* 1] is a factor of R[*j::j* + *n* 1]. def Occurs "?msd_pell (m <= n) &
(Ek (k + m <= n) & $FactorEq(i, j + k, m))";

3.The predicate Palindrome takes 2 parameters *i;n* and evaluates to true if the length- *n* factor of r starting at index *i* is a palindrome. def Palindrome "?msd_pell Aj,k ((k < n) & (j + k + 1 = n)) =>
(R[i + k] = R[i + j])";

By Theorem4.7, for any finite word to be rich, it is sufficient to check if all its prefixes have a unioccurrent palindromic suffix. We use this property to construct the predicate RichFactor which takes two parameters *i;n*, and evaluates to true if the length-*n* factor of r starting at index *i* is rich. Figure4.2shows the significance of the variables in this predicate.

def RichFactor "?msd_pell Am ((m >= 1) & (m <= n)) => (Ej (i <= j) & (j < i + m) & $Palindrome(j, i + m-j) & ~$Occurs(j, i, i + m-j, m-1))";

Figure 4.2: Significance of *i;j;m;n* in the predicate RichFactor.

Now, we simply check that all prefixes of r are rich to show that the infinite word r is rich. The following predicate, R_Is_Rich evaluates to true, which completes the proof.

eval R_Is_Rich "?msd_pell An $RichFactor(0, n)";

### 4.2.3 Determining the Critical Exponent

First, we observe that the critical exponent of r is *<* 3. This can be checked in Walnut with the following command.

eval CheckCritExp "?msd_pell ~(E i, p (p >= 1) & Aj (j < 2*p) => R[i + j] = R[i + j + p])";

Next, we compute the periods *p* such that a repetition with exponent 5*=*2 and period *p* occurs in r. The language accepted by the produced automaton is 0 1100, which is the Pell-base representation of numbers of the form *Pt*+ *Pt* 1, for *t* 3.

eval HighPowPeriods "?msd_pell (p >= 1) & (Ei Aj (2*j <= 3*p) => R[i + j] = R[i + j + p])";

Next, we compute pairs of integers (*n;p*) such that r has a factor of length *n* + *p* with period *p*, and this factor cannot be extended to a longer factor beginning at the same position, of length *n* + *p* + 1 with the same period *p*.

def MaximalReps "?msd_pell Ei (Aj (j < n) => R[i + j] = R[i + j + p]) & (R[i + n]!= R[i + n + p])";

Finally, we compute the pairs (*n;p*) where *p* matches the regular expression 0 1100 in the Pell-base representation, and *n* + *p* is the maximum possible length of any factor with period *p*.

eval HighestPowersR "?msd_pell $HighPowPeriods(p) & $MaximalReps(n, p) & (Am $MaximalReps(m, p) => m <= n)";

Figure 4.3: Pairs (*n;p*) satisfying the predicate HighestPowersR.

Figure4.3shows the automaton produced by the predicate HighestPowersR. It accepts pairs (*n;p*) of the following forms:

0 2 0 1 *;* (4.8) 0 1 1 0 0 2 0 2 0 2 0 *;* or (4.9) 0 1 1 0 0 0 0 0 2 0 2 0 2 0 1 *:* (4.10) 0 1 1 0 0 0 0 0

Here, the length of the words is *n* + *p* and the period is *p*. Equation (4.8) corresponds to *n* = (201)*P*= 11 and *p* = (110)*P*= 7. Thus we have

<u>n + p 18</u> *e* = = 2*:* 57*:* *p* 7

Equation (4.9) corresponds to X *n* = 2*P₂i*= *P₂k*+11*; p* = *P₂k*+ *P₂k* 1*:* 1 *i k*

Equation (4.10) corresponds to X *n* = 1 + 2*P₂i*+1= *P₂k*+21*; p* = *P₂k*+1+ *P₂k:* 1 *i k*

Putting *m* = 2*k* 1 for Equation (4.9), and *m* = 2*k* for Equation (4.10), we notice that the expressions for *n* and *p* coincide.

<u>Pm+2+ Pm+1+ Pm1</u> *e* = *Pm*+1+ *Pm* <u>Pm+11</u> = 2 + *:* *Pm*+1+ *Pm* *p* Since Pell numbers are the convergents of *p* 2 1, and the ratio *Pm*+1*=Pm*converges to 2 + 1, we have that

<u>Pm+11</u> *e* = 2 + *P*<u>m</u>+1+ *Pm* *p* <u>2 + 1 + 1=Pm</u> 2 <u>1=Pm</u> *<* 2 + *p :* (4.11) 2 + 2 1*=Pm* 2

*p* For *m* 4, as *m !1*, the value in Equation ( *p*

4.11) is increasing, and tends to 2+ 2*=*2.
Thus, the critical exponent of the word r is 2 + 2*=*2. All Walnut commands for verifying richness and computing the critical exponent are available onGitHub. In [5], we conjectured using computational evidence that the word r achieves the repe- tition threshold for rich words over the binary alphabet. Very recently, Rampersad et al. *p* [45] proved our conjecture by giving a lower bound of 2 + 2*=*2 on the repetition threshold. We leave it as an open problem to determine the exact value of the threshold for larger alphabets and construct candidate words that achieve the same.

## 4.3 Infinite Binary Words Avoiding Antisquares

In this section, we explore another application of our work to pattern avoidance. We con- struct an infinite binary word with critical exponent = 2 +, which avoids all antisquares

other than 01 and 10. Here is the golden ratio. We also claim that this is the mini- mum possible critical exponent that can be achieved by any infinite binary word with this property. An *antisquare* is defined as a finite word *w* = *xx⁰* where *x⁰* is the binary complement of

*x*. For example, 00101101 is an antisquare since 1101 is the binary complement of 0010. Naturally, studying antisquare avoidance is meaningful only for the binary alphabet.
### 4.3.1 Construction of the Candidate Word

#### Consider the morphisms below:

*’*: 0*7!* 001 : 0*7!* 0001 1*7!* 01 1*7!* 01.

We claim that the infinite word w = (*’* *!*

(0)) does not have antisquares other than 01
and 10, and has the critical exponent 2+. To prove this, we follow an approach similar to that in Section4.2. First, we build the DFAO producing this word (see Figure4.4). Then, we show that the word avoids all antisquares other than 01 and 10 and also compute its critical exponent. Let *f* and *g* be the morphisms associated with this automaton. Then *g*(*f* *!*

(0)) denotes the infinite word produced. These morphisms are defined as follows:
*f* : 0*7!* 01 *g*: 0*7!* 0 1*7!* 2 1*7!* 0 2*7!* 34 2*7!* 0 3*7!* 56 3*7!* 1 4*7!* 3 4*7!* 0 5*7!* 27 5*7!* 0 6*7!* 8 6*7!* 0 7*7!* 5 7*7!* 1 8*7!* 9*a* 8*7!* 0 9*7!* 81 9*7!* 0 *a 7!* 2*; a 7!* 1.

Before we proceed, we show that the set of morphisms (*’;*) produce the same word as that produced by (*f;g*). First, we need a lemma.

Lemma 4.8. *For all n* 0*, we have g*(*f²* *n*

(8)) = *g*(*f²*
*n*

(0))*.*

Figure 4.4: DFAO computing the infinite word w avoiding antisquares.

*Proof.* We prove this by induction on *n*. For the base case, we have *g*(8) = *g*(0) = 0. Assume that the hypothesis is true for all *k n*. Consider the inductive step:

*g*(*f²* *n*+2

(8)) = *g*(*f²*
*n*+1

(9))*g*(*f²* *n*+1
(*a*))
= *g*(*f²* *n*+1

(9))*g*(*f²* *n*
(2))
= *g*(*f²* *n*

(8))*g*(*f²* *n*
(1))*g*(*f²* *n*
(2))
= *g*(*f²* *n*

(0))*g*(*f²* *n*
(1))*g*(*f²* *n*
(2)) (using induction hypothesis)
= *g*(*f²* *n*+1

(0))*g*(*f²* *n*+1
(1))
= *g*(*f²* *n*+2

(0))*:*
Lemma 4.9. *Given the definitions of f and g above, we have*

*g*(*f* *n*

(1))*g*(*f* *n*
(2)) = *g*(*f*
*n*

(5))*g*(*f* *n*
(6))*;* (4.12)
*g*(*f* *n*

(6))*g*(*f* *n*
(3)) = *g*(*f*
*n*

(9))*g*(*f* *n*
(*a*))*:* (4.13)
*Proof.* We prove this by a simultaneous induction on *n*. For *n* = 0 and *n* = 1, we have the

#### following base cases.

*g*(1)*g*(2) = *g*(5)*g*(6) = 00*;* *g*(*f*(1))*g*(*f*(2)) = *g*(*f*(5))*g*(*f*(6)) = 010*;* *g*(6)*g*(3) = *g*(9)*g*(*a*) = 01*;* *g*(*f*(6))*g*(*f*(3)) = *g*(*f*(9))*g*(*f* (*a*)) = 000*:*

Assume that the hypothesis is true for all *k n*. Consider the inductive steps:

*g*(*f* *n*+1

(1))*g*(*f* *n*+1
(2)) = *g*(*f*
*n* (234)) = *g*(*f* *n*

(2))*g*(*f* *n* 1
(563)) = *g*(*f* *n*

(2))*g*(*f* *n*
(7))*g*(*f* *n* 1
(63)) = *g*(*f* *n*

(2))*g*(*f* *n*
(7))*g*(*f* *n* 1
(9*a*)) using induction hypothesis = *g*(*f* *n*

(2))*g*(*f* *n*
(7))*g*(*f* *n*
(8))
= *g*(*f* *n* (27))*g*(*f* *n*

(8))
= *g*(*f* *n*+1

(5))*g*(*f* *n*+1
(6))*:*
*g*(*f* *n*+1

(6))*g*(*f* *n*+1
(3)) = *g*(*f*
*n* (856)) = *g*(*f* *n*

(8))*g*(*f* *n*
(5))*g*(*f* *n*
(6))
= *g*(*f* *n*

(8))*g*(*f* *n*
(1))*g*(*f* *n*
(2)) using induction hypothesis
= *g*(*f* *n*+1

(9))*g*(*f* *n*
(2))
= *g*(*f* *n*+1

(9))*g*(*f* *n*+1
(*a*))*:*
Theorem 4.10. *The word* w = (*’* *!*

(0)) = *g*(*f*
*!*

(0))*.*
*Proof.* For *n >* 0, we claim that

(*’* *n*

(0)) = *g*(*f²*
*n*+1

(0))*g*(*f²* *n*+1
(5))*;* (4.14)
(*’* *n*

(1)) = *g*(*f²*
*n* 2

(0))*g*(*f²* *n*+1
(5))*:*
The proof is again by a simultaneous induction on *n*. The base case for *n* = 1 can be checked by hand. Assume that the hypothesis is true for all *k n*. For the inductive step,

we have the first statement of the claim,

*n*+1 *n* (*’* (0)) = (*’* (001)) *n*+1 2 *n* 2 *n*+1 = *g*(*f²* (05)) *g*(*f²* (0))*g*(*f²* (5)) *n* 2 *n* 2 *n* = *g*(*f²* (0127)) *g*(*f²* (0))*g*(*f²* (27)) *n* 1 2 *n* 2 *n* 1 = *g*(*f²* (012345)) *g*(*f²* (0))*g*(*f²* (345)) *n* 2 *n* 2 *n* 2 *n* 2 = *g*(*f²* (0123456327))*g*(*f²* (0123456327))*g*(*f²* (0))*g*(*f²* (56327)) *n* 2 *n* 2 *n* 2 *n* 2 = *g*(*f²* (0123456327))*g*(*f²* (8563459*a*27))*g*(*f²* (8))*g*(*f²* (56327))*:*

#### Using Lemmas4.8and4.9, we get

*n*+1 *n* 2 *n* 2 (*’* (0)) = *g*(*f²* (0123456327856))*g*(*f²* (3459*a*27856327)) *n* 1 *n* 1 = *g*(*f²* (01234563))*g*(*f²* (27856345)) *n n* = *g*(*f²* (01234))*g*(*f²* (56327)) *n*+1 *n*+1 = *g*(*f²* (012))*g*(*f²* (345)) *n*+2 *n*+2 = *g*(*f²* (01))*g*(*f²* (27)) *n*+3 *n*+3 = *g*(*f²* (0))*g*(*f²* (5))*:*

For the inductive step on the second statement of the claim, we have

*n*+1 *n* (*’* (1)) = (*’* (01)) *n*+1 *n*+1 *n* 2 *n*+1 = *g*(*f²* (0))*g*(*f²* (5))*g*(*f²* (0))*g*(*f²* (5)) *n n n*+1 *n* 2 *n*+1 = *g*(*f²* (0))*g*(*f²* (1))*g*(*f²* (5))*g*(*f²* (0))*g*(*f²* (5)) *n n* 2 *n* 2 *n* 2 *n* 2 = *g*(*f²* (0))*g*(*f²* (34))*g*(*f²* (56327))*g*(*f²* (0))*g*(*f²* (56327)) *n n* 2 = *g*(*f²* (0))*g*(*f²* (3456327056327))*:*

#### Using Lemmas4.8and4.9, we get

*n*+1 *n n* 2 (*’* (1)) = *g*(*f²* (0))*g*(*f²* (3459*a*27856327)) *n n* 1 = *g*(*f²* (0))*g*(*f²* (27856345)) *n n* = *g*(*f²* (0))*g*(*f²* (56327)) *n n*+1 = *g*(*f²* (0))*g*(*f²* (345)) *n n*+2 = *g*(*f²* (0))*g*(*f²* (27)) *n n*+3 = *g*(*f²* (0))*g*(*f²* (5))*:*

*!!* Now we let *n !1* in Equation (4.14) to get (*’* (0)) = *g*(*f* (0)).

### 4.3.2 Absence of Antisquares and the Critical Exponent

We now prove that the word w does not contain antisquares other than 01 and 10, and has the critical exponent 2 +. In the commands below, FASQ denotes the automaton in Figure4.4.

eval AntisqLengths "?msd_fib Ei (p >= 1) & (Aj (j < p) => ~(FASQ[i + j] = FASQ[i + j + p]))";

The predicate AntisqLengths produces an automaton accepting only 1 as the input. This shows that only antisquares of length 2 are present in the word, and they are 01 and 10. We now compute the periods that are associated with factors that have exponent *>*= 3.

eval HighPowPeriods "?msd_fib Ei (p >= 1) & (Aj (j <= 2*p) => FASQ[i + j] = FASQ[i + j + p])";

Figure 4.5: Periods associated with cubes and higher powers in w.

The predicate above produces the automaton in Figure4.5, which shows that these periods are of the form 0*10010* in Fibonacci representation. Next, we compute the pairs (*n;p*) such that w contains a factor of length *n* + *p* with period *p* of the form 0*10010* and *n* + *p* is the longest length of any factor with this period.

reg Pows msd_fib "0*10010*"; def MaximalReps "?msd_fib Ei (Aj (j < n) => FASQ[i + j] = FASQ[i + j + p]) & (FASQ[i + n]!= FASQ[i + n + p])"; eval HighestPowersW "?msd_fib (p >= 1) & $Pows(p) & $MaximalReps(n, p) & (Am $MaximalReps(m, p) => m <= n)";

Figure 4.6: Pairs (*n;p*) accepted by the predicate HighestPowersW.

The automaton produced by the predicate HighestPowersW is given in Figure4.6. The larger pairs (*n;p*) accepted by this automaton have the form

0 1 0 0 0 1 0 1 0 0 1 0 *; :* 0 0 0 1 0 0 1 0 0 0 0 0

From this format, we can deduce the following values for *n* and *p*. Consider the Fibonacci numbers denoted by *Fk*, where *F₀* = 0*;F₁* = 1, and *Fk*= *Fk* 1+ *Fk* 2for *k* 2. We have two cases for *n*,

*n* = *Fk*+2+ *Fk* 2+ *Fk* 4+ *:::* + *F₇* + *F₅*, or *n* = *Fk*+2+ *Fk* 2+ *Fk* 4+ *:::* + *F₈* + *F₆* + *F₃:*

Both these expressions sum up to 2*Fk*+13. We have *p* = 2*Fk* 1. Thus, the exponent is

<u>n + p 2Fk+1+ 2Fk 13</u> = (4.15) *p* 2*Fk* 1 <u>2Fk+ 4Fk 13</u> = (4.16) 2*Fk* 1 <u>2Fk3</u> = 2 + *:* (4.17) 2*Fk* 1

Dividing the numerator and denominator in Equation (4.17) by 2*Fk* 1and taking the limit *k !1*, we see that the critical exponent is 2 +, since the ratio of consecutive Fibonacci numbers converges to.

## 4.4 Properties of Lucas Words

In [3], the authors introduced what they called periodic words (or LLP-words) connected with the Lucas numbers and investigated their properties. In this section, we show how our decision procedure lets us study the same properties purely by machine computation. Analogous to the definition of Fibonacci numbers, the Lucas numbers are given by *L₀* = 2, *L₁* = 1, and *Ln*= *Ln* 1+ *Ln* 2for *n* 2. Similarly, analogous to the infinite Fibonacci word, the infinite Lucas word u is given by the limit of *un*at *n ! 1*, where *u₀* = 10, *u₁* = 1, and *un*= *un* 1*un* 2for *n* 2. The combinatorial properties of the Fibonacci and Lucas infinite words are of great interest in mathematics and physics, including topics like number theory, fractal geometry, cryptography, and quasicrystals. For details, we refer to Lothaire and Pirillo [34,43].

Theorem 4.11. *([3, Theorem 3]) The infinite Lucas word* u *and the finite Lucas words* *unsatisfy the following properties.*

*1.The words* 1111 *and* 00 *are not subwords of* u*.*
*2.For all n >* 1*, if ab are the last two symbols of un, then ab* = 10 *if n is even, and* *ab* = 01 *if n is odd.*
*3.For all n, junj* = *Ln.* The authors also state the hypothesis that the infinite Lucas word is aperiodic. We
prove statements 1 and 2 in Theorem4.11along with this hypothesis purely mechanically

using our decision procedure. To enable working in Walnut, we begin by constructing an automaton that produces the Lucas word. Since the recurrence relation associated with Lucas numbers is the same as Fibonacci numbers, the infinite Lucas word is Fibonacci- automatic, that is, the corresponding DFAO reads in as input an integer *N* in the Fibonacci numeration system and outputs the symbol u[*N*]. Figure4.7shows the DFAO producing u = *h*(*g* *!*

(0)), where morphisms *g* and *h* are defined as follows:
*g*: 0*7!* 01 *h*: 0*7!* 1 1*7!* 2 1*7!* 1

|1 7! 2|1 7! 1|
|---|---|
|2 7! 43|2 7! 0|
|3 7! 0|3 7! 1|
|4 7! 65|4 7! 1|
|5 7! 4|5 7! 0|
|6 7! 87|6 7! 1|
|7 7! 8|7 7! 0|
|8 7! 29|8 7! 1|
|9 7! 6,|9 7! 1.|

Figure 4.7: DFAO computing the infinite Lucas word.

In the following Walnut commands, LUCAS denotes the automaton in Figure4.7. The hypothesis about the infinite Lucas word being aperiodic can be proved with a simple

predicate that negates the existence of any pair of integers *n* 0*;p* 1 such that u[*i*] = u[*i*+*p*] for all *i n*. In other words, the predicate asserts that u is not ultimately periodic, and hence, aperiodic. It produces the true automaton, showing that u is indeed aperiodic.

eval LucasAperiodic "?msd_fib ~En,p (p>=1) & (Ai (i>=n) => (LUCAS[i] = LUCAS[i+p]))";

Next, we show that 1111 and 00 are not subwords of u. Both the following commands produce a true automaton, proving the statement.

eval AbsetZero2 "?msd_fib ~Ei LUCAS[i]=@0 & LUCAS[i+1]=@0"; eval AbsentOne4 "?msd_fib ~Ei LUCAS[i]=@1 & LUCAS[i+1]=@1 & LUCAS[i+2]=@1 & LUCAS[i+3]=@1";

To prove statement 2 of Theorem4.11, we use the fact that *junj* = *Ln*. Notice that Lucas numbers *Ln*are related to Fibonacci numbers *Fn*, and the following relation between them is known. *Ln*= *Fn* 1+ *Fn*+1

The Fibonacci numeration system uses *F₂* as the least significant value, so we prove the statement for *L₂* separately, and for *Ln;n* 3 together. For even *n* 3, *Ln*is of the form 1010(00) in the Fibonacci numeration system, while for odd *n* 3, it is of the form 101(00). First, we define these two regular expressions to denote *Ln*for even and odd *n*.

reg LnEven msd_fib "0*1010(00)*"; reg LnOdd msd_fib "0*101(00)*";

Next, we use the command below to assert the required statement, which produces the true automaton, and hence, proves the result.

An

|eval Alternate01|"?msd_fib||
|---|---|---|
|($LnEven(n)|=> (LUCAS[n-2]=@1|& LUCAS[n-1]=@0))|
|($LnOdd(n)|=> (LUCAS[n-2]=@0|& LUCAS[n-1]=@1))";|

&

# Chapter 5

# Open Problems

## 5.1 Stronger Decidability Results

We can decide any first-order predicate concerning addition, comparison, and indexing into an Ostrowski-automatic word using our procedure. However, these decision procedures work for a predicate only if all sequences in the predicate are automatic in the same numeration system. We also propose that stronger decidability results are obtainable. In [51], the authors showed that for standard base-*k* automatic sequences, the critical exponent is always either a rational number or infinite, and its value is computable. A similar result for Ostrowski-automatic sequences should be obtainable, as suggested by several examples in Chapter4.

### 5.1.1 The Language of Quotients

Consider an Ostrowski numeration system based on the irrational number. Given a finite word *w 2* ( 2 ), the *projectionsi*(*w*) for *i* = 1*;*2 are defined onto the *i* th coordinate. For example, consider the pair of integers (6*;*3), which has the following 2-dimensional representation in the Fibonacci base:

#### x = [1;0][0;1][0;0][1;0]:

Here,1(*x*) = 1001 and2(*x*) = 0101. Note that [1(*x*)] = 6 and [2(*x*)] = 3. For a finite word *w* with [2(*w*)] *6*= 0, we define the *quotient* as

<u>[1(w)]</u> quo (*w*) = *:* [2(*w*)]

In [51, Section 4], the authors showed that for a standard base-*k* number system, there exists an algorithm that, given a DFA accepting *L* ( 2 *k* ), will compute = sup quo*k*(*L*). They also introduce the idea of a *special point*. We present an equivalent definition with respect to the Fibonacci number system. Let *L* (*f*0*;* 1*g²*) be a language. We define the set

*S* = *f*(*x;y*) : *x* = [1(*w*)]*F;y* = [2(*w*)]*F*for all *w 2 Lg:*

Then the language of quotients over *L* is defined as follows: n o <u>x</u> quo*F*(*L*) = : (*x;y*) *2 S :* *y*

### 5.1.2 Computing the Largest Special Point

First, we define a special point in the Fibonacci number system for a language, analogous to the definition given by Schaeffer and Shallit in [51] for base-*k* number systems.

Definition 5.1. Let *L* ( 2 2 ) be a language. We say a real number is a special point of quo*F*(*L*) if there exists an infinite sequence (*xj*)*j* 1of distinct words of *L* such that lim*j!1*quo*F*(*xj*) =.

Note that every infinite language *L* has a special point, and indeed, the largest special point. Schaeffer and Shallit showed that when the integer values are expressed in a standard base-*k* number system, then the largest special point is computable. In fact, they proved something more general, that the largest special point is computable if the integer values are expressed as a sum of the powers of a constant. We extend this idea to the Fibonacci number system. The irrational number associated with this system is 1, and the corresponding alphabet is *f*0*;* 1*g*. Consider a finite word *z 2 f*0*;* 1*g* in the Fibonacci representation. We can express [*z*]*F*as the sum of a finite set of Fibonacci numbers. Let P [*z*]*F*= 2 *i k* *aiFi*, where *ai2f*0*;* 1*g* and the *Fi*are the Fibonacci numbers. We define a function *f* : N*!* R such that

<u>1</u> X *i* *f*([*z*]*F*) = <s>p</s> *ai:* 5 2 *i k*

Note that *f*([*z*]*F*) is a real-valued approximation for the integer [*z*]*F*since we have that

<u>1</u> X *i i* [*z*]*F*= <s>p</s> *ai*( (1))*:* 5 2 *i k*

We now define another set and the corresponding set of quotients as follows:

*S⁰* = *f*(*u;v*) : *u* = *f* (*x*)*;v* = *f* (*y*) for all (*x;y*) *2 Sg;* (5.1) n o <u>x</u> *0* quo (*L*) = : (*x;y*) *2 S :* (5.2) *y*

Lemma 5.1. *Let w 2f*0*;* 1*g be a word. Then*

<u>1</u> *j*[*w*]*Ff*([*w*]*F*)*j* <s>p</s> *:* 5 P *Proof.* Let [*w*]*F*= *aiFi*, where *ai2f*0*;* 1*g*. We have that 2 *i k* X <u>1</u> *i i* [*w*]*F*= <s>p</s> *ai*( (1)) 5 2 *i k* X X <u>1 1</u> *i i* = <s>p</s> *ai*<s>p</s> *ai*(1) 5 5 2 *i k* 2 *i k* X <u>1</u> *i* = *f*([*w*]*F*) <s>p</s> *ai*(1) *:* 5 2 *i k*

Therefore, we have that

X <u>1</u> *i* *j*[*w*]*Ff*([*w*]*F*)*j* = <s>p</s> *ai*(1) 5 2 *i k* X 1 *i* *p aij*1 *j* 5 2 *i k* X 1 *i* *p j*1 *j* 5 2 *i1* 2 1 <u>(1)</u> *p* 5 1 *j*1 *j* 1 *p :* 5

For any *w 2f*0*;* 1*g*, we observe that the ratio of *f*([*w*]*F*) and [*w*]*F*is bounded as follows:

*f*([*w*]*F*) [*w*]*Fj*[*w*]*Ff*([*w*]*F*)*j j*[*w*]*Ff*([*w*]*F*)*j* = = 1 *:* (5.3) [*w*]*F*[*w*]*F*[*w*]*F*

#### Using Lemma5.1on Equation (5.3), we obtain

<u>f([w]F)</u> lim = 1*:* (5.4) [*w*]*F!1* [*w*]*F*

As a result, we have the following theorem.

Theorem 5.2. *Let L* ( 2 2 ) *be a language. A real number is a special point of* quo*F*(*L*) *if and only if it is also a special point of* quo (*L*)*.*

*Proof.* Consider the special point of quo*F*(*L*). By definition, there exists an infinite sequence of distinct pairs of words (*xj;yj*)*j* 1in *L*, such that lim*j!1*([*xj*]*F=*[*yj*]*F*) =. We now consider the corresponding quotient of the approximated real numbers for [*x*]*F*and [*y*]*F*. We have, using Equation (5.4):

<u>f([xj]F) [xj]F</u> lim = lim = *:* *j!1 f*([*yj*]*F*) *j!1* [*yj*]*F*

A similar argument in the other direction shows that the special points of both the lan- guages quo*F*(*L*) and quo (*L*) coincide.

Thus, we have shown that the special points of the language quo*F*(*L*) remain the same if the language is replaced by its real approximation quo (*L*). The methods of Schaeffer and Shallit in [51] can now be used to compute the largest special point if the language *L* is Fibonacci-automatic, as the values in quo (*L*) are expressed as a sum of powers of the constant. We leave it as an open problem to determine if the critical exponent is also computable in the Fibonacci number system and other Ostrowski systems in general.

## 5.2 General Implementation for an Irrational Number

Our implementation in Chapter3can only generate automata recognizing the addition relation for Ostrowski numeration systems based on quadratic irrational numbers. Recall that this implementation generates an automaton that takes three inputs *x;y;z* in the cor- responding Ostrowski numeration system, and accepts if and only if *x* + *y* = *z*. The crucial problem with a more general implementation is that the continued fraction expansion of an arbitrary irrational number may have unbounded partial quotients, and hence, may not be ultimately periodic. To work around this problem, a 4-input implementation is required such that all the four inputs: the partial quotients of the continued fraction, *x*, *y*, and *z* are encoded in a

common numeration system that the underlying framework understands. For example, if all the four inputs are encoded in binary and are read in parallel, then we can simulate the adder given in Figure2.3in its entirety without the restriction of being a quadratic irrational. Note that the adder automaton in Figure2.3decides a transition only based on how the difference *zi* 1(*xi* 1+ *yi* 1) compares to *di*, the corresponding term in the continued fraction. To compare the two quantities, the only requirement is that both are expressed in the same numeration system, hence, in principle, we can encode the four inputs in binary and replace the transitions in the automaton in Figure2.3with automata that recognize the corresponding set of four inputs in binary.

## 5.3 Higher-Order Numeration Systems

Ostrowski numeration systems are characterized by an irrational number (see Sec- tion2.1). We can introduce more irrational numbers to extend this idea to a broader class of numeration systems. Consider an order-*m* numeration system characterized by a sequence of *m* irrational numbers, = (1*;*2*;:::;m*). For 1 *k m*, let [0;*dk;*1*;dk;*2*;:::*] be the continued fraction of*k*. We define a sequence (*qi*)*i* 0as follows: 8 > <0 *;* if *i <* 0; *qi*= 1*;* if *i* = 0; > :P 1 *k m* *dk;iqi k;* otherwise*:*

We can now represent an arbitrary integer *N* in this order-*m* numeration system defined by the sequence as follows: X *N* = [*an* 1*an* 2*a₀*] = *aiqi:* 0 *i<n*

However, to have any practical utility, we also require the following rules for enforcing a canonical representation:

1. *a₀ < d₁;*1;
2. 0 *aid₁;i*+1, for *i* 1; and
3.for all *i* 1, if *ai*= *d₁;i*+1then there exists a *k m* such that *ai k< dk;i*+1.

Clearly, the Ostrowski numeration system is an example of an order- *p* 2 numeration system with = (*;* 1), where = (1 + 5)*=*2 is the golden ratio. The second irrational number is 1 because the continued fraction for 1 = [0; 1]; therefore, if = [*d₀*;*d₁;:::*], then we have that *qi*= *diqi* 1+ *qi* 2. We propose the open problem to construct an adder for a generalized order-*m* numeration system. A possible direction to explore is to design an automaton with *m*-dimensional states and produce a result analogous to Theorem2.2.

## 5.4 Repetition Threshold for Infinite Words

Another open problem is to determine the repetition threshold for several classes of infinite words. In Section4.1, we resolved a previous conjecture by Rampersad et al. for infinite balanced words for alphabets of size 8, but the problem remains unsolved in general. For infinite rich words, we resolved the problem for the binary case, but it remains unsolved for larger alphabets. Before Rampersad et al. [45] proved our conjecture about infinite rich words, we relied on a backtracking search to obtain the lower bound and construct the candidate infinite word. Our backtracking algorithm utilizes the EERTREE data structure given by Rubinchik and Shur [49]. Using this data structure, if we are given the number of distinct palindromes for a word *w* over an alphabet, we can find the number of distinct palindromes in the word *wa* for all *a 2* in constant amortized time. Our computation suggests that the repetition threshold for rich words, *RRT*(*k*), for larger alphabets might have the following lower bounds:

<u>9</u> *RRT*(3)*;* 4 <u>11</u> *RRT*(4)*;*and 5 <u>13</u> *RRT*(5) *:* 6

In general, for an alphabet of size *k* 3, it seems that *RRT*(*k*) (2*k*+3)*=*(*k*+1), which agrees with Theorem4.3. We leave it as an open problem to prove this and determine the exact value. In [15], Chen et al. gave a survey of fast space-efficient algorithms for computing all maximal runs in a string. They also proposed some new and faster algorithms for this task. A possible direction for future work is to implement these algorithms in the backtracking

search. Faster computation of maximal runs will help us to efficiently reject those paths in the backtracking search that violate the critical exponent threshold. Thus, we may be able to compute tighter lower bounds on the repetition threshold for larger alphabets. Based on a suggestion by Edita Pelantov´a, we note another interesting direction to explore in this regard. The word we constructed in Figure4.1is a complementary sym- metric Rote word [48]. We say that an infinite word *u* = *u₀u₁u₂* over the alphabet *f*0*;* 1*g* is a complementary symmetric Rote word if and only if there exists a Sturmian word *v* = *v₀v₁v₂*, such that *vi*= *ui*+ *ui*+1mod 2 for all *i*. The Sturmian word associated with our word r is the one fixed by the Sturmian substitution:

: 0*7!* 011 1*7!* 01.

It is known that complementary symmetric Rote words are rich in palindromes [8]. Therefore, a possible direction to explore the construction of infinite rich words using Sturmian words over larger alphabets. These words could serve as good candidates for achieving the repetition threshold. There has been a very recent development in this regard by Dvoˇr´akov´a et al. [25], where the authors determine the critical exponent and the recurrence function of complementary symmetric Rote sequences based on the study of return words to *bispecial* factors of Sturmian sequences. A factor *w* of a word u is called right-special if there exist two distinct characters *a;b* such that *wa;wb* are factors of u. Left-special is defined symmetrically. Bispecial words are those that are both left and right special. Another natural extension to the problem is to ask the same question on several other classes of infinite words; e.g., words avoiding certain patterns. We explore such a class in Section4.3where we study repetitions in infinite binary words avoiding large antisquares.

# References

[1]J. P. Allouche and J. Shallit. *Automatic Sequences—Theory, Applications, General-* *izations*. Cambridge University Press, 2003.

[2]D. Angluin. Learning regular sets from queries and counterexamples. *Information* *and Computation*, 75(2):87–106, 1987.

[3]G. Barabash, Y. Kholyavka, and I. Tytar. Periodic words connected with the Lu- cas numbers. *Вiсник Львiвського унiверситету. Серiя механiко-математична*, 84:62–66, 2017.

[4]A. R. Baranwal and J. Shallit. Critical exponent of infinite balanced words via the Pell number system. In Robert Merca¸s and Daniel Reidenbach, editors, *Combinatorics on* *Words*, pages 80–92, Cham, 2019. Springer International Publishing.

[5]A. R. Baranwal and J. Shallit. Repetitions in infinite palindrome-rich words. In Robert Merca¸s and Daniel Reidenbach, editors, *Combinatorics on Words*, pages 93– 105, Cham, 2019. Springer International Publishing.

[6]J. P. Bell, T. F. Lidbetter, and J. Shallit. Additive number theory via approxima- tion by regular languages. In *International Conference on Developments in Language* *Theory*, pages 121–132. Springer, 2018.

[7]J. Berstel and P. S´e´ebold. Sturmian words. In M. Lothaire, editor, *Algebraic Combi-* *natorics on Words*, volume 90 of *Encyclopedia of Mathematics and Its Applications*, pages 45–110. Cambridge University Press, 2002.

[8]A. Blondin Mass´e, S. Brlek, S. Labb´e, and L. Vuillon. Palindromic complexity of codings of rotations. *Theoret. Comput. Sci.*, 412:6455–6463, 2011.

[9]P. Bonardo, A. E. Frid, and J. Shallit. The number of valid factorizations of Fibonacci prefixes. *Theoret. Comput. Sci.*, 775:68–75, 2019.

[10]S. Brlek, S. Hamel, M. Nivat, and C. Reutenauer. On the palindromic complexity of infinite words. *Internat. J. Found. Comp. Sci.*, 15:293–306, 2004.

[11]V. Bruy`ere and G. Hansel. Recognizable sets of numbers in nonstandard bases. In

R. Baeza-Yates, E. Goles, and P. V. Poblete, editors, *LATIN ’95: Theoretical Infor-* *matics*, volume 911 of *Lecture Notes in Computer Science*, pages 167–179. Springer- Verlag, 1995.
[12]V. Bruy`ere, G. Hansel, C. Michaux, and R. Villemaire. Logic and *p*-recognizable sets of integers. *Bull. Belg. Math. Soc.*, 1:191–238, 1994. Corrigendum, *Bull. Belg. Math.* *Soc.* 1 (1994), 577.

[13]M. Bucci, A. De Luca, A. Glen, and L. Q. Zamboni. A new characteristic property of rich words. *Theoret. Comput. Sci.*, 410:2860–2863, 2009.

[14]J. R. B¨uchi. Weak secord-order arithmetic and finite automata. *Zeitschrift f¨ur math-* *ematische Logik und Grundlagen der Mathematik*, 6:66–92, 1960. Reprinted in S. Mac Lane and D. Siefkes, eds., *The Collected Works of J. Richard B¨uchi*, Springer-Verlag, 1990, pp. 398–424.

[15]G. Chen, S. J. Puglisi, and W. F. Smyth. Fast & practical algorithms for computing all the runs in a string. In B. Ma and K. Zhang, editors, *CPM 07*, volume 4580 of *Lecture Notes in Computer Science*, pages 307–315. Springer-Verlag, 2007.

[16]G. Christol. Ensembles presque p´eriodiques *k*-reconnaissables. *Theoret. Comput. Sci.*, 9:141–145, 1979.

[17]A. Cobham. On the base-dependence of sets of numbers recognizable by finite au- tomata. *Math. Systems Theory*, 3:186–192, 1969.

[18]A. Cobham. Uniform tag sequences. *Math. Systems Theory*, 6:164–192, 1972.

[19]J. Currie, T. Harju, P. Ochem, and N. Rampersad. Some further results on squarefree arithmetic progressions in infinite words. *Theoret. Comput. Sci.*, 799:140–148, 2019.

[20]J. Currie and N. Rampersad. A proof of Dejean’s conjecture. *Math. Comp.*, 80(274):1063–1070, 2011.

[21]A. de Luca, A. Glen, and L. Q. Zamboni. Rich, Sturmian, and trapezoidal words. *Theoret. Comput. Sci.*, 407:569–573, 2008.

[22]F. Dejean. Sur un th´eor`eme de Thue. *J. Combin. Theory. Ser. A*, 13(1):90–99, 1972.

[23]C. F. Du, H. Mousavi, E. Rowland, L. Schaeffer, and J. Shallit. Decision algorithms for Fibonacci-automatic words, II: related sequences and avoidability. *Theoret. Comput.* *Sci.*, 657:146–162, 2017.

[24]C. F. Du, H. Mousavi, L. Schaeffer, and J. Shallit. Decision algorithms for Fibonacci automatic words, III: enumeration and abelian properties. *Internat. J. Found. Comp.* *Sci.*, 27(8):943–963, 2016.

[25]L. Dvoˇr´akov´a, K. Medkov´a, and E. Pelantov´a. Complementary symmetric Rote sequences: the critical exponent and the recurrence function. *arXiv preprint* *arXiv:2003.06916*, 2020.

[26]S. Eilenberg. *Automata, Languages, and Machines*, volume A. Academic Press, 1974.

[27]J. E. Foster. A number system without a zero-symbol. *Math. Mag.*, 21(1):39–41, 1947.

[28]C. Frougny and B. Solomyak. On representation of integers in linear numeration sys- tems. In M. Pollicott and K. Schmidt, editors, *Ergodic Theory of* Z *d* *Actions (Warwick,* *1993–1994)*, volume 228 of *London Mathematical Society Lecture Note Series*, pages 345–368. Cambridge University Press, 1996.

[29]A. Glen, J. Justin, S. Widmer, and L. Q. Zamboni. Palindromic richness. *European*

*J. Combinatorics*, 30:510–531, 2009.
[30]C. Guo, J. Shallit, and A. M. Shur. Palindromic rich words and run-length encodings. *Inform. Process. Lett.*, 116:735–738, 2016.

[31]P. Hieronymi and A. Terry Jr. Ostrowski numeration systems, addition, and finite automata. *Notre Dame J. Formal Logic*, 59(2):215–232, 2018.

[32]J. Hopcroft. An *n*log*n* algorithm for minimizing states in a finite automaton. In *Theory of Machines and Computations*, pages 189–196. Elsevier, 1971.

[33]P. Hubert. Suites ´equilibr´ees. *Theoret. Comput. Sci.*, 242:91–108, 2000.

[34]M. Lothaire. *Algebraic Combinatorics on Words*, volume 90 of *Encyclopedia of Math-* *ematics and Its Applications*. Cambridge University Press, 2002.

[35]R. McNaughton. Reviewed works: Weak second-order arithmetic and finite automata by J. Richard B¨uchi; on a decision method in restricted second order arithmetic by J. Richard B¨uchi. *J. Symbolic Logic*, 28(1):100–102, 1963.

[36]H. Mousavi. Automatic theorem proving in Walnut. *arXiv preprint arXiv:1603.06017*,

2016.
[37]H. Mousavi, L. Schaeffer, and J. Shallit. Decision algorithms for fibonacci-automatic words, I: basic results. *RAIRO Inform. Th´eor. App.*, 50(1):39–66, 2016.

[38]H. Mousavi and J. Shallit. Mechanical proofs of properties of the Tribonacci word. In *International Conference on Combinatorics on Words*, pages 170–190. Springer, 2015.

[39]T. Ng, P. Ochem, N. Rampersad, and J. Shallit. New results on pseudosquare avoidance. In *International Conference on Combinatorics on Words*, pages 264–274. Springer, 2019.

[40]A. Ostrowski. Bemerkungen zur Theorie der Diophantischen Approximationen. *Abh.* *Math. Sem. Hamburg*, 1:77–98, 250–251, 1922. Reprinted in *Collected Mathematical* *Papers*, Vol. 3, pp. 57–80.

[41]E. Pelantov´a and S. Starosta. Languages invariant under more symmetries: Overlap- ping factors versus palindromic richness. *Discrete Math.*, 313:2432–2445, 2013.

[42]E. Pelantov´a and S. Starosta. Constructions of words rich in palindromes and pseu- ˇ dopalindromes. *Discrete Math. & Theoret. Comput. Sci.*, 18:Paper #16, 2016. Avail- able at https://dmtcs.episciences.org/2202.

[43]G. Pirillo. Fibonacci numbers and words. In *S´eminaire Lotharingien de Combina-* *toire (Gerolfingen, 1993)*, number 34 in Pr´epubl. Inst. Rech. Math. Av., Univ. Louis Pasteur, Strasbourg, 1993, pages 77–85, 1993.

[44]M. Presburger and D. Jacquette. On the completeness of a certain system of arith- metic of whole numbers in which addition occurs as the only operation. *History and* *Philosophy of Logic*, 12(2):225–233, 1991.

[45]N. Rampersad, L. Mol, and J. D. Currie. The repetition threshold for binary rich words. *Discrete Mathematics & Theoretical Computer Science*, 22(1), 2020.

[46]N. Rampersad, J. Shallit, and E. Vandomme. Critical exponents of infinite balanced ´ words. *Theoret. Comput. Sci.*, 777:454–463, 2019.

[47]M. Rao. Last cases of Dejean’s conjecture. *Theoret. Comput. Sci.*, 412(27):3010–3018,

2011.

[48]G. Rote. Sequences with subword complexity 2*n*. *J. Number Theory*, 46:196–213,

1994.
[49]M. Rubinchik and A. M. Shur. EERTREE: an efficient data structure for processing palindromes in strings. In *International Workshop on Combinatorial Algorithms*, pages 321–333. Springer, 2015.

[50]L. Schaeffer. Deciding properties of automatic sequences. Master’s thesis, University of Waterloo, 2013.

[51]L. Schaeffer and J. Shallit. The critical exponent is computable for automatic se- quences. *Internat. J. Found. Comp. Sci.*, 23(08):1611–1626, 2012.

[52]L. Schaeffer and J. Shallit. Closed, palindromic, rich, privileged, trapezoidal, and balanced words in automatic sequences. *Electronic J. Combinatorics*, 23, 2016.

[53]J. Shallit. Decidability and enumeration for automatic sequences: A survey. In An- drei A. Bulatov and Arseny M. Shur, editors, *Computer Science – Theory and Appli-* *cations*, pages 49–63, Berlin, Heidelberg, 2013. Springer Berlin Heidelberg.

[54]J. Shallit and R. Zarifi. Circular critical exponents for thue-morse factors. *RAIRO* *Inform. Th´eor. App.*, 53(1-2):37–49, 2019.

[55]A. Thue. Uber die gegenseitige Lage gleicher Teile gewisser Zeichenreihen. ¨ *Norske vid.* *Selsk. Skr. Mat. Nat. Kl.*, 1:1–67, 1912. Reprinted in *Selected Mathematical Papers of* *Axel Thue*, T. Nagell, editor, Universitetsforlaget, Oslo, 1977, pp. 413–478.

[56]J. Vesti. Extensions of rich words. *Theoret. Comput. Sci.*, 548:14–24, 2014.

[57]J. Vesti. Rich square-free words. *Theoret. Comput. Sci.*, 687:48–61, 2017.

[58]L. Vuillon. Balanced words. *Bull. Belg. Math. Soc.*, 10(5):787–805, 12 2003.

[59]E. Zeckendorf. Repr´esentation des nombres naturels par une somme de nombres de Fibonacci ou de nombres de Lucas. *Bull. Soc. Roy. Li`ege*, 41:179–182, 1972.
