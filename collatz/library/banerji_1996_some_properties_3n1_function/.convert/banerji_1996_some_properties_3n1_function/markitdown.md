Cybernetics & Systems
ISSN: 0196-9722 (Print) 1087-6553 (Online) Journal homepage: www.tandfonline.com/journals/ucbs20
SOME PROPERTIES OF THE 3 n 1 FUNCTION
RANAN B. BANERJI
To cite this article: RANAN B. BANERJI (1996) SOME PROPERTIES OF THE 3 n 1 FUNCTION,
Cybernetics & Systems, 27:5, 473-486, DOI: 10.1080/019697296126426
To link to this article: https://doi.org/10.1080/019697296126426
Published online: 15 Dec 2010.
Submit your article to this journal
Article views: 26
View related articles
Full Terms & Conditions of access and use can be found at
https://www.tandfonline.com/action/journalInformation?journalCode=ucbs20

|     | SOME | PROPERTIES | OF  | THE 3n+ | 1   |     |
| --- | ---- | ---------- | --- | ------- | --- | --- |
FUNCTION
|     | RANAN            | B. BANERJI            |     |     |     |     |
| --- | ---------------- | --------------------- | --- | --- | --- | --- |
|     | CenterforMachine | Learning,Departmentof |     |     |     |     |
MathematicsandComputerScience,SaintJoseph’s
|     | University, | Philadelphia, | Pennsylvania, |     | USA |     |
| --- | ----------- | ------------- | ------------- | --- | --- | --- |
The so-called 3nq 1 function takes odd integers n to 3nq 1 and even
integers to nr 2. It appears that repeated applications of this function
invariablyreach 1.No proofofthis isknown.The present paperdealswith
some properties of this function, especially with respect to the way its
behaviorisreflected inbinaryand ternaryrepresentations ofintegers.
| We define | a function | h on integers | as follows: |     |     |     |
| --------- | ---------- | ------------- | ----------- | --- | --- | --- |
w
|     | 3n q 1 | if n is odd |     |     |     |     |
| --- | ------ | ----------- | --- | --- | --- | --- |
hs n.s
|     | nr 2 | if n is even |     |     |     |     |
| --- | ---- | ------------ | --- | --- | --- | --- |
An open question is, ``Is it true that given anyinteger n there exists
hks
k such that n.s 1?’’ It is obvious that if k is such an integer then
hkq1s n.s 4, hkq2s n.s 2, hkq3s n.s 1. However, no cycle other than
this 1-4-2-1 cycle has been found, nor has any integer been found that
| forms | a counterexample | to the statement |     | above. |     |     |
| ----- | ---------------- | ---------------- | --- | ------ | --- | --- |
A survey of the efforts at shedding light on this problem has been
s 1985..
| written    | by Lagarias | In what          | follows | we propose | to add | a few |
| ---------- | ----------- | ---------------- | ------- | ---------- | ------ | ----- |
| more facts | to those    | exhibited there. |         |            |        |       |
Addresscorrespondence toRananB.Banerji,CenterforMachine Learning,Depart-
mentofMathematicsandComputerScience,SaintJoseph’sUniversity,5600CityAvenue,
| Philadelphia,PA | 19131.E-mail:rbanerji@sju.edu |     |     |     |     |     |
| --------------- | ----------------------------- | --- | --- | --- | --- | --- |
CyberneticsandSystems:AnInternationalJournal,27:473] 486,1996
CopyrightQ1996Taylor&Francis
|     |     | 0196-9722¤96$12.00+ |     | .00 |     | 473 |
| --- | --- | ------------------- | --- | --- | --- | --- |

474 R. B. BANERJI
Figure 1 illustrates a part of what is known as a Collatz tree of this
function. It indicates the result of repeated applications of the function
h to various integers. The graph indicates how various integers converge
to 1.However,we shall also show that it contains information about the
h function that leads to various insights and simplifications. It is not
immediately clear, however, that these insights lead to the solution of
the original problem.
MODIFICATIONS OF THE FUNCTION
Two facts appear from an examination of the Collatz tree if we fix
attention on the number of times the h function is applied to an odd
Figure 1. The so-called Collatz tree, showing the mapping on integers into integers
induced bythe 3nq 1 function.

