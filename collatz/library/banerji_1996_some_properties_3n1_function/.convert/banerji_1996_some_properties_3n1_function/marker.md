## **Cybernetics & Systems**

**ISSN: 0196-9722 (Print) 1087-6553 (Online) Journal homepage: [www.tandfonline.com/journals/ucbs20](https://www.tandfonline.com/journals/ucbs20?src=pdf)**

# **SOME PROPERTIES OF THE 3 n 1 FUNCTION**

### **RANAN B. BANERJI**

**To cite this article:** RANAN B. BANERJI (1996) SOME PROPERTIES OF THE 3 n 1 FUNCTION, Cybernetics & Systems, 27:5, 473-486, DOI: [10.1080/019697296126426](https://www.tandfonline.com/action/showCitFormats?doi=10.1080/019697296126426)

**To link to this article:** <https://doi.org/10.1080/019697296126426>

| Published online: 15 Dec 2010.      |
|-------------------------------------|
| Submit your article to this journal |
| Article views: 26                   |
| View related articles               |

# SOME PROPERTIES OF THE 3n + 1 FUNCTION

#### RANAN B. BANERJI

Center for Machine Learning, Department of Mathematics and Computer Science, Saint Joseph's University, Philadelphia, Pennsylvania, USA

The so-called 3n + 1 function takes odd integers n to 3n + 1 and even integers to n/2. It appears that repeated applications of this function invariably reach 1. No proof of this is known. The present paper deals with some properties of this function, especially with respect to the way its behavior is reflected in binary and ternary representations of integers.

We define a function h on integers as follows:

$$h(n) = \begin{cases} 3n+1 & \text{if } n \text{ is odd} \\ n/2 & \text{if } n \text{ is even} \end{cases}$$

An open question is, "Is it true that given any integer n there exists k such that  $h^k(n) = 1$ ?" It is obvious that if k is such an integer then  $h^{k+1}(n) = 4$ ,  $h^{k+2}(n) = 2$ ,  $h^{k+3}(n) = 1$ . However, no cycle other than this 1-4-2-1 cycle has been found, nor has any integer been found that forms a counterexample to the statement above.

A survey of the efforts at shedding light on this problem has been written by Lagarias (1985). In what follows we propose to add a few more facts to those exhibited there.

Address correspondence to Ranan B. Banerji, Center for Machine Learning, Department of Mathematics and Computer Science, Saint Joseph's University, 5600 City Avenue, Philadelphia, PA 19131. E-mail:rbanerji@sju.edu

**47 4 R. B. BANERJI**

Figure 1 illustrate s a part of what is known as a Collatz tre e of this function. It indicates the re sult of repeated applications of the function *h* to various inte ge rs. The graph indicate s how various inte ge rs conve rge to 1. Howe ve r, we shall also show that it contains information about the *h* function that le ads to various insights and simplifications. It is not immediate ly clear, howe ve r, that these insights le ad to the solution of the original problem.

### **MOD IFICATIONS OF THE FUNCTION**

Two facts appear from an e xamination of the Collatz tree if we fix attention on the numbe r of time s the *h* function is applied to an odd

**Figu re 1.** The so-called Collatz tre e, showing the mapping on integers into integers induced by the 3 *n* q 1function.

numbe r to obtain another odd number. The numbe r 7 reduces to an odd numbe r in two applications; so do 11 and 3. The reason is not far to se ek. If *n* can be e xpressed as 4 *k* q 3 then 3 *n* q 1 is 12 *k* q 10, which on division by 2 reduces to 6 *k* q 5, anothe r odd number.

The other kind of odd numbe r that can be e xpre ssed in the form 4 *k* q 1 shows more complex behavior. If *k* is e ven, then cle arly 3 *n* q 1 is 12 *k* q 4, which on two applications of *h* reduce s to 3 *k* q 1, an odd numbe r. This is illustrated by the behavior of 9 and 17 in the Collatz graph. These reduce to an odd numbe r in three steps. If *k* on the othe r hand is odd, then 3*k* q 1 is e ven and more division by 2 is possible. Comparing 13 and 53, in addition to illustrating this point, brings out another fact}that the y conve rge , afte r divisions by 2, to the same odd numbe r as 3 reduce s to. This also follows simply, since 3s4 *k* q 1. q 1 s 4s3*k* q 1.,and so if *k* reduces to an odd number in *s* steps, then 4 *k* q 1 reduces to the same odd number in *s* q 2 steps.

Since all e ven numbers reduce in a trivial way to odd numbe rs after a finite numbe r of applications of *h*, the behavior of the *h* function may as we ll be studied just in te rms of its effect of reducing odd numbers to odd numbe rs after a finite number of applications. Eve n he re, the most inte resting behavior is on numbe rs of the form 4 *k* q 3 and of the form 4 *k* q 1 with *k* e ven. The behavior of *h* on numbers of the form 4 *k* q 1 with *k* odd can e asily be deduced from its behavior on *k*.

The se facts allow us to reduce Collatz graphs to the much more simplified form shown in Figure 2. From what has gone above one can re construct much of the original Collatz graph by re calling thre e facts:

- 1. If *n* is of the form 4*k* q 3 then 3 *n* q 1 is divided only by 2 be fore reducing to an odd numbe r, which will naturally be greater than *n* in the se case s.
- 2. If *n* is of the form 4 *k* q 1 with *k* eve n then 3 *n* q 1 ne eds to be divided by 4 before it is an odd numbe r, which thus is le ss than *n* except in the trivial case in which *k* is 0.
- 3. If *n* reduces to *m* then 4 *n* q 1 reduce s to *m* also.

Thus, looking at the graph in Figure 2, we know, for instance, that 9 reduces to 7 in 3 steps and 11 reduce s to 17 in 2 steps. We also know that 1 reduces to 1 in thre e steps, 5 reduces to 1 in 5 steps, and 21 reduces to 1 in 7 steps.

476 R. B. BANERJI

Figure 2. The compressed Collatz tree, restricted to odd integers, with intermediate even integers suppressed.

The other matter of interest about Figure 2 is that there is no number that reduces to 3, 9, 15, or 21. The reason for this is also quite clear: there is no number of the form 3n + 1 that, after a finite number of divisions by 2, reduces to a number of the form 3m. We shall have much more to say about this matter in a later section.

In the next section we shall consider some implications of what has gone above to consider how the h function's behavior is reflected in its effects on the binary representations of integers.

#### BINARY REPRESENTATION

The best way to see the effect of the h function on the binary representations of integers would be to study odd integers of the form  $2^n - 1$ .

$$h(2^{n}-1) = 3(2^{n}-1) + 1 = (2+1)2^{n} - 2 = 2(2^{n}+(2^{n-1}-1))$$

so that

$$h^{2}(2^{n}-1)=2^{n}+(2^{n-1}-1)$$

If we represent  $2^{n} - 1$  as the binary number

011...n times...11

then  $h(2^n - 1)$  has the form

1011...n - 1 times...10

and  $h^2(2^n - 1)$  has the form

1011...(n-1) times...1

So a 1 has appeared at the left of the 0 and the number of zeros to the right of the zero is reduced by 1.

This clearly indicates why an integer of the form 4n + 3 reduces after two applications of h to another odd number greater than the original number.

One could also describe the result of one application of h as, "A 1 appears to the left of the 0 and the extreme right 1 is replaced by a 0."

Let us now modify the h function to the following function defined on all integers: f(n) = 3n + 1, which we can also write in the following (perhaps more insightful) form:

$$f(n) = \begin{cases} h(n) & \text{if } n \text{ is odd} \\ 3n+1 & \text{if } n \text{ is even} \end{cases}$$

f is interesting because of its effect on an even integer of the form  $2^n$ :

$$f(2^n) = 3 \cdot 2^n + 1 = (2+1)2^n + 1 = 2^{n+1} + 2^n + 1$$

In binary form, f changes

 $100 \dots n \text{ times} \dots 00$ 

to

$$1100...(n-1)$$
 times...01

478 R. B. BANERJI

which is an exact analog of the  $2^n - 1$  case, to wit, "A 1 appears to the left of the 1 and the extreme right 0 is replaced by 1." The 0 and the 1 to the extreme right behave symmetrically for odd and even numbers; a 1 appears to the extreme left in both cases.

The effect of the 1 to the extreme left can be formally described best by showing the result of applying f to integers of the form

$$x \cdot 2^{k+1} + 2^k - 1$$
 and  $x \cdot 2^{k+1} + 2^k$ 

to obtain

$$3(x.2^{k+1} + 2^k - 1) + 1 = (3x + 1)2^{k+1} + 2(2^{k-1} - 1)$$

and

$$3(x \cdot 2^{k+1} + 2^k) + 1 = (3x + 1)2^{k+1} + 2^k + 1$$

which we can write in slightly more insightful forms

$$f(x.2^{k+1} + 2^k - 1) = f(x).2^{k+1} + 2(2^{k-1} - 1)$$

and

$$f(x.2^{k+1} + 2^k) = f(x).2^{k+1} + 2^k + 1$$

So, whether we are dealing with the binary representation of an even or an odd integer, in the rightmost segment the last 0 (1) becomes a 1 (0) and the part to the left of the first original 1 (0) undergoes an identical process.

An example of a repeated application of this process may be useful. Consider the case of h(53) = f(53) = 160, changing 0110101 to 10100000.

Clearly the zeros at the end will be removed by a sequence of applications of h. These applications clearly are not of any major consequence, so in what follows we shall introduce other functions that more exactly reflect the tree in Figure 2. Meanwhile, an important corollary of the above discussions can be seen to lead to the following important fact, which shortens the calculation of the h function even more than those indicated in the preceding section.

*<sup>m</sup>* <sup>q</sup> <sup>1</sup>*<sup>m</sup>* <sup>2</sup> *<sup>m</sup>* **Proposition 1:** If *n* is of the form *x*.2 q 2 y 1then *h* s *n*. s *m f* s *x*.

Unfortunately, the form of the *f* function, e ven following the binary notation, has not clarified the problem any furthe r than that given by Proposition 1. So we shall shift our attention to the function that represents the function illustrated by Figure 2, de fined as taking odd numbe rs into odd numbers

$$g(n) = (3n + 1)/2^k$$

whe re *k* is the inte ge r that le ave s the right-hand side odd.

As can be se en in Figure 2, *g* is a many-one function and so doe s not have a we ll-defined inve rse . Howe ve r, as our discussion earlier has shown, most of the information about the tree can be obtained by concentrating on numbe rs of the form 4 *n* q 3 and of the form 4 *n* q 1 with *n* e ven. The value of *g*s4 *n* q 1. with *n* odd is identical to the value s . <sup>y</sup> <sup>1</sup> of *g n* . Thus the most inte resting intege r in *g* s *n*. is the one that is not of the form 4 *k* q 1 with *k* odd, that is, not of the form 8*k* q 5.

<sup>y</sup> <sup>1</sup> In what follows we shall define *g* s *n* . to be the unique intege r *t* such that *g*s *t*. s *n* and *t* cannot be written in the form 8 *k* q 5 for any intege r *k*.

One could e xpress the original unproven conje cture about the 3 *n* q 1 function by the following statement: ``Any odd intege r reduce s, afte r a finite numbe r of applications of *g*, to 1.' '

In the rest of the paper we shall concentrate more on the function *g*<sup>y</sup> <sup>1</sup> in the hope of shedding furthe r light on the above statement. If one de fines *d* to be the function that maps *n* to 4 *n* q 1, then the statement can be seen to be equivalent to the following unproven proposition.

**Proposition 2:** Any odd intege r can be written in the form

$$g^{-m_k}d^{l_k}\cdots g^{-m_2}d^{l_2}g^{-m_1}d^{l_1}(1)$$

for some finite *k* where *m* 0 0 and *l* 0 0 for e ach *i*s *k* 0 *i* 0 1.. *i i*

Although Proposition 2 is really a conjecture , the following one is not.

**Proposition 3:** Given any intege r *k* the re e xists an inte ge r *n* such that *<sup>k</sup> g* s *n*. s 1.

**48 0 R. B. BANERJI**

Actually, the re is an infinite numbe r of such intege rs *n*. The proof can be sketched as follows. One can go ``up' ' the tree from 5srecalling s . . <sup>y</sup> <sup>1</sup> <sup>y</sup> <sup>1</sup> that *g* 5 s 1 along *g* until e ither one has gone up *k* steps or *g* is undefined. In the latte r case , if the pre sent intege r reached is *t*, one goe s to the ne xt ``branch' ' of the tree , that is, to 4 *t* q 1 and repe ats the same ascent process.

In the ne xt section we shall try to inve stigate the prope rtie s of *g*<sup>y</sup> <sup>1</sup> , mostly in terms of the ternary representation of numbe rs.

#### **MOSTLY TERNARY**

Using the de finition of *g*<sup>y</sup> <sup>1</sup> as a function as in the last section, we re call y 1 that *g* s3*k* . is unde fined for all *k*. One can re call also that *g*s *n* . is the <sup>3</sup> same as *h* s *n*. when *n* is of the form 4*k* q 1 with *k* e ven and of the 2 form *h* s *n*. when *k* is of the form 4 *k* q 3. In the first case *g*s4 *k* q 1. s 3 *k* q 1 and in the se cond case *g*s3*k* q 2. s 6*k* q 5 s 3s2 *k* q 1. q 2 s <sup>y</sup> <sup>1</sup> 3 *k*9 q 2. Hence *g* s3 *k* q 1. s 4*k* q 1 when *k* is e ve n sand only then <sup>y</sup> <sup>1</sup> . <sup>y</sup> <sup>1</sup> since else 3 *k* q 1 is e ve n and so *g* is undefined . *g* s3 *k*9 q 2. is de fined only when *k* 9 is of the form 2*k* q 1 sothe rwise 3*k* 9 q 2 is eve n., and in that case 4 *k* q 3 should be written in the form 2s2 *k* q 1. q 1 s y 1 s . <sup>y</sup> <sup>1</sup> 2 *k*9q 1. Thus we have *g* 3*k* q 1 s 4*k* q 1 and *g* s3 *k* q 2. s 2 *k* q 1 wheneve r *g*<sup>y</sup> <sup>1</sup> is defined.

If we are intere sted in applying *g*<sup>y</sup> <sup>1</sup> repeatedly, we need to know what form the intege rs 4 *k* q 1 and 2 *k* q 1 would take with re spect to the remainder for a number *k* when divided by 3, that is, the least significant digit in the ternary repre sentation of the intege r *k*. This importance of ternary repre sentations goe s furthe r}the following cal <sup>y</sup> <sup>1</sup> culations will show that the ternary representation of *g* s *k*. is ve ry e asy to calculate in terms of the te rnary repre sentation of *k* and thus, in turn, sheds light on the e ffe ct of repeated applications of *g*<sup>y</sup> <sup>1</sup> .

