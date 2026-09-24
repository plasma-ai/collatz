Canadian Journal of Mathematics 48 (1996), 1154{1169.

## THE 3x + 1 CONJUGACY MAP

## Daniel J. Bernstein, Jeffrey C. Lagarias

19960215

Abstract. The 3*x*+ 1 map *T* and the shift map *S* are dened by *T* (*x*) = (3*x*+ 1)*=*2 for *x* odd, *T* (*x*) = *x=*2 for *x* even, while *S*(*x*) = (*x* 1)*=*2 for *x* odd, *S*(*x*) = *x=*2 for *x* even. The 3*x* + 1 conjugacy map on the 2-adic integers Z2conjugates *S* to *T*,

|x even.|The 3x + 1 conjugacy map on the 2-adic integers Z|||conjugates S to T,||
|---|---|---|---|---|---|
|i.e.,|S = T. The map mod 2||induces a permutation|on Z=2|Z. We|
|study the cycle structure of n 6. We also count 1-cycles of exactly two odd xed points. odd.||. In particular we show that it has order 2 for n up to 1000; the results suggest that has The results generalize to the ax + b map, where ab is|||for|

1 *n* *n* *n* *n* *n* 4 *n*

1. Introduction
The 3*x* + 1 problem concerns iteration of the 3*x* + 1 function

(3*x* + 1)*=*2 if *x* 1 (mod 2) (1.1) *T* (*x*) = *x=*2 if *x* 0 (mod 2)

on the integers Z. The well-known 3*x* + 1 Conjecture asserts that, for each posi- tive integer *n*, some iterate *T* *k*

(*n*) equals 1, i.e., all orbits on the positive integers
eventually reach the cycle *f*1*;* 2*g*. The 3*x* + 1 function (1.1) is dened on the larger domain Z₂ of 2-adic integers. It is a measure-preserving map on Z₂ with respect to the 2-adic measure, and it is strongly mixing, so it is ergodic; see [8]. More is true. Let *S* : Z₂*!* Z₂ be the 2-adic shift map dened by

(*x* 1)*=*2 if *x* 1 (mod 2) (1.2) *S*(*x*) = *x=*2 if *x* 0 (mod 2); P₁ *i* P₁ *i*

i.e., *S*(*i*=0*bi*2) =*i*=0*bi*+12, if each *bi*is 0 or 1. Then *T* is topologically conjugate to *S*: there is a homeomorphism : Z₂*!* Z₂ with (1.3) *S*
1 = *T:*

In fact *T* is metrically conjugate to *S*: one map satisfying (1.3) preserves the 2-adic measure. Thus *T* is Bernoulli. The map is determined by (1.3) up to multiplication on the right by an au- tomorphism of the shift *S*. It is known that the automorphism group of *S* is

1991 *Mathematics Subject Classication*. Primary 11B75.

Typeset by *AMS*-TEX 1

2 DANIEL J. BERNSTEIN, JEFFREY C. LAGARIAS

isomorphic to Z*=*2Z, with nontrivial element *V* (*x*) = 1 *x*. (See [6, Theorem 6.9] and the introduction to [3].) We obtain a unique function by adding to (1.3) the side condition (0) = 0. We call the 3*x*+ 1 conjugacy map. This function has been constructed several times, apparently rst in [8], where 1 is denoted *Q₁*, and also in [1], [2]. An important property of is that it is solenoidal. Here we say that a function *f* on Z₂ is solenoidal if, for every *n*, it induces a function mod 2 *n*, i.e.,

*x y* (mod 2 *n* ) =*) f* (*x*) *f* (*y*) (mod 2 *n* )*:*

This solenoidal property, together with (0) = 0, implies that

## (1.4) (x) x (mod 2):

For completeness, we give a self-contained proof that is unique. Let and *0*

be two invertible functions satisfying (1.3) and (1.4). Write *Q* and *Q⁰* for their inverses. Then *S Q* = *Q T* and *S Q⁰* = *Q⁰ T*, and (1.4) gives *Q Q⁰* (mod 2). If *Q Q⁰* (mod 2 *k* ) then *Q T* = *Q⁰ T* (mod 2 *k* ), so *S Q S Q⁰* (mod 2 *k* ). Now *S Q* and *S Q⁰* agree in the bottom *k* bits, and *Q* and *Q⁰* agree in the bottom bit, so *Q* and *Q⁰* agree in the bottom *k* + 1 bits. Hence *Q Q⁰* (mod 2 *k*+1 ). By induction *Q Q⁰* (mod 2 *k* ) for every *k*, so *Q* = *Q⁰*, so = *0*. There is an explicit formula for 1 ([8]). Let *T* *m* denote the *m*th iterate of *T*. Then

X *1* (1.5) 1

(*x*) = (*T*
*i*

(*x*) mod 2)2
*i* *:* *i*=0

This implies (1.3) and (1.4), and also shows that 1 is solenoidal. There is also an explicit formula for ([2]). For *x 2* Z₂, expand *x* as

X *x* = 2 *d* *l* *;* *l*

in which *fdlg* is a nite or innite sequence with 0 *d₁ < d₂ <*. Then

X (1.6) (*x*) = 3 *l* 2 *d* *l* *:* *l*

This also implies (1.3) and (1.4), and shows that is solenoidal. Various properties of the 3*x*+ 1 map under iteration can be formulated in terms of properties of. The 3*x*+ 1 Conjecture is reformulated as follows ([2], [8]). Here Z + denotes the positive integers.

3*x* + 1 Conjecture. Z + ( <u>1</u> 3

Z)*.*
Furthermore, it is known that (Q *\* Z₂) Q *\* Z₂. (This is easily proven from (1.6); see [2].) The following conjecture is proposed in [8].

Periodicity Conjecture. (Q *\* Z₂) = Q *\* Z₂*.*

This would imply that the 3*x* + 1 function *T* has no divergent trajectories on

Z. Recall that a trajectory *T*
*k*

(*n*) : *k* 1 is divergent if it contains an innite
number of distinct elements, so that *T* *k*

(*n*)*!1* as *k !1*. In fact, if
(3*x* + *k*)*=*2 if *x* 1 (mod 2), *T₃;k*(*x*) = *x=*2 if *x* 0 (mod 2),