THE 3n+ 1 FUNCTION 475
number to obtain another odd number. The number 7 reduces to an
odd number in two applications; so do 11 and 3.The reason is not far to
seek. If n can be expressed as 4kq 3 then 3nq 1 is 12kq 10, which
on division by 2 reduces to 6kq 5, another odd number.
The other kind of odd number that can be expressed in the form
4kq 1 shows more complex behavior. If k is even, then clearly 3nq 1
is 12kq 4, which on two applications of h reduces to 3kq 1, an odd
number. This is illustrated by the behavior of 9 and 17 in the Collatz
graph.These reduce to an odd number in three steps. If k on the other
hand is odd, then 3kq 1 is even and more division by 2 is possible.
Comparing 13 and 53, in addition to illustrating this point, brings out
another fact} that they converge, after divisions by 2, to the same odd
number as 3 reduces to.This also follows simply,since 3s 4kq 1.q 1s
4s 3kq 1.,and so if k reduces to an odd number in s steps, then 4kq 1
reduces to the same odd number in sq 2 steps.
Since all even numbers reduce in a trivial wayto odd numbers after
a finite number of applications of h,the behavior of the h function may
as well be studied just in terms of its effect of reducing odd numbers to
odd numbers after a finite number of applications. Even here, the most
interesting behavior is on numbers of the form 4kq 3 and of the form
4kq 1 with k even. The behavior of h on numbers of the form 4kq 1
with k odd can easily be deduced from its behavior on k.
These facts allow us to reduce Collatz graphs to the much more
simplified form shown in Figure 2. From what has gone above one can
reconstruct much of the original Collatz graph by recalling three facts:
1. If n is of the form 4kq 3 then 3nq 1 is divided only by 2 before
reducing to an odd number, which will naturally be greater than n in
these cases.
2. If n is of the form 4kq 1 with k even then 3n q 1 needs to be
divided by 4 before it is an odd number, which thus is less than n
except in the trivial case in which k is 0.
3. If n reduces to m then 4nq 1 reduces to m also.
Thus,looking at the graph in Figure 2,we know,for instance, that 9
reduces to 7 in 3 steps and 11 reduces to 17 in 2 steps. We also know
that 1 reduces to 1 in three steps, 5 reduces to 1 in 5 steps, and 21
reduces to 1 in 7 steps.

| 476 |     |     |     | R. B. BANERJI |
| --- | --- | --- | --- | ------------- |
Figure2. The compressedCollatztree,restricted tooddintegers,withintermediate even
integers suppressed.
The other matter of interest about Figure 2 is that there is no
number that reduces to 3, 9, 15, or 21. The reason for this is also quite
clear: there is no number of the form 3nq 1 that, after a finite number
of divisions by 2, reduces to a number of the form 3m. We shall have
| much more | to say about | this matter | in a later section. |     |
| --------- | ------------ | ----------- | ------------------- | --- |
In the next section we shall consider some implications of what has
gone above to consider how the h function’s behavior is reflected in its
| effects on | the binary     | representations | of integers. |     |
| ---------- | -------------- | --------------- | ------------ | --- |
| BINARY     | REPRESENTATION |                 |              |     |
The best way to see the effect of the h function on the binary
representations of integers would be to study odd integers of the form
2ny
1.
| hs 2ny | 1.s 3s 2ny | 1.q 1s s 2q | 1.2ny 2s 2s 2nq | s 2ny1y 1.. |
| ------ | ---------- | ----------- | --------------- | ----------- |

| THE 3n+ | 1 FUNCTION |     | 477 |
| ------- | ---------- | --- | --- |
so that
| h2s 2ny         | 1.s 2nq s 2ny1y | 1.                |     |
| --------------- | --------------- | ----------------- | --- |
| If we represent | 2ny 1 as        | the binary number |     |
011...n times...11
| then hs 2ny | 1. has the form  |     |     |
| ----------- | ---------------- | --- | --- |
| 1011...ny   | 1 times...10     |     |     |
| h2s         | 2ny 1.           |     |     |
| and         | has the form     |     |     |
| 1011...s    | n y 1. times...1 |     |     |
So a 1 has appeared at the left of the 0 and the number of zeros to
| the right | of the zero is reduced | by 1. |     |
| --------- | ---------------------- | ----- | --- |
This clearly indicates why an integer of the form 4nq 3 reduces
after two applications of h to another odd number greater than the
original number.
One could also describe the result of one application of h as, ``A 1
appears to the left of the 0 and the extreme right 1 is replaced by a 0.’’
Let us now modifythe h function to the following function defined
on all integers: fs n.s 3nq 1, which we can also write in the following
| s perhaps | more insightful. | form:    |     |
| --------- | ---------------- | -------- | --- |
|           | w hs n. if       | n is odd |     |
fs n.s
|     | 3nq 1 if | n is even |     |
| --- | -------- | --------- | --- |
f is interesting because of its effect on an even integer of the form 2n:
| fs 2n.s   | 3.2nq 1s s 2q   | 1.2nq 1s 2nq1q | 2nq 1 |
| --------- | --------------- | -------------- | ----- |
| In binary | form, f changes |                |       |
100...n times...00
to
| 1100...s | n y 1. times...01 |     |     |
| -------- | ----------------- | --- | --- |

