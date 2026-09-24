#### Cybernetics & Systems

<u>ISSN: 0196-9722 (Print) 1087-6553 (Online) Journal homepage: www.tandfonline.com/journals/ucbs20</u>

### SOME PROPERTIES OF THE 3 n 1 FUNCTION

##### RANAN B. BANERJI

**To cite this article:** RANAN B. BANERJI (1996) SOME PROPERTIES OF THE 3 n 1 FUNCTION, Cybernetics & Systems, 27:5, 473-486, DOI: <u>10.1080/019697296126426</u>

**To link to this article:** <u>[https://doi.org/10.1080/019697296126426](https://doi.org/10.1080/019697296126426)</u>

Published online: 15 Dec 2010.

Submit your article to this journal

Article views: 26

View related articles

Full Terms & Conditions of access and use can be found at [https://www.tandfonline.com/action/journalInformation?journalCode=ucbs20](https://www.tandfonline.com/action/journalInformation?journalCode=ucbs20)

##### S O M E PROPER TIES O F THE 3 n + 1

##### F UN C TI O N

##### R ANAN B. BANER JI

##### Center for Machine Learning, Department of

##### Mathematics and Computer Science, Saint Joseph’s

##### University, Philadelphia, Pennsylvania, USA

|The so-called|3 n q 1 function|takes odd|integers n to|3 n q 1 and|even|
|---|---|---|---|---|---|
|integers invariably re ach 1. No proof of this is known. The prese nt paper de als with|n r 2. It appears|that repeated|applications|of this function||
|some properties be havior is re flected in binary and ternary re presentations of integers.|of this|especially|with re spect|to the|way its|

to

function,

W e define a function *h* on intege rs as follows:

##### 3 n q 1 if n is odd

##### h sn. s

# wnr 2 if n is eve n

A n open question is, ``Is it true that given any integer *n* there exists *k* such that *h* *k* s

*n*. s 1? ’ ’ It is obvious that if *k* is such an intege r then
*h* *k*q 1 s

*n*. s 4, *h* *k*q 2
s

*n*. s 2, *h* *k*q 3
s

*n*. s 1. H owever, no cycle other than
this 1-4-2-1 cycle has been found, nor has any intege r been found that forms a counterexample to the statement above. A survey of the efforts at shedding light on this problem has been written by Lagarias s 1985.. In what follows we propose to add a few more facts to those exhibited there.

A ddress correspondence to R anan B. B anerji, Ce nter for Machine Learning, Depart- ment of Mathematics and Computer Science, Saint Joseph’ s U niversity, 5600 City A venue, Philadelphia, PA 19131. E -mail:rbanerji@ sju.edu

**Cybernetics and Systems: An International Journal, 27:47 3**]**48 6, 1 996** **Copyright** Q **19 96 Taylor & Francis** **019 6-9 7 22 ¤9 6 $1 2.0 0 +.0 0**

**474 R. B. BANERJI**

Figure 1 illustrates a part of what is known as a Collatz tree of this

function. It indicates the result of repeated applications of the function *h* to various integers. T he graph indicates how various intege rs conve rge to 1. H owe ve r, we shall also show that it contains information about the *h* function that leads to various insights and simplifications. It is not immediately clear, however, that these insights lead to the solution of the original problem.

##### M OD IFIC A TION S OF THE F UN C TIO N

T wo facts appear from an examination of the C ollatz tree if we fix attention on the number of times the *h* function is applied to an odd

|Figure|1. The so-called|Collatz|tree, showing|the mapping|on integers|into integers|
|---|---|---|---|---|---|---|
|induced by the 3 n q||1 function.|||||

**THE 3 *n* + 1 FUNCTION 475**

number to obtain another odd number. T he number 7 reduces to an odd number in two applications; so do 11 and 3. The reason is not far to seek. If *n* can be expressed as 4*k* q 3 then 3 *n* q 1 is 12 *k* q 10, which on division by 2 reduces to 6*k* q 5, another odd number. The other kind of odd number that can be expressed in the form 4 *k* q 1 shows more complex behavior. If *k* is even, then clearly 3*n* q 1 is 12 *k* q 4, which on two applications of *h* reduces to 3*k* q 1, an odd number. T his is illustrated by the behavior of 9 and 17 in the C ollatz graph. T hese reduce to an odd number in three steps. If *k* on the other hand is odd, then 3 *k* q 1 is even and more division by 2 is possible. C omparing 13 and 53, in addition to illustrating this point, brings out another fact} that they converge, after divisions by 2, to the same odd number as 3 reduces to. T his also follows simply, since 3s 4*k* q 1. q 1 s 4s 3*k* q 1., and so if *k* reduces to an odd number in *s* steps, then 4*k* q 1 reduces to the same odd number in *s* q 2 steps. Since all even numbers reduce in a trivial way to odd numbers after a finite number of applications of *h*, the behavior of the *h* function may as well be studied just in terms of its effect of reducing odd numbers to odd numbers after a finite number of applications. E ve n here, the most interesting behavior is on numbers of the form 4*k* q 3 and of the form 4 *k* q 1 with *k* even. T he behavior of *h* on numbers of the form 4*k* q 1 with *k* odd can easily be deduced from its behavior on *k*. These facts allow us to reduce C ollatz graphs to the much more simplified form shown in Figure 2. From what has gone above one can reconstruct much of the original C ollatz graph by recalling three facts:

