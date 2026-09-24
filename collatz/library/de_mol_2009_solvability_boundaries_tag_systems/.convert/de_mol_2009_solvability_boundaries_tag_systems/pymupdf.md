# **On the boundaries of solvability and unsolvability in tag** **systems. Theoretical and Experimental Results.**

Liesbeth De Mol

Gent University, Centre for Logic and Philosophy of Science, Blandijnberg 2, 9000 Gent, Belgium. _[∗]_

```
                   elizabeth.demol@ugent.be

```

Several older and more recent results on the boundaries of solvability and unsolvability in tag systems
are surveyed. Emphasis will be put on the significance of computer experiments in research on very
small tag systems.

## **1 Introduction**


Tag systems were invented and studied by Emil Leon Post during his Procter fellowship at Princeton
during the academic year 1920-21 [19, 20]. Although Post never wanted to work on these systems again,
he was convinced that they are recursively unsolvable. This was proven by Minsky in 1961 [10]. He
showed that any Turing machine can be reduced to a tag system with _v_ = 6, where _v_ denotes the number
of deleted letters (see Definition 1, p. 57). This result was improved by Cocke and Minsky to _v_ = 2

[4, 11].
Minsky was the first to construct a very small universal Turing machine that simulates 2-tag systems

[11]. The machine has 7 states and 4 symbols. Minsky’s machine, however, has a defect: it erases its
output before halting. Hence, it is not a truly universal machine. Nowadays, tag systems still play a
fundamental role in the race for finding small universal systems. I.e., many small universal systems are
proven to be universal through simulation of 2-tag systems, or some variant of tag systems. For example,
Rogozhin [22] constructed several small universal Turing machines by 2-tag simulation and improved
Minsky’s machine. Neary and Woods [16] found a universal Turing machine with 6 states and 4 symbols, simulating what they have called bi-tag systems, a variant of tag systems. For an overview on small
universal systems we refer the reader to [7].
Given, on the one hand, the simplicity of the form of tag systems, and, on the other hand, their computational power, tag systems are also possible candidates for finding the “simplest” possible universal
system. Because of this simplicity, they are also very suitable to be implemented on and studied with the
help of the computer. These reasons motivate more research on tag systems for their own sake.
In this paper we will survey and discuss several older and more recent results on tag systems. The main
focus of the paper are results connected to finding small universal tag systems. We will consider two
main approaches: a more theoretical (Sec. 2) and a more heuristic approach (Sec. 3). Emphasis will
be put on the significance of experimental research on very small tag systems, the largest portion of
this paper being devoted to a summary of previously unpublished results from computer experiments on
tag systems. The motivation behind these experiments is that, for now, complementing theoretical with
more experimental methods seems to be the best method available to come to a better understanding of
the complex behavior of very small tag systems.


_∗_ This research was supported by the Flemish fund for Scientific Research  - FWO, Belgium and the Kunsthochschule f¨ur
Medien, K¨oln.



