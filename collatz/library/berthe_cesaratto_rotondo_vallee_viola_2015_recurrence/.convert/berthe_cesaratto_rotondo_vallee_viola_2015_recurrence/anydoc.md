# Recurrence function on Sturmian words: a probabilistic study

V. Berthe¹, E. Cesaratto², P. Rotondo³, B. Vallee⁴, and A. Viola³ 1 LIAFA, CNRS UMR 7089, Univ. Paris Diderot, France 2 Conicet and Univ. Nac. of Gral. Sarmiento, Argentina
3 Universidad de la Republica,Uruguay 4 GREYC, CNRS UMR 6072, Univ. de Caen, France

Abstract. This paper is a rst attempt to describe the probabilistic behaviour of a random Sturmian word. It performs the probabilistic analysis of the recurrence function which provides precise information on the structure of such a word. With each Sturmian word of slope, we associate particular sequences of factor lengths which have a given \position" with respect to the sequence of continuants of, we then let to be uniformly drawn inside the unit interval [0*;*1]. This probabilistic model is well-adapted to better understand the role of the position in the recurrence properties.

## 1 Introduction

The recurrence function measures the \complexity" of an innite word and de- scribes the possible occurrences of nite factors inside it together with the maxi- mal gaps between successive occurrences. This recurrence function is thus widely studied, notably in the case of Sturmian words (see [3,9]) which are in a precise sense the simplest innite words which are not eventually periodic (see e.g. [8]). With each Sturmian word is associated an irrational number, and many of its characteristics depend on the continued fraction expansion of. This is in particular the case for the recurrence function *n 7! R* (*n*), where the integer *R* (*n*) is the length of the smallest \window" which is needed for discovering the set *L* (*n*) of all the nite factors of length *n* inside. As this set *L* (*n*) is widely used in many applications of Sturmian words (for instance quasicrystals, or digital geometry), the function *n 7! R* (*n*) thus intervenes very often as a pre-computation cost, and it is important to better understand this function \on average", when the real is randomly chosen in the unit interval. Most of the classical studies on the recurrence function deal with a *xed*, and the usual focus is put on *extremal* behaviours of the recurrence function. Here, we adopt a \dual" approach which is probabilistic: with each, we associate *particular* sequences of indices *n* (i.e., factor lengths), which have a *given* \po- sition" with respect to the sequence of continuants (*qk*())*k*, we then let be *uniformly drawn* inside the unit interval, and we perform a *probabilistic* study to better understand the role of the position in the recurrence function. The expression of the recurrence function is recalled in Section 2. Our viewpoint and our main results are given in Section 3. Proofs are provided in Section 4.

V. Berthe, E. Cesaratto, P. Rotondo, B. Vallee, and A. Viola
## 2 The recurrence function of Sturmian words

*p* Notation. In the sequel *’* = ( 5 1)*=*2 = 0*:* 6180339 *:::* stands for the inverse of the golden ratio, and for two integers *a;b*, the set of integers *n* that satisfy *a n b* is denoted by [[*a;b*]] := [*a;b*] *\* N. We consider a nite set *A* of *symbols*, called *alphabet*. Let *u* = (*un*)*n2*Nbe an innite word in *A* N. A nite word *w* of length *n* is a factor of *u* if there exists an index *m* for which *w* = *um:::um*+*n* 1. Let *Lu*(*n*) stand for the set of factors of length *n* of *u*. Two functions describe the set *Lu*(*n*) inside the word *u*, namely the complexity and the recurrence function. The (*factor*) *complexity function* of the innite word *u* is dened as the sequence *n 7! pu*(*n*) := *jLu*(*n*)*j*. The eventually periodic words are the simplest ones, in terms of the complexity function, and satisfy *pu*(*n*) *n* for some *n*. The simplest words that are not eventually periodic satisfy the equality *pu*(*n*) = *n*+1 for each *n* 0*:* Such words do exist, they are called *Sturmian words*. Moreover, Morse and Hedlund provided a powerful arithmetic description of Sturmian words (see also [8] for more on Sturmian words).

Proposition 1. [Morse and Hedlund][9] *Associate with a pair* (*;*) *2* [0*;*1] 2