then the Periodicity Conjecture is equivalent to the assertion that, for all *k* 1 (mod 6), the 3*x* + *k* function has no divergent trajectories on Z. (This follows from [9, Corollary 2.1b].) This paper studies the 3*x* + 1 conjugacy map for its own sake. The function is a solenoidal bijection; it induces permutations*n*of Z*=*2 *n*

Z. Our object is to
determine properties of the cycle structure of the permutations*n*. In eect, our results give information about the iterates *k* of. We prove in particular that*n* contains three \long" cycles of length 2 *n* 4, for all *n* 6. We remark that the results we prove are not related to the 3*x* + 1 Conjecture in any immediate way; indeed for the iterates *T* *k* the conjugacy (1.3) gives *S* *k* 1 = *T* *k*, a relation which does not involve *k* for any *k* 2. We do note that the Periodicity Conjecture is equivalent, for *any k* 1, to the assertion that *k* (Q*\*Z ) = Q*\*Z. Consequently information about *k* may conceivably prove 2 2 useful in resolving the Periodicity Conjecture. The contents of the paper are as follows. In *x*2 we give a table of the cycle lengths of*n*for *n* 20. This table motivated our results. We also give data on 1-cycles of*n*for *n* 1000. We conjecture that has exactly two odd xed points. In *x*3 we formulate results on the progressive stabilization of the \long" cycles of*n*. In *x*4 we generalize these results to the conjugacy map for the *ax* + *b* function

(*ax* + *b*)*=*2 if *x* 1 (mod 2) *Ta;b*(*x*) = *x=*2 if *x* 0 (mod 2),

where *ab* is odd. We prove all these results in *x*5. The proofs are based on Theorem

5.1, which keeps track of the highest-order signicant bit in the orbit of *x* mod 2
*n*+2. In *x*6 we reconsider \short" cycles of*n*, and present a heuristic argument that relates their asymptotics to the number of global periodic points. This heuristic is consistent with the data on 1-cycles presented in *x*2. There are two appendices on solenoidal maps. Appendix A shows the equivalence of \solenoidal bijection," \solenoidal homeomorphism," and \2-adic isometry." Ap- pendix B shows that a wide class of functions *U* generalizing the 3*x*+ 1 map *T* are conjugate to the 2-adic shift *S* by a solenoidal conjugacy map*U*. Finally, we note that, for odd *k*, the map *Q*(*x*) = *kx* conjugates the 3*x* + 1 function to the 3*x* + *k* function; i.e., *Q T Q* 1 = *T₃;k*. Thus the cycle structure of the permutations mod 2 *n* of all the conjugacy maps3*;k*are identical. Other properties of the 3*x* + 1 conjugacy map appear in [2], [10], [11]. In particular, and 1 are nowhere dierentiable on Z₂; see [10], [2]. We thank Mike Boyle and Doug Lind for supplying references concerning the automorphism group of the one-sided shift, and the referee for helpful comments.

2. Empirical Data and Two Conjectures
By (1.4),*n*takes odd numbers to odd numbers. Let ^*n*: (Z*=*2 *n*

Z)*!*
(Z*=*2 *n*

Z) denote its restriction. The properties of*n*are completely determined
by ^*n*. Indeed, (2 *j*

*x*)=2 *j*
(*x*) by (1.6), so the action of ^*n j*describes the
action of*n*on odd numbers times 2 *j*. Each ^*n*consists of cycles of various lengths, all of which are powers of 2. (See *x*3 for a proof.) The exact form of ^*n*for *n* 6 appears in Table 2.1.

## n ^norder( ^n)

2 identity 1 3 *f*1*;* 5*g* 2 4 *f*1*;* 5*gf*9*;*13*g* 2 5 *f*1*;*21*gf*5*;*17*gf*7*;*23*gf*9*;*29*;*25*;*13*g* 4 6 *f*1*;*21*gf*3*;*35*gf*5*;*17*;*37*;*49*gf*7*;*23*gf*9*;*29*;*25*;*13*g* *f*19*;*51*gf*27*;*59*gf*33*;*53*gf*39*;*55*gf*41*;*61*;*57*;*45*g* 4

Table 2.1. Cycle structure of ^*n*, *n* 6. 1-cycles are omitted.

Table 2.2 below lists the number of cycles of various lengths in ^*n*for *n* 20.

Let *Xn;j*denote the set of cycles of ^*n*of period 2 *j*, and let *jXn;jj* be the number of such cycles. From Table 2.2 we see, empirically, that

(2.1) order( ^*n*) = 2 *n* 4 *; n* 6*:*

We also see a progressive stabilization of the number of \long" cycles in ^*n*. In *x*3{*x*5 we prove both these facts. How does *jXn;jj*, the number of cycles of ^*n*of size 2 *j*, behave as *n !1*, for xed *j*? We give data for the simplest case *jXn;*0*j* of 1-cycles. Table 2.3 gives all values of *jXn;*0*j* for *n* 100, and Table 2.4 gives values of *jXn;*0*j* at intervals of 10 for *n* 1000. We computed the values *jXn;*0*j* recursively for increasing *n* by tracking each 1-cycle individually.

|(k;j)|0 1|2 3|4 5|6 7|8 9|
|---|---|---|---|---|---|
|1|12|32 52|80 116|106 152|124 110|
|2|2 16|38 54|82 122|112 144|124 108|
|3|2 26|36 56|96 124|110 120|130 108|
|4|4 22|38 54|106 124|112 108|128 92|
|5|6 18|36 54|116 114|106 114|128 96|
|6|6 20|36 54|90 128|92 132|136 96|
|7|8 18|50 68|82 118|106 140|124 102|
|8|14 12|60 68|92 94|116 144|118 108|
|9|14 16|62 84|102 92|122 144|104 88|
|10|10 26 Table 2.3. Number of 1-cycles in ^|50 92|108 100|132 144|98 90.|

10*j*+*k*