To find the remainde r of 4 *n* q 1 when divided by 3 we have to conside r what the reminder is when *n* itse lf is divided by 3, that is, whe the r *n* itself is of the form 3*k*, 3 *k* q 1, or 3*k* q 2. Note the following:

$$4(3k + 0) + 1 = 3(4k) + 1$$

$$4(3k + 1) + 1 = 3(4k + 1) + 2$$

$$4(3k + 2) + 1 = 3(4k + 3) + 0$$

<sup>y</sup> <sup>1</sup> So *g* s3 *n* q 1. s 4*n* q 1 would have its le ast significant digit deter mined by the above equations in terms of the least significant digit of *k*. Also, the more significant digits of 4 *n* q 1 would be de te rmined by the e ffe ct of the functions 4 *k* q 1, 4 *k*, and 4 *k* q 3 on *k*. The e ffe ct of the first of the se has alre ady been worked out. The e ffe cts of the se cond one are se en be low:

$$4(3k + 0) = 3(4k) + 0$$
$$4(3k + 1) = 3(4k + 1) + 1$$

$$4(3k+2) = 3(4k+2) + 2$$

and the e ffe cts of the third one are

$$4(3k+0) + 3 = 3(4k+1) + 0$$

$$4(3k+1) + 3 = 3(4k+2) + 1$$

