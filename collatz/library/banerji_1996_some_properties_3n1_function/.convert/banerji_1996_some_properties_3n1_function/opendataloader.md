## Cybernetics &amp; Systems

ISSN: 0196-9722 (Print) 1087-6553 (Online) Journal homepage: www.tandfonline.com/journals/ucbs20

# SOME PROPERTIES OF THE 3 n 1 FUNCTION

### RANAN B. BANERJI

To cite this article: RANAN B. BANERJI (1996) SOME PROPERTIES OF THE 3 n 1 FUNCTION, Cybernetics &amp; Systems, 27:5, 473-486, DOI: 10.1080/019697296126426

To link to this article: https://doi.org/10.1080/019697296126426

Published online: 15 Dec 2010.

Submit your article to this journal

Article views: 26

View related articles

Full Terms &amp; Conditions of access and use can be found at https://www.tandfonline.com/action/journalInformation?journalCode=ucbs20

#### SOME PROPERTIES OF THE 3 n + 1 FUNCTION

##### RANAN B. BANERJI Center for Machine Learning, Department of Mathematics and Computer Science, Saint Joseph’s University, Philadelphia, Pennsylvania, USA

The so-called 3n q 1 function takes odd integers n to 3n q 1 and even integers to nr 2. It appears that repeated applications of this function invariably reach 1. No proof of this is known. The present paper deals with some properties of this function, especially with respect to the way its behavior is reflected in binary and ternary representations of integers.

We define a function h on integers as follows:

3n q 1 if n is odd

hs n.s w nr2 ifniseven

An open question is, ``Is it true that given any integer n there exists k such that hks n. s 1? ’’ It is obvious that if k is such an integer then hkq 1s n. s 4, hkq 2s n. s 2, hkq 3s n. s 1. However, no cycle other than this 1-4-2-1 cycle has been found, nor has any integer been found that forms a counterexample to the statement above.

A survey of the efforts at shedding light on this problem has been written by Lagarias s 1985.. In what follows we propose to add a few more facts to those exhibited there.

Address correspondence to Ranan B. Banerji, Center for Machine Learning, Department of Mathematics and Computer Science, Saint Joseph’s University, 5600 City Avenue, Philadelphia, PA 19131. E-mail:rbanerji@ sju.edu

Cybernetics and Systems: An International Journal, 27:473 ] 486, 1996 Copyright Q 1996 Taylor &amp; Francis

0196-9722 ¤96 $12.00 + .00 473

Figure 1 illustrates a part of what is known as a Collatz tree of this function. It indicates the result of repeated applications of the function h to various integers. The graph indicates how various integers converge to 1. However, we shall also show that it contains information about the h function that leads to various insights and simplifications. It is not immediately clear, however, that these insights lead to the solution of the original problem.

##### MODIFICATIONS OF THE FUNCTION

Two facts appear from an examination of the Collatz tree if we fix attention on the number of times the h function is applied to an odd

- Figure 1. The so-called Collatz tree, showing the mapping on integers into integers induced by the 3n q 1 function.


number to obtain another odd number. The number 7 reduces to an odd number in two applications; so do 11 and 3. The reason is not far to seek. If n can be expressed as 4 k q 3 then 3n q 1 is 12 k q 10, which on division by 2 reduces to 6 k q 5, another odd number.

The other kind of odd number that can be expressed in the form 4 k q 1 shows more complex behavior. If k is even, then clearly 3n q 1 is 12 k q 4, which on two applications of h reduces to 3k q 1, an odd number. This is illustrated by the behavior of 9 and 17 in the Collatz graph. These reduce to an odd number in three steps. If k on the other hand is odd, then 3k q 1 is even and more division by 2 is possible. Comparing 13 and 53, in addition to illustrating this point, brings out another fact} that they converge, after divisions by 2, to the same odd number as 3 reduces to. This also follows simply, since 3s 4k q 1. q 1 s

- 4s 3k q 1., and so if k reduces to an odd number in s steps, then 4k q 1 reduces to the same odd number in s q 2 steps.


Since all even numbers reduce in a trivial way to odd numbers after a finite number of applications of h, the behavior of the h function may as well be studied just in terms of its effect of reducing odd numbers to odd numbers after a finite number of applications. Even here, the most interesting behavior is on numbers of the form 4 k q 3 and of the form 4 k q 1 with k even. The behavior of h on numbers of the form 4 k q 1 with k odd can easily be deduced from its behavior on k.

