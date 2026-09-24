## SOME PROPERTIES OF THE 3 n 1 FUNCTION

RANAN B. BANERJI

To cite this article: RANAN B. BANERJI (1996) SOME PROPERTIES OF THE 3 n 1 FUNCTION, Cybernetics & Systems, 27:5, 473-486, DOI: [10.1080/019697296126426](https://doi.org/10.1080/019697296126426)

To link to this article: <https://doi.org/10.1080/019697296126426>

Published online: 15 Dec 2010.

Submit your article to this journal 

Article views: 26

View related articles 

---

# SOME PROPERTIES OF THE $3n + 1$ FUNCTION

---

RANAN B. BANERJI

Center for Machine Learning, Department of Mathematics and Computer Science, Saint Joseph's University, Philadelphia, Pennsylvania, USA

The so-called  $3n + 1$  function takes odd integers  $n$  to  $3n + 1$  and even integers to  $n/2$ . It appears that repeated applications of this function invariably reach 1. No proof of this is known. The present paper deals with some properties of this function, especially with respect to the way its behavior is reflected in binary and ternary representations of integers.

We define a function  $h$  on integers as follows:

$$h(n) = \begin{cases} 3n + 1 & \text{if } n \text{ is odd} \\ n/2 & \text{if } n \text{ is even} \end{cases}$$

An open question is, "Is it true that given any integer  $n$  there exists  $k$  such that  $h^k(n) = 1$ ?" It is obvious that if  $k$  is such an integer then  $h^{k+1}(n) = 4$ ,  $h^{k+2}(n) = 2$ ,  $h^{k+3}(n) = 1$ . However, no cycle other than this 1-4-2-1 cycle has been found, nor has any integer been found that forms a counterexample to the statement above.

A survey of the efforts at shedding light on this problem has been written by Lagarias (1985). In what follows we propose to add a few more facts to those exhibited there.

Address correspondence to Ranan B. Banerji, Center for Machine Learning, Department of Mathematics and Computer Science, Saint Joseph's University, 5600 City Avenue, Philadelphia, PA 19131. E-mail: rbanerji@sju.edu

Figure 1 illustrates a part of what is known as a Collatz tree of this function. It indicates the result of repeated applications of the function  $h$  to various integers. The graph indicates how various integers converge to 1. However, we shall also show that it contains information about the  $h$  function that leads to various insights and simplifications. It is not immediately clear, however, that these insights lead to the solution of the original problem.

## MODIFICATIONS OF THE FUNCTION

Two facts appear from an examination of the Collatz tree if we fix attention on the number of times the  $h$  function is applied to an odd

**Figure 1.** The so-called Collatz tree, showing the mapping on integers into integers induced by the  $3n + 1$  function.

number to obtain another odd number. The number 7 reduces to an odd number in two applications; so do 11 and 3. The reason is not far to seek. If  $n$  can be expressed as  $4k + 3$  then  $3n + 1$  is  $12k + 10$ , which on division by 2 reduces to  $6k + 5$ , another odd number.

The other kind of odd number that can be expressed in the form  $4k + 1$  shows more complex behavior. If  $k$  is even, then clearly  $3n + 1$  is  $12k + 4$ , which on two applications of  $h$  reduces to  $3k + 1$ , an odd number. This is illustrated by the behavior of 9 and 17 in the Collatz graph. These reduce to an odd number in three steps. If  $k$  on the other hand is odd, then  $3k + 1$  is even and more division by 2 is possible. Comparing 13 and 53, in addition to illustrating this point, brings out another fact—that they converge, after divisions by 2, to the same odd number as 3 reduces to. This also follows simply, since  $3(4k + 1) + 1 = 4(3k + 1)$ , and so if  $k$  reduces to an odd number in  $s$  steps, then  $4k + 1$  reduces to the same odd number in  $s + 2$  steps.

Since all even numbers reduce in a trivial way to odd numbers after a finite number of applications of  $h$ , the behavior of the  $h$  function may as well be studied just in terms of its effect of reducing odd numbers to odd numbers after a finite number of applications. Even here, the most interesting behavior is on numbers of the form  $4k + 3$  and of the form  $4k + 1$  with  $k$  even. The behavior of  $h$  on numbers of the form  $4k + 1$  with  $k$  odd can easily be deduced from its behavior on  $k$ .

These facts allow us to reduce Collatz graphs to the much more simplified form shown in Figure 2. From what has gone above one can reconstruct much of the original Collatz graph by recalling three facts:

1. 1. If  $n$  is of the form  $4k + 3$  then  $3n + 1$  is divided only by 2 before reducing to an odd number, which will naturally be greater than  $n$  in these cases.
2. 2. If  $n$  is of the form  $4k + 1$  with  $k$  even then  $3n + 1$  needs to be divided by 4 before it is an odd number, which thus is less than  $n$  except in the trivial case in which  $k$  is 0.
3. 3. If  $n$  reduces to  $m$  then  $4n + 1$  reduces to  $m$  also.

Thus, looking at the graph in Figure 2, we know, for instance, that 9 reduces to 7 in 3 steps and 11 reduces to 17 in 2 steps. We also know that 1 reduces to 1 in three steps, 5 reduces to 1 in 5 steps, and 21 reduces to 1 in 7 steps.

**Figure 2.** The compressed Collatz tree, restricted to odd integers, with intermediate even integers suppressed.

The other matter of interest about Figure 2 is that there is no number that reduces to 3, 9, 15, or 21. The reason for this is also quite clear: there is no number of the form  $3n + 1$  that, after a finite number of divisions by 2, reduces to a number of the form  $3m$ . We shall have much more to say about this matter in a later section.

In the next section we shall consider some implications of what has gone above to consider how the  $h$  function's behavior is reflected in its effects on the binary representations of integers.

## BINARY REPRESENTATION

The best way to see the effect of the  $h$  function on the binary representations of integers would be to study odd integers of the form  $2^n - 1$ .

$$h(2^n - 1) = 3(2^n - 1) + 1 = (2 + 1)2^n - 2 = 2(2^n + (2^{n-1} - 1))$$

$$h^2(2^n - 1) = 2^n + (2^{n-1} - 1)$$

If we represent  $2^n - 1$  as the binary number

011 ...  $n$  times ... 11

then  $h(2^n - 1)$  has the form

1011 ...  $n - 1$  times ... 10

and  $h^2(2^n - 1)$  has the form

1011 ...  $(n - 1)$  times ... 1

So a 1 has appeared at the left of the 0 and the number of zeros to the right of the zero is reduced by 1.

This clearly indicates why an integer of the form  $4n + 3$  reduces after two applications of  $h$  to another odd number greater than the original number.

One could also describe the result of one application of  $h$  as, “A 1 appears to the left of the 0 and the extreme right 1 is replaced by a 0.”

Let us now modify the  $h$  function to the following function defined on all integers:  $f(n) = 3n + 1$ , which we can also write in the following (perhaps more insightful) form:

$$f(n) = \begin{cases} h(n) & \text{if } n \text{ is odd} \\ 3n + 1 & \text{if } n \text{ is even} \end{cases}$$

 $f$  is interesting because of its effect on an even integer of the form  $2^n$ :

$$f(2^n) = 3.2^n + 1 = (2 + 1)2^n + 1 = 2^{n+1} + 2^n + 1$$

In binary form,  $f$  changes

100 ...  $n$  times ... 00

which is an exact analog of the  $2^n - 1$  case, to wit, “A 1 appears to the left of the 1 and the extreme right 0 is replaced by 1.” The 0 and the 1 to the extreme right behave symmetrically for odd and even numbers; a 1 appears to the extreme left in both cases.

The effect of the 1 to the extreme left can be formally described best by showing the result of applying  $f$  to integers of the form

$$x.2^{k+1} + 2^k - 1 \quad \text{and} \quad x.2^{k+1} + 2^k$$

to obtain

$$3(x.2^{k+1} + 2^k - 1) + 1 = (3x + 1)2^{k+1} + 2(2^{k-1} - 1)$$

and

$$3(x.2^{k+1} + 2^k) + 1 = (3x + 1)2^{k+1} + 2^k + 1$$

which we can write in slightly more insightful forms

$$f(x.2^{k+1} + 2^k - 1) = f(x).2^{k+1} + 2(2^{k-1} - 1)$$

and

$$f(x.2^{k+1} + 2^k) = f(x).2^{k+1} + 2^k + 1$$

So, whether we are dealing with the binary representation of an even or an odd integer, in the rightmost segment the last 0 (1) becomes a 1 (0) and the part to the left of the first original 1 (0) undergoes an identical process.

An example of a repeated application of this process may be useful. Consider the case of  $h(53) = f(53) = 160$ , changing 0110101 to 1010000.

Clearly the zeros at the end will be removed by a sequence of applications of  $h$ . These applications clearly are not of any major consequence, so in what follows we shall introduce other functions that more exactly reflect the tree in Figure 2. Meanwhile, an important corollary of the above discussions can be seen to lead to the following important fact, which shortens the calculation of the  $h$  function even more than those indicated in the preceding section.

**Proposition 1:** If  $n$  is of the form  $x.2^{m+1} + 2^m - 1$  then  $h^{2m}(n) = f^m(x)$ 

Unfortunately, the form of the  $f$  function, even following the binary notation, has not clarified the problem any further than that given by Proposition 1. So we shall shift our attention to the function that represents the function illustrated by Figure 2, defined as taking odd numbers into odd numbers

$$g(n) = (3n + 1)/ 2^k$$

where  $k$  is the integer that leaves the right-hand side odd.

As can be seen in Figure 2,  $g$  is a many-one function and so does not have a well-defined inverse. However, as our discussion earlier has shown, most of the information about the tree can be obtained by concentrating on numbers of the form  $4n + 3$  and of the form  $4n + 1$  with  $n$  even. The value of  $g(4n + 1)$  with  $n$  odd is identical to the value of  $g(n)$ . Thus the most interesting integer in  $g^{-1}(n)$  is the one that is not of the form  $4k + 1$  with  $k$  odd, that is, not of the form  $8k + 5$ .

In what follows we shall define  $g^{-1}(n)$  to be the unique integer  $t$  such that  $g(t) = n$  and  $t$  cannot be written in the form  $8k + 5$  for any integer  $k$ .

One could express the original unproven conjecture about the  $3n + 1$  function by the following statement: “Any odd integer reduces, after a finite number of applications of  $g$ , to 1.”

In the rest of the paper we shall concentrate more on the function  $g^{-1}$  in the hope of shedding further light on the above statement. If one defines  $d$  to be the function that maps  $n$  to  $4n + 1$ , then the statement can be seen to be equivalent to the following unproven proposition.

**Proposition 2:** Any odd integer can be written in the form

$$g^{-m_k} d^{l_k} \dots g^{-m_2} d^{l_2} g^{-m_1} d^{l_1} (1)$$

for some finite  $k$  where  $m_i \geq 0$  and  $l_i \geq 0$  for each  $i$  ( $k \geq i \geq 1$ ).

Although Proposition 2 is really a conjecture, the following one is not.

**Proposition 3:** Given any integer  $k$  there exists an integer  $n$  such that  $g^k(n) = 1$ .

Actually, there is an infinite number of such integers  $n$ . The proof can be sketched as follows. One can go “up” the tree from 5 (recalling that  $g(5) = 1$ ) along  $g^{-1}$  until either one has gone up  $k$  steps or  $g^{-1}$  is undefined. In the latter case, if the present integer reached is  $t$ , one goes to the next “branch” of the tree, that is, to  $4t + 1$  and repeats the same ascent process.

In the next section we shall try to investigate the properties of  $g^{-1}$ , mostly in terms of the ternary representation of numbers.

## MOSTLY TERNARY

Using the definition of  $g^{-1}$  as a function as in the last section, we recall that  $g^{-1}(3k)$  is undefined for all  $k$ . One can recall also that  $g(n)$  is the same as  $h^3(n)$  when  $n$  is of the form  $4k + 1$  with  $k$  even and of the form  $h^2(n)$  when  $k$  is of the form  $4k + 3$ . In the first case  $g(4k + 1) = 3k + 1$  and in the second case  $g(3k + 2) = 6k + 5 = 3(2k + 1) + 2 = 3k' + 2$ . Hence  $g^{-1}(3k + 1) = 4k + 1$  when  $k$  is even (and only then since else  $3k + 1$  is even and so  $g^{-1}$  is undefined).  $g^{-1}(3k' + 2)$  is defined only when  $k'$  is of the form  $2k + 1$  (otherwise  $3k' + 2$  is even), and in that case  $4k + 3$  should be written in the form  $2(2k + 1) + 1 = 2k' + 1$ . Thus we have  $g^{-1}(3k + 1) = 4k + 1$  and  $g^{-1}(3k + 2) = 2k + 1$  whenever  $g^{-1}$  is defined.