<u>(n;j) 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16</u> 2 2 3 2 1 4 4 2 5 6 3 1 6 6 7 3 7 8 10 3 3 8 14 17 8 <u>0</u> 3 9 14 21 18 4 0 3 10 10 35 24 14 <u>2</u> 0 3 11 12 40 37 18 12 2 0 3 12 16 48 70 23 16 10 2 0 3 13 26 53 79 60 24 <u>11</u> 10 2 0 3 14 22 63 111 98 50 14 11 10 2 0 3 15 18 81 129 153 84 40 <u>11</u> 11 10 2 0 3 16 20 96 179 186 137 78 31 11 11 10 2 0 3 17 18 91 242 236 207 131 61 <u>29</u> 11 11 10 2 0 3 18 12 104 305 308 312 192 105 56 29 11 11 10 2 0 3 19 16 86 375 401 432 307 152 99 <u>54</u> 29 11 11 10 2 0 3 20 26 95 424 573 564 445 281 133 91 54 29 11 11 10 2 0 3

*j*

Table 2.2. Number of cycles *jXn;jj* of ^*n*of order 2, 0 *j n*.

(*k;j*) 0 1 2 3 4 5 6 7 8 9 1 10 96 380 700 844 1278 1078 1330 1944 2030 2 26 90 458 788 840 1176 1130 1142 2180 2162 3 50 116 452 916 1134 1000 1212 1170 2194 2230 4 92 156 544 780 942 914 1270 1240 2226 2128 5 108 240 574 678 874 998 1462 1346 2130 2206 6 100 278 588 908 910 1110 1476 1538 2294 2362 7 132 282 628 818 866 1172 1360 1562 2204 2354 8 144 320 634 784 932 1172 1358 1778 2184 2362 9 98 378 784 870 1060 1072 1190 1974 2114 2242 10 90 404 714 892 1150 1086 1208 1808 2056 2308

Table 2.4. Number of 1-cycles in ^100*j*+10*k*.

The tables show that *jXn;*0*j* behaves irregularly, but has a general tendency to increase. In *x*6 we present a heuristic model which suggests that

(2.2) *jXn;*0*j F₀n* as *n !1;*

where *F₀* is the number of odd xed points of. Comparison with Table 2.4 suggests the following conjecture.

Fixed Point Conjecture. *The* 3*x*+ 1 *conjugacy map has exactly two odd xed* *points.*

We searched for odd rational xed points, and immediately found two: *x* = 1 and *x* = 1*=*3. The conjecture thus asserts that these are the only odd xed points

of. We do not know of any approach to determine the existence or non-existence of non-rational odd xed points. More generally we propose the following conjecture.

3*x*+ 1 Conjugacy Finiteness Conjecture. *For each j* 0*, the* 3*x*+ 1 *conjugacy* *map has nitely many odd periodic points of period* 2 *j* *.*

We have no idea whether the 3*x* + 1 conjugacy map has nitely many odd periodic points in total. There are examples of *ax* + *b* conjugacy maps that have no odd periodic points; see *x*4.

3. Cycle structure of*n*: Inert Cycles and Stable Cycles
There is a simple relation between the cycles of*n*and those of*n*+1: For *x 2* Z₂, the cycle*n*+1(*x*) that *x* belongs to in*n*+1has length *jn*+1(*x*)*j* either equal to or double the length of the cycle*n*(*x*) that *x* belongs to in*n*. This follows from a more general fact. Call a function *fn*+1: Z*=m* *n*+1 Z*!* Z*=m* *n*+1 Z consistent mod *m* *n* if it induces a function *fn*from Z*=m* *n* Z to Z*=m* *n* Z,

i.e., if (3.1) *x₁ x₂* (mod *m*
*n* ) =*) fn*+1(*x₁*) *fn*+1(*x₂*) (mod *m* *n* )*:*

Lemma 3.1. *Let fn*+1: Z*=m* *n*+1 Z*!* Z*=m* *n*+1 Z *be a function which is consistent* *mod m* *n* *. If x is a purely periodic point of fn*+1*then x is a purely periodic point of* *f* *nand* *jn*+1(*x*)*j* = *k jn*(*x*)*j*

*for some integer k with* 1 *k m.*

*Proof.* The image of*n*+1(*x*) under projection mod *m* *n* consists of *k* copies of a purely periodic orbit*n*(*x*), for some *k* 1. The bound *k m* follows because any element of Z*=m* *n* Z has only *m* distinct preimages in Z*=m* *n*+1

Z.
Lemma 3.1 applies to*n*+1, because is solenoidal. Since *m* = 2 we have

*jn*+1(*x*)*j* = *k jn*(*x*)*j* with *k* = 1 or 2*:*

We call a cycle*n*+1(*x*) split if *jn*+1(*x*)*j* = *jn*(*x*)*j*, because*n*(*x*) lifts to two cycles mod 2 *n*+1, namely*n*+1(*x*) and*n*+1(*x*) + 2 *n*. If *jn*+1(*x*)*j* = 2*jn*(*x*)*j* we call*n*+1(*x*) inert, because*n*(*x*) has lifted to a single cycle. If*n*+1(*x*) is an inert cycle, and *jn*(*x*)*j* = *p*, then *jn*+1(*x*)*j* = 2*p* and

(3.2) *p* *n*+1(*x*) *x* + 2 *n* (mod 2 *n*+1 )*:*

By induction on *n*, the length of any cycle *jn*(*x*)*j* is a power of 2. We call a cycle*n*(*x*) stable if*m*(*x*) is an inert cycle for all *m n*. If*n*(*x*) is a stable cycle, then

*jm*(*x*)*j* = 2 *m n*+1 *jn* 1(*x*)*j; m n:*

For a stable cycle*n*(*x*), Lemma 3.1 guarantees that the map restricted to

*fy 2* Z₂ : *y xi*(mod 2 *n* ) for some *xi2n*(*x*)*g*

has no periodic points. Our main result concerning is as follows.

Theorem 3.1. *For the* 3*x* + 1 *conjugacy map, suppose that jn*(*x*)*j* 4 *and* *thatn*(*x*) *andn*+1(*x*) *are both inert cycles. Thenn*+2(*x*) *is also an inert cycle.* *Consequentlyn*(*x*) *is a stable cycle.*

Theorem 3.1 follows from Corollary 5.1 at the end of *x*5. The hypothesis *jn*(*x*)*j* 4 is necessary in Theorem 3.1. For example,5(3) = *f*3*g*, so both6(3) = *f*3*;*35*g* and7(3) = *f*3*;*99*;*67*;*35*g* are inert, but8(3) = *f*3*;*227*;*195*;*163*g* is split.