These facts allow us to reduce Collatz graphs to the much more simplified form shown in Figure 2. From what has gone above one can reconstruct much of the original Collatz graph by recalling three facts:

- 1. If n is of the form 4 k q 3 then 3n q 1 is divided only by 2 before reducing to an odd number, which will naturally be greater than n in these cases.
- 2. If n is of the form 4 k q 1 with k even then 3n q 1 needs to be divided by 4 before it is an odd number, which thus is less than n except in the trivial case in which k is 0.
- 3. If n reduces to m then 4 n q 1 reduces to m also.


Thus, looking at the graph in Figure 2, we know, for instance, that 9 reduces to 7 in 3 steps and 11 reduces to 17 in 2 steps. We also know that 1 reduces to 1 in three steps, 5 reduces to 1 in 5 steps, and 21 reduces to 1 in 7 steps.

- Figure 2. The compressed Collatz tree, restricted to odd integers, with intermediate even integers suppressed.


The other matter of interest about Figure 2 is that there is no number that reduces to 3, 9, 15, or 21. The reason for this is also quite clear: there is no number of the form 3n q 1 that, after a finite number of divisions by 2, reduces to a number of the form 3m. We shall have much more to say about this matter in a later section.

In the next section we shall consider some implications of what has gone above to consider how the h function’s behavior is reflected in its effects on the binary representations of integers.

##### BINARY REPRESENTATION

The best way to see the effect of the h function on the binary representations of integers would be to study odd integers of the form

- 2 n y 1. hs 2 n y 1. s 3s 2 n y 1. q 1 s s 2 q 1.2 n y 2 s 2s 2 n q s 2ny 1 y 1..


so that

h2 s 2n y 1. s 2 n q s 2ny 1 y 1.

If we represent 2 n y 1 as the binary number

011 . . . n times . . . 11

then hs 2n y 1. has the form

1011 . . . n y 1 times . . . 10

and h2s 2 n y 1. has the form

1011 . . . s n y 1. times . . . 1

So a 1 has appeared at the left of the 0 and the number of zeros to the right of the zero is reduced by 1.

This clearly indicates why an integer of the form 4 n q 3 reduces after two applications of h to another odd number greater than the original number.

One could also describe the result of one application of h as, ``A 1 appears to the left of the 0 and the extreme right 1 is replaced by a 0.’’

Let us now modify the h function to the following function defined on all integers: fs n. s 3n q 1, which we can also write in the following s perhaps more insightful. form:

fs n.s w 3hns nq. 1 ififnnisisoddeven

f is interesting because of its effect on an even integer of the form 2 n:

f s 2 n. s 3.2n q 1 s s 2 q 1.2n q 1 s 2 nq 1 q 2n q 1

In binary form, f changes

100 . . . n times . . . 00

to

1100 . . . s n y 1. times . . . 01

which is an exact analog of the 2 n y 1 case, to wit, ``A 1 appears to the left of the 1 and the extreme right 0 is replaced by 1.’’ The 0 and the 1 to the extreme right behave symmetrically for odd and even numbers; a

- 1 appears to the extreme left in both cases. The effect of the 1 to the extreme left can be formally described


best by showing the result of applying f to integers of the form

x.2 kq 1 q 2 k y 1 and x.2 kq 1 q 2 k

to obtain

- 3s x.2kq 1 q 2 k y 1. q 1 s s 3 xq 1.2kq 1 q 2s 2 ky 1 y 1.


and

- 3s x.2kq 1 q 2 k. q 1 s s 3 xq 1.2kq 1 q 2 k q 1


which we can write in slightly more insightful forms

f s x.2kq 1 q 2k y 1. s f s x..2kq 1 q 2s 2ky 1 y 1.

and

f s x.2kq 1 q 2k . s f s x..2kq 1 q 2k q 1

So, whether we are dealing with the binary representation of an even or an odd integer, in the rightmost segment the last 0 s 1. becomes a 1 s 0. and the part to the left of the first original 1 s 0. undergoes an identical process.

An example of a repeated application of this process may be useful. Consider the case of hs 53. s fs 53. s 160, changing 0110101 to 10100000.

Clearly the zeros at the end will be removed by a sequence of applications of h. These applications clearly are not of any major consequence, so in what follows we shall introduce other functions that more exactly reflect the tree in Figure 2. Meanwhile, an important corollary of the above discussions can be seen to lead to the following important fact, which shortens the calculation of the h function even more than those indicated in the preceding section.

###### Proposition 1: If n is of the form x.2mq 1 q 2 m y 1 then h2ms n. s f ms x.