If we are interested in applying  $g^{-1}$  repeatedly, we need to know what form the integers  $4k + 1$  and  $2k + 1$  would take with respect to the remainder for a number  $k$  when divided by 3, that is, the least significant digit in the ternary representation of the integer  $k$ . This importance of ternary representations goes further—the following calculations will show that the ternary representation of  $g^{-1}(k)$  is very easy to calculate in terms of the ternary representation of  $k$  and thus, in turn, sheds light on the effect of repeated applications of  $g^{-1}$ .

To find the remainder of  $4n + 1$  when divided by 3 we have to consider what the remainder is when  $n$  itself is divided by 3, that is, whether  $n$  itself is of the form  $3k$ ,  $3k + 1$ , or  $3k + 2$ . Note the following:

$$4(3k + 0) + 1 = 3(4k) + 1$$

$$4(3k + 1) + 1 = 3(4k + 1) + 2$$

$$4(3k + 2) + 1 = 3(4k + 3) + 0$$

So  $g^{-1}(3n + 1) = 4n + 1$  would have its least significant digit determined by the above equations in terms of the least significant digit of  $k$ . Also, the more significant digits of  $4n + 1$  would be determined by the effect of the functions  $4k + 1$ ,  $4k$ , and  $4k + 3$  on  $k$ . The effect of the first of these has already been worked out. The effects of the second one are seen below:

$$4(3k + 0) = 3(4k) + 0$$

$$4(3k + 1) = 3(4k + 1) + 1$$

$$4(3k + 2) = 3(4k + 2) + 2$$

and the effects of the third one are

$$4(3k + 0) + 3 = 3(4k + 1) + 0$$

$$4(3k + 1) + 3 = 3(4k + 2) + 1$$

$$4(3k + 2) + 3 = 3(4k + 3) + 2$$

Having calculated the effect of  $4k$  and  $4k + 3$  above, we are left with the calculation of the effect of  $4k + 2$ , a new function that has appeared on the right-hand side

$$4(3k + 0) + 2 = 3(4k) + 2$$

$$4(3k + 1) + 2 = 3(4k + 2) + 0$$

$$4(3k + 2) + 2 = 3(4k + 3) + 1$$

These 12 equations completely determine the successive digits of the ternary representation of  $g^{-1}(3n + 1)$  in terms of the ternary representation of  $n$ . Similarly, the following six equations determine the ternary representation of  $g^{-1}(3n + 2)$  in terms of the ternary representation of  $n$ .

$$2(3k + 0) + 1 = 3(2k) + 1$$

$$2(3k + 1) + 1 = 3(2k + 1) + 0$$

$$2(3k + 2) + 1 = 3(2k + 1) + 2$$