Corollary 3.1a. order( ^*n*) = order(*n*) = 2 *n* 4 *, for n* 6*.*

## Proof.6(5) = f5;17;37;49g is stable.

We next consider Table 2.2 in light of Theorem 3.1. Again let *Xn;j*denote the set of cycles of ^*n*of period 2 *j*. Call *Xn;j*stabilized if it consists entirely of stable cycles.

Corollary 3.1b. *Assume that all Xn;n jare stabilized for* 0 *j k* 1*, and that* *jXn;n kj* = *jXn*+1*;n*+1 *kj* = *jXn*+2*;n*+2 *kj. Then Xm;m kis stabilized for m n,* *and jXm;m kj* = *jXn;n kj.*

This criterion gives the stabilized region indicated in Table 2.2. For *n* = 20 over 90% of all elements in (Z*=*2 *n*

Z) are in stable cycles.
4. The *ax* + *b* Conjugacy Map
Consider now the *ax* + *b* function

(*ax* + *b*)*=*2 if *x* 1 (mod 2) (4.1) *Ta;b*(*x*) = *x=*2 if *x* 0 (mod 2),

where *ab* is odd. See [4], [5], [7], and [12] for various properties of *Ta;b*under iteration on Z. The 2-adic shift map *S* is conjugate to the general *ax* + *b* function *Ta;b*by the 1 P *d* *l* *ax* + *b* conjugacy map*a;b*: Z₂*!* Z₂; i.e.,*a;bS* *a;b* = *Ta;b*. If *x* =*l*2, where *fdlg* is a nite or innite sequence with 0 *d₁ < d₂ <*, then X (4.2)*a;b*(*x*) = *b a* *l* 2 *d* *l*; *l*

see [2]. Associated to*a;b*are the permutations*a;b;n*on Z*=*2 *n* Z obtained by reducing*a;b*mod 2 *n*. The following result generalizes Theorem 3.1.

Theorem 4.1. *For the ax* + *b conjugacy mapa;b, suppose that a cyclen*(*x*) *of* *a;b;nhas jn*(*x*)*j* 4*. (i) If a* 1 (mod 4)*, andn*(*x*) *is an inert cycle, then* *n*+1(*x*) *is an inert cycle. (ii) If a* 3 (mod 4)*, andn*(*x*) *andn*+1(*x*) *are both* *inert cycles, thenn*+2(*x*) *is an inert cycle.*

This theorem follows from Corollary 5.1 in *x*5. The proof actually shows that in case (i) the weaker hypothesis *jn*(*x*)*j* 2 suces, when *b* 3 (mod 4). There are examples of *ax*+ *b* conjugacy maps*a;b*for which all cycles eventually become stable. Such*a;b*then have no odd periodic points. Using Theorem 4.1 we easily check that the 25*x* 3 conjugacy map when taken mod 32 has an odd part consisting of two stable cycles of period 8.

5. The Highest Order Bit
Throughout this section, =*a;b*is a general *ax* + *b* conjugacy map, where *a* and *b* are odd. We analyze the high bit of the iterates of mod 2 *n*+2. All earlier results follow from Theorem 5.1 below. For *x 2* Z₂, expand *x* as

X *1* (5.1) *x* = bit*k*(*x*)2 *k* *;* *k*=0

where bit*k*(*x*) is either 0 or 1. Dene the bit sums

X *k* (5.2) pop*k*(*x*) := bit*j*(*x*)*:* *j*=0

The *ax* + *b* conjugacy map is then given by

X *1* <u>b</u> (5.3)*a;b*(*x*) = pop (*x*) bit*k*(*x*)2 *k* *;* *ak* *k*=0

by (4.2).

Lemma 5.1. *If y;z 2* Z₂ *with z y* (mod 2 *n* )*, then*

(*z*) (*y*) (*z y*)
(5.4) *n*+1<u>ab + 1 b(a 1)</u>*n*+2 2 + pop*n* 1(*y*) (bit*n*(*y*) + bit*n*(*z*)) (mod 2)*:* 2 2

*Proof.* Expand (*z*) (*y*) (mod 2 *n*+2 ) using (5.3). We have bit*k*(*z*) = bit*k*(*y*) and pop*k*(*z*) = pop*k*(*y*) for 0 *k n* 1, so the rst *n* terms in (*z*) (*y*) cancel. Thus

*n*<u>b b</u>

(*z*) (*y*) 2

|bit (z)|bit (y)|
|---|---|
|pop (z) n|n|
|n+1 pop (z)|pop (y) n+1|
||1|

pop (*y*) *anan* <u>b b</u> + 2 bit*n*+1(*z*) bit (*y*) *:* *an*+1*an*+1

Substitute *a* 1 *a* (mod 4) in the coecient of 2 *n*, and *b a* 1 (mod 2) in the coecient of 2 *n*+1 :

(*z*) (*y*) 2
*n* (*ba* pop*n*(*y*) bit*n*(*y*) *ba* pop*n*(*z*) bit*n*(*z*)) (5.5) *n*+1 *n*+2 + 2 (bit*n*+1(*z*) bit*n*+1(*y*)) (mod 2)*:*

## On the other hand

(5.6) *z y* 2 *n* (bit*n*(*z*) bit*n*(*y*)) + 2 *n*+1 (bit*n*+1(*z*) bit*n*+1(*y*)) (mod 2 *n*+2 )*:*

## Subtract (5.6) from (5.5):

(*z*) (*y*) (*z y*) 2
*n* ((*ba* pop*n*(*y*) +1) bit*n*(*y*) (*ba* pop*n*(*z*) +1) bit*n*(*z*)) (mod 2 *n*+2 )*:*

Substitute *a* *k* 1 + (*a* 1)*k* (mod 4), pop*k*(*x*) bit*k*(*x*) = (1 + pop*k* 1(*x*)) bit*k*(*x*), and then pop*n* 1(*z*) = pop*n* 1(*y*):

(*z*) (*y*) (*z y*) 2 *n* ((*b*(1 + (*a* 1) pop*n*(*y*)) + 1) bit*n*(*y*)
(*b*(1 + (*a* 1) pop*n*(*z*)) + 1) bit*n*(*z*))