478 R. B. BANERJI
which is an exact analog of the 2ny 1 case, to wit, ``A 1 appears to the
left of the 1 and the extreme right 0 is replaced by 1.’’ The 0 and the 1
to the extreme right behave symmetrically for odd and even numbers; a
| 1 appears | to the extreme |     | left in both | cases. |     |
| --------- | -------------- | --- | ------------ | ------ | --- |
The effect of the 1 to the extreme left can be formally described
best by showing the result of applying f to integers of the form
| x.2kq1q | 2ky |     | x.2kq1q | 2k  |     |
| ------- | --- | --- | ------- | --- | --- |
1 and
to obtain
| x.2kq1q | 2ky |     |       | 1.2kq1q | 2ky1y |
| ------- | --- | --- | ----- | ------- | ----- |
| 3s      | 1.q | 1s  | s 3xq |         | 2s 1. |
and
| 3s x.2kq1q | 2k.q 1s   | s 3xq       | 1.2kq1q |            | 2kq 1 |
| ---------- | --------- | ----------- | ------- | ---------- | ----- |
| which we   | can write | in slightly | more    | insightful | forms |
| fs x.2kq1q | 2ky 1.s   | fs x..2kq1q |         | 2s 2ky1y   | 1.    |
and
| fs x.2kq1q | 2k.s fs | x..2kq1q | 2kq | 1   |     |
| ---------- | ------- | -------- | --- | --- | --- |
So, whether we are dealing with the binary representation of an
s 1.
even or an odd integer, in the rightmost segment the last 0 becomes
a 1 s 0. and the part to the left of the first original 1 s 0. undergoes an
| identical | process. |     |     |     |     |
| --------- | -------- | --- | --- | --- | --- |
An example of a repeated application of this process maybe useful.
Consider the case of hs 53.s fs 53.s 160, changing 0110101 to
10100000.
Clearly the zeros at the end will be removed by a sequence of
applications of h. These applications clearly are not of any major
consequence, so in what follows we shall introduce other functions that
more exactly reflect the tree in Figure 2. Meanwhile, an important
corollary of the above discussions can be seen to lead to the following
important fact, which shortens the calculation of the h function even
| more than | those indicated |     | in the | preceding | section. |
| --------- | --------------- | --- | ------ | --------- | -------- |

| THE 3n+ | 1 FUNCTION |     |     |     |     | 479 |
| ------- | ---------- | --- | --- | --- | --- | --- |
Proposition 1: If n is of the form x.2mq1q 2m y 1 then h2ms n.s
fms
x.
Unfortunately, the form of the f function,even following the binary
notation, has not clarified the problem any further than that given by
Proposition 1. So we shall shift our attention to the function that
represents the function illustrated by Figure 2, defined as taking odd
| numbers | into odd numbers |             |                |           |     |     |
| ------- | ---------------- | ----------- | -------------- | --------- | --- | --- |
| gs n.s  | s 3nq 1.r 2k     |             |                |           |     |     |
| where k | is the integer   | that leaves | the right-hand | side odd. |     |     |
As can be seen in Figure 2, g is a many-one function and so does
not have a well-defined inverse. However, as our discussion earlier has
shown, most of the information about the tree can be obtained by
concentrating on numbers of the form 4nq 3 and of the form 4nq 1
with n even.The value of gs 4nq 1. with n odd is identical to the value
| gs n.. |               |             |            | gy1s n. |          |     |
| ------ | ------------- | ----------- | ---------- | ------- | -------- | --- |
| of     | Thus the most | interesting | integer in | is the  | one that | is  |
not of the form 4kq 1 with k odd, that is, not of the form 8kq 5.
In what follows we shall define gy1s n. to be the unique integer t
gs t.s
such that n and t cannot be written in the form 8kq 5 for any
integer k.
| One | could express | the original | unproven | conjecture | about | the |
| --- | ------------- | ------------ | -------- | ---------- | ----- | --- |
3nq 1 function by the following statement: ``Any odd integer reduces,
| after a | finite number | of applications | of g, to | 1.’’ |     |     |
| ------- | ------------- | --------------- | -------- | ---- | --- | --- |
In the rest of the paper we shall concentrate more on the function
gy1 in the hope of shedding further light on the above statement. If one
defines d to be the function that maps n to 4n q 1, then the statement
can be seen to be equivalent to the following unproven proposition.
| Proposition | 2: Any          | odd integer | can be written | in the form |     |     |
| ----------- | --------------- | ----------- | -------------- | ----------- | --- | --- |
| gymkdlk     | gym2dl2gym1dl1s | 1.          |                |             |     |     |
|             | ? ? ?           |             |                |             |     |     |
|             |                 |             |                | s           | 1.. |     |
| for some    | finite k where  | m 0 0       | and l 0 0 for  | each i k0   | i0  |     |
|             |                 | i           | i              |             |     |     |
Although Proposition 2 is really a conjecture, the following one is
not.
Proposition 3: Given any integer k there exists an integer n such that
gks n.s
1.