$$2(3k + 0) = 3(2k) + 0$$

$$2(3k + 1) = 3(2k) + 2$$

$$2(3k + 2) = 3(2k + 1) + 1$$

The representation of  $g^{-1}(n)$  in terms of that of  $n$  can be calculated from the above 18 equations. The process can be looked upon as mechanized by the automata-theoretic (Hopcroft & Ullman, 1979) representation in Figure 3. In the initial state  $\lambda$ , an input of 1 or 2 produces an empty output ( $\lambda$ ) and determines which part of the automaton is to be considered next; that is, an input of 1 moves the system to the state  $4n + 1$  and an input of 2 moves it to the state  $2n + 1$ . In these states the corresponding functions are applied to the quotient on division of the number by three, that is, on the more significant digits before the 1 and 2. Each transition line between the states is labeled by  $i/j$  denoting the fact that an input of  $i$  produces an output of  $j$ . The next “state” determines the function to be applied to the quotient as described in the case of the first digit.

**Figure 3.** The automata-theoretic description of the inverse to the  $g$  function, considered as a mapping on ternary strings into ternary strings.

$$g^{-1}(00111) = 0122$$

$$g^{-1}(00122) = 0102$$

which is merely an iteration of what we already know from Figure 2, that is,

$$g(17) = 13$$