2 *n* ((*ab* + 1 + *b*(*a* 1) pop*n* 1(*y*)) bit*n*(*y*)

(*ab* + 1 + *b*(*a* 1) pop*n* 1(*z*)) bit*n*(*z*))

2 *n* ((*ab* + 1 + *b*(*a* 1) pop*n* 1(*y*))(bit*n*(*y*) bit*n*(*z*))

*n*+1<u>ab + 1 b(a 1)</u>*n*+2 2 + pop*n* 1(*y*) (bit*n*(*y*) bit*n*(*z*)) (mod 2)*:* 2 2

## This is equivalent to (5.4).

Now x *x 2* Z₂, and x *n* 0. Set *jn*(*x*)*j* = 2 *j* and assume from now on that

(5.7)*n*+1(*x*) is inert,

so that *jn*+1(*x*)*j* = 2 *j*+1. We wish to determine whether or not*n*+2(*x*) is inert. According to (3.2) this occurs if and only if

2 *j*+1 *n*+1 *n*+2 (5.8) (*x*) *x* + 2 (mod 2)*:*

## We now introduce the quantities

*e* *k* [*i*] := bit*k*( *i*

(*x*))*:*
In terms of the *ek*[*i*], we have

(5.9)*n*+2(*x*) is inert *() en*+1[0] *6*= *en*+1[2 *j*+1]*;*

by (5.8). We proceed to evaluate *en*+1[2 *j*+1] *en*+1[0] mod 2. The main theorems of this paper are deduced from the following formula.

Theorem 5.1. *If jn*(*x*)*j* = 2 *j* *andn*+1(*x*) *is an inert cycle, then*

*j*+1<u>ab + 1</u>*j*<u>b(a 1)</u> (5.10) *en*+1[2] *en*+1[0] 1 + 2 + *N* (mod 2)*;* 2 2

*where*

2 X *j* 1 (5.11) *N* = pop*n* 1( *i*

(*x*))*:*
*i*=0

*i*+1+2 *j* *i*+1 *i*+2 *j* *i* *Proof.* First we dene *Xi*= ( (*x*) (*x*)) ( (*x*) (*x*)). Since

(*x*) is an inert cycle,
*i*+2 *j*

(*x*) *i*
(*x*) + 2 *n* (mod 2
*n*+1 ), so, by Lemma 5.1, *n*+1

*n*+1<u>ab + 1 b(a 1)</u>*i n*+2 *Xi*2 + pop*n* 1( (*x*)) (mod 2)*:* 2 2

## Adding up the Xigives

2 X *j* 1 *n*+1<u>ab + 1</u>*j*<u>b(a 1)</u>*n*+2 (5.12) *Xi*2 2 + *N* (mod 2)*:* *i*=0 2 2

Next dene *Yi*= 2 *n* ((*en*[*i* + 1 + 2 *j*] *en*[*i* + 1]) (*en*[*i* + 2 *j*] *en*[*i*])). The sum of the *Yi*telescopes:

2 X *j* 1 *Yi*= 2 *n* (*en*[2 *j*+1] *en*[2 *j*] *en*[2 *j*] + *en*[0])*:* *i*=0

Since*n*+1(*x*) is an inert cycle, *en*[0] = *en*[2 *j*+1] *6*= *en*[2 *j*], so

2 X *j* 1 (5.13) *Yi*= 2 *n* (2*en*[0] 2*en*[2 *j*]) 2 *n*+1 (mod 2 *n*+2 )*:* *i*=0

On the other hand,

*XiYi*2 *n*+1 (*en*+1[*i* + 1 + 2 *j*] *en*+1[*i* + 1] *en*+1[*i* + 2 *j*] + *en*+1[*i*])

2 *n*+1 (*en*+1[*i* + 1 + 2 *j*] + *en*+1[*i* + 1] *en*+1[*i* + 2 *j*] *en*+1[*i*])*:*

In this form the sum of *XiYi*also telescopes:

2 X *j* 1 (*XiYi*) 2 *n*+1 (*en*+1[2 *j*+1] *en*+1[0]) (mod 2 *n*+2 )*:* *i*=0

Comparing this sum with (5.12) and (5.13), we get

*n*+1 *j*+1 *n*+1<u>ab + 1</u>*j*<u>b(a 1)</u>*n*+1 *n*+2 2 (*en*+1[2] *en*+1[0]) 2 2 + *N* 2 (mod 2)*;* 2 2

## which implies (5.10).

Corollary 5.1. *(i) If a* 1 (mod 4)*, then*

*j*+1 1 (mod 2) *if b* 3 (mod 4) *or j* 1 *e* *n*+1[2] *en*+1[0] 0 (mod 2) *otherwise.*

*(ii) If a* 3 (mod 4)*, andn*(*x*) *is inert, then*

*j*+1 1 (mod 2) *if j* 2*,* *e* *n*+1[2] *en*+1[0] 0 (mod 2) *if j* = 1*.*

Note that (i) proves Theorem 4.1(i), and (ii) proves Theorem 4.1(ii), using (5.9). Theorem 3.1 then follows as a special case of Theorem 4.1(ii).

*Proof.* (i) Here *a* 1 (mod 4), so the term involving *N* in (5.10) drops out.

(ii) Here *a* 3 (mod 4), and *j* 1, so (5.10) simplies to

*e* *n*+1[2 *j*+1] *en*+1[0] 1 + *N* (mod 2)*:*

## The inertness ofn(x) gives

*i*+2 *j* 1 *i* bit*n* 1( (*x*)) = 1 bit*n* 1( (*x*))*;*

so *j* 1 pop*n* 1( *i*+2

(*x*)) + pop*n* 1(
*i*

(*x*)) 1 (mod 2)*:*
Thus

2 *j* X 1 1 2 *j* X 1 1 *i*+2 *j* 1 *i j* 1 *N* = pop*n* 1( (*x*)) + pop*n* 1( (*x*)) 1 = 2 (mod 2)*:* *i*=0 *i*=0

## Now (ii) follows.

6. Cycle Structure of ^*n*: Short Cycles
We consider the behavior of \short" cycles of the 3*x* + 1 conjugacy map; i.e., the behavior of *jXn;jj* as *n !1* for xed *j*. We describe a heuristic model which relates the asymptotics of *jXn;jj* to the number of global odd periodic points of. We rst note that the odd periodic points Per () of determine the entire set Per() of periodic points of. The relation

## (6.1) (2x) = 2(x)

implies that *x* has period 2 *j* if and only if 2*x* has period 2 *j*. Thus

(6.2) Per() = 2 *k* *x* : *k* 0 and *x 2* Per () *:*

Let *Fj*be the number of orbits of containing an odd periodic point of minimal period 2 *j*. The 3*x*+ 1 Conjugacy Finiteness Conjecture of *x*2 asserts that all *Fj*are nite. We obtain a simple heuristic model for the 1-cycles *Xn;*1of ^*n*by classifying them into two types: those arising by reduction mod 2 *n* from an odd xed point of, and all the rest. Call these \immortal" and \mortal" 1-cycles, respectively. Our heuristic model is to assume that each \mortal" 1-cycle has equal probability of splitting or remaining inert, independently of all other 1-cycles. When a \mortal" 1-cycle splits, both its progeny in *Xn*+1*;*1are \mortal." An \immortal" 1-cycle in *Xn;*1always splits, and gives rise to two 1-cycles in *Xn*+1*;*1, at least one of which is \immortal." We also assume that only *F₀* \immortal" 1-cycles appear in total, i.e., for all large enough *n* each \immortal" 1-cycle splits into one \immortal" 1-cycle and one \mortal" 1-cycle. This model is a branching process model with two types of individuals. The expected number of individuals *Zn;*1at step *n* is

(6.3) *E*[*Zn;*1] = *F₀n* + *c₀;*

where *c₀* is a constant depending on the levels of the initial occurrences of the *F₀* \immortal" 1-cycles. The empirical data in Tables 6.3 and 6.4 seem consistent with this model, with *F₀* = 2. We know that *F₀* 2 in any case. The two \immortal" 1-cycles that we know of both appear at *n* = 1, so that if *F₀* = 2, then *c₀* = 0 in (6.3). To obtain a heuristic model for *jXn;jj* when *j* 1, we use a rened classication of cycles of ^*n*. A step consists of passing from ^*n* 1to ^*n*. For 0 *d j n* let *Xn;j;d*denote the set of cycles of ^*n*of size 2 *j* which have remained inert for exactly *d* steps. Let *Yn;j;d*denote the subset of *Xn;j;d*that consists of cycles that split in going to ^*n*+1. Then we have

X *n* *jXn*+1*;j;*0*j* = 2 *jYn;j;dj* *d*=0 and *jXn*+1*;j*+1*;d*+1*j* = *jXn;j;djjYn;j;dj :*

We know the following facts about these quantities:

(1) If a cycle of length at least 8 has been inert for *d* 2 steps, it remains inert. Thus *jYn;j;dj* = 0 if *j* 3 and *d* 2.
(2) Any cycle of length 4 which has been inert for *d* = 2 steps must split; i.e., *jXn;*2*;*2*j* = *jYn;*2*;*2*j*.
(3) Any odd periodic point *x* of of period 2
*j* gives rise to a cycle of period 2 *j*

of ^*n*for all suciently large *n*. This cycle always splits. Such cycles are in both *Xn;j;*0and *Yn;j;*0. The quantity we are interested in is

X *n* *jXn;jj* = *jXn;j;dj :* *d*=0

The facts above imply that *jXn;jj* is entirely determined by knowledge of *jXm;j;*0*j*, *jYm;j;*0*j*, and *jYm;j;*1*j*, for all *m n*. Our heuristic model is then to suppose the following:

(1) Each cycle in *Xn;j;*1has (independently) probability 1*=*2 of falling in *Yn;j;*1.
(2) Each \mortal" cycle in *Xn;j;*0has (independently) probability 1*=*2 of falling in *Yn;j;*0, and if so its two progeny in *Xn*+1*;j;*0are \mortal."
(3) Each \immortal" cycle in *Xn;j;*0lies in *Yn;j;*0, and one of its progeny in *Xn*+1*;j;*0is \immortal" and the other is \mortal," with nitely many excep- tions.
This is a multi-type branching process model. If *Zn;j*denotes the total number of individuals in such a process, then one may calculate that, for large *n*,

121 1 (6.4) *E*[*Zn;*1] = *F₀n* + (*F₁* + *F₀*)*n F₁* + *F₀* + *c₁;* 4 4 2 in which *c₁* is a constant depending on the initial occurrence of \immortal" cycles. (We assume that *c₀* = 0.) For *j* 2, where stable cycles may occur, the formula for *E*[*Zn;j*] becomes quite complicated. It might be interesting to further compare predictions of this model for *j* 1 with actual data for. We know of one odd periodic cycle of of length 2, namely *f*1*;* 1*=*3*g*; i.e., (1) = 1*=*3 and ( 1*=*3) = 1. Thus *F₁* 1.

## Appendix A. Solenoidal Maps

Call a map *F* : Z₂*!* Z₂ solenoidal if, for all *n*,

(A.1) *x y* (mod 2 *n* ) =*) F* (*x*) *F* (*y*) (mod 2 *n* )*:*