*the two innite words* <u>S</u>(*;*) *and* S(*;*) *whose n-th symbols are respectively*

<u>u</u>*n*= *b* (*n* + 1) + *cbn* + *c; un*= *d* (*n* + 1) + *edn* + *e:*

*Then a word u 2f*0*;* 1*g* N *is Sturmian if and only if it equals* <u>S</u>(*;*) *or* S(*;*) *for a pair* (*;*) *formed with an irrational 2*]0*;*1[ *and a real 2* [0*;*1[*.*

It is also important to study where nite factors occur inside the innite word

*u*. An innite word *u 2A*
N is *uniformly recurrent* if every factor of *u* appears innitely often and with bounded gaps. More precisely, denote by *wu*(*q;n*) the minimal number of symbols *uk*with *k q* which have to be inspected for discovering the whole set *Lu*(*n*) from the index *q*. Then,the integer *wu*(*q;n*) is a sort of \waiting time". Then *u* is uniformly recurrent if each set *fwu*(*q;n*); *q 2* N*g* is bounded, and the *recurrence function n 7! Ru*(*n*) is dened as *Ru*(*n*) := max*fwu*(*q;n*); *q 2* N*g*. We then recover the usual denition: Any factor of length *Ru*(*n*) of *u* contains all the factors of length *n* of *u*, and the length *Ru*(*n*) is the smallest integer which satises this property. The inequality *Ru*(*n*) *pu*(*n*) + *n* 1 thus holds. Any Sturmian word is uniformly recurrent. Its recurrence function only depends on the slope and is thus denoted by *n 7! R* (*n*). Moreover, it only depends on via its *continuants*. We now recall this notion which plays a central role in the paper. Consider the *continued fraction expansion* of the irrational

<u>1</u> = = [*m₁;m₂;:::;mk;:::*]*:* <u>1</u> *m₁* +

.. <u>1</u>. +
<u>1</u> *mk*+ ...

Recurrence function on Sturmian words: a probabilistic study

The positive integers *mk*are called the *partial quotients*. The truncated expan- sion [*m₁;:::;mk*] at depth *k* denes a rational, and the *continuant qk*() is the denominator of this rational. The continuant sequence satises *q*1= 0*;q₀* = 1 and for any *k* 1 the recurrence *qk*= *mkqk* 1+ *qk* 2for all *k*. The following result due to Morse and Hedlund relates the recurrence function *R* (*n*) and the sequence *k 7! qk*().

Proposition 2. [Morse and Hedlund] [9] *For any Sturmian word of slope, the* *recurrence function n 7! R* (*n*) *is piecewise ane and satises*

*R* (*n*) = *n* 1 + *qk*() + *qk* 1()*; for any n 2* [[*qk* 1()*;qk*() 1]]*:*

R α

(n) Rα (n) 30
40 25 20 30 15 20 10 5 10 0 2 4 6 8 10 12 0 q₀ =1 q₁ =2 q₂ =3 q₃ =5 q₄ =8 q₅ =13 n q₀ =1 q₁ =2 q₂ =3 5 q₃ =8 10 q₄ =11 15 q₅ =19 n

Fig. 1. Two instances of recurrence functions

*p* *n 7! R* (*n*) associated with = *’* 2 (left) and = 1*=e* (right), with *’* = ( 5 1)*=*2 being the inverse of the golden ratio.

It is thus natural to study the quotient *S*(*;n*) := (*R* (*n*)+1)*=n*. When *n* belongs to the interval [[*qk* 1()*;qk*() 1]], this quotient depends itself on two quotients: the quotient *xk*() := *qk* 1()*=qk*(), and the quotient *yk*() := *n=qk*(), and

<u>R (n) + 1 1 + xk()</u> *S*(*;n*) := = 1 + *:* (1) *n yk*()

As *yk*() belongs to the interval [*xk*()*;*1], the following bounds hold

<u>R (n) + 1 1</u> 2 + *xk*() 2 + (2) *n xk*()

(the lower bound holds for *n* close to *qk*() whereas the upper bound is attained for *n* = *qk* 1()). The ratio *xk*() belongs to]0*;*1], and the Borel-Bernstein Theorem (see e.g. [6]) proves that lim inf*k!1xk*() = 0 for almost any irrational. More precisely:

Proposition 3. (*i*) *For any irrational real, one has*

<u>R (n)</u> lim inf 3*:* *n!1 n* (*ii*)[Morse and Hedlund] [9] *For almost any irrational, one has*

<u>R (n) R (n)</u> lim sup = +*1; and* lim sup 1+*"* = 0 *for " >* 0*:* *n!1n*log*nn!1n*(log*n*)

## 3 Probabilistic model and main results

The two extreme bounds in Eq.(2) may be very dierent, notably when *xk*() is small. We wish to study the behaviour of the ratio *S*(*;n*) when *n* is any integer in [[*qk* 1()*;qk*() 1]]. Eq.(1) shows the role of the quotient *n=qk*(called *yk*() there) and leads to the notion of *position*.

3.1 Position. We consider a xed sequence (*k*)*k*with values in [0*;*1[, and for each *2I* := [0*;*1], and each *k 2* N, we consider the real number at (barycentric) position*k* inside the interval [[*qk* 1()*;qk*() 1]], namely
*hki* *n*e *k* () := *qk* 1() +*k*(*qk*() *qk* 1()), together with its integer part (which belongs to [[*qk* 1()*;qk*() 1]]), *hki hki* *n* *k* () = *bn*e *k* ()*c* = *qk* 1() + *bk*(*qk*() *qk* 1())*c:* *hki* The subsequence (*n* *k*

())*k*is *the subsequence associated with the positionsk*.
We are interested in the subsequence of *n 7! S*(*;n*) associated with the subse- *hki hki hki* quence *fn* *k* ()*; k 2* N*g*, and we then let *S* *k* () := *S*(*;n* *k*

()), namely
*hki*<u>qk 1() + qk() qk 1() + qk()</u>

|h i k n () k If we drop the integer part in the expression of h i k e ()), namely, k q () + q () k 1 k|= 1 +|q () + b (q () q () c k 1 k k k 1 h i k S, we deal with the sequence k q () + q () k 1 k|
|---|---|---|
|h i k n e () k which is expressed with the two sequences (|= 1 +|q () + (q () q ()) k 1 k k k 1 x ()) and () as k k k 1 + x|
|) = f (x ()) k k f), that may be \tranfered" to the sequence Consider a sequence the k-th partial quotient of m + 2 k|with quences are \close enough". The following result provides such a rst instance () k|f (x) := 1 + : x + (1 x) provides a precise knowledge on the sequence h i k S () since the two se- k with 2 [0; 1], and let 2 [0 k k. Then, x () 1 = (m + 1) k k m + 2 k h i k e|

*S* *k* () = 1 + *:* (3)

*S* e *k* *k* () := *S*(*; n* *h i*

*S* e *k* *k* () = 1 +*;* (4) *h i*

*S* e *k* *k* ( (5) *h i*

The study of the function *S* e *k* *k* ( *h i*

### of this strategy:

### Proposition 4.;1]nQ.

(*i*) *Denote by mkand* *S* e *k* *k*
() *2* 1 +*;* 3 *or S* *k* () *2* 3*;*1 + *h i* *k* *mk*+ 1*kmk*+ 1

### depending whetherk2 [1=2;1] ork2 [0; 1=2].

*hki* (*ii*) *The sequence S* *k* () *is bounded if has bounded partial quotients or if the* *sequence* (*k*) *admits a strictly positive lower bound.*

*Proof.* The map *f* : [0*;*1]*!* R is strictly decreasing when *2*]0*;* 1*=*2[, and strictly increasing when *2*]1*=*2*;*1[. This is the constant function equal to 3 when = 1*=*2. For any *a 2*]0*;*1[, the image *f* ([*a;* 1]) is the interval with endpoints 3 and *f* (*a*). This proves Assertion (*i*). With the two inequalities *h i h i* 1 *k h i h i* *n*e *k* *n* *k* *q* *k* 1*’*, 0 *n*e*knk*1, we obtain the inequality

*h i*e*h i*<u>qk+ qk 1</u> *h i h i*<u>1 qk+ qk 1</u> *k* 1e*h i* 0 *S* *k* *S* *k* = *h i h i* (*n*e *k* *n* *k* ) *h i* *’ S* *k* *;* (6) *n* *k* *n*e *k* *q* *k* 1 *n*e *k*

### and we apply (i).

3.2 Probabilistic model Let us describe now our *probabilistic model*. We choose a sequence (*k*)*k*of positions that will be *xed*. This denes, for each real, a sequence of indices *hki hki* *nk*:= *n* *k*, and then a sequence of real numbers *k 7! S*
*k* (). When the real is random, and uniformly drawn in the unit interval *I* = [0*;*1], the sequence *hki* *k 7! S* *k* becomes a sequence of random variables, and we study the mean *hki* value and the distribution of the sequence *k 7! S* *k* for *k !1*. *hki* For any position, the index *n* *k* belongs to the interval [[*qk* 1*;qk*1]]. Then, as the expectations for *2* [0*;*1] of the two extreme sequences *k 7!* log*qk* 1(), *k 7!* log*qk*() satisfy the same estimates (see [7]), it is also the case for the *hki* expectation for *2* [0*;*1] of the sequence *k 7!* log*n* *k* (). It thus satises

2 *hki* E[log*n* *k*] = *k* + *O*(1)*;* (7) 12 log 2

and it is of linear growth with respect to *k*.

3.3 Results for a constant position We rst consider the case where the sequence (*k*)*k*is a constant sequence that takes a xed value, and we study the expectation and the distribution of the
*h i* sequence *k 7! S* *k* of random variables, when *k! 1*, as a function of the position. Theorem 1 below shows that there are two main cases:

(*a*)the case when = 0; here, the expectations are innite, but the functions *h*0*i* *k 7! S* *k*
admit a limit density;

(*b*)the case when *6*= 0; here, both the expectations and the densities have a nite limit; the case = 1*=*2 is particular, as the limit density is a Dirac measure, concentrated at the value 3.

For indices *n* associated with parameters satisfying0*>* 0, we exhibit a behaviour for the sequence *n 7! R* (*n*) which is thus \linear on average"; the \log*n*" behaviour of Proposition 3 does not occur in this case. *p* Theorem 1. [Fixed position] *Let ’* = ( 5 1)*=*2 *<* 1*. The following holds* *h i* *for the random variables S* *k* *.* *h i*

(*i*)[Expectations] *For each 2*]0*;*1]*, their expected values* E[*S*
*k*] *satisfy*

1 *j*log *j ’* 2*k* *j*log *j* *h i k* E[*S* *k*] = 1 + + *O* + *O ’;* (8) log 2 1 1

*with the constants in the O{term being uniform with respect to and k.* (*ii*)[Limit density] *For each 2* [0*;*1] *with 6*= 1*=*2*, they admit a limit density* *s* *h i* *equal to*

*h i*<u>1 1</u> *s* (*x*) = 1*I*(*x*)*;* (9) log 2 (*x* 1) *jx*(1) + 2*j*

*where I is the real interval with endpoints* 3 *and* 1 + 1*=.* *More precisely, for any b 2 I, one has* h i Z*b* <u>1</u> *h i h i k* P *S* *k* *b* = *s* (*x*) *dx* + *O ’;* 0*b* *where the constant of the O{term is uniform with respect to b and k. It is* *also uniform with respect to when satises j* 1*=*2*j*0*for any*0*>* 0*.*

lim k [Sk〈µ〉] 5

4.5 4
3.5 3
2.5
µ 0 0.2 0.4 0.6 0.8 1

Fig. 2. On the left, the graph of lim*k!1*E[*Sk*

*h i*] as a function of. On the right, the graph of the density *s* *h*0*i*.

3.4 Results when the sequence*k!* 0 We now focus on the dicult case, when the sequence (*k*)*k*is no longer constant, and we consider a sequence (*k*)*k*of positions which tends to 0. We rst consider in Theorem 2 below sequences (*k*)*k*which tend exponentially fast to 0, and we observe that the expectations are of order *k*. We then consider general sequences
(*k*)*k*which tend to 0, and we show that the associated random variables admit a limit density, with a speed of convergence which depends on the sequence (*k*)*k*.

Theorem 2. [Sequence*k!* 0] *The following holds for the random variables* *h i* *S* *k* *associated with a sequencek!* 0*.*

(*i*)[Expectations] *Consider the sequencek*=
*k* *, with 2* [*’* 2 *;*1[*. Then*

*h* *k* *i*<u>jlog j</u> E[*S* *k*] = *k* + *O*(1)*;* (10) log 2

*where the constant hidden in the O{term is uniform with respect to and k.* *For any, and for each 2* [*’* 2 *;*1[*, there exists an increasing subsequence* *N* (*;*) *of indices n for which*

<u>R (n) 12jlog j</u> E 2 log*n* = *O*(1) (*n !1*)*:* (11) *n*

*For any <* 1*, ifkis drawn uniformly in* [0*;*1]*, the conditional expectation* *with respect to the event* [*k* *k*] *satises*

h i 2 *hki k* lim E *S* *k* [*k*] = 1 + *:* *k!1* 6 log 2

*hki* (*ii*)[Limit density] *For any sequencek!* 0*, the random variables S* *k* *admit* *as limit density the density s* *h*0*i* *equal to*

*h*0*i*<u>1 1</u> *s* (*x*) = 1[3*;1*](*x*)*:* log 2 (*x* 1)(*x* 2)

*hki* *More precisely, for any b* 3*, the probability* P[*S* *k* *b*] *satises*

*hki*1 *b* 1 1*k* P[*S* *k* *b*] = log + *O*(*k*) + *O ’;* log 2 *b* 2 *b*

*where the constants hidden in the O{term are uniform to respect to b and k.* *If now the sequences* (*bk*)*kand* (*k*)*ksatisfy the following three conditions* *(bk!1,k!* 0 *with bk k!* 0*), then* h i <u>1</u> *hki* lim *bk*P *S* *k* *b* *k*= *:* *k!1* log 2

*Remark 1.* The estimate (7) together with (10) yields (11). We have then ex- hibited a log*n* behaviour \on average" for the ratio *R* (*n*)*=n* for (an innity of) particular subsequences *n* (which depend on). On the contrary, when the position is not too small, the ratio *R* (*n*)*=n* remains bounded (on average).

## 4 Strategy for the proofs.

We begin with Theorem 1 which deals with a xed position. There are three main steps in the proof of Theorem 1.

*h i*

(*i*)We drop the integer part in the expression of *S*
*k* and deal with the sequence *S* e *k* () that can be written as *f* (*xk*()) (see (5))). This is an instance of a *h i*

smooth sequence (as dened in Section 4.1 below). We express its mean value and its distribution with the *k*-th iterate of the Perron Frobenius operator

H.
(*ii*)With the spectral properties of the operator H (described in Section 4.2), when acting on the Banach space *BV* (*I*) of the functions of bounded vari- ation on the unit interval *I*, we obtain the asymptotics of the expectations e*h i* and the expression of the limit distribution, always for the sequence *S* *k*. *h i* (*iii*)We return to the initial sequence *S* *k* with the following estimates

<u>’</u> *k* *h i*e*h i k h i*e*h i* E[*S* *k*] = E[*S* *k*] 1 + *O*(*’*)*;* P[*S* *k* *b*] P[*S* *k* *b*] = *O;* (12) *b*

which are renements of Eq.(6) and will be proven in an extended version.

Since the probabilistic estimates obtained in Theorem 1 are uniform with respect to and *k*, we may extend them to the case where depends on *k*, and we may study the interesting case where the sequence (*k*)*k*tends to 0 for *k !1*. We then obtain the results of Theorem 2.

*Remark 2.* There are two error terms in the asymptotic estimates (8) of the expectations. The rst one comes from the spectral gap of the Perron-Frobenius operator and the second one arises when one takes into account integer parts in *h i* the denition of *S* *k*.

4.1 Smooth sequences
e*h i* The sequence *S* *k* provides an instance of a smooth sequence, dened as follows:

Denition 1. *A sequence of random variables* (*Tk*) *dened on the unit interval* *I* = [0*;*1] *is a* smooth sequence *if there exists a function f 2 BV* (*I*) *for which*

<u>q</u> <u>k 1()</u> *Tk*() = *f* (*xk*()) *with xk*() = *for all 2I:* *q* *k* ()

Here, we deal with the function *f* dened in (5), whose inverse map *g* is

<u>1 + x</u> *g* : *f* (*I*) *7!* [0*;*1]*; g* (*x*) = *:* 2 *x*(1)

For *2*]0*;*1[, the function *f* is integrable on *I*, and its *L¹*{norm satises

<u>1 1 2</u> *kf kL*1 = 1 + + 2 *j*log *j; kf₁kL*1 = 5*=*2*:* 1 (1) Moreover, always for *2*]0*;*1[, the function *f* is monotonic and thus of bounded variation, with a total variation equal to (1*=*)*j*1 2 *j*, hence *kf kBV*= *O*(1*=*). Remark that *f₀* does not belong to *BV* (*I*).

We now recall some basic facts on the underlying dynamical system, together with the Perron-Frobenius operator, that will be useful in the sequel.

4.2 The dynamical system and the Perron-Frobenius operator *The underlying dynamical system.* We consider the dynamical system (*I;V*) associated with the unit interval *I* and the Gauss map *V*, dened by
1 1 1 *V* (*x*) = = for *x 6*= 0, *V* (0) = 0*:* *x x x*

The map *V* builds the continued fraction expansion of, via the function *m*() := *b*1*=c*, as

= [*m₁;m₂;:::;mk;:::*] with *mk*+1() = *m*(*V* *k*

()) for all *k* 0*:*
The inverse branches of *V* belong to the set

<u>1</u> *H* := *hm*: *x 7!*; *m* 1*;* *m* + *x*

and the inverse branches of *V* *k* belong to the set

*H* *k* = *fhm*1*hm*2*::: hmk*: *m₁;:::;mk*1*g :*

For a *k*-uple *m* = (*m₁;m₂;:::;mk*), let *hm*:= *hm*1*hm*2*::: hmk*. The linear fractional transformation *hm*is expressed with two sequences of continuants (*pk*)*k;* (*qk*)*k*under the form

<u>1 pk 1x + pk</u> *hm*(*x*) = *hm*1*hm*2*::: hmk*(*x*) = = *:* <u>1</u> *qk* 1*x* + *qk* *m₁* +

.. <u>1</u>. + *mk*+ *x*
Remark that the continuants *qk;pk*which are just dened only depend on the *k*-uple *m* = (*m₁;m₂;:::;mk*). However, there is no conict with our previous denition of the sequence *qk*() given in Section 2, since, for any which belongs to the interval *hm*(*I*), the equality *qk*() = *qk*(*m*) holds. The mirror property (described for instance in [1]) relates the coecients of *h* = *hm*1*hm*2*::: hmk*and those of its mirror b*h* := *hmkhmk* 1*::: hm*1:

<u>pk 1y + pk</u> b <u>pk 1y + qk 1</u> *h*(*y*) = =*) h*(*y*) = *:* *q* *k* 1*y* + *qkpky* + *qk*

*Perron-Frobenius operator.* When the unit interval is endowed with a density *f*, after one iteration of *V*, it is endowed with the density X H[*f*](*x*) := *jh⁰*(*x*)*j f h*(*x*)*;* *h2H*

and after *k* iterations of *V*, with the density X H *k* [*f*](*x*) = *jh⁰*(*x*)*j f h*(*x*)*:* *h2Hk*

The operator H is called the Perron Frobenius operator. Now, at *x* = 0, the two maps *h* and b*h* satisfy *jh⁰*(0)*j* = *j*b*h⁰*(0)*j* = 1*=qk* 2, and the equality *qk* 1*=qk*= b*h*(0) holds. With this remark, the *k*-th iterate H *k* generates the continuants *qk*,

X 1 *p* *k* X 1 *q* *k* 1 H *k* [*f*](0) = 2 *f* = 2 *f :* (13) *k* *q* *k* *q* *kkqkqk* *h2H h2H*

We now summarize some classical spectral properties of the operator H (see e.g. [6] or [2]). When acting on the Banach space *BV* (*I*) of functions of bounded variation, the operator H admits a unique dominant eigenvalue = 1, with an eigenfunction proportional to (*x*) = 1*=*(1 + *x*), and it has a subdominant spectral radius equal to *’* 2. Moreover, the adjoint H has an eigenmeasure pro- portional to the Lebesgue measure. Then, for any *g 2 BV* (*I*), the iterate H *k* [*g*] decomposes as Z *k*<u>1 1</u>2*k* H [*g*](*x*) = *g*(*x*)*dx* + *O*(*’*)*kgkBV:* (14) log 2 1 + *xI*

4.3 Smooth random variables and Perron-Frobenius operator We now perform Step (*i*) in the proof of Theorem 1. The following lemma (in- spired by [5]) expresses the expectation and distribution of smooth sequences in terms of the Perron-Frobenius operator H. Lemma 1. *Assume that* (*Tk*) *is a smooth sequence associated with the function*
*f. Then, the expected value* E[*Tk*] *and the distribution of the random variable* (*Tk*) *are both expressed with the k-th iterate of the Perron-Frobenius operator* H*:*
*k*<u>1</u>*k*<u>1</u> E[*Tk*] = H *f* (*x*) (0)*;* P[*Tk2 J*] = H 1*Jf* (*x*) (0)*;* 1 + *x* 1 + *x*

*where J is a subinterval of I.*

*Proof.* For each index *k*, consider the family of linear fractional transformations *h 2H* *k*. The intervals *h*(*I*) form a partition of the interval *I*, and the length of the interval *h*(*I*) is expressed as a function of the continuants *qk*, as 0 1

1 1 B 1 C *jh*(*I*)*j* = = 2@ <u>qk 1</u>A *:* *q* *k* (*qk*+ *qk* 1) *q* *k* 1 + *q* *k*

Moreover *Tk*() is constant on the interval *h*(*I*), and equal to *f* (*qk* 1*=qk*). Finally Z X 1 *q* *k* 11 E[*Tk*] := *Tk*()d = 2 *‘* with *‘*(*x*) = *f* (*x*)*:* *I* *h2Hk* *q* *k* *q* *k*1 + *x*

With Relation (13), the last expression is exactly H *k* [*‘*](0). We now consider, for any *J* R, the probability P[*Tk2 J*] = E[1*JTk*]. Using the same transforms as above (now applied to the function 1*Jf* (*x*)) yields

*k*<u>1</u> P[*Tk2 J*] = H 1*Jf* (*x*) (0)*:* 1 + *x*

4.4 Asymptotic study of smooth variables We now perform Step (*ii*) in the proof of Theorem 1. Since the probabilistic characteristics of the random variable *Tk*are expressed with the *k*-th iterate of the Perron Frobenius operator H, their asymptotics will be related to the dominant spectral properties of this operator when it acts on the Banach space *BV* (*I*) of the functions of bounded variation on the unit interval, and we use the decomposition (14). Lemma 2. *The following asymptotics hold, for any smooth sequence* (*Tk*) *rela-* *tive to a function f 2 BV* (*I*)*:*
Z <u>1 1</u>2*k* E[*Tk*] = *f* (*x*) *dx* + *O*(*’ kfkBV*)*;* log 2*I*1 + *x* Z <u>1 1</u>2*k* P[*Tk2 J*] = 1*Jf* (*x*) *dx* + *O*(*’*)*;* log 2*I*1 + *x*

*where J is a subinterval of I. If moreover the function f is of class C¹ and* *monotonic, with an inverse function g, the random variable Tkadmits a limit* *density; for any interval* [*a;b*] *f* (*I*)*, one has* Z*b* *0* 1 *jg* (*u*)*j*2*k*1 1 + *g*(*a*)2*k* P[*Tk2* [*a;b*]] = *du* + *O*(*’*) = log + *O*(*’*)*:* log 2*a*1 + *g*(*u*) log 2 1 + *g*(*b*)

*Proof.* This is just an easy application of the decomposition (14). For the distri- bution, the norm *k*1*Jf kBV*admits an upper bound which neither depend on the function *f* nor on the interval *J*.

The previous lemma entails the following asymptotics for the probabilistic char- e*h i h i* acteristics of the sequence *S* *k*. Recall that the density *s* is dened in (9).

Lemma 3. *For 2*]0*;*1]*, the two following asymptotic estimates, namely*

<u>1 jlog j ’</u> 2*k* h i Z e*h i*e*h i h i* 2*k* E[*S* *k*] = 1 + + *O;* P *S* *k* *2 J* = *s* (*x*)*dx*+ *O*(*’*)*:* log 2 1*J*

*The second estimate also holds for* = 0*.*

*Proof.* This is just the application of the previous lemma for *f* := *f*. The function *f* belongs to *BV* (*I*) for *>* 0, with norm *kf kBV*= *O*(1*=*).

This ends Step (*ii*) of the proof of Theorem 1. The estimates (12) needed in Step (*iii*) will be proven in the extended version, together with some hints for Theorem 2.

## 5 Conclusion

With a Sturmian word of slope, and a sequence (*k*), we have associated a sequence of indices *nk*(lengths of factors) dened by their barycentric position *k*inside [[*qk* 1()*;qk*() 1]]. We then have elucidated the role played by the position in the behaviour of the recurrence of a random Sturmian word. We plan to extend our probabilistic study in three directions, and consider three probabilistic models. The rst two models were already dealt with in [4] for the study of Kronecker sequences, and the last one has been considered in [11]. *Reals with bounded partial quotients.* This type of slope gives rise to Sturmian words whose recurrence function is proven to be linear (see Lemma 4). For a bound *M*, we restrict to the set *R* [*M*] of numbers whose partial quotients are at most *M*, endowed with the Hausdor measure, and we wish to observe the transition when *M !1*. *Rational numbers.* This type of slope gives rise to periodic words, and occurs for Christoel words. For a bound *N*, we restrict to the set *Q*[*N*]of rationals with denominator at most *N*, endowed with the uniform distribution, and we wish to observe the transition when *N !1*. This will explain how a periodic word \becomes" Sturmian. *Quadratic irrationals.* This type of slope occurs for substitutive Sturmian words. There is a natural notion of size associated with such numbers, closely related to the period of their continued fraction expansion, and we wish to ob- serve the transition when the size tends to *1*.

## References

1.B. Adamczewski and J.-P. Allouche, *Reversals and palindromes in continued frac-* *tions*, heoret. Comput. Sci. 380 (2007), 220{237.
2.J. Bourdon, B. Daireaux and B. Vallee, *Dynamical analysis of-Euclidean Algo-* *rithms*, Journal of Algorithms 44 (2002), 246{285.
3.J. Cassaigne, *Limit values of the recurrent quotient of Sturmian sequences*, The- oret. Comput. Sci. 218 (1999), 3{12.
4.E. Cesaratto and B. Vallee, *Pseudo-randomness of a random Kronecker sequence.* *An instance of dynamical analysis*, to appear as a chapter in the book *Combina-* *torics, Words and Symbolic Dynamics*, (ed : Valerie Berthe and Michel Rigo).
5.P. Flajolet and B. Vallee, *Continued fraction algorithms, functional operators,* *and structure constants*, Theoret. Comput. Sci. 94 (1998), 1{34.
6.M. Iosifescu and C. Kraaikamp, *Metrical Theory of Continued Fractions*, Collec- tion Mathematics and Its Applications, Vol 547, Kluwer Academic Press, 2002.
7.P. Levy, *Sur le developpement en fraction continue d’un nombre choisi au hasard*, Compositio Mathematica 3 (1936), 286{303.
8.Lothaire, M., *Algebraic Combinatorics on Words*, vol. 90, Encyclopedia of Math- ematics and Its Applications. Cambridge University Press, 2002.
9.M. Morse and G. Hedlund, *Symbolics dynamics II. Sturmian trajectories*, Amer- ican Journal of Mathematics 62 (1940), 1{42.
10.B. Vallee, *Dynamique des fractions continues a contraintes periodiques*, Journal of Number Theory 72 (1998), no. 2, 183{235.

11.B. Vallee, *Dynamique des fractions continues a contraintes periodiques*, Journal of Number Theory 72 (1998), no. 2, 183{235.
