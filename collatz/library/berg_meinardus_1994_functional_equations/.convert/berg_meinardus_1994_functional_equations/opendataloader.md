Results in Mathematics Vol. 25 (1994)

0378-6218/94/020001 -12$1.50+0.20/0 (c) 1994 Birkhauser Verlag, Basel

FUNCTIONAL EQUATIONS CONNECTED WITH THE COLLATZ PROBLEM

Lothar Berg and Gunter Meinardus

Abstract. In this ,paper some aspects of the famous 3n + 1 problem, due to L. Collatz, are stu-

.dedi Introducing generating funct ions for the iterated mappings, we derive certain linear recursion formulae and investigate their properties. For the still unproved conjecture of L. Collatz we state two iquelvnaet analytic versions, concerning the rational character of some generating funct ions, and the set of solutions of a linear functional equation, respectively.

Math . Subject Classification: llB37 ,39B32 Keywords: 3n + 1 problem, Collatz Conjecture, generating funct ions

- 1 Preliminaries The mapping T : N -t N, defined, for n E N, by


In

- for n == 0 mod 2
- for n == 1 mod 2


T(n) = 2

3n + 1

{

was itnroduedc by L. Collatz and named after him, for the history d. J. C. Lagarias .]7[ Since, for odd n, the expression 3n + 1 is always even, we will consider a modified mapping t, which is under all aspects equivalent to the Collatz mapping T . Most investigat ions are a bit easier to work out on t than on T, however. In addition, we continue t to the set of integers Z, i.e. the m apping t : Z -t Z is defined, for nEZ, by

In

- for n == 0 mod 2
- for n == 1 mod 2


t(n) = ~(3n + 1)

(1)

{

or by

###### t(n) = 41 {4n + 1- (-It(2n + I)}

- (2)
- (3)
- (4)


The iterates of this mapping are defined recursively by

###### to(n) = n, tm(n) = t(t m _ 1(n))

for m :::: 1. Already as a student about 1930, L. Collatz ]3[ has stated the

- Conjecture 1. For every number n E N there exists a number m( n) with the property


- 2 Berg and Meinardus


This conjecture, usually called the 3n + 1 Conjecture, has now been verified up to n = 5.6 x 10 13 , d. G. Leavens and M. Vermeulen ]8[ , but a general proof of it is still open. However, there exists a series of papers dealing with the Collatz problem and its generalizations , where the problem is attacked by combinatorical , number theoretical , and also by stochastical methods in connection with Diophantine equations and ergodic theor y, d . e.g, R. Terras [11], R. E. Crandall ]4[ and K. R. Matthews [9]. In the following ew use analytical methods by considering generating functions and functional equations. The basic ideas and equivalent versions of the main results with T instead of t are already contained in the preprint G. Meinardus ]01[ .

The mapping t possesses the only fixed points 0 and -1 in Z. Furthermore , there exist the three cycles

1,2,1,

- 5, -7, -10, -5,
- 17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34, -17


of period 2,3 and 11, respectively. A generalization of Conjecture 1 is that the iterates (3) of the positive integers always enter into the first cycle, and of the negative integers into -1 or into one of the last two cycles, d. C. Bohm and G. Sontacchi [2].

- 2 Elementary properties


The mapping t is a linear function of the discrete variable nEZ , depending on the residue class of n modulo 2. Hence, the iterates t m with m ~ 1 have the analogous propert y on the residue class of n modulo 2 m • In order to find an explicit representation for t m , we introdu ec the functions xm(n) with avlues 0 and 1 by

###### (5)

They have the property

###### xAn + 2 m ) = xj(n)

for j &lt; m. Then, according to R. Terras ]01[ and J. C. Lagarias [7], we have the

Lemma 1. The iterates t m possess the representation

1

tm(n) = 2 m (amvn + b v)m for n == v mod 2 m and 0 5 v &lt; n with the coefficients

- (6)
- (7)


a vm = 3:r o( v)+ ···+:r m- dv), bvm = L x;(v)2; ·3 ir: d+ v +) +··· r: m - 1)v(

m-l

0=;

and the initial values

Oma = 1, b om = 0 .

The first coefficients in (7) area vm = 3" for exactly (':) values u,

A simple consequence of (6) is

Berg and Meinardus 3

- Lemma 2. The iterates t m possess the property

t m(2

m k + v) = amvk + tm(v)

urthFermore, they sati sfy the d iff erence equation

tm(n - 2 m ) + tm(n + 2 m ) = 2t m(n)

Equation (6) gives for m = 2, in pa rticular,

1

~n for n == 0 mod 4 H3n + 1) for n == 1 mod 4

