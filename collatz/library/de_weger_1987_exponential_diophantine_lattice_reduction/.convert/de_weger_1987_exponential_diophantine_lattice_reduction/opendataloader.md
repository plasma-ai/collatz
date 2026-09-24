JOURNAL OF NUMBER THEQRY 26, 325-367 (1987)

#### Solving Exponential Diophantine Equations Using Lattice Basis Reduction Algorithms

##### B. M. M. DE WEGER*

Mathematisch Insfiluuz, Rijks Uniuersireit Leiden,

Postbus 9512, 2300 RA Leiden, The Nether1and.s Communicated by M. Waldschmidt

Received June 5, 1986

Let S be the set of all positive integers with prime divisors from a fixed finite set of primes. Algorithms are given for solving the diophantine inequality 0 &lt; x - y &lt; y” in x, y E S for Iixed 6 E (0, 1), and for the diophantine equation x + y = z in x, y, 2 GS. The method is based on multi-dimensional diophantine approximation, in the real and p-adic case, respectively. The main computational tool is the L’-Basis Reduction Algorithm. Elaborate examples are presented. el 1987 Academic Press. Inc

1. INTRODUCTION

In 1981, L. LovQsz invented an algorithm for computing a reduced (i.e., nearly orthogonal) basis of an arbitrary lattice in [w”from a known basis of the lattice. It has a surprisingly good theoretical complexity (polynomial time), and also performs very well in practice. This algorithm, together with an application to the factorization of polynomials, is described in Lenstra et al. [9]. It has several other interesting applications, such as in public-key cryptography (cf. Lagarias and Odlyzko [8]), and in the disproof of the Mertens conjecture (cf. Odlyzko and te Riele [13]). We shall refer to the algorithm as the “L3-Basis Reduction Algorithm,” (L3-BRA).

The L3-BRA can also be used for solving multi-dimensional diophantine approximation problems, as Lenstra et al. already indicated [9, p. 5251. In the present paper it is shown that this enables us to find all solutions of certain exponential diophantine equations and inequalities in a routine

manner. As is well known, many types of diophantine problems are associated to linear forms in logarithms of algebraic numbers (see, e.g., Baker [3, Chap. 41, Shorey and Tijdeman [ 181, Stroeker and Tijdeman [20, pp. 343-3531). Namely, for any large solution of the diophantine problem some linear form in logarithms is extremely close to zero. The Gelfond-Baker method provides effectively computable (and in many cases

* Present address: Department of Applied Mathematics, University of Twente, P.0. Box 217, 7500 AE Enschede, The Netherlands.

325

0022-314X/87 $3.00

CopyrIght ,(‘ 1987 by Academx Press, Inc All nghta of reproductmn m any form reserved

326 B. M. M. DE WEGER explicitly computed) lower bounds for the absolute values of such linear forms. Thus, explicit upper bounds for the solutions of many diophantine problems can be obtained. The bounds that are found in this way are so large that enumeration of the remaining possibilities is practically impossible. However, it is generally assumed that the bounds are far from the actual largest solution. Therefore it is worthwile to search for methods to reduce the found upper bounds.

If the linear form in logarithms under consideration has only two terms, a simple method applies, based on continued fractions. For example, Cijsouw, Korlaar, and Tijdeman (Appendix to Stroeker and Tijdeman [20]) found in this way all solutions of the diophantine inequality

1 p v - q I 1 &lt; p”-x-

(1.1)

for all primes p, q with p &lt; q &lt; 20, and 6 = 4. In Section 4.B we extend this result for many more values of p, q, and 6 = 6.

A natural generalization of (1.1) is the following problem. Let S be the set of all positive integers composed of primes from a fixed finite set {pI ,..., p,}, where t &gt; 2, and let 6 E (0, 1). Then lind all solutions of the diophantine inequality

0 &lt; .Y- 1’ &lt; y’ (1.2)

in x, y E S. Putting X/-V= p;’ . ‘p:‘, the corresponding linear form in logarithms is

/i=.u,logp,+ ..’ +x,logp,.

The continued fraction method applies only for t = 2. For f 2 3, multidimensional continued fraction algorithms are available (cf. Brentjes [S]), but they are not useful for our purposes. In Section 4.C we shall show that the L3-BRA leads to substantial improvements of the upper bounds for (1.2). Usually the new bound is of the size of the logarithm of the initial bound. For t = 6, {p, ,..., p6} = { 2, 3, 5, 7, 11, 13 &gt;, 6 = 4, we show in detail how (1.2) can be solved completely with this method. If the linear form is inhomogeneous of the form

/l=x,logcr, + .‘. +x,loga,+loga,+,,

it can of course be made homogeneous by introducing the variable x,+ i as coefficient of the last term. We may then solve this (n + 1)-dimensional approximation problem, and select all solutions with x,+ , = 1. There is, however, a different approach, which may ,be faster. See Baker and Davenport [4] for n = 2, and Ellison [6 3 for n &gt; 2. It is then needed to find good simultaneous approximations pi/q to log a,/log a, (i = l,..., n - 1). Lenstra

DIOPHANTINE EQUATIONS 321

et al. [9, p. 5251 have indicated how the L3-BRA can be used to find such approximations. We do not work this out in the present paper.

Up to now we have only considered real linear forms in logarithms. There is a p-adic counterpart of the Gelfond-Baker theory, which provides lower bounds for the p-adic values of linear forms in p-adic logarithms of algebraic numbers. It is therefore a natural problem to devise p-adic analogues of the diophantine approximation methods sketched above. The simplest case is that of an inhomogeneous form with only one variable, such as

A =x log, a, + log, c(2.

Then it suffices to compute the p-adic expansion of log, aJog, a, far enough. See Wagstaff [21], Petho and de Weger [14], and de Weger [24].

In the case of a form with two terms, such as /1=x,log,a,+x,log,cr,

a practical p-adic analogue of the real continued fraction algorithm is needed. Such an algorithm was first formulated by Mahler [ 11, Chap. 41.

- A similar algorithm has been studied by de Weger [23] in the context of p-adic approximation lattices. See Agrawal et al. [ 1] for an application to a Thue-Mahler equation. We shall show in Section 5.C how to solve


p-y + pi? = )$lp’;’ (1.3

for fixed pr , p2, pj, w using this algorithm. A natural generalization of (1.3 is the diophantine equation

#### x+y=z (1.4)

in x, y, z E S, with S as above. We may assume gcd(x, y, z) = 1. Put p = pr, and suppose p 1z. Then p i xy. Put x/y = p-T’*. .pf?j. Then we have the p-adic linear form in logarithms

n =x1 log/$, + ... S-X,-I 10$&amp;p,-,.

The concept of approximation lattices of p-adic numbers, as introduced in [23], can be generalized to the multi-dimensional case, as we shall see in Section 5.B. Then we can apply the L3-BRA. In Section 5.D we show how this can be used to solve (1.4) explicitly. We give details for t = 6, {pl ,..., p6} = (2, 3, 5, 7, 11, 13). This generalizes the results of Alex [2],

who gave a complete solution of (1.4) for t = 4, {pl ,..., p4} = (2, 3, 5, 7) by elementary arguments. The case where z has only one prime divisor was treated by Rumsey and Posner [16], also by elementary means.

Many diophantine equations, such as the Thue equation, the Thue-

328 B.M.M.DE WISER

Mahler equation, the hyperelliptic equation and the Mordell equation, lead to linear forms in logarithms similar to those described above. These equations differ from our examples (1.2) and (1.4) in that the path from the equation to the linear form in logarithms is not as straightforward; it leads through some algebraic number theory. This clearly does not affect the applicability of our approximation methods for reducing upper bounds, since they are based only on the linear forms themselves.

2. BOUNDS FOR LINEAR FORMS IN LOGARITHMS

In this section we quote the results that we use from the theory of linear forms in logarithms. We do not quote the theorems in full generality, since we apply them only for logarithms of rational integers, and for rational coefficients. The results provide lower bounds for linear forms in logarithms in the real and p-adic cases. We chose results that give completely explicit constants and lead to convenient upper bounds for the solutions of the diophantine problems we want to solve. We stress that our methods for reducing these bounds are in principle independent of the size of the bounds.

Let p, ,..., pI1 (n &gt; 2) be rational integers such that 2 &lt;p, &lt; .. &lt;p,,, and [Q(p;l’,..., pf,“): Q] = 2”. Let b ,,..., h,,eZ’, and put B=max, SiG,l IhJ. In the real case we have the following result.

LEMMA 2.1. (Waldschmidt). Let

n =h, logp, + .” +h,,logp,, he nonzero. Put

V, = max( 1, logpi) (i= l)..., n), Q= V, ... V,,,

c,=2 “I + 26n’7+ 4!2 log( e V,, , ), c, = c, log(e v,, ). Then

IAl &gt;exp(-(C, log B+C,)j..

This lemma was proved by Waldschmidt [22]. In the case n = 2 a sharper bound was given by Mignotte and Waldschmidt [ 121. In the p-adic case we have the following result:

LEMMA 2.2. (van der Poorten). Let p be a prime with p i pi (i = l,..., n). Let

A =h, log,p, + ... +h,log,p,,

DIOPHANTINE EQUATIONS 329 be nonzero. Choose p, ti with 2/(n + 1) d p 6 2, 0 &lt; K &lt; p/2. Put

Vi = max(e, log pi) (i= l,..., n), Q= If,*.. v,, G = P(P-1)

if p=2,3 -1 if p&gt;,5,

P

b

&amp;=@--)/(I +K)(l +p)(n+l), ~=max{(~6n)‘~+““““+“, (@)(‘+V’)(“+‘), 161’“},

C,=4(n+ 1) cn+“k(l+~‘l(Gp/logp) Q.

Then B &lt; I, OY

ord,( /i ) &lt; C,(log B)‘.

This lemma follows from the proof of Theorem 2 of van der Poorten [IS]. Note that we omitted the factor n(2D2)“+ I, since D = 1; cf. van der Poorten [ 15, p. 351. To save computation time we may choose p, K as a function of n such that C3 is minimal, for van der Poorten’s estimate (16(n + l))“(“+‘) for 4(n + l)(ncl’k(‘+V) (with p = 2, K = +) is rather crude. Note that for n = 2 a sharper bound was by Schinzel [ 171. It is expected that the constant C3 of Lemma 2.2 can be sharpened considerably (van der Poorten, private communication).*

We also need the following simple lemma. For its proof, see Petho and de Weger [14, Lemma 2.23.

LEMMA 2.3. Let a&gt; 0, h &gt; 1, b &gt; (e’/h)“, and let x E R satisfv

.Y6 a + b(log x)“. Then

x &lt; (2a”” + 2b’lh log(hhb))h.

3. THE L3-B~srs REDUCTION ALGORITHM

In this section we describe how we use the L3-BRA. All lattices that appear in this paper are integral lattices, that is, sublattices of Z”. In the algorithm as stated in [9, Fig. 1, p. 5211, non-integral rationals may occur, even if the input consists of rational integers only. We now describe a

variant of the L3-BRA in which only integers occur. This has the advantage of avoiding rounding-off errors.

Let Tc Z” be a lattice with basis vectors b, ,..., b,. Define b:, pu, di as in [9], (1.2), (1.3), (1.24), respectively. The di can be used as denominators

* Note added in proof. Recently, K. R. Yu has obtained such an improvement, to be published in the Proceedings of the 1986 Durham Conference. His results lead (in Section 5) to bounds less than the square root of the bounds we derived using Lemma 2.2.

330 B. M. M. DE WEGER for all numbers that appear in the original algorithm [9, p. 523). Thus, put for all relevant i, j,

(3.1 1 (3.2)

They are integral, by [9], (1.2X), (1.29). Note that, with Bi= lb,Fj2. d, = di , Bi. (3.3)

We can now rewrite the L3-BRA in terms of ci, d,, i.,,j instead of b,?, Bi, pi.,, thus eliminating all non-integral rationals. We give this variant of the algorithm in Table 1. All the lines in this variant are evident from applying

TABLE I Variant of the LA-Basis Reduction Algorithm

d,:= I:

c,:= b. A., := ;i,, c,);

fOfj= I,..., i- 1; for i== I, .__, n;

(A)

c, := (d/c,-A,,c,)/d,-,

4:= (%C;)ld,. , k:= 2; /

(1) perform (*) for /=&amp;I; if 4dke2dk &lt;3a;-, -4;1;,,_ ,, go to (2); perform (*) for I = k - 2,.... 1; if k = n, terminate; k:= k+I; go to ( 1 L

(Cl 4-l := (dk-zdk+~:.lr-,)/d~.l; ifkz2, then k:= k-l; go to (1);

(*) if 2 I&amp;,,( &gt; d,, then r := integer nearest to &amp;Jd,; b, := be-rb,; uk := u,-rru,; A,, := &amp;,-rA,,, for j= l,..., I- 1; A,,, : = &amp;, - rd,.

(3.1), (3.2), and (3.3) to the corresponding lines in the original algorithm, except the lines (A), (B), and (C), which will be explained below.

We added a few lines to the algorithm, in order to compute the matrix of the transformation from the initial to the reduced basis. Let C be the matrix with column vectors b,,..., b,, (we say: the matrix associated to the basis b, ,..., b,), and let B be the matrix associated to the reduced basis computed by the algorithm. Then we define this transformation matrix Y by B = CV. More generally, let U be the matrix of a transformation from some C, to C, so C = C,,U. Denote the column vectors of U by u, ,..., II,,. All manipulations in the algorithm done on b, ,..., b, are also done on UI ,**-,u,. Then the algorithm gives as output matrices B and u’, such that

- B is associated to a reduced basis, B = CV, and u’ = UV. (Note that V is not computed explicitly). Hence B = CU-’ U’ = Co U’, so u’ is the matrix of the transformation from C, to B. In particular, if U = I, then C = Co and U’= v.


We now explain lines (A), (B), and (C). (A) From [IS], (1.2) it follows that

Define for j=O, l,.,., i- 1,

ci(j)=djbi- .f $f&amp; &amp;k~k.

k=l k-1 k

Then c,(O) = bi, and cj( i - 1) = ci. The ci( j) is exactly the vector computed in (A) at the jth step, since

tdjc,(j- l)FA,jcJ)ldj- I

J-1 zdjb,- C A AikCk-A n;,.jCj=ci(j).

k=l dk-,dk ’ J-1 I

This explains the recursive formula in line (A). It remains to show that the occurring vectors q(j) are integral. This follows from

d, i -!k=l h-,4 Ai,kCk=dj k=li P;,kbk*,

which is integral by [9, p. 523, 1. 111.

(B), (C) Note that the third and fourth line, starting from label (2), in the original algorithm are independent of the first, second, and fifth line. Thus a permutation of these lines is allowed. We rewrite the first, second,

641126/3-l

332 13. M. M. DE WEGER

and fifth line as follows, where we indicate variables that have been changed by a prime,

B; - 1 := B, + ,L&amp; ~, B, , ; (3.4) B;:= B,m,B,/B;p,; (3.5) /L;,~-, := p+,Bk-,IB;. -1: (3.6)

(3.7) for i = k + l,..., n.

i4.k - I := &amp;k-l~,.k-l+(l -pk.k I&amp;k~I)/h,k;

p1.k : = pLi,k - I - pk,k Ipi.k (3.8)

1

The d, remain unchanged for i = 0, l,..., k - 2, and by (3.5) also for i = k. Now, (3.4) is equivalent to

d;-, dk A:,-, h-1 d, &gt;=clfi+K d,mz’

(3.9)

which explains (C). From (3.6) we find

.I

lb,,A==---I j.h.k I 4 , 4 2 4 I 4 I dk 7 d;. , ’

hence &amp;.&amp; , remains unchanged. From (3.7) we obtain

~, d;, _ , and using (3.9)

whence, by multiplying by d,

dk , 3.i.k- , = &amp;.A-

= &amp;,k

Finally, from (3.8) we see

and (B) follows.

In our applications we often have a lattice r, of which a basis is given such that the associated matrix, A say, has the special form

1

0 Acoy ,

t8, ... 8,1

where the 13,are large integers (they may have several hundreds of digits). We can compute a reduced basis of this lattice directly, using the matrix A itself as input for the L3-BRA. But it may save time and space to split up the computation into several steps with increasing accuracy, as follows.

Let k be a natural number (the number of steps), and let 1 be a natural number such that the fIi have about kl (decimal) digits. For i= l,..., n, j = I,..., k, put

and define $I” by

fl(.i+l)=I 1O’Q!jJ+$)jJ.I

Thus, the +I” are blocks of 1 consecutive digits of Oi. Define for the relevant j,

1 E= 0’

i

Then it follows at once that

Ai+, = EA, + Yj.

Note that A, = A, since elk’ = Bi. Put UO = Z, C, = A,. For some j 2 1 let C, and U,- , be known matrices. Then we apply the L3-BRA to C= C,, Ii = U, _, . We thus find matrices B, and U, such that

Bj= CjU,:‘, U,.

Now put

cI+1 = EBj+ !P,Uj.

By induction the matrices B,, C,, and U, are well defined for j= l,..., k. Note that

334 R. M. M. DE WEGER

so the C,U, I, satisfy the same recursive relation as the A,. Since

- C, U;’ = A,, we have C,U, !, = A, for all j. Hence Bi= C,lJmml, U,= A,U,.


and it follows that B, and A, are associated to bases of the same lattice, which is ZY Moreover, since B, is output of the L3-BRA. it is associated to a reduced basis of f.

Let us now analyse the computation time. For a matrix A4 we denote by L(M) the maximal number of (decimal) digits of its entries. If the L3-BRA

is applied to a matrix C, with as output a matrix B, then according to the experiences of Lenstra, Odlyzko (cf. Lenstra [ 10, p. 71) and ourselves, the computation time is proportional to L(C)3 in practice. Since B is associated to a reduced basis, we have

L(B) ‘v ‘Olog(det(r))/n.

In our situation, L(A,) 2: fj, L( Y,) N 1, and since det(Bj) = det(A,) = Bi”, we have L(B,) 2: lj/n. Put B,= (b$j’), U, = (u:,i’). Then by B,= A,U, and the special shape of A, we have b,,,(j) = ~fjh) for i = l,..., n - 1, h = I,..., n, and

It follows that L( U,) N L(B,). So

Instead of applying the L3-BRA once with A as input, we apply it k times, with Cl,..., C, as input. Thus we reduce the computation time by a factor

For k between 2.5n and 3n this expression is maximal, about 0.4n2. So the reduction in computation time is considerable. The storage space that is required is also reduced, since the largest numbers that appear in the input

have I( 1 + ((k - 1)/n)) digits.

We use the L3-BRA for finding a lower bound for the length of the nonzero vectors of a lattice f. Let 1.1 denote the euclidean length on [w”. Put

Then the following inequality holds (cf. [9, (l.ll)]).

DIOPHANTINE EQUATIONS 335 LEMMA 3.1. (Lenstra et al.). Let b, ,..., b, be a reduced basis of the

lattice IY Then

l(f)&gt;,2- (n-l)/2 (b,l,

In some applications we want to compute all vectors in a lattice with length bounded by a given constant. To do this we employ a recent algorithm of Fincke and Pohst [7], in combination with the L3-BRA.

4. A DIOPHANTINE INEQUALITY

Let p, &lt; . . . &lt;pr be prime numbers, where t &gt; 2. Let S be the set of all positive integers composed of these primes only, so

S= {p;1...p.$x,~Z, x,20 for i= l,..., t}. Let 0 &lt; 6 &lt; 1 be a fixed real number. We study the diophantine inequality O&lt;x-y&lt;yb (4.1)

in x, y E S. For a solution x, y of (4.1), the finitely many z E N for which zx, zy is also a solution of (4.1) can be found without any difficulty. Therefore we may assume that (x, y) = 1. Put

Tijdeman showed that there exists a computable number c, depending on p, only, such that for all x, y E S with x &gt; y 2 3,

x - y ’ Yl(h2 Y1’

(cf. Shorey and Tijdeman [ 18, Theorem 1.11). Thus, for any solution of (4.1) a bound for X can be computed, and we do so in Section 4.A. In Sections 4.B and 4.C we show how to reduce such an upper bound, in the cases t = 2 and t 2 3 respectively.

- 4.A. Upper Bounds THEOREM 4.1. In the above notation, put


C4- -29”“t’14max(1, &amp;) logp,~~~logp,log(elogp,~,)/(1-6), C5 = 2 log 2/logp, + 2C, log(eC, logp,).

Then the solutionsof (4.1) satisfy X&lt; C,.

336 H. M. M. IX WFGER

Ptmji If y 6 $Y, then ~1”&gt; .Y-J&gt; 3~: which contradicts j’ 3 1. So J &gt; 4.~. Put n = log(.u/jl), then

O&lt;A&lt;X/J’- 1 &lt;F ” ,$‘&lt;($r) ” ‘)‘. (4.2) By s = max( .q y ) 2 p.Fqwe obtain

()&lt;A &lt;21- ?)-(I -iiM, (4.3 1

We apply Lemma 2.1 to A, with n = t, q= 2. Since p, 2 3 we have Vi = log pi for i 3 2. Thus

n&gt;exp{-(logX+log(elogp,))C,(l-J)logp,}.

Combining this with (4.3) we find X~C,log(elogp,)+log2/logp,+CC,logX. The result now follows from Lemma 2.3, since C, &gt; e2. 1

EXAMPLES. With t=2, 2&lt;p,,&lt;199 and S=$, we have C,&lt;2.3Ox 10” and C,&lt;1.97x 1019. With t=6, 2&lt;p,&lt;l3 and S=+ we find C, &lt; 8.37 x 1O33and C, &lt; 1.35 x 1036.

- 4.B. The Caset = 2


In this section we work out the example t = 2, 2 &lt;pi &lt; 199 and 6 = &amp;. We find all solutions of (4.1) with these parameters, thus extending a result of Cijsouw, Korlaar, and Tijdeman (Appendix to Stroeker and Tijdeman [20]). We write

n=Ix,logP,-.Glogp,l,

where x1, x2 are both positive integers. We assume that

p;&gt; 1025, (4.4)

since it is easy to find the remaining solutions. Let logp,/logp, have the simple continued fraction expansion

logp,/logpz = 10; a,, az,...l, and let the converge&amp; ~,,/q,, be defined by

r -,---1 3 ro- 0, r”=a,r,-, +r,-,, 4-1 =o, qo= 1, qn=anqn-l+qn-2 (n = 1,2,...).

DIOPHANTINE EQUATIONS 337

It is well known that r/q is a convergent of a real number CIif la - rlql &lt; 1/2q2, and that a11convergents r,/q,, of a = [ao; a,, a,,...] satisfy MatI + 1 + 2) qt,&lt; )a- r,/qnl -c l/a,+ lqz. (4.5) We may assume that (x,, x2) = i. We now have the following criteria.

LEMMA 4.2. Assume(4.4).

- (a) If (4.3) holds for some x1,x2, then x2=rk, x,=qk for some

k 6 92, and

a,+,+2&gt;py”--. 1 l%P* qk 2l”O

- (b) If for somek


1 l%P, ak+, &gt;pq’/” - -

2’/10 ’

qk

then (4.3) holdsfor x2 = rk, xl = qk.

Proof: First we show that x, &gt; x2, hence X= x, . Namely, if x, &lt; x2, then

A =xzlogp,-x, logp,&gt;X(logp,-logp,)~Xlog~&gt;O.OIO1 x.

From (4.3) and (4.4) we infer 0.0101 d 0.0101 x&lt; A &lt; 2”‘010-5’2 &lt; 0.0034, which is contradictory. Next we prove that

p;y”O&gt; 3.1 x. (4.6)

Namely, suppose the contrary. Then 2x”o&lt; 3.1 X, and it follows that X &lt; 80. This contradicts 3.1 X2 pF”O&gt; 105’*. Now, (4.3) is equivalent to

(4.7)

TABLE II (Theorem 4.3a)

2

2

2

2

2

4

9

P;’ PZ .x2

:

19

3

5

3

11

13

83

83

89

193

43

71

59

11

83

149

157

197

197

199

163

173

181

:

t7’

::

::

i;

:z

1:;

125

128

128

512

256

343

- 2 38418 57910 15625
- 3 93737 63856 99289


2187

2187

j2

11 39889 51853 73143

11 69414 60928 34141

11 92092 89550 78125

- 11 92092 89550 78125
- 12 20050 97657 05829


21 91462 44320 20321

45 94972 98635 72161

59 60464 47753 90625

177 91762 17794 60413

353 81478 32054 69041

504 03636 19364 67383

- 504 03636 19364 67383
- 505 44702 84992 93771


2 25179 98136 85248

2 25179 98136 85248

- 1 62841 35979 10449
- 2 21331 49190 66161


32768

2197

6859

9 90457 80329 05937

1 12589 99068 42624

29791

627 48517

9

- 11
- 12


17

23

23

;:

::

::

### ti

3

2

2

1

2

2

5

11

5

11

13

19

13

17

29

23

31

:

6:

Pl

:;

::

2

1

53 1

123

587

L5 49673

63325

5 07282

### Fl

### 1;

::

### ;

14

14

11

12

9

11

10

10

14

10

10

22

;

2:

2

;:

f;

::

### 1::

### 1:;

3

71

89

17

4”:

199

181

107

199

127

101

29

191

199

151

181

41

181

163

191

199

558 54586 40832 84007 41

59505 44702 84992 93771

505 44702 84992 93771 23

I

9:

;:

::

1::

1:;

63382 53001 14114 70074 83516 02688

587 44031 06360 42001 88795 53643

2 25393 40290 69225 80878 63249

1 21375 11914 21716 63622 74241

98497 32675 80761 10947 11841

32199 05755 81317 97268 37607

21536 93963 07555 77663 10747

9 31322 57461 54785 15625

94 44132 96573 92904 27392

4 91258 90425 67261 54641

3 39456 73899 22223 14849

2472 15921 50840 12303

15 50293 28026 62396 21526 95351 05521

5 07060 24009 12917 60598 68128 21504

123 79400 39285 38027 48991 24224

1 93832 45667 68001 98967 96723

1 93428 13113 83406 67952 98816

1 93428 13113 83406 67952 98816

14257 60886 84617 89454 47841

2470 64529 07345 03927 04413

2392 99329 23061 75295 90083

379 29227 19491 55588 02161

377 78931 86295 71617 09568

377 78931 86295 71617 09568

54 80386 85778 48021 85939

61 32610 41568 09986 48961

2 95147 90517 93528 25856

1 09418 98913 15123 59209

73786 91629 48382 06464

36893 48814 74191 03232

36472 99637 71707 86403

9223 37203 68547 75808

8650 41591 93813 37933

1822 83780 45517 61449

1152 92150 46068 46976

799 00668 57828 84121

799 00668 57828 84121

::15

;::60

:i90

:‘4

iJ;

# 2:

:z

fii

# :;

::

::

11

17

16

17

10

66

68

30

21

84

84

102

28

65

42

1’:

2

535

7

1;

13

2

2

2

2

2

3

2

2

13

;

:

:

:

i;

2

113

41

:

4:

::

1x

TABLE III (Theorem 4.3b)

.x2PI x 1 P;’ P2

32

32

128

128

216

256

343

512

1%

1024

1296

1728

2187

2187

2197

2;

8 29350 94674 71872

21 93695 06403 77856

21 93695 06403 77856

4 11724 81694 15651

2048

11 92092 89550 78125

18 01439 85094 81984

21 91462 44320 20321

36 02879 70189 63968

3 65615 84400 62976

2 25179 98136 85248

1 94619 50683 59315

I 52168 11431 69024

1 12589 99068 42624

I 12589 99068 42624

2 19936

50625

1oOOOOOOoOOoooOOO

### :“o

3

7

1

8

- 9
- 10


4

11

15

23

54

21

55

::

20

;:

1:

:

:

:

::

;:

- 17 171
- 18 25259


171

::, 171

:: 10

21 22

::,

10

13

12

13

13

28

::

::

:i

9 31322 57461 54785 15625

155 56809 55578 12224

25251 16829 40423 48861 69433 59375

171 90707 99748 42259 10286 58176

171 90707 99748 42259 10286 58176

10 83470 59433 88372 20418 30251

- 1 93428 13113 83406 67952 98816
- 2 25393 40290 69225 80878 63249


32199 05755 81317 97268 37607

19784 19655 66031 35891 23979

188 89465 93147 85808 54784

41 39545 12236 93847 65625

54 80386 85778 48021 85939

94 44732 96573 92904 27392

2 95147 90517 93528 25856

6568 40835 57128 90625

6568 40835 57128 90625

2481 15287 32037 36576

42 05298 34622 57059

- 50 03154 50989 99707
- 51 18589 30140 90757


- 95 42895 66616 82176
- 96 54915 73730 46875


505 44702 84992 93771

558 54586 40832 84007

789 73022 30536 02816

799 00668 57828 84121

171 61558 31334 58634 29238 95201

22 95856 92886 98149 54822 20544

3325 25673 00796 50878 90625

2392 99329 23061 75295 90083

377 78931 86295 71617 09568

131 07200 00000 00000 00000

61 40942 21446 48154 97216

6 72749 99493 25600 09201

2 43569 22421 60813 05397

36893 48814 74191 03232

6502 11142 24979 47648

789 73022 30536 02816

15

12

11

14

17

17

3”:

49

20

23 20

15 25

: 3’:

::

::

:;

;:

;i

19

- 3


19

52

35

20

1:

3:

3:

!

342 B. M. M. DE WEGER It follows from (4.6) that

hence .X,/X is a convergent of log p,/log p2, say .x2= rk, X = qk. Since qk is at least the (k + 1)th Fibonacci number, and by XC 1.97 x lOI (from the examples at the end of Sect. 4.A), we obtain k d 92. The lemma now follows from (4.5) and (4.7). 1

To solve (4.1) we computed the continued fraction expansions and the convergents of logp,/logpz exactly, up to the index n such that q, ~ , &lt; 1.97 x lOI &lt; q,!. Lemma 4.2 guarantees that n 6 93. Doing so, we obtained the result,

THEOREM 4.3. (a) The diophantine inequality

(4.8 1

with p,, p2 primes suchthat p, &lt;p: &lt; 200, and x ,, .x,EZ, x,22, .x,&gt;2, andeither S=J or 6 = 6 and min(p-;I, p-z’)&gt; lOI (4.9)

hasonly the 77 solutions listed in TableII.

(b) The diophantine inequality (4.8) with p,, pz non-powerssuchthat 2 &lt;p, &lt;p2 &lt; 50 and conditions (4.9), has on1.vthe 74 solutions listed in Table III.

In Tables II and III, the column “delta” gives the real number with 1~;’ -p’;21 = min(p.;l, ~;z)~~“~.Note that in Theorem 4.3 we do not demand (xi, x2) = 1. The numerous solutions of (4.8) with 6 = &amp; and min(p.;‘, p?) &lt; lOI can be found without much effort. The computations for the proof of the theorem took 35 sec. We computed approximations of log pi by writing it as a suitable linear combination of numbers of the form log( 1 + x) for small x, and evaluating log( 1 + X) by a Taylor series, taking care to avoid mistakes by rounding-off procedures. Thus we computed explicit rational numbers 8,, 0, with

8, &lt;logp,/logp,&lt;e,&lt;e, +E

for a small enough E. Then as far as the partial quotients of the continued fraction expansions of 8, and l32 coincide, they coincide with the partial quotients aj of log p, /logp,. It appeared to be sufficient to take E= lOPso.

DIOPHANTINE EQUATIONS 343 Note that Lemma 4.2. does not yield a decision if

1 hP2 --&lt;ak+,+2. qk 2l”O

ak + 1&lt; pft”’

Since this gap is relatively small, this situation is unlikely to occur. We met only one such a coincidence, namely for p, = 15, p2 = 23. Here, log15/log23=[0;1,6,2,1,51,... 1, so that a,=51, r,=19, q4=22, and 1522”o &amp; log 19/2 “‘O = 51.4... E [Sl, 53). We have further /1 = 0.002714... &lt;

0002771- = 2’/‘015-22/‘o so (4.3) holds. But (4.1) does not hold, since ldg(1522~2319)/10g(2319j=0.9008... . This example illustrates that (4.3) is weaker than (4.1). Therefore all found solutions of (4.3) have been checked

for (4.1) as well.

- 4.C. The Case t &gt; 3


In this section we show how the L3-BRA can be used to reduce an upper bound for the solutions of (4.1) in the multi-dimensional case. This will enable us to find all solutions of (4.1) for given t &gt;, 3, pl,..., pr and 6.

Let s, v be a solution of (4.1). Put xi = ord,(x/y) (i = l,..., t), and X=max , &lt;, &lt;, IxJ. Let C be an upper bound for X, for example, C = C, (cf. Theorem 4.1). Choose a positive constants y E Z, Co E R, and put

ei = CYCOlog Pi1 (i = l,..., t). (4.10) Consider the lattice Tc Z’, generated by the column vectors of the matrix

Y 0 A= 0 '..

Y 8, ... 8,

i i

Put Ib=x,e, + ... +x,0,. Then

With this notation we have the following useful lemma. LEMMA 4.4. Suppose that for a solution of (4.1)

### 14’ c lx,1

(4.11)

i=l

344 U.M.M.DEWEGER

COROLLARY 4.5. Let X0 he u positiw number such that

I(f)3(4r’+(t- l);s’)‘?X,,. (4.13)

Then (4.1) hasno solutions with for i = l,..., t,

10g(2’-“yC,/t&amp;)/(1-6)10gp,~ Ix,/ &lt;X”. (4.14) 14.4. Put A = log(x/y) = XI= 1 x, log pi. Then

Proof of Lemma

/A-yC,A

I = i .~,(CK, log P,l - YC” l%P;) 6 .i I-y,/9

,= I ,=I

whence, by (4.11),

IAl2 /;I/- i l-K,\ (

YC,)&gt;O. r-1

- By (4.2) we infer

XC2 JAI- “{’ 6)&lt; (21 fiyco/( 11,-i, ,uK,l))‘i” --n’.

Now (4.12) follows, since pj’gl6 max(x, y) =x. 1

Proof of Corollary 4.5. By x # y we have y # 0. Suppose that Ix,/ d X0 for all i. Then

l(lJ26 Iy12=y2 ‘x’ ~2 + i,’ &lt; (t - 1) ?‘Xi + A’. i= I

- By (4.3) it follows that A’&gt;l(f)‘-(t- 1)y2i@4t2X&amp;


and we infer

IA/- f, /xi~~2tXo-tX*=tXo.

i= 1

##### Now apply Lemma 4.4, and the result follows at once. 1

DIOPHANTINE EQUATIONS 345

We use the corollary to reduce the upper bound C for X as follows. Choose C,, somewhat larger than (tC)‘. The parameter y is used to keep the “rounding-off error” lyCO log pi - oil relatively small. (If C,, is large, then this error is already so small compared to C, that it is safe to take y = 1.) The ei are integers, and are computed exactly. By the L3-BRA we can compute a lower bound for l(r) (cf. Lemma 3.1). We may expect that this bound is of size (det(T)) ‘I’, which is about ytC. Thus we may expect that (4.13) holds with X0= C. Otherwise we may try some larger C,. If (4.13) holds, then (4.14) gives bounds for Jxil, and thus for X, of size log(C,/C), which is of size log C. Hence the reduction of the upper bound is considerable indeed. Lemma 4.4 is more precise than its corollary, and therefore more suitable for reducing a small bound C.

We now proceed with an elaborate example. Let t = 6, p, ,...,p6 = 2,..., 13, and 6 = I. By the example at the end of Section 4.A, we know that X&lt; C for C = 1.35 x 1036. We take C, = 10Z4’, y = 1. The values of the Bi were computed exactly. We applied the L3-BRA to the corresponding lattice I-,, and found a reduced basis c, ,..., c6 with (c, 1&gt; 9.40 x 1039. So Lemma 3.1 yields

I( r, ) &gt; 2 ~ 5’2x 9.40 x 1o39&gt; 1.66 x 1039.

This is larger than ,,/% C= 1.64... x 1037, so (4.13) holds with X0 = C. Hence, by Corollary 4.5,

X&lt; log(2”2 x 10240/6 x 1.35 x lO36)/$ log 2 &lt; 1350.4,

so X&lt; 1350. Next we choose Co = 1032, y = 1, and C = 1350. The reduced basis of the corresponding lattice T2 was computed, and we found (c, 1&gt; 2.71 x 105. Hence I( r,) &gt; 4.79 x 104, which is larger than ,,/% C = 1.64... x 104. So (4.13) holds for X0 = C, and Corollary 4.5 yields

lx,1&lt; 187, 1x21&lt; 118, 1x31 6 80, 1x41 G 66, 1x51 &lt; 54, IXJ Q 50.

(4.15)

Next we choose Co = 1012, y = 104. We use Lemma 4.4 as follows. If IA1&gt; lo6 then (4.11) holds by (4.15) and (4.12) yields

1x11 d67, ix21 G 42, 1x31 6 29, ix41 d 24, 1x51 &lt; 19, 1x61d 18.

(4.16)

All vectors in r3 satisfying (4.15) and IL1 &lt; lo6 can be computed with the algorithm of Fincke and Pohst [7] (we omit the details of the com-

346 R. M. M. DE WEGER

putations). We found that there exist only two such vectors, but they do not correspond to solutions of (4.1). Hence all solutions of (4.1) satisfy

- (4.16). Next we choose C, = lo*, 7 = 104. If /iI &gt; 5 x lo’, then (4.12) yields


TABLE IV (Theorem 4.6)

- 1

- 0

21

- 1


19 6

- 2 11

1

- 22

13 1 3

- 26 3 8

25

- 6 8 1
- 4
- 4 16
- 8
- 5
- 25 2
-  14
- 24
- 5

2 18 7

-  10


- 11 -1 0 6 0 4 5 I -6 0
- 2 -2 -1-3 0 13 -1 -3 -1 -2

0 0 -8 1 0 2 -I 1-6 3

15 -1 -2 -4 0

- 15 0 2 I 1 8 -1 -8 0 3 5 1 -I 1 3

- 1 3 -1 I -6
- 2 9 -4 -4 0
- 3 0 4 2 -7 10 530


- 13 10 -2 0 0
- 2 -10 4 1 1 1 -4 o-5 0

- 1 -2 -6 0 7

-13 0 3-2 3 -13 -3 7 2 0

-I -4 l-4 I

- 2 -II 2 6 0


- 3 5 1 -1 -6 8 0 -8 3 2
- 2 -5 11 0 -3 I 1 o-2 5 0 13 -9 -2 0

19 -2 -4 1 -1

- 1 -2 12-l 0 5 10 0 1 -8
- 4 -9 3 7 -2 7 0 -13 0 2
- 5 3 -9-3 8


17 71561 17 71470 91 17 71875 17 71561 314 20 97152 20 96325 827 31 88646 31 88185 461 51 67168 57 64801 2367 88 58304 88 57805 499

143 48907 143 48180 727 143 50336 143 48907 1429 288 29034 288 24005 5029 293 62905 293 60128 2777

337 92000 337 87663 4337 351 56250 351 53041 3209 627 52536 627 48517 4019 671 10351 671 08864 1487 781 25000 781 21827 3173 878 95808 878 90625 5183

1006 63296 1006 56875 6421 1882 45551 1882 38400 7151 1929 14176 1929 13083 1093 1992 97406 1992 90375 7031

4392 39619 4392 3OOKI 9619 7812 58401 7812 5oooO 8401

14336 00000 14335 62273 37727 14758 24779 14757 89056 35723 19773 26743 19773 oooo0 26743 40600 88955 40600 86272 2683 48828 12500 48827 86447 26053

- 1 27848 76137 1 27848 44800 31337

- 1 38412 87201 1 38412 03200 84001
- 2 61035 15625 2 61033 83072 I 32553


- 2 67363 98612 9 68892 08832


2 67363 28125 70487 9 68890 10407 1 98425

1305 16881 72831 33 63169 10 -6 5 -6 4 2834 49801 04623 2834 49760 00000 41 04623

1305 16915 36COO

DIOPHANTINE EQUATIONS 347

There are 143 vectors in r4 satisfying (4.16) and 121&lt; 5 x 105. Of them, 2 correspond to solutions of (4.1), namely the vectors with

(x ,,..., x6) = (7, -5, 3, -9, -3, 8) ,I = 257674, (x , ,..., x6) = (- 10, 10, -6, 5, -6, 4) A= 144817.

Both also satisfy (4.17). Hence all solutions of (4.1) satisfy (4.17).

At this point it seems inefficient to choose appropriate parameters Co, y to repeat the procedure with. But the bounds of (4.17) are small enough to admit enumeration. Doing so, we found 605 solutions of (4.1). We cannot list them all here. Instead we give the following result, from which the reader should be able to find all solutions without much effort.

THEOREM 4.6. The diophantine inequality o&lt;x-y&lt;y’J’

in x, yES={2.“... 13”?xi~Z2, xi20 (i= l,..., 6)) with (x,y)= 1 has exactly 605 solutions. Among those, 571 satisfy

ord,(xy) &lt; 19, ord,(xy) d 12, ord,(xy) &lt; 8, ord,(xy) d 7, ord,,(xy) &lt; 5, ord,,(xy) d 5.

The remaining 34 solutions are listed in Table IV.

The computation of the reduced basis of rI took 113 set, where we applied the L3-BRA as we described it in Section 3, in 12 steps. The direct search for the solutions of (4.17) took 228 sec. The remaining computations (computation of the log pi up to 250 decimal digits, of the reduced basis of r2, and of the short vectors in r3 and r,) took 8 sec. Hence in total we used 349 sec. The numerical details can be obtained from the author.

5. A DIOPHANTINE EQUATION

Let p1 &lt; ... &lt;pr be prime numbers, where t &gt; 3, and let S be the set of all positive rational integers composed of those primes only. In this section we study the exponential diophantine equation

x+y=z (5.1)

in x, y, z E S. Without loss of generality we may assume that x, y, z are relatively prime. For any a E S we define

m(u) = ,yy,., or-d,(a).

64112613-S

348 R.M. M. DE WEGER It was proved by Mahler that m(xyz) is bounded for the solutions of (5.1). An explicit bound can be computed (cf. Shorey and Tijdeman [ 18, Corollary 1.21). We do so in Section 5.A. In Section 5.B we introduce multi-dimensional p-adic approximation lattices, and in Sections 5.C and 5.D we show how to reduce the found upper bound, and to solve (5.1) completely, in the cases t = 3 and t 3 4, respectively. We conclude with some remarks on a conjecture of Oesterlt and Masser, which is related to

- Eq. (5.1) in Section 5.E.


- 5.A. Upper Bounds


THEOREM 5.1. In the above notation, put s = [2t/3], p=p, “‘P,, V, = max(e, log pi) (i’ I,..., t), Q= V,p,r+,.‘. v,,

G,=2, G,=6, GDx=p,- 1 ifp,&gt;5, G= ,~~~tGp,llOg~i,.-. C, = 29” + 26ss+4Q log(e V, , ).

Choose p, K with 2/(s + 1) &lt; p 6 2, 0 &lt; K &lt; p/2, and put E=(P--K)/(l +K)(l +PL)(J+ I), k=max{(l6s) (I+l/X)(S+-I), (8/E)(1+Pc)(S+i),161/C},

C,=4(s+ I)(s+‘)kcl+p’GfZ, ~,=4(~,+~~~~~(~/P,))fl~~Pl~ c, = Cdl% c, J2, C,. = max( C,, C,(log C,)2).

Then all solutions of (5.1) satisfy m(xyz) &lt; Cl,,. ProoJ If we consider instead of (5.1) the equivalent equation x f y = 2, (5.2)

then we may assume that xy has at most s prime divisors. Suppose that m(xy) &lt; 7. Then

py(‘) d z &lt; 2 max(x, y) &lt; 2(P/p, I’,

hence

m(z) G ww/P,)‘)/l% PI 3

and it follows that m(xyz) &lt; C,,. Now let m(xy) 2 8, and suppose m(z) &gt; 2. Then for some p =pi,

m(z) = ord,(z) = ord,( +x/y - 1) = ord,(log,(x/y)).

DIOPHANTINE EQUATIONS 349

Put x/y = pi,+*..,&gt;. Then m(xy) =max((xi,l,..., IxJ). On applying Lemma 2.2 we obtain

m(z) &lt; C,(log m(xy))2. (5.3)

Obviously (5.3) is also true if m(z) &lt; 2. If in (5.2) the plus sign holds, then (P/p,)““‘&gt; z &gt; max(x, y) &gt;pyC”?‘).

By (5.3) it then follows that

MXY 1-c G l”z;E1) (log m(xy))! (5.4)

If in (5.2) the minus sign holds, then we apply Lemma 2.1 as follows. Suppose that

4XY) l%P, 3 (Cc + c7 logwP,)wg WY))‘. (5.5) Then it follows that

C,~log~(xY))210g(~/P,)6~(xY)logP,-log2.

Note that by (5.3)

so that /y/x- II&lt;+. Hence

WA)C7hw(xv)Y

I 1

llog(Ylx)l G 2 log 2 5-l 62log2 mkv)

Pl

On the other hand, Lemma 2.1 yields

lb3(ylx)l &gt;expi - G(log I + log(e~,))}. Thus we obtain

WY) l%P, &lt; wag wY))2 1%wP,) +log(2 log 2)

+ G(log m(v) + log(eV,)).

Obviously,

G(log m(w))* &gt; log(2 log 2) + G(log WY) + log(eV,)),

350 B.M. M. DE WISER

and we have a contradiction with (5.5). So from (5.4) or from the negation of (5.5 ) we infer

and from Lemma 2.3 we obtain rn(-~y) &lt; C,. Now the result follows from

- (5.3). I


EXAMPLES. With t = 3, p, = 2, pz = 3, p3= 5 we find a minimal value for k i+lc on taking p= 1, K-A, namely k’+jf=2’08. Then C,,&lt;6.75 x 104’. With t=6, p,,..., pb=2 ,..., 13 we take p=l, ti=+, and we find c 10&lt;337x. 107’.

- 5.B. Approximation Lattices


In [23] the concept of (2-dimensional) approximation lattices of a p-adic number was introduced. In this subsection we generalize this notion to multi-dimensional approximation lattices of a linear form of p-adic numbers. We confine ourselves to the particular lattices that we use for solving

- Eq. (5.2), and indicate how a basis of such a lattice can be computed explicitly.


Let p be any of the primes p, ,...,pt. We may assume that p [ ~JY Rename the other primes as po,...,p,~2, such that ord,(log,(p,)) is mmimal. For i = l,..., t-2 and mEN, put

% m-l

@;= -lo~p(P~)llo~p(PO) = 1 ui.l P’, l9j’“’= c u,.,p’, /= I I= I

where u,,, E (0, l,..., p - 13. Then 0, is a p-adic integer by the choice of po,

and 6!“’ is the unique rational integer satisfying ord,((!Ij - Sj”)) &gt; m and 0 d 0:‘) &lt;pm. The Ojmr can be computed for the desired m by using the Taylor series for the p-adic logarithm,

log,(~)=$log,(I+(%~-l))=~ i (-1)“’ (Xk - 1,‘/I, /= I

where k is the smallest positive integer such that ord,(Xk - 1) 2 1.

Consider the lattice r, c Zr-’ generated by the column vectors b,,..., b,_*, b, of the matrix

DIOPHANTINE EQUATIONS 351 Put m, = ord,(log,(p,)). Then

rt?l= {(x I)...) X,&amp;Z, x0) E Z’- l: 1x,8,+ .‘. +X,_*e,-*-X&amp;&lt;p-m}

= {c%...,xt-2r x,)EZ’-‘: (log,(p~...p:L-:)l,~~--‘“+“o’}.

We call such a lattice an approximation lattice of the p-adic linear form x, 8, + . . . + X, _ 26, ~ 2. For t = 3 we have exactly the approximation lattice of 0, in the sense of [23]. (Note that there is a different matrix notation there). Further, consider also the set

It is clear that rz is a sublattice of r,,,. In general, the two are not equal, since (x ,,..., x,+~, x0) E r,,, only implies p$. . . p::; = i (mod pm +“‘O) for some (p - 1)th root of unity 5, not necessarily + 1. (Recall that log,([) = 0 if and only if [ is a root of unity). For p = 2, 3 the only roots of unity in Q, are +I, so then rz=r,,,.

For p &gt; 3 we show how a basis b:,..., b:- *, b,* of rz can be computed

from a known basis b, ,..., b, ~ 2, b, of r,,,. Let &lt; be a primitive (p - 1)th root of unity in Qep. For any x = (x, ,..., x, ~ 2, x0) E r, we define k(x) E:Z by

p:L-; E jW (mod pm + "o), O&lt;k(x)&lt;p-2.

P?..

Then k( x ) is (mod( p - 1)) a linear function on r,, and x E f 2 if and only if $(p - 1) ( k(x). Put

#### k = gcW(bo),..., k(b, ~2)h

and compute (by the euclidean algorithm) a basis b;,..., b;- 2r bb of r, such that k(bb) = k. Put for i = l,..., t - 2,

y,r k(bj)/k (mod(p - 1)/2), IYil 6 (P- I)/43 b* = b/ - y,bb.

Then k(bT) z k(bj) - yik(bb) = 0 (mod(p - 1)/2) (i = l,..., t - 2). Put

y. = lcm(k (P - I)/2 )lk,

which is the smallest positive integer such that y,k = 0 (mod(p - 1)/2). Every x E r, can be written as

x=y,b:+ ... +y,~zbT_2+yob;, Y,E&amp; since bf ,..., b:_ 2, bb is a basis of I-,,,. Now,

k(x) = y,k (mod(p - 1)/2).

352 B. M. M. DE WEGER So x E fz if and only if ‘J(, (yo, Hence put

then it follows that b:,..., bT_2, b,* is a basis of r,$ In practice it may occur that p0 can be chosen such that it is a primitive root (modp). Then choose i 5 p0 (mod p), and it follows from k(b,) = 1 that b: = b, (i = O,..., t - 2). If pi sp; (mod p), then

m-1 y,ra,+8]“‘=ai+ 1 u,,, (mod(p- 1)/2) (i= l,..., t-2).

/=O

Yo= (P - 1J/2. So in this special case it is simple to find a basis of L’,$ For any solution x, y, z of (5.2) put x/y =p$ . .p;‘~:;, and consider the

point x = (x, ,..., xrM2, xO)e Z’- ‘. Suppose that ord,(z)82. Then ord,(z) = ord,(x/y k 1) = ord,(log,(x/~v))

=ord,(x,8,+ ... +~,~~~,~~-x~)+m~.

Hence x E rz for m &lt; ord,(z) - m,. With this notation we have the following useful lemma:

LEMMA 5.2. Let me N and X,&gt;O be constants such that

l(l-2)&gt; (t- l)“Z x0. Then (5.2) has no solutions x, y, z with

(5.6)

m + m, 6 ord,( z) 6 m(xyz) &lt; X0. (5.7)

ProoJ Suppose (5.7) holds. By ord,(z) B m + m, we have x E I% x # 0. Further, ixil &lt; m(xyz) &lt; X0 (i = O,..., t - 2). Hence

r-2

l(r;)2dIx12= c xfd(t-1)X&amp;

r=O which contradicts (5.6). 1

Suppose that we know that m(xyz) &lt; X0. We may expect that l(rz) is of size (det(rz))“‘‘-*‘, which is about p*A- ’ ), Thus we may expect that it will suffice to take m somewhat larger than (t - 1) log(m X,)/log p. If

- (5.6) does not hold then, we may try some larger m. If (5.6) holds, then
- (5.7) yields ord,(z) &lt;m + mo. We repeat this procedure for p =p, ,..., p,. Since (5.2) is invariant under permutation of x, y, z we find a new upper bound for m(xyz), which is of size m N log X0.


DIOPHANTINE EQUATIONS 353

5.C. The Case t = 3

We illustrate the use of the p-adic analogue of the one-dimensional continued fraction algorithm by solving the equation

xfy=wz, (5.8)

wherex,y,zE(pk:p=2,3,5,kEiZ,k~0},andwEZ, lw1&lt;106,(w,z)=1. Put X = maxp = 2,3,5ord,(xyz). The example at the end of Section 5.A shows that in the case 1WI = 1 we have. X-C 6.75 x 104’. It can be checked without difficulties that the effect of the w with IwJ d lo6 can be neglected, so that for the solutions of (5.8) also X &lt; 6.75 x 104’ holds. Put for p = 2, 3, or 5,

such that

0 = -log, PI /log, PO

is a p-adic integer. Then define the lattices r,,, and rz as in Section 5.B, so r,,, is generated by

b,=(D:“,). bo=(,“:)

For p = 2, 3, we have r; = r,, and for p = 5 a basis of r;? is b:=b,-yb,,, b,* =2b,,

where y = 0 if t?(m) is odd, y = 1 if 8 ‘m) is even. Using the algorithm of [23, Sect. 31, we can compute a basis c, , c2 of rz that is reduced in the sense that

c, = (Cl.2)

Cl.1

has minimal norm @(c,)=max(lc,,,l, Jc~.~/) in r:\(O). We choose p, po, p,, and m as in the foliowing table, where m is chosen so that pm is somewhat larger than (6.75 x 1041)‘:

P p. pi m. m y O(q)&gt; u&lt; w 1x01d 1x11G

- 2 3 5 2 297 2148 298 1O6x2298 222 152
- 3 2 5 1 189 394 189 lo6 x 3’89 354 152 5 2 3 1 135 0 567 135 lo6 x 513s 370 233


We give the values of eCrn)in Table V, and the reduced bases of the rz in

- Table VI. From this table we find the lower bounds for @(c,) given above.


0.33002 02003 04411 23120 44012 01011 00044 43204 30340 00023 14333 12413 43420 40302 10202

21210 12202 12200 00000 10120 00211 12021 10120 02100 10222 22122 01201 21111 11121 11001

0.11022 12121 22001 12010 21102 10210 10022 20210 20010 10112 22201 21021 21022 10000 22020

10010 01001 00001 10100 00111 00001 11111 01111 00011 10110 OOOOO 00101 01101 01100 00010

00010 11100 11100 10111 01001 01101 11m 01010 01110 01010 11110 OwoO 00101 00110 00100

0.10101 11101 cm01 11110 llooo 10101 OOOCQ 01001 11101 00010 1oOG.I 10011 10110 10000 01011

TABLE V (Section 5C)

34044 40231 04112 33230 00242 14232 14400 3110....

(p-adic notation: O.abc... = a + b.p + c.p2 + . )

theta = -log, 3/lag, 2 =

theta = -log, S/log, 2 =

theta = -log, 5/lag, 3 =

101 11 o....

bz = -1010 01101 01110 11110

b2 = -200 20012 43403 13232 12424 44102 00032 42321 20012 14134 22130 20103 00020 13301

01010 11000 11110 11101 10101 11110 00011 10101 01000 11010 01001 01100 10111 00110

233 01424 42013 24004 43244 32120 30230 23141 22340 40304 31113 30442 33443 20012

11010 10001 10011 11111 01101 10110 01100 11001 00101 lo000 00011 00100 01010 00101

-140 01221 40144 10323 41221 10113 13410 44144 41032 21131 43034 40322 11323 43022

1011 loo01 10101 01101

b, = -213 21041 20044 21011 03000 00420 40302 13144 33303 42143 22021 31233 42233 42314

00111 00001 01100 11101 00011 01001 00100 10101 11011 10011 ml1 01011 01011 00110

-1010 11101 01011 00011

11000 11100 10011 11001 01110 10000 10001 00011 11110 01100 10011 01101 0100010000

-101 11001 00011

10002 21010 00220 10200 02122 00221 22120 22100 10120 12020 20120 22012

b, = 1110 00102 10211 22010 20100 10022 10001 20220 12202 01102 11202 11110 20112

bz= (-120012102 21112 02001 22101 01111 00222 12000 20022 02011 12200 21221 00200 00120

2000 11110 21111 10112 10102 10210 22101 01021 10212 10020 11002 12222 20012

TABLE VI (Section 5C)

p = 5 (base-5 notation)

p= 3 (base-3 notation)

p = 2(base-2 notation)

(

b,=

356 B. M. M. DE WEGER They are all larger than 6.75 x 10“‘. Hence for the solutions of (5.8) we have u &lt;m + m,, and Iu’I z 6 W, as shown in the table above. We now find the new upper bounds for IxOI, lx,/ as follows. If in (5.8) the minus sign holds, then, on supposing that min(x, y) &gt; W”19, we infer

Ix-),1 = IkV 16 W&lt;rnin(,~,4:)~“~.

By Theorem 4.3a and Table II, the inequality Ix - yl &lt; min(x, Y)~“’ has no solutions with min(x, y) &gt; W, since W&gt; 10’“. Hence min(x, v) &lt; W10i9, and we infer

max(x, y) &lt; min(x, y) + 1~11z &lt; W’O” + W.

If in (5.8) the plus sign holds, this inequality follows at once. So now the bounds for 1x01, lx11 follow from

lxij log pi &lt; log max(x, y) 6 log( W1o’9 + W). We repeat the procedure with m as in the following table:

P m Y @(Cl)&gt; UG W 1x016 I-~‘1 6

- 2 17 260 18 106x2’* 31 21
- 3 13 531 13 106x 3” 49 21 5 8 1 818 8 lo6 x 58 49 31


The numbers are now so small that the computations can be performed by hand. For example, for p = 5 the lattice f,* is generated by

b: = (-3:,,,7)9 b,* = i7xp250)~

and a reduced basis is

## c’=(,:k), c2=(y$

Now, in all three cases, W”” &lt; 1015. On supposing min(x, y) &gt; 1015 we infer

lx-y1 = Iwl 26 W&lt; 1015X9~10&lt;min(x,y)9~10. By Theorem 4.3a and Table II we see that the inequality

- Ix - yl &lt; min(x, Y)~“’ has only two solutions: (x, y) = (265, 5**), (284, 353). However, both have Ix -yl &gt; 10” x9’*o. So we infer min(x, y) &lt; 1015, hence by max(x, y) d 1015+ W we obtain the bounds for 1x01, (~‘1 as given above.


357

DIOPHANTINE EQUATIONS

TABLE VII (Theorem 5.3) p=2,p,=3,p,=5

sign u w

- XI P;’ 2 9 10 9165625

- 4 -610351
- 4 -606661
- 9 -416831
- 5 -305153
- 3 -48827
- 3 -48737
- 3 -41447
- 7 - 38927
- 4 - 24409
- 5 - 12207
- 6 -6001
- 3 - 1953
- 3 - 1943
- 3 -1133
- 4 -931
- 3 -17
- 8 -61
- 4 -39
- 5 -17
- 3 -3
- 4 -1 1 3 1 1 I 1
- 3 1

- 1 5 1

-1 4 5 -1 3 1 -1 6 11 -1 3 13

- 1 3 19
- 1 4 23 1 3 31


- 1 6 83


- 3 91 1 4 137 1 10 173 1 4 197
- 5 205 1 3 289
- 4 371


10 59049 10 9765625 4 81 12 244140625 6 729 10 9765625 2 9 8 390625 6 729 8 390625

- 10 59049 8 390625 14 4182969 10 9165625

4 81 8 390625 0 1 8 390625

8 6561 8 390625 0 1 6 15625 4 81 6 15625 8 6561 6 15625 6 129 6 15625 2 9 4 625 2 9 6 15625

- 0 1 4 625 4 81 4 625

- 0 1 2 25

- 2 9

1 3 1 3 2 9 3 27 4 81

- 4 81 6 729 6 729

3 27

- 5 243






- 5 243 I 2187
- 6 129
- 7 2187

11 177147 3 27

- 8 6561 I 2187 8 6561




- 2

- 1

3

- 0
- 1

- 0

- 2 2 4 3
- 3


- 1






- 5 0 1 1 5 0


25 5 125

1 5

25 25

625 125

125 5

3125

1 5 5

3125

1

- 3
- 4


125 625

Table continued

358 B. M. M. DE WEGER

TABLE VII (Theorem S.3)pCon~inud

I 3 5 243

3125 3125

3 391 3 421 5 619

- 9 19683

- 8 6561

10 59049 5 243

- 9 19683 9 19683




125 25

- 1
- 1 1


- 3 817 5 I357 5 2449

- 3 2461

- 3 2851
- 4 3689


- 7 4147

4 4883 4 6113

- 8 6533 3 7303 3 7381 4 8801 3 9769






15625 78125

3125

5 2 4

IO 59049 I2 531441

25 625

- I
- I
- I
- I


- I 3

- 9 19683

- 13 1594323 IO 59049

10 59049

- 12 531441 3 27

- I 2187

11 177147 3 27

- II 177147


11 177147 12 531441 12 531441

- 12 531441

II 177147

- 13 1594323 1 2187
- 14 4782969


13 1594323 13 1594323

1 3

5 243 9 19683

14 4782969

- 13 1594323

15 14348907

- 14 4782969


14 4782969

- 14 4782969

16 43046721 9 19683

- 15 14348907






78125 78125 78125

4 0

625

390625 78125 78125

- 3 10039
- 4 11267 7 15259 3 22159


3125 1953125

9

125 78125

- 3 31909
- 4 33215

- 3 64477

- 3 66427

5 66571

- 4 99653


- 4 122207
- 5 149467 3 199291

3 199681 3 244141 3 244171

- 3 24660 1
- 4 297959 3 443431
- 5 448501 3 549043 3 597793

- 3 597871

6 672605 6 763247

- 4 896807








15625

25 1953125

125 1953125

9 2

25

3125

1953125 1953125 1953125

I5625 1953125

- 1
- I


3125 390625

8 4 0

625

0 11

48828125

Table continued

TABLE VII (Theorem 5.3+Continued

p=3,po=2,p,=5

- 14 16384 10

- 9 512 9

- 4 16 8

- 12 4096 6 7 128 5 2 4 4 1 2 2

5 32 1 6 64 3

- 11 2048 4

9765625 1953125

390625

15625 3125 625 25

c

12; 625

- 9 512
- 10 1024 3 8


15 32768 14 16384 17 131072 16 65536

8 256

- 19 524288

18 262144

1 25

15625 125 5

78125 3125 78125

25 1

- 23 8388608 1 5

13 8192 8 390625

- 22 4194304 8 390625

10 1024 11 48828125 18 262144 9 1953125 20 1048576 4 625 0 1 9 1953125 21 2097152 6 15625 5 32 10 9765625 24 16717216 3 125

- 23 8388608 10 9765625 26 67108864 7 78125






- 4 - 120361
- 3 -72319
- 3 - 14467
- 3 - 427
- 4 -37
- 3 -23 1 3 1
- 3 1 1 3 7 1 5 11

- 1 3 19

-1 3 37

- 1 4 193


- 4 403 1 3 607
- 3 1961 1 3 2543

- 1 3 2903
- 1 4 6473


- 3 9709
- 6 11507

- 1 3 14771

-1 5 15653 1 7 22327

- 1 4 27349


- 3 38813 1 3 72338 1 3 78251 1 3 361691 1 3 621383


1 3 672379 1 4 829469

p=5,po=2,p,=3

- 12 4096 16 43046721 -1 3 -344341

- 5 32 15 14348907 -1 3 -114791 7 128 1 3 -1 3 1
- 6 64 8 6561 1 3 53


14 16384 2 9 -1 3 131

- 13 8192 9 19683 1 3 223










- 20 1048576 10 59049 1 3 8861
- 21 2097 152 3 27 -1 3 16777


360 B. M.M. DE WEGER Those bounds are small enough to admit enumeration of the remaining cases. Thus we obtain the following result.

THEOREM 5.3. The diophantine equation

wherex = p$, y = p;I, = = p”, (P, po, P[) = (2, 3, 5), (3,2, 5), or (5,2,3), -x0,

- x, , u are nonnegative integers, M’EL, 1w( &lt; 106, and p l w has exactly 291 solutionsfor p = 2, 412 solutions.for p = 3, and 570 solutionsfor p = 5. In


- Table VII all solutions with u&gt; 3 are given. The computer calculations for the proof of this theorem took 3 sec.


- 5.D. The Caset 3 4


In this section we present an elaborate example of the use of the L3-BRA

for solving an equation of type (5.2) in the multi-dimensional case. Let S be the set of positive integers composed of the primes 2, 3, 5, 7, 11, 13 only. In the example at the end of Section 5.A. we have seen that the solutions x, y, ZE S of (5.2) satisfy m(xyz)&lt; 3.37 x 1073. We show how to reduce this bound, and thus we are able to find all solutions. With the notation of Section 5.B we choose the following -parameters:

P PO PI Pz P3 P.% m. m 70 YI Y1 Y3 Y4

- 2 3 5 7 11 13 2 1320
- 3 2 5 7 11 13 1 840 5 2 3 7 11 13 1 600 2 1 0 0 1 7 3 2 5 11 13 1 480 3 0 O-l 1


11 2 3 5 7 13 1 360 5 -2 -1 2 0 13 2 3 5 7 11 1 360 6 3 1 -2 1

We computed the six values of the 0j”’ (i= 1, 2, 3,4), and the reduced bases of the six lattices r,$,. Thus we obtained

P l(r, *)&gt; lc,l/4&gt; ord,(xyz)d

- 2 6.34 x 107’ 1321
- 3 2.50 x 1O79 840 5 2.02 x 1os3 600 7 2.39 x 1oso 480


11 2.28 x 1O74 360 13 4.23 x 107’ 360

DIOPHANTINE EQUATIONS 361

These lower bounds for l(r2) are all larger than ,,,$ x 3.37 x 10”. So we may apply Lemma 5.2 with X0 = 3.37 x 1073, which is the theoretical upper bound for m(xyz). For every p we thus find ord,(z) &lt;m+m,. Since Eq. (5.2) is invariant under permutations of x, y, z, we even have ord,(xyz) &lt; m + m,, as shown in the above table. Hence m(xyz) &lt; 1321.

We repeated the procedure with X0 = 1321 and m as in the following table. After computing the reduced bases of the six lattices rz we found the following data (Note that in all cases l(Z-2) &gt;fix 1321.)

P m YO YI Y2 Y3 y4 /(Cl) &gt; ord,(xyz) &lt;

- 2 77 8342 78
- 3 49 9026 49 5 35 2 0 1 1 0 22325 35 7 28 3 0 -1 1 0 14403 28


11 21 5 1 1 1 -2 5162 21 13 21 6 0 0 1 2 14779 21

Hence m(xyz) &lt; 78. Next, we repeated the procedure with X0 = 78, and m

- as in the following table. We found

P m y. yI y2 Y3 Y4 Z(rz) &gt; ord,(xyz) 6

2 55 364 56 3 35 301 35 5 25 2 1 1 1 0 622 25 7 20 3 1 -1 1 0 693 20

11 15 5 1 2 -2 -2 192 15 13 15 6 1 0 3 2 658 15

Hence m(xyz) &lt; 56.

To find the solutions of (5.2) with ord,(xyz) below the bounds given in the above table, we followed the following procedure. Suppose that we are

- at a certain moment interested in finding the solutions with ord,(xyz) &lt;f(p), where f(p) is given for p = 2,..., 13. Choose a p and an


m&lt;f(p) - mo, and consider the lattice l$. If a solution x, y, z of (5.2) exists with ord,(z) 2 m + m,, then the vector

xc (9x4:

Xl

x0

362 B. M. M. DE WEGER

TABLE VIII (Section 5D)

P m n P m n

- 2
- 3 5


44 28

7

- 6

- 5

7

- 6 5




6

- 20

- 16 12 12 33

21

- 15

- 12

- 7

7 11 11 11

- 9

- 9

22

- 14

10 8 6 6

21 20

13 13 13

- 2 2 2 2 2 2 2

19 18 17 16

- 15 14


- 12 .- 5 11 7


13

- 12

11

- 13


- 3

- 1 3
- 2 5 2 5


5

- 10 1 7 9 1 7










- I
- II 13


1 4 -. 1 4

2 3 5 I

- 4
- 5


- 4

- 3

5

- 4




11 13

- 3

10 9 8 7 6

- 5

4

- 3

6 5

- 4






- 1
- 2
- 3 6


- 2
- 3 5 7


- 15
- 16 26 31


11 13

2 2

44 5 8

2 2

- 2

- 2

- 2

- 2

- 2

- 2 2 3
- 3


- 3


- 3


- 3


- 3


- 3 5 5


16

- 35 54 87

1 5

18

- 36


- 3

- 2

- 1

4 3

- 2

- 1

3

- 2 I 2 I 2 1








6

18 1 8 -

- 8 1 11 I 6 11
- 9 - 13 8 13


4

(n = number of solutions found.)

DIOPHANTINE EQUATIONS 363

with x, = ord,,(x/y) (i = O,..., 4) is in the lattice. Its length is bounded by

(f(Po)*+ ... +f(p4) *1“* . All vectors in rz with length below this bound can be computed by the algorithm of Fincke and Pohst [7] (we omit

details). Then all solutions of (5.2) corresponding to lattice points can be selected. Then we replace f(p) by m + m, - 1, and we may repeat the procedure for newly chosen p, m.

We performed this procedure, starting with the bounds for ord,(xyz)

given in the above table for f(p), and with p, m as in Table VIII. At the end we have f(2) = 4, f(p) = 1 for p = 3,..., 13. The remaining solutions can be found by hand. Thus we obtained the following result.

THEOREM 5.4. The diophantine equation x+y=z

in x, y, ZES= {2”‘... 13”6: x~EZ, xi&gt;0 (i= l,..., 6)) with (x,y)= 1 and x 6 y, has exact1.v 545 solutions. Of them, 514 satisfy

ord,(xyz) 6 12, ord,(xyz) 6 7, ord,(xyz) 6 5, ord,(xyz) &lt; 4, ord,,(xyz) &lt; 3, ord,,(xyz) &lt; 3

The remaining 31 solutions are given in Table IX.

The computer calculations for the proof of this theorem took 2856 set, of which 2830 set were used for the first reduction step. In this first step, we applied the L3-BRA in 12 steps (cf. Sect. 3) which costed on average about 400 sec. The remaining 430 set were mainly used for the computation of the 24 8j”)‘s. Full numerical details can be obtained from the author.

- 5.E. Examples Related to the Oesterk-Masser Conjecture Let x, y, z be positive integers. Put


G= n p. pI x.vz

p prime

For all x, y, z with (x, y) = 1 and

x+y=z we define

c(x, y, z) = log z/log G.

###### 364 B. M. M. DE WEGER

00C40N000c-l- 0000 -00000 rrmooorl-oom -

3000000~~-0 o--oomo--0 OOOdONOONO 0

b--0-0000- NC-IO- OONPlOO 0000 -oocfoo -

0m0m000000 o-00m000miD 0-60000-00 0

000N006000 oowoo-o+oo -000000000 0

30000606’~ 000m000mb0 00*0000000 0

##### DIOPHANTINE EQUATIONS 365

TABLE X (Section 5E)

x Y z 44 Y,z)

121=112 48234315 = 3256?3 48234496 = 2=‘23 1.62599 1 4314 = 2 37 4375 = 547 1.56789 343 = 13 59049 = 3 ‘O 59392 = 2”29 1.54708 198425 = 5=7931 96889010407 = 713 96889208832 = 2’*3’13’ 1.49762 121=11’ 255879 = 3913 256000 = 2”53 1.48887 37 32768 = 215 32805 = 3*5 1.48291 3200 =2’S 4823609 = 7641 4826809 = 136 1.46192 1 2400=2s3 52 2401 = I4 1.45567

702021632 = 21913 103 1977326743 = 7” 2679348375 = 3”531 1” 1.45261 1 512000 = 2125’ 512001 = 357243 1.4433 1 1 19140624 = 2437547 19140625 = 5V 1.43906

7168 = 2r07 78125 = 5’ 85293 = 3*13 1.43501 3 125=5’ 128=27 1.42657 5 177147=3” 177152 =2”‘173 1.41268

Recently, Oesterle posed the problem to decide whether there exists an absolute constant C such that c(x, y, z) &lt; C for all x, y, z. Masser conjectured the stronger assertion that c(x, y, z) &lt; 1 + E, when z exceeds some bound depending on E only. For a survey of related results and conjectures see Stewart and Tijdeman [19].

It might be interesting to have some empirical results on c(x, y, z), and to search for x, y, z for which it is large. From the preceding sections it may be clear that such x, y, z correspond to relatively short vectors in appropriate approximation lattices. As a byproduct of the proofs of Theorems 4.6 and 5.4 we computed the value of c(x, y, z), corresponding to many short vectors that we came across in performing the algorithm of Fincke and Pohst. All examples that we found with c(x, y, z) &gt; 1.4 are listed in Table X. Our search was rather unsystematic, so we do not guarantee that this list is complete in any sense. The largest value for c(x, y, z) that occurred is 1.626, which was reached by

x= 112, y=32x56x73, ~=2~‘x23.

These results do not seem to yield any heuristical evidence for the truth or falsity of the above mentioned conjecture.

ACKNOWLEDGMENTS

The author wishes to thank Professor R. Tijdeman and Dr. F. Beukers for their helpful remarks. He was supported by the Netherlands Foundation for Mathematics (SMC) with

366 B. M. M. DE WEGER

linancial aid from the Netherlands Organization for the Advancement of Pure Research (ZWO). All machine computations were performed on the IBM-3083 computer at the Centraal Reken Instituut of the University of Leiden.

REFERENCES

- 1. M. K. AGRAWAL, J. H. COAX. D. C. HUNT, AND A. J. VAN DERPOCIRTEN,Elliptic curves of conductor 11, Math. Compuf. 35 (1980), 991-1002.
- 2. L. J. ALEX, Diophantine equations related to finite groups. Comm. Algebra 4 (1976), 77-100.
- 3. A. BAKER, “Transcendental Number Theory,” Cambridge Univ. Press, London, 1975.
- 4. A. BAKER AND H. DAVENPORT, The equations 3x’- 2 =$ and 8x2 - 7 = ?, Quart. J. Math. Oxford (2) 20 (1969). 129-137.
- 5. A. J. BRENTJES, “Multi-dimensional Continued Fraction Algorithms,” Dissertation, University of Leiden, 1981.
- 6. W. J. ELLISON,“Recipes for Solving Diophantine Problems by Baker’s Method,” SCm.de Theorie des Nombres, Talence, 197&amp;1971, exp. No. 11.
- 7. I-J.FINCKE AND M. POHST,Improved methods for calculating vectors of short length in a lattice, including a complexity analysis, Math. Comput. 44 (1985), 463471.
- 8. J. C. LAGARIAS AND A. M. ODLYZKO. Solving low-density subset sum problems, J. Assoc. Compur. Mach. 32 (1985), 229-246.
- 9. A. K. LENSTRA,H. W. LENSTRAJR., AND L. LovAsz, Factoring polynomials with rational coefficients, Math. Ann. 261 (1982), 515-534.
- 10. A. K. LENSTRA. “Polynomial-Time Algorithms for the Factorization of Polynomials,” Dissertation, University of Amsterdam. 1984.
- 11. K. MAHLER, “Lectures on Diophantine Approximations I, g-adic Numbers and Roth’s Theorem,” Univ. of Notre Dame Press, Notre Dame, 1961.
- 12. M. M~GNO~TE AND M. WALDSCHMIDT. Linear forms in two logarithms and Schneider’s method, Math. Ann. 231 (1978), 241-267.
- 13. A. M. ODLYZKO AND H. J. J. TE RIELE, Disproof of the Mertens conjecture, J. Reine Anger. Math. 357 (1985). 138-160.
- 14. A. PETHO AND B. M. M. DE WEGER, Products of prime powers in binary recurrence sequences, Part I: the hyperbolic case, with an application to the generalized RamanujanNagell equation, Math. Comput. 47 (1986), 713-727.
- 15. A. J. VAN DER POORTEN,Linear forms in logarithms in the p-adic case,in “Transcendence Theory: Advances and Applications” (A. Baker and D. W. Masser, Eds.), Chap. 2, Academic Press, New York, 1977.
- 16. H. RUMSEY ANU E. C. POSNER, On a class of exponential equations, Proc. Amer. Math. Sot. 15 (1964). 974-978.
- 17. A. SCHINZEL, On two theorems of Gelfond and some of their applications, Acfa Arith. 13

(1967), 177-236.

- 18. T. N. SHOREY AND R. TIJDEMAN, “Exponential Diophantine Equations,” Cambridge Univ. Press, London, 1986.
- 19. C. L. STEWART AND R. TIJDEMAN, On the Oesterl&amp;Masser conjecture, Monatsh. Math. 102 (1986), 251-257.
- 20. R. J. STROEKERAND R. TIJDEMAN,Diophantine equations, in “Computational Methods in Number Theory” (H. W. Lenstra, Jr. and R. Tijdeman, Eds.), Part II, MC Tract No. 155, pp. 321-369, Mathematisch Centrum, Amsterdam, 1982.
- 21. S. S. WAGSTAFF, Solution of Nathanson’s exponential congruence, Math. Compuf. 33


(1979), 1097-l loo.

DIOPHANTINE EQUATIONS 367

- 22. M. WALDSCHMIDT, A lower bound for linear forms in logarithms, Acta Arifh. 37 (1980), 257-283.
- 23. B. M. M. DE WEGER, Approximation lattices of p-adic numbers, J. Number Theory 24

(1986), 7Ck88.

- 24. B. M. M. DE WEGER,“Products of prime powers in binary recurrence sequences. Part II: The elliptic case, with an application to a mixed quadratic-exponential equation, Math. Comput. 47 (1986), 729-739.


