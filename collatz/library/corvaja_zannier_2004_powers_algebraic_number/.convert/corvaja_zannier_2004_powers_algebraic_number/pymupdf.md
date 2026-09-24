Acta Math., 193 (2004), 175 191
(~) 2004 by Institut Mittag-Leffier. All rights reserved


## **On the rational approximations to** **the powers of an algebraic number:** **Solution of two problems of** **Mahler and Mend s France**



PIETRO CORVAJA


_Universith di Udine_

_Udine, Italy_



by


and **UMBERTO** ZANNIER


_Scuola Normale Superiore_

_Pisa, Italy_


**1.** Introduction



About fifty years ago Mahler [Ma] proved that _if ~> 1 is rational but not an integer_

_and if_ 0<l<l, _then the fractional part of (~n is larger than l n except for a finite set of_

_integers n depending on ~ and I._ His proof used a p-adic version of Roth's theorem, as

in previous work by Mahler and especially by Ridout.

At the end of that paper Mahler pointed out that the conclusion does not hold if c~

is a suitable algebraic number, as e.g. 1 (1 + x/~ ) ; of course, a counterexample is provided

by any _Pisot_ number, i.e. a real algebraic integer c~>l all of whose conjugates different

from cr have absolute value less than 1 (note that rational integers larger than 1 are

Pisot numbers according to our definition). Mahler also added that _"It_ would be of some

interest to know which algebraic numbers have the same property as [the rationals in the

theorem]".

Now, it seems that even replacing Ridout's theorem with the modern versions of

Roth's theorem, valid for several valuations and approximations in any given number

field, the method of Mahler does not lead to a complete solution to his question.

One of the objects of the present paper is to answer Mahler's question completely;

our methods will involve a suitable version of the Schmidt subspace theorem, which may

be considered as a multi-dimensional extension of the results mentioned by Roth, Mahler

and Ridout. We state at once our first theorem, where as usual we denote by IIx]] the

distance of the complex number x from the nearest integer in Z, i.e.


Ilxll := min{Jx-mJ : mCZ}.


176 P. CORVAJA AND U. ZANNIER


THEOREM 1. _Let_ a>l _be a real algebraic number and let_ 0<l<1. _Suppose that_

_II anll <_ _In for infinitely many natural numbers n. Then there is a positive integer d such_

_that a d is a Pisot number. In particular, a is an algebraic integer._


We remark that the conclusion is best possible. For assume that for some positive

integer d, /3:--a d is a Pisot number. Then for every positive multiple n of d we have

Ilanll << I n, where l is the dth root of the maximum absolute value of the conjugates of/3

different from/3. Here, Mahler's example with the golden ratio is typical.

Also, the conclusion is not generally true without the assumption that a is algebraic;

for this see the appendix.

The present application of the subspace theorem seems different from previous ones,

and occurs in Lemma 3 below. Related methods actually enable us to answer as well

a question raised by Mend~s France about the length of the periods of the continued

fractions for a n, where a is now a quadratic irrational; this appears as Problem 6 in [Me].

We shall prove, more generally, the following result:


THEOREM 2. _Let_ a>0 _be a real quadratic irrational. If a is neither the square root_

_of a rational number, nor a unit in the ring of integers of_ Q(a), _then the period length_

_of the continued fraction for a n tends to infinity with n. If a is the square root of a_

_rational number, the period length of the continued fraction for_ a 2n+1 _tends to infinity._

_If a is a unit, the period length of the continued fraction for a n is bounded._


Clearly, if a is the square root of a rational number, then the continued frac
tion for a ~n is finite,(1) so Theorem 2 gives a complete answer to the problem of

Mendbs France.

The main tool in the proof of both theorems is the following new lower bound

for the fractional parts of S-units in algebraic number fields. We first need a

definition:


_Definition._ We call a (complex) algebraic number a a _pseudo-Pisot_ number if

(i) lal > 1 and all its conjugates have (complex) absolute value strictly less than 1;

(ii) a has an integral trace: WrQ(a)/Q(a)EZ.


Of course, pseudo-Pisot numbers are "well approximated" by their trace, hence

are good candidates for having a small fractional part compared to their height. The

algebraic integers among the pseudo-Pisot numbers are just the usual Pisot numbers.

We shall prove the following result:


(1) Its length tends to infinity by a result of Pourchet, proved in greater generality in [CZ].


ON THE RATIONAL APPROXIMATIONS TO THE POWERS OF AN ALGEBRAIC NUMBER 177


MAIN THEOREM. _Let_ FcQ • _be a finitely generated multiplicative group of algebraic_
_numbers, let 5cQ • be a non-zero algebraic number and let_ ~>0 _be fixed. Then there are_
#### only finitely many pairs (q,u)~z• with d=[Q(u):Q] such that 1Saul>l, 5qu is not

_a pseudo-Pisot number and_


                   - < **115q ll** < _H(u)-*q -d-*._ (1.1)


Note again that, conversely, starting with a Pisot number a and taking q=l and