$$g(11) = 17$$

The main reason for our invoking these calculations here is that it tells us something about  $g^{-1}$ , to wit that many odd numbers (and perhaps all, although at present that is only a conjecture) reduce to a multiple of 3 after a finite number of applications of  $g^{-1}$ , so that no further application of  $g^{-1}$  is possible. We shall make the claim precise by the following definition and theorem.

**Definition 1:** A ternary sequence  $x$  is called  $k$ -terminating if for any ternary sequence  $y$ , the integer  $n$  represented by  $yx$  reduces to a multiple of 3 after  $k$  applications of  $g^{-1}$  or has a  $k$ -terminating prefix with  $k < n$ .

**Theorem 1:** Any ternary sequence  $x$  of  $n$  digits is either  $(n - 1)$ -terminating or there is a ternary digit  $d$  such that the sequence  $dx$  is  $n$ -terminating.

**Proof:** For the case  $n = 1$ , it is obvious that any sequence  $y_0$  represents a multiple of 3, that is, reduces to a multiple of 3 after 0 applications of  $g^{-1}$ . The calculations shown by Figure 3 also show that any string of the form  $y_{12}$  and  $y_{21}$  reduces to a string ending in 0 after one application of  $g^{-1}$ .

Let  $x$  be an arbitrary string of length  $n$ . If  $x$  is  $(n - 1)$ -terminating, there is nothing to prove. Else, given any string  $y$ ,  $yx$  reduces to a string  $y'x'$  where  $x'$  is a string of length  $(n - 1)$  obtained from  $x$  by the above calculation. If  $x'$  is  $(n - 2)$ -terminating, then  $g^{-1}(yx) = y'x'$  and  $x'$  is  $(n - 2)$ -terminating and so  $yx$  reduces to a multiple of 3 after  $(n - 1)$  applications of  $g^{-1}$ .

If  $x'$  is not  $(n-2)$ -terminating, then by the induction hypothesis there is a digit  $d'$  such that  $d'x'$  is  $(n-1)$ -terminating. Since the input-output relation for each state depicted in Figure 3 is one-one, there is a digit  $d$  such that  $g^{-1}(dx) = d'x'$ . Since  $d'x'$  is  $(n-1)$ -terminating  $dx$  is  $n$ -terminating.  $\bullet$ 

The automaton of Figure 3 gives us a nice way to calculate the numbers on the leftmost branch of any node of the tree in Figure 2. One can, of course, make the same calculation from any son of that node other than the leftmost son. However, it might reduce work if there was an easy way to convert the numbers on the left branches to those on the other branches directly. Moreover, it might give us a handle on calculating the integers  $m_i$  and  $l_i$  in Proposition 2. In what follows we shall describe some of the attempts made to do this. Some of them lead to interesting binary interpretations.

We have already seen that the nodes at the end of the successive branches from a common node are related as  $n$  to  $4n+1$ ; that is, attaching a 01 to the right of the binary representation of the node on the left yields the binary representation of the node on the right. When we investigate similar relationships by moving farther up these two branches, two cases arise:

Case A:  $n$  is of the form  $3k+1$ . Then its “brother” is  $4n+1 = 12k+5 = 3(4k+1)+2$ . When we apply  $g^{-1}$  to these two numbers we get  $4k+1$  in the first case and  $2(4k+1)+1$  in the second. So just as the brother of  $n$  was  $4n+1$ , the “first cousin” of  $n$  is  $2n+1$ ; that is, the binary representation of the first cousin of  $n$  is obtained by adding a 1 to the right of the binary representation of  $n$ .

