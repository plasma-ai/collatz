Hankel determinants, Pade approximations, and irrationality exponents for *p*-adic numbers

## Yann BUGEAUD and Jia-Yan YAO

Abstract. The irrationality exponent of an irrational *p*-adic number, which measures the approximation rate of by rational numbers, is in general very dicult to compute explicitly. In this work, we shall show that the irrationality exponents of large classes of automatic *p*-adic numbers and Mahler *p*-adic numbers (which are transcendental) are exactly equal to 2. Our classes contain the Thue{Morse{Mahler *p*-adic numbers, the regular paperfolding *p*-adic numbers, the Stern *p*-adic numbers, among others.

1. Introduction and results
By Roth’s Theorem the irrationality exponent of any irrational alge- braic real number is equal to 2. However, it is in general a very dicult problem to determine the irrationality exponent of a given transcendental real number, unless its continued fraction expansion is known. Recently, a method based on Pade approximants was developed in [Bu11] and gen- eralized in several subsequent works; see [BHWY15] and the references given therein. In the present work we shall show that this method can be also used to estimate the irrationality exponent of special classes of transcendental *p*-adic numbers. Fix *p* a prime number. We denote by Q*p*the eld of *p*-adic numbers, and by *jjp*the *p*-adic absolute value normalized such that *jpjp*= 1*=p* (for basic properties about *p*-adic numbers, see for example [Sc06]). The irrationality exponent of a *p*-adic irrational number, denoted by ( ), is the supremum of the real numbers such that the inequality

<u>r 1</u> *<* *s* *p* (*H*(*r;s*))

has innitely many solutions in integers *r;s* with *s >* 0, where we have set *H*(*r;s*) = max*fjrj; jsjg*. It follows from a *p*-adic version of Dirichlet’s theorem that the irrationality exponent of any irrational element of Q*p* is at least equal to 2. By the *p*-adic analogue of Roth’s theorem (see for example [Ma61]), the irrationality exponent of any irrational algebraic *p*-adic number is equal to 2.

*Key words and phrases.* Hankel determinant, automatic sequence, Thue-Morse se- quence, periodicity, regular paperfolding sequence, Stern sequence, irrationality expo- nent *Mathematics Subject Classications.* 05A10, 05A15, 11B50, 11B85, 11J72, 11J82.

In the real case one can easily construct, by means of the theory of continued fractions, explicit examples of real numbers with any given ir- rationality exponent greater than or equal to 2. However, it seems that such constructions cannot be transposed to the *p*-adic setting. So, we have to use metric Diophantine approximation to prove that there exist *p*-adic numbers with any prescribed irrationality exponent greater than or equal to 2; see Section 9.3 of [Bu04]. When one looks for explicit examples, it is tempting to consider, for any real number *c* 2, the *p*-adic number X*k* = *p* *bc c* *;* *c* *k* 1

where *bc* denotes the integer part function. By truncating the expansion of*c*, one can easily get that (*c*) *c*. And triangle inequalities show *p* that this inequality is indeed an equality if *c* (3+ 5)*=*2. In the real case, a similar example has been considered in [Bu08] (see also Section 7.6 in [Bu12]), where continued fractions are used to prove that the irrationality P *bc* *k* *c* exponent of *k* 1 2 (which can be viewed as the real analogue of*c*) is equal to *c* for any *c* 2. As far as we are aware, the exact value of *p*

(*c*)
is not yet known when *c* satises 2 *c <* (3 + 5)*=*2. Actually, there are very few concrete examples of transcendental *p*-adic numbers whose irrationality exponent is known. One can mention Matala- Aho’s paper [Mata93]: the numbers

Y *1* <u>(1 p⁵</u> *k*+2

<u>)(1 p⁵</u> *k*+3
<u>)</u> *RR*(*p*) = 5*k*+1 5*k*+4 (1 *p*)(1 *p*) *k*=0

he considers have irrationality exponent equal to 2, however, they are not proved to be transcendental. For more examples on *p*-adic numbers with irrationality exponent equal to 2, the reader can consult the work [MM09] of Matala-Aho and Merila. The goal of the present paper is to present explicit examples of tran- scendental *p*-adic numbers whose irrationality exponent is equal to 2, with a special attention to automatic *p*-adic numbers. A *p*-adic number is automatic if there exist two integers *k;b* 2 such that the *b*-adic expansion of is *k*-automatic, where *b* = *p* *w* and *w* P *n* is a positive integer. This means that, if we write = *a*(*n*)*b* with *n* 0 *a*(*n*) *2* Z (*n* 0) and 0 *a*(*n*) *< b* (*n* 0), then the set of subsequences n o *a*(*k* *r* *n* + *s*) *n* 0 *j r* 0*;* 0 *s < k* *r*

is nite (For more on automatic sequences, see for example Allouche [Al87] and also the book of Allouche and Shallit [AS03]). By following the proof

of Theorem 6 in [AB07], one can show that an automatic *p*-adic number is either rational or transcendental. We have thus a large family of \sim- ple" transcendental *p*-adic numbers, and one can then try to determine their irrationality exponents. In the present paper we do not restrict our attention to automatic numbers and take a more general point of view. Mahler’s method [Ma29, Ma30a, Ma30b] is a method in transcendence theory whereby one uses a function *F* (*z*) *2* Z[[*z*]] that satises a functional equation of the form X *n* *i* *Pi*(*z*)*F* (*z* *d*

) = 0*;*
*i*=0

for some integers *n* 1 and *d* 2, and polynomials *P₀*(*z*)*;:::;Pn*(*z*) in Z[*x*] with *P₀*(*z*)*Pn*(*z*) *6*= 0, to give results about the nature of the *p*- adic numbers *F* (*b*), where, as above, *b* is an integer power of *p*. We refer to such numbers *F* (*b*) as *Mahler p-adic numbers*. It is well known that automatic *p*-adic numbers are special cases of Mahler *p*-adic numbers (see for example [Be94, Theorem 1]). From now on, we concentrate our attention on a special type of Mahler equation. Let *d* 2 be an integer, (*cm*)*m* 0an integer sequence, and set X *f* (*z*) = *cmz* *m* *:* *m* 0

Suppose that there exist *A*(*z*), *B*(*z*), *C*(*z*), *D*(*z*) *2* Z[*z*] such that

<u>A(z) C(z)</u> *d* (1*:* 1) *f* (*z*) = + *f* (*z*)*:* *B*(*z*) *D*(*z*)

Under various assumptions on these polynomials, we shall show that, for every integer *w* 1, the irrationality exponent of the *p*-adic number *f* (*p* *w* ) is equal to 2. A precise statement is given in Theorem 3.1. We display several consequences of this result in Section 4. Among them is Theorem

1.1 below, which is the *p*-adic analogue of the main result of [Bu11]. Recall here that the Thue{Morse sequence (*tn*)*n* 0on *f*0*;* 1*g* is dened recursively by *t₀* = 0, *t₂n*= *tn*, and *t₂n*+1= 1 *tn*for all integers *n* 0. It is 2-automatic but not ultimately periodic (see for example [AS03]), thus
P *wn* all the *p*-adic numbers *tnp* are transcendental. *n* 0

Theorem 1.1. *Let* (*tn*)*n* 0*denote the Thue{Morse sequence over f*0*;* 1*g.* *Let p be a prime number and w a positive integer. Then, the irrationality* P *wn* *exponent of the p-adic number tnp is equal to* 2*.* *n* 0

The proofs of our theorems essentially follow the same lines as the proofs of the corresponding statements in the real case (see [BHWY15]).

However, there is an extra diculty to overcome, since we do not know the exact degrees of the polynomials giving the Pade approximants to the power series *f* which satises (1.1).

2. Auxiliary results
The following result is the *p*-adic analogue of Lemma 4.1 in [AR09].

Lemma 2.1. *Let be an element of* Q*p. Let,, and be real numbers* *such that* 0 *< and* 1*. Suppose that there exist a sequence* (*rn=sn*)*n* 1*of rational numbers and positive numerical constants c₀;c₁;c₂* *such that, for all integers n* 1*, we have*

*H*(*rn;sn*) *< H*(*rn*+1*;sn*+1) *c₀*(*H*(*rn;sn*))*;* *c₁ rnc₂* 1+ 1+ *:* (*H*(*rn;sn*)) *sn p* (*H*(*rn;sn*))

*Then we have* ( ) (1 +)*=.*

*Proof*. Let *r=s* be a rational number with *H*(*r;s*) large enough. Then there exists a unique integer *n* = *n*(*r;s*) 2 such that

*H*(*rn* 1*;sn* 1) *<* (4*c₂H*(*r;s*)) 1*=* *H*(*rn;sn*)*:*

If <u>r</u> *s* *6*= *s* <u>r</u> <u>n</u>, then we obtain *n*

*r r rnrnjrsnsrnjpc₂* *s p s sn p sn p jssnjp*(*H*(*rn;sn*)) 1+

<u>1 c₂</u> *jrsnsrnj* (*H*(*rn;sn*)) 1+

1 <u>1</u> 2*H*(*r;s*)*H*(*rn;sn*) 4*H*(*r;s*)*H*(*rn;sn*) 1 =*;* 4*H*(*r;s*)*H*(*rn;sn*)

for we have *H*(*rn;sn*) (4*c₂H*(*r;s*)) 1*=*. But

(2*:* 1) *H*(*rn;sn*) *c₀*(*H*(*rn* 1*;sn* 1)) *< c₀*(4*c₂*) *=* (*H*(*r;s*)) *=* *;*

thus, by using that 0 *<* and 1, we obtain

*r* 1 1 1+*=* (1+)*=* *;* *s p c₃*(*H*(*r;s*)) *c₃*(*H*(*r;s*))

where we have put *c₃* = 4*c₀*(4*c₂*) *=*.

If <u>r</u> *s* = *s* <u>r</u> <u>n</u>, then we deduce from (2.1) that *n* *r rnc₁* 1 = 1+ (1+)*=* *;* *s p sn p* (*H*(*rn;sn*)) *c₄*(*H*(*r;s*)) 1 1+ (1+)*=* where we have set *c₄* = *c₁ c₀* (4*c₂*). By the denition of ( ), we obtain nally ( ) (1 +)*=*.

Below we summarize several basic facts on Pade approximation. For more details, we refer the reader to [Br80, BG96].

Let F be a eld and *z* be an indeterminate over F. For any sequence P *m* c = (*cm*)*m* 0of elements in F, we put *f* = *f* (*z*) = *cmz*, and call it *m* 0 the generating function of c. For all integers *n* 1 and *k* 0, the Hankel determinant of the power series *f* (or of the sequence c) is dened by

*ckck*+1*::: ck*+*n* 1 *ck*+1*ck*+2*::: ck*+*n* *Hn*

(*k*)
(*f*) :=.... *2* F*:*
........

*ck*+*n* 1*ck*+*n::: ck*+2*n* 2

(*k*)
By convention, we put *H₀* (*f*) = 1, for all integers *k* 0. For all integers

(0)
*n* 0, write *Hn*(*f*) := *Hn*(*f*). The sequence *H*(*f*) := (*Hn*(*f*))*n* 0is called the *sequence of the Hankel determinants* of *f*. Let *r;s* 0 be integers. By denition, the Pade approximant [*r=s*]*f*(*z*) to *f* is the rational fraction *P* (*z*)*=Q*(*z*) in F[[*z*]] such that

<u>P (z)</u> *r*+*s*+1 deg(*P*) *r;* deg(*Q*) *s;* and *f* (*z*) = *O*(*z*)*:* *Q*(*z*)

The pair (*P;Q*) has no reason to be unique, but the fraction *P* (*z*)*=Q*(*z*) is unique (see [Br80, p. 35]). Moreover, if we assume that *P* and *Q* are coprime, then we have *Q*(0) *6*= 0. If there exists an integer *k* 1 such that *Hk*(*f*) is nonzero, then we know that the Pade approximant [*k* 1*=k*]*f*(*z*) exists and we have

<u>Hk+1(f)</u> 2*k* 2*k*+1 *f* (*z*) [*k* 1*=k*]*f*(*z*) = *z* + *O*(*z*)*:* *Hk*(*f*)

This formula is of little help if *Hk*+1(*f*) = 0. But even in this case, we still have the following fundamental result (for the proof, see [BHWY15]).

Theorem 2.2. *With the same notation as above, suppose that there exist* *two integers ‘;k such that ‘ > k* 1 *and H‘*(*f*)*Hk*(*f*) *6*= 0*. Then the Pade* *approximant* [*k* 1*=k*]*f*(*z*) *exists, and there exist a nonzero element hkin* F *and an integer k⁰ such that k k⁰ < ‘ and* *k*+*k⁰ k*+*k⁰*+1 *f* (*z*) [*k* 1*=k*]*f*(*z*) = *hkz* + *O*(*z*)*:*

3. Irrationality exponent with Hankel determinants
In this section, we shall use Hankel determinants to bound from above the irrationality exponent of *p*-adic transcendental numbers, which are values at integer powers of *p* of power series satisfying a functional equation of a special type.

Theorem 3.1. *Let p be a prime number, w a positive integer, and b* = *p* *w* *.* + P*1* *Let* (*cm*)*m* 0*be an integer sequence and f*(*z*) = *cmz* *m* *. Suppose that* *m*=0 *there exist an integer d* 2 *and A*(*z*)*;B*(*z*)*;C*(*z*)*;D*(*z*) *2* Z[*z*] *such that*

<u>A(z) C(z)</u> *d* (3*:* 1) *f* (*z*) = + *f* (*z*) *B*(*z*) *D*(*z*)

*d* *m* *d* *m* *d* *m* *and B*(*b*)*C*(*b*)*D*(*b*) *6*= 0*, for all integers m* 0*. If there exists an* *increasing sequence of positive integers* (*ni*)*i* 0*such that Hni*(*f*) *6*= 0 *for* *all integers i* 0*, then, setting*

<u>ni+1</u> := lim sup*;* *i!1ni*

*the p-adic number f*(*b*) *is transcendental, and we have*

*f* (*b*) (1 +) 3 min*f* 4 *;dg:*

*In particular, the irrationality exponent of f*(*b*) *is equal to* 2 *if* = 1*.*

Theorem 3.1 is the *p*-adic analogue of Theorem 4.1 in [BHWY15] and their proofs essentially follow the same lines. Observe, however, that the dependence on in the upper bound for the irrationality exponent of *f* (*b*) is much worse in Theorem 3.1 than in its real counterpart. This is due to the fact that we have to control the degrees of the polynomials giving the Pade approximants to *f* (*z*). Such a control was not needed in the real case. Anyway, in both the real and the *p*-adic settings, we have established that the irrationality exponent of *f* (*b*) is equal to 2 when = 1.

*Proof*. Since there exists an increasing sequence of positive integers (*ni*)*i* 0 such that *Hni*(*f*) *6*= 0 for all integers *i* 0, we know by Kronecker’s theorem (see [Sa63, p. 5]) that *f* (*z*) is not a rational function, thus it is transcendental over Q(*z*) by Fatou’s theorem (see [Fa06]). But *f* (*z*) has integer coecients, so it is also transcendental over C*p*(*z*) (see [SW88]), where C*p*is the topological completion of a xed algebraic closure of Q*p*. *d* *m* *d* *m* *d* *m* Then from the equation (3.1) and the fact that *B*(*b*)*C*(*b*)*D*(*b*) *6*= 0 for all integers *m* 0, we deduce immediately that *f* (*b*) is transcendental (see for example [WX06, p. 464]).

In the following we shall only consider the case that *<* +*1*. By iteration of the formula (3.1), we have, for all integers *m* 1,

<u>Am(z) Cm(z)</u> *d* *m* (3*:* 2) *f* (*z*) = + *f* (*z*)*;* *Bm*(*z*) *Dm*(*z*)

*m* Q¹*jm*Q¹*j*

|(z) =|), D (z) =||
|---|---|---|
|||j=0|
|m|m||
|1||j|
|j=0|j=0||

where we have set *CmC*(*z* *d* *mD*(*z* *d* ), and *j*=0

Y¹ X¹ *d* *j* *d* *j* <u>Bm(z)</u> *Bm*(*z*) = *Dm*(*z*) *B*(*z*)*; Am*(*z*) = *C* (*z*)*A*(*z*)*j;* *Dj*(*z*)*B*(*z* *d* )

with *C₀*(*z*) = *D₀*(*z*) = 1. Since *Bm;B*; *Cm;C*; and *Dm;D* share the same properties, we can always assume *d >* (otherwise everything which follows holds with *d* being replaced by *d* *k*, where *k* 1 is the smallest integer such that *d* *k* *>* ). Put = deg(*A*(*z*)), = deg(*B*(*z*)), = deg(*C*(*z*)), = deg(*D*(*z*)). Then, as proved in [BHWY15], we have:

deg(*Am*(*z*)) ( + + +)*d* *m* *;*

deg(*Bm*(*z*)) ( +)*d* *m* *;*

deg(*Cm*(*z*)) *d* *m* *;*

deg(*Dm*(*z*)) *d* *m* *:*

Let *i* 0 be an integer. By virtue of Theorem 2.2, we can nd an in- teger *n* *0i* (*nin* *0i* *< ni*+1), *hi2* Q *nf*0*g*, and *Pi*(*z*)*;Qi*(*z*) *2* Z[*z*] with deg(*Pi*(*z*)) *ni*1, deg(*Qi*(*z*)) *ni*, and *Qi*(0) *6*= 0 (see [BHWY15]) such that we have the following equality

<u>Pi(z)</u> *ni*+*n* *0* (3*:* 3) *f* (*z*) = *hiziSi*(*z*)*;* *Qi*(*z*)

+ P*1* (*i*) *j* (*i*) where *Si*(*z*) = 1 + *s* *j* *z*, with *s* *j* *2* Q for all integers *j* 1. Thus for *j*=1 all integers *m* 1, we have

*d* *m*

|i|(n +n|)d|
|---|---|---|
|d i|i|i|

*d* *m* <u>P (z)</u> *i* *0 m* *d* *m* *f* (*z*)*m*= *h ziS* (*z*)*:* *Q* (*z*)

Combined with the formula (3.2), this gives

*d* *m* *Am*(*z*) *Cm*(*z*) *Pi*(*z*) (*ni*+*n* *0* )*d* *m Cm*(*z*) *d* *m* *f* (*z*) *d* *m*= *hiz* *iS* *i*

(*z*)*:*
*Bm*(*z*) *Dm*(*z*) *Qi*(*z*) *Dm*(*z*)

## To simplify the notation, we dene

*d* *m* *d* *m* *Pi;m*(*z*) = *Am*(*z*)*Dm*(*z*)*Qi*(*z*) + *Bm*(*z*)*Cm*(*z*)*Pi*(*z*)*;* *d* *m* *Qi;m*(*z*) = *Bm*(*z*)*Dm*(*z*)*Qi*(*z*)*:*

Since *C*(*z*)*D*(*z*) *6*= 0, then we can write

*C*(*z*) = *c z* (1 + *zC* ~(

*z*))*; D*(*z*) = *d z* (1 + *zD*
~ (

*z*))
with*;* 0 integers, *c ;d 2* Z *nf*0*g*, and *C* ~(

*z*)*; D* ~ (
*z*) *2* Q[*z*]. Note that
*C* ~(

*z*)*; D* ~ (
*z*) are bounded on the closed unit disk Z*p*, thus there exists an
*d* *j* ~(*d* *j* integer *j₀ >* 0 such that for all integers *j j₀*, we have *jb C b*)*jp<* 1 *d* *j* ~ (*d* *j* *d* *j* ~(*d* *j* *d* *j* ~ (*d* *j* and *jb D b*)*jp<* 1, hence *j*1 +*b C b*)*jp*= 1 and *j*1 +*b D b*)*jp*= 1, from which we obtain, for all integers *m > j₀*,

Y *j* 0 *j j* <u>C (b)</u> *d*~(*d* <u>m</u> := 1 + *b C b*) *p* = <u>(dm 1)</u> *;* *c* *m* *bd* 1 *p* *j*=0

Y *j* 0 *j j* <u>D (b)</u> *d*~ (*d* <u>m</u> := 1 + *b D b*) *p* = <u>(dm 1)</u> *:* *d* *m* *bd* 1 *p* *j*=0

Note that *Qi*(0) *6*= 0, so *Qi*(*z*) is dierent from zero in a neighborhood of zero in Q*p*, on which *Si*(*z*) converges by virtue of (3.3). Hence we can nd an integer *N₀;i> j₀* (which depends only on *i*) such that for all integers *d* *j* *d* *j* *j N₀;i*we have *Qi*(*b*) *6*= 0 and *jSi*(*b*) *Si*(0)*jp<* 1, for *z 7! Si*(*z*) *d* *j* is continuous at the point *z* = 0. Thus *jSi*(*b*)*jp*= *jSi*(0)*jp*= 1. Note *d* *j* *d* *j* *d* *j* also that, by assumption, we have *B*(*b*)*C*(*b*)*D*(*b*) *6*= 0 for all integers *j* 0. Hence *6*= 0, and for all integers *m > N₀;i*, we have

<u>Pi;m(b)</u>

|C|(b)||
|---|---|---|
|+n)d|m m|i d p|
|m|(n +n)d|+|

(*ni* *0 m m* *f* (*b*) = *hibiS* (*b*) *Qi;m*(*b*) *p D* (*b*) (3*:* 4)*m* <u>c</u>*i* *0i m* ( *d* )(*d* 1

1)
= *jhijpjbjp:* *d p*

Unlike in the real case, we need control the degrees of *Pi*(*z*) and *Qi*(*z*). Note that, for all integers *i* 2, we have

<u>Pi 1(z)</u> *ni* 1+*n* *0* *f* (*z*) = *hi* 1*zi* 11 + *O*(*z*)*;* *Qi* 1(*z*) <u>Pi(z)</u> *ni*+*n* *0* *ni* 1+*n* *0* *f* (*z*) = *hizi*1 + *O*(*z*) = *zi* 1*O*(*z*)*;* *Qi*(*z*)

*Pi* 1(*z*) *Pi*(*z*) *Pi* 1(*z*) from which we deduce immediately that *Q* (*z*) = *Q* (*z*). However, *Q* (*z*) *i* 1 *i i* 1 is the Pade approximant [*ni* 1 *i* 1 *f*Then, by the unicity

|1=n|] (z) to f.|||
|---|---|---|---|
|i 1|i 1 f|||
|||P (z)||
|||Q (z)||
|i 1 f||||
|i 1|i|i 1||

<u>i</u> of Pade approximant (see [Br80, p. 35]), we deduce that is not the *i* Pade approximant [*ni* 11*=n*] (*z*) to *f*, thus we have

(3*:* 5) deg(*Pi*(*z*)) *n* or deg(*Q* (*z*)) *> n :*

This simple observation is crucial in the remaining part of the proof. *d* *j* Recall that *Qi*(*b*) *6*= 0 for all integers *j N₀;i*. Recall also that, by *d* *m* *d* *m* *d* *m* assumption, we have *B*(*b*)*C*(*b*)*D*(*b*) *6*= 0 for all integers *m* 0. Thus we can nd two constants1*;i;*2*;i>* 0 (which depend only on *i*) such that for all integers *m* 0, we have 8*m m* *jA*(*b* *d* )*j b* *d* deg(*A*) >*;* >2*;i* > > *m m* > >*jP* (*b* *d* )*j b* *d* deg(*Pi*) *;* > > *i* 2*;i* > < *d* *m* deg(*B*) *d* *m* *d* *m* deg(*B*) 1*;ib jB*(*b*)*j*2*;ib;* (3*:* 6) *d* *m* deg(*C*) *d* *m* *d* *m* deg(*C*) > > 1*;ib jC*(*b*)*j*2*;ib;* > > > >*d* *m* deg(*D*) *d* *m* *d* *m* deg(*D*) > >1*;i* *b jD*(*b*)*j*2*;ib;* > : *m m m* *b* *d* deg(*Qi*) *jQ* (*b* *d* )*j b* *d* deg(*Qi*) *;* 1*;i i* 2*;i*

where the last one only holds for *m N₀;i*. For all integers *i;m* 1, put

*qi;m*= *jQi;m*(*b*)*j; pi;m*= *Pi;m*(*b*)sgn(*Qi;m*(*b*))*;*

*Ti;m*= max(deg(*Qi;m*)*;*deg(*Pi;m*)) and *ti;m*= max(*jpi;mj; jqi;mj;* 1)*:*

We note that *qi;m*and *pi;m*are integers. Fix *" 2* (0*;* 10 <u>1</u> ) small enough such that <u>d</u> *>* 1 <u>1+</u> 2 <u>"</u> *"*. Since lim *ni*= +*1*, there exists an integer *N₁* 1 such *i!*+*1* that for all integers *i N₁*, we have

<u>"ni</u> (3*:* 7) + + + + + *< :* 4

From the denition of *Pi;m;Qi;m*and the formula (3.7), we obtain that for all integers *i > N₁* and *m* 1, we have

<u>"</u> *m* *Ti;m*(1 +)*nid :* 2

It then follows from the denition of *ti;m*and the formula (3.6), that there exists an integer *N₁;iN₀;i*such that for all integers *m N₁;i*, we have

(1+*"*)*nid* *m* *t* *i;mb :*

To get a lower bound for *ti;m*with *i > N₁*, we distinguish two cases:

Case I: deg(*Qi*(*z*)) (1 2 <u>"</u>

)*ni* 1. Then, for all integers *m* 1, we
have *d* *m* <u>"</u> *m* *Ti;m*deg(*Qi;m*) deg(*Qi*(*z*)) (1)*ni* 1*d :* 2

It then follows from the denition of *ti;m*and the formula (3.6) that there exists an integer *N₂;iN₁;i*such that, for all integers *m > N₂;i*, we have

(1 *"*)*ni* 1*d* *m* *t* *i;mqi;mb :*

Case II: deg(*Qi*(*z*)) (1 2 <u>"</u>

)*ni* 1. Then it follows from the formula
(3.5) that deg(*Pi*(*z*)) *ni* 1, and for all integers *m* 1, we have

*d* *m* *m* *Ti;m*deg(*Pi;m*) = deg(*Bm*(*z*)*Cm*(*z*)*Pi*(*z*)) *ni* 1*d :*

At the same time, from the denition of *ti;m*and the formula (3.6), we can nd an integer *N₃;iN₁;i*such that for all integers *m > N₃;i*, we have

(1 *"*)*ni* 1*d* *m* *t* *i;mjpi;mj b :*

Hence for all integers *i > N₁* and *m >* max(*N₂;i;N₃;i*), we always have

(1 *"*)*ni* 1*d* *m* (1+*"*)*nid* *m* (3.8) *b ti;mb :*

Similarly by (3.4) and (3.7), there exists an integer *N₄;i>* max(*N₂;i;N₃;i*) such that for all integers *i > N₁* and *m N₄;i*, we have

1 *pi;m*1 (3*:* 9) (*n* +*n0*)(1+*"*)*dm* *f* (*b*) (*n* +*n0*)(1 *"*)*dm* *;* *b* *i i q* *i;m p b* *i i*

and by the formula (3.8), we obtain also

<u>(ni+n</u>*0* <u>i</u>

<u>)(1+") (ni+n</u>*0*
<u>i</u>

<u>)(1 ")</u>
*ni* 1 (1 *"*)<u>pi;m</u> *ni*(1+*"*) (3*:* 10) *t* *i;m* *f* (*b*) *t* *i;m* *:* *qi;m p*

By the denition of, there exists an integer *i₀ > N₁* such that for all <u>ni+1</u> integers *i i₀*, we have *n* *<* + *"* (1 + *"*), and *i* 8*0* > > <u>(ni+ n</u> <u>i</u>

<u>)(1 + ")</u>
(1 +) (1 + 3*"*)*;* < *ni* 1(1 *"*) (3*:* 11) *0* > > <u>(ni+ ni)(1 ")</u> : 2(1 3*"*)*:* *ni*(1 + *"*)

In particular, for all integers *i > i₀* and for all integers *m N₄;i*, we have

*nid* *m* (1 2*"*)*= nid* *m* (1+*"*) (3.12) *b ti;mb;* <u>d(1 2") d(1+")</u> (1+*"*) 1 2*"* (3.13) *ti;m< t* *i;m* *t* *i;m*+1*ti;m;* (1+) (1+3*"*)<u>pi;m</u> 2(1 3*"*) (3.14) *t* *i;m* *f* (*b*) *t* *i;m* *:* *qi;m p*

Applying Lemma 2.1 with (3.13) and (3.14), we obtain

<u>(1 +) (1 + 3") d(1 + ")</u> (*f* (*b*)) *:* 2(1 3*"*) 1 1 2*"*

Since *"* is positive and can be chosen arbitrarily small, we get

(3*:* 15) (*f* (*b*)) *d*(1 +) 2 *:*

*p* 3 In the following, we assume *p* *< d* and choose *" >* 0 small enough 3*‘* 1 such that *< d "*. Fix *‘ >* 1 an integer such that *d > ni*0+1. Let *i₁ > i₀* be the smallest integer such that *ni*1*2* [*d* *‘* 1 *;d* *‘* 1] (such an integer exists maybe not for all *‘*, but at least for innitely many *‘*). Then *ni*11*d* *‘* 1 1, and thus we have

*d* *‘* 1 *ni*1*<* ( + *"*)*ni*11( + *"*)(*d* *‘* 1

1)*:*
Since *ni*1+1*<* ( + *"*)*ni*1, we can nd an integer *i₂ > i₁* such that

## ni2< ( + ")ni1ni2+1:

So *ni*2+1*<* ( + *"*)*ni*2*<* ( + *"*) 3 (*d* *‘* 1

1) *d* *‘*
1. Set *i₃* = *i₂* + 1,
*A‘*= *fni*1*;ni*2*;ni*3*g[fnj2* [*d* *‘* 1 *;d* *‘* 1] *j j > i₃g;*

and denote the elements of *A‘*as *ni*1*< ni*2*< < ni!*. Then*!* 3 and we have *d* *‘* *ni!*+1*<* ( + *"*)*ni!*. Set

*M‘*= max *N₄;i:* 1 *i i!*

We arrange the integers *ti* *l* *;m*(1 *l!* and *m M‘*) as an increasing sequence, denoted by (*r‘;j*)*j* 0. Fix *j* 0, and write *r‘;j*= *ti* *l* *;m*with 1 *l!*. By (3.12), we have

*nild* *m* (1 2*"*)*= nild* *m* (1+*"*) *b ti* *l* *;mb :*

## We distinguish below two cases:

Case I: *ni!> ni* *l* (1 + *"*)*=*(1 2*"*). Since 1, we have *i!> il*and thus there exists a smallest integer *v* such that *l < v!* such that

<u>1 + "</u> *niv> ni* *l* *:* 1 2*"*

|n|d (1 2")=|n d (1+")|
|---|---|---|
|i ;m|i||
|i ;m|i||

*iv* *m* *il* *m* Consequently we have *tiv;mb > b ti* *l* *;m*and

<u>logtvnv(1 + ")</u> *:* log*t* *l* *n* *l* (1 2*"*)

By the minimality of of *v*, we obtain

<u>1 + "</u> *niv<* ( + *"*)*niv* 1( + *"*)*ni* *l* *;* 1 2*"*

## from which we deduce directly

log*r‘;j*+1log*tiv;m* 2 ( + *"*)(1 + *"*) 2 1 *< <* 2 *:* log*r‘;j*log*ti* *l* *;m*(1 2*"*)

Case II: *ni!ni* *l* (1 + *"*)*=*(1 2*"*). Since *ni!< d* *‘* *dni*1, we get *dni*1*=ni!>* 1 and we obtain, for all *" >* 0 small enough and by our choice of *i₃*, that <u>1 + "</u> *ni!<* ( + *"*)*dni*1*dni*3*;* 1 2*"* <u>(1+")</u> as (1 2*"*)( +*"*) converges to 1 when *"* tends to 0. Then we get

log*ti*3*;m*+1*ni*3*d*(1 2*"*) *ni!* *>* 1*:* log*ti* *l* *;mnil*(1 + *"*) *nil*

Moreover, from *ni!ni* *l* (1 + *"*)*=*(1 2*"*), we obtain also

log*ti*3*;m*+1*dni*3(1 + *"*) 2 *dni*3(1 + *"*) 2 2 *:* log*ti* *l* *;mnil*(1 2*"*) *ni!*(1 2*"*)

<u>d</u> *‘* 3 *‘* 1 Note that *ni!>* +*"* and *ni*3= *ni*2+1*<* ( + *"*) (*d* 1), hence

<u>dni3</u> 4 <u>d(d</u> *‘* 1

<u>1)</u>
4 *<* ( + *"*) *‘* *<* ( + *"*)*;* *ni!d*

## and then we deduce

log*r‘;j*+1log*ti*3*;m*+1 2 ( + *"*) 4 (1 + *"*) 2 1 *< <* 2 *:* log*r‘;j*log*ti* *l* *;m*(1 2*"*)

Since 1, thus for all integers *j* 0, we have in both cases

<u>logr‘;j+1</u> 2 <u>( + ")</u> 4 <u>(1 + ")</u> 2 (3*:* 16) 1 *< <* 2 *:* log*r‘;j*(1 2*"*)

Once again applying Lemma 2.1 with (3.14) and (3.16), we get

<u>(1 +) (1 + 3")</u> 2 <u>( + ")</u> 4 <u>(1 + ")</u> 2 (*f* (*b*)) 2 *:* 2(1 3*"*) 1 (1 2*"*)

Since *"* is positive and can be chosen arbitrarily small, hence we have

(3*:* 17) (*f* (*b*)) (1 +) 7 *:*

The bounds (3.15) and (3.17) are obtained under the assumption that *d >*. As noticed previously, we can remove this assumption by replacing *d* with *d* *k*, where *k* is the smallest integer such that *d* *k* *>*. In particular, we have *d* *k*

*d*. Consequently, we have shown that
(*f* (*b*)) (1 +) 3 *d*

and, under the assumption *< d* *k=*3,

(*f* (*b*)) (1 +) 7 *;*

from which we deduce the desired result by noting that min*fd;* 4 *g* = *d* when *d* *k=*3. In particular, if = 1, then *f* (*b*) 2. But *f* (*b*) is transcendental, thus its irrationality exponent is equal to 2.

Remark. In the statement of Theorem 3.1, if we replace *b* = *p* *w* by *b* = *rp* *w* *=s*, where *r;s* are coprime integers such that *r 6*= 0, *s >* 0 and *p* does not divide *rs*, then the same reason (see [WX06, p. 464]) yields that the *p*-adic number *f* (*rp* *w* *=s*) is transcendental. Moreover, with slight modications, we can also show that

<u>rp</u> *w* <u>w</u> 3 4 *f* *w* (1 +) min*f;dg;* *s* 2*w* log*p*max*frp;sg*

if max*frp* *w* *;sg < p²* *w*. The verication is slightly technical, but direct and routine. In the real case, an analogous result was given in [BHWY15]. See also Dubickas [Dub14] for the irrationality exponent of the Thue{Morse power series evaluated at the rational number *a=b* with *a² < b*.

If the sequence (*cj*)*j* 0takes only nitely many integer values, then the conditions in Theorem 3.1 can be simplied as follows.

Theorem 3.2. *Let p be a prime number, w a positive integer, and b* = *p* *w* *.* *Let* (*cm*)*m* 0*be an integer sequence taking only nitely many values,* + P*1* *and set f*(*z*) = *cjz* *j* *. Suppose that there exist an integer d* 2 *and* *j*=0 *d* *m* *A*(*z*)*;B*(*z*)*, C*(*z*)*;D*(*z*) *2* Z[*z*] *such that C*(*b*) *6*= 0 *for all m* 0*, and*

<u>A(z) C(z)</u> *d*

|) = c 1 z|B (z) 0) j j 0 f (z A (z) ‘|+ and, for all integers] such that|D (z) lim sup i!1 is transcendental and its irrationality exponent is equal to is bounded, C (z) ‘|
|---|---|---|---|
|= 0 for all integers) C|B (z) ‘)) = 1 and) = 0. Then we can write s E (z) 1., then from the formula (3.18), we obtain (z) ‘|+; D] are not equal to zero at d|D (z) ‘ m 0. Without loss of generality, we can also suppose that gcd((z ‘ ‘|
|F, then from the formula (3.18), we have (z|f (z) z = d b|(z m d b m t)|) = s A (‘|

*f* (*z f* (*z*)*:*

*If there exists an increasing sequence of positive integers* (*ni*)*i* 0*such that* <u>ni+1</u> *Hni*(*f*) *6*= 0 *for all integers i* *n* = 1*, then the p-adic* *i* *number f*(*b*) 2*.*

*Proof*. Since the sequence ( we can nd an integer *d* *‘* *‘ >* 2 such that *jcjj < b j* 0. As in the proof of Theorem 3.1, we know also that) is not rational, and there exist *A‘*(*z*), *B‘*(*z*)*;C‘*(*z*), and *D‘*(*z*) in Z[

*d* *‘* (3*:* 18) *f* (*z*) = *f* (*z*)*:*

*d* *m* *d* *m* Moreover *C‘*(*b*) *6* 0, since *C*(*b*) *6*= 0 for all integers *m*

## gcd(A‘(z);B‘(z C‘(z);D‘(z)) = 1:

We argue by contradiction. Suppose that there is an integer *m* 0 such *d* *m* *d* *m* that *B‘*(*b*)*D‘*(*b*

*d* *m* *d* *m* *t* *B‘*(*z*) = (*z b*) = (*z b*) *F* (*z*)*;*

*d* *m* where *E*(*z*)*;F*(*z*) *2* Q[*z z* = *b*, and *s;t* 0 are integers such that max*fs;tg* If *s > t*

*d* *m* *t* <u>A‘(z)</u> (*z b*) *f* (*z*) *d* *ms t:* (*z b*) *E*(*z*)

The left hand side is regular at, while the right side is not, giving us the required contradiction. If *s t*

*d* *m* *t*

<u>z) C‘(z)</u>
*d* *‘* (*z b*) *f* (*z*) = *f* (*z*)*:* *E*(*z*) *F* (*z*)

*d* *m*+*‘* Hence *f* (*b*) is a rational number. But (*cj*)*j* 0is the sequence of coe- *d* *m*+*‘* cients of this rational number in its base-*b* expansion and it is bounded *d* *‘* 1 by *b*. Thus, the sequence (*cj*)*j* 0is ultimately periodic. This gives again a contradiction since *f* (*z*) is not rational. To conclude, it suces to apply Theorem 3.1 to the formula (3.18).

4. Some applications
All the results in the real case presented in [BHWY15] have corre- sponding *p*-adic versions. In this section we only summarize the main applications of Theorem 3.1. We begin with the *p*-adic analogue of Theorem 6.1 from [BHWY15].

Theorem 4.1. *Let f*(*z*) *2* Z[[*z*]] *be a power series such that*

(4*:* 1) *A*(*z*) + *B*(*z*)*f* (*z*) + *C*(*z*)*f* (*z²*) = 0*;*

*where A*(*z*)*, B*(*z*)*, and C*(*z*) *are integer polynomials satisfying one of the* *following conditions:*

*(i) B*(0) 1*; C*(0) 0 (mod 2)*,* *(ii) A*(0) 0*; B*(0) 1*; C*(0) 1 (mod 2)*.*
*Let p be a prime number, w a positive integer, and b* = *p* *w* *such that* 2 *m* 2 *m* *B*(*b*)*C*(*b*) *6*= 0 *for all integers m* 0*. If f*(*z*) (mod 2) *is not a rational* *function, then the p-adic number f*(*b*) *is transcendental and its irrational-* *ity exponent is equal to* 2*.*

*Proof*. Put *F* (*z*) = *f* (*z*) (mod 2) *2* F₂[[*z*]]. By the formula (4.1), we obtain

*A*(*z*) + *B*(*z*)*F* (*z*) + *C*(*z*)*F* (*z*) 2 = 0*:*

By Theorem 5.2 in [BHWY15] (with conditions (i) and (iii), respectively) the sequence *H*(*F*) of Hankel determinants of *F* is ultimately periodic over F₂. Since *F* (*z*) is not a rational function in F₂[[*z*]], there exists an increasing sequence of positive integers (*ni*)*i* 0such that *Hni*(*F*) *6*= 0 for <u>ni+1</u> all *i* 0 and lim *n* = 1. The conclusion comes from Theorem 3.1. *i!1i*

Theorem 1.1 can be deduced immediately from Theorem 4.1. P *n* *Proof of Theorem 1.1*. Put *f* (*z*) = *tnz*. Then *n* 0

*z* (1 *z²*)*f* (*z*) + (1 *z²*)(1 *z*)*f* (*z²*) = 0*:*

But the Thue-Morse sequence (*tn*(mod 2))*n* 0is not ultimately periodic, thus by Theorem 4.1 (ii), we obtain the desired result.

P*k* *j* For all integers *n* 0 with binary expansion *n* = *j*=0 *nj*2 where P*k* *nj*= 0*;*1 (0 *j k*), put *s₂*(*n*) = *j*=0 *nj*, called the sum of the binary digits of *n*. One checks that *s₂*(*n*) *tn*(mod 2), for all integers *n* 0.

Inspired by the above proof and also by the recent work [Co15] of Coons, we obtain the following result.

Theorem 4.2. *Let p be a prime number and w a positive integer. Then,* P *wn* *the p-adic number s₂*(*n*)*p is transcendental, and its irrationality* *n* 0 *exponent is equal to* 2*.* P *n* *Proof*. Indeed if we put *f* (*z*) = *s₂*(*n*)*z*, then *n* 0

*z* (1 *z²*)*f* (*z*) + (1 *z²*)(1 + *z*)*f* (*z²*) = 0*:*

To conclue, it suces to proceed as for the proof of Theorem 1.1.

Theorem 4.3. *Let f*(*z*) *2* Z[[*z*]] *be the power series dened by* Y*n n*+1 <u>C(z²</u> *n* <u>)</u> (4*:* 2) *f* (*z*) = 1 + *uz²* + 2*z²* 2 *n;* *D*(*z*) *n* 0

*with u 2* Z*, C*(*z*)*;D*(*z*) *2* Z[*z*] *and D*(0) = 1*. Let p be a prime number, w* *w* 2 *m* 2 *m* *a positive integer, and b* = *p such that D*(*b*)*f* (*b*) *6*= 0 *for all integers* *m* 0*. If f*(*z*) (mod 4) *is not a rational function, then the p-adic number* *f* (*b*) *is transcendental and its irrationality exponent is equal to* 2*.*

*Proof*. We proceed exactly as in the proof of Theorem 2.2 of [BHWY15] to show that there exists an increasing sequence of positive integers (*ni*)*i* 0 <u>ni+1</u> such that *Hni*(*f*) *6*= 0 for all integers *i* 0 and lim *n* = 1. We conclude *i!1i* by applying Theorem 3.1.

Remark. Note that Theorem 4.3 can not be deduced from Theorem 4.1, for *f* (*z*) (mod 2) is a rational function.

Theorem 1.1 is also a direct consequence of Theorem 4.3. P *n* *Another proof of Theorem 1.1*. Put *f* (*z*) = (1 2*tn*)*z*. Then we have *n* 0 Y*n* *f* (*z*) =)*:*

|(1|z²|
|---|---|
|n 0||
|1|n n|
|1 b|n 0|

Applying Theorem 4.3 with *C*(*z*) = 0, *D*(*z*) = 1, and *u* = 1, we obtain P that (*f* (*b*)) = 2. But *f* (*b*) = 2 *t b*, hence

X *t* *nb* *n* = (*f* (*b*)) = 2*:* *n* 0

For all integers*;* 0, dene the functions

|1|1|||
|---|---|---|---|
|||(j2 +1)2|2|
|n=0|n;j 0|||
|1|1|+1)2|2|
|2 n=0|n;j 0|||

X2 *n*+ X <u>1 z</u> *j* *n*+ *F;*(*z*) = 2*n*+ = ( 1) *z;* *z* 1 + *z²*

X2 *n*+ X <u>1 z</u> (*j*2 *n*+ *G;*(*z*) =*n*+= *z :* *z* 1 *z²*

It is shown in [BHWY15] that *G;*(*z*) is rational if = + 1, and *G;*(*z*) (mod 2) is not a rational function if *6*= + 1. The sequence of coecients of *G₀;*0(*z*) is usually called the *Gros sequence* [Gr72, HKMP13].

For *6*= + 1, we have the following result.

Theorem 4.4. *Let ;* 0 *be integers such that 6*= + 1*. Let p be* *a prime number, w a positive integer, and set b* = *p* *w* *. Then, the p-adic* *numbers F;*(*b*) *and G;*(*b*) *are transcendental and their irrationality* *exponents are equal to* 2*.*

*Proof*. From the denition, we know directly that *F;*(*z*) and *G;*(*z*) have integer coecients in power series expansion. Moreover we have also

(4.5) 1 + (1 + *z²*)*F;*(*z*) *z²* (1 + *z²*)*F;*(*z²*) = 0*;*

(4.6) 1 + (1 *z²*)*G;*(*z*) *z²* (1 *z²*)*G;*(*z²*) = 0*:*

Note that *F;*(*z*) (mod 2) = *G;*(*z*) (mod 2) is not rational over F₂. To conclude, it suces to apply Theorem 4.1 (i).

Recall here that the regular paperfolding sequence (*un*)*n* 0on *f*0*;* 1*g* is dened recursively by *u₄n*= 1, *u₄n*+2= 0, and *u₂n*+1= *un*, for all integers *n* 0. The *p*-adic regular paperfolding numbers are dened by X *fRPF*(*b*) := *unb* *n* *;* *n* 0

where *p* is a prime number, *w* a positive integer, and *b* = *p* *w*. Recall also that the regular paperfolding sequence is 4-automatic but not ultimately periodic (see for example [AS03]), thus all the regular paperfolding *p*-adic numbers *fRPF*(*b*) are transcendental.

Theorem 4.5. *Let p be a prime number, w a positive integer, and b* = *p* *w* *.* *Then, the irrationality exponent of the regular paperfolding p-adic number* *fRPF*(*b*) *is equal to* 2

*Proof*. It suces to apply Theorem 4.4 to *G₀;*2(*z*).

Stern’s sequence (*an*)*n* 0and its twisted version (*bn*)*n* 0(see [BV13, Ba10, St58]) are dened respectively by

*a₀* = 0*; a₁* = 1*;* *a₂n*= *an; a₂n*+1= *an*+ *an*+1(*n* 1)*;*

and *b₀* = 0*; b₁* = 1*;* *b₂n*= *bn; b₂n*+1= (*bn*+ *bn*+1) (*n* 1)*:*

P *1* *n* P *1* *n* Put *S*(*z*) = *an*+1*z* and *T* (*z*) = *bn*+1*z*. Our next result gives the *n*=0 *n*=0 exact irrationality exponent of the *p*-adic (twisted) Stern numbers.

Theorem 4.6. *Let p be a prime number, w a positive integer, and b* = *p* *w* *.* *Then, the p-adic numbers S*(*b*) *and T*(*b*) *are transcendental and their* *irrationality exponents are equal to* 2*.*

*Proof*. From the above denitions, we obtain (see also [BV13])

*S*(*z*) = (1 + *z* + *z²*)*S*(*z²*)*; T*(*z*) = 2 (1 + *z* + *z²*)*T* (*z²*)*:*

Han has recently shown in [H15b] that for all integers *n* 2, we have

<u>Hn(S) Hn(T)</u> 0*;* if *n* 0*;*1 (mod 4)*;* 2 *n* 2 2 *n* 21*;* if *n* 2*;*3 (mod 4)*:*

Hence there exists an increasing sequence of positive integers (*ni*)*i* 0such <u>ni+1</u> that *Hni*(*S*)*Hni*(*T*) *6*= 0 for all integers *i* 0, and lim *n* = 1. The rest *i!1i* follows from Theorem 3.1.

Theorem 4.7. *Let f*(*z*) *2* Z[[*z*]] *be a power series dened by*

Y *1* <u>C(z³</u> *n* <u>)</u> (4*:* 7) *f* (*z*) = 3 *n;* *D*(*z*) *n*=0

*with D*(*z*)*;C*(*z*) *2* Z[*z*] *such that C*(0) = *D*(0) = 1*. Let p be a prime* *w* 3 *m* 3 *m* *number, w a positive integer, and b* = *p such that C*(*b*)*D*(*b*) *6*= 0 *for* *all integers m* 0*. If f*(*z*) (mod 3) *is not a rational function, then f*(*b*) *is* *transcendental and its irrationality exponent is equal to* 2*.*

*Proof*. Over the nite eld F₃, the power series *F* (*z*) = *f* (*z*) (mod 3) satises the quadratic equation *D*(*z*) +*C*(*z*)*F* (*z*) 2 = 0. Consequently by Theorem 5.2 (iv) in [BHWY15], the sequence *H*(*F*) is ultimately periodic. Since *F* (*z*) is not a rational function in F₃[[*z*]], there exists an increasing

sequence of positive integers (*ni*)*i* 0such that *Hni*(*F*) *6*= 0 for all integers <u>ni+1</u> *i* 0 and lim *n* = 1. The conclusion follows from Theorem 3.1. *i!1i*

Letting *C*(*z*)=1 *z* (resp. *C*(*z*)=1 *z z²*) and *D*(*z*)=1 in Theorem 4.7, we obtain at once the following corollary. The underlying Hankel determinants are evaluated in [H15a].

Corollary 4.8. *Let p be a prime number, w a positive integer, and b* = *p* *w* *. Then, the p-adic numbers* Y*k*Y*k k* (1 *b³*) *and* (1 *b³ b* 2 3 ) *k* 0 *k* 0

*are transcendental and their irrationality exponents are equal to* 2*.*

The Cantor sequence (*vn*)*n* 0on *f*0*;* 1*g* is dened as follows: for all integers *n* 0, we have *vn*= 1 if and only if the ternary expansion of *n* does not contain the digit 1. The Cantor *p*-adic numbers take the form X *fC*(*b*) := *vnb* *n* *;* *n* 0

where *p* is a prime number, *w* a positive integer, and *b* = *p* *w*. Recall also that the Cantor sequence is 3-automatic but not ultimately periodic (see for example [AS03]), thus all the *p*-adic Cantor numbers *fC*(*b*) are transcendental. Note nally that *fC*(*z*) = (1 + *z²*)*fC*(*z³*).

Theorem 4.9. *Let p be a prime number, w a positive integer, and b* = *p* *w* *.* *Then, the irrationality exponent of the Cantor p-adic number fC*(*b*) *is* *equal to* 2*.*

*Proof*. Apply Theorem 4.7 with *C*(*z*) = 1 + *z²* and *D*(*z*) = 1.

We give below further concrete examples of transcendental numbers with irrationality exponent equal to 2.

In [Va15], Vaananen studied the following two power series

X *1* <u>z²</u> *j* X *1* <u>( 1)</u> *j* <u>z²</u> *j* *L*(*z*) = Q *j* 1 *i* *; M* (*z*) = Q *j* 1 *i* *;* (1 *z²*) (1 *z²*) *j*=0 *i*=0 *j*=0 *i*=0

## which satisfy, respectively, the functional equations

*z*(*z* 1) + (1 *z*)*L*(*z*) *L*(*z²*) = 0*;*

*z*(*z* 1) + (1 *z*)*M* (*z*) + *M* (*z²*) = 0*:*

One can check directly that neither *L*(*z*) nor *M* (*z*) is rational modulo 2.

Theorem 4.10. *Let p be a prime number, w a positive integer, and* *b* = *p* *w* *. Then, the p-adic numbers L*(*b*) *and M*(*b*) *are transcendental and* *their irrationality exponents are equal to* 2*.*

*Proof*. It suces to apply Theorem 4.1 (ii).

Fu and Han [FH16] studied the Hankel determinants of the following power series *F₅*, *F₁₁*, *F₁₃*, *F₁₇A*, and *F₁₇B*, satisfying the equations

*F₅*(*z*) = (1 *z z² z³* + *z⁴*)*F₅*(*z⁵*)*;*

*F₁₁*(*z*) = (1 *z z²* + *z³ z⁴* + *z⁵* + *z⁶* + *z⁷* + *z⁸ z⁹ z¹⁰*)*F₁₁*(*z¹¹*)*;*

*F₁₃*(*z*) = (1 *z z²* + *z³ z⁴ z⁵ z⁶ z⁷ z⁸*

## + z⁹ z¹⁰ z¹¹ + z¹²)F₁₃(z¹³)

*F₁₇A*(*z*) = (1 *z z²* + *z³ z⁴* + *z⁵* + *z⁶* + *z⁷* + *z⁸* + *z⁹*

+ *z¹⁰* + *z¹¹ z¹²* + *z¹³ z¹⁴ z¹⁵* + *z¹⁶*)*F₁₇A*(*z¹⁷*)*;*

*F₁₇B*(*z*) = (1 *z z² z³* + *z⁴* + *z⁵ z⁶* + *z⁷* + *z⁸* + *z⁹*

*z¹⁰* + *z¹¹* + *z¹² z¹³ z¹⁴ z¹⁵* + *z¹⁶*)*F₁₇B*(*z¹⁷*)

and established that they verify the following relations

*Hn*(*F₅*)*=*2 *n* 1 *Hn*(*F₁₁*)*=*2 *n* 1 *Hn*(*F₁₃*)*=*2 *n* 1 1 (mod 2)*;*

*Hn*(*F₁₇A*)*=*2 *n* 1 *Hn*(*F₁₇B*)*=*2 *n* 1 1 (mod 2)*:*

All these power series satisfy the conditions of Theorem 3.1, thus we obtain the following result.

Theorem 4.11. *Let p be a prime number, w a positive integer, and* *b* = *p* *w* *. Then, all the p-adic numbers F₅*(*b*)*, F₁₁*(*b*)*, F₁₃*(*b*)*, F₁₇A*(*b*)*,* *F₁₇B*(*b*) *are transcendental and their irrationality exponents are equal to* 2*.*

Acknowledgment This work started as the rst author visited Tsinghua University. He thanks warmly his colleagues for their hospitality. Jia- Yan YAO would like to thank the National Natural Science Foundation of China (Grants no. 10990012 and 11371210) for partial nancial support. The authors are also grateful to Keijo Vaananen for having informed them on Matala-Aho’s paper [Mata93]. Finally they would like to thank heartily the anonymous referee for pertinent comments and valuable suggestions.

References

[AB07] Adamczewski, B.; Bugeaud, Y. | On the complexity of algebraic numbers.

I. Expansions in integer bases, *Ann. of Math.*, 165 (*2007*), pp. 547{565.

[AR09] Adamczewski, B.; Rivoal, T. | Irrationality measures for some automatic real numbers, *Math. Proc. Cambridge Philos. Soc.*, 147 (*2009*), pp. 659{678. [Al87] Allouche, J.-P. | Automates nis en theorie des nombres, *Exposition. Math.*, 5 (*1987*), pp. 239{266. [AS03] Allouche, J.-P.; Shallit, J.. | *Automatic sequences. Theory, applications,* *generalizations*, Cambridge University Press, Cambridge, *2003*. xvi+571 pages. [Ba10] Bacher, R. | Twisting the Stern sequence, arxiv.org/abs/1005.5627, *2010*, 19 pages. [BG96] Baker, G. A. Jr.; Graves-Morris, P. | *Pade approximants*, Second edition. Encyclopedia of Mathematics and its Applications, 59. Cambridge University Press, Cambridge, *1996*. xiv+746 pages. [Be94] Becker, P.-G. | *k*-regular power series and Mahler-type functional equations,

*J. Number Theory*, 49 (*1994*), pp. 269-286.
[Br80] Brezinski, C. | *Pade-type approximation and general orthogonal polynomials*, International Series of Numerical Mathematics, 50. Birkhauser Verlag, *1980*. 250 pages. [Bu04] Bugeaud, Y. | *Approximation by algebraic numbers*, Cambridge Tracts in Mathematics, 160. Cambridge University Press, Cambridge, *2004*. xvi+274 pages. [Bu08] Bugeaud, Y. | Diophantine approximation and Cantor sets, *Math. Ann*, 341 (*2008*), pp. 677{684. [Bu11] Bugeaud, Y. | On the rational approximation to the Thue-Morse-Mahler num- bers, *Ann. Inst. Fourier (Grenoble)*, 61 (*2011*), pp. 2065{2076. [Bu12] Bugeaud, Y. | *Distribution modulo one and Diophantine approximation*, Cam- bridge Tracts in Mathematics, 193. Cambridge University Press, Cambridge,

*2012*. xvi+300 pages.
[BHWY15] Bugeaud, Y.; Han, G.-N.; Wen, Z.-Y.; Yao, J.-Y. | Hankel determinants, Pade approximations, and irrationality exponents, *Int. Mat. Res. Not. IMRN*, 2016 (*2016*), pp. 1467{1496. [BV13] Bundschuh, P.; Vaananen, K. | Algebraic independence of the generating functions of Stern’s sequence and of its twist, *J. Theor. Nombres Bordeaux*, 25 (*2013*), pp. 43{57. [Co15] Coons, M. | Addendum to: On the rational approximation of the sum of the reciprocals of the Fermat numbers, *Ramanujan J.*, 37 (*2015*), pp. 109{111. [Dub14] Dubickas, A. | On the approximation of the Thue{Morse generating sequence, *Bull. Math. Soc. Sci. Math. Roumanie*, 57 (*2014*), pp. 59{71. [Fa06] Fatou, P. | Series trigonometriques et series de Taylor, *Acta Math.*, 30 (*1906*), pp. 335{400. [FH16] Fu, H.; Han, G.-N. | Computer assisted proof for Apwenian sequences related to Hankel determinants, ISSAC 2016 Conference, Waterloo, Ontario, Canada, *2016*, 8 pages. [Gr72] Gros, Luc-Agathon-Louis. | Theorie du baguenodier par un clerc de notaire lyonnais, *Imprimerie d’Aime Vingtrinier*, *1872*. [H15a] Han, G.-N. | Hankel determinant calculus for the Thue-Morse and related sequences, *J. Number Theory*, 147 (*2015*), pp. 374-395. [H15b] Han, G.-N. | Hankel continued fraction and its applications, http://arxiv.org/abs/1406.1593, *2014*, 22 pages. [HKMP13] Hinz, A. M.; Klavzar, S.; Milutinovic, U.; Petr, C. | *The tower of* *Hanoi|myths and maths*, Birkhauser/Springer Basel AG, Basel, *2013*. [Ma29] Mahler, K. | Arithmetische Eigenschaften der Losungen einer Klass von Funk- tionalgleichungen, *Math. Ann.*, 101 (*1929*), pp. 342-366. [Ma30a] Mahler, K. | Arithmetische Eigenschaften einer Klasse transzendental-transzendenter Funktionen, *Math. Z.*, 32 (*1930*), pp. 545{585. [Ma30b] Mahler, K. | Uber das Verschwinden von Potenzreihen mehrerer Veranderlichen in speziellen Punktfolgen, *Math. Ann.*, 103 (*1930*), pp. 573{587. [Ma61] Mahler, K. | *Lectures on diophantine approximation*, Notre Dame University,

*1961*. xi+188 pages.
[Mata93] Matala-Aho, T. | On Diophantine approximations of the Rogers{Ramanujan continued fraction, *J. Number Theory*, 45 (*1993*), pp. 215{227. [MM09] Matala-Aho, T.; Merila V. | On Diophantine approximations of Ramanujan type *q*-continued fraction, *J. Number Theory*, 129 (*2009*), pp. 1044{1055. [Sa63] Salem, R. | *Algebraic numbers and Fourier analysis*, D. C. Heath and Co., Boston, Mass., *1963*. x+68 pages. [St58] Stern, M. A. | Uber eine zahlentheoretische Funktion, *J. Reine Angew. Math.*, 55 (*1858*), pp. 193{220. [SW88] Sharif, H.; Woodcock, C. F. | Algebraic functions over a eld of posi- tive characteristic and Hadamard products, *J. London Math. Soc.*, 37 (*1988*), pp. 395{403. [Sc06] Schikhof, W. H. | *Ultrametric Calculus*, Cambridge University Press, *2006*. xii+306 pages. [Va15] Vaananen, K. | On rational approximations of certain Mahler functions with a connection to the Thue{Morse sequence, *Int. J. Number Theory*, 11 (*2015*), pp. 487{493. [WX06] Wang, T.-Q; Xu, G.-S. | *p*-adic transcendence measures for the values of functions satisfying algebraic functional equation of Mahler type, *Adv. Math.* *(China)*, 35 (*2006*), pp. 463{475.

Yann BUGEAUD, I.R.M.A., Universite de Strasbourg et CNRS, 7, rue Rene-Descartes, 67084 Strasbourg, France, bugeaud@math.unistra.fr

Jia-Yan YAO, Department of Mathematics, Tsinghua University, Beijing 100084, China, jyyao@math.tsinghua.edu.cn