1. If *n* is of the form 4 *k* q 3 then 3 *n* q 1 is divided only by 2 before reducing to an odd number, which will naturally be greater than *n* in these cases.
2. If *n* is of the form 4 *k* q 1 with *k* eve n then 3 *n* q 1 needs to be divided by 4 before it is an odd number, which thus is less than *n* except in the trivial case in which *k* is 0.
3. If *n* reduces to *m* then 4 *n* q 1 reduces to *m* also. Thus, looking at the graph in Figure 2, we know, for instance, that 9 reduces to 7 in 3 steps and 11 reduces to 17 in 2 steps. W e also know that 1 reduces to 1 in three steps, 5 reduces to 1 in 5 steps, and 21 reduces to 1 in 7 steps.

**Figure 2.** The compressed Collatz tree, re stricted to odd integers, with intermediate even
 integers suppressed. The other matter of interest about Figure 2 is that there is no number that reduces to 3, 9, 15, or 21. T he reason for this is also quite clear: there is no number of the form 3*n* q 1 that, after a finite number of divisions by 2, reduces to a number of the form 3 *m*. W e shall have much more to say about this matter in a later section. In the next section we shall consider some implications of what has gone above to consider how the *h* function’ s behavior is reflected in its effects on the binary representations of intege rs.
##### BINARY R EPR E SE N TATION

T he best way to see the effect of the *h* function on the binary representations of integers would be to study odd integers of the form 2 *n* y 1.

*h*s 2 *n* y 1. s 3 s 2 *n* y 1. q 1 s s 2 q 1.2 *n* y 2 s 2 s 2 *n* q s 2 *n*y 1 y 1..

so that

##### h² s 2

*n* y 1. s 2 *n* q s 2 *n*y 1 y 1.

##### If we represent 2

*n* y 1 as the binary number

011 ... *n* times ... 11

##### then hs 2

*n* y 1. has the form

1011 ... *n* y 1 times ... 10

##### and h²s 2

*n* y 1. has the form

1011 ... s *n* y 1. times ... 1

So a 1 has appeared at the left of the 0 and the number of zeros to the right of the zero is reduced by 1. This clearly indicates why an integer of the form 4 *n* q 3 reduces after two applications of *h* to another odd number greater than the original number. O ne could also describe the result of one application of *h* as, ``A 1 appears to the left of the 0 and the extreme right 1 is replaced by a 0.’ ’ Let us now modify the *h* function to the following function defined on all integers: *f* s*n*. s 3 *n* q 1, which we can also write in the following s perhaps more insightful. form :

s. s
##### h sn. if n is odd

*f n*

## w3 n q 1 if n is even

*f* is interesting because of its effect on an eve n integer of the form 2 *n* :

*f* s 2 *n*

. s 3.2 *n* q 1 s s 2 q 1.2
*n* q 1 s 2 *n*q 1 q 2 *n* q 1

##### In binary form, f change s

100 ... *n* times ... 00

to

1100 ... s *n* y 1. times ... 01

##### which is an exact analog of the 2

*n* y 1 case, to wit, ``A 1 appears to the left of the 1 and the extreme right 0 is replaced by 1.’ ’ T he 0 and the 1 to the extreme right behave symmetrically for odd and even numbers; a 1 appears to the extreme left in both cases. The effect of the 1 to the extreme left can be formally described best by showing the result of applying *f* to integers of the form

*x*.2 *k*q 1 q 2 *k*
##### y 1 and x.2