T. Neary, D. Woods, A.K. Seda and N. Murphy (Eds.):
The Complexity of Simple Programs 2008.
[EPTCS 1, 2009, pp. 56–66, doi:10.4204/EPTCS.1.5](http://dx.doi.org/10.4204/EPTCS.1.5)



_⃝_ c L. De Mol


_L. De Mol_ 57


**1.1** **Definitions and notational conventions**


**Definition 1** _A tag system T_ _consists of a finite alphabet_ Σ _of µ_ _symbols, a number v ∈_ N _and a finite set_
_of µ_ _words w_ 0 _,_ _w_ 1 _,...,_ _wµ−_ 1 _∈_ Σ _[∗]_ _, called the appendants, where any word wi corresponds with ai ∈_ Σ _._


Given an initial word _A_ 0 Σ _[∗]_, the tag system appends the appendant _wi_ associated with the leftmost
_∈_
letter _a_ 0 _,i_ of _A_ 0 at the end of _A_ 0, and deletes the first _v_ symbols of _A_ 0. This computational process is
iterated until the tag system halts, i.e. produces the empty word _ε_ . If this does not happen the tag system
can either become periodic or show unbounded growth.
To give an example, let us consider the tag system mentioned by Post with _v_ = 3, 0 _→_ 00, 1 _→_ 1101 [19].
If _A_ 0 = 001101 we get:

**001** 101
**101** 00
**001** 101
The word _A_ 0 is reproduced after 2 computation steps and is thus an example of a periodic word. Post
called the behaviour of this tag system “intractable”. He also mentioned that he studied the class of tag
systems with _v_ = 2 _,_ _µ_ = 3 and described it as being of “ _bewildering complexity_ ” and as “ _[...]_ _leading to_
_an overwhelming confusion of classes of cases, with the solution of the corresponding problem depending_
_more and more on problems of ordinary number theory._ ” [20].
Post considered two decision problems for tag systems, which we will call the _halting problem_ and the
_reachability problem_ for tag systems.


**Definition 2** _The halting problem for tag systems is the problem to determine for a given tag system T_
_and initial word A_ 0 _whether or not T_ _will halt when started from A_ 0 _._


**Definition 3** _The reachability problem for tag systems is the problem to determine for a given tag system_
_T,_ _a_ _given_ _initial_ _word_ _A_ 0 _and_ _an_ _arbitrary_ _word_ _A_ Σ _[∗]_ _,_ _whether_ _or_ _not_ _T_ _will_ _ever_ _produce_ _A_ _when_
_∈_
_started from A_ 0 _._


Note that the halting problem is a special case of the reachability problem.
In the remainder of the paper we will use the notations and definitions given in this paragraph. In what
follows, TS( _µ,_ _v_ ) denotes the class of tag systems with deletion number _v_ and _µ_ symbols. Now, let _T_ be
a _v_ -tag system in the class TS( _µ,_ _v_ ) and appendants _w_ 0 _,_ _w_ 1 _,...,_ _wµ−_ 1. Then:
a. _lA_ denotes the length of word _A_ .
b. _l_ **max** denotes the length of the lengthiest appendant _wi_, _l_ **min** the length of the shortest appendant _w j_,
0 _≤_ _i, j < µ_ .
c. _T_ is said to have _unbounded growth_ on word _A_ 0 iff. for each natural number _n_ there exists an _i_ such
that for each _j > i_, any word _A j_ produced after _j_ computation steps of _T_ on _A_ 0 has length greater than _n_ .
d. A word _A_ = _a_ 1 _a_ 2 _..._ _alA_ is said to be _a_ _periodic_ _word_ with period _p_ if there is a _p_ such that _T_ will
reproduce _A_ after _p_ computation steps of _T_ starting from _A_ .
e. The set of words [ _P_ ] is called _a_ _set_ _of_ _periodic_ _words_ with period _p_ when for any _Pi,_ _Pj_ [ _P_ ],
_∈_
1 _≤_ _i, j ≤_ _p_, _T_ produces _Pj_ from _Pi_ after at most _p_ computation steps.
f. The _periodic_ _structure_, S, of a periodic word _S_ = _a_ 1 _,Sa_ 2 _,S ..._ _alS,S_ is the word
_a_ 1 _,Sav_ +1 _,Sa_ 2 _v_ +1 _..._ _alS_ ( _lS_ 1 mod _v_ ) _,S_ .

_−_ _−_


58 _On the boundaries of solvability and unsolvability in tag systems_

## **2 Theoretical Methods and Results.**


**2.1** **Decidability Criteria for Tag Systems**


The results by Cocke and Minsky (Sec. 1) were generalized by Maslov. He proved that for any _v >_ 1
there is at least one tag system with an unsolvable decision problem [8] and furthermore proved that
any tag system with _v_ = 1 has a recursively solvable halting and reachability problem. This was proven
independently by Wang [25], and about 40 years earlier by Post. It thus follows that the deletion number
_v_ is one decidability criterion [7] for tag systems with _v_ = 2 as the frontier value.
Another such criterion is the length of the appendants. Wang proved that any tag system with _l_ **min** _v_
_≥_
or _l_ **max** _v_ has a solvable halting and reachability problem [25]. He also proved that there is a universal
_≤_
tag system with _v_ = 2 _,_ _l_ **max** = 3 _,_ _l_ **min** = 1. This result was proven independently by Maslov [8]. Minsky
and Cocke also constructed a universal tag system with the same parameters [3]. This criterion was also
studied by Pager [18]. It follows from these results that _l_ **max** _−_ _v_ resp. _v_ _−_ _l_ **min** are decidability criteria for
tag systems with 1 as the frontier value.
A third decidability criterion is the number of symbols _µ_ . Post proved that the classes TS(1 _,_ _v_ ) and TS(2,
2) have a solvable halting and reachability problem. Regretfully, Post never published these results. He
does mention that the proof for the class TS(1, _v_ ) is trivial, while the proof for the class TS(2,2) involved
“ _considerable_ _labor_ ”. A proof for the class TS(2,2) has recently been established. The proof is quite
involved due to the large number of cases studied. An outline of the proof as well as a description of
the main method of proof, called the table method, can be found in [13]. Although it follows from these
results that _µ_ is a decidability criterion, its frontier value is still unknown.
Until recently the number of symbols _µ_ was never really studied, with Post as an exception. As a
consequence, although one has constructed the smallest possible universal tag systems with respect to
_v,_ _l_ **max** and _l_ **min**, the value of _µ_ for these universal tag systems is still relatively large. It follows from
the results of [3, 11] that it is possible to reduce any 2-symbolic Turing machine with _m_ states to a tag
system with _v_ = 2, _µ_ = 32 _m_ . Using the universal Turing machine constructed by Neary and Woods in
the class TM(15, 2) which simulates a variant of tag systems called bi-tag systems [16] or the machine
constructed by Baiocchi, which simulates 2-tag systems, in the class TM(19,2) [2], where TM( _m,_ _n_ )
denotes the class of Turing machines with _m_ states and _n_ symbols, it is possible to construct universal
tag systems in the classes TS(480, 2) resp. TS(608,2). If one would be able to construct a universal tag
system with a _significantly_ smaller number of symbols _µ_ it might be the case that _v,_ _l_ **max** and _l_ **min** would
become significantly larger. I.e., it might be the case that there is a trade-off between _µ,_ _v,_ _l_ **max** and _l_ **min**
comparable to the trade-off between number of states and number of symbols in Turing machines.


**2.2** **Reduction of the Collatz problem to TS(3,2).**



Let _C_ : N _→_ N be defined by:



_C_ ( _n_ ) =




- _n_ if n is even
2
3 _n_ + 1 if n is odd



The Collatz problem is the problem to determine for any _n ∈_ N, whether _C_ ( _n_ ) will end in a loop _C_ (4) =
2 _,C_ (2) = 1 _,C_ (1) = 4, after a finite number of iterations. For now, the conjecture is that any number _n_
will ultimately end in this loop. This has been checked for all starting values up to 10 _×_ 2 [58] .
In [15] it was proven that the Collatz problem can be reduced to a tag system with _v_ = 2, _µ_ = 3. The
production rules are: _a_ 0 _→_ _a_ 1 _a_ 2 _,_ _a_ 1 _→_ _a_ 0 _,_ _a_ 2 _→_ _a_ 0 _a_ 0 _a_ 0. Note that _l_ **max** _−_ _v_ = _v_ _−_ _l_ **min** = 1.
The Collatz problem had previously already been reduced to several small Turing machines by Baiocchi,


_L. De Mol_ 59


(mentioned in [7]), Margenstern [7] and Michel [9]. However, the description of these machines is longer
than that of the Collatz tag system.
These results are very significant because the 3 _n_ + 1-problem is known to be a very intricate problem of
number theory. Given the complexities involved with the Collatz problem, it might thus be very hard to
prove the class TS(3, 2) recursively solvable.


**2.3** **Fast universal tag systems.**


As was explained in Sec. 1, many known small universal systems, including Turing machines, are
simulators of 2-tag systems. However, since Cocke and Minsky’s 2-tag simulation of Turing machines is
exponentially slow, every one of these universal systems suffered from this same defect and it was thus
unclear whether or not there is a trade-off between program size and space/time complexity. However,
Neary and Woods proved quite recently that 2-tag systems are efficient simulators of Turing machines.
They proved that cyclic tag systems, a variant of tag systems, simulate Turing machines in polynomial
time and that 2-tag systems are efficient simulators of cyclic tag systems [17, 30]. These results not only
prove that there are fast universal tag systems, but, more importantly, they imply that many known small
universal systems are polynomial time simulators.

## **3 Heuristic Methods and Results.**


”Post found this (00, 1101) problem “intractable”, and so did I even with the help of a computer. Of course, unless one has a theory, one cannot expect much help from a computer
(unless _it_ has a theory) except for clerical aid in studying examples; but if the reader tries to
study the behaviour of 100100100100100100100 without such aid, he will be sorry.”


Marvin Minsky, 1967.


Upon reading Post’s description of his research on tag systems, it becomes clear that he tested several
different tag systems, trying out several initial words for each of these tag systems, in order to come to
a better understanding of these systems, initially, with the hope of proving them recursively solvable.
Nowadays this kind of approach can be seriously extended through the use of computer experiments.
Computer experiments can indeed be useful tools to study small computational systems. The research of
Wolfram on cellular automata is one more well-known example of this kind of approach [28]. Another
example is the use of the computer to find winners of the Busy beaver game (see e.g. [21]). Computer
experiments can help to build up an intuition of a given class of computational systems, they can suggest
new approaches and conjectures, and, in some cases, might even result in a proof of a certain conjecture.
One should always be extremely careful both in the set-up of and the process of drawing conclusions
on the basis of computer experiments. Also the formulation of a conjecture should always be done with
extreme care.


**3.1** **Post’s tag system in TS(2,3).**


Probably the most well-researched tag system is the one example provided by Post with _v_ = 3 _,_ _µ_ =
2 _,_ 0 _→_ 00 _,_ 1 _→_ 1101. Up to today, it is still not known whether this particular example has a decidable
reachability problem, despite its apparent simplicity. Post mentions that the numerous initial words he
tested always led to a halt or to periodicity and that he had a kind of statistical method to predict that an


60 _On the boundaries of solvability and unsolvability in tag systems_


initial word would become periodic. After Post some other researchers, including Minsky [12], tested this
tag system on their computer, resulting in the same conclusion: every initial word tested resulted in a halt
or periodicity. It is mentioned by Asveld [1] that some people claimed to have found a counterexample,
i.e., the word _A_ 0 = (100) [110] would lead to unbounded growth. Asveld disproved this. After 43 913 328
040 672 computation steps, the tag system halts on this initial word.
This kind of ultimate behaviour does not mean that this tag system is a very easy one to understand. On
the contrary, if one observes the computational process of this tag system the evolution of the lengths of
the words over time is highly erratic. Furthermore, the fact that the tag system behaves erratically but, in
the end, always seems to result in a halt or periodicity together with the fact that it is not unrealistic to
assume that the Collatz problem can be reduced to a very small tag system, suggests that this tag system
might be closely related to the Collatz problem. This has been suggested before by Ansveld and Hayes

[1, 6]. Proving this one tag system either solvable or recursively unsolvable could thus have an impact
on research on the Collatz problem. An interesting approach for studying this tag system would be to
deepen its possible connection with the Collatz problem.
Post’s tag system was also studied by Watanabe, who is known for his work on constructing small
universal Turing machines in the 60s (see e.g. [26]). He did not use computer experiments but made a
detailed theoretical analysis of the periodic behaviour of the tag system“ _as a preliminary of obtaining a_
_simple_ _universal_ _process_ ” [27]. Let _a_ = 00 _,_ _b_ = 1101. Watanabe deduced wrongly that there are only
four kinds of periodic words in Post’s tag system, i.e., _b_ [2] _a_ [3] ( _b_ [3] _a_ [3] ) _[n]_ with period 6, _ba_ with period 2, _b_ [2] _a_ [2]

with period 4, or any concatenation of the last two.


**3.2** **Five computer experiments on the class TS(2,** _v_ **)**


Six computer experiments were performed on 52 different tag systems in the class TS(2, _v_ ) [14] of which
we will briefly discuss five here. The main purpose of the experiments was to come to a better understanding of the behaviour of very small tag systems, similar to Post’s tag system. The class TS(2, _v_ ) was
chosen because, on the one hand, it contains Post’s tag system, and, on the other hand, it allows to study
very small tag systems with respect to _µ_ .
In the experiments 50 out of the 52 tag systems tested were selected from a randomly generated set
of tag systems. The maximum value for _v_ was set to 15. Besides Wang’s decidability criterion with
_l_ **max** _v_ 1 _,_ _v_ _l_ **min** 1 the two most important selection criteria used are heuristic in nature. The first
_−_ _≥_ _−_ _≥_
criterion concerns the relative proportion between the total number of occurrences # _a_ 0 _,_ # _a_ 1 _,...,_ # _aµ−_ 1
of each of the symbols _a_ 0 _,_ _a_ 1 _,...,_ _aµ−_ 1 in the appendants of a given tag system _T_ . For each symbol _ai_,
we can measure the effect of reading _ai_ on the length of a word _A_ produced by _T_, i.e., it can lead to a
decrease, an increase or have no effect on _lA_ . This effect is computed by _lwai_ _v_ . If we then sum up the
products # _ai_ ( _lwai_ _v_ ) for each of the symbols _ai_, and the result is a negative resp. _−_ a positive number,
one might expect _·_ _−_ that, on the average, _T_ will halt or become periodic resp. show unbounded growth.
Although this is not true in general, the criterion allows for a quick selection of tag systems for which it
is not immediately obvious that they have a solvable reachability problem. It should be noted that this
criterion is based on the fact that Post’s tag system also has this property. [1]

The tag systems thus selected were each run with 20 different and randomly selected initial words of
length 300. If the tag system did not lead to a halt, periodicity or was not recognized as a possible case
of unbounded growth after 10.000.000 computation steps for any of these initial words, it was selected.
Since it is very difficult to track unbounded growth, we simply placed a bound on the lengths of the


1This was first pointed out by Minsky [12].


_L. De Mol_ 61


words produced. If the tag system produced a word _W_ with _LW_ _>_ 15000 it was excluded. [2] From the 50
tag systems thus generated, the smallest resp. the largest _v_ was 3 resp. 13. The smallest resp. largest
value for _l_ **max** _−_ _v_ and _v_ _−_ _l_ **min** was 1 and 4.
The other two tag systems tested are, on the one hand, Post’s tag system, and, on the other hand, a tag
system that we ourselves had already constructed and tested to some extend.


**3.2.1** **Experiment 1:** **Distribution of the three classes of behaviour**


In the first experiment, each of the 52 different tag systems was run with 1998 randomly selected initial
words. The program kept track of the number of initial words leading to a halt, periodicity, the production
of a word _W_ with _lW_ _>_ 15000 and the number of initial words that did not lead to either of these three
classes of behaviour after 10.000.000 computation steps. The results showed, for each of the tag systems,
that the number of initial words that produced words _W_ with _lW_ _>_ 15000 was very low, varying between
0 and 43. If an initial word did lead to a halt, periodicity or the production of a word _W_, _lW_ _>_ 15000, the
program also kept track of the number of computation steps it took the tag system before any of these
three cases occurred. On the basis of this count, a plot was made for each of the tag systems showing the
number of computation steps against the number of initial words that have not led to a halt, periodicity
or the production of a word _W_, with _lW_ _>_ 15000. [3]

We do not have the space to give all the results here. However, it should be noted that there was a clear
variation between the different tag systems concerning the distribution of the number of initial words
that halt, become periodic, produced a word _W,_ _lW_ _>_ 15000 or those that could not be placed in any of
these three classes of behavior. Most significant were the results from the plots. Fig. 3.2.1 shows two
such plots.


As is clear from these plots, the number of initial words that do not lead to a halt or periodicity, first
decreases exponentially fast but then decreases exponentially slow. Most of the plots for the other 50
tag systems are quite similar to these plots. Now, if one could generalize these plots, i.e., if one would
always get this kind of switch between exponentially fast decrease and exponentially slow decrease
in the number of non-halting and non-periodic words, whatever the length and the number of initial
words tested, these plots indicate that the 52 tag systems tested behave quite unpredictably. Indeed, this
would mean that given any _n_, it is always possible to find an initial word that will not have halted or
become periodic after _n_ computation steps. Of course, this is always the case for tag systems that can be
proven to show unbounded growth, i.e., tag systems with a decidable reachability problem. However, the
results from this and experiments 3–5 make it seem quite improbable that these tag systems grow in a
“predictable” manner. Rather the evolution of the lengths of the words over time is highly erratic. More
experiments would be needed to support this.


2Note that this does not necessary mean that the tag system is really a case of unbounded growth. The reason for choosing
such a limit is that for those tag systems _T_ _∈_ _TS_ (2 _,_ 2) that have been proven to show unbounded growth, the length of the words
grows very fast. It thus seemed reasonable to assume that if one has a tag system that can be easily proven to show unbounded
growth, then the length of the words produced by this tag system will grow very fast. If this is not the case one rather expects
that as long as the tag system does not halt or become periodic the average length of the words will increase very slowly.

3Note that since the number of initial words that produced a word _W,_ _lW_ _>_ 15000 was for each of the tag systems very small,
they did not have a major impact on the form of the plots.


62 _On the boundaries of solvability and unsolvability in tag systems_



1000


900


800


700


600


500


400


300


200


100


0



1000


900


800


700


600


500


400


300


200


100


0



Number of Iterations



Number of Iterations



Figure 1: The plot on the left is the plot for Post’s tag system, the plot on the right is the plot of a tag

|→1011,1 →010100.|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||Type 1<br>|Type 2|Type 3|Type 4|
|_∀S ∈_[_P_] : min(_p,l_S)<br>|_p_ or _p_ =_ l_S|_p_|_l_S|_l_S|
|<br>_∃S ∈_[_P_] :_ n_ ?= max(_p,l_S)<br>min(_p,l_S)|✓|⧹|✓|⧹|



Table 1: Summary of the different types of periods.


**3.2.2** **Experiment 2:** **Periodicity in tag systems**


In the second experiment the periodic behaviour of each of the tag systems was studied. Research on
periodic behaviour of a certain class of computational systems can be very fruitful. For example, Cook
used periodic words to prove that cellular automaton rule 110 is weakly universal [5].

A detailed analysis was performed on the periods produced by the initial words from experiment 1
that led to periodicity, making use of both the computer as well as the more common pencil-and-paper
method. The most important result from this experiment is that we found four basic types of periods,
summarized in Table 1.

Min( _p,_ _l_ S) resp. max( _p,_ _l_ S) gives the minimum resp. maximum of _p_ and _l_ S for a periodic word
_S_ [ _P_ ]. Row 2 gives min( _p,_ _l_ S) for each of the four types. For a set of periodic words [ _P_ ] of type 1 or 2,
_∈_
the period _p_ is always smaller than or equal to _l_ S for each _S_ [ _P_ ], for words [ _P_ ] of type 3 or 4, we have
_∈_
the opposite, i.e., _l_ S is always _strictly_ smaller than _p_ . In row 3, if for a given set of periodic words [ _P_ ] of
type _x_, there is a word _S_ [ _P_ ] for which max( _p,_ _l_ S) is divisible by min( _p,_ _l_ S), then ✓ is used. If this is
_∈_
not the case ⧹ is used. We will not provide examples here of each of the four types. [4] In [14] types 1 and
3 were called regular types, types 2 and 4 were identified as irregular types. The fundamental difference
between regular and irregular types has several consequences. Given two sets of periodic words [ _P_ 1] and

[ _P_ 2] with period _p_ 1 resp. _p_ 2. If the words in [ _P_ 1] and [ _P_ 2] are either of type 1 or 3, then there is at least
one _Wi,_ 1 [ _P_ 1] and one _Wj,_ 2 [ _P_ 2], 1 _i_ _p_ 1 _,_ 1 _j_ _p_ 2 such that any concatenation of _Wi,_ 1 and _Wj,_ 2
_∈_ _∈_ _≤_ _≤_ _≤_ _≤_

4An example of a period of type 1 was given in Sec. 1.1.


_L. De Mol_ 63


is again a periodic word. It is exactly this property that allows to generate certain number sequences
with tag systems that are able to produce at least two different sets of periodic words of type 1 or 3. For
example, it is possible to produce, for arbitrary _n ∈_ N, any period _p_ = 2 _n_ with Post’s tag system. [5] This
kind of construction is impossible with periods of type 2 and 4.

For Post’s tag system, only words of type 1 were produced during experiment 1. However, during
several preliminary tests on Post’s tag system, we also found two different periodic words of type 4.
Watanabe never considered the possibility of periodic words of type 4. This is one of the reasons why
his conclusions on the periodic behaviour of Post’s tag system are incorrect (see Sec 3.1).

Of course, for now, we are not sure whether these are the only possible types of periods or whether the
four types found contain important new subtypes. This is one of the typical drawbacks of experimental
research. More research in this direction could be important, especially given the fact that these periodic
types provide a possible connection between tag systems and number theory. It would e.g. be very
interesting to know what kind of different number series could be produced by the periodic words of a
given tag system. Furthermore, periods of type 1 and 3 seem very promising with regard to finding small
universal tag systems with the help of a computer (Sec. 4).

It should also be mentioned here that it can be proven that tag systems _T_ _∈_ TS(2,2) are incapable
of producing words of type 2 and 4, i.e., irregular types. This is a fundamental difference between this
class, known to have a solvable reachability problem, and the classes TS(2, 3) and TS(3, 2).


**3.2.3** **Experiment 3 – 5:** **Summary of the results.**


In the three remaining experiments, we tried to measure how unpredictable these 52 tag systems actually
are. The results of experiment 3 showed that each of the tag systems has a very high sensitivity to the
initial words. I.e., one small change in the initial word led to large variations in the long-term behavior
of the tag systems. This is a sign of chaotic behavior. Experiment 4 checked whether the distribution
of the 0s and 1s read in the words produced by these tag systems is random or not. For this experiment
we used Marsaglia’s DIEHARD, a battery of tests for randomness (stat.fsu.edu/pub/diehard/). Although
none of the tag systems passed all tests, there were only two that passed none of the tests, one of them
being Post’s tag system. This rather came as a surprise since Post’s tag system is known to behave very
erratically. It indicates that there might be an important difference between this tag system and 50 of
the other tag systems. We have not been able yet to study this in more detail. In the last experiment
we performed a Markov analysis on the words produced by these tag systems in order to compute their
information-theoretical entropy as defined by Claude Shannon [23]. For most of the tag systems, this
entropy was very high, some were even very close to the maximum value 1.0.


As is clear from these 5 experiments, the class of tag systems with _µ_ = 2 _,_ 2 _< v <_ 15 _,_ 1 _l_ **max** _v,_ _v_
_≤_ _−_ _−_
_l_ **min** 4 contains tag systems that behave quite unpredictably. This feature serves as an indication that
_≤_
there are very small tag systems for which it might be very hard if not impossible to prove them recursively solvable.

## **4 Discussion. In search of small universal tag systems.**


As was explained in Sec. 2.1, there are three known decidability criteria for tag systems, i.e., _v,_ _l_ **max**
_−_
_v,_ _v_ _l_ **min** and _µ_ . The frontier value for the first two is known, the frontier value for _µ_ is unknown. As
_−_

5This was first noticed by Shearer [24].


64 _On the boundaries of solvability and unsolvability in tag systems_


a consequence, there is a significant gap between the size of the known universal tag systems and the
tag systems known to have a decidable reachability problem. Despite the relatively large size of _µ_ for
the known universal tag systems, there are some clear indications that it might be possible to decrease
_µ_ . The fact that the Collatz problem can be reduced to a tag system in TS(3, 2) is one such indication.
The experimental results from Sec.3, serve as another such indication as they show that very small tag
systems show very complicated behavior.
There are two main approaches to tackle the problem of finding smaller universal tag systems. The first,
more theoretical, approach, is to search for a simulation of a known universal class of computational
systems by a tag system, trying to decrease _µ_ and keeping _v_ and _l_ **max** _l_ **min** relatively small. This is the
_−_
standard approach in the context of finding small universal systems in other models of computability like
e.g. Turing machines. It seems quite probable that this kind of approach will lead to smaller universal
tag systems, since, until now, nobody has really searched for small universal tag systems relative to _µ_ .
A second, more heuristic, approach is to start from a detailed computer analysis of a specific class of tag
systems for which there are indications that it might contain a tag system with a recursively unsolvable
problem. This can be a very fruitful approach, as is e.g. clear from Cook’s proof that cellular automaton
rule 110 is able to simulate any cyclic tag system, which is based on a detailed analysis of the behaviour
of rule 110 [5, 28]. In fact, a detailed computer analysis of one of the periodic words of type 1 in Post’s
tag system, using the table method mentioned in Sec. 2.1, has shown that it might be possible to simulate
the Cocke-Minsky encoding by making use of periods of type 1 (see Sec. 3.2.2) [14]. I.e., the computer analysis shows that one can do certain manipulations on these periodic words which correspond to
several of the kind of operations needed in the Cocke-Minksy scheme, like e.g. halving or doubling the
length of a subword. However, more research is needed here. One of the major problems that still has
to be solved is that one needs to find a way to synchronize every one of the individual operations on the
periodic words.
As is clear from the results discussed in Sec. 2 and 3 both approaches complement each other. For
example, the simulation of the Collatz problem in a very small tag system together with the more experimental results discussed in Sec. 3.2, have provided us with more information on very small classes
of tag systems. Especially in research on very small tag systems like e.g. Post’s tag system a combined
approach seems the most promising.
In recent years there has been some research on non-standard or more general definitions of universality
in the context of cellular automata and Turing machines (see e.g. [5, 29]). By using more general definitions of universality it is possible to lower the boundaries of undecidability for these computational
models. We expect that if it would be possible to prove very small classes of tag systems universal, one
would need a similar more general notion of universality for tag systems. One possibility is to consider
tag systems that cannot halt but always either show unbounded growth or become periodic.

## **References**


[1] Peter R.J. Asveld, _An inefficient representation of the empty word_, Memorandum Informatica 96-14, Depart
ment of Computer Science, University of Twente, Enschede, 1996.

[2] Claudio Baiocchi, _Three_ _small_ _universal_ _Turing_ _machines_, Proc. 3rd International Conference on Machines,

Computations, Universality (Berlin) (Yu. Rogozhin M. Margenstern, ed.), Lecture Notes in Computer Science,
vol. 2055, 2001, pp. 1–10.

[3] John Cocke and Marvin Minsky, _Universality of tag systems with p = 2_, 1963, Artificial Intelligence Project –

RLE and MIT Computation Center, memo 52.


_L. De Mol_ 65


[4], _Universality of tag systems with p = 2_, Journal of the ACM **11** (1964), no. 1, 15–20.

[5] Matthew Cook, _Universality in elementary cellular automata_, Complex Systems **15** (2004), no. 1, 1–40.

[6] Brian Hayes, _Theory and practice:_ _Tag-you’re it_, Computer Language (1986), 21–28.

[7] Maurice Margenstern, _Frontier between decidability and undecidability:_ _A survey_, Theoretical Computer Sci
ence **231** (2000), no. 2, 217–251.

[8] Sergei. J. Maslov, _On_ _E._ _L._ _Post’s_ _‘Tag’_ _problem._ _(russian)_, Trudy Matematicheskogo Instituta imeni V.A.

Steklova (1964b), no. 72, 5–56, English translation in: American Mathematical Society Translations Series 2,
97, 1–14, 1971.

[9] Pascal Michel, _Busy beaver competition and Collatz-like problems_, Archive for Mathematical Logic **32** (1993),

no. 5, 351–367.

[10] Marvin Minsky, _Recursive_ _unsolvability_ _of_ _Post’s_ _problem_ _of_ _tag_ _and_ _other_ _topics_ _in_ _the_ _theory_ _of_ _Turing_

_machines_, Annals of Mathematics **74** (1961), 437–455.

[11], _Size_ _and_ _structure_ _of_ _universal_ _Turing_ _machines_ _using_ _tag_ _systems:_ _a_ _4-symbol_ _7-state_ _machine_,
Proceedings Symposia Pure Mathematics, American Mathematical Society **5** (1962), 229–238.

[12], _Computation. Finite and infinite machines_, Series in Automatic Computation, Prentice Hall, Englewood Cliffs, New Jersey, 1967.

[13] Liesbeth De Mol, _Study_ _of_ _limits_ _of_ _solvability_ _in_ _tag_ _systems_, Machines, Computations, and Universality.

Fifth International Conference, MCU 2007 Orl´eans (Berlin) (J. Durand-Lose and M. Margenstern, eds.), Lecture Notes in Computer Science, vol. 4664, Springer, 2007, pp. 170–181.

[14], _Tracing_ _unsolvability:_ _A_ _historical,_ _mathematical_ _and_ _philosophical_ _analysis_ _with_ _a_ _special_ _focus_
_on tag systems_, Ph.D. thesis, University of Ghent, 2007.

[15], _Tag systems and Collatz-like functions_, Theoretical Computer Science **390** (2008), no. 1, 92–101.

[16] Turlough Neary and Damien Woods, _Four_ _small_ _universal_ _Turing_ _machines_, Fundamenta Informaticae,

91(1):123–144, 2009.

[17], _P-completeness of cellular automaton rule 110_, International Colloquium on Automata Languages
and Programming (ICALP), Lecture Notes in Computer Science, vol. 4051, 2006, pp. 132–143.

[18] David Pager, _The categorization of tag systems in terms of decidability_, Journal of the London Mathematical

Society **2** (1970), no. 2, 473–480.

[19] Emil Leon Post, _Formal_ _reductions_ _of_ _the_ _general_ _combinatorial_ _decision_ _problem_, American Journal of

Mathematics **65** (1943), no. 2, 197–215.

[20], _Absolutely_ _unsolvable_ _problems_ _and_ _relatively_ _undecidable_ _propositions_ _-_ _account_ _of_ _an_ _antici-_
_pation_, The Undecidable. Basic papers on undecidable propositions, unsolvable problems and computable
functions (Martin Davis, ed.), Raven Press, 1965, pp. 340–433.

[21] Tibor R´ado, _On non-computable functions_, The Bell System Technical Journal **41** (1962), no. 3, 877–884.

[22] Yurii Rogozhin, _Seven universal Turing machines (in russian)_, Mat. Issledovaniya **69** (1982), 76–90.

[23] Claude E. Shannon, _A_ _mathematical_ _theory_ _of_ _communication_, Bell System Technical Journal **27** (1948),

379–423 en 623–656.

[24] James B. Shearer, _Periods of strings (letter to the editor)_, American Scientist **86** (1996), 207.

[25] Hao Wang, _Tag systems and lag systems_, Mathematische Annalen **152** (1963a), 65–74.

[26] Shigeru Watanabe, _5-symbol 8-state and 5-symbol 6-state universal Turing machines_, Journal of the ACM **8**

(1961), no. 4, 476–483.

[27], _Periodicity_ _of_ _Post’s_ _normal_ _process_ _of_ _tag_, Mathematical Theory of Automata (Brooklyn, NY)
(Jeremy Fox, ed.), Microwave Research Institute Symposia Series, vol. XII, Polytechnic Press, 1963, pp. 83–
99.

[28] Stephen Wolfram, _A new kind of science_, Wolfram Inc., Champaign, 2002.

[29] Damien Woods and Turlough Neary, _Small_ _semi-weakly_ _universal_ _Turing_ _machines_, Machines, Computa
tions, and Universality. Fifth International Conference, MCU 2007 Orl´eans (J. Durand-Lose and M. Margen

66 _On the boundaries of solvability and unsolvability in tag systems_


stern, eds.), LNCS, vol. 4664, Springer, 2007, pp. 303–315.

[30], _On the time complexity of 2-tag systems and small universal Turing machines_, Proceedings of the
47th Annual IEEE Symposium on Foundations of Computer Science, 2006, pp. 439–448.