An equivalent condition in terms of the 2-adic metric *jj₂* is that *F* is nonexpand- ing; i.e.,

(A.2) *jF*(*x*) *F* (*y*)*j₂ jx yj₂;* all *x;y 2* Z₂.

If *F₁* and *F₂* are solenoidal maps, then so is *F₁ F₂*. Call a family of functions *Fn*: Z*=*2 *n* Z*!* Z*=*2 *n* Z compatible if *Fn*agrees with *Fn* 1under projection*n*: Z*=*2 *n* Z*!* Z*=*2 *n* 1 Z; i.e., if*nFn*= *Fn* 1 *n*. A compatible family *fFng* has an inverse limit *F* : Z₂*!* Z₂ dened by

(A.3) *F* (*x*) *Fn*(*x*) (mod 2 *n* )*;* for all *n*.

The term \solenoidal" is justied by the following lemma.

Lemma A.1. *F is solenoidal if and only if F is the inverse limit of a compatible* *family fFng.*

*Proof.* If *F* is solenoidal, then *F* mod 2 *n* induces a function *Fn*: Z*=*2 *n* Z*!* Z*=*2 *n* Z, for each *n*; and *fFng* is a compatible family. The reverse implication follows from (A.3).

Lemma A.2. *Let U be the inverse limit of a compatible family fUng. Then the* *following are equivalent. (i) U is a bijection. (ii) For each n, Unis a permutation.* *(iii) For each n, if U*(*x*) *U* (*y*) (mod 2 *n* ) *then x y* (mod 2 *n* )*.*