Unfortunately, the form of the f function, even following the binary notation, has not clarified the problem any further than that given by Proposition 1. So we shall shift our attention to the function that represents the function illustrated by Figure 2, defined as taking odd numbers into odd numbers

gs n. s s 3n q 1.r 2 k

where k is the integer that leaves the right-hand side odd.

As can be seen in Figure 2, g is a many-one function and so does not have a well-defined inverse. However, as our discussion earlier has shown, most of the information about the tree can be obtained by concentrating on numbers of the form 4 n q 3 and of the form 4 n q 1 with n even. The value of gs 4n q 1. with n odd is identical to the value of gs n.. Thus the most interesting integer in gy1s n. is the one that is not of the form 4 k q 1 with k odd, that is, not of the form 8 k q 5.

In what follows we shall define gy 1s n. to be the unique integer t such that gs t. s n and t cannot be written in the form 8k q 5 for any integer k.

One could express the original unproven conjecture about the 3n q 1 function by the following statement: ``Any odd integer reduces, after a finite number of applications of g, to 1.’’

In the rest of the paper we shall concentrate more on the function gy1 in the hope of shedding further light on the above statement. If one defines d to be the function that maps n to 4 n q 1, then the statement can be seen to be equivalent to the following unproven proposition.

###### Proposition 2: Any odd integer can be written in the form

gym k dlk ? ? ? gym 2 dl2 gym1 dl1s 1.

for some finite k where m i 0 0 and li 0 0 for each i s k 0 i 0 1..

Although Proposition 2 is really a conjecture, the following one is not.

###### Proposition 3: Given any integer k there exists an integer n such that gks n. s 1.

Actually, there is an infinite number of such integers n. The proof can be sketched as follows. One can go ``up’’ the tree from 5 s recalling that gs 5. s 1. along gy1 until either one has gone up k steps or gy 1 is undefined. In the latter case, if the present integer reached is t, one goes to the next ``branch’’ of the tree, that is, to 4 t q 1 and repeats the same ascent process.

In the next section we shall try to investigate the properties of gy1, mostly in terms of the ternary representation of numbers.

##### MOSTLY TERNARY

Using the definition of gy1 as a function as in the last section, we recall that gy1s 3k. is undefined for all k. One can recall also that gs n. is the same as h3s n. when n is of the form 4k q 1 with k even and of the form h2s n. when k is of the form 4k q 3. In the first case gs 4k q 1. s 3k q 1 and in the second case gs 3k q 2. s 6k q 5 s 3s 2 k q 1. q 2 s 3k9 q 2. Hence gy1s 3k q 1. s 4k q 1 when k is even s and only then since else 3k q 1 is even and so gy1 is undefined.. gy1s 3k9 q 2. is defined only when k9 is of the form 2 k q 1 s otherwise 3k9 q 2 is even., and in that case 4k q 3 should be written in the form 2s 2 k q 1. q 1 s

- 2 k9 q 1. Thus we have gy1s 3k q 1. s 4k q 1 and gy1s 3k q 2. s 2 k q 1 whenever gy1 is defined.


If we are interested in applying gy1 repeatedly, we need to know what form the integers 4 k q 1 and 2 k q 1 would take with respect to the remainder for a number k when divided by 3, that is, the least significant digit in the ternary representation of the integer k. This importance of ternary representations goes further} the following calculations will show that the ternary representation of gy1s k. is very easy to calculate in terms of the ternary representation of k and thus, in turn, sheds light on the effect of repeated applications of gy1.

To find the remainder of 4 n q 1 when divided by 3 we have to consider what the reminder is when n itself is divided by 3, that is, whether n itself is of the form 3k, 3k q 1, or 3k q 2. Note the following:

- 4s 3k q 0. q 1 s 3s 4k. q 1


- 4s 3k q 1. q 1 s 3s 4k q 1. q 2


- 4s 3k q 2. q 1 s 3s 4k q 3. q 0


So gy1s 3n q 1. s 4n q 1 would have its least significant digit determined by the above equations in terms of the least significant digit of k. Also, the more significant digits of 4 n q 1 would be determined by the effect of the functions 4 k q 1, 4 k, and 4 k q 3 on k. The effect of the first of these has already been worked out. The effects of the second one are seen below:

- 4s 3k q 0. s 3s 4k. q 0
- 4s 3k q 1. s 3s 4k q 1. q 1
- 4s 3k q 2. s 3s 4k q 2. q 2