*k*q 1 q 2 *k*

to obtain

##### 3 s x.2

*k*q 1 q 2 *k* y 1. q 1 s s 3 *x* q 1.2 *k*q 1 q 2 s 2 *k*y 1 y 1.

and

##### 3 s x.2

*k*q 1 q 2 *k*

. q 1 s s 3 *x* q 1.2
*k*q 1 q 2 *k* q 1

which we can write in slightly more insightful forms

*f* s*x*.2 *k*q 1 q 2 *k* y 1. s *f* s*x*..2 *k*q 1 q 2 s 2 *k*y 1 y 1.

and

*f* s*x*.2 *k*q 1 q 2 *k*. s *f* s*x*..2 *k*q 1 q 2 *k* q 1

So, whether we are dealing with the binary representation of an even or an odd intege r, in the rightmost segment the last 0 s 1. becomes a 1 s 0. and the part to the left of the first original 1 s 0. undergoes an identical process. A n example of a repeated application of this process may be useful. C onsider the case of *h*s 53. s *f*s 53. s 160, changing 011010 1 to 101000 00. Clearly the zeros at the end will be remove d by a sequence of applications of *h*. These applications clearly are not of any major consequence, so in what follows we shall introduce other functions that more exactly reflect the tree in Figure 2. Me anwhile, an important corollary of the above discussions can be seen to lead to the following important fact, which shortens the calculation of the *h* function even more than those indicated in the preceding section.

**Proposition 1:** If *n* is of the form *x*.2 *m*q 1 q 2 *m* y 1 then *h²* *m* s

*n*. s
*f* *m* s*x*. U nfortunately, the form of the *f* function, even following the binary notation, has not clarified the problem any further than that given by Proposition 1. So we shall shift our attention to the function that represents the function illustrated by Figure 2, defined as taking odd numbers into odd numbers

*g* s*n*. s s 3*n* q 1. r 2 *k*

where *k* is the integer that leaves the right-hand side odd. A s can be seen in Figure 2, *g* is a many-one function and so does not have a we ll-defined inverse. H owe ver, as our discussion earlier has shown, most of the information about the tree can be obtained by concentrating on numbers of the form 4 *n* q 3 and of the form 4 *n* q 1 with *n* even. T he value of *g*s 4*n* q 1. with *n* odd is identical to the value of *g*s*n*.. Thus the most interesting intege r in *g* y 1 s

*n*. is the one that is
not of the form 4*k* q 1 with *k* odd, that is, not of the form 8*k* q 5. In what follows we shall define *g* y 1 s

*n*. to be the unique intege r *t*
such that *g*s*t*. s *n* and *t* cannot be written in the form 8*k* q 5 for any intege r *k*. O ne could express the original unproven conjecture about the 3 *n* q 1 function by the following statement: ``A ny odd intege r reduces, after a finite number of applications of *g*, to 1.’ ’ In the rest of the paper we shall concentrate more on the function *g* y 1 in the hope of shedding further light on the above statement. If one defines *d* to be the function that maps *n* to 4*n* q 1, then the statement can be seen to be equivalent to the following unproven proposition.

**Proposition 2 :** A ny odd integer can be written in the form

*g* y *m k* *d* *l* *k* ??? *g* y *m* 2 *d* *l* 2 *g* y *m* 1 *d* *l* 1 s 1.

for some finite *k* where *mi*0 0 and *li*0 0 for each *i* s*k* 0 *i* 0 1.. A lthough Proposition 2 is really a conjecture, the following one is not.

**Proposition 3:** Given any integer *k* there exists an integer *n* such that *g* *k* s

*n*. s 1.

A ctually, there is an infinite number of such intege rs *n*. The proof can be sketched as follows. O ne can go ``up’ ’ the tree from 5 s recalling that *g*s 5. s 1. along *g* y 1 until either one has gone up *k* steps or *g* y 1 is undefined. In the latter case, if the present intege r reached is *t*, one goes to the next ``branch’ ’ of the tree, that is, to 4*t* q 1 and repeats the same ascent process. In the next section we shall try to inve stigate the properties of *g* y 1, mostly in terms of the ternary representation of numbers.

##### M OS TLY TER NA R Y

##### U sing the definition of g