$$4(3k+2) + 3 = 3(4k+3) + 2$$

Having calculated the effect of 4 *k* and 4 *k* q 3 above , we are left with the calculation of the e ffe ct of 4 *k* q 2, a new function that has appeared on the right-hand side

$$4(3k + 0) + 2 = 3(4k) + 2$$

$$4(3k + 1) + 2 = 3(4k + 2) + 0$$

$$4(3k + 2) + 2 = 3(4k + 3) + 1$$

The se 12 equations comple te ly de te rmine the succe ssive digits of y 1 the ternary repre sentation of *g* s3*n* q 1. in te rms of the ternary representation of *n*. Similarly, the following six equations de te rmine the y 1 ternary representation of *g* s3*n* q 2. in terms of the te rnary representation of *n*.

$$2(3k + 0) + 1 = 3(2k) + 1$$
  
 $2(3k + 1) + 1 = 3(2k + 1) + 0$ 

**48 2 R. B. BANERJI**

$$2(3k + 2) + 1 = 3(2k + 1) + 2$$

$$2(3k + 0) = 3(2k) + 0$$

$$2(3k + 1) = 3(2k) + 2$$

$$2(3k + 2) = 3(2k + 1) + 1$$

<sup>y</sup> <sup>1</sup> The repre sentation of *g* s *n*. in te rms of that of *n* can be calculated from the above 18 equations. The proce ss can be looked upon as me chanized by the automata-theoretic sHopcroft & Ullman, 1979. representation in Figure 3. In the initial state *l*, an input of 1 or 2 produces an empty output s *l*. and determines which part of the automaton is to be conside red next; that is, an input of 1 move s the system to the state 4 *n* q 1 and an input of 2 move s it to the state 2 *n* q 1. In these states the corresponding functions are applied to the quotient on division of the number by three , that is, on the more significant digits be fore the 1 and 2. Each transition line betwe en the states is labeled by *i*r *j* denoting the fact that an input of *i* produces an output of *j*. The ne xt ``state' ' dete rmine s the function to be applied to the quotient as de scribed in the case of the first digit.