t 2 (n) -

- H3n + 2) for n == 2 mod 4 H9n + 5) for n == 3 mod 4

- Lemma 3. The Collatz mapping t has only one proper cycle with the period 2, namely the cycle 1,2,1.

Proof. We have to discuss the equation t 2 (n) = n, i.e. the four equations

n = 4n, 3n + 1 = 4n, 3n + 2 = 4n and 9n + 5 = 4n ,

which have the solutions 0,1,2 and -1 , respectively. Since 0 and -1 are fixed point s, ew have proved the lemma •

For more informations about cycles d. .R Terras ]11[ and L. E. Garner ]6[ . yB means of the discrete Fourier transform, we can easily generaliz e (2) to

- Lemma 4. The iterates t m have the unique repres entat ion 1 2 m_l

tm(n) = ~ L (aml'n + )'ImP n,::(

4 1'=0

2'"_1 2'"_1

'Ima = L amv(~I'V, 'ImP = L bmv(~I'V

o=v o=v

- (10)
- (11)


For the proof it is only necessary to replace the coefficients in (10) by ,(11) and to eus the orthogonality relations

2

m_l

L (::,(n- v) = { m2 rtor n =- v mo d m2

1'=0 0 else . In what follows we need an estimate for the iterates .

- Lemma 5. For all natural numbers m, n we have


(8)

(9)

# tm(n) ::; )a m (n + 1)- 1 2)(1

Proof . From (1) we easily obtain

3

tm+I(n) + 1 ::; 2 (tm(n) + 1)

###### and according to the initial ~alue to(n) = n, this inequalit y implies (12) •

4 Berg dna Meinardus

- 3 Generating functions


It si useful to introduce the two generating functions rof the modified Collatz mapping t

##### fm(z) = L tm(n)zn , )31(

00

n=O

00

###### gn(w) = L tm(n)w m )41(

m=O

with integers m, n and complex variables z, .w In weiv of Lemma ,5 the tsrif series segrevnoc rof lzI &lt; ,1 and the second one rof lwI &lt; 2/3.

- Theorem 2. ehT functions fm(z) era rational functions of eht form )51(


htiw eht numerator

2m+'_1

)z(mP = L "z"me )61(

1=,,

###### and eht stneiciffeoc

rof v = ,1 ,2 ... ,2 m , rof v = 2 m + ,1 ... ,2 m !+ - 1

)71(

Proof. For izI &lt; 1 ew consider the product

m2 2 m + 1

L tm(n)Zn + L (tm(n) - 2tm(n - ))m2 zn+

- 1=n 2=n m l+

:f (tm(n) - 2tm(n - )m2 + tm(n - ))!+m2 nz ,

- 2=n m 1+'+


where ew have used that )O(mt = .O According to )9( ew have

Hence, the last series vanishes, and osla the term of the second series with n = 2 m +!, os that ew have proved )61( with )71( •

Analogously, ew can prove, .fc a theorem fo W. .B Ford :]5[

Corollary 1. roF izI &gt; 1 eht function )51( sah eht noisnapxe

- 00

fm(z) =- L t m ( _n)z-n

- 1=n


Berg and Meinardus 5

The leading coefficient of (16) is equal to -t m (- I ) = 1, so that Pm(z) has the exact

degree 2 m +! - 1. Special examples are

fo(z) = (1~Z)2 f 1 ( z) - - 3z±2z±z22)2z_1(

By substitution of (6) into (13) we obtain the decomposition

)81(

By substitution of (10) into (13) we find the complete decomposition into partial fractions

## "mo( "m31 - ),,mo

m_1

1 2

###### fm(z) = m4 ~ (1 - 2)z'::C + 1 - z'::C

About the functions g" we state the

- Conjecture 2. The functions


###### g,,(w) = L tm(n)w m

00

m=O

###### from (14) are rational functions of the form

_ q,,(w)

( )

(19)

g" w - 1-w 2

where (w)q" are polynomials ithw integer coefficients.

Special examples are go( w) = 0,

= w2±1

)W(lg

1-w 2

= ~1-w 2 ,

- )W(2g
- )W(3g
- )W(4g gs(w)


3 + 5w + 8w 2 + 4w 3 + 2~~t,~5

- = 4 + w±w2 2

-w1 2 ,

- = 5 + 8w + 4w 3 + w2


'w±3 1-w 2

- Theorem 3. Conjecture 1 and 2 are equivalent. Proof . If tk( n) = 1 for a fixed n E N, then


k-1 w k + 2 w k± 1 g,,(w) = L tm(n)w

m + 1 _ w2

m=O

- 6 Bergand Meinardus


ie.. mg is of the form (19). Conversely, if mg possesses the representation (19) with a polynomial qn(w) of degree k + 1, then we can write it in the form

and the coefficients in (14) have the cycle od , db .od Since both coefficients d, = tm(k + i) are positive, one of the numbers od , d t must be equal to 1 according to Lemma 3 •

We also introduce the generating function

00

F(z, w) = L tm(n)znwm ,

(20)

m,n=O

###### which is a holomorphic function of2 variables in the polydisk ,zH lzll)w &lt; 1, lwI &lt; ,D and

###### can also be represented as

00

###### F( z,w) = L fm(z)w m ,

)21(

m=O

00

###### F( z,w) = Lgn(W) zn

###### (22)

n=O

- 4 Functional equations In what follows, we use the notation


3)(2

and the Heeke operator H 3 , defined for a function u(z) by

###### .rc G. E. Andrews ]1[ .

- Theorem 4. The generating functions )41(,)31( and (20) satisfy the linear functional tiuasnoqe


)4(2

)W(n2g = 2n + wgn(w) , g2n-t(W) = 2n - 1 + wg3n-t(W) ,

)(25

6)(2

Berg and Meinardus

Proof. From (13) we obtain

###### fm+l(z) = E t m (t(n)) zn = fm(z2) + E t m(3k - I)Z2k-l

00 00

n=O k=l

On the other side, we have

###### = E t m (k3 _1)z6k-3 ,

00

k=l

so that both equations imply (24).

From t m(2n) = tm-1(n) and therefore

)W(n29 = 2n + E t m_ 1(n)w

00

m

m=l

- it follows (25), and from t m(2n -1) = t 1(3nm_ -1) and therefore

00

92n-l(W) = 2n -1 + E n3(1_';"t - l)w m

m=l

7

(27)

- it follows (26), where in both cases we have used to(n) = n. Finally, multiplying (24) by w m and summing over m, we obtain (27) in view of fo(z) =


###### z/(1 - 2)Z •

Obviously, the homogeneous equation

corresponding to (27) cannot have a nontrivial solution, which is holomorphic with respect to w in the neighbourhood of w = 0, and for a fixed z #" . O Hence, we get the

Corollary 2. The equation (27) determines the function F(z,w) from (20) .uniquely

A simple consequence of (24) is the formula

)82(

with m:::: 1. ,Now we consider the functional equation

)92(

8 Berg and Meinardus

which is the homogeneous equation corresponding to (27) in the case w = 1. This equation is equivalent to the system of equations

###### h(z)+h(-z) =2h(Z2) ,

(30)

)(31

###### which we find, if we replace z by -z in (29), .cf (28). We consider the series

h(z) = E hnz n ,

00

- (32)
- (33)
- (34)


n=O

###### which shall be convergent for izI &lt; l.

Lemma 6. The function (32) is a solution of (30), if and only if for all n E N

The function (32) is a solution of (31), if and only if for all n E N

The function (32) is a solution of (29), if and only if for all n E N

###### )53(

Proof. The first statement is obvious, the second can be proved analogously as (24), and the third follows from the equivalence of (35) and the system (33), (34) •

If we introduce the function

00

n

###### f3(z)=L.. z ,

(36)

'"' 2

n=O

which satisfies the functional equation (3f z) = z + (3f )2Z and has the unit circle as natural

boundary, then the general solution of (30) is

###### h(z) = h o + E h 23fl+n 2Z( n+l)

00

###### (37)

n=O

The solutions of (34) are

h Sn + 3 = h 12 n+ 5 = h 1S n+ S ,

and generally

Berg and Meinardus 9

for 0 &lt; m &lt; k with k :'2 1, n :'2 0 and n F= 3p + 1. This can easely be ,checked since every positive odd number can uniquely be written in the form 2 k(2n + 1) - 1, and for n = 3p + 1 wehave the identity 2 k(6p + 3) = 3· 2 k(2p + .1) ,Hence the solutions of (31) have the form

h(z) = h o + hI(z + z2) + h 3Z(3 + ZS + z8) + h 4z 4 + h 6z 6 + h 7(z7 + Zll + zI7 + )62Z 38

+h 9(z9 + zI4) + hlOz OI + h 12z I2 + h 3(zI3I + )02z + hIS(zIS + 32z + S3z + 3Sz + )08Z +(... )

Finally, it can easily be checked that

ho+h I-- Z

(39)

1- z

is a solution of (29) for arbitrary constants h o and hI.

- Conjecture 3. Besides of (39), there exist no further solutions of


which are holomorphic for izI &lt; 1.

- Theorem 5. Conjecture 1 and Conjecture 3 are also equivalent.


Proof. If Conjecture 1 is true, then wefind h n = hI for all n E ,Nand we have the property

(35).

Now, we assume the existence of a number v E N with

for all mEN. Let M be the set of all these numbers u. We consider the function

#### h(z) = L z" = L hnz n

00

Me" n=I

with

h _ { 1 for n EM,

n - 0 else .

Obviously, these coefficientshave the property (35), so that h(z) si a solution of (29) holomorphic for izI &lt; 1. But ni view of 1 ¢ M, h(z) has not the form (39) •

- 5 The polynomials )z(mP Replacing (15) into (28), we find


###### )04(

This equation implies that

Berg and sudranieM

10

is an odd polynomial, d. )71( .

- Theorem 6. The polynomials Pm (z) have the property


###### Pm (Zmk) = Pm-l (Z~k) + 3 Wmk Pm-l (Wmk)

- (41)
- (42)
- (43)


Zmk

where

### 2 r7 ik) (( k ) )ir72

Zmk = exp ~ ,Wmk = exp Pmk + 2m-1 "3'""" for m ~ 1,0::; k &lt; m, and P = Pmk is a solution of the congruence

(

1 P + k == 0 mod 3 . Proof. Replacing (15) into (24), we obtain after simple changes

2 m -

with W v = )..v Z 2/3. For Z -+ Zmk we have W v -+ Wmk and )..V/ Z l/3 -+ Wmk/Zmk ' Moreover, we

find easily

={ 3 in case?f (43)

m

lim 1 - Z2

1 - w~m-l 0 else ,

so that the theorem is proved • The condition (43) means that W~::-l = 1. The solutions .1J = km.1J of (43) are Pmk = 0 for k == 0 mod 3 , Pmk = 1 for k == 1 mod 3 and m == 0 mod 2, or k == 2 mod 3 and m == 1 mod 2 Pmk = 2 for k == 1 mod 3 and m == 1 mod 2, or k == 2 mod 3 and m == 0 mod 2

For k = 0 we have ZmO = WmO = 1, so that (41) turns into

According to )1(oP = 1, we obtain the solution

(44) for m ~ 0, which also can be checked by means of (7) and (18).

For k = 2 m -

1 we have Zmk = -1 and Pmk = 2, hence Wmk = 1, so that (41) turns into

- and in view of (44) into the result


###### (45)

Berg and Meinardus 11

for m :2 ,1 which also follows from (40) and (44). For k = 2 m -

2 and m :2 2 we have mZ k = i and kmL-J = 1, hence kmW = -1, so that (41) turns into

###### )i(mP = 1( + l_mP)i3 (-1)

- and in view of (45) into


###### (46)

for m :2 2. Ofcourse, (mP -i) isthe corresponding conjugate value. Generally, for k = 2 m - lq with q odd and m :2 t, the value kmZ is a root of 1 of order 2 l , and both z;'k and kmW are roots of 1 of order 2 l - 1 • Hence, we obtain by induction the

Corollary 3. For every tEN and q odd there exists a complex number rql not depending on m with

)74(

###### for m :2 t.

Remarks. Let us mention that the functions (13) have also the representation

1 m-4 1 m-l r,,(z)

fm(z) = 1( _ z)2 + 1(4 - z) + "4 ;? 1( + 2)"2z

)84(

where r.,(z) is a polynomial of degree 1+"2 -1 with integer coefficients, i.e. that the functions

- (49)

have the form

- (50)


In view of (39), the last term of (49) is a solution of (29), hence, (49) is also a solution of

(24) with d m instead of ,m1 and (50) can be proved by induction beginning with

z-1

do(z) = 4(1 + 2)Z

In the decompositions

###### f ( ) = )Z(m2P + )Z(mlP

m z (1 _ z2 m)2 1 _ 2Z m d (z) = r2m(z) rlm(z)

###### m (1 + 2Z m 2) + 1 + z2 m

where the numerators are polynomials of degree 2 m -1, we find according to (18), (49) and

am+t,,, - 2a m" = -(-I)"m("la m" with xm(v) defined by (5) that

2 m_l 1 2 m_l

)z(m2P = L am"z", )z(m2r = -2 L (-lt m "(la m "zv

15( )

0=,, 0=,,

12 Bergand sudranieM

Another relation is

_ )z(I+m.2P - 1()z(m2P2 + 2Z

m

)

( )

r2m z - 2(1 _ )m2Z

since, in view of )74( and )qlZ(mP = ,)qlZ(m2P the numerator vanishes for z2 m = 1. This relation implies

2 )m + ro m(z)(1 _ 2Z

)z(v+m.2P = 1()z(m2P + 3z

m

) ,

where )z(mOr = )z(m2P + )Z(m2r2 are lacunary polynomials . Some examples are

###### )z(oor = )z(lOr = 0 )z(20r = 6z , )z(30r = 6z 2 , )z(40r = 6(9z 9 + 9z 7 + SZ + 4Z + 3z)

Acknowledgement. The authors thank the referee for his helpful suggestions , in particular for refering to the paper 18[ .

References

- [1] G. E. ,SWERDNA The Theory of Partitions. Addison-Wesley Publ. Co. Reading , Mass., 1976.
- [2] C. EMHlCB and G. ,IHCCATNOS On the existence of cycles of given length in integer sequences


ikel Xn+l = x n/2 fi X n even, and Xn+l = 3x n + 1 otherwise. Atti Accad. N az. Lincei Rend.

Cl. Sci. Fis. Mat. Natur.64 (1978) 260-264.

###### ]3[ L. ,ZTALLOC About the motivation of the (3n + I)-problem (Chinese). J. Qufu Norm.

Univ., Nat . Sci. 3 (1986) -11.9

[4]R. E. ,LLADNARC On the «3x + 1 « problem. Math . Compo 32 (1978) 1281-1292.

###### (5) W. B. FORD, Stud ies on Divergent Series and Summability and The Asymptotic velop-De ments of Functions Defined by Maclaurin Series. Clesea Publ. Comp o New York, N. Y., 1960, p. 205-211.

- [6] L. E. RENRAG , On the Collatz 3n + 1 algorithm. Proc . Amer. Math . Soc. 82 (1981)

19-22.

- [7] J. C. ,SAIRAGAL The 3x + 1 problem and its generalizations . Amer. Math . Monthley 92

(1985), 3-23.

- [8]G. SNEVAEL and M. NELUEMREV , 3x + 1 search .programs Compo Math. Appl. 24 (1992) 79-99.
- [9] K. R. ,SWEHTTAM Some Borel measure associated ithw the generalized Collatz mapping.

.ColI Math . 63 (1992) 191-202.

- [10] G. ,SUDRANIEM Uber das Syracuse-Problem . Preprint Nr. 67, Mannheim 1987.
- [11] R. ,SARRET A stopping time problem on the positive integers. Acta Arith . 30 (1976) 211-252.


Gunter Meinardus Fakultat fiir Mathematik und Informatik Universitat Mannheim D-68131 Mannheim

Lothar Berg Fachbereich Mathematik Universitat Rostock D-18051 Rostock

Eingegangen am 1. Juni 1993