u=(f ~ for n=l, 2, ... produces an infinite sequence of solutions to 0< _Ilqull_ <H(u) -~ for a

suitable s>0.

The above main theorem can be viewed as a Thue-Roth inequality with "moving

target", as the theorem in [CZ], where we considered quotients of power sums with in
tegral roots instead of elements of a finitely generated multiplicative group. The main

application of the theorem in [CZ] also concerned continued fractions, as for our Theo
ram 2.


2. Proofs


We shall use the following notation: Let K be a number field, embedded in C and Galois

over Q. We denote by M/( (rasp. M~) the set of places (resp. archimedean places) of K;

for each place v we denote by 1 Iv the absolute value corresponding to v, normalized
_with respect to K;_ by this we mean that if _vEM~_ then there exists an automorphism

_aEGal(K/Q)_ of K such that, for all _xEK,_


_**Ixlv =**_ **I (x)l**


where d(a)=l if _a(K)=KcR,_ and d(a)=2 otherwise (note that _d(a)_ is now constant

since _K/Q_ is Galois). Non-archimedean absolute values are normalized accordingly, so

that the product formula holds and the absolute Weit height reads


_H(x)_ = H max{l, Ixlv}.
_vEMK_


For a vector x=(xl, _...,Xn)CK n_ and a place _vEMK_ we shall denote by I]xl]~ the _v-norm_

of x, namely,(2)

