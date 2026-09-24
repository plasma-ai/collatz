n


An upp er b ound for the G.C.D. of a



n


- and b




- .



Y. Bugeaud P. Corva ja U. Zannier


n



n



It is a known amusing elementary problem to prove that, if a




- divides b




- for every large positive



integer n, then b is a power of a. (Here a; b are integers greater than .)


This is a particular case of the so-called Hadamard Quotient theorem, concerning arbitrary recurrent



n


sequences in place of fa




- g and fb



n


 - g (see [vdP]). The general case was proved by A.J. van der Po orten




[vdP] by quite ingenuous arguments of p-adic nature and rather complicated auxiliary constructions. Nev

ertheless, the simple case under consideration (as well as the cases where the recurrences admit a dominant



n


root), is capable of an elementary solution, obtained after expansion of the fraction (b



n


- )=(a




- ) by



geometric series. Still another solution may b e obtained using ideas from Algebraic Numb er Theory (e.g.,



















j


if b is not of the form a



c



, we may �nd primes p such that =



a


p



= 


b


p



and then it su�ces to take



n = (p - )= to obtain a contradiction).


Anyway, none of these arguments leads to the stronger assertion which results by assuming only that



n



n


- divides b - just for an in�nite set of integers n.



a



Such a theorem was achieved in [CZ, Thm. ], actually in greater generality, by using deep to ols from


Diophantine Approximation.


These assertions may b e considered as \exp onential function" analogues of the well-known fact that if


in�nitely many values f (n) divide g (n), for p olynomials f ; g, then g =f is a p olynomial.


It is the ob ject of the present note to remark that the same techniques enable one to obtain a more



n


explicit result, b ounding the cancellation in the fraction (b




- )=(a



n




- ), which is represented by the G.C.D.



n


of a



n


- and b - . In fact, we shall prove the following



Theorem. Let a; b be multiplicatively independent integers -, and let - - 0. Then, provided n is su�ciently


large, we have



n



n


- ; b




- ) < exp (�n):


(��)n



G:C:D:(a



n



n



The pro of will pro ceed by pro ducing the lower b ound a


which is equivalent to the theorem.



for the denominator of (b


n




- )=(a




- ),



n




- ) - a



Remarks. () As an immediate corollary, one obtains that G:C:D:(a



n


- ; b



for large n, provided b



is not a p ower of a. In fact, if a and b are multiplicative indep endent, then the theorem gives a sharp er b ound;



r s


otherwise one can write a = c ; b = c


n



n



for an integer c - and relatively prime integers r; s, where r - if b is



(r �)n



n


- = (c



(s�)n


- )(c



n


+ : : :+ c



+ ).


r



not a p ower of a. In this case write a




- = (c




- )(c



+ : : :+ c



n n


+ ); b



X







The G.C.D. of the second factors can b e b ounded by a constant indep endent of n since the p olynomials


s



X 


X







n



n


- ; b



n


- ) - c - , and the claim follows since r - .


s



and



are relatively prime. Therefore G.C.D.(a



X 


The numb er = in the exp onent is b est-p ossible, in view of the examples a = c



, b = c



, for - dd s.



() As to lower b ounds, by taking n = p   - , where p is a prime congruent to mo dulo several `   - ,


for ` a prime, we see that our G.C.D. is not O (n). (By quantifying this argument, one actually �nds that


c



the G.C.D. is not even O (n



), no matter c, provided standard conjectures on prime numb ers are true.)



n n


() It seems to us that hardly one can obtain nontrivial estimates of the form G:C:D:(a   - ; b


with - < (valid for all large integers), by purely arithmetical metho ds.


n n




     - n


- ) < a



; bn



, in place of a




- ; b




- , provided



a



() As in [CZ], we may work with more general p ower sums an


admits a dominant root. The conclusion will b e that, unless a



in the ring of p ower sums,



n


for large n we have G.C.D.(a



; b



n



divides bn



, for a c < (dep ending on the data). Also, one can obtain the


n



) < ja



c


j



n



n



n



same estimate of the Theorem for G.C.D.(a




- l ; bn



), by imp osing certain natural necessary conditions on



the data a; l ; b



n.



() Due to the ine�ectivity of the auxiliary results from Diophantine Approximation needed in the pro of



b elow, our metho d do es not allow to compute an integer n0



= n0 (a; b; �) such that our inequality holds for



n - n0



.


Proof of Theorem. We write, for a p ositive integer j,


j n


b



=


j n



cj;n


;


dn



z (n) =




- divides b



n



a









where cj;n



; dn



j


n


are p ositive integers. Since b




- for all p ositive integers j; n, we may cho ose


(��)n


for all n in an in�nite set N of natural



d



to b e the denominator of z



(n).



n



We now assume that - - 0 is given and that d




- a



n


numb ers. We shall eventually derive a contradiction which, as we have observed, will prove the theorem.


Fix an integer h   - 0 and observe the approximation


h



�(h+)n



=



=



X


an


r =0



=



+ O (a



an







n



�n



X


r =



a


j n



r n



):


): ()