| 480 |     |     |     |     |     |     | R. B. | BANERJI |
| --- | --- | --- | --- | --- | --- | --- | ----- | ------- |
Actually, there is an infinite number of such integers n. The proof
can be sketched as follows. One can go ``up’’ the tree from 5 s recalling
| gs 5.s | 1.    | gy1   |        |     |          |      |       | gy1   |
| ------ | ----- | ----- | ------ | --- | -------- | ---- | ----- | ----- |
| that   | along | until | either | one | has gone | up k | steps | or is |
undefined. In the latter case, if the present integer reached is t, one
goes to the next ``branch’’ of the tree, that is, to 4tq 1 and repeats the
| same ascent | process. |     |     |     |     |     |     |     |
| ----------- | -------- | --- | --- | --- | --- | --- | --- | --- |
gy1,
In the next section we shall try to investigate the properties of
| mostly | in terms of | the ternary | representation |     | of numbers. |     |     |     |
| ------ | ----------- | ----------- | -------------- | --- | ----------- | --- | --- | --- |
| MOSTLY | TERNARY     |             |                |     |             |     |     |     |
gy1
Using the definition of as a function as in the last section, we recall
that gy1s 3k. is undefined for all k. One can recall also that gs n. is the
same as h3s n. when n is of the form 4kq 1 with k even and of the
| h2s      | n.         |             |      |          |           |       | gs       | 1.s  |
| -------- | ---------- | ----------- | ---- | -------- | --------- | ----- | -------- | ---- |
| form     | when       | k is of the | form | 4kq 3.In | the first | case  | 4kq      |      |
| 3kq 1    | and in the | second case | gs   | 3kq 2.s  | 6kq       | 5s 3s | 2kq 1.q  | 2s   |
|          |            | gy1s        | 1.s  |          |           |       | s        |      |
| 3k9 q 2. | Hence      | 3kq         | 4kq  | 1 when   | k is      | even  | and only | then |
since else 3kq 1 is even and so gy1 is undefined.. gy1s 3k9 q 2. is
defined onlywhen k9 is of the form 2kq 1 s otherwise 3k9 q 2 is even.,
|             |      |              |          |         |             | 2s  | 1.q      |     |
| ----------- | ---- | ------------ | -------- | ------- | ----------- | --- | -------- | --- |
| and in that | case | 4kq 3 should | be       | written | in the form |     | 2kq      | 1s  |
| 2k9 q 1.    | Thus | we have      | gy1s 3kq | 1.s     | 4kq 1       | and | gy1s 3kq | 2.s |
gy1
| 2kq 1 | whenever | is defined. |     |     |     |     |     |     |
| ----- | -------- | ----------- | --- | --- | --- | --- | --- | --- |
If we are interested in applying gy1 repeatedly, we need to know
what form the integers 4kq 1 and 2kq 1 would take with respect to
the remainder for a number k when divided by 3, that is, the least
significant digit in the ternary representation of the integer k. This
importance of ternary representations goes further} the following cal-
culations will show that the ternary representation of gy1s k. is very
easyto calculate in terms ofthe ternary representation of k and thus, in
turn, sheds light on the effect of repeated applications of gy1.
| To  | find the | remainder | of 4n | q 1 when | divided | by  | 3 we | have to |
| --- | -------- | --------- | ----- | -------- | ------- | --- | ---- | ------- |
consider what the reminder is when n itself is divided by 3, that is,
whether n itself is of the form 3k, 3kq 1, or 3kq 2. Note the
following:
| 4s 3kq | 0.q 1s | 3s 4k.q    | 1   |     |     |     |     |     |
| ------ | ------ | ---------- | --- | --- | --- | --- | --- | --- |
| 4s 3kq | 1.q 1s | 3s 4kq 1.q | 2   |     |     |     |     |     |
| 4s     | 2.q    | 3s 3.q     |     |     |     |     |     |     |
| 3kq    | 1s     | 4kq        | 0   |     |     |     |     |     |