**Figu re 3.** The automata-theoretic de scription of the inve rse to the *g* function, considered as a mapping on ternary strings into ternary strings.

The automaton picture te lls us that

$$g^{-1}(00111) = 0122$$

$$g^{-1}(00122) = 0102$$

which is mere ly an iteration of what we alre ady know from Figure 2, that is,

$$g(17) = 13$$

$$g(11) = 17$$

The main reason for our invoking these calculations he re is that it y 1 tells us something about *g* , to wit that many odd numbers sand pe rhaps all, although at pre sent that is only a conjecture . reduce to a multiple of 3 afte r a finite number of applications of *g*<sup>y</sup> <sup>1</sup> , so that no furthe r application of *g*<sup>y</sup> <sup>1</sup> is possible . We shall make the claim pre cise by the following definition and theorem.

**Definition 1:** A ternary sequence *x* is called *k*-terminating if for any ternary sequence *y*, the intege r *n* represented by *yx* reduce s to a multiple of 3 afte r *k* applications of *g*<sup>y</sup> <sup>1</sup> or has a *k*-terminating pre fix with *k* - *n*.

**Theorem 1:** Any te rnary sequence *x* of *n* digits is eithe r s *n* y 1. terminating or the re is a ternary digit *d* such that the sequence *dx* is *n*-te rminating.