y 1 as a function as in the last section, we recall that *g* y 1 s 3*k*. is undefined for all *k*. O ne can recall also that *g*s*n*. is the same as *h³*s*n*. when *n* is of the form 4 *k* q 1 with *k* even and of the form *h²*s*n*. when *k* is of the form 4*k* q 3. In the first case *g*s 4*k* q 1. s 3 *k* q 1 and in the second case *g*s 3*k* q 2. s 6 *k* q 5 s 3s 2 *k* q 1. q 2 s 3 *k* 9q 2. H ence *g* y 1 s 3*k* q 1. s 4 *k* q 1 when *k* is eve n s and only then since else 3 *k* q 1 is eve n and so *g* y 1 is undefined.. *g* y 1 s 3*k* 9q 2. is defined only when *k* 9is of the form 2 *k* q 1 s otherwise 3*k* 9q 2 is eve n., and in that case 4 *k* q 3 should be written in the form 2s 2 *k* q 1. q 1 s 2 *k* 9q 1. Thus we have *g* y 1 s 3*k* q 1. s 4 *k* q 1 and *g* y 1 s 3*k* q 2. s 2 *k* q 1 wheneve r *g* y 1 is defined. If we are interested in applying *g* y 1 repeatedly, we need to know what form the intege rs 4 *k* q 1 and 2 *k* q 1 would take with respect to the remainder for a number *k* when divided by 3, that is, the least significant digit in the ternary representation of the integer *k*. This importance of ternary representations goes further} the following cal- culations will show that the ternary representation of *g* y 1 s

*k*. is ve ry
easy to calculate in terms of the ternary representation of *k* and thus, in turn, sheds light on the effect of repeated applications of *g* y 1. To find the remainder of 4 *n* q 1 when divided by 3 we have to consider what the reminder is when *n* itself is divided by 3, that is, whether *n* itself is of the form 3 *k*, 3 *k* q 1, or 3 *k* q 2. Note the following:

4 s 3*k* q 0. q 1 s 3 s 4*k*. q 1

4 s 3*k* q 1. q 1 s 3 s 4*k* q 1. q 2

4 s 3*k* q 2. q 1 s 3 s 4*k* q 3. q 0

##### So g

y 1 s 3*n* q 1. s 4 *n* q 1 would have its least significant digit deter- mined by the above equations in terms of the least significant digit of *k*. A lso, the more significant digits of 4*n* q 1 would be determined by the effect of the functions 4*k* q 1, 4*k*, and 4 *k* q 3 on *k*. T he effect of the first of these has already been worked out. The effects of the second one are seen below:

4 s 3*k* q 0. s 3 s 4*k*. q 0

4 s 3*k* q 1. s 3 s 4*k* q 1. q 1

4 s 3*k* q 2. s 3 s 4*k* q 2. q 2

##### and the effects of the third one are

4 s 3*k* q 0. q 3 s 3 s 4*k* q 1. q 0

4 s 3*k* q 1. q 3 s 3 s 4*k* q 2. q 1

4 s 3*k* q 2. q 3 s 3 s 4*k* q 3. q 2

H aving calculated the effect of 4 *k* and 4 *k* q 3 above, we are left with the calculation of the effect of 4 *k* q 2, a new function that has appeared on the right-hand side

4 s 3*k* q 0. q 2 s 3 s 4*k*. q 2

4 s 3*k* q 1. q 2 s 3 s 4*k* q 2. q 0

4 s 3*k* q 2. q 2 s 3 s 4*k* q 3. q 1

These 12 equations completely determine the successive digits of the ternary representation of *g* y 1 s 3*n* q 1. in terms of the ternary representation of *n*. Similarly, the following six equations determine the ternary representation of *g* y 1 s 3*n* q 2. in terms of the ternary represen- tation of *n*.

2 s 3*k* q 0. q 1 s 3 s 2 *k*. q 1

2 s 3*k* q 1. q 1 s 3 s 2 *k* q 1. q 0

2 s 3*k* q 2. q 1 s 3 s 2 *k* q 1. q 2

2 s 3*k* q 0. s 3 s 2 *k*. q 0

2 s 3*k* q 1. s 3 s 2 *k*. q 2

2 s 3*k* q 2. s 3 s 2 *k* q 1. q 1

##### The representation of g

y 1 s