and the effects of the third one are

- 4s 3k q 0. q 3 s 3s 4k q 1. q 0
- 4s 3k q 1. q 3 s 3s 4k q 2. q 1
- 4s 3k q 2. q 3 s 3s 4k q 3. q 2


Having calculated the effect of 4 k and 4 k q 3 above, we are left with the calculation of the effect of 4 k q 2, a new function that has appeared on the right-hand side

- 4s 3k q 0. q 2 s 3s 4k. q 2
- 4s 3k q 1. q 2 s 3s 4k q 2. q 0
- 4s 3k q 2. q 2 s 3s 4k q 3. q 1


These 12 equations completely determine the successive digits of the ternary representation of gy1s 3n q 1. in terms of the ternary representation of n. Similarly, the following six equations determine the ternary representation of gy1s 3n q 2. in terms of the ternary representation of n.

- 2s 3k q 0. q 1 s 3s 2 k. q 1
- 2s 3k q 1. q 1 s 3s 2 k q 1. q 0


- 2s 3k q 2. q 1 s 3s 2 k q 1. q 2


- 2s 3k q 0. s 3s 2 k. q 0
- 2s 3k q 1. s 3s 2 k. q 2
- 2s 3k q 2. s 3s 2 k q 1. q 1


The representation of gy1s n. in terms of that of n can be calculated from the above 18 equations. The process can be looked upon as mechanized by the automata-theoretic s Hopcroft &amp; Ullman, 1979. representation in Figure 3. In the initial state l , an input of 1 or 2 produces an empty output s l . and determines which part of the automaton is to be considered next; that is, an input of 1 moves the system to the state 4 n q 1 and an input of 2 moves it to the state 2 n q 1. In these states the corresponding functions are applied to the quotient on division of the number by three, that is, on the more significant digits before the 1 and 2. Each transition line between the states is labeled by ir j denoting the fact that an input of i produces an output of j. The next ``state’’ determines the function to be applied to the quotient as described in the case of the first digit.

- Figure 3. The automata-theoretic description of the inverse to the g function, considered as a mapping on ternary strings into ternary strings.


The automaton picture tells us that

gy1s 00111. s 0122

gy1s 00122. s 0102

which is merely an iteration of what we already know from Figure 2, that is,

gs 17. s 13

gs 11. s 17

The main reason for our invoking these calculations here is that it tells us something about gy1, to wit that many odd numbers s and perhaps all, although at present that is only a conjecture. reduce to a multiple of 3 after a finite number of applications of gy 1, so that no further application of gy1 is possible. We shall make the claim precise by the following definition and theorem.

Definition 1: A ternary sequence x is called k-terminating if for any ternary sequence y, the integer n represented by yx reduces to a multiple of 3 after k applications of gy1 or has a k-terminating prefix with k - n.

Theorem 1: Any ternary sequence x of n digits is either s n y 1.terminating or there is a ternary digit d such that the sequence dx is n-terminating.

Proof: For the case n s 1, it is obvious that any sequence y0 represents a multiple of 3, that is, reduces to a multiple of 3 after 0 applications of gy1. The calculations shown by Figure 3 also show that any string of the form y12 and y21 reduces to a string ending in 0 after one application of gy1.

Let x be an arbitrary string of length n. If x is s n y 1.-terminating, there is nothing to prove. Else, given any string y, yx reduces to a string y9 x9 where x9 is a string of length s n y 1. obtained from x by the above calculation. If x9 is s n y 2.-terminating, then gy 1s yx. s y9 x9 and x9 is s n y 2.-terminating and so yx reduces to a multiple of 3 after s n y 1. applications of gy1.

If x9 is not s n y 2.-terminating, then by the induction hypothesis there is a digit d9 such that d9 x9 is s n y 1.-terminating. Since the input-output relation for each state depicted in Figure 3 is one-one, there is a digit d such that gy1s dx. s d9 x9 . Since d9 x9 is s n y 1.terminating dx is n-terminating. v

The automaton of Figure 3 gives us a nice way to calculate the numbers on the leftmost branch of any node of the tree in Figure 2. One can, of course, make the same calculation from any son of that node other than the leftmost son. However, it might reduce work if there was an easy way to convert the numbers on the left branches to those on the other branches directly. Moreover, it might give us a handle on calculating the integers m i and li in Proposition 2. In what follows we shall describe some of the attempts made to do this. Some of them lead to interesting binary interpretations.