**Proof:** For the case *n* s 1, it is obvious that any sequence *y*0 repre sents a multiple of 3, that is, reduce s to a multiple of 3 after 0 applications of *g*<sup>y</sup> <sup>1</sup> . The calculations shown by Figure 3 also show that any string of the form *y*12 and *y*21 reduce s to a string ending in 0 after one application of *g*<sup>y</sup> <sup>1</sup> .

Le t *x* be an arbitrary string of length *n*. If *x* is s *n* y 1.-terminating, there is nothing to prove . Else, given any string *y*, *yx* reduces to a string *y*9 *x*9 whe re *x*9 is a string of length s *n* y 1. obtained from *x* by the above s . <sup>y</sup> <sup>1</sup> calculation. If *x*9 is *n* y 2-terminating, then *g* s *yx*. s *y*9 *x*9 and *x*9 is s *n* y 2.-te rminating and so *yx* reduce s to a multiple of 3 after s *n* y 1. applications of *g*<sup>y</sup> <sup>1</sup> .

**48 4 R. B. BANERJI**

If *x*9 is not s *n* y 2.-te rminating, then by the induction hypothe sis there is a digit *d* 9 such that *d*9 *x*9 is s *n* y 1.-terminating. Since the input-output re lation for each state depicted in Figure 3 is one-one, y 1 there is a digit *d* such that *g* s *dx*. s *d*9 *x*9 . Since *d*9 *x*9 is s *n* y 1. terminating *dx* is *n*-terminating. <sup>v</sup>