| THE 3n+ | 1 FUNCTION |     |     | 481 |
| ------- | ---------- | --- | --- | --- |
So gy1s 3nq 1.s 4nq 1 would have its least significant digit deter-
mined bythe above equations in terms of the least significant digit of k.
Also, the more significant digits of 4nq 1 would be determined by the
effect of the functions 4kq 1, 4k, and 4kq 3 on k. The effect of the
first of these has already been worked out. The effects of the second
| one are seen    | below:    |               |     |     |
| --------------- | --------- | ------------- | --- | --- |
| 4s 0.s          | 3s 4k.q   |               |     |     |
| 3kq             |           | 0             |     |     |
| 4s 3kq 1.s      | 3s 4kq    | 1.q 1         |     |     |
| 4s 3kq 2.s      | 3s 4kq    | 2.q 2         |     |     |
| and the effects | of the    | third one are |     |     |
| 4s 0.q          | 3s        | 1.q           |     |     |
| 3kq             | 3s 4kq    | 0             |     |     |
| 4s 3kq 1.q      | 3s 3s 4kq | 2.q 1         |     |     |
| 4s 3kq 2.q      | 3s 3s 4kq | 3.q 2         |     |     |
Having calculated the effect of 4k and 4kq 3 above, we are left
with the calculation of the effect of 4kq 2, a new function that has
| appeared   | on the right-hand | side  |     |     |
| ---------- | ----------------- | ----- | --- | --- |
| 4s 0.q     | 3s 4k.q           |       |     |     |
| 3kq        | 2s                | 2     |     |     |
| 4s 3kq 1.q | 2s 3s 4kq         | 2.q 0 |     |     |
| 4s 3kq 2.q | 2s 3s 4kq         | 3.q 1 |     |     |
These 12 equations completely determine the successive digits of
|             |                | gy1s    | 1.       |                |
| ----------- | -------------- | ------- | -------- | -------------- |
| the ternary | representation | of 3n q | in terms | of the ternary |
representation of n.Similarly,the following sixequations determine the
gy1s
ternary representation of 3nq 2. in terms of the ternary represen-
| tation of  | n.         |     |     |     |
| ---------- | ---------- | --- | --- | --- |
| 2s 3kq 0.q | 1s 3s 2k.q | 1   |     |     |
| 2s 1.q     | 3s         | 1.q |     |     |
| 3kq        | 1s 2kq     | 0   |     |     |

| 482        |             |       |     | R. B. BANERJI |
| ---------- | ----------- | ----- | --- | ------------- |
| 2s 3kq 2.q | 1s 3s 2kq   | 1.q 2 |     |               |
| 2s 3kq     | 0.s 3s 2k.q | 0     |     |               |
| 2s 3kq     | 1.s 3s 2k.q | 2     |     |               |
| 2s         | 2.s 3s      | 1.q   |     |               |
| 3kq        | 2kq         | 1     |     |               |
The representation of gy1s n. in terms of that of can be calcu-
n
lated from the above 18 equations. The process can be looked upon as
s 1979.
| mechanized | by the | automata-theoretic | Hopcroft | & Ullman, |
| ---------- | ------ | ------------------ | -------- | --------- |
representation in Figure 3. In the initial state l , an input of 1 or 2
produces an empty output s l . and determines which part of the au-
tomaton is to be considered next; that is,an input of 1 moves the system
to the state 4n q 1 and an input of 2 moves it to the state 2nq 1. In
these states the corresponding functions are applied to the quotient on
division of the number by three, that is, on the more significant digits
before the 1 and 2. Each transition line between the states is labeled by
ir j denoting the fact that an input of i produces an output of j. The
next ``state’’ determines the function to be applied to the quotient as
| described | in the case | of the first digit. |     |     |
| --------- | ----------- | ------------------- | --- | --- |
Figure3. The automata-theoretic descriptionofthe inverse tothe g function,considered
| asa mappingon | ternarystrings | intoternarystrings. |     |     |
| ------------- | -------------- | ------------------- | --- | --- |