We have already seen that the nodes at the end of the successive branches from a common node are related as n to 4 n q 1; that is, attaching a 01 to the right of the binary representation of the node on the left yields the binary representation of the node on the right. When we investigate similar relationships by moving farther up these two branches, two cases arise:

- Case A: n is of the form 3k q 1. Then its ``brother’’ is 4 n q 1 s 12 k q 5 s 3s 4k q 1. q 2. When we apply gy1 to these two numbers we get 4k q 1 in the first case and 2s 4k q 1. q 1 in the second. So just as the brother of n was 4 n q 1, the ``first cousin’’ of n is 2 n q 1; that is, the binary representation of the first cousin of n is obtained by adding a 1 to the right of the binary representation of n.
- Case B: If n is of the form 3k q 2 so that gy1s n. s 2 k q 1, the brother of n is 4n q 1 s 3s 4k q 3., which is a multiple of 3, and consequently gy1s n. has no first cousin to the immediate right. However, the next branch of the tree, 12s 4k q 3. q 1, can be written as


- 3s 16 k q 12. q 1 and hence when we apply gy1 to it we obtain
- 4s 16 k q 12. q 1 s 32s 2 k q 1. q 17. So the binary representation of this ``next first cousin’’ of n is obtained by attaching 10001 to the representation of n.


This analysis can be extended to ``second cousins’’ also. In case A, where the cousin of n is 2 n q 1, we have to investigate two cases again.

- Case AA: n is of the form 3k q 1. Here 2 n q 1 s 6 k q 3, which is a multiple of 3, and so the first cousin of n has no ``child’’ and thus the second cousin of gy1s n. is undefined.
- Case AB: n is of the form 3k q 2. Then 2n q 1 s 6k q 5 s 3s 2 k q 1. q 2, so that its child is 2s 2 k q 1. q 1. But the child of 3k q 2 is gy1s 3k q 2. s 2 k q 1, and so the second cousin of gy1s n. is again 2 gy1s n. q 1. Thus as long as n is of the form 3k q 2, gy1s n. going up the main branch will continue to yield 2 gy1s n. q 1 as the cousin.


A similar analysis for case B yields the following.

- Case BA: Here the cousin of n is 32 n q 17. If n is of the form 3k q 1 then gy1s n. s 4k q 1 and the cousin of n is 32s 3k q 1. q 17 s 96 k q 49 s 3s 32 k q 16. q 1 so that gy1s 32 n q 17. s 4s 32 k q 16. q 1 s 32s 4k q 2. q 1. So the cousin of gy1s n. is 32s gy1s n. q 1. q 1. In this case the binary representation of the cousin is obtained by changing all the less significant digits up to the first 0 and then attaching 00001. Not as simple as cases A and B.
- Case BB: If n is of the form 3k q 2 then its cousin 32s 3k q 2. q 17 is 3.32 k q 81, which is a multiple of 3, and hence gy1s n. has no cousin.


So as we go up the tree, cousins drop off in cases AA and BB. Case AB proceeds quite regularly, with cousins of n being 2 n q 1 until case AA occurs and the cousin drops off with a multiple of 3. Case BA is somewhat more complex, although within reason, but there is no regularity as in case AB. This increase in complexity without further regularity continues along branches BAA and BAB, where the third cousins of n are 16s n q 1. q 11 and 64s n q 1. q 1, respectively. We have not investigated these branches any further.

Figure 4 exhibits the binary representations of some parts of the tree shown in Figure 2. To follow the binary representations one should recall that if x is the binary representation of n then that of

- 4 n q 1 is x01, that of 2 n q 1 is x1, that of 32 n q 17 is x10001, that of


- 32s n q 1. q 1 is x9 00001, and that of 16s n q 1. q 11 is x9 1011. In the last two, x9 is obtained from x by changing all the less significant bits until the first 0.


Figure 4. The enhancement of Figure 2 with binary representation of the integers involved. It illustrates the maps from the main branch of the tree to other branches.

There are many examples of cases A and B in the figure; among these are the brothers of 1, those of 3, and those of 7. Case AB can be seen in the branches ascending from 13 and 53, as also in the relation between 9 and 19. Case BA is seen with 25 and 833 and case BAA with

- 33 and 555. Not enough of the tree has been searched yet for an example of case BAB.


##### REFERENCES

Lagarias, J. C. 1985. The 3 xq 1 problem and its generalizations. Am. Math. Monthly, 92:3. Hopcroft, J. E., and J. D. Ullman. 1979. Introduction to automata theory, languages and computation. Reading, MA: Addison Wesley.