Case B: If  $n$  is of the form  $3k+2$  so that  $g^{-1}(n) = 2k+1$ , the brother of  $n$  is  $4n+1 = 3(4k+3)$ , which is a multiple of 3, and consequently  $g^{-1}(n)$  has no first cousin to the immediate right. However, the next branch of the tree,  $12(4k+3)+1$ , can be written as  $3(16k+12)+1$  and hence when we apply  $g^{-1}$  to it we obtain  $4(16k+12)+1 = 32(2k+1)+17$ . So the binary representation of this “next first cousin” of  $n$  is obtained by attaching 10001 to the representation of  $n$ .

This analysis can be extended to “second cousins” also. In case A, where the cousin of  $n$  is  $2n+1$ , we have to investigate two cases again.

Case AA:  $n$  is of the form  $3k + 1$ . Here  $2n + 1 = 6k + 3$ , which is a multiple of 3, and so the first cousin of  $n$  has no “child” and thus the second cousin of  $g^{-1}(n)$  is undefined.

Case AB:  $n$  is of the form  $3k + 2$ . Then  $2n + 1 = 6k + 5 = 3(2k + 1) + 2$ , so that its child is  $2(2k + 1) + 1$ . But the child of  $3k + 2$  is  $g^{-1}(3k + 2) = 2k + 1$ , and so the second cousin of  $g^{-1}(n)$  is again  $2g^{-1}(n) + 1$ . Thus as long as  $n$  is of the form  $3k + 2$ ,  $g^{-1}(n)$  going up the main branch will continue to yield  $2g^{-1}(n) + 1$  as the cousin.

A similar analysis for case B yields the following.

Case BA: Here the cousin of  $n$  is  $32n + 17$ . If  $n$  is of the form  $3k + 1$  then  $g^{-1}(n) = 4k + 1$  and the cousin of  $n$  is  $32(3k + 1) + 17 = 96k + 49 = 3(32k + 16) + 1$  so that  $g^{-1}(32n + 17) = 4(32k + 16) + 1 = 32(4k + 2) + 1$ . So the cousin of  $g^{-1}(n)$  is  $32(g^{-1}(n) + 1) + 1$ . In this case the binary representation of the cousin is obtained by changing all the less significant digits up to the first 0 and then attaching 00001. Not as simple as cases A and B.

Case BB: If  $n$  is of the form  $3k + 2$  then its cousin  $32(3k + 2) + 17$  is  $3.32k + 81$ , which is a multiple of 3, and hence  $g^{-1}(n)$  has no cousin.

So as we go up the tree, cousins drop off in cases AA and BB. Case AB proceeds quite regularly, with cousins of  $n$  being  $2n + 1$  until case AA occurs and the cousin drops off with a multiple of 3. Case BA is somewhat more complex, although within reason, but there is no regularity as in case AB. This increase in complexity without further regularity continues along branches BAA and BAB, where the third cousins of  $n$  are  $16(n + 1) + 11$  and  $64(n + 1) + 1$ , respectively. We have not investigated these branches any further.

Figure 4 exhibits the binary representations of some parts of the tree shown in Figure 2. To follow the binary representations one should recall that if  $x$  is the binary representation of  $n$  then that of  $4n + 1$  is  $x01$ , that of  $2n + 1$  is  $x1$ , that of  $32n + 17$  is  $x10001$ , that of  $32(n + 1) + 1$  is  $x'00001$ , and that of  $16(n + 1) + 11$  is  $x'1011$ . In the last two,  $x'$  is obtained from  $x$  by changing all the less significant bits until the first 0.

**Figure 4.** The enhancement of Figure 2 with binary representation of the integers involved. It illustrates the maps from the main branch of the tree to other branches.

There are many examples of cases A and B in the figure; among these are the brothers of 1, those of 3, and those of 7. Case AB can be seen in the branches ascending from 13 and 53, as also in the relation between 9 and 19. Case BA is seen with 25 and 833 and case BAA with 33 and 555. Not enough of the tree has been searched yet for an example of case BAB.

**REFERENCES**

Lagarias, J. C. 1985. The  $3x+1$  problem and its generalizations. *Am. Math. Monthly*, 92:3.  
 Hopcroft, J. E., and J. D. Ullman. 1979. *Introduction to automata theory, languages and computation*. Reading, MA: Addison Wesley.