| THE 3n+      | 1 FUNCTION |         |          |      |     |     | 483 |
| ------------ | ---------- | ------- | -------- | ---- | --- | --- | --- |
| The          | automaton  | picture | tells us | that |     |     |     |
| gy1s 00111.s | 0122       |         |          |      |     |     |     |
| gy1s 00122.s | 0102       |         |          |      |     |     |     |
which is merely an iteration of what we already know from Figure 2,
that is,
gs 17.s 13
gs 11.s
17
The main reason for our invoking these calculations here is that it
tells us something about gy1, to wit that many odd numbers s and
conjecture.
| perhaps | all, although | at present | that | is only | a   | reduce | to a |
| ------- | ------------- | ---------- | ---- | ------- | --- | ------ | ---- |
multiple of 3 after a finite number of applications of gy1, so that no
gy1
further application of is possible. We shall make the claim precise
| by the following |     | definition       | and theorem. |             |               |        |     |
| ---------------- | --- | ---------------- | ------------ | ----------- | ------------- | ------ | --- |
| Definition       | 1:  |                  |              |             |               |        |     |
|                  | A   | ternary sequence |              | x is called | k-terminating | if for | any |
ternary sequence y, the integer n represented by yx reduces to a
gy1
multiple of 3 after k applications of or has a k-terminating prefix
| with k- | n.  |     |     |     |     |     |     |
| ------- | --- | --- | --- | --- | --- | --- | --- |
Theorem 1: Any ternary sequence x of n digits is either s n 1.-
y
terminating or there is a ternary digit d such that the sequence dx is
n-terminating.
Proof: For the case n s 1, it is obvious that any sequence y0 repre-
sents a multiple of 3, that is, reduces to a multiple of 3 after 0
applications of gy1. The calculations shown by Figure 3 also show that
anystring of the form y12 and y21 reduces to a string ending in 0 after
| one application |         | of gy1.          |     |             |         |                 |     |
| --------------- | ------- | ---------------- | --- | ----------- | ------- | --------------- | --- |
|                 |         |                  |     |             | s       | 1.-terminating, |     |
| Let             | x be an | arbitrary string | of  | length n.If | x is ny |                 |     |
there is nothing to prove.Else, given any string y, yx reduces to a string
y9 x9 where x9 is a string of length s ny 1. obtained from x bythe above
|              |       | s 2.-terminating, |     |      | gy1s yx.s |           |       |
| ------------ | ----- | ----------------- | --- | ---- | --------- | --------- | ----- |
| calculation. | If x9 | is ny             |     | then |           | y9 x9 and | x9 is |
s n y 2.-terminating and so yx reduces to a multiple of 3 after s ny 1.
gy1.
| applications | of  |     |     |     |     |     |     |
| ------------ | --- | --- | --- | --- | --- | --- | --- |