*Proof.* (i) =*)* (ii). *U* is surjective, so *Un*is surjective. (ii) =*)* (i). Write *Vn*= *Un* 1. Then *fVng* is a compatible family. Let *V* be its inverse limit. By construction *U V* is the inverse limit of identity functions, so *U V* is the identity. Similarly *V U* is the identity. Hence *U* is a bijection. (ii) =*)* (iii). If *U* (*x*) *U* (*y*) (mod 2 *n* ) then *Un*(*x* mod 2 *n* ) = *Un*(*y* mod 2 *n* ) so *x* mod 2 *n* = *y* mod 2 *n*. (iii) =*)* (ii). Suppose that *Un*(*a*) = *Un*(*b*). Select *x* and *y* in Z₂ such that *a* = *x* mod 2 *n*, *b* = *y* mod 2 *n*. Then *Un*(*x* mod 2 *n* ) = *Un*(*y* mod 2 *n* ), so *U* (*x*) *U* (*y*) (mod 2 *n* ), so *x y* (mod 2 *n* ), so *a* = *b*.

Corollary A.3. *The following are equivalent. (i) U is a solenoidal bijection. (ii)* *U is a solenoidal homeomorphism. (iii) U is a* 2*-adic isometry.*

*U* is a 2-adic isometry if *jU*(*x*) *U* (*y*)*j₂* = *jx yj₂*.

*Proof.* (i) =*)* (iii). *U* is solenoidal so *jU*(*x*) *U* (*y*)*j₂ jx yj₂*. On the other hand, by Lemma A.1, *U* is an inverse limit; and *U* is a bijection, so *jU*(*x*) *U* (*y*)*j₂* *jx yj₂* by Lemma A.2(i =*)* iii). (iii) =*)* (ii). Since *jU*(*x*) *U* (*y*)*j₂ jx yj₂*, *U* is solenoidal. By Lemma

A.1, *U* is an inverse limit; by Lemma A.2(iii =*)* i), *U* is a bijection. Since *jU*(*x*) *U* (*y*)*j₂ jx yj₂*, *U*
1 is solenoidal. Finally, solenoidal implies continuous. (ii) =*)* (i). Immediate.

Appendix B. Functions Solenoidally Conjugate to the Shift

For any two solenoidal bijections *V₀;V₁* dene *UV₀;V*1: Z₂*!* Z₂ by

*V₀*(*x=*2) if *x* 0 (mod 2), *U* (*x*) = *V₁*((*x* 1)*=*2) if *x* 1 (mod 2).

For example, take *V₀*(*x*) = *x* and *V₁*(*x*) = *ax* + (*a* + *b*)*=*2; then *UV₀;V*1is the *ax* + *b* function. In this appendix we show that a map is solenoidally conjugate to the 2-adic shift map *S*|i.e., conjugate to *S* by a solenoidal bijection|if and only if it is of the form *UV₀;V*1.

Lemma B.1. *Let V be a solenoidal bijection. If z w* (mod 2 *m* 1 ) *then V* (*z*) *V* (*w*) + *z w* (mod 2 *m* )*.*

*Proof.* If *z w* (mod 2 *m* ) then *V* (*z*) *V* (*w*) (mod 2 *m* ). If *z w* + 2 *m* 1 (mod 2 *m* ) then still *V* (*z*) *V* (*w*) (mod 2 *m* 1 ). By Corol- lary A.3, *V* is an isometry, so if *V* (*z*) *V* (*w*) (mod 2 *m* ) then *z w* (mod 2 *m* ), contradiction. Thus *V* (*z*) *V* (*w*) + 2 *m* 1 (mod 2 *m* ).

Lemma B.2. *Set U* = *UV₀;V*1*. Fix m* 1*. If y x* + 2 *m* *e* (mod 2 *m*+1 ) *then* *U* (*y*) *U* (*x*) + 2 *m* 1 *e* (mod 2 *m* )*.*

*Proof.* Put *b* = *x* mod 2; then *U* (*x*) = *Vb*(*S*(*x*)). Also *U* (*y*) = *Vb*(*S*(*y*)), since *y* *x* (mod 2). We have *S*(*y*) *S*(*x*) + 2 *m* 1 *e* (mod 2 *m* ); by Lemma B.1, *Vb*(*S*(*y*)) *Vb*(*S*(*x*)) + 2 *m* 1 *e* (mod 2 *m* ).

Lemma B.3. *Set U* = *UV₀;V*1*. Fix m j* 1*. If y x* + 2 *m* *e* (mod 2 *m*+1 ) *then* *U* *j*

(*y*) *U* *j*
(*x*) + 2 *m j* *e* (mod 2
*m j*+1 )*.*

*Proof.* Lemma B.2 and induction on *j*.

Lemma B.4. *Set U* = *UV₀;V*1*. Fix m* 1*. If y x* + 2 *m* *e* (mod 2 *m*+1 ) *then* *U* *m*

(*y*) *U* *m*
(*x*) + *e* (mod 2)*.*
*Proof.* Lemma B.3 with *j* = *m*.

Lemma B.5. *Set U* = *UV₀;V*1*. Fix b₀;b₁;b₂;::: 2 f*0*;* 1*g. Dene x₀* = 0 *and* *xm*+1= *xm*+ 2 *m* (*bmU* *m* (*xm*))*. Then y xm*(mod 2 *m* ) *if and only if U* *i*

(*y*)
*b* *i*(mod 2) *for* 0 *i < m.*

*Proof.* We induct on *m*. For *m* = 0 there is nothing to prove. Say *y xm*+1(mod 2 *m*+1 ). Then *y xm*+ 2 *m* (*bmU* *m* (*xm*)) (mod 2 *m*+1 ); by Lemma B.4, *U* *m*