*n*. in terms of that of *n* can be calcu -
lated from the above 18 equations. The process can be looked upon as mechanized by the automata-theoretic s H opcroft & U llman, 197 9. representation in Figure 3. In the initial state *l*, an input of 1 or 2 produces an empty output s*l*. and determines which part of the au-tomaton is to be considered next; that is, an input of 1 moves the system to the state 4 *n* q 1 and an input of 2 moves it to the state 2 *n* q 1. In these states the corresponding functions are applied to the quotient on division of the number by three, that is, on the more significant digits before the 1 and 2. E ach transition line between the states is labeled by *i*r *j* denoting the fact that an input of *i* produces an output of *j*. The next ``state ’ ’ determines the function to be applied to the quotient as described in the case of the first digit.

**Figure 3.** The automata-theoretic de scription of the inverse to the *g* function, considered

as a mapping on ternary strings into ternary strings.

##### The automaton picture tells us that

*g* y 1 s 00111. s 0122

*g* y 1 s 00122. s 0102

which is merely an iteration of what we already know from Figure 2, that is,

##### gs 17. s 13

##### gs 11. s 17

The main reason for our invoking these calculations here is that it tells us something about *g* y 1, to wit that many odd numbers s and perhaps all, although at present that is only a conjecture. reduce to a multiple of 3 after a finite number of applications of *g* y 1, so that no further application of *g* y 1 is possible. W e shall make the claim precise by the following definition and theorem.

**Definition 1:** A ternary sequence *x* is calle d *k*-terminating if for any ternary sequence *y*, the intege r *n* represented by *yx* reduces to a multiple of 3 after *k* applications of *g* y 1 or has a *k*-terminating prefix with *k*-*n*.

**Theorem 1:** A ny ternary sequence *x* of *n* digits is either s*n* y 1.- terminating or there is a ternary digit *d* such that the sequence *dx* is *n*-terminating.

**Proof:** For the case *n* s 1, it is obvious that any sequence *y*0 repre-sents a multiple of 3, that is, reduces to a multiple of 3 after 0 applications of *g* y 1. The calculations shown by Figure 3 also show that any string of the form *y*12 and *y*21 reduces to a string ending in 0 after one application of *g* y 1. Let *x* be an arbitrary string of length *n*. If *x* is s *n* y 1.-terminating, there is nothing to prove. E lse, given any string *y*, *yx* reduces to a string *y*9*x*9where *x*9is a string of length s *n* y 1. obtained from *x* by the above calculation. If *x*9 is s *n* y 2.-terminating, then *g* y 1 s*yx*. s *y*9*x*9 and *x*9 is s *n* y 2.-terminating and so *yx* reduces to a multiple of 3 after s*n* y 1. applications of *g* y 1.

If *x*9 is not s*n* y 2.-terminating, then by the induction hypothesis there is a digit *d* 9 such that *d* 9*x*9 is s*n* y 1.-terminating. Since the input-output relation for each state depicted in Figure 3 is one -one, there is a digit *d* such that *g* y 1 s *dx*. s *d* 9*x*9. Since *d* 9*x*9 is s*n* y 1.- terminating *dx* is *n*-terminating. v The automaton of Figure 3 gives us a nice way to calculate the numbers on the leftmost branch of any node of the tree in Figure 2. O ne can, of course, make the same calculation from any son of that node other than the leftmost son. H owe ver, it might reduce work if there was an easy way to convert the numbers on the left branches to those on the other branches directly. Moreover, it might give us a handle on calculating the intege rs *mi*and *li*in P roposition 2. In what follows we shall describe some of the attempts made to do this. Some of them lead to interesting binary interpretations. W e have already seen that the nodes at the end of the successive branches from a common node are related as *n* to 4 *n* q 1; that is, attaching a 01 to the right of the binary representation of the node on the left yields the binary representation of the node on the right. W hen we investigate similar relationships by moving farther up these two branches, two cases arise :

C ase A : *n* is of the form 3*k* q 1. Then its ``brother’ ’ is 4*n* q 1 s 12 *k* q 5 s 3s 4*k* q 1. q 2. W hen we apply *g* y 1 to these two numbers we ge t 4*k* q 1 in the first case and 2s 4*k* q 1. q 1 in the second. So just as the brother of *n* was 4 *n* q 1, the ``first cousin’ ’ of *n* is 2 *n* q 1; that is, the binary representation of the first cousin of *n* is obtained by adding a 1 to the right of the binary representation of *n*. C ase B : If *n* is of the form 3*k* q 2 so that *g* y 1 s

*n*. s 2 *k* q 1, the brother
of *n* is 4 *n* q 1 s 3s 4*k* q 3., which is a multiple of 3, and conse-quently *g* y 1 s