a



( - a



)



ar n



For a given p ositive integer j we thus obtain, on multiplying by b










�zj





h


X


(n) 

s=



asn















= O (b



j n



+



j


b


ar



n


)




 - ,


�(h+)n


a



h


X


(


r =



As in [CZ], we shall apply the Schmidt Subspace Theorem, viewing the left side of () as a \small" linear



j n



sn


, =a



. We shall consider several such linear forms, corresp onding to



form in the variables zj (n), b


various values of j .



r n


=a



In detail, we shall apply the following particular case of the Subspace Theorem, which we recall as a


lemma. (For a pro of see [S,].)


                                   


Lemma. Let S be a �nite set of absolute values of Q, including (normalized so that jpj



= p



) and



let N N. For v S, let L ;v



; : : : ; LN ;v



p


be linearly independent linear forms in N variables, with rational


N



coe�cients, and let - - 0. Then the solutions x = (x


N



; : : : ; xN



) Z


��



to the inequality



Y


v S



Y


i=



jLi;v



(x)j



v


N



< (max jxi


.



j)



are contained in �nitely many proper subspaces of Q



Let us �x a second integer k - 0, which will represent the numb er of small linear forms arising from ().


We shall apply the lemma with the following data: �rst, we let S consist of and the prime divisors


N



of ab. Second, we put N = hk + h + k . For convenience we shall denote vectors in Z



by writing



x = (x



; : : : ; xN



) = (z



; : : : ; zk



; y



0



; : : : ; y0h



; : : : ; yk h



):



; : : : ; yk



In this notation, we cho ose linear forms with rational co e�cients as follows. For i = ; : : : ; k, we put



Li; (x) = zi



+ y0 + : : : + y0h




- yi




- : : : - yih ;



while, for (i; v ) f(; ); : : : ; (k ; )g we put



Li;v



(x) = xi



:



Observe that for each v S, the linear forms L ;v


For a given integer n N, we also set


         


; : : : ; Ln;v



are indeed linearly indep endent.







�hn


; : : : ; a




  

; (ba



)



n


)



k


; : : : ; (b



a







n k


) ; : : : ; (b



a



�h



(x)j



x = d



z



(n); : : : ; zk



�n


(n); a



n �h


; : : : ; (ba



:



n



hn


a


N



Q



QN



n


)


jL



Note that x Z



. In order to apply the lemma, we shall estimate the double pro duct



.



i;v



v



v S



i=


We observe at once that for i - k we have



Q


v S



jLi;v



(x)j



v




- d



: in fact, for each i - k, we have



n



that Li;v



(x) equals the co ordinate x



i



, which is of the form d



wi



is an S -unit (actually a pro duct


Q



n



, where wi



of p owers of a and b). The assertion thus follows from the pro duct formula


Q



jwi



j



p



= and from


: ()



jd



j




- jd



j



= dn



.



n



v



n



v S


Therefore we �nd that


N



!



v S


k



(x)j


hn



Y


i=



v


i j



Y


v S



Y


i=



Y


v S



Yk


i=



Y


pjab



jx



jLi;v



(x)j




- d



jLi;v



v



(x)j



�hn



N �k


n


hn



a



N �k


= dn


Q



Yk


i=



jLi;



Further, for i - k we have xi



v


= d



n



z



(n) = c



a



, whence



jxi jp




- a



. Also, in view of (), we



i;n



�n



have, again for i - k, jL


Y


v S



(x)j = O (d



i


in


b



a



pjab


). Plugging these estimates into (), we �nally obtain



i;


YN


i=



n



a



�hk n



n



a



�k n


) = O (d



k


b



k


n



�hk n



): ()



N


n



d



k


b



jLi;v



(x)j



v



n


= O (d



a



N �k


n



Recall that we are assuming n N, i.e. d


N



(��)n


- a . Hence equation () gives, after a few calculations



n



h+k


a



a



�n 


Y


v S



Y


i=



��N



jLi;v



(x)j



v



= O



��


k


b



:



(Note that the implied constants dep end only on a; b; h; k, not on n.) We now cho ose, once and for all, the



h�k



integer k so that �k - . With this choice we have �N - h, whence a


N




- a



. This gives



Y


v S



Y


i=


h



k



n



k n


a



a



�hn



�N �h�k


):