(*y*) *U* *m* (*xm*) + *bmU*
*m* (*xm*) = *bm*(mod 2). Also *y* *xm*(mod 2 *m* ), so by the inductive hypothesis *U* *i*

(*y*) *bi*(mod 2) for 0 *i < m*.
Conversely, say *U* *i*

(*y*) *bi*(mod 2) for 0 *i m*. By the inductive hypothesis
*y xm*(mod 2 *m* ). Write *y* = *xm*+ 2 *m*

*e*. Then *bmU*
*m*

(*y*) *U* *m* (*xm*) +*e* (mod 2)
by Lemma B.4. Thus *y xm*+ 2 *m* (*bmU* *m* (*xm*)) = *xm*+1(mod 2 *m*+1 ). P₁ *m m* Theorem B.1. *Set U* = *UV₀;V*1*. Dene Q*(*x*) =*m*=0(*U* (*x*) mod 2)2*. Then* *Q is a solenoidal bijection, and U* = *Q* 1 *S Q.*

Thus any map of the form *UV₀;V*1is solenoidally conjugate to *S*. (See Theorem

B.2 below for the converse.) *Q*
1 generalizes the *ax* + *b* conjugacy map.

*Proof.* Injective: Say *Q*(*y*) = *Q*(*x*). Dene *bm*= *U* *m*

(*x*) mod 2; then *U*
*m*

(*y*)
*U* *m*

(*x*) *bm*(mod 2). Next dene *x₀* = 0 and *xm*+1= *xm*+ 2
*m* (*bmU* *m* (*xm*)). By Lemma B.5, *y xm*(mod 2 *m* ) and *x xm*(mod 2 *m* ). Thus *y x* (mod 2 *m* ) for every *m*; i.e., *y* = *x*. Solenoidal: Say *y x* (mod 2 *n* ). Dene *bm*= *U* *m*

(*x*) mod 2, *x₀* = 0, and
*xm*+1= *xm*+ 2 *m* (*bmU* *m* (*xm*)). Then *x xn*(mod 2 *n* ) by Lemma B.5, so *y xn*(mod 2 *n* ); by Lemma B.5 again, *U* *m*

(*y*) *bm*(mod 2) for 0 *m < n*. Thus
*Q*(*y*) *Q*(*x*) (mod 2 *n* ). P*1* *i* Surjective: Given *b* =*i*=0*bi*2 with *bi2f*0*;* 1*g*, dene *x₀* = 0 and *xm*+1= *xm*+ 2 *m* (*bmU* *m* (*xm*)). Since *xm*+1*xm*(mod 2 *m* ) the sequence *x₁;x₂;:::* converges to a 2-adic limit *y*, with *y xm*(mod 2 *m* ). By Lemma B.5, *U* *m*

(*y*) *bm*(mod 2)
for all *m*. Thus *Q*(*y*) = *b*. Finally, it is immediate from the denition of *Q* that *Q U* = *S Q*.

Theorem B.2. *Let Q be a solenoidal bijection. Dene U* = *Q* 1 *S Q. Then* *U* = *UV₀;V*1*for some solenoidal bijections V₀;V₁.*

*Proof.* If *Q*(0) is even then *Q* 1

(*x*) *x* (mod 2) for all *x*; so write
1 2*W₀*(*x=*2) if *x* 0 (mod 2), *Q* (*x*) = 1 + 2*W₁*((*x* 1)*=*2) if *x* 1 (mod 2).

Then *W₀;W₁* are solenoidal bijections, and *U* = *UV₀;V*1where *Vi*= *Q Wi*. Similarly, if *Q*(0) is odd then *Q* 1

(*x*) 1 *x* (mod 2) for all *x*; so write
1 1 + 2*W₀*(*x=*2) if *x* 0 (mod 2), *Q* (*x*) = 2*W₁*((*x* 1)*=*2) if *x* 1 (mod 2).

Again *W₀;W₁* are solenoidal bijections, and *U* = *UV₀;V*1where *Vi*= *Q Wi*.

References

1. E. Akin, *Why is the* 3*x* + 1 *problem so hard?*, to appear, Math. Magazine.
2. D. J. Bernstein, *A non-iterative* 2*-adic statement of the* 3*x*+ 1 *conjecture*, Proc. Amer. Math. Soc. 121 (1994), 405{408.
3. M. Boyle, J. Franks, B. Kitchens, *Automorphisms of one-sided subshifts of nite type*, Ergod. Th. Dyn. Sys. 10 (1990), 421{449.
4. R. E. Crandall, *On the ‘*3*x* + 1*’ problem*, Math. Comp. 32 (1978), 1281{1292.
5. Z. Franco, C. Pomerance, *On a conjecture of Crandall concerning the QX* + 1 *problem*, to appear, Math. Comp. 49 (1995).
6. G. Hedlund, *Endomorphisms and automorphisms of the shift dynamical system*, Math. Sys- tems Theory 3 (1969), 320{375.
7. E. Heppner, *Eine Bemerkung zum Hasse-Syracuse Algorithmus*, Arch. Math. 31 (1978), 317{
320.
8. J. C. Lagarias, *The* 3*x* + 1 *problem and its generalizations*, Amer. Math. Monthly 92 (1985), 3{23.
9. J. C. Lagarias, *The set of rational cycles for the* 3*x*+ 1 *problem*, Acta Arithmetica 56 (1990), 33{53.
10. H. Muller, *Das ‘*3*n* + 1*’ Problem*, Mitteilungen der Math. Ges. Hamburg 12 (1991), 231{251.
11. H. Muller, *Uber eine Klasse* 2*-adischer Funktionen im Zussamenhang mit dem \*3*x* + 1*"-* *Problem*, Abh. Math. Sem. Univ. Hamburg 64 (1994), 293{302.
12. R. P. Steiner, *On the \QX* + 1 *problem," Q odd, I, II*, Fibonacci Quart. 19 (1981), 285{288, 293{296. Department of Mathematics, University of California, Berkeley, CA 94720 *Current address*: Department of Mathematics, Statistics, and Computer Science, The Univer- sity of Illinois at Chicago, Chicago, IL 60607{7045

*E-mail address*: djb@math.uic.edu

AT&T Bell Laboratories, Murray Hill, NJ 07974 *E-mail address*: jcl@research.att.com