*n*. has no first cousin to the immediate right. H owever,
the next branch of the tree, 12 s 4*k* q 3. q 1, can be written as 3s 16*k* q 12. q 1 and hence when we apply *g* y 1 to it we obtain 4s 16*k* q 12. q 1 s 32 s 2 *k* q 1. q 17. So the binary representation of this ``next first cousin’ ’ of *n* is obtained by attaching 1000 1 to the representation of *n*.

This analysis can be extended to ``second cousins’ ’ also. In case A, where the cousin of *n* is 2 *n* q 1, we have to investigate two cases again.

C ase AA: *n* is of the form 3 *k* q 1. H ere 2 *n* q 1 s 6 *k* q 3, which is a multiple of 3, and so the first cousin of *n* has no ``child’ ’ and thus the second cousin of *g* y 1 s

*n*. is undefined.
C ase AB: *n* is of the form 3*k* q 2. Then 2*n* q 1 s 6 *k* q 5 s 3s 2 *k* q 1. q 2, so that its child is 2s 2 *k* q 1. q 1. B ut the child of 3 *k* q 2 is *g* y 1 s 3*k* q 2. s 2 *k* q 1, and so the second cousin of *g* y 1 s

*n*. is again
2 *g* y 1 s

*n*. q 1. T hus as long as *n* is of the form 3*k* q 2, *g*
y 1 s

*n*. going
up the main branch will continue to yield 2 *g* y 1 s

*n*. q 1 as the
cousin.

A similar analysis for case B yields the following.

C ase B A : H ere the cousin of *n* is 32 *n* q 17. If *n* is of the form 3*k* q 1 then *g* y 1 s

*n*. s 4 *k* q 1 and the cousin of *n* is 32s 3*k* q 1. q 17 s
96*k* q 49 s 3s 32 *k* q 16. q 1 so that *g* y 1 s 32 *n* q 17. s 4s 32 *k* q 16. q 1 s 32s 4*k* q 2. q 1. So the cousin of *g* y 1 s

*n*. is 32 s *g* y 1
s

*n*. q 1.
q 1. In this case the binary representation of the cousin is obtained by changing all the less significant digits up to the first 0 and then attaching 00001. Not as simple as cases A and B. C ase BB: If *n* is of the form 3 *k* q 2 then its cousin 32 s 3*k* q 2. q 17 is

3.32 *k* q 81, which is a multiple of 3, and hence *g*
y 1 s

*n*. has no
cousin.

So as we go up the tree, cousins drop off in cases A A and B B. C ase A B proceeds quite regularly, with cousins of *n* being 2 *n* q 1 until case A A occurs and the cousin drops off with a multiple of 3. C ase B A is somewhat more complex, although within reason, but there is no regularity as in case AB. This increase in complexity without further regularity continues along branches BAA and BAB, where the third cousins of *n* are 16s *n* q 1. q 11 and 64 s *n* q 1. q 1, respectively. W e have not investigated these branches any further.

Figure 4 exhibits the binary representations of some parts of

the tree shown in Figure 2. To follow the binary representations one should recall that if *x* is the binary representation of *n* then that of 4 *n* q 1 is *x*01, that of 2 *n* q 1 is *x*1, that of 32*n* q 17 is *x*10001, that of 32 s *n* q 1. q 1 is *x*9 00001, and that of 16s *n* q 1. q 11 is *x*9 1011. In the last two, *x*9 is obtained from *x* by changing all the less significant bits until the first 0.

re presentation

|Figure|4. The enhancement|of Figure|2 with|binary|of the|integers|
|---|---|---|---|---|---|---|
|involved. It illustrates the maps from the|||main branch of the tree||to other branches.||

There are many examples of cases A and B in the figure; among these are the brothers of 1, those of 3, and those of 7. C ase A B can be seen in the branches ascending from 13 and 53, as also in the relation between 9 and 19. C ase B A is seen with 25 and 83 3 and case BAA with 33 and 555. Not enough of the tree has been searched ye t for an example of case BAB.

##### REFERENCES

|Lagarias, J. C. 1985. The||3 x q|1 problem|and its generalizations.||Am. Math.|
|---|---|---|---|---|---|---|
|Monthly, 92:3.|||||||
|H opcroft, languages and com putation. R eading, MA : A ddison W esley.|J. E., and|J. D. Ullman.|1979.|Introduction|to autom ata|theory,|