The automaton of Figure 3 gives us a nice way to calculate the numbe rs on the leftmost branch of any node of the tree in Figure 2. One can, of course, make the same calculation from any son of that node othe r than the le ftmost son. Howe ve r, it might reduce work if there was an e asy way to conve rt the numbers on the le ft branche s to those on the othe r branches directly. Moreove r, it might give us a handle on calculating the intege rs *m* and *l* in Proposition 2. In what *<sup>i</sup> <sup>i</sup>* follows we shall describe some of the attempts made to do this. Some of them lead to inte resting binary inte rpretations.

We have alre ady seen that the nodes at the end of the successive branches from a common node are re lated as *n* to 4 *n* q 1; that is, attaching a 01 to the right of the binary repre sentation of the node on the le ft yie lds the binary representation of the node on the right. When we inve stigate similar relationships by moving farther up the se two branches, two cases arise :

Case A: *n* is of the form 3*k* q 1. Then its ``brother' ' is 4 *n* q 1 s 12 *k* q s . <sup>y</sup> <sup>1</sup> 5 s 34 *k* q 1q 2. When we apply *g* to the se two numbers we ge t 4 *k* q 1 in the first case and 2s4 *k* q 1. q 1 in the second. So just as the brothe r of *n* was 4 *n* q 1, the ``first cousin' ' of *n* is 2 *n* q 1; that is, the binary repre sentation of the first cousin of *n* is obtained by adding a 1 to the right of the binary repre sentation of *n*.

<sup>y</sup> <sup>1</sup> Case B: If *n* is of the form 3*k* q 2 so that *g* s *n*. s 2*k* q 1, the brothe r of *n* is 4 *n* q 1 s 3s4 *k* q 3., which is a multiple of 3, and conse <sup>y</sup> <sup>1</sup> quently *g* s *n* . has no first cousin to the immediate right. Howe ve r, the next branch of the tre e, 12s4 *k* q 3. q 1, can be written as s . <sup>y</sup> <sup>1</sup> 3 16 *k* q 12 q 1 and hence when we apply *g* to it we obtain 4s16 *k* q 12. q 1 s 32s2 *k* q 1. q 17. So the binary repre sentation of this ``ne xt first cousin' ' of *n* is obtained by attaching 10001 to the repre sentation of *n*.

This analysis can be extended to ``se cond cousins'' also. In case A, whe re the cousin of *n* is 2 *n* q 1, we have to inve stigate two case s again.