484 R. B. BANERJI
If x9 is not s ny 2.-terminating, then by the induction hypothesis
there is a digit d9 such that d9 x9 is s ny 1.-terminating. Since the
input-output relation for each state depicted in Figure 3 is one-one,
there is a digit d such that gy1s dx.s d9 x9 . Since d9 x9 is s n y 1.-
terminating dx is n-terminating. v
The automaton of Figure 3 gives us a nice way to calculate the
numbers on the leftmost branch of any node of the tree in Figure 2.
One can, of course, make the same calculation from any son of that
node other than the leftmost son. However, it might reduce work if
there was an easy way to convert the numbers on the left branches to
those on the other branches directly. Moreover, it might give us a
handle on calculating the integers m and l in Proposition 2. In what
i i
follows we shall describe some of the attempts made to do this. Some of
them lead to interesting binary interpretations.
We have already seen that the nodes at the end of the successive
branches from a common node are related as n to 4nq 1; that is,
attaching a 01 to the right of the binary representation of the node on
the left yields the binary representation of the node on the right. When
we investigate similar relationships by moving farther up these two
branches, two cases arise:
Case A: n is of the form 3kq 1. Then its ``brother’’ is 4nq 1s 12kq
5s 3s 4kq 1.q 2. When we apply gy1 to these two numbers we
get 4kq 1 in the first case and 2s 4kq 1.q 1 in the second.So just
as the brother of n was 4nq 1, the ``first cousin’’ of n is 2nq 1;
that is, the binary representation of the first cousin of n is obtained
by adding a 1 to the right of the binary representation of n.
Case B: If n is of the form 3kq 2 so that gy1s n.s 2kq 1,the brother
of n is 4nq 1s 3s 4kq 3., which is a multiple of 3, and conse-
quently gy1s n. has no first cousin to the immediate right. However,
the next branch of the tree, 12s 4kq 3.q 1, can be written as
3s 16kq 12.q 1 and hence when we apply gy1 to it we obtain
4s 16kq 12.q 1s 32s 2kq 1.q 17. So the binary representation
of this ``next first cousin’’ of n is obtained byattaching 10001 to the
representation of n.
This analysis can be extended to ``second cousins’’ also. In case A,
where the cousin of n is 2nq 1,we have to investigate two cases again.

THE 3n+ 1 FUNCTION 485
Case AA: n is of the form 3kq 1. Here 2nq 1s 6kq 3, which is a
multiple of 3, and so the first cousin of n has no ``child’’ and thus
the second cousin of gy1s n. is undefined.
Case AB: n is of the form 3kq 2. Then 2n q 1s 6kq 5s 3s 2kq 1.
q 2, so that its child is 2s 2kq 1.q 1. But the child of 3kq 2 is
gy1s 3kq 2.s 2kq 1, and so the second cousin of gy1s n. is again
2gy1s n.q 1.Thus as long as n is of the form 3kq 2, gy1s n. going
up the main branch will continue to yield 2gy1s n.q 1 as the
cousin.
A similar analysis for case B yields the following.
Case BA: Here the cousin of n is 32n q 17. If n is of the form 3kq 1
then gy1s n.s 4kq 1 and the cousin of n is 32s 3kq 1.q 17s
96kq 49s 3s 32kq 16.q 1 so that gy1s 32n q 17.s 4s 32kq 16.
q 1s 32s 4kq 2.q 1. So the cousin of gy1s n. is 32s gy1s n.q 1.
q 1. In this case the binary representation of the cousin is obtained
by changing all the less significant digits up to the first 0 and then
attaching 00001. Not as simple as cases A and B.
Case BB: If n is of the form 3kq 2 then its cousin 32s 3kq 2.q 17 is
3.32kq 81, which is a multiple of 3, and hence gy1s n. has no
cousin.
So as we go up the tree, cousins drop off in cases AA and BB.Case
AB proceeds quite regularly, with cousins of n being 2nq 1 until case
AA occurs and the cousin drops off with a multiple of 3. Case BA is
somewhat more complex, although within reason, but there is no
regularity as in case AB. This increase in complexity without further
regularity continues along branches BAA and BAB, where the third
cousins of n are 16s nq 1.q 11 and 64s n q 1.q 1, respectively. We
have not investigated these branches any further.
Figure 4 exhibits the binary representations of some parts of
the tree shown in Figure 2. To follow the binary representations one
should recall that if x is the binary representation of n then that of
4n q 1 is x01, that of 2nq 1 is x1, that of 32n q 17 is x10001, that of
32s nq 1.q 1 is x9 00001, and that of 16s n q 1.q 11 is x9 1011. In the
last two, x9 is obtained from x by changing all the less significant bits
until the first 0.

486 R. B. BANERJI
Figure 4. The enhancement of Figure 2 with binary representation of the integers
involved.Itillustrates the mapsfrom the mainbranch ofthe tree tootherbranches.
There are many examples of cases A and B in the figure; among
these are the brothers of 1, those of 3, and those of 7. Case AB can be
seen in the branches ascending from 13 and 53, as also in the relation
between 9 and 19. Case BA is seen with 25 and 833 and case BAA with
33 and 555. Not enough of the tree has been searched yet for an
example of case BAB.
REFERENCES
Lagarias, J. C. 1985. The 3xq 1 problem and its generalizations. Am. Math.
Monthly, 92:3.
Hopcroft, J. E., and J. D. Ullman. 1979. Introduction to automata theory,
languagesand computation.Reading,MA: Addison Wesley.