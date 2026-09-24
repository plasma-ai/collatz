#### **Cybernetics & Systems**

**[ISSN: 0196-9722 (Print) 1087-6553 (Online) Journal homepage: www.tandfonline.com/journals/ucbs20](https://www.tandfonline.com/journals/ucbs20?src=pdf)**

# **SOME PROPERTIES OF THE 3 n 1 FUNCTION**


**RANAN B. BANERJI**


**To cite this article:** RANAN B. BANERJI (1996) SOME PROPERTIES OF THE 3 n 1 FUNCTION,
[Cybernetics & Systems, 27:5, 473-486, DOI: 10.1080/019697296126426](https://www.tandfonline.com/action/showCitFormats?doi=10.1080/019697296126426)


**To link to this article:** [https://doi.org/10.1080/019697296126426](https://doi.org/10.1080/019697296126426)


Published online: 15 Dec 2010.


[Submit your article to this journal](https://www.tandfonline.com/action/authorSubmission?journalCode=ucbs20&show=instructions&src=pdf)


Article views: 26


[View related articles](https://www.tandfonline.com/doi/mlt/10.1080/019697296126426?src=pdf)


Full Terms & Conditions of access and use can be found at
[https://www.tandfonline.com/action/journalInformation?journalCode=ucbs20](https://www.tandfonline.com/action/journalInformation?journalCode=ucbs20)


**SOME** **PROPER TIES** **OF** **THE** **3** _**n**_ **+** **1**
**FUNCTION**


**R ANAN** **B.** **BANER JI**


**Center** **for** **Machine** **Learning, Department of**
**Mathematics** **and Computer** **Science, Saint Joseph’s**
**University,** **Philadelphia,** **Pennsylvania,** **USA**


The so-called 3 _n_ q 1 function takes odd integers _n_ to 3 _n_ q 1 and even

integers to _n_ r 2. It appears that repeated applications of this function

invariably reach 1. No proof of this is known. The present paper deals with
some properties of this function, especially with respect to the way its

behavior is reflected in binary and ternary representations of integers.


We define a function _h_ on integers as follows:


3 _n_ q 1 if _n_ is odd
_h_ _n_ . s
_n_ r 2 if _n_ is even


An open question is, ``Is it true that given any integer _n_ there exists

_k_ such that _h_ _k_ _n_ . s 1? ’’ It is obvious that if _k_ is such an integer then
_h_ _k_ q 1 _n_ . s 4, _h_ _k_ q 2 _n_ . s 2, _h_ _k_ q 3 _n_ . s 1. However, no cycle other than
this 1-4-2-1 cycle has been found, nor has any integer been found that
forms a counterexample to the statement above.

A survey of the efforts at shedding light on this problem has been

written by Lagarias 1985.. In what follows we propose to add a few
more facts to those exhibited there.


Address correspondence to Ranan B. Banerji, Center for Machine Learning, Depart
ment of Mathematics and Computer Science, Saint Joseph’s University, 5600 City Avenue,
Philadelphia, PA 19131. E-mail:rbanerji@ sju.edu


**Cybernetics** **and Systems: An** **International Journal,** **27:473** **486, 1996**

**Copyright** Q **1996** **Taylor & Francis**

**0196-9722 ¤96** **$12.00 +** **.00** **473**


**47 4** **R.** **B.** **BANERJI**


Figure 1 illustrates a part of what is known as a Collatz tree of this
function. It indicates the result of repeated applications of the function
_h_ to various integers. The graph indicates how various integers converge
to 1. However, we shall also show that it contains information about the
_h_ function that leads to various insights and simplifications. It is not
immediately clear, however, that these insights lead to the solution of
the original problem.


**MOD IFICATIONS** **OF** **THE** **FUNCTION**


Two facts appear from an examination of the Collatz tree if we fix
attention on the number of times the _h_ function is applied to an odd


**Figure** **1.** The so-called Collatz tree, showing the mapping on integers into integers
induced by the 3 _n_ q 1 function.


**THE** **3** _**n**_ **+** **1** **FUNCTION** **475**


number to obtain another odd number. The number 7 reduces to an
odd number in two applications; so do 11 and 3. The reason is not far to
seek. If _n_ can be expressed as 4 _k_ q 3 then 3 _n_ q 1 is 12 _k_ q 10, which
on division by 2 reduces to 6 _k_ q 5, another odd number.

The other kind of odd number that can be expressed in the form
4 _k_ q 1 shows more complex behavior. If _k_ is even, then clearly 3 _n_ q 1
is 12 _k_ q 4, which on two applications of _h_ reduces to 3 _k_ q 1, an odd
number. This is illustrated by the behavior of 9 and 17 in the Collatz
graph. These reduce to an odd number in three steps. If _k_ on the other
hand is odd, then 3 _k_ q 1 is even and more division by 2 is possible.
Comparing 13 and 53, in addition to illustrating this point, brings out
another fact that they converge, after divisions by 2, to the same odd

number as 3 reduces to. This also follows simply, since 3 4 _k_ q 1. q 1 s

4 3 _k_ q 1., and so if _k_ reduces to an odd number in _s_ steps, then 4 _k_ q 1
reduces to the same odd number in _s_ q 2 steps.

Since all even numbers reduce in a trivial way to odd numbers after
a finite number of applications of _h_, the behavior of the _h_ function may
as well be studied just in terms of its effect of reducing odd numbers to
odd numbers after a finite number of applications. Even here, the most
interesting behavior is on numbers of the form 4 _k_ q 3 and of the form
4 _k_ q 1 with _k_ even. The behavior of _h_ on numbers of the form 4 _k_ q 1
with _k_ odd can easily be deduced from its behavior on _k_ .

These facts allow us to reduce Collatz graphs to the much more
simplified form shown in Figure 2. From what has gone above one can
reconstruct much of the original Collatz graph by recalling three facts:


1. If _n_ is of the form 4 _k_ q 3 then 3 _n_ q 1 is divided only by 2 before
reducing to an odd number, which will naturally be greater than _n_ in
these cases.
2. If _n_ is of the form 4 _k_ q 1 with _k_ even then 3 _n_ q 1 needs to be
divided by 4 before it is an odd number, which thus is less than _n_
except in the trivial case in which _k_ is 0.
3. If _n_ reduces to _m_ then 4 _n_ q 1 reduces to _m_ also.


Thus, looking at the graph in Figure 2, we know, for instance, that 9
reduces to 7 in 3 steps and 11 reduces to 17 in 2 steps. We also know
that 1 reduces to 1 in three steps, 5 reduces to 1 in 5 steps, and 21
reduces to 1 in 7 steps.


**47 6** **R.** **B.** **BANERJI**


**Figure** **2.** The compressed Collatz tree, restricted to odd integers, with intermediate even

integers suppressed.


The other matter of interest about Figure 2 is that there is no
number that reduces to 3, 9, 15, or 21. The reason for this is also quite
clear: there is no number of the form 3 _n_ q 1 that, after a finite number
of divisions by 2, reduces to a number of the form 3 _m_ . We shall have
much more to say about this matter in a later section.

In the next section we shall consider some implications of what has
gone above to consider how the _h_ function’s behavior is reflected in its
effects on the binary representations of integers.


**BINARY** **REPRESENTATION**


The best way to see the effect of the _h_ function on the binary
representations of integers would be to study odd integers of the form
2 _[n]_ y 1.


_h_ 2 _n_ y 1. s 3 2 _n_ y 1. q 1 s 2 q 1.2 _n_ y 2 s 2 2 _n_ q 2 _n_ y 1 y 1..


**THE** **3** _**n**_ **+** **1** **FUNCTION** **477**


so that


_h_ 2 s 2 _n_ y 1. s 2 _n_ q 2 _n_ y 1 y 1.


If we represent 2 _[n]_ y 1 as the binary number


011 . . . _n_ times . . . 11


then _h_ 2 _n_ y 1. has the form


1011 . . . _n_ y 1 times . . . 10


and _h_ 2 2 _n_ y 1. has the form


1011 . . . _n_ y 1. times . . . 1


So a 1 has appeared at the left of the 0 and the number of zeros to
the right of the zero is reduced by 1.

This clearly indicates why an integer of the form 4 _n_ q 3 reduces
after two applications of _h_ to another odd number greater than the
original number.

One could also describe the result of one application of _h_ as, ``A 1
appears to the left of the 0 and the extreme right 1 is replaced by a 0.’’

Let us now modify the _h_ function to the following function defined

on all integers: _f_ _n_ . s 3 _n_ q 1, which we can also write in the following
perhaps more insightful. form:


_h_ _n_ . if _n_ is odd
_f_ _n_ . s
3 _n_ q 1 if _n_ is even


_f_ is interesting because of its effect on an even integer of the form 2 _[n]_ :


_f_ 2 _n_ . s 3.2 _n_ q 1 s 2 q 1.2 _n_ q 1 s 2 _n_ q 1 q 2 _n_ q 1


In binary form, _f_ changes


100 . . . _n_ times . . . 00


to


1100 . . . _n_ y 1. times . . . 01


**47 8** **R.** **B.** **BANERJI**


which is an exact analog of the 2 _[n]_ y 1 case, to wit, ``A 1 appears to the
left of the 1 and the extreme right 0 is replaced by 1.’’ The 0 and the 1
to the extreme right behave symmetrically for odd and even numbers; a
1 appears to the extreme left in both cases.
The effect of the 1 to the extreme left can be formally described
best by showing the result of applying _f_ to integers of the form


_x_ .2 _[k]_ [q] [1] q 2 _[k]_ y 1 and _x_ .2 _[k]_ [q] [1] q 2 _[k]_


to obtain


3 _x_ .2 _k_ q 1 q 2 _k_ y 1. q 1 s 3 _x_ q 1.2 _k_ q 1 q 2 2 _k_ y 1 y 1.


and


3 _x_ .2 _k_ q 1 q 2 _k_ . q 1 s 3 _x_ q 1.2 _k_ q 1 q 2 _k_ q 1


which we can write in slightly more insightful forms


_f_ _x_ .2 _k_ q 1 q 2 _k_ y 1. s _f_ _x_ . .2 _k_ q 1 q 2 2 _k_ y 1 y 1.


and


_f_ _x_ .2 _k_ q 1 q 2 _k_ . s _f_ _x_ . .2 _k_ q 1 q 2 _k_ q 1


So, whether we are dealing with the binary representation of an

even or an odd integer, in the rightmost segment the last 0 1. becomes

a 1 0. and the part to the left of the first original 1 0. undergoes an
identical process.

An example of a repeated application of this process may be useful.

Consider the case of _h_ 53. s _f_ 53. s 160, changing 0110101 to
10100000.
Clearly the zeros at the end will be removed by a sequence of
applications of _h_ . These applications clearly are not of any major
consequence, so in what follows we shall introduce other functions that
more exactly reflect the tree in Figure 2. Meanwhile, an important
corollary of the above discussions can be seen to lead to the following
important fact, which shortens the calculation of the _h_ function even
more than those indicated in the preceding section.


**THE** **3** _**n**_ **+** **1** **FUNCTION** **479**


**Proposition** **1:** If _n_ is of the form _x_ .2 _m_ q 1 q 2 _m_ y 1 then _h_ 2 _m_ _n_ . s
_f_ _m_ _x_ .

Unfortunately, the form of the _f_ function, even following the binary
notation, has not clarified the problem any further than that given by
Proposition 1. So we shall shift our attention to the function that
represents the function illustrated by Figure 2, defined as taking odd
numbers into odd numbers


_g_ _n_ . s 3 _n_ q 1.r 2 _k_


where _k_ is the integer that leaves the right-hand side odd.

As can be seen in Figure 2, _g_ is a many-one function and so does
not have a well-defined inverse. However, as our discussion earlier has
shown, most of the information about the tree can be obtained by
concentrating on numbers of the form 4 _n_ q 3 and of the form 4 _n_ q 1

with _n_ even. The value of _g_ 4 _n_ q 1. with _n_ odd is identical to the value

of _g_ _n_ .. Thus the most interesting integer in _g_ y 1 _n_ . is the one that is
not of the form 4 _k_ q 1 with _k_ odd, that is, not of the form 8 _k_ q 5.

In what follows we shall define _g_ y 1 _n_ . to be the unique integer _t_
such that _g_ _t_ . s _n_ and _t_ cannot be written in the form 8 _k_ q 5 for any
integer _k_ .

One could express the original unproven conjecture about the
3 _n_ q 1 function by the following statement: ``Any odd integer reduces,
after a finite number of applications of _g_, to 1.’’

In the rest of the paper we shall concentrate more on the function
_g_ [y][ 1] in the hope of shedding further light on the above statement. If one
defines _d_ to be the function that maps _n_ to 4 _n_ q 1, then the statement
can be seen to be equivalent to the following unproven proposition.


**Proposition** **2:** Any odd integer can be written in the form


y _m_ _k_ _l_ _k_ y _m_ 2 _l_ 2 y _m_ 1 _l_ 1
_g_ _d_ _g_ _d_ _g_ _d_ s 1.


for some finite _k_ where _m_ _i_ 0 0 and _l_ _i_ 0 0 for each _i_ _k_ 0 _i_ 0 1..
Although Proposition 2 is really a conjecture, the following one is
not.


**Proposition** **3:** Given any integer _k_ there exists an integer _n_ such that

_g_ _k_ _n_ . s 1.


**48 0** **R.** **B.** **BANERJI**


Actually, there is an infinite number of such integers _n_ . The proof

can be sketched as follows. One can go ``up’’ the tree from 5 recalling
that _g_ 5. s 1. along _g_ y 1 until either one has gone up _k_ steps or _g_ y 1 is
undefined. In the latter case, if the present integer reached is _t_, one
goes to the next ``branch’’ of the tree, that is, to 4 _t_ q 1 and repeats the
same ascent process.

In the next section we shall try to investigate the properties of _g_ [y][ 1],
mostly in terms of the ternary representation of numbers.


**MOSTLY** **TERNARY**


Using the definition of _g_ [y][ 1] as a function as in the last section, we recall

that _g_ y 1 3 _k_ . is undefined for all _k_ . One can recall also that _g_ _n_ . is the
same as _h_ 3 _n_ . when _n_ is of the form 4 _k_ q 1 with _k_ even and of the
form _h_ 2 _n_ . when _k_ is of the form 4 _k_ q 3. In the first case _g_ 4 _k_ q 1. s

3 _k_ q 1 and in the second case _g_ 3 _k_ q 2. s 6 _k_ q 5 s 3 2 _k_ q 1. q 2 s
3 _k_ q 2. Hence _g_ y 1 3 _k_ q 1. s 4 _k_ q 1 when _k_ is even and only then
since else 3 _k_ q 1 is even and so _g_ y 1 is undefined.. _g_ y 1 3 _k_ q 2. is
defined only when _k_ is of the form 2 _k_ q 1 otherwise 3 _k_ q 2 is even.,

and in that case 4 _k_ q 3 should be written in the form 2 2 _k_ q 1. q 1 s

2 _k_ q 1. Thus we have _g_ y 1 3 _k_ q 1. s 4 _k_ q 1 and _g_ y 1 3 _k_ q 2. s
2 _k_ q 1 whenever _g_ [y][ 1] is defined.
If we are interested in applying _g_ [y][ 1] repeatedly, we need to know
what form the integers 4 _k_ q 1 and 2 _k_ q 1 would take with respect to
the remainder for a number _k_ when divided by 3, that is, the least
significant digit in the ternary representation of the integer _k_ . This
importance of ternary representations goes further the following cal
culations will show that the ternary representation of _g_ y 1 _k_ . is very
easy to calculate in terms of the ternary representation of _k_ and thus, in
turn, sheds light on the effect of repeated applications of _g_ [y][ 1] .

To find the remainder of 4 _n_ q 1 when divided by 3 we have to
consider what the reminder is when _n_ itself is divided by 3, that is,
whether _n_ itself is of the form 3 _k_, 3 _k_ q 1, or 3 _k_ q 2. Note the
following:


4 3 _k_ q 0. q 1 s 3 4 _k_ . q 1


4 3 _k_ q 1. q 1 s 3 4 _k_ q 1. q 2


4 3 _k_ q 2. q 1 s 3 4 _k_ q 3. q 0


**THE** **3** _**n**_ **+** **1** **FUNCTION** **481**


So _g_ y 1 3 _n_ q 1. s 4 _n_ q 1 would have its least significant digit determined by the above equations in terms of the least significant digit of _k_ .
Also, the more significant digits of 4 _n_ q 1 would be determined by the
effect of the functions 4 _k_ q 1, 4 _k_, and 4 _k_ q 3 on _k_ . The effect of the
first of these has already been worked out. The effects of the second
one are seen below:


4 3 _k_ q 0. s 3 4 _k_ . q 0


4 3 _k_ q 1. s 3 4 _k_ q 1 . q 1


4 3 _k_ q 2. s 3 4 _k_ q 2 . q 2


and the effects of the third one are


4 3 _k_ q 0. q 3 s 3 4 _k_ q 1. q 0


4 3 _k_ q 1. q 3 s 3 4 _k_ q 2. q 1


4 3 _k_ q 2. q 3 s 3 4 _k_ q 3. q 2


Having calculated the effect of 4 _k_ and 4 _k_ q 3 above, we are left
with the calculation of the effect of 4 _k_ q 2, a new function that has
appeared on the right-hand side


4 3 _k_ q 0. q 2 s 3 4 _k_ . q 2


4 3 _k_ q 1. q 2 s 3 4 _k_ q 2. q 0


4 3 _k_ q 2. q 2 s 3 4 _k_ q 3. q 1


These 12 equations completely determine the successive digits of

the ternary representation of _g_ y 1 3 _n_ q 1. in terms of the ternary
representation of _n_ . Similarly, the following six equations determine the

ternary representation of _g_ y 1 3 _n_ q 2. in terms of the ternary representation of _n_ .


2 3 _k_ q 0. q 1 s 3 2 _k_ . q 1


2 3 _k_ q 1. q 1 s 3 2 _k_ q 1. q 0


**48 2** **R.** **B.** **BANERJI**


2 3 _k_ q 2. q 1 s 3 2 _k_ q 1. q 2


2 3 _k_ q 0. s 3 2 _k_ . q 0


2 3 _k_ q 1. s 3 2 _k_ . q 2


2 3 _k_ q 2. s 3 2 _k_ q 1. q 1


The representation of _g_ y 1 _n_ . in terms of that of _n_ can be calculated from the above 18 equations. The process can be looked upon as

mechanized by the automata-theoretic Hopcroft & Ullman, 1979.
representation in Figure 3. In the initial state, an input of 1 or 2

produces an empty output . and determines which part of the automaton is to be considered next; that is, an input of 1 moves the system
to the state 4 _n_ q 1 and an input of 2 moves it to the state 2 _n_ q 1. In
these states the corresponding functions are applied to the quotient on
division of the number by three, that is, on the more significant digits
before the 1 and 2. Each transition line between the states is labeled by
_i_ r _j_ denoting the fact that an input of _i_ produces an output of _j_ . The
next ``state’’ determines the function to be applied to the quotient as
described in the case of the first digit.


**Figure** **3.** The automata-theoretic description of the inverse to the _g_ function, considered

as a mapping on ternary strings into ternary strings.


**THE** **3** _**n**_ **+** **1** **FUNCTION** **483**


The automaton picture tells us that


_g_ y 1 s 00111 . s 0122


_g_ y 1 s 00122 . s 0102


which is merely an iteration of what we already know from Figure 2,
that is,


_g_ 17 . s 13


_g_ 11 . s 17


The main reason for our invoking these calculations here is that it

tells us something about _g_ y 1, to wit that many odd numbers and
perhaps all, although at present that is only a conjecture . reduce to a
multiple of 3 after a finite number of applications of _g_ [y][ 1], so that no
further application of _g_ [y][ 1] is possible. We shall make the claim precise
by the following definition and theorem.


**Definition** **1:** A ternary sequence _x_ is called _k_ -terminating if for any
ternary sequence _y_, the integer _n_ represented by _yx_ reduces to a
multiple of 3 after _k_ applications of _g_ [y][ 1] or has a _k_ -terminating prefix
with _k_ - _n_ .


**Theorem** **1:** Any ternary sequence _x_ of _n_ digits is either _n_ y 1.terminating or there is a ternary digit _d_ such that the sequence _dx_ is
_n_ -terminating.


**Proof:** For the case _n_ s 1, it is obvious that any sequence _y_ 0 represents a multiple of 3, that is, reduces to a multiple of 3 after 0
applications of _g_ [y][ 1] . The calculations shown by Figure 3 also show that
any string of the form _y_ 12 and _y_ 21 reduces to a string ending in 0 after
one application of _g_ [y][ 1] .

Let _x_ be an arbitrary string of length _n_ . If _x_ is _n_ y 1.-terminating,
there is nothing to prove. Else, given any string _y_, _yx_ reduces to a string

_y_ _x_ where _x_ is a string of length _n_ y 1. obtained from _x_ by the above
calculation. If _x_ is _n_ y 2.-terminating, then _g_ y 1 _yx_ . s _y_ _x_ and _x_ is
_n_ y 2.-terminating and so _yx_ reduces to a multiple of 3 after _n_ y 1.
applications of _g_ [y][ 1] .


**48 4** **R.** **B.** **BANERJI**


If _x_ is not _n_ y 2.-terminating, then by the induction hypothesis

there is a digit _d_ such that _d_ _x_ is _n_ y 1.-terminating. Since the
input-output relation for each state depicted in Figure 3 is one-one,

there is a digit _d_ such that _g_ y 1 _dx_ . s _d_ _x_ . Since _d_ _x_ is _n_ y 1.terminating _dx_ is _n_ -terminating. v

The automaton of Figure 3 gives us a nice way to calculate the
numbers on the leftmost branch of any node of the tree in Figure 2.
One can, of course, make the same calculation from any son of that
node other than the leftmost son. However, it might reduce work if
there was an easy way to convert the numbers on the left branches to
those on the other branches directly. Moreover, it might give us a
handle on calculating the integers _m_ _i_ and _l_ _i_ in Proposition 2. In what
follows we shall describe some of the attempts made to do this. Some of
them lead to interesting binary interpretations.

We have already seen that the nodes at the end of the successive
branches from a common node are related as _n_ to 4 _n_ q 1; that is,
attaching a 01 to the right of the binary representation of the node on
the left yields the binary representation of the node on the right. When
we investigate similar relationships by moving farther up these two
branches, two cases arise:


Case A: _n_ is of the form 3 _k_ q 1. Then its ``brother’’ is 4 _n_ q 1 s 12 _k_ q

5 s 3 4 _k_ q 1. q 2. When we apply _g_ y 1 to these two numbers we
get 4 _k_ q 1 in the first case and 2 4 _k_ q 1. q 1 in the second. So just
as the brother of _n_ was 4 _n_ q 1, the ``first cousin’’ of _n_ is 2 _n_ q 1;
that is, the binary representation of the first cousin of _n_ is obtained
by adding a 1 to the right of the binary representation of _n_ .

Case B: If _n_ is of the form 3 _k_ q 2 so that _g_ y 1 _n_ . s 2 _k_ q 1, the brother
of _n_ is 4 _n_ q 1 s 3 4 _k_ q 3., which is a multiple of 3, and conse
quently _g_ y 1 _n_ . has no first cousin to the immediate right. However,

the next branch of the tree, 12 4 _k_ q 3. q 1, can be written as

3 16 _k_ q 12. q 1 and hence when we apply _g_ y 1 to it we obtain
4 16 _k_ q 12. q 1 s 32 2 _k_ q 1. q 17. So the binary representation
of this ``next first cousin’’ of _n_ is obtained by attaching 10001 to the
representation of _n_ .


This analysis can be extended to ``second cousins’’ also. In case A,
where the cousin of _n_ is 2 _n_ q 1, we have to investigate two cases again.


**THE** **3** _**n**_ **+** **1** **FUNCTION** **485**


Case AA: _n_ is of the form 3 _k_ q 1. Here 2 _n_ q 1 s 6 _k_ q 3, which is a

multiple of 3, and so the first cousin of _n_ has no ``child’’ and thus

the second cousin of _g_ y 1 _n_ . is undefined.

Case AB: _n_ is of the form 3 _k_ q 2. Then 2 _n_ q 1 s 6 _k_ q 5 s 3 2 _k_ q 1.

q 2, so that its child is 2 2 _k_ q 1. q 1. But the child of 3 _k_ q 2 is

_g_ y 1 3 _k_ q 2. s 2 _k_ q 1, and so the second cousin of _g_ y 1 _n_ . is again
2 _g_ y 1 _n_ . q 1. Thus as long as _n_ is of the form 3 _k_ q 2, _g_ y 1 _n_ . going
up the main branch will continue to yield 2 _g_ y 1 _n_ . q 1 as the
cousin.


A similar analysis for case B yields the following.


Case BA: Here the cousin of _n_ is 32 _n_ q 17. If _n_ is of the form 3 _k_ q 1

then _g_ y 1 _n_ . s 4 _k_ q 1 and the cousin of _n_ is 32 3 _k_ q 1. q 17 s

96 _k_ q 49 s 3 32 _k_ q 16. q 1 so that _g_ y 1 32 _n_ q 17. s 4 32 _k_ q 16.
q 1 s 32 4 _k_ q 2. q 1. So the cousin of _g_ y 1 _n_ . is 32 _g_ y 1 _n_ . q 1.
q 1. In this case the binary representation of the cousin is obtained
by changing all the less significant digits up to the first 0 and then
attaching 00001. Not as simple as cases A and B.

Case BB: If _n_ is of the form 3 _k_ q 2 then its cousin 32 3 _k_ q 2. q 17 is

3.32 _k_ q 81, which is a multiple of 3, and hence _g_ y 1 _n_ . has no
cousin.


So as we go up the tree, cousins drop off in cases AA and BB. Case
AB proceeds quite regularly, with cousins of _n_ being 2 _n_ q 1 until case
AA occurs and the cousin drops off with a multiple of 3. Case BA is
somewhat more complex, although within reason, but there is no
regularity as in case AB. This increase in complexity without further
regularity continues along branches BAA and BAB, where the third

cousins of _n_ are 16 _n_ q 1. q 11 and 64 _n_ q 1. q 1, respectively. We
have not investigated these branches any further.

Figure 4 exhibits the binary representations of some parts of
the tree shown in Figure 2. To follow the binary representations one
should recall that if _x_ is the binary representation of _n_ then that of
4 _n_ q 1 is _x_ 01, that of 2 _n_ q 1 is _x_ 1, that of 32 _n_ q 17 is _x_ 10001, that of
32 _n_ q 1. q 1 is _x_ 00001, and that of 16 _n_ q 1. q 11 is _x_ 1011. In the
last two, _x_ is obtained from _x_ by changing all the less significant bits
until the first 0.


**48 6** **R.** **B.** **BANERJI**


**Figure** **4.** The enhancement of Figure 2 with binary representation of the integers
involved. It illustrates the maps from the main branch of the tree to other branches.


There are many examples of cases A and B in the figure; among
these are the brothers of 1, those of 3, and those of 7. Case AB can be
seen in the branches ascending from 13 and 53, as also in the relation
between 9 and 19. Case BA is seen with 25 and 833 and case BAA with
33 and 555. Not enough of the tree has been searched yet for an
example of case BAB.


**R EFER ENCES**


Lagarias, J. C. 1985. The 3 _x_ q 1 problem and its generalizations. _Am._ _Math._

_Monthly_, 92:3.
Hopcroft, J. E., and J. D. Ullman. 1979. _Introduction_ _to_ _automata_ _theory,_
_languages_ _and_ _computation._ Reading, MA: Addison Wesley.