(x)j



k


= O (b



We �nally cho ose the integer h so that a



jLi;v


- b


N



v


k


, thus �nding the estimate


�n



(x)j



Y


v S



a


jL



Y


i=



i;v


n



= O (



): ()


n



v



On the other hand, since in any case dn



< a



, we easily see that max jxi j < A



, where A dep ends on



a; b; h; k, but not on n. By taking - to b e any p ositive numb er < log = log A, we deduce from () that,


provided n N is su�ciently large, we have


N



Y


v S



Y


i=



jLi;v



(x)j



v



��


j)



:



< (max jxi



N



By the lemma we thus see that the vectors x in question lie in �nitely many prop er subspaces of Q



.



Therefore, we may assume that for in�nitely many n N, the corresp onding x lies in the hyp erplane of


P



equation 


Z



+ : : : + �k Zk



+



�i;j



Yi;j



= 0, where the pair (i; j ) runs through f0; : : : ; k g - f ; : : : ; hg and



i;j


where the co e�cients are rational numb ers, not all zero.


Substituting from the de�nition of x, we get the equation



X


+


i;j



b



k n


b


an



= 0; ()








n







i;j



(



i


b


aj



n


)







n


n



+ : : : + �k



a









valid for all integers n in an in�nite set A - Z.


n



Now, we note that the functions n ! a


PD



, n ! b



, for n A, are algebraically indep endent over C:



in



j n



in fact, take a nontrivial equation



i;j =0 �i;j



a



b



= 0, valid for all n A. Since a; b are multiplicatively


i


indep endent, the terms a



b



j



i


are pairwise distinct, whence there exists a unique largest term a



j


b



with nonzero



co e�cient. Letting n ! through the set A, we obtain a contradiction.


In view of this fact, equation () gives an identity in Q(X ; Y ), namely



k



Y



X 







 


Y 

X 


+ : : : + �k



+



X


i;j



�i;j



i


Y


X j



= 0:



We may write this as



f (Y )


X 


+



g (X;Y )


X h



= 0, where f ; g are p olynomials. Therefore X - divides f (Y ) in



Q[X ; Y ], whence f = 0, and so g = 0. This means that all the involved co e�cient vanish, a contradiction.


Remark. A similar pro of gives the same b ound of the Theorem for the quantity



n



m


- ; b




- );



Gn



:= max


m�T n



G:C:D:(a



where T is any �xed p ositive numb er and n is large enough. We very brie�y outline the necessary mo di�ca

tions. As ab ove we arrive at some equation



k m


b 

an 


+



X


i;j







i;j



= 0







m


b 

an 


+ : : : + �k



im


b


aj n



valid for in�nitely many pairs (m; n). Unlike the ab ove pro of, the �nal step (i.e. to derive a contradiction


from the displayed equation) needs nontrivial results from the theory of S -unit equations (results which are


themselves usually derived as consequences of the Subspace Theorem). See [S] for a relevant statement.


References


[CZ] P. Corva ja, U. Zannier  - Diophantine equations with p ower sums and universal Hilb ert sets, Indagationes


Math., ( ), -.


[vdP] A.J. van der Po orten - Some facts that should b e b etter known, esp ecially ab out rational functions, in


Number Theory and Applications (Ban�, AB,  ),  -, Kluwer Acad. Publ., Dordrecht,   .


[vdP] A.J. van der Po orten - Solution de la conjecture de Pisot sur le quotient de Hadamard de deux fractions


rationnelles, C. R. Acad. Sci. Paris, t. 0, S�erie I ( ), -0.


[S] W.M. Schmidt  - Diophantine Approximation, Springer-Verlag LNM,  0.


[S] W.M. Schmidt  - Diophantine Approximations and Diophantine Equations, Springer-Verlag LNM,


 .


Yann Bugeaud Pietro Corva ja


Univ. L. Pasteur, Math�ematiques Dipartimento di Mat. e Inf.


, rue Ren�e Descartes via delle Scienze, 0


0 STRASBOURG CEDEX (FRANCE) 00 UDINE (ITALY)


bugeaud@math.u-strasbg.fr corva ja@dimi.uniud.it


Umb erto Zannier


I.U.A.V.                       - DCA


S. Cro ce,


0 VENEZIA (ITALY)


zannier@iuav.it