Case AA: *n* is of the form 3*k* q 1. He re 2 *n* q 1 s 6*k* q 3, which is a multiple of 3, and so the first cousin of *n* has no ``child' ' and thus y 1 the second cousin of *g* s *n*. is undefined.

Case AB: *n* is of the form 3*k* q 2. Then 2 *n* q 1 s 6*k* q 5 s 3s2 *k* q 1. q 2, so that its child is 2s2 *k* q 1. q 1. But the child of 3*k* q 2 is y 1 s . <sup>y</sup> <sup>1</sup> *g* 3 *k* q 2 s 2*k* q 1, and so the second cousin of *g* s *n*. is again y 1 s . <sup>y</sup> <sup>1</sup> 2 *g n* q 1. Thus as long as *n* is of the form 3*k* q 2, *g* s *n*. going <sup>y</sup> <sup>1</sup> up the main branch will continue to yie ld 2 *g* s *n* . q 1 as the cousin.

A similar analysis for case B yields the following.

Case BA: He re the cousin of *n* is 32 *n* q 17. If *n* is of the form 3*k* q 1 y 1 then *g* s *n*. s 4*k* q 1 and the cousin of *n* is 32s3 *k* q 1. q 17 s s . <sup>y</sup> <sup>1</sup> 96 *k* q 49 s 332 *k* q 16 q 1 so that *g* s32 *n* q 17. s 4s32 *k* q 16. s . <sup>y</sup> <sup>1</sup> s . s <sup>y</sup> <sup>1</sup> q 1 s 32 4 *k* q 2 q 1. So the cousin of *g n* is 32 *g* s *n*. q 1. q 1. In this case the binary repre sentation of the cousin is obtained by changing all the less significant digits up to the first 0 and then attaching 00001. Not as simple as case s A and B.

Case BB: If *n* is of the form 3*k* q 2then its cousin 32s3 *k* q 2. q 17 is <sup>y</sup> <sup>1</sup> 3.32 *k* q 81, which is a multiple of 3, and hence *g* s *n*. has no cousin.

So as we go up the tree , cousins drop off in case s AA and BB. Case AB proce eds quite regularly, with cousins of *n* being 2 *n* q 1 until case AA occurs and the cousin drops off with a multiple of 3. Case BA is somewhat more complex, although within reason, but the re is no regularity as in case AB. This incre ase in complexity without furthe r regularity continue s along branche s BAA and BAB, where the third cousins of *n* are 16s *n* q 1. q 11 and 64s *n* q 1. q 1, respe ctively. We have not inve stigated the se branche s any further.

Figure 4 exhibits the binary representations of some parts of the tree shown in Figure 2. To follow the binary representations one should re call that if *x* is the binary repre sentation of *n* then that of 4 *n* q 1 is *x*01, that of 2 *n* q 1 is *x*1, that of 32 *n* q 17 is *x*10001, that of 32s *n* q 1. q 1 is *x*9 00001, and that of 16s *n* q 1. q 11 is *x*9 1011. In the last two, *x*9 is obtained from *x* by changing all the le ss significant bits until the first 0.

**48 6 R. B. BANERJI**

**Figu re 4.** The enhancement of Figure 2 with binary re presentation of the integers involved. It illustrates the maps from the main branch of the tree to othe r branche s.

The re are many e xample s of cases A and B in the figure ; among these are the brothe rs of 1, those of 3, and those of 7. Case AB can be se en in the branche s ascending from 13 and 53, as also in the re lation be tween 9 and 19. Case BA is seen with 25 and 833 and case BAA with 33 and 555. Not enough of the tree has be en searched ye t for an e xample of case BAB.

#### **REFERENCES**

Lagarias, J. C. 1985. The 3 *x* q 1problem and its gene ralizations. *Am. Math. Mon thly*, 92:3.

Hopcroft, J. E., and J. D. Ullman. 1979. *Introduction to automata theory, languages and computation.* Reading, MA: Addison Wesley.