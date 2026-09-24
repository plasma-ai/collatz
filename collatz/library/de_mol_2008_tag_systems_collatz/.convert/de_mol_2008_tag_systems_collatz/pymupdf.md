# **Tag systems and Collatz-like functions**

## Liesbeth De Mol

_Gent_ _University,_ _Centre_ _for_ _Logic_ _and_ _Philosophy_ _of_ _Science,_ _Blandijnberg_ _2,_ _9000_

_Gent,_ _Belgium._


**Abstract**


Tag systems were invented by Emil Leon Post and proven recursively unsolvable by
Marvin Minsky. These production systems have shown very useful in constructing
small universal (Turing complete) systems for several different classes of computational systems, including Turing machines, and are thus important instruments for
studying limits or boundaries of solvability and unsolvability. Although there are
some results on tag systems and their limits of solvability and unsolvability, there
are hardly any that consider _both_ the shift number _v_, as well as the number of
symbols _µ_ . This paper aims to contribute to research on limits of solvability and
unsolvability for tag systems, taking into account these two parameters. The main
result is the reduction of the 3 _n_ + 1-problem to a surprisingly small tag system. It
indicates that the present unsolvability line - defined in terms of _µ_ and _v_ - for tag
systems might be significantly decreased.


_Key_ _words:_ Tag Systems, limits of solvability and unsolvability, universality,
3 _n_ + 1-problem, Collatz-like functions


_Email_ _address:_ `elizabeth.demol@ugent.be` (Liesbeth De Mol).


_Preprint_ _submitted_ _to_ _Theoretical_ _Computer_ _Science_ _22nd_ _October_ _2007_


**1** **Introduction**


Already in 1921 Emil Leon Post proved the unsolvability of certain decision
problems, rooted in what Martin Davis has called Post’s thesis [7][8]. In 1943
a paper appeared by Post that summarizes the main results from this earlier
research [34], but it was only in 1965 that Martin Davis posthumously published a manuscript by Post describing these earlier results in more detail [35].
As was argued in [27], basic to these results was Post’s construction of tag systems. After nine months of research, trying to prove the recursive solvability
of these systems, he concluded for a reversal of his entire program. He was now
convinced that there might exist unsolvable decision problems in mathematics and logic. Since he never wanted to work on tag systems again, he never
proved them unsolvable. In the end it was Marvin Minsky who proved that tag
systems are indeed recursively unsolvable, as Post suspected, by proving that
any Turing machine can be simulated by a tag system with a shift number
_v_ = 6 [23].


_1.1_ _A_ _short_ _introduction_ _to_ _tag_ _systems_


A tag system consists of a finite alphabet Σ = _{a_ 0 _, a_ 1 _, ..., aµ−_ 1 _}_ of _µ_ symbols,
a shift number _v_ _∈_ N and a finite set of _µ_ words defined over the alphabet,
including the empty word _ϵ_ . Each of these words corresponds with one of the
letters from the alphabet as follows:


_a_ 0 _→_ _a_ 0 _,_ 1 _a_ 0 _,_ 2 _...a_ 0 _,n_ 0


_a_ 1 _→_ _a_ 1 _,_ 1 _a_ 1 _,_ 2 _...a_ 1 _,n_ 1


_..._ _..._ _..._


_aµ−_ 1 _→_ _aµ−_ 1 _,_ 1 _aµ−_ 1 _,_ 2 _...aµ−_ 1 _,nµ−_ 1


where each _ai,j_ _∈_ Σ _,_ 0 _≤_ _i < µ_ . Now, given an initial word _A_ 0, the tag system
tags the word associated with the leftmost letter of _A_ 0 at the end of _A_ 0, and
deletes its first _v_ symbols. This process is iterated until the tag system halts,
i.e. produces a word _Ai_, after _i_ iterations, having a length smaller than _v_ . If
this does not happen the tag system can become periodic or show divergent
behaviour.
To give an example, consider the case where _v_ = 3, 0 _→_ 00, 1 _→_ 1101, with


2


_A_ 0 = 10111011101000000. We then get:


**101** 11011101000000


**110** 111010000001101


**111** 0100000011011101


**010** 00000110111011101


**000** 0011011101110100


**001** 101110111010000


**101** 11011101000000


The word _A_ 0 is reproduced after 6 steps, thus leading to the production of a
period of length 6.
As simple as the definition of a tag system might be, they are very hard to
study, and until now not very much is really known about these systems.
Even the class of tag systems with _µ_ = 2 _, v_ _>_ 2 is still not known to be recursively solvable or unsolvable. Indeed, the seemingly simple example mentioned
above, first described by Post [35],[34], is still an open problem. Watanabe [40]
studied this one specific case, trying to get a more formal grip on the periodic
behaviour of this tag system. Although Watanabe’s paper is very interesting,
it contains rather fundamental errors. These lead to a wrong deduction of
only three possible basic periodic structures for this tag system, while it can
be proven that there are at least six. For more details, the reader is referred
to [30]. Besides Watanabe, Minsky and Brian Hayes did some research on this
one tag system (See for example [10], [11], [26]) again without any definite
results concerning the solvability of this tag system.


_1.2_ _Results_ _on_ _limits_ _of_ _solvability_ _and_ _unsolvability_ _in_ _tag_ _systems_


Despite the fact that tag systems have not been that well-studied as e.g. Turing
machines, there are some significant results concerning their limits of solvability and unsolvability, i.e., results that help to determine largest recursively
solvable and smallest universal (Turing complete) classes of tag systems.
In his posthumously published paper [35], Post mentions that the halting and
reachability problem for the class of tag systems with _v_ = 1 or _µ_ = 1 are
trivially solvable. He furthermore notes that he completely solved these two
decision problems for the case with _µ_ = _v_ = 2, and considered this proof as the
major result from his Procter fellowship in Princeton (1920–1921). The proofs
however were never published. Wang [39] provided the proof for the case with


3


_v_ = 1. We were able to find such a proof for the class _µ_ = _v_ = 2, involving
the application of a combinatorial kind of method applied to a rather large
number of different subcases [28], [29]. Cocke and Minsky proved that any
Turing machine can be simulated by a tag system for which _v_ = 2 (See [2],

[24], [25]), improving the result by Minsky [23]. Maslov generalized this result
and proved that for any _v_ _>_ 1 there exists at least one tag system with an
unsolvable decision problem and, independent of Wang, furthermore proved
that any tag system for which _v_ = 1 is recursively solvable [20].
Both _µ_ and _v_ can thus be regarded as _decidability_ _criteria_ [18] for tag systems, since their recursive solvability depends on the size of these parameters.
Another such criterion for tag systems is the length of the words. Let _lmin_
denote the length of the smallest word of a tag system and _lmax_ the length
of the lengthiest word. Wang proved that any tag system for which _lmin_ _≥_ _v_
or _lmax_ _≤_ _v_, has a solvable halting and reachability problem [39]. It should
be added here that Maslov proved that the tag systems with an unsolvable
decision problem that can be constructed using his method, for each _v_ _>_ 1
all satisfy the following condition: _lmin_ = _v −_ 1, _lmax_ = _v_ + 1 [20]. Taking into
account Wang’s result, he describes this condition as a kind of minimal condition for unsolvability in tag systems. This result was independently proven
by Wang for a tag system with _v_ = 2 [39].
As is clear from the previous, except by Post, the number of symbols _µ_ of a
tag system determining the number of words and thus production rules, has
hardly been taken into account in the existing literature on tag systems. The
role of _µ_ however should not be underestimated. Its value not only determines
the number of production rules for a given tag system, but also marks the
difference between recursively solvable and unsolvable classes. In this respect,
we would like to propose the following definition of a measure for the size of
tag systems, including _µ_ :


**Definition** **1.1** _The_ _size_ _of_ _a_ _tag_ _system_ _is_ _defined_ _as_ _the_ _product_ _of_ _µ_ _and_
_v,_ _where_ _TS(µ, v)_ _denotes_ _the_ _class_ _of_ _tag_ _systems_ _with_ _µ_ _symbols_ _and_ _a_ _shift-_
_number_ _v._


The length of the words is not taken into account, since the decidability criterion with respect to _lmin_ and _lmax_ is defined relative to _v_ .
Besides the existing results on the limits of solvability and unsolvability in tag
systems, there are also several basic results that (directly or indirectly) use tag
systems to construct smallest universal systems. For example, all the smallest
known universal (Turing complete) Turing machines are (efficient) simulators
of either tag systems [1], [14], [23], [37], [38] or bi-tag systems, a variant of
tag systems [32], [33]. An up-to-date overview of the present situation of the
boundaries of solvability and unsolvability in Turing machines can be found


4


in [32] (See Sec. 3 for more details). [1] Tag systems have also been used in
the context of cellular automata. Matthew Cook’s proof [5] of the fact that
the cellular automaton rule 110 is weakly universal is indirectly based on the
simulation of tag systems, through simulation of cyclic tag systems. (Weak
universality here means that the cellular automaton starts from an infinite,
ultimately periodic configuration. See for example [19].) On the basis of this
result, he was able to construct very small weakly universal Turing machines.
Another class of examples of small universal systems simulating tag systems
are circular Post machines [13].
Given on the one hand, this significance of tag systems in the general research
context of constructing small universal systems, and, on the other hand, their
formal simplicity, it is considered interesting to study the boundaries of solvability and unsolvability in tag systems. However, because the number of symbols _µ_ has hardly been taken into account since Post studied these systems,
there are not much results in this context that consider _both_ _µ_ and _v_ . As a
consequence the smallest universal tag systems known are still quite large,
leaving a huge gap between the known solvable classes of tag systems and the
universal classes (See Sec. 3 for a more detailed discussion).
In the present paper (Sec. 2.1) we will show that the 3 _n_ + 1-problem can be
reduced to a surprisingly small tag system from the class TS(3,2). This result
shows that a proof of the recursive solvability of TS(3,2) depends on the famous 3 _n_ + 1-problem. [2] We will furthermore give an alternative proof of the
recursive unsolvability of tag systems, by providing a method for reducing any
Collatz-like function to a tag system (Sec. 2.2). In section 3 we will discuss
the main result of this paper in the context of the boundaries of solvability
and unsolvability in tag systems, as compared to similar results for Turing
machines.


**2** **A** **simple,** **efficient** **encoding** **of** **Collatz-like** **functions** **in** **tag** **sys-**
**tems**


Let _C_ : N _→_ N be defined by:



_C_ ( _n_ ) =











_n_ if n is even
2


3 _n_ + 1 if n is odd



1 The fact that the known small universal Turing machines simulating tag systems
are efficient simulators of Turing machines, is due to Thurlough Neary and Damien
Woods [31].
2 It should be noted that Brian Hayes already mentioned the possible connection
between the 3 _n_ + 1-problem and tag systems [10].


5


The 3 _n_ + 1-problem is the problem to determine for any _n ∈_ N, whether _C_ ( _n_ )
will end in a loop _C_ (4) = 2 _, C_ (2) = 1 _, C_ (1) = 4, after a finite number of
iterates.
The well-known 3 _n_ + 1-problem is one of those problems from number theory for which the statement of the problem is as simple as the problem is
intractable. A survey on the 3 _n_ + 1 problem can be found in [15], [16], where

[16] is a more recent and seriously extended version of [15]. An annotated
bibliography can be found via Arxiv [17]. Although the general consensus is
that _C_ ( _n_ ) will always end in the same loop after a finite number of iterates
for arbitrary _n_, no proof has yet been found. A nice illustration of the difficulties involved with the 3 _n_ + 1-problem is given by the following quote by
Kakutani: [3]


For about a month everybody at Yale worked on it, with no result. A similar
phenomenon happened when I mentioned it at the University of Chicago.
A joke was made that this problem was part of a conspiracy to slow down
mathematical research in the U.S.


In [22] Pascal Michel considers generalized functions of _C_, called Collatz-like
functions and proved that some of these functions can be reduced to Turing
machines in between the known solvable and universal classes. These functions
are based on the following equivalent form of the 3 _n_ + 1-function:


_C_ _[′]_ (2 _m_ ) = _m,_


_C_ _[′]_ (2 _m_ + 1) = 3 _m_ + 2 _._


Given integers _d_ _≥_ 2; _a_ 0 _, a_ 1 _, ..., ad−_ 1; _r_ 0 _, r_ 1 _, ..., rd−_ 1; _x_ _∈_ N a Collatz-like function is defined as follows: [4]



_m_ 0 If _n ≡_ 0 mod _d_


_m_ 1 If _n ≡_ 1 mod _d_
...


_md−_ 1 If _n ≡_ ( _d −_ 1) mod _d_



_G_ ( _n_ ) =










where _mi_ is either undefined or denotes an operation of the following form:


_ai_ ( _n −_ _i_ )

+ _ri_
_d_


3 Quoted in [16] from a private conversation dated 1981, Kakutani describing what
happened after he circulated the problem around 1960
4 It should be noted that Michel further extends these functions to functions of
pairs of integers.


6


Similar generalizations were already considered by Conway [3] in 1972. He
proved that these generalizations lead to Collatz-like problems which are generally unsolvable. I.e. he proved that there exists no method to decide whether
a Collatz-like function _G_, when applied to a number _n_, will produce 1 after a
finite number of iterates by proving that any register machine can be simulated
by such a function. About 15 years later, Conway developed a simple universal programming language called Fractran [4], for doing arithmetic, its syntax
being based on the methods he used in 1972. He furthermore constructed a
universal fraction game, called the Polygame, on the basis of which one can
rather easily construct a universal Collatz-like function. In [12], Ka˘s˘c´ak gives
an explicit construction of a universal _one-state_ _linear_ _operator_ _algorithm_, involving a generalization of the Collatz-problem similar to Michel’s, with a
small modulus, equal to 396.


_2.1_ _Reduction_ _of_ _the_ 3 _n_ + 1 _-function_ _in_ _tag_ _systems_


In this section we will prove the following theorem:


**Theorem** **2.1** _The_ _function_ _C_ ( _n_ ) _is_ _reducible_ _to_ _a_ _tag_ _system_ _TC_ _with_ _µ_ = 3 _,_
_v_ = 2 _._


_◦_

Let _A_ _[i]_ denote a string _A_ repeated _i_ times, _A_ _→_ _B_ is the string _B_ produced

from _A_, after all the letters from _A_ have been erased. Let Σ = _{α, c, y}_ and
_n ∈_ N. Then, each iteration of _C_ ( _n_ ) corresponds to the production of a string
_α_ _[C]_ [(] _[n]_ [)] from a string _α_ _[n]_ in _TC_ . The production rules are:


_α_ _→_ _cy_


_c_ _→_ _α_


_y_ _→_ _ααα_



Now, if _n_ is of the form 2 _m_, _TC_ produces _α_


_◦_ _n_
_α_ _[n]_ _→_ ( _cy_ ) 2



_n_
2 from _α_ _[n]_ :



( _cy_ )



_n_ _◦_ _n_
2 _→_ _α_ 2




_[n][−]_ [1]
If _n_ is of the form 2 _m_ + 1, _TC_ produces _α_ [3(] 2 [)+2] (= _α_ [3] _[m]_ [+2] ) from _α_ _[n]_ :


_◦_ _n−_ 1
_α_ _[n]_ _→_ _y_ ( _cy_ ) 2



_y_ ( _cy_ )



_n−_ 2 1 _→◦_ _α_ 3( _[n][−]_ 2 [1] [)+2]



7


This encoding allows for efficient simulation of _C_ ( _n_ ) for any _n_ . If _n_ is even,
_CT_ needs _n_ iterations, with _n_ uneven, _n_ + 1, to simulate one iteration of
_C_ ( _n_ ). The reason for the simplicity of this encoding is that _C_ ( _n_ ) relies on
modulo operations, while tag systems themselves can be regarded as some
kind of modulo systems. Indeed, the encoding is based on this one feature of

_◦_

tag systems. Consider a string _A_ of length _|A|_, and let _A_ _→_ _B_ . Clearly, the




_◦_

tag systems. Consider a string _A_ of length _|A|_, and let _A_ _→_ _B_ . Clearly, the

length of _B_ depends on _|A|_ mod _v_, in that the “original” length of _B_ (the
addition of the lengths of the words produced from _A_ ) will be decreased with
the additive complement of _|A|_ mod _v_ (the additive complement of _b_ mod _v_
is defined as _−b_ mod _v_ evaluated to its least positive remainder, 0 included)
In this respect, _|A|_ mod _v_ determines what sequence of letters in _B_ will and
will not be scanned by the tag system. This feature is not only basic to our
encoding, but is also the main ingredient in Minsky’s and Cocke’s proof of the
universality of tag systems with _v_ = 2 (See Sec. 1.1). To return to our encoding

_◦_ _n_ _n_

of _C_ in _TC_, if _|α_ _[n]_ _|_ is even, _|α_ _[n]_ _|_ _→_ ( _cy_ ) 2, with _|_ ( _cy_ ) 2 _|_ mod _v_ = 0, guaranteeing




_◦_ _n_ _n_

of _C_ in _TC_, if _|α_ _[n]_ _|_ is even, _|α_ _[n]_ _|_ _→_ ( _cy_ ) 2, with _|_ ( _cy_ ) 2 _|_ mod _v_ = 0, guaranteeing

_n_

that only the letter _c_ will be scanned in _B_ . Similarly, since _|_ ( _cy_ ) 2 _|_ is even, no



_n_

that only the letter _c_ will be scanned in _B_ . Similarly, since _|_ ( _cy_ ) 2 _|_ is even, no

_n_ _n_

letter from _α_ 2 will have been erased after all the letters of _|_ ( _cy_ ) 2 _|_ have been



_n_ _n_

letter from _α_ 2 will have been erased after all the letters of _|_ ( _cy_ ) 2 _|_ have been

_◦_

erased. In case _|α_ _[n]_ _|_ is uneven, _|α_ _[n]_ _|_ _→_ _B_, with _|B|_ mod _v_ = 1, the first leading




_◦_

erased. In case _|α_ _[n]_ _|_ is uneven, _|α_ _[n]_ _|_ _→_ _B_, with _|B|_ mod _v_ = 1, the first leading

_c_ being erased when the last _α_ in _α_ _[n]_ has been scanned. As a result, the tag
system will scan the sequence of letters _y_ . Although, taking together all the

_[n][−]_ [1] _n−_ 1
_y_ ’s results in _α_ [3(] 2 [)+3], the oddness of _y_ ( _cy_ ) 2 guarantees that the leading _α_




_[−]_ [1] _n−_ 1

2 [)+3], the oddness of _y_ ( _cy_ ) 2



_y_ ’s results in _α_ 2, the oddness of _y_ ( _cy_ ) 2 guarantees that the leading _α_

will be erased after the last _y_ has been scanned, thus leading to the desired
result.
It should be noted here that _TC_ satisfies the minimal condition discussed by
Maslov (Sec. 1.1). Indeed, _lmin_ = _v −_ 1 and _lmax_ = _v_ + 1.
Furthermore, the problem to decide for any _n_, whether _Cn_ will ever lead to
1 after a finite number of iterations, reduces to the question of whether _TC_
will ever produce _α_ . In other words, the 3 _n_ + 1-problem can be reduced to a
reachability problem for _TC_ .



_2.2_ _Generalization_ _of_ _the_ _method_ _to_ _arbitrary_ _Collatz-like_ _functions_


By generalizing and slightly changing the encoding from the previous section,
we were able to prove the following theorem:


**Theorem** **2.2** _Given_ _an_ _arbitrary_ _Collatz-like_ _function_ _G_ ( _n_ ) _,_ _with_ _modulus_
_d._ _Then,_ _there_ _is_ _always_ _a_ _tag_ _system_ _TG_ _with_ _v_ = _d, µ_ _≤_ 2 _d_ + 3 _,_ Σ =
_{h, α, α_ 0 _, β_ 0 _, β_ 1 _, ..., βd−_ 1 _, b_ 0 _, b_ 1 _, ..., bd−_ 1 _}_ _that_ _simulates_ _G_ ( _n_ ) _for_ _any_ _n._


Note that _µ_ and _v_ are completely determined by the modulus. The symbol
_h_ functions as a kind of halting symbol, used for those cases when _G_ ( _n_ ),
_n_ = _dm_ + _i_, 0 _≤_ _i < d_, is undefined for _i_ . It is also important to note that the
encoding of the present section needs the extra symbols _α_ 0 _, β_ 0 _, β_ 1 _, ..., βd−_ 1.


8


Each iteration of _G_ over a number _n_ corresponds to the production of a string
_α_ 0 _α_ _[G]_ [(] _[n]_ [)] from a string _α_ 0 _α_ _[n]_ . The production rules for _α_ 0 _, α_ are:


_α_ 0 _→_ _βd−_ 1 _βd−_ 2 _...β_ 0


_α_ _→_ _bd−_ 1 _bd−_ 2 _...b_ 0


If _G_ ( _n_ ) is defined, with _n_ = _dm_ + _i_, 0 _≤_ _i < d_, the production rules for _βi_ and
_bi_ are :


_βi_ _→_ ( _α_ ) _[j]_ _α_ 0( _α_ ) _[r][i]_


_bi_ _→_ ( _α_ ) _[a][i]_


where _j_ is the additive complement of ( _i_ +1) relative to _d_ [i _._ e _._ : _−_ ( _i_ +1) mod _d_
evaluated to its least positive remainder ], with _i_ = _n_ mod _d_ .
If _G_ ( _n_ ) is undefined, _n_ = _dm_ + _i_, 0 _≤_ _i_ _<_ _d_, the production rules for _βi_ and
_bi_ are:


_βi_ _→_ _h_


_bi_ _→_ _h_


The production rule for _h_ is:


_h →_ _ϵ_


Now, applying the production rules of _TG_ to a given string _α_ 0 _α_ _[n]_, in case _G_ ( _n_ )
is defined, we get:


_◦_ _n−i_
_α_ 0 _α_ _[n]_ _→_ _βiβi−_ 1 _...β_ 0( _bd−_ 1 _bd−_ 2 _...b_ 0) _d_ (1)



Note, that we again use the property, mentioned in Sec. 2.1, that the length

_◦_

of a string _B_ produced from a string _A_, through _→_, is completely determined




_◦_

of a string _B_ produced from a string _A_, through _→_, is completely determined

through _|A|_ mod _v_, i.e. if the additive complement _c_ of _|A|_ mod _v_ _>_ 0, then
the first _c_ letters of the first word(s) produced from _A_ will be erased, when
the last letter of _A_ has been scanned. Note that it is because the number of
letters erased is equal to _c_, that the order of the indices of the letters in the
words produced from _α_ 0 _, α, βi, bi,_ 0 _≤_ _i_ _<_ _d_ is reversed, thus being able to
keep track of the remainder. Furthermore, by adding the extra symbol _α_ 0, the
rules assure that _bd−_ 1 _bd−_ 2 _...b_ 0 will be repeated _m_ = _[n][−][i]_ times.



times.
_d_



9


After the application of one iteration on the string produced in (1), _TG_ produces:



_n−i_

_bibi−_ 1 _...b_ 0( _bd−_ 1 _bd−_ 2 _...b_ 0) _d_ _[−]_ [1] ( _α_ ) _[j]_ _α_ 0( _α_ ) _[r][i]_ (2)


From (2), _TG_ produces



_bibi−_ 1 _...b_ 0( _α_ ) _[j]_

- �� _d_




_[n][−][i]_
_α_ 0( _α_ ) _[a][i]_ [(] _d_ _[−]_ [1][)][+] _[r][i]_ (3)



after (n-i)/d - 1 iterations. As is clear, the symbol _βi_ produced through _α_ 0 is
used to assure the tag system will start scanning _α_ 0 after one iteration of _G_
has been completed, through the addition of _j_ times _α_, since


_i_ + 1 + _j_ = _d._


Furthermore, _βi_ is used to add _ri_ if _G_ ( _n_ ) is defined and _ri_ _>_ 0. The letter
_bi_ is used to perform the multiplication of _m_ with _ai_, since _bi_ is repeated
_m_ = ( _n −_ _i_ ) _/d_ times.
From (3) _TG_ finally produces:


_α_ 0( _α_ ) _[a][i ][n]_ _d_ _[−][i]_ [+] _[r][i]_ (4)


after one more iteration.
If we apply the production rules to a string _α_ 0 _α_ _[n]_, in the case _G_ ( _n_ ) is undefined,
the production given in (1) remains unchanged. Then



_d_ [+1] (5)



_βiβi−_ 1 _...β_ 0( _bd−_ 1 _bd−_ 2 _...b_ 0)


From (5) we finally get:



_n−i_



_−i_ _◦_ _n−_ 1

_d_ _→_ _h_ _d_



_h_



_n−_ 1 _◦_

_d_ [+1] _→_ _ϵ_ (6)



leading the tag system to a halt.
As is clear, the encoding of Collatz-like functions into tag systems is very
straightforward, the input _n_ for _G_ being directly encoded as a string of length
_n_ + 1. As was the case for the reduction of the 3 _n_ + 1-problem, the simulation
of Collatz-like functions is efficient, where one iteration of _G_ ( _n_ ) maximally
takes 2( _⌊n/d⌋_ + 1) iterations in _TG_ .
Given the fact that Collatz-like functions are recursively unsolvable, as was


10


proven by Conway, the reduction of the present section serves as an alternative proof of the recursive unsolvability of tag systems. The unsolvable decision problem to determine for any Collatz-like function _G_ and any integer
_n_, whether it will ever produce the number 1 after a finite number of steps,
reduces to the reachability problem to determine for any tag system _TG_ and
any integer _n_ whether it will ever produce the string _α_ 0 _α_ when started with
initial condition _α_ 0 _α_ _[n]_ .
In comparing the encoding of the present section with that from Sec. 2.1, it
is clear that the encoding of the present section leads to the simulation of the
3 _n_ +1-problem in a larger tag system, with _µ_ = 6. This is due to the use of the
symbol _α_ 0. One might thus wonder whether there is a condition under which a
tag system _TG_, encoding a function _G_ ( _n_ ) using _α_ 0, can be reduced to a smaller
tag system _T_ _[′]_ [,] [without] _[α]_ [0][.][ 5] [The] [following] [theorem] [gives] [such] [a] [condition] [as]



tag system _TG_ _[′]_ [,] [without] _[α]_ [0][.][ 5] [The] [following] [theorem] [gives] [such] [a] [condition] [as]

well as the production rules of _T_ _[′]_ [,] [which] [are] [based] [on] [the] [encoding] [of] [the]



well as the production rules of _TG_ [,] [which] [are] [based] [on] [the] [encoding] [of] [the]

3 _n_ + 1-problem from Sec. 2.1 in _TC_ .



**Theorem** **2.3** _Given_ _a_ _Collatz-like_ _function_ _G_ ( _n_ ) _with_ _modulus_ _d,_ _where_ _for_
_each_ _n,_ _G_ ( _n_ ) _either_ _undefined_ _or_ _equal_ _to_ _[a][i]_ [(] _[n][−][i]_ [)] + _ri,_ _i_ = 0 _,_ 1 _, ..., d −_ 1 _._ _Then_



_each_ _n,_ _G_ ( _n_ ) _either_ _undefined_ _or_ _equal_ _to_ _[i]_ _d_ + _ri,_ _i_ = 0 _,_ 1 _, ..., d −_ 1 _._ _Then_

_G_ ( _n_ ) _can_ _always_ _be_ _reduced_ _to_ _a_ _tag_ _system_ _T_ _[′]_ _[with]_ _[v]_ [=] _[d, µ]_ _[≤]_ [2 +] _[ d,]_ [Σ] [=]



_G_ ( _n_ ) _can_ _always_ _be_ _reduced_ _to_ _a_ _tag_ _system_ _TG_ _[′]_ _[with]_ _[v]_ [=] _[d, µ]_ _[≤]_ [2 +] _[ d,]_ [Σ] [=]

_{h, α, b_ 0 _, b_ 1 _, ..., bd−_ 1 _}_ _iff._ _for_ _every_ _G_ ( _n_ ) _defined,_ _i < ai,_ _if_ _i >_ 0 _,_ _ri_ = _ai −_ _i,_ _if_
_i_ = 0 _, ri_ = 0 _,_ _where_ _i_ _is_ _the_ _additive_ _complement_ _of_ _i._ _For_ _each_ _G_ ( _n_ ) _defined,_
_the production rules of T_ _[′]_ _[are:][ α][ →]_ _[b]_ [0] _[b][d][−]_ [1] _[..b]_ [2] _[b]_ [1][;] _[ b][i]_ _[→]_ _[α][a][i][. For][ G]_ [(] _[n]_ [)] _[ undefined,]_



_the production rules of TG_ _[′]_ _[are:][ α][ →]_ _[b]_ [0] _[b][d][−]_ [1] _[..b]_ [2] _[b]_ [1][;] _[ b][i]_ _[→]_ _[α][a][i][. For][ G]_ [(] _[n]_ [)] _[ undefined,]_

_the_ _production_ _rules_ _are_ _bi_ _→_ _h;_ _h →_ _ϵ_



The details of the proof are left to the reader.


**3** **Discussion:** **Collatz-like** **functions** **and** **limits** **of** **unsolvability.**


It is a well-known fact that presently there exists a gap between classes of
Turing machines that are known to be recursively solvable and classes which
are not, because they have been proven universal (Turing complete). As was
mentioned in Sec. 1.2, we are confronted with the same problem in the context
of tag systems. However, the gap between the solvable classes and those that
contain a universal tag system, is relatively large as compared to that for Turing machines. The smallest universal tag systems known are those that can
be constructed through the Cocke-Minsky scheme. This scheme was provided
to prove the recursive unsolvability of the class of tag systems with _v_ = 2,
improving the result from [23], but did not take into account the number of
symbols _µ_ . As a result, the universal tag systems that can be constructed
through this scheme are still quite large: for any Turing machine with 2 symbols and _m_ states, one needs a tag system with _v_ = 2 and _µ_ = 32 _m_ . As


5 I am indebted to Pascal Michel for pointing out this problem to me.


11


20

19

18

17

16

15

14

13

12

11

10

9

8

7

6

5

4

3

2

1


0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20


States


Figure 1. Limits of solvability and unsolvability in Turing machines. A full line
denotes the solvability line, the dotted line the current 3 _n_ + 1-line, and the dashed
line is the current unsolvability line.


a consequence, the tag system that can be constructed using this scheme in
order to simulate the smallest 2-symbol universal Turing machine (which has
18 states) is in the class TS(576, 2).
Reducing the 3 _n_ + 1 problem to a class in between the known recursively
solvable and unsolvable classes, provides us with new information about such
classes. It shows that a proof of the solvability of these classes depends on
the 3 _n_ + 1-problem. This implies that proving these classes recursively solvable will be very hard. Such reductions were done for Turing machines by
Baiocchi (mentioned in [18]), Margenstern [18] and Michel [21]. Michel also
reduced several other Collatz-like problems to different Turing machines [22].
Margenstern calls the line formed in the state-symbol diagram by those machines to which the 3 _n_ + 1-problem can be reduced, the present 3 _n_ + 1-line,
and conjectured that all points on the 3 _n_ + 1-line contain a machine with an
undecidable halting problem or an undecidable reachability problem or an undecidable modified reachability problem (a conjecture that assumes of course
nothing about the status of the 3 _n_ + 1-problem).
In Fig. 1 a summary is given of the known boundaries of solvability and unsolvability in Turing machines, including the 3 _n_ + 1-line. Fig. 2 gives an overview
of the present situation of the boundaries of solvability and unsolvability in
tag systems.

From Fig. 2 it is clear that the gap between the solvable class TS(2, 2) and
the universal class TS(576, 2) is significantly larger as compared to that for
Turing machines. The reduction of the Collatz problem to a small tag system
in the class TS(3,2) – which has only one symbol more than the class TS(2, 2)

- however shows that already on this low level one is confronted with problems
related to an intricate problem of number theory. It will thus be very difficult
to prove this class recursively solvable. As is furthermore clear from Figs. 1


12


20

19

18

17

16

15

14

13

12

11

10

9

8

7

6

5

4

3

2

1





Symbols _µ_


Figure 2. Limits of solvability and unsolvability in Turing machines. A full line
denotes the solvability line, the dotted line the current 3 _n_ + 1-line, and the dashed
line is the current unsolvability line. T1 is the tag system that was given as an
example by Post.


and 2, the present 3 _n_ + 1-line in tag systems is lower than that for Turing
machines. Indeed, whereas the class of tag systems TS(3, 2) contains _TC_, the
class of Turing machines TM(3, 2) is known to have a recursively solvable
halting problem. This, together with the relatively small distance between the
3 _n_ +1- and universality line in Turing machines, suggests that the present unsolvability line in tag systems might be seriously decreased. The intractability
of the very simple tag system in the class TS(2, 3) as encountered by several
researchers - including Post - only adds strength to this idea.
Of course, one should be very careful in drawing conclusions on the basis
of a direct comparison between symbol-state complexity for Turing machines
and symbol-shift complexity for tag systems. The small distance between the
present universality- and 3 _n_ +1-line in Turing machines together with the fact
that the 3 _n_ +1-line in tag systems is lower than that for Turing machines, does
not necessarily imply that the distance between the universality- and 3 _n_ + 1line in tag systems should be of a scale similar to that for Turing machines. [6]

Notwithstanding this problem, in the light of the present reduction, it seems
quite improbable that the distance between the present 3 _n_ + 1- and unsolvability line in tag systems could not be seriously decreased. In fact, following
Margenstern, we would like to propose the following conjecture:


**Conjecture** **1** _There_ _exists_ _at_ _least_ _one_ _tag_ _system_ _with_ _an_ _unsolvable_ _halting_
_problem_ _or_ _an_ _unsolvable_ _reachability_ _problem_ _in_ _every_ _set_ _of_ _tag_ _systems_ _for_
_which_ _µ >_ 2 _, v_ = 2


6 We are indebted to an anonymous referee for pointing out this problem to us.


13


As is the case for Margenstern’s conjecture, this conjecture of course does not
assume anything about the status of the 3 _n_ + 1-problem itself.
To conclude, the reduction of the 3 _n_ + 1-problem to a tag system in the class
TS(3, 2) shows that proving the recursive solvability for tag systems in this
class, i.e., to improve the result from [28] by increasing _µ_, will be very difficult.
The reduction furthermore indicates that the present unsolvability line in tag
systems might be considerably decreased.
It is suggested here that, given, on the one hand, the intensive use of tag
systems in the research context of searching for small universal systems, and,
on the other hand, their formal simplicity, they are interesting systems to be
studied for themselves. There are several interesting open problems connected
to tag systems, one of them being the search for smaller universal tag systems.
Indeed, if the conjecture made here turns out to be true, one might perhaps
find one of the simplest universal systems known. But, especially in connecting
tag systems to number theory, [7] as was done in this paper, research on these
systems seems promising.


**References**


[1] Claudio Baiocchi, _Three_ _small_ _universal_ _Turing_ _machines_, Machines,
Computations and Universality MCU 2001 (M. Margenstern and Yu. Rogozhin,
eds.), Lecture notes in Computer Science, vol. 2055, 2001, pp. 1–10.


[2] John Cocke and Marvin Minsky, _Universality_ _of_ _tag_ _systems_ _with_ _p_ _=_ _2_, 1963,

Artificial Intelligence Project   - RLE and MIT Computation Center, memo 52.


[3] John H. Conway, _Unpredictable_ _iterations_, Proceedings of the 1972 Number

Theory conference, 1972, pp. 49–52.


[4], _Fractran-_ _a_ _simple_ _universal_ _computing_ _language_ _for_ _arithmetic_, Open
Problems in Communication and Computation (New York) (T.M. Coper and
B. Gopinath, eds.), Springer Verlag, 1987, pp. 3–27.


[5] Matthew Cook, _Universality in elementary cellular automata_, Complex Systems

**15** (2004), no. 1, 1–40.


[6] Martin Davis, _The_ _undecidable._ _Basic_ _papers_ _on_ _undecidable_ _propositions,_

_unsolvable_ _problems_ _and_ _computable_ _functions_, Raven Press, New York, 1965,
Corrected republication (2004), Dover publications, New York.


[7], _Why_ _G¨odel_ _didn’t_ _have_ _Church’s_ _thesis_, Information and Control **54**
(1982), 3–24.


[8], _Emil_ _L._ _Post._ _His_ _life_ _and_ _work._, Solvability, Provability, Definability:
The collected works of Emil L. Post [36], 1994, pp. xi–xviii.


7 A relation already pointed out by Post [35].


14


[9] Jeremy Fox (ed.), _Mathematical_ _theory_ _of_ _automata_, Microwave Research

Institute Symposia Series, vol. XII, Brooklyn, NY, Polytechnic Press, 1963.


[10] Brian Hayes, _Theory_ _and_ _practice:_ _Tag-you’re_ _it_, Computer Language (1986),

21–28.


[11], _A_ _question_ _of_ _numbers_, American Scientist **84** (1996), 10–14, Available
at:
http://www.americanscientist.org/amsci/issues/Comsci96/compsci96-01.html.


[12] F. Ka˘s˘c´ak, _Small_ _universal_ _one-state_ _linear_ _operator_ _algorithm_, Mathematical

foundations of Comuter Science (L.M. Havel and V. Koubek, eds.), Lecture
notes in Computer Science, vol. 629, 1992, pp. 327–335.


[13] M. Kudlek and Yurii Rogozhin, _New_ _small_ _universal_ _circular_ _Post_ _machines_,

Proceedings of the 13th International Symposium on Fundamentals of
Computation Theory, Riga, Latvia, August 22-24, 2001, Lecture notes in
computer science, vol. 2138, 2001, pp. 217–226.


[14], _A_ _universal_ _Turing_ _machine_ _with_ _3_ _states_ _and_ _9_ _symbols_, Proc. 5th
International Conference on Developments in Language Theory (G. Rozenberg
W. Kuich and A. Salomaa, eds.), Lectore Notes in Computer Science, vol. 2295,
2002, pp. 311–318.


[15] Jeffrey C. Lagarias, _The_ _3x_ _+_ _1_ _problem_ _and_ _its_ _generalizations_,
American Mathematical Monthly **92** (1985), no. XX, 3–23, Available at:
http://www.cecm.sfu.ca/organics/papers/lagarias/paper/html/paper.html.


[16], _The_ _3x+1_ _problem_
_and_ _its_ _generalisations_, Organic Mathematics. Proceedings Workshop Simon
Fraser University, Burnaby (Providence) (J. Borwein et al., ed.), AMS, 1995,
Available at http://www.cecm.sfu.ca/organics/papers/lagarias.


[17], _The_ _3x_ _+_ _1_ _problem:_ _An_ _annotated_ _bibliography_ _(1963–2000)_, 2006,
Available at: http://arxiv.org/PS-cache/math/pdf/0608/0608208.pdf.


[18] Maurice Margenstern, _Frontier_ _between_ _decidability_ _and_ _undecidability:_ _A_

_survey_, Theoretical Computer Science **231** (2000), no. 2, 217–251.


[19], _An_ _Algorithm_ _for_ _Buiding_ _Inrinsically_ _Universal_ _Automata_ _in_
_Hyperbolic_ _Spaces_, Proceedings of the 2006 International Conference on
Foundations of Computer Science (Hamid R. Arabnia Mark Burgin, eds.), Las
Vegas, USA, 2006, 3–9.


[20] Sergei. J. Maslov, _On_ _E._ _L._ _Post’s_ _‘Tag’_ _problem._ _(russian)_, Trudy
Matematicheskogo Instituta imeni V.A. Steklova (1964b), no. 72, 5–56,
Translated in English in _American_ _Mathemtical_ _Society_ _Translations,_ _series_ _2_,
vol. 97, nr. 2, 1970, 1   - 14.


[21] Pascal Michel, _Busy_ _Beaver_ _competition_ _and_ _Collatz-like_ _problems_, Archive for

Mathematical Logic **32** (1993), no. 5, 351–367.


15


[22], _Small_ _Turing_ _machines_ _and_ _generalized_ _Busy_ _Beaver_ _competition_,
Theoretical Computer Science **326** (2004), no. 1–3, 45–56.


[23] Marvin Minsky, _Recursive unsolvability of Post’s problem of tag and other topics_

_in_ _the_ _theory_ _of_ _Turing_ _machines_, Annals of Mathematics **74** (1961), 437–455.


[24], _Universality_ _of_ _(p_ _=_ _2)_ _tag_ _systems_ _and_ _a_ _4_ _symbol_ _7_ _state_ _universal_
_Turing_ _machine_, 1961/62?, Artificial Intelligence Project   - RLE and MIT
Computation Center, memo 33.


[25], _Size and structure of universal Turing machines using tag systems: a 4-_
_symbol 7-state machine_, Proceedings Symposia in Pure Mathematics, American
Mathematical Society **5** (1962), 229–238.


[26], _Computation._ _Finite_ _and_ _infinite_ _machines_, Series in Automatic
Computation, Prentice Hall, Englewood Cliffs, New Jersey, 1967.


[27] Liesbeth De Mol, _Closing_ _the_ _circle:_ _An_ _analysis_ _of_ _Emil_ _Post’s_ _early_ _work_, The

Bulletin of Symbolic Logic **12**, (2006), no. 2, 267–289.


[28], _Study of Limits of Solvability in Tag Systems_, Machines, Computations
and Universality, MCU 2007 (J. Durand-Lose and M. Margenstern, eds.),
Lecture notes in Computer Science, vol. 4664, 2007, pp. 170–181.


[29], _Solvability_ _of_ _the_ _Halting_ _and_ _Reachability_ _Problem_ _for_ _Tag_ _systems_
_with_ _µ_ = _v_ = 2,
Preprint 343, Center for Logic and Philosophy of Science, Universiteit Gent,
available at: http://logica.ugent.be/centrum/writings/pubs.php.


[30], _Tracing_ _Unsolvability._ _A_ _historical,_ _mathematical_ _and_ _philosophical_
_analysis_ _with_ _a_ _special_ _focus_ _on_ _tag_ _systems._, Ph.D. thesis, Universiteit Gent,
available at: http://logica.ugent.be/centrum/writings/doctoraten.php, 2007.


[31] Damien Woods and Thurlough Neary, _On_ _the_ _time_ _complexity_ _of_ _2-tag_ _systems_

_and_ _small_ _universal_ _Turing_ _machines_, FOCS. 47th Annual IEEE Symposium
on Foundations of Computer Science, 2006, pp. 132–143.


[32] Thurlough Neary and Damien Woods, _Four_ _small_ _Universal_ _Turing_ _Machines_,

Machines, Computations and Universality, MCU 2007 (J. Durand-Lose and
M. Margenstern, eds.), Lecture notes in Computer Science, vol. 4664, 2007,
pp. 242–254.


[33] Turlough Neary, _Small_ _Polynomial_ _time_ _universal_ _Turing_ _machines_,
Proceedings of MFCSIT 2006, Cork, Ireland, (T. Hurley, A. Seda et al., eds.)
2006, pp. 325–329.


[34] Emil Leon Post, _Formal_ _reductions_ _of_ _the_ _general_ _combinatorial_ _decision_

_problem_, American Journal of Mathematics (1943), no. 65, 197–215.


[35], _Absolutely_ _unsolvable_ _problems_ _and_ _relatively_ _undecidable_ _propositions_

_-_ _Account_ _of_ _an_ _anticipation_, [6], 1965, pp. 340–433.


16


[36], _Solvability,_ _provability,_ _definability:_ _The_ _collected_ _works_ _of_ _Emil_ _L._
_Post_, Birkhauser, Boston, 1994, edited by Martin Davis.


[37] Yurii Rogozhin, _Small_ _universal_ _Turing_ _machines_, Theoretical Computer

Science **168** (1996), 215–240.


[38], _Seven_ _universal_ _Turing_ _machines_ _(in_ _Russian)_, Mat. Issledovaniya **69**
(1982), 76–90.


[39] Hao Wang, _Tag_ _systems_ _and_ _Lag_ _systems_, Mathematische Annalen **152** (1963),

65–74.


[40] Shigeru Watanabe, _Periodicity of Post’s normal process of tag_, [9], 1963, pp. 83–

99.


17