**HxHv := max{ Ix1 Iv,..., Ixn M,**


(2) We believe that there will be no confusion with the previously recalled symbol Ilxll for the
distance to the nearest integer.


178 P. CORVAJA AND U. ZANNIER


and by H(x) the _projective height_


H(x) = H max{lxlIv,..., Ixnl~}.
_vEMK_


We begin by proving the main theorem. First of all notice that, by enlarging if

necessary the multiplicative group F, we can reduce to the situation where FcK • is the

group of S-units:

F= O~ = _{uEK:iu[~_ = 1 for all _v~S}_


of a suitable number field K, Galois over Q, with respect to a suitable finite set of

places S, containing the arehimedean ones and stable under Gatois conjugation.

Our first lemma can be easily deduced from a theorem of Evertse, which in turn was

obtained as an application of the already mentioned subspace theorem; we prefer to give

a proof for completeness.


LEMMA 1. _Let K and S be as before, al, ...,an be distinct automorphisms of K,_

/kl,...,An _be non-zero elements of K,_ ~>0 _be a positive real number and wCS be a_

_distinguished place. Let =~C O~ be an infinite set of solutions uEO~ of the inequality_


_[.~lO'l (U)T... T /~n(Tn(U)l w <_ max{]crl (u)iw, ..., _[(rn(U)[w} H(u) -~._


_Then there exists a non-trivial linear relation of the form_


_alal(u)+...+anan(u)=O,_ _aiEK,_


_satisfied by infinitely many elements of =._


_Proof._ Let ~ be as in the lemma. Going to an infinite subset of ~ we may assume

that _lal(U)lw=max{tal(U)l~,_ ..., lan(u)l~,} for all the involved u's. Let us consider, for

each _yES, n_ linear forms Lv,1, ..., L~,n in n variables x=(xl, ..., xn) as follows: Put


L~,I (x) := Alxl +...+Anxn


while for _(v,i)ES•_ with _(v,i)#(w,_ l), put L,,~(x)=xi. Note that the linear

forms _L~,I, ..., Lv,n_ are indeed linearly independent. Now put


**x = (ol(u), :.., ~d(u)) e (o~) d**


and consider the double product
# H l~ ILv,dx)lv


ON THE RATIONAL APPROXIMATIONS TO THE POWERS OF AN ALGEBRAIC NUMBER 179


By multiplying and dividing by Ix~l~=l~(u)l~, and using the fact that the coordinates

of x are S-units, we obtain the equality

#### H let In~,~(x)l~ _ iAl~l(U)+...+Anan(U)lw i~(u)l;~H(x)_n. ~s~=~ Ilxll~


Since uC~, we have


_**I~l(U)+...+ ~na~(U)lw**_ **I~I(U)I~ x <** _**H(u) -~,**_


and then

**II** **ILv, (x)lv <**
**v~s~=l** **I)xllv**


The height of the point x=(al(u), ..., ad(U)) is easily compared with the height of u by

the estimate

H(x) ~< H(u) [~;:q] .


Hence the above upper bound for the double product also gives


H fl IL~"(x)lv _H(x)-n-~/[K:Q]"_


Now, an application of the subspace theorem in the form given in e.g. [S, Chapter V,

Theorem 1D'] gives the desired result. []


Our next tool is a very special case of the so-called unit-equation theorem, proved

by Evertse and van der Poorten-Schlickewei. It also rests on the subspace theorem:


LEMMA 2. _Let K, S and al, ...,an be as before,_ e>0 _be a real number and al, ...,an_

_be non-zero elements of K. Suppose that ~C(9~ is an infinite set of solutions to the_

_equation_

_**a~.~(U)+...+an~n(U)**_ **=0.**


_Then there exist two distinct indices i# j, two non-zero elements a, bC K • and an infinite_

_subset 2C~ of 2 such that for all uE~,_


_aai(u)+baj(u)--0._


For a proof of this lemma, see IS, Chapter IV].

Our last lemma is the key of the proof of the main theorem; its proof is once more

based on the subspace theorem.


180 P. CORVAJA AND U. ZANNIER


LEMMA 3. _Let K and S be as before, kcK be a subfield of K of degree d over Q, and_

5EK x _be a non-zero element of K. Let_ E>0 _be given. Suppose that we have an infinite_
_sequence P~ of points (q, u) EZ x (0~ Mk) such that lSqu] > 1, 5qu is not a pseudo-Pisot_
_number and_

0 < II@ull < _H(u)-eq -d-e._ (2.1)


_Then there exists a proper subfield k'ck, an element_ 3'Ek x _and an infinite subsequence_

_P.'C E such that for all (q, u) E E', u/5'E k'._


Note that Lemma 3 gives a finiteness result in the ease k=Q, since the rational field

Q admits no proper subfields.


_Pro@_ Let us suppose that the hypotheses of the lemma are satisfied, so in particular

E is an infinite sequence of solutions of (2.1). We begin by observing that, by Roth's

theorem [S, Chapter II, Theorem 2A], in any such infinite sequence u cannot be fixed; so

we have _H(u)-+cc_ in the set E. Let _H:=Gal(K/k)cGal(K/Q)_ be the subgroup fixing k.

Let {Ol,..., _ad}_ (d= [k: Q]) be a (complete) set of representatives for the left cosets of H

in Gal(K/Q), containing the identity 01. Each automorphism _oEGal(K/Q)_ defines an

arehimedean valuation on K by the formula


_IXIo := IO-- I ( x ) I d(O) / [K:Q],_ **(2.2)**


where as usual I" I denotes the usual complex absolute value. Two distinct automor
phisms 01 and 02 define the same valuation if and only if 0~-1op2 is the complex conjuga
tion. Let now (q, u)EZ be a solution of (2.1) and let pEZ be the nearest integer to _5qu._

Then for each pEGal(K/Q) we have, with the notation of (2.2),


_116qutl d(~_ _= I(~qu- pl d(~_ _= Io( 5)o(qu)- pqo._ (2.3)


Let, for each _vEM~, Pv_ be an automorphism defining the valuation v according to

the rule (2.2): _Ixlv:=lxlov;_ then the set _{Ov:vcM~}_ represents the left eosets of the

subgroup generated by the complex conjugation in Gal(K/Q). Let Si, for i=1, ..., d, be

the subset of M~ formed by those valuations v such that 0v coincides with oi on k; note

that _SIU...USd=M~._ We take the product of the terms in (2.3) for 0 running over the

set {0v :v E Mo~ }; this corresponds to taking the product over all arehimedean valuations.

Then we obtain


_H_ _10v(5)Pv(qu)-Pl~_ **= II H**
_vEM~_ _i=l vESi_


ON THE RATIONAL APPROXIMATIONS TO THE POWERS OF AN ALGEBRAIC NUMBER 181


By (2.3) and the well-known formula _~].vEMd(O~,)=[K:Q],_ it follows that

d
_H H I~v((~)ai(qu)-plv_ = II(~qull. (2.4)
i=1 _vESi_
Now, let us define for each v E S a set of d+ 1 linearly independent linear forms in d+ 1 vari
ables (x0, Xl, ..., _Xd)_ in the following way: for an archimedean valuation vES~ (i=1, ..., d)

put

_Lv,o(xo, xl, ..., Xd) = Xo--Ov (5)xi,_

and for all _vES\M~_ or _O<j<.d_ put

_Lv,j (xo, xl, ..., Xd) = xj._

Plainly the forms _L~,o, ..., Lv,d_ are independent for each _vES._ Finally, let xE/s d+l be

the point

X = (p, qO'l (U), ..., _qad(U))_ _E K d+l �9_

Let us estimate the double product

d
n H IL~,y(x)lv (2.5)
v~SS=0 Ilxll.

Using the fact that _L~,,j(x)=qaj(u)_ for j>~l and that the _Cry(U)_ are S-units, we obtain,

from the product formula,

d d

II rI IL~,J( x)]. <~ II 1-I IqI, = _Iql d._ (2.6)
_vES j=I_ _vEMc~_ j=l
Since the coordinates of x are S-integers, the product of the denominators in (2.5) is
~>H(N) d+l (llxllv~l for v outside S); then in view of (2.4) and (2.6),

d
I-[ II IL~,j(x)l~ ~ g(x)_d_ 1 _iqld_ [[@ull ~< _H(x)-d-l(qH(u)) -~,_
~sj=0 Ilxllv

the last inequality being justified by the fact that (q,u)EE; hence (2.1) holds. Since
_H(x)<.lql.lplH(u) d_ and _[pl<~l@ul+l<~lql.lglH(u)d+l<~lqlH(u) 2d_ for all but finitely

many pairs (q,u)EE (recall that _H(u)--+oc_ for (q,u)EE), we have _]qi2g(u)3d>~g(x),_

so the last displayed inequality gives

d
### 111-I IL.,j(X)lv ~< H(x)_d_l_e/3d
~sj=0 Ilxllv

An application of the subspace theorem in the form given e.g. in [S, Chapter V, The
orem 1D ~] implies the existence of a hyperplane containing infinitely many points x=

_(p, qal (u), ..., qag(u))._ We then obtain a non-trivial linear relation of the form

_aop+alqcrl(u)4-...4-adqad(u)=O,_ _aiEK,_ (2.7)

satisfied by infinitely many pairs (q, u)EE. Our next goal is to prove the following result:


182 P. CORVAJA AND U. ZANNIER


CLAIM. _There exists such a non-trivial relation with vanishing coefficient ao, i.e._
_one involving only the conjugates of u._


_Proof._ Rewriting the above linear relation, if a0~0, we obtain


_al_ _ad_
**(2.8)**
a0 a0


Suppose first that for some index je{2, ...,d}, _aj(al/ao)r_ then by applying the

automorphism aj to both sides of (2.8) and subtracting term-by-term from (2.8) to

eliminate p, we obtain a linear relation involving only the terms _a~(u), ..., ad(u)._ Such a

relation is non-trivial since the coefficient of aj (u) becomes _Gj (al/ao)-aj/ao._ Hence we

have proved our claim in this case.

Therefore, we may and shall assume that _aj/ao =aj (al/ao)_ for all j, so in particular

all coefficients _aj/ao_ are non-zero. Let us then rewrite (2.8) in a simpler form as


(2.9)


with _A=-al/aor_ Suppose now that A does not belong to k. Then there exists an

automorphism _TEH_ with T(A)~A. (Recall that H is the subgroup of Gal(K/Q) fixing k,

and that {al=id, a2, ..., 6d} is a complete set of representatives of left cosets of H.) By

applying the automorphism 7- to both sides of (2.9) and subtracting term-by-term from

(2.9) to eliminate p, we obtain the linear relation


d
**ol(u)** **= 0.**

i=2


Note that Toaj coincides on k with some ~ri. Note also that since _TEH_ and a2, ..., ad ~H,

no ~-oaj with j~>2 can belong to H. Hence the above relation can again be written

as a linear combination of the a~(u); in such an expression the coefficient of _al(u)_ will

remain A- ~-(/~), and will therefore be non-zero, so we obtain a non-trivial relation among

the _ai(u),_ as claimed.

Therefore we may and shall suppose that AEk and write (2.9) in the simpler form


_p = q Trk/Q (Au) ---- Trk/Q (qAu)._ (2.10)


After adding _-Squ_ to both sides in (2.9), recalling that (q, u) is a solution to (2.1) and

that o" 1 is the identity, we obtain


_[p- 6qu[_ = [(A- 5) _qal (u) + qa2 ()~) a2 (u) +... + qad (;~) ad_ (u)[ < _q-d-~ H (u)-e ~ q- 1H (u)-%_


ON THE RATIONAL APPROXIMATIONS TO THE POWERS OF AN ALGEBRAIC NUMBER 183


In particular,


_1(/~--5)U+(72(,~)Cr2(U) T... +Crd(,~)eTd(U)I < q-ill(u)-%_ (2.11)


We want to apply Lemma 1. We distinguish two cases:


_First case: )~=5_ (in particular _5Ek)._ In this case the algebraic number _qSu=q)~u_ has

an integral trace. Since by assumption it is not a pseudo-Pisot number, the maximum

modulus of its conjugates la2(qAu)l, ..., _I ad(qs_ is /> 1. This yields


max{la2 (u) l, ..., _lad(U)l} >1 q-1_ max{la2(A)I, ..., Iad(A) l} -1.


Hence from (2.11) we deduce that infinitely many pairs (q, u)E E satisfy the inequality of

Lemma 1, where w is the archimedean place associated to the given embedding K~-+C,

n= d- 1, Ai--ai+l (A) and with a2, ..., ad instead of al, ..., an. The conclusion of Lemma 1

provides what we claimed.


_Second case: ~#5._ In this case the first term does appear in (2.11). Since we

supposed that _IqSu I_ - 1, we have


max{[ch (u)[, ..., [C~d(U)[} ~ [u[ > [5[-lq -1,


so we can again apply Lemma 1 (with the same place w as in the first case, _n=d_ and

.~1:()~--(~), )~2=O'2()~), ..., _)~d~-Crd()~))_ and conclude as in the first ease.


This finishes the proof of the claim, i.e. a relation of the kind (2.7) without the term
_aop_ is satisfied for all pairs (q, u) in an infinite set E C E. []


Returning to the proof of Lemma 3, we can apply the unit theorem of Evertse and

van der Poorten-Schlickewei in the form of Lemma 2, which implies that a non-trivial

relation of the form _aaj(u)+bc~i(u)--O_ for some _i~j_ and a, _bEK •_ is satisfied for _(q,u)_

in an infinite subset E ~ of E. We rewrite it as


-1 a


Then for any two solutions (q', u~), _(q", u')EE',_ the element _u:=ul/u"Ck_ is fixed by the

automorphism _a~loaj~H,_ and thus u belongs to the proper subfield _M:=K (H'~:I~_

of k. In other words, if we let (q~, 5 ~) be any solution, then infinitely many solutions are

of the form (q', v) for some v of the form _v=u5 ~_ with _uEk ~ as_ wanted. []


_Proof of the main theorem._ As we have already remarked, we can suppose that the

finitely generated group FcQ x is the group of S-units in a number field K, where K is


184 P. CORVAJA AND U. ZANNIER


Galois over Q containing 5, and S is stable under Galois conjugation as in Lemmas 1, 2

and 3.

Suppose by contradiction that we have an infinite set EcZ x (9~ of solutions (q, u)

to the inequality (2.1). Let us define by induction a sequence _{5~}i~oCK,_ an infinite

decreasing chain Ei of infinite subsets of E and an infinite strictly decreasing chain _ki_ of

subfields of K with the following properties:

_For each natural number n>~O, EnC(Z•_ _knCkn-1, kn~kn-1 and all but_
_finitely many pairs_ (q, u)CE~ _satisfy the inequalities 15o ... 5nqu]> l and_


1150 ... _5,~qu[[ < q-d-~H(u) -e/(n+l)._ (2.12)


We shall eventually deduce a contradiction from the fact that the number field K

does not admit any infinite decreasing chain of subfields. We proceed as follows: put

5o--5, _ko=K_ and E0--E. Suppose that we have defined _5n, kn_ and En for a natural

number n. Applying Lemma 3 with _k=kn_ and _5=5o...5n,_ we obtain that there ex
ists an element _5,~+lEkn,_ a proper subfield kn+l of k~ and an infinite set En+lCEn

such that all pairs (q,u)EEn+l satisfy _U=Sn+lV_ with _vEk~+l._ Now, since for _vcK,_

_H(Sn+lV)~H(Sn+I)-IH(v),_ we have in particular that for almost all _vEK, H(Sn+lV)~_
_H(v)(n+l)/(n+2);_ then all but finitely many such pairs satisfy


1150 ... _5nSn+lqvll < q-l-e H(v)-e/(n+2),_


and the inductive hypothesis is fulfilled.

The contradiction is then obtained as noticed above, concluding the proof of the

main theorem. E]


To prove Theorem 1 we also need the following result:


LEMMA 4. _Let a be an algebraic number. Suppose that for all n in an infinite set_

_~cN, there exists a positive integer qnCZ such that the sequence ~n~+qn satisfies_

#### lim log qn = 0 and Trq(a)/Q(qnO~ n) C Z\{0}

_n--~ oo_ _n_


_(the limit being taken for nE T~). Then a is either the h-th root of a rational number (for_
_some positive integer h), or an algebraic integer._


_Proof._ It is essentially an application of Lemma 1, so it still depends on the subspace

theorem. Let us suppose that a is not an algebraic integer. Let K be the Galois closure

of the extension Q((~)/Q and let h be the order of the torsion group of K • Since -~ is

an infinite subset of N, there exists an integer rE{0, ..., h-l} such that infinitely many


ON THE RATIONAL APPROXIMATIONS TO THE POWERS OF AN ALGEBRAIC NUMBER 185


elements of ~ are of the form _n=r+hm._ Let us denote by ~ the infinite subset of N

composed of those integers m such that _r+hmE~._ Let al,...,adEGal(K/Q), where
_d=[Q(ah):Q],_ be a set of automorphisms of g giving all the embedding _Q(ah)c--~g._

In other terms, if _HCGal(K/Q)_ is the subgroup fixing Q(ah), the set {ch,...,crd} is

a complete set of representatives of left cosets of H in Gal(K/Q). This proves that

if d=l then a is an hth root of a rational number. Suppose the contrary and recall

moreover that a is not an algebraic integer; we try to obtain a contradiction. Since

a is not an algebraic integer, there exists a finite absolute value w of K such that

]a[~ >1. Let _H'CGal(K/Q)_ be the subgroup fixing Q(a), so that we have the inclusions

H'C HC Gal(K/Q), corresponding to the chain Q _(a h) c Q (a) c K._

For each _i=l,_ ..., d, let T/CGal(K/Q) be a complete set of representatives for the set

of automorphisms coinciding with ai in Q(c~h), modulo Hq In other words, the elements

of Ti, when restricted to Q(a), give all the embedding of Q(a)r whose restrictions to

Q(a h) coincide with hi. Also _T1U...UTd_ is a complete set of embeddings of Q(a) in K.

Then we can write the trace of _a n (n=r+hm) as_


d
_Wrq(a)/q(Ol r-bhm)_ _r(oL r_ _ai(oLh)m=AlOl[_ _)_ _~-...1-_ _d d[_ _],_

_i=l_

where Ai=}-]~cT~ ~-(ar). Note that not all the coefficients Ai can vanish, since then the

trace would also vanish. Since the trace of _qnO~ n_ is integral, we have _[WrQ(a)/Q(o~n)[w~_

[qnl~l; then, since _logqn=o(n),_ for every _~<log[a[w/logg(a)_ and sufficiently large

mEE t we have


_[~lO'l(o~hm)"~...-~ )~d~Td(oLhrn)l w < [qrzrhm[w 1 <_ _[ahm[~,g(ah'~)-%_


Applying Lemma 1 we arrive at a non-trivial equation of the form


al(r I _(~h)m q_...-bad Crd (o~h) m : 0_


satisfied by infinitely many integers m. An application of the Skolem-Mahle~Lech

theorem leads to the conclusion that for two indices _ir_ some ratio _ai(ah)/aj(ah)=_
_(a~(v~)/crj (a)) h_ is a root of unity. But then it equals 1, since _cri(a)/aj (a)_ lies in K • (and

by assumption h is the exponent of the torsion group of K • Then ai coincides with aj

on Q(ah). This contradiction concludes the proof. []

_Proof of Theorem_ 1. Let us suppose that the hypotheses of Theorem I are satisfied,

so that [[an[[ <l n for infinitely many n. Then, either a is a dth root of an integer, and we

are done, or [[a n [[ r 0 for all n > 1. In this case, taking any ~ <- log _l/log H(a)_ we obtain

that for infinitely many n,

0 < II nll < H( n)-t


186 P. CORVAJA AND U. ZANNIER


and of course the sequence a n belongs to a finitely generated subgroup of Q• Then

our main theorem, with q=l and _u=a n,_ implies that infinitely many numbers a n are

pseudo-Pisot numbers, and in particular have integral trace. For large n, their trace

cannot vanish since lal >1, while its conjugates have absolute value less than 1; then by

Lemma 4, a n is an algebraic integer, so it is a Pisot number as wanted. []


3. Proof of Theorem 2



We recall some basic facts about continued fractions.

number. We will use the notation


**a = [a0, a l, ...],**



Let a> 1 be a real irrational



where a0, al, ... are positive integers, to denote the continued fraction for a. We also let
_Ph_ and _qh,_ for h=O, 1, ..., be the numerator and denominator of the truncated continued

fraction [a0, al, ..., _ah],_ so that, by a well-known fact, for all h we have


_Ph_ a 1 (3.1)
_-q-hh--_ _~ q~ah+l"_


Also, we have the recurrence relation


_qh+l=ah+lqh+qh-1_ (3.2)


holding for h/> 2. Let

T=(: bd) C GL2(Z )


be a unimodular matrix, and let [b0, bl,...] be the continued fraction of


_aa+b_
_T(a) .- ca+d"_


Then there exists an integer k such that for all large _h, bh=ah+k._

Consider now the case of a real _quadratic_ irrational number a>0, and let a t be

its (algebraic) conjugate. The continued fraction of a is eventually periodic; it is purely

periodic if and only if a > 1 and -1 < at< 0; we call such a quadratic irrational _reduced._ In

this case the period of _-1/a t_ is the "reversed" period of a. For every quadratic irrational

number there exists a unimodular transformation T C GL2(Z) such that _T(a)_ is reduced

(this is equivalent to saying that the expansion of a is eventually periodic). Since the

transformation _x~+-l/x_ is also unimodular, it follows that in any case, a and a t have a

period of the same length. We can summarize these facts as follows:


ON THE RATIONAL APPROXIMATIONS TO THE POWERS OF AN ALGEBRAIC NUMBER 187


FACTS. _Let a be a real quadratic irrational and a' its conjugate._ _The continued_

_fraction development of a is eventually periodic. The quadratic irrationals_


_**and**_
### **JaJ, Ja'J, Jl**


_have periods of the same length._


We begin by proving the easier part of Theorem 2, namely:


CLAIM. _If a>O is a unit in the ring of integers of_ Q(a), _then the period length for_

_the continued fraction for a n is uniformly bounded, and in fact is <~2 for all large n._


_Proof._ Let us begin with the case of odd powers of a unit a> 1, with a'<0, i.e. a unit

of norm -1. Let us denote by _tn=oln~-(o/)n=WrQ(a)/Q(a n)_ the trace of _a n._ Then for

all odd integers n, the number a n satisfies the relation (an) 2-tna _n-_ 1=0, i.e.

1
_a n = tn -~- --"_
_an_

hence its continued fraction is simply [~], and has period one.

We shall now consider units a n of norm 1, so including also even powers of units of

norm -1. Suppose that a>l, with 0<a'<l, is such a unit, so that _a'=a -1._ Denoting

again by tn the trace of _a n,_ we see that the integral part of a N is tn-1, so we put

_ao(n)=t,,-l._ We have



_(an-ao(n)) -1_ ___ (1- (a')n) -1 =


For sufficiently large n, its integral part is 1.

large n). Then



_1 - a n_ _a n - 1_

(1- (a')n)(1-a n ) tn-2"

So put al (n)=l (at least for sufficiently


```
         \in-2 \ ) n
```

Again for sufficiently large n, the integral part of the above number is tn-2, so put

a2 (n) = tn- 2. Now


_tn--2_ (tn--2) = _tn--2--tnWtn(o/)n-~2--2(a')n_ _:_ l+(o/)2n--2(a')n = 1--(a') n,
**1-(a')n** **1-(a')n**

where we used the equation satisfied by (cd) n to simplify the numerator. Then

an 1
#### **)-1 __**
_(_ **\l_(a,)n** _tn--2_ a2(n = (1-- (o/)n) -1 _tn_2_

and the algorithm ends giving the continued fraction expansion, valid for sufficiently

large n,

a n = [a0(n), a, (n), a2 (n) ] = [tn- 1, 1, tn-2]. []


We now prove our last lemma:


188 P. CORVAJA AND U. ZANNIER


LEMMA 5. _Let_ c~>l _be a real quadratic number, not the square root of a rational_

_number. Let_ a0(n),al(n),.., _be the partial quotients of the continued fraction for an._

_Then either ~ is a Pisot number, or for every i with i~O,_


lim log ai(n) **= 0.** **(3.3)**
rt --+~x) n


_If_ a>l _is the square root of a rational number, then_ (3.3) _holds provided the limit is_

_taken over odd integers n._


_Proof._ We argue by contradiction. Let hEN, h>0, be the minimum index i such

that (3.3) does not hold. Then for a positive real 6 and all n in an infinite set EcN,


_ah(n)_                    - e ~n. (3.4)


Here it is meant that -- contains only odd integers if c~ is the square root of a rational

number.

On the other hand, since (3.3) holds for all _i=l,...,h-1,_ we have, in view of the

recurrence relation (3.2), that the denominators _qh-l(n)_ of



satisfy



_Ph-l(n)_

_qh-_ 1 (n) -- [a0 (n), al (n), ..., _ah-_ 1 (n)]


lim _lOgqh-l(n)=0._

n-+oo /7,



(3.5)



Put e=5/2 log H(c~). By the vanishing of the above limit we have, in particular,


_qh_,(n) 1+~ ~ e ~/2_


for sufficiently large nEE. In view of (3.1) we have, for all such n,


_~n_ _ph-l(n)_ _1_ _1_
_qh-l(n)_ _< qh_l(n)2e 5n_ _< qh_l(n)3+~eSn/2'_


which can be rewritten as


_Ilqh-l(n)o~nll < qh_l(n)-2-eH(o~n) -E._


An application of our main theorem, with u=a n (for nEE), gives the conclusion that for

large n the algebraic number _qh-l(n)a n_ is pseudo-Pisot. Now, taking into account (3.5),

our Lemma 4 implies that (~ is an algebraic integer (it cannot have a vanishing trace,

since then it would be the square root of a rational number, which we excluded). This in


ON THE RATIONAL APPROXIMATIONS TO THE POWERS OF AN ALGEBRAIC NUMBER 189


turn implies that a n is a Pisot number. Since a is a quadratic irrational and an is not

a rational, a itself is a Pisot number. []


We can now finish the proof of Theorem 2. Let a be a real quadratic irrational

number; let us first treat the case when c~ is not the square root of a rational number.

Suppose that for all positive integers n in an infinite set E C N, the period of the continued

fraction of oL n has the same length r. We would like to prove that a is a unit.

Let us first show that, by the above-mentioned facts, we can reduce to the case

where

>1 and a> la'l. (3.6)


In fact, after replacing, if necessary, c~ by • we can suppose that ~>1. Observe now

that if c~=-~ then c~ is the square root of a rational number, which we have excluded.

Thus I~l#la' I (since we cannot have ~=a'). If now ~>la'l, we are done; otherwise
I~'l>a>l; in this case we replace a by +cg, and obtain (3.6) as wanted.

So, from now on, let us suppose that (3.6) holds for a. Then for all _n>~no(o~)_ we

have ~n>(cd)n+2, SO there exists an integer kn such that


a n-kn > 1 and _- 1 < (a n-k n)/<_ 0,


and so c~n-kn is reduced. Then we have for all nE~,


_an-kn=_ _[ao(n),al(n),...,a~_l(n)],_


where a0(n), _..., a~_l (n)_ are positive integers and the period _(ao(n), ...,a~-l(n))_ is the

same as the one for a n (still for n in the infinite set E). Suppose first that a is not

a Pisot number. We would like to derive a contradiction. Our Lemma 5 implies that

all partial quotients _ai(n)_ satisfy (3.3), including _ao(n)=ar(n)._ The algebraic numbers

_an-kn_ and _(a~)n-kn_ satisfy, for nEE, the algebraic equation


_pr-l(n)x+pr-2(n)_
x = [a0(n); _al(n), ..., ar-l(n), x] = qr-l(n)x+qr-2(n)'_


which can also be written as


q~- 1 (n) x 2 + (q~-2 (n) -P~-I (n)) x-p~_2 (n) = 0.


In view of (3.5), the coefficients of this equation have logarithms that are o(n), whence
#### the logarithmic heights of XmO~n--]gn and x':(o/)n-kn are o(n) for nEE. But then we

would have

**log** **n-** **I = o(n),**


190 P. CORVAJA AND U. ZANNIER


which is clearly impossible.

We have then proved that c~ is a Pisot number, so it is an algebraic integer and

satisfies I c~'l< 1. But now the quadratic irrational +l/c~' also satisfies (3.6), so the same

reasoning implies that 1/a', and hence 1/c~, is also an integer. This proves that a is a

unit as wanted.

The method is exactly the same in the second case, when _a= V/--a/b_ is the square

root of a positive rational number _a/b._ Here too, by replacing, if necessary, c~ with l/a,

we reduce to the case a>l. In this case the pre-period has length one, so (a~-kn) -1

is reduced, where kn is the integral part of (~n. Under the hypothesis that the period

length of ol n remains bounded for an infinite set of odd integers, we can still apply our

Lemma 5 and conclude as before.


**Appendix**


In this appendix we show that the word "algebraic" cannot be removed from the state
ment of Theorem 1. A little more precisely, we prove the following statement:

_There exists a real number_ c~>l _such that II(~nll<~2 -n for infinitely many positive_

_integers n, but a d is not a Pisot number for any positive integer d._

Our assertion will follow from a simple construction which we are going to explain.

For a set I of positive real numbers and a positive real t, we put _I t_ := _{xt:x E I }._

We start by choosing an arbitrary sequence {/~n}n~l of real numbers in the interval

[0, �89 we shall then define inductively integers b0, bl, ... and closed intervals _Io,I1, ..._

of positive length and contained in [2, oo). We set /0=[2,3] and bo=l, and having

constructed _In_ and bn we continue as follows. Let bn+l be a positive integer divisible by

n+l and such that I b"+x contains an interval of length larger than 2; such an integer will

certainly exist, since by induction every element of In is ~>2 and since In has positive

length.

Put _Bn=bo ... bn._ Then we choose In+l to be any subinterval of I b"+l of the shape


_In+l_ = [q+/3n+l, _qT/3n+l_ "~-2--B~+1],


where _q=qn_ is an integer. This will be possible since I bn+l has length larger than 2.

Clearly q~>2, so _In+l_ has the required properties.

For nEN, let now Jn denote the closed interval _I~/B"._ Since _In+lCI bn+l,_ we have

Jn+l C Jn for all n, and J0 =I0 = [2, 3]. Hence there exists a E A n~=o _Jn_ such that c~ 7> 2.

Note that _aS"EIn;_ hence we conclude that _for n>~l the fractional part_ {a s"} _of_

_(~Bn lies between/3n and/3n+2 -Bn._


ON THE RATIONAL APPROXIMATIONS TO THE POWERS OF AN ALGEBRAIC NUMBER 191


To obtain our original assertion, we apply this construction by choosing ~n=0 for

even integers n~>l, and fin= 1 5, say, for odd n. We then have in the first place


for all even integers n>~l. This yields the first required property of c~, since Bn--+oc.

Further, suppose that c~ d were a Pisot number for some positive integer d. Then

for some fixed positive A<I we would have _Iladmll<<Am_ for every integer m>l (by a

well-known argument, used also in the previous proofs of this paper). However, this is

not possible, because for odd integers _n>d_ we have that Bn is divisible by d (recall that

bn is divisible by n for n>0), and the fractional part of a B" is between g 1 and g_- 1 _l,~--Bn,
whence the norm IlaB"ll is ~>g. 1

This concludes the argument. It should be noted that the construction may easily be

sharpened; also, Theorem 1 obviously implies that any a likewise obtained is necessarily

transcendental.


References

[CZ] CORVAJA, P. & ZANNIER, U., On the length of the continued fraction for the ratio of two

power sums. To appear in _J. Thdor. Nombres Bordeaux._

[Ma] MAHLER, K., On the fractional parts of the powers of a rational number, II. _Mathematika,_

4 (1957), 122-124.

[Me] MENDES FRANCE, M., Remarks and problems on finite and periodic continued fractions.

_Enseign. Math.,_ 39 (1993), 249-257.
IS] SCHMIDT, W. M., _Diophantine Approximations and Diophantine Equations._ Lecture Notes

in Math., 1467. Springer, Berlin, 1991.



PIETRO CORVAJA
Dipartimento di Matematica e Informatica
UniversitY. di Udine
Via delle Scienze
IT-33100 Udine
Italy
corvaj a@dimi.uniud.it


_Received April 13, 2004_



UMBERTO ZANNIER
Scuola Normale Superiore
Piazza dei Cavalieri, 7
IT-56100 Pisa
Italy
u.zannier@sns.it


