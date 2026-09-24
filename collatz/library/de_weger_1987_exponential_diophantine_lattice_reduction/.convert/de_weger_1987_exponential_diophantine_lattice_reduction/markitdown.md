| JOURNAL  | OF  NUMBER  | THEQRY       | 26, 325-367  | (1987)       |     |             |
| -------- | ----------- | ------------ | ------------ | ------------ | --- | ----------- |
|          | Solving     | Exponential  |              | Diophantine  |     | Equations   |
|          | Using       | Lattice      | Basis        | Reduction    |     | Algorithms  |
B. M.  M.  DE WEGER*
|     |     | Mathematisch  |               | Insfiluuz,  Rijks  | Uniuersireit     | Leiden,       |
| --- | --- | ------------- | ------------- | ------------------ | ---------------- | ------------- |
|     |     | Postbus       | 9512,         | 2300  RA  Leiden,  | The              | Nether1and.s  |
|     |     |               | Communicated  | by                 | M.  Waldschmidt  |               |
Received June 5, 1986
Let S be the set of all positive integers with  prime  divisors from a fixed finite set
of primes. Algorithms  are given for solving the diophantine  inequality  0 < x -  y < y”
in  x,  y E S  for  Iixed  6 E (0, 1 ), and  for  the  diophantine  equation  x + y = z  in
x, y, 2 G S. The  method  is based on multi-dimensional  diophantine  approximation,
in  the  real  and  p-adic  case, respectively. The  main  computational  tool  is  the
L’-Basis  Reduction  Algorithm.  Elaborate  examples are presented.  el  1987  Academic
Press.  Inc
1. INTRODUCTION
In  1981, L. LovQsz invented  an algorithm  for computing  a reduced  (i.e.,
nearly  orthogonal)  basis of an arbitrary  lattice  in  [w” from  a known  basis of
the  lattice.  It  has a surprisingly  good  theoretical  complexity  (polynomial
time),  and  also  performs  very  well  in  practice.  This  algorithm,  together
with  an  application  to  the  factorization  of  polynomials,  is  described  in
Lenstra  et al.  [9].  It  has several  other  interesting  applications,  such as in
public-key  cryptography  (cf. Lagarias  and  Odlyzko  [8]),  and  in  the  dis-
proof  of the  Mertens  conjecture  (cf. Odlyzko  and  te Riele  [13]).  We  shall
refer to  the algorithm  as the  “L3-Basis  Reduction  Algorithm,”  (L3-BRA).
The  L3-BRA  can also be used for solving  multi-dimensional  diophantine
approximation  problems,  as Lenstra  et al. already  indicated  [9,  p. 5251.  In
the  present  paper  it  is shown  that  this  enables  us to  find  all  solutions  of
certain  exponential  diophantine  equations  and  inequalities  in  a  routine
manner.  As  is  well  known,  many  types  of  diophantine  problems  are
associated  to  linear  forms  in  logarithms  of  algebraic  numbers  (see, e.g.,
Baker  [3,  Chap.  41,  Shorey  and  Tijdeman  [ 181,  Stroeker  and  Tijdeman
[20,  pp. 343-3531).  Namely,  for  any  large  solution  of  the  diophantine
problem  some  linear  form  in  logarithms  is  extremely  close  to  zero.  The
Gelfond-Baker  method  provides  effectively  computable  (and  in many  cases
* Present  address:  Department  of Applied  Mathematics,  University  of  Twente,  P.0.
| Box 217, 7500 AE  |     | Enschede, The  | Netherlands.  |     |     |     |
| ----------------- | --- | -------------- | ------------- | --- | --- | --- |
325
0022-314X/87  $3.00
|     |     |     |     |     |     | CopyrIght  ,(‘  1987 by  Academx  Press,  Inc      |
| --- | --- | --- | --- | --- | --- | -------------------------------------------------- |
|     |     |     |     |     |     | All  nghta  of reproductmn  m any  form  reserved  |

326
|     |     | B.  M.  | M.  DE  WEGER  |
| --- | --- | ------- | -------------- |
explicitly  computed)  lower  bounds  for  the  absolute  values  of such linear
forms.  Thus,  explicit  upper  bounds  for the  solutions  of many  diophantine
problems  can  be obtained.  The  bounds  that  are found  in  this  way are so
large  that  enumeration  of  the  remaining  possibilities  is  practically
impossible.  However,  it is generally  assumed  that  the bounds  are far from
the  actual  largest  solution.  Therefore  it  is worthwile  to  search for methods
| to  reduce  the found  | upper  | bounds.  |     |
| ---------------------- | ------ | -------- | --- |
If the linear  form  in logarithms  under  consideration  has only  two terms,
a  simple  method  applies,  based  on  continued  fractions.  For  example,
Cijsouw,  Korlaar,  and  Tijdeman  (Appendix  to  Stroeker  and  Tijdeman
[20])  found  in  this  way all  solutions  of the  diophantine  inequality
|     |     | 1 p  | v -  q I 1 <  p”-x-  |
| --- | --- | ---- | -------------------- |
(1.1)
for all  primes  p, q with  p < q < 20, and  6 = 4. In  Section  4.B we extend  this
| result  for many  | more  | values  of p, q, and  | 6 = 6.  |
| ----------------- | ----- | --------------------- | ------- |
A natural  generalization  of (1.1)  is the following  problem.  Let  S be the
set  of  all  positive  integers  composed  of  primes  from  a  fixed  finite  set
{ pI ,..., p,},  where  t > 2,  and  let  6 E (0, 1). Then  lind  all  solutions  of  the
| diophantine  | inequality  |           |                 |
| ------------ | ----------- | --------- | --------------- |
|              |             | 0 < .Y-   | 1’ < y’  (1.2)  |
in  x,  y E S.  Putting  X/-V=  p;’  .  ‘p:‘,  the  corresponding  linear  form  in
| logarithms  | is  |               |                 |
| ----------- | --- | ------------- | --------------- |
|             |     | /i=.u,logp,+  | ..’  +x,logp,.  |
The  continued  fraction  method  applies  only  for  t = 2. For  f 2 3,  multi-
dimensional  continued  fraction  algorithms  are available  (cf. Brentjes  [S]),
but  they are not  useful for our  purposes.  In  Section  4.C we shall  show that
the  L3-BRA  leads  to  substantial  improvements  of the  upper  bounds  for
(1.2).  Usually  the  new bound  is of the  size of the  logarithm  of the  initial
bound.  For  t = 6,  {p,  ,..., p6} =  { 2, 3, 5, 7, 11, 13 >, 6 = 4, we show in  detail
| how (1.2)      | can be solved  | completely        | with  this  method.     |
| -------------- | -------------- | ----------------- | ----------------------- |
| If the linear  | form           | is inhomogeneous  | of the form             |
|                | /l=x,logcr,    | +                 | .‘.  +x,loga,+loga,+,,  |
it can of course be made  homogeneous  by introducing  the variable  x,+  i as
coefficient  of  the  last  term.  We  may  then  solve  this  (n + 1)-dimensional
approximation  problem,  and  select all  solutions  with  x,+  , = 1. There  is,
however,  a different  approach,  which  may ,be faster. See Baker  and  Daven-
port  [4]  for n = 2, and  Ellison  [6 3 for n > 2. It  is then  needed  to find  good
simultaneous  approximations  pi/q  to  log a,/log  a,  (i = l,..., n -  1). Lenstra

321
DIOPHANTINE EQUATIONS
et al. [9, p. 5251 have indicated how the L3-BRA can be used to find such
approximations. We do not work this out in the present paper.
Up to now we have only considered real linear forms in logarithms.
There is a p-adic counterpart of the Gelfond-Baker theory, which provides
lower bounds for the p-adic values of linear forms in p-adic logarithms of
algebraic numbers. It is therefore a natural problem to devise p-adic
analogues of the diophantine approximation methods sketched above. The
simplest case is that of an inhomogeneous form with only one variable,
such as
A =x log, a, + log, c(2.
Then it suffices to compute the p-adic expansion of log, aJog, a, far
enough. See Wagstaff [21], Petho and de Weger [14], and de Weger [24].
In the case of a form with two terms, such as
/1=x,log,a,+x,log,cr,
a practical p-adic analogue of the real continued fraction algorithm is
needed. Such an algorithm was first formulated by Mahler [ 11, Chap. 41.
A similar algorithm has been studied by de Weger [23] in the context of
p-adic approximation lattices. See Agrawal et al. [ 1 ] for an application to
a Thue-Mahler equation. We shall show in Section 5.C how to solve
p-y + pi? = )$lp’;’ (1.3
for fixed pr , p2, pj, w using this algorithm. A natural generalization of (1.3
is the diophantine equation
x+y=z
(1.4)
in x, y, z E S, with S as above. We may assume gcd(x, y, z) = 1. Put p = pr,
and suppose p 1 z. Then p i xy. Put x/y = p-T’ *. .pf?j. Then we have the
p-adic linear form in logarithms
n =x1 log/$, + ... S-X,-I 10$&p,-,.
The concept of approximation lattices of p-adic numbers, as introduced in
[23], can be generalized to the multi-dimensional case, as we shall see in
Section 5.B. Then we can apply the L3-BRA. In Section 5.D we show how
this can be used to solve (1.4) explicitly. We give details for t = 6,
{pl ,..., p6} = (2, 3, 5, 7, 11, 13). This generalizes the results of Alex [2],
who gave a complete solution of (1.4) for t = 4, {pl ,..., p4} = (2, 3, 5, 7) by
elementary arguments. The case where z has only one prime divisor was
treated by Rumsey and Posner [16], also by elementary means.
Many diophantine equations, such as the Thue equation, the Thue-

328 B.M.M.DE WISER
Mahler equation, the hyperelliptic equation and the Mordell equation, lead
to linear forms in logarithms similar to those described above. These
equations differ from our examples (1.2) and (1.4) in that the path from the
equation to the linear form in logarithms is not as straightforward; it leads
through some algebraic number theory. This clearly does not affect the
applicability of our approximation methods for reducing upper bounds,
since they are based only on the linear forms themselves.
2. BOUNDS FOR LINEAR FORMS IN LOGARITHMS
In this section we quote the results that we use from the theory of linear
forms in logarithms. We do not quote the theorems in full generality, since
we apply them only for logarithms of rational integers, and for rational
coefficients. The results provide lower bounds for linear forms in logarithms
in the real and p-adic cases. We chose results that give completely explicit
constants and lead to convenient upper bounds for the solutions of the
diophantine problems we want to solve. We stress that our methods for
reducing these bounds are in principle independent of the size of the
bounds.
Let p, ,..., pI1 (n > 2) be rational integers such that 2 <p, < .. <p,,, and
[Q(p;l’,..., pf,“): Q] = 2”. Let b ,,..., h,,eZ’, and put B=max, SiG,l IhJ. In
the real case we have the following result.
LEMMA 2.1. (Waldschmidt). Let
n =h, logp, + .” +h,,logp,,
he nonzero. Put
V, = max( 1, logpi) (i= l)..., n), Q= V, ... V,,,
c,=2 “I + 26n’7+ 4!2 log( e V,, , ), c, = c, log(e v,, ).
Then
IAl >exp(-(C, log B+C,)j..
This lemma was proved by Waldschmidt [22]. In the case n = 2 a sharper
bound was given by Mignotte and Waldschmidt [ 121. In the p-adic case
we have the following result:
LEMMA 2.2. (van der Poorten). Let p be a prime with p i pi (i = l,..., n).
Let
A =h, log,p, + ... +h,log,p,,

329
|     |     | DIOPHANTINE  |     | EQUATIONS  |     |
| --- | --- | ------------ | --- | ---------- | --- |
be nonzero.  Choose  p, ti with  2/(n  + 1) d p 6 2, 0 < K < p/2.  Put
|     | Vi = max(e,   | log pi)  | (i=        | l,...,  n), Q=  | If,*..  v,,  |
| --- | ------------- | -------- | ---------- | --------------- | ------------ |
|     | G  =  P(P-1)  |          | if  p=2,3  |                 |              |
P
|              | b                      | -1                       | if  p>,5,  |                  |          |
| ------------ | ---------------------- | ------------------------ | ---------- | ---------------- | -------- |
|              | &=@--)/(I              | +K)(l                    | +p)(n+l),  |                  |          |
|              | ~=max{(~6n)‘~+““““+“,  |                          |            | (@)(‘+V’)(“+‘),  | 161’“},  |
|              | C,=4(n+                | 1) cn+“k(l+~‘l(Gp/logp)  |            | Q.               |          |
| Then B < I,  | OY                     |                          |            |                  |          |
|              |                        | ord,( /i ) < C,(log      |            | B)‘.             |          |
This  lemma  follows  from  the proof  of Theorem  2 of van der Poorten  [IS].
Note  that  we omitted  the  factor  n(2D2)“+  I, since D =  1; cf. van der  Poor-
ten  [ 15,  p. 351.  To  save computation  time  we may  choose  p,  K  as a
function  of  n  such  that  C3 is  minimal,  for  van  der  Poorten’s  estimate
(16(n + l))“(“+‘)  for 4(n +  l)(ncl’k(‘+V)  (with  p = 2, K = +) is rather  crude.
Note  that  for n = 2 a sharper  bound  was by Schinzel  [ 171. It  is expected
that  the constant  C3 of Lemma  2.2 can be sharpened  considerably  (van der
| Poorten,  | private  communication).*  |     |     |     |     |
| --------- | -------------------------- | --- | --- | --- | --- |
We  also  need the  following  simple  lemma.  For  its  proof,  see Petho  and
| de Weger  | [14,  Lemma  | 2.23.  |     |     |     |
| --------- | ------------ | ------ | --- | --- | --- |
LEMMA  2.3.  Let  a>  0,  h >  1,  b > (e’/h)“,  and  let  x E R  satisfv
| .Y 6 a + b(log  | x)“.  Then  |     |     |     |     |
| --------------- | ----------- | --- | --- | --- | --- |
x < (2a””  + 2b’lh log(hhb))h.
|     | 3. THE  | L3-B~srs  | REDUCTION  | ALGORITHM  |     |
| --- | ------- | --------- | ---------- | ---------- | --- |
In  this  section  we describe  how  we use the  L3-BRA.  All  lattices  that
appear  in  this  paper  are integral  lattices,  that  is, sublattices  of Z”.  In  the
algorithm  as stated  in  [9,  Fig.  1, p. 5211,  non-integral  rationals  may  occur,
even  if  the  input  consists  of rational  integers  only.  We  now  describe  a
variant  of the L3-BRA  in which only  integers  occur. This  has the advantage
| of avoiding  | rounding-off  | errors.  |     |     |     |
| ------------ | ------------- | -------- | --- | --- | --- |
Let  Tc  Z”  be a lattice  with  basis vectors b, ,..., b,.  Define  b:,  pu,  di as in
[9],  (1.2),  (1.3),  (1.24),  respectively.  The  di can  be used as denominators
in proof. Recently,
* Note  added  K.  R. Yu  has obtained  such an  improvement,  to  be
published  in the Proceedings  of the 1986 Durham  Conference. His results lead (in  Section 5)
to bounds  less than  the square root  of the bounds  we derived using  Lemma 2.2.

330
|     |     | B.  M. M. DE  | WEGER  |
| --- | --- | ------------- | ------ |
for all  numbers  that  appear  in the original  algorithm  [9,  p. 523).  Thus,  put
| for all  | relevant  i, j,  |     |     |
| -------- | ---------------- | --- | --- |
(3.1 1
(3.2)
They  are integral,  by [9],  (1.2X),  (1.29).  Note  that,  with  Bi=  lb,Fj2.
|     |     | d, = di  | , Bi.  |
| --- | --- | -------- | ------ |
(3.3)
We  can now  rewrite  the  L3-BRA  in  terms  of ci,  d,,  i.,,j  instead  of b,?, Bi,
pi.,,  thus  eliminating  all  non-integral  rationals.  We  give  this  variant  of the
algorithm  in  Table  1. All  the lines  in  this  variant  are evident  from  applying
|     |     |     | TABLE  I  |
| --- | --- | --- | --------- |
Variant  of the LA-Basis Reduction  Algorithm
|     | d,:=  I:  |     |     |
| --- | --------- | --- | --- |
|     | c,:=  b.  |     |     |
A., : = ;i,, c,);
for  i==  I, .__,  n;
| (A)  |                               | fOfj=         | I,...,  i-  1;  |
| ---- | ----------------------------- | ------------- | --------------- |
|      | c, :=  (d/c,-A,,c,)/d,-,      |               |                 |
|      | 4:=  (%C;)ld,.                | ,             |                 |
|      | k:=  2;                       |               | /               |
|      | (1)  perform  (*)  for /=&I;  |               |                 |
|      | if 4dke2dk  <3a;-,            | -4;1;,,_  ,,  | go  to  (2);    |
|      | perform  (*)  for I = k -     | 2,....  1;    |                 |
if k = n, terminate;
|     | k:=  k+I;                        |     |     |
| --- | -------------------------------- | --- | --- |
|     | go  to  ( 1 L                    |     |     |
|     | 4-l  :=  (dk-zdk+~:.lr-,)/d~.l;  |     |     |
(Cl
|     | ifkz2,  then k:=       | k-l;  |     |
| --- | ---------------------- | ----- | --- |
|     | go  to  (1);           |       |     |
|     | (*)  if 2 I&,,( > d,,  | then  |     |
r :=  integer nearest to &Jd,;
|     | b, := be-rb,;      | uk := u,-rru,;     |     |
| --- | ------------------ | ------------------ | --- |
|     | A,,  :=  &,-rA,,,  | for j=  l,..., I-  | 1;  |
|     | A,,, : =  &,  -    | rd,.               |     |

331
DIOPHANTINE  EQUATIONS
(3.1),  (3.2),  and  (3.3)  to the  corresponding  lines  in  the  original  algorithm,
except  the lines  (A),  (B),  and  (C),  which  will  be explained  below.
We added  a few lines  to the algorithm,  in  order  to compute  the matrix  of
the  transformation  from  the  initial  to  the  reduced  basis.  Let  C  be  the
matrix  with  column  vectors  b,,...,  b,, (we say: the  matrix  associated  to  the
basis  b, ,..., b,),  and  let  B  be the  matrix  associated  to  the  reduced  basis
computed  by the  algorithm.  Then  we define  this  transformation  matrix  Y
by  B = CV.  More  generally,  let  U be the  matrix  of a transformation  from
some  C,  to  C,  so C = C,,U.  Denote  the  column  vectors  of  U by u, ,..., II,,.
All  manipulations  in  the  algorithm  done  on  b, ,..., b,  are  also  done  on
UI ,**-, u,.  Then  the algorithm  gives as output  matrices  B and  u’,  such that
B is associated  to  a reduced  basis, B = CV,  and  u’  = UV.  (Note  that  V is
not  computed  explicitly).  Hence  B = CU-’  U’ = Co U’,  so u’  is the matrix  of
the  transformation  from  C,  to  B. In  particular,  if  U = I,  then  C = Co and
U’=  v.
| We  now explain   | lines            | (A),  (B),  and  (C).  |        |
| ----------------- | ---------------- | ---------------------- | ------ |
| (A)  From         | [IS],  (1.2) it  | follows  that          |        |
| Define  for j=O,  | l,.,.,  i-       | 1,                     |        |
|                   | ci(j)=djbi-      | .f  $f&                | &k~k.  |
|                   |                  | k=l  k-1  k            |        |
Then  c,(O) = bi, and  cj( i -  1) = ci.  The  ci( j)  is exactly  the vector  computed
| in  (A)  at the jth  | step, since  |     |     |
| -------------------- | ------------ | --- | --- |
I
|     | tdjc,(j-  l)FA,jcJ)ldj-  |     |     |
| --- | ------------------------ | --- | --- |
J-1
|     | zdjb,-  | C  A  AikCk-A  | n;,.jCj=ci(j).  |
| --- | ------- | -------------- | --------------- |
k=l  dk-,dk  ’
J-1  I
This  explains  the recursive  formula  in  line  (A).  It  remains  to  show that  the
occurring  vectors  q(j)  are integral.  This  follows  from
|                     | d,  i    | -!-              |           |
| ------------------- | -------- | ---------------- | --------- |
|                     |          | Ai,kCk=dj  i     | P;,kbk*,  |
|                     | k=l      | h-,4  k=l        |           |
| which  is integral  | by  [9,  | p. 523, 1. 111.  |           |
(B),  (C)  Note  that  the third  and  fourth  line,  starting  from  label  (2), in
the  original  algorithm  are independent  of the  first,  second,  and  fifth  line.
Thus  a permutation  of these lines  is allowed.  We  rewrite  the  first,  second,
641126/3-l

332
|     |     |     | 13.  M.  M.  | DE  WEGER  |     |     |
| --- | --- | --- | ------------ | ---------- | --- | --- |
and  fifth  line  as  follows,  where  we indicate  variables  that  have  been
changed  by a prime,
| B; - 1 : =  | B, + ,L&      | ~, B,  , ;  |     |     |     | (3.4)  |
| ----------- | ------------- | ----------- | --- | --- | --- | ------ |
| B;:=        | B,m,B,/B;p,;  |             |     |     |     | (3.5)  |
(3.6)
| /L;,~-,  :=  | p+,Bk-,IB;.  | -1:  |     |     |     |     |
| ------------ | ------------ | ---- | --- | --- | --- | --- |
(3.7)
| i4.k - I :=  | &k-l~,.k-l+(l  | -pk.k  |     | I&k~I)/h,k;  |                         |     |
| ------------ | -------------- | ------ | --- | ------------ | ----------------------- | --- |
|              |                |        |     |              | for i = k +  l,..., n.  |     |
(3.8)
| p1.k  : =  | pLi,k  -  | I -  pk,k  I pi.k  |     |     | 1   |     |
| ---------- | --------- | ------------------ | --- | --- | --- | --- |
The  d, remain  unchanged  for  i = 0, l,..., k -  2, and  by  (3.5)  also  for  i = k.
| Now,  (3.4)  | is equivalent  | to    |     |        |      |     |
| ------------ | -------------- | ----- | --- | ------ | ---- | --- |
|              |                | d;-,  | dk  | A:,-,  | h-1  |     |
(3.9)
|                  |     | d,                 | >=clfi+K  |     | d,mz’  |     |
| ---------------- | --- | ------------------ | --------- | --- | ------ | --- |
| which  explains  |     | (C).  From  (3.6)  | we find   |     |        |     |
.I
|                         |            | lAb=,, =---I   | j.h.k           | I 4          | , 4  2        |     |
| ----------------------- | ---------- | -------------- | --------------- | ------------ | ------------- | --- |
|                         |            | 4  I           |                 | 4  I  dk     | 7 d;.  , ’    |     |
| hence &.&               | , remains  | unchanged.     |                 | From  (3.7)  | we obtain     |     |
| whence, by multiplying  |            | by d,          | ~, d;, _ , and  |              | using  (3.9)  |     |
dk  , 3.i.k-  , = &.A-
= &,k
| Finally,  | from  (3.8)  | we see  |     |     |     |     |
| --------- | ------------ | ------- | --- | --- | --- | --- |
and  (B)  follows.
In  our  applications  we often  have  a lattice  r,  of which  a basis is given
such that  the associated  matrix,  1A sa y, has the  special  form
0
|     |     | Acoy t  |     |      | 1,    |     |
| --- | --- | ------- | --- | ---- | ----- | --- |
|     |     |         | 8,  | ...  | 8,    |     |

333
|     | DIOPHANTINE  | EQUATIONS  |
| --- | ------------ | ---------- |
where the  13,a re large  integers  (they  may  have  several hundreds  of digits).
We can compute  a reduced  basis of this lattice  directly,  using  the matrix  A
itself  as input  for the  L3-BRA.  But  it  may  save time  and  space to  split  up
the  computation  into  several  steps with  increasing  accuracy,  as follows.
Let  k be a natural  number  (the  number  of steps),  and  let  1 be a natural
number  such  that  the  fIi  have  about  kl  (decimal)  digits.  For  i=  l,..., n,
| j =  I,..., k,  put  |            |                |
| -------------------- | ---------- | -------------- |
| and  define  $I”     | by         |                |
|                      | fl(.i+l)=  | 1O’Q!jJ+$)jJ.  |
|                      | I          | I              |
Thus,  the  +I”  are  blocks  of  1 consecutive  digits  of  Oi.  Define  for  the
relevant  j,
1
E=  0’
i
| Then  it follows  | at once that  |               |
| ----------------- | ------------- | ------------- |
|                   | Ai+,          | = EA, +  Yj.  |
Note  that  A,  = A, since elk’ = Bi. Put  UO = Z, C, = A,.  For  some j 2  1 let C,
and  U,-  ,  be  known  matrices.  Then  we apply  the  L3-BRA  to  C=  C,,
| Ii  = U, _, . We thus  | find  matrices  | B, and  U, such that  |
| ---------------------- | --------------- | --------------------- |
Bj=  CjU,:‘,  U,.
Now  put
|     | c I+1 = EBj+  | !P,Uj.  |
| --- | ------------- | ------- |
By  induction  the  matrices  B,,  C,,  and  U,  are  well  defined  for  j=  l,..., k.
Note  that

334
R.  M.  M.  DE  WEGER
so  the  C,U,  I,  satisfy  the  same  recursive  relation  as  the  A,.  Since
|                | have  C,U,  | !,  = A, for all  | j.  Hence  |
| -------------- | ----------- | ----------------- | ---------- |
| C, U;’  = A,,  | we          |                   |            |
|                | Bi=         | C,lJmml, U,=      | A,U,.      |
and  it  follows  that  B,  and  A,  are associated  to  bases of the  same  lattice,
which  is ZY Moreover,  since B,  is output  of the L3-BRA.  it  is associated  to
| a reduced  | basis of f.  |     |     |
| ---------- | ------------ | --- | --- |
Let  us now analyse  the computation  time.  For  a matrix  A4 we denote  by
L(M)  the maximal  number  of (decimal)  digits  of its entries.  If the L3-BRA
is applied  to a matrix  C, with  as output  a matrix  B, then  according  to the
experiences  of Lenstra,  Odlyzko  (cf. Lenstra  [ 10, p. 71) and  ourselves,  the
computation  time  is  proportional  to  L(C)3  in  practice.  Since  B  is
| associated  | to  a reduced  basis,  | we have  |     |
| ----------- | ---------------------- | -------- | --- |
‘Olog(det(r))/n.
L(B)  ‘v
In  our  situation,  L(A,)  2: fj, L( Y,) N 1, and  since det(Bj)  = det(A,)  = Bi”,  we
have  L(B,)  2: lj/n.  Put  B,=  (b$j’),  U, = (u:,i’).  Then  by  B,=  A,U,  and  the
special  shape of A,  we  have b,(, ,j ) = ~fjh) for i =  l,..., n -  1, h =  I,..., n, and
| It  follows  | that              |     |     |
| ------------ | ----------------- | --- | --- |
|              | L( U,)  N L(B,).  | So  |     |
Instead  of applying  the L3-BRA  once with  A  as input,  we apply  it k times,
with  Cl,...,  C,  as input.  Thus  we reduce  the computation  time  by a factor
For  k  between 2.5n and  3n this  expression  is maximal,  about  0.4n2. So the
reduction  in  computation  time  is considerable.  The  storage  space that  is
required  is also reduced,  since the largest  numbers  that  appear  in the input
| have I( 1 + ((k  | -  1)/n))  digits.  |     |     |
| ---------------- | ------------------- | --- | --- |
We use the L3-BRA  for finding  a lower  bound  for the length  of the non-
zero vectors  of a lattice  f.  Let  1.1 denote  the euclidean  length  on  [w”. Put
| Then  the following  | inequality  | holds  (cf. [9,  | (l.ll)]).  |
| -------------------- | ----------- | ---------------- | ---------- |

335
|     | DIOPHANTINE  | EQUATIONS  |     |
| --- | ------------ | ---------- | --- |
3.1.  (Lenstra  Let  b, ,..., b,  be a  reduced basis of  the
| LEMMA             | et  al.).  |     |     |
| ----------------- | ---------- | --- | --- |
| lattice IY  Then  |            |     |     |
l(f)>,2-  (n-l)/2 (b,l,
In  some  applications  we want  to  compute  all  vectors  in  a lattice  with
length  bounded  by  a  given  constant.  To  do  this  we employ  a  recent
algorithm  of Fincke  and  Pohst  [7],  in  combination  with  the L3-BRA.
|     | 4.  A DIOPHANTINE  | INEQUALITY  |     |
| --- | ------------------ | ----------- | --- |
Let  p, <  . . . <pr  be prime  numbers,  where  t > 2. Let  S be the  set of all
| positive  integers  | composed  of these primes  | only,         | so           |
| ------------------- | -------------------------- | ------------- | ------------ |
|                     | S=  {p;1...p.$x,~Z,        | x,20  for i=  | l,...,  t}.  |
Let  0 < 6 < 1 be a fixed  real  number.  We  study  the diophantine  inequality
O<x-y<yb
(4.1)
in x, y E S. For  a solution  x, y of (4.1), the finitely  many  z E N for which  zx,
zy is also a solution  of (4.1) can be found  without  any difficulty.  Therefore
| we may  assume that  | (x, y) =  1. Put  |     |     |
| -------------------- | ----------------- | --- | --- |
Tijdeman  showed  that  there  exists  a computable  number  c, depending  on
| p, only,  such that  | for  all  x, y E S with  | x > y 2 3,  |     |
| -------------------- | ------------------------ | ----------- | --- |
x -  y ’  Yl(h2  Y 1’
(cf. Shorey  and  Tijdeman  [ 18, Theorem  1.11).  Thus,  for  any  solution  of
(4.1)  a bound  for  X  can  be computed,  and  we do  so in  Section  4.A.  In
Sections  4.B  and 4.C we show how to  reduce  such an upper  bound,  in the
| cases t = 2 and  | t 2 3 respectively.  |     |     |
| ---------------- | -------------------- | --- | --- |
4.A.  Upper Bounds
| THEOREM  | 4.1.  In the above notation, put  |     |     |
| -------- | --------------------------------- | --- | --- |
C  -29”“t’14max(1,
&)  logp,~~~logp,log(elogp,~,)/(1-6),
4-
| C5 = 2 log 2/logp,                      | + 2C, log(eC, logp,).  |      |     |
| --------------------------------------- | ---------------------- | ---- | --- |
| Then the solutions of (4.1) satisfy X<  |                        | C,.  |     |

336
|     |     |     | H. M. M. IX  | WFGER  |     |     |     |
| --- | --- | --- | ------------ | ------ | --- | --- | --- |
Ptmji  If y 6 $Y, then ~1”>  .Y -J> 3~:  which  contradicts  j’ 3  1. So J > 4.~.
| Put  | n = log(.u/jl),  | then       |       |              |     |       |        |
| ---- | ---------------- | ---------- | ----- | ------------ | --- | ----- | ------ |
|      |                  | O<A<X/J’-  | 1 <F  | ”  ,$‘<($r)  | ”   | ‘)‘.  | (4.2)  |
By s = max( .q y ) 2 p.Fq we obtain
|     |     |     | ()<A  <21-  | ?)-(I  -iiM,  |     |     |     |
| --- | --- | --- | ----------- | ------------- | --- | --- | --- |
(4.3 1
We  apply  Lemma  2.1  to  A,  with  n = t,  q = 2.  Since  p, 2 3  we  have
| Vi = log pi  | for i 3 2. Thus  |     |     |     |     |     |     |
| ------------ | ---------------- | --- | --- | --- | --- | --- | --- |
n>exp{-(logX+log(elogp,))C,(l-J)logp,}.
| Combining  | this  | with  (4.3)  | we find  |     |     |     |     |
| ---------- | ----- | ------------ | -------- | --- | --- | --- | --- |
X~C,log(elogp,)+log2/logp,+CC,logX.
The  result  now follows  from  Lemma  2.3, since C, > e2.  1
|     |     | With  t=2,  | 2<p,,<199  | and  S=$,  | we have  | C,<2.3Ox  | 10”  |
| --- | --- | ----------- | ---------- | ---------- | -------- | --------- | ---- |
EXAMPLES.
and  C,<1.97x  1019.  With  t=6,  2<p,<l3  and  S=+  we  find
| C, < 8.37 x 1O33a nd  |     | C, < 1.35 x 1036.  |     |     |     |     |     |
| --------------------- | --- | ------------------ | --- | --- | --- | --- | --- |
4.B.  The Case t = 2
In  this  section  we work  out  the  example  t = 2, 2 <pi  < 199 and  6 = &.
We find  all  solutions  of (4.1) with  these parameters,  thus extending  a result
of Cijsouw,  Korlaar,  and  Tijdeman  (Appendix  to  Stroeker  and  Tijdeman
| [20]).  | We  write  |     |     |     |     |     |     |
| ------- | ---------- | --- | --- | --- | --- | --- | --- |
n=Ix,logP,-.Glogp,l,
| where x1, x2 are both  |     |     | positive  integers.  | We assume  | that  |     |        |
| ---------------------- | --- | --- | -------------------- | ---------- | ----- | --- | ------ |
|                        |     |     | p;>                  | 1025,      |       |     | (4.4)  |
since it  is easy to find  the  remaining  solutions.  Let  logp,/logp,  have  the
| simple  | continued           | fraction   | expansion           |                      |     |                  |     |
| ------- | ------------------- | ---------- | ------------------- | -------------------- | --- | ---------------- | --- |
|         |                     |            | logp,/logpz         | = 10; a,,  az,...l,  |     |                  |     |
| and     | let  the converge&  |            | ~,,/q,, be defined  | by                   |     |                  |     |
|         | r -,-- -1           | 3  ro --   | 0,  r”=a,r,-,       | +r,-,,               |     |                  |     |
|         | 4-1 =o,             |            |                     |                      |     | (n = 1, 2,...).  |     |
|         |                     | qo=        | 1,  qn=anqn-l+qn-2  |                      |     |                  |     |

|     |     | DIOPHANTINE  | EQUATIONS  |     | 337  |
| --- | --- | ------------ | ---------- | --- | ---- |
It  is well known  that  is a convergent  of a real  number  CI if
r/q
|     |     | la -  rlql  | < 1/2q2,  |     |     |
| --- | --- | ----------- | --------- | --- | --- |
and  that  a11 convergents  r,/q,,  of a = [ao;  a,,  a,,...]  satisfy
|     |     | + 2) qt, < )a -  | r,/qnl  -c l/a,+  | lqz.  | (4.5)  |
| --- | --- | ---------------- | ----------------- | ----- | ------ |
MatI  + 1
We  assume  that  (x,,  x2) = i.  We  now have the  following  criteria.
may
4.2.  Assume (4.4).
LEMMA
(a)  If  (4.3)  holds for  some x1,x2,  then x2=rk,  x,=qk  for  some
k 6 92, and
1 l%P*
a,+,+2>py”--.
qk  2l”O
| (b)  If for  | some k  |     |     |     |     |
| ------------ | ------- | --- | --- | --- | --- |
1 l%P,
|     |     | ak+,  >pq’/”  | -  -   |     |     |
| --- | --- | ------------- | ------ | --- | --- |
|     |     |               | 2’/10  | ’   |     |
qk
| then (4.3) holds for  | x2 = rk,  | xl  = qk.  |     |     |     |
| --------------------- | --------- | ---------- | --- | --- | --- |
Proof:  First  we show  that  x, > x2,  hence  X=  x, . Namely,  if x,  < x2,
then
| A =xzlogp,-x,             |                      | logp,>X(logp,-logp,)~Xlog~>O.OIO1  |                 |            | x.     |
| ------------------------- | -------------------- | ---------------------------------- | --------------- | ---------- | ------ |
| From  (4.3)               | and  (4.4) we infer  |                                    |                 |            |        |
|                           | 0.0101 d 0.0101 x<   |                                    | A < 2”‘010-5’2  | < 0.0034,  |        |
| which  is contradictory.  |                      | Next  we prove                     | that            |            |        |
|                           |                      | p;y”O > 3.1 x.                     |                 |            | (4.6)  |
Namely,  suppose  the  contrary.  Then  2x”o<  3.1 X,  and  it  follows  that
X < 80. This  contradicts  3.1 X2  pF”O > 105’*. Now,  (4.3)  is equivalent  to
(4.7)

 cc
|  ”, |     |     |     |  P  z  r |  s  m  2 |  %  % |     |     |     |
| --- | --- | --- | --- | -------- | -------- | ----- | --- | --- | --- |
 atled  43512.0  23884.0  60982.0  57504.0  45722.0  49664.0  21594.0  61454.0  14992.0  49104.0  39223.0  61781.0  30784.0  95258.0  89808.0  86588.0  23588.0  95167.0  24978.0  28267.0  06568.0  49578.0  34788.0  34398.0  26898.0  86288.0  65688.0  95048.0  58798.0  86588.0  04098.0  63598.0  08598.0
|     |  00000.0 |     |     |     |     |     |     |  '4688.0 |     |
| --- | -------- | --- | --- | --- | --- | --- | --- | -------- | --- |
 :~%0"
|     |  :;P  9  52  72 |  121  121  521  342 |  163  925  7912  9022 |  9022  9886   |                      |                                                    |                      |                             |                                    |
| --- | --------------- | ------------------- | --------------------- | ------------- | -------------------- | -------------------------------------------------- | -------------------- | --------------------------- | ---------------------------------- |
|     |                 |                     |                       |  92992  16723 |  14224  76720  94530 |  14093  16166  14093  39473  18020  75050  31489   |  31489  14143  92850 |  99316  94248  13094  31976 |  94031  90258  12112  10414  12112 |
|     |                 |                     |                       |               |                      |  12322  57723  75088  06230  86740                 |  86740  82906  75679 |  19724  23132  48170  28076 |  55630  47073  18134  60033  18134 |
|     |                 |                     |                       |               |  31911  34036        |  92252  13312  92252  42153  85639 3  37479  99415 |  99415  41496  05002 |  66853  84116  05848  85178 |  74788  04653  14113  57611  14113 |
 1
|        |      |     |       |             |  I    |  2  3  2  2  9  1I |  11  11  21 |  21  12  54  85 |  471  053  894  115  894 |
| ------ | ---- | --- | ----- | ----------- | ----- | ------------------ | ----------- | --------------- | ------------------------ |
|  )a3.4 |  2x. |     |  :  2 |  2  2  2  2 |  4  9 |                    |             |                 |                          |
 meroehT(
|     |  3  5  3 |  11 |  31 |     |     |  91 |     |     |     |
| --- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
 ZP  11  :  z:  ’7t  38  371  181  ;i  941  38  38  751  98  391  791  791  ::  991  34  17  ::  ;:1  95  361
 II
 ELBAT  2j  521  821  821  652  343  215  7812  7812  7912  9586  86723  94401  84258  84258  52651  98299  34137  14143  52187  52187  12302  16127  52609  31406  14096  38376  38376  17739
|     |  ’;P |     |     |  19792 |  71584  42624      |  16166  73950                                        |                      |  92850                      |                                    |
| --- | ---- | --- | --- | ------ | ------------------ | ---------------------------------------------------- | -------------------- | --------------------------- | ---------------------------------- |
|     |      |     |     |        |  726  86099  97953 |  09194  63189  63189  01975  65836  92308  35815     |  82906  05598  05598 |  75679  02344  53689  35774 |  49771  45023  46391  46391  29948 |
|     |      |     |     |        |  98521  14826 1    |  13312  97152 2  97152  81483  73739  75409 9  98893 |  41496  29029  29029 |  05002  26419  27949  46406 |  26719  87418  63630  63630  20744 |
|     |      |     |     |        |  1                 |  2  2  2  3  11                                      |  11  11  11          |  21  12  95                 |                                    |
|     |      |     |     |        |                    |                                                      |                      |  54                         |  771  353  405  405  505           |
 9
|     |     |     |     |     |     |     |  32  32 |  :;  :: |  11  21  ::  71 |
| --- | --- | --- | --- | --- | --- | --- | ------- | ------- | --------------- |
 it
 lP  3  13  2  31  2  1  91  2  2  5  31  71  :6  :  92  32  11  5  ;:  ::  11

|     |     |     |     |     |  2    |  2  m |     |  - :. |
| --- | --- | --- | --- | --- | ----- | ----- | --- | ----- |
|     |     |     |     |     |  g  2 |       |     |       |
 87558.0  58988.0  80798.0  01798.0  22768.0  31038.0  08688.0  08578.0  14488.0  44878.0  07198.0  12798.0  99738.0  61998.0  00898.0  86398.0  82898.0  17078.0  14948.0  88788.0  33988.0  09398.0  55798.0  87068.0  91398.0  20498.0  15148.0  30968.0  62398.0  90768.0  19798.0  06098.0  60198.0
 10481  11371  72377  10041  39052  96375  14421  19522  32769  99120  11928  16508  15503  39545  18699  16503
 38376  10414  14484  16794  18619  14600  70545  78879  79519  94319  52604  94062  10015  18436  99716  12392  94650  10899  16120  10899  35174  12530  78370  99120
 46391  26171  58873  13551  82949  40211  49975  33759  50709  63105  58176  34577  44075  88555  44075  84231  30412  59106  40900  15015  15908  88814  87133  76989  87133  68713  97115  37683  95723  36538  11239
|  60033 |  06748  53287 |  10242  39068  12739  10269 |  19164 |  13850 |     |     |     |     |
| ------ | ------------- | --------------------------- | ------ | ------ | --- | --- | --- | --- |
 63630  57611  30923  87266  71953  56639  12954  91473  47457  29530  78913  89209  86214  45212  76232  55186  11464  13201  21607  33059  46733  59648  19491  59648  51586  62565  81364  69326  58459  13163  97479  13975  10086  13975  47261  38511  53394  40683  74257  90534
 405  115  055  787  208  1511  8381  9542  4958  9629  19163  25273  24137  26401  85579 2  89283  51498  30152  99906  77626  08478  69583  72292  69583  53427  30409  40425  26606  77883  33523  10247  49714  76654  49714  47761  30317  58395  98763  36835  63987
|     |     |     |  I  3 |  4  9  45  16 |  39                  |                                   |                                                   |                             |
| --- | --- | --- | ----- | ------------- | -------------------- | --------------------------------- | ------------------------------------------------- | --------------------------- |
|     |     |     |       |               |  773  973  773  0932 |  9642  58241  08512  81123  86789 |  41432 1  31839 1  23839 1  31839 1  10552  14536 |  95023  19811  98920  15241 |
 2  321  785
 52336  28270 5  37694
 5L
 ;1  lF
|     |         |  ;     |                 |     |             |         |  :: |         |
| --- | ------- | ------ | --------------- | --- | ----------- | ------- | --- | ------- |
|     |  11  21 |  9  11 |  :2  01  01  41 |  ;  |  01  41  01 |  22  41 |  35 |         |
|     |         |        |                 |  :; |  2          |  ;f  :: |     |         |
|     |  ::1    |  ;:1   |                 |     |             |         |     |         |
|     |         |        |                 |     |  71         |         |  3  |  17  98 |
 32  95  14  181  701  991  721  :9  101  92  191  991  :”4  151  I  181  14  181  ;:1  361  ::  191  991  991  ::1  :;
 17739  17739  70048  12148  12148  67964  94416  30321  33973  80857  30468  23230  46460  90295  65852  94841  14645  52651  93958  16984  29372  86590  86590  16120  38009  31440  14874  74701  70673  14811  14247  61889  61889  32769  94236  42242  34635  88620  40512  12550
 29948  29948  23804  82875  82875  86064  71554  04805  31839  74586  70717  19147  28384  32151  82539  32222  16276  58745  12084  68990  40929  71617  71617  88555  59257  72930  45498  36677  86279  74901  22636  25976  25976  76989  87808  19984  59788  61538  82186  15359
 20744  20744  68545  86600  86600  05129  08738  12951  19514  30273  73699  41884  92619  31989  71509  99837  52409  16475  87758  86514  37569  59268  59268  19491  16032  54370  71648  55570  71318  16708  61712  60438  60438  10086  52296  72083  10024  47007  89506  62512
 505  505  855  997  997  2511  2281  2742  0568  3229  27463  39863  68737  81490 1  74159  65493  85219  22313  68308  01623  23144  13987  13987  72292  92399  92546  68806  36939  55750  57623  41911  31131  31131  76654  09204  58293  06360  41141  71921  69326
|     |     |     |  2  3 |  4  9  45  16 |  49                  |                                   |                                                   |                             |
| --- | --- | --- | ----- | ------------- | -------------------- | --------------------------------- | ------------------------------------------------- | --------------------------- |
|     |     |     |       |               |  773  773  973  2932 |  0742  75241  63512  99123  79489 |  57312 1  82439 1  82439 1  23839 1  39352  00497 |  13044  10035  90042  62082 |
 2  321  785
 28336  06070 5  39205
|        |  06  |        |        |              |  51 |  4‘:   |  09  ;Ji |  51 |
| ------ | ---- | ------ | ------ | ------------ | --- | ------ | -------- | --- |
|        |  ::; |  :2 71 |        |              |     |        |          |     |
|  : 7:1 |      |        |  ; :86 |  i i f03  :: |  z: |  : :12 |          |     |
 i:
|      |       |  01  11  56 |  66  24 |        |     |     |  61  48  48 |  201  82 |
| ---- | ----- | ----------- | ------- | ------ | --- | --- | ----------- | -------- |
|  :’1 |  7  2 |             |         |  5  ;1 |     |     |             |          |
 ;i  2  31  2  ;  2  :  311  35  2  2  2  14  3  :  2  2  :  :4  :  31
|     |     |     |     |     |     |  x1 |  :: |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

 4351 2.0
 atled  23884.0  oOOo4.0  60982.0  57504.0  45722.0  67804.0  49664.0  21594.0  61454.0  70064.0  70694.0  07084.0  48114.0  14992.0  49104.0  39223.0  26703.0  90363.0  95258.0  82698.0  79558.0  68938.0  23588.0  70548.0  59098.0  45198.0  69378.0  26898.0  69098.0  65688.0  09618.0  54888.0  53788.0
 ooooo.
|  9  52  72  :51 |  121  521  522  342  163  925 |  4671  7912 |  9022 |     |     |
| --------------- | ----------------------------- | ----------- | ----- | --- | --- |
 ’;P  5202  9022  35605  14897  76720  67162  94446  00000  16166  67178  00000  10619  73950  92850  ooooo  94248  12302  94248  67565
 Et
|     |     |     |  2  41831     |  25898  00005  15806                        |  92308  23132  23132  06347                      |
| --- | --- | --- | ------------- | ------------------------------------------- | ------------------------------------------------ |
|     |     |     |  13740        |  09194  96844  00000                        |  75679  0oooo  02344                             |
|     |     |     |  31911  38651 |  75135  21359 1  13312  43076  00690  04041 |  75409  05002  07417  84116  26419  84116  43025 |
|     |     |     |  1            |  1  2  3  4  8                              |  9  21  71                                       |
|     |     |     |  I            |                                             |  12  12  12  63                                  |
 )b3.4  2x.
 meroehT(
 2P
 III
 ELBAT  ’;P  ;2  23  23  %1  821  821  612  652  343  215  4201  6921  8271  8402  7812  7812  7912  15651  27817  65877  65877
|     |     |     |  52605  63991  42624  42624 |  42096  51395  84258  67926 |  52187  48918  12302  86936 |
| --- | --- | --- | --------------------------- | --------------------------- | --------------------------- |
 OOOoooOOoOOOOOOo1
|     |     |     |  2  86099       |  13411  38605  00448  49618  47649                |  05598  49058  02344  30460  30460  98107 |
| --- | --- | --- | --------------- | ------------------------------------------------- | ----------------------------------------- |
|     |     |     |  86099          |  63189                                            |                                           |
|     |     |     |  98521  98521 1 |  86125  91649 1  97152 2  51656 3  42711  05392 8 |  29029  93410  26419  59639  59639  97820 |
|     |     |     |  I              |  I  4                                             |  11  81  63                               |
 12  12  12
 o“:
 1 x
 :  :  ::  :  8  3  9  01  4  :1  7  1  11  ::  02  51  :;  32  45  :;  12  55
 IP

|     |     |     |  1~   |     |  m    |  ;       |     |     |     |
| --- | --- | --- | ----- | --- | ----- | -------- | --- | --- | --- |
|     |     |     |  3  2 |  8  |  3  s |   5 E  3 |     |     |  &  |
 67088.0  65688.0  13688.0  57588.0  87558.0  80798.0  97558.0  61298.0  93768.0  27898.0  41498.0  29858.0  12798.0  10178.0  00898.0  68478.0  83698.0  39978.0  03788.0  36868:0  59688.0  86398.0  17078.0  62198.0  34948.0  09398.0  20498.0  30968.0  19978.0  61578.0  88098.0  92898.0  05288.0  43288.0
|  91678.0 |  79478.0 |  01798.0 |     |     |     |     |     |     |     |
| -------- | -------- | -------- | --- | --- | --- | --- | --- | --- | --- |
 ;;;;g
 OOOOO
 67567  71862  71862  57864  00000  16491  38376  14484  16794  12148  16794  30321  18253  84674  18253  52604  00000  18436  12392  63510  72377  16984  94650  46483  14090  16120  35174  39488  18043  96375  32769  11928  44770  86727  00000  10259  3@000  94660
|     |     |     |     |  OOOOO |     |     |     |     |  OOOOO |
| --- | --- | --- | --- | ------ | --- | --- | --- | --- | ------ |
 72847  71156  73156  03737  0OOW  19377  46391  26171  58873  82875  58873  04805  00485  97942  00485  19164  00000  49975  63105  80453  13850  68990  34577  43776  62471  88553  84231  07035  97788  15015  76989  68713  24532  89317  00000  83292  80281
|     |     |  12951 |  24111 |  13201 |  8.9678 |  31491  19491 |     |     |  OOOOO |
| --- | --- | ------ | ------ | ------ | ------- | ------------- | --- | --- | ------ |
 47024  01245  01245  51945  52656  73274  63630  30923  87266  86600  87266  00259  00259  89209  00526  76232  00046  21607  86514  46733  68935  51586  18159  55264  58459  10086  47261  39569  04921  00000  43685  18060
 24  05  05  69  79  451  405  787  997  787  2742  2856  2056  2856  94323  77883  47761  00481  43313  00481
 Oi,  25273  04144  85579  88017  30152  56092  09906  01623  08478  52909  72292  53427  76264  10258  76654  50653  59815  89437
|     |     |     |  2  |  2  6  9 |  14  45  16 |  39  031  881  973 |  0932  4333  97791  81123 |  23839 1  08248  28649 |  96897  85516  96897  53339 |
| --- | --- | --- | --- | -------- | ----------- | ------------------ | ------------------------- | ---------------------- | --------------------------- |
 10552
|              |         |     |             |     |     |     |     |  2  01  22 |  171  171  171  95252 |
| ------------ | ------- | --- | ----------- | --- | --- | --- | --- | ---------- | --------------------- |
|  01  ::  ,:: |  31  31 |     |  31  21  82 |     |     |     |     |  12        |  71  81               |
|              |         |  :: |             |  i: |     |     |     |  ::        |  ,::                  |
 95075  70799  75709  67128  57864  42221  17739  70048  61820  61820  12148  67563  84674  52609  52609  23230  79350  65852  10290  52651  52656  93958  61279  29372  00000  48745  86590  38009  52609  97932  70673  61889  94236  15203  44502  10259  67185  67185  57395
 22643  98905  04103  61666  03737  87555  29948  23804  63503  63503  82875  73023  97942  82175  82175  19147  31806  82539  00652  58745  74839  12084  45184  40929  00000  80858  71617  59257  87805  19853  86279  25976  87808  81402  22845  83292  68201  68201  33496
 89250  45130  98581  59824  51945  90865  20744  68545  22037  22037  86600  78251  24111  53804  53804  12422  71509  39499  16475  63221  87758  64412  37569  74139  59268  16032  13066  71318  60438  27388  43685  95224
|     |     |     |  41884 |     |     |  00000 |  69700 |  52296  94189 |  95224  16884 |
| --- | --- | --- | ------ | --- | --- | ------ | ------ | ------------- | ------------- |
 24  05  15  59  69  551  505  855  987  987  997  1842  2056  8656  8656  39863  96534  74159  94727  22313  54593  68308  24904  23744  00270  56498  13987  92399  37652  55691  55750  31131  09204  33495  68829  43313  84799  84799  32404
 2  2  6  9
|     |     |     |     |     |  14  45  16 |  49  131  881  773 |  2932  5233  48791  99123 |  82439 1  39352  07438  65859 |  85516  70709  70709  92861 |
| --- | --- | --- | --- | --- | ----------- | ------------------ | ------------------------- | ----------------------------- | --------------------------- |
 2  01
|                 |     |     |     |     |         |         |         |  22  |  171  171  171  15252 |
| --------------- | --- | --- | --- | --- | ------- | ------- | ------- | ---- | --------------------- |
|  ::  51  21  11 |     |     |     |     |  41  71 |  71     |  94  02 |  :”3 |  02  :’3  52          |
|                 |     |     |     |     |         |  i;  :: |  ;:     |  :;  |                       |
|  91  3  25  53  |     |     |     |  :1 |  91     |  !  02  |         |      |  32  51               |
|                 |     |     |  :3 |     |  :3     |         |         |      |  :                    |

342
B.  M.  M.  DE  WEGER
| It  follows  from  | (4.6) that  |     |     |     |
| ------------------ | ----------- | --- | --- | --- |
hence .X,/X  is a convergent  of log p,/log  p2,  say .x2 = rk,  X = qk.  Since qk is
at  least  the  (k + 1)th  Fibonacci  number,  and  by XC  1.97 x lOI  (from  the
examples  at the end of Sect. 4.A),  we obtain  k d 92. The  lemma  now follows
| from  (4.5)  and  | (4.7).  1  |     |     |     |
| ----------------- | ---------- | --- | --- | --- |
To  solve  (4.1)  we computed  the continued  fraction  expansions  and  the
convergents  of  logp,/logpz  exactly,  up  to  the  index  n  such  that
q, ~ , <  1.97 x lOI  < q,!.  Lemma  4.2  guarantees  that  n 6 93. Doing  so, we
| obtained  the  | result,  |     |     |     |
| -------------- | -------- | --- | --- | --- |
(a)
| THEOREM  | 4.3.  The diophantine inequality  |     |     |     |
| -------- | --------------------------------- | --- | --- | --- |
(4.8 1
| with p,,  p2 primes such that p, <p:  |                          | < 200, and                |      |        |
| ------------------------------------- | ------------------------ | ------------------------- | ---- | ------ |
|                                       | x ,, .x,EZ,              | x,22,  .x,>2,  andeither  | S=J  |        |
|                                       | or  6 = 6 and min(p-;I,  | p-z’) > lOI               |      | (4.9)  |
has only the 77 solutions listed in Table II.
(b)  The diophantine inequality  (4.8) with p,,  pz non-powers such that
2 <p,  <p2 < 50 and conditions (4.9),  has on1.v the  74 solutions listed in
Table III.
In  Tables  II  and  III,  the  column  “delta”  gives  the  real  number  with
1~;’ -p’;21 = min(p.;l, ~;z)~~“~. Note  that  in Theorem  4.3 we do  not  demand
(xi,  x2) = 1.  The  numerous  solutions  of  (4.8)  with  6 = &  and
min(p.;‘,  p?) < lOI  can  be found  without  much  effort.  The  computations
for the  proof  of the  theorem  took  35 sec. We  computed  approximations  of
log pi by writing  it  as a suitable  linear  combination  of numbers  of the form
log( 1 + x) for small  x, and evaluating  log( 1 + X) by a Taylor  series, taking
care  to  avoid  mistakes  by  rounding-off  procedures.  Thus  we computed
| explicit  rational  | numbers                | 8,,  0,  with  |     |     |
| ------------------- | ---------------------- | -------------- | --- | --- |
|                     | 8, <logp,/logp,<e,<e,  |                | +E  |     |
for a small  enough  E. Then  as far as the partial  quotients  of the  continued
fraction  expansions  of  8,  and  l32 coincide,  they  coincide  with  the  partial
quotients  aj of log p, /logp,.  It  appeared  to be sufficient  to take  E =  lOPso.

343
|             |        | DIOPHANTINE    |        | EQUATIONS   |     |
| ----------- | ------ | -------------- | ------ | ----------- | --- |
| Note  that  | Lemma  | 4.2. does not  | yield  | a decision  | if  |
1 hP2
|     |     | ak + 1 < pft”’  | --<ak+,+2.  |     |     |
| --- | --- | --------------- | ----------- | --- | --- |
qk  2l”O
Since this  gap is relatively  small,  this  situation  is unlikely  to occur.  We met
only  one  such  a  coincidence,  namely  for  p, = 15,  p2 = 23.  Here,
log15/log23=[0;1,6,2,1,51,...  1,  so  that  a,=51,  r,=19,  q4=22,  and
1522”o &  log  19/2 “‘O = 51.4... E [Sl,  53). We  have  further  /1 = 0.002714... <
0002771-  = 2’/‘015-22/‘o  so  (4.3)  holds.  But  (4.1)  does  not  hold,  since
ldg(1522~2319)/10g(2319j=0.9008...  . This  example  illustrates  that  (4.3)  is
weaker  than  (4.1). Therefore  all found  solutions  of (4.3) have been checked
for  (4.1) as well.
| 4.C.  The Case  | t > 3  |     |     |     |     |
| --------------- | ------ | --- | --- | --- | --- |
In  this  section  we show how the L3-BRA  can be used to reduce an upper
bound  for  the  solutions  of  (4.1)  in  the  multi-dimensional  case. This  will
enable  us to  find  all  solutions  of (4.1)  for given  t >, 3, pl,...,  pr and  6.
Let  s,  v  be  a  solution  of  (4.1).  Put  xi = ord,(x/y)  (i = l,...,  t),  and
X=max  , <, <,  IxJ.  Let  C be an upper  bound  for X, for example,  C = C,  (cf.
Theorem  4.1). Choose  a positive  constants  y E Z, Co E R, and  put
(i =  l,...,  t).  (4.10)
ei = CYCOl og Pi1
Consider  the lattice  Tc  Z’,  generated  by the column  vectors  of the matrix
Y
0
|     |     | A=  | 0  '..  |     |     |
| --- | --- | --- | ------- | --- | --- |
Y
|               |                |               | i  8,          | ...  8, i      |     |
| ------------- | -------------- | ------------- | -------------- | -------------- | --- |
| Put  Ib=x,e,  | +  ...         | +x,0,.  Then  |                |                |     |
| With  this    | notation       | we have       | the following  | useful lemma.  |     |
| LEMMA         | 4.4.  Suppose  | that for      | a solution     | of (4.1)       |     |
14’   c  lx,1
(4.11)
i=l

| 344          |                              |                | U.M.M.DEWEGER  |                  |             |         |
| ------------ | ---------------------------- | -------------- | -------------- | ---------------- | ----------- | ------- |
| COROLLARY    | 4.5.                         | Let X0         | he  u positiw  | number           | such  that  |         |
|              |                              | I(f)3(4r’+(t-  |                | l);s’)‘?X,,.     |             | (4.13)  |
| Then  (4.1)  | has no solutions with        |                | for            | i =  l,...,  t,  |             |         |
|              | 10g(2’-“yC,/t&)/(1-6)10gp,~  |                |                |                  | Ix,/ <X”.   | (4.14)  |
Proof of Lemma1  4.4.  Put  A = log(x/y)  = XI=  1 x, log pi.  Then
/A-yC,A  I =  i  .~,(CK,  log P,l  -  YC” l%P;)  6  .i  I-y,/9
,= I  ,=I
| whence, by  | (4.11),  |        |           |                |     |     |
| ----------- | -------- | ------ | --------- | -------------- | --- | --- |
|             |          | IAl 2  | /;I/-  i  | l-K,\ YC,)>O.  |     |     |
|             |          |        | (  r-1    |                |     |     |
By  (4.2) we infer
XC2  JAI-  “{’  6) < (21  fiyco/(  11, -i,  ,uK,l))‘i”  --n’.
| Now  (4.12)  | follows,  | since pj’gl 6 max(x,  |     | y) =x.  | 1   |     |
| ------------ | --------- | --------------------- | --- | ------- | --- | --- |
Proof of Corollary  4.5.  By x # y we have y # 0. Suppose  that  Ix,/ d X0
for all  i. Then
|               | l(lJ26   | Iy12=y2  | ‘x’  ~2  | + i,’ < (t -  | 1) ?‘Xi  + A’.  |     |
| ------------- | -------- | -------- | -------- | ------------- | --------------- | --- |
|               |          |          | i=  I    |               |                 |     |
| By  (4.3) it  | follows  | that     |          |               |                 |     |
A’>l(f)‘-(t-
1)y2i@4t2X&
and  we infer
IA/-  f,  /xi~~2tXo-tX*=tXo.
i=  1
Now  apply  Lemma  4.4, and  the  result  follows  at once.  1

345
DIOPHANTINE EQUATIONS
We use the corollary to reduce the upper bound C for X as follows.
Choose C,, somewhat larger than (tC)‘. The parameter y is used to keep the
“rounding-off error” lyCO log pi - oil relatively small. (If C,, is large, then
this error is already so small compared to C, that it is safe to take y = 1.)
The ei are integers, and are computed exactly. By the L3-BRA we can com-
pute a lower bound for l(r) (cf. Lemma 3.1). We may expect that this
bound is of size (det(T)) ‘I’, which is about ytC. Thus we may expect that
(4.13) holds with X0= C. Otherwise we may try some larger C,. If (4.13)
holds, then (4.14) gives bounds for Jxil, and thus for X, of size log(C,/C),
which is of size log C. Hence the reduction of the upper bound is con-
siderable indeed. Lemma 4.4 is more precise than its corollary, and
therefore more suitable for reducing a small bound C.
We now proceed with an elaborate example. Let t = 6, p, ,..., p6 = 2 ,..., 13,
and 6 = I. By the example at the end of Section 4.A, we know that X< C
for C = 1.35 x 1036. We take C, = 10Z4’, y = 1. The values of the Bi were
computed exactly. We applied the L3-BRA to the corresponding lattice I-,,
and found a reduced basis c, ,..., c6 with (c, 1> 9.40 x 1039. So Lemma 3.1
yields
I( r, ) > 2 ~ 5’2 x 9.40 x 1o39 > 1.66 x 1039.
This is larger than ,,/% C= 1.64... x 1037, so (4.13) holds with X0 = C.
Hence, by Corollary 4.5,
X< log(2”2 x 10240/6 x 1.35 x lO36)/$ log 2 < 1350.4,
so X< 1350. Next we choose Co = 1032, y = 1, and C = 1350. The reduced
basis of the corresponding lattice T2 was computed, and we found
(c, 1 > 2.71 x 105. Hence I( r,) > 4.79 x 104, which is larger than ,,/% C =
1.64... x 104. So (4.13) holds for X0 = C, and Corollary 4.5 yields
lx,1 < 187, 1x21< 118, 1x31 6 80,
(4.15)
1x41 G 66, 1x51 < 54, IXJ Q 50.
Next we choose Co = 1012, y = 104. We use Lemma 4.4 as follows. If
IA1 > lo6 then (4.11) holds by (4.15) and (4.12) yields
1x11 d67, ix21 G 42, 1x31 6 29,
(4.16)
ix41 d 24, 1x51 < 19, 1x61 d 18.
All vectors in r3 satisfying (4.15) and IL1 < lo6 can be computed with the
algorithm of Fincke and Pohst [7] (we omit the details of the com-

346
|     |     | R.  M.  | M.  DE  WEGER  |     |     |
| --- | --- | ------- | -------------- | --- | --- |
putations).  We  found  that  there  exist  only  two  such  vectors,  but  they  do
not  correspond  to  solutions  of  (4.1).  Hence  all  solutions  of  (4.1)  satisfy
(4.16).  Next  we  choose  C,  = lo*,  7 = 104. If  /iI  > 5 x lo’,  then  (4.12)  yields
|          |             | TABLE   | IV  (Theorem  4.6)  |               |        |
| -------- | ----------- | ------- | ------------------- | ------------- | ------ |
| -1  -11  | -1  0       | 6  0    | 17  71561           | 17  71470     | 91     |
| 0        | 4  5  I     | -6  0   | 17  71875           | 17  71561     | 314    |
| 21  -2   | -2  -1-3    | 0       | 20  97152           | 20  96325     | 827    |
| 1  13    | -1  -3      | -1  -2  | 31  88646           | 31  88185     | 461    |
| 19       | 0  0  -8    | 1  0    | 51  67168           | 57  64801     | 2367   |
| 6        | 2  -I  1-6  | 3       | 88  58304           | 88  57805     | 499    |
| -2  15   | -1  -2      | -4  0   | 143  48907          | 143  48180    | 727    |
| -15      | 0           |         |                     |               |        |
| 11       | 2           | I  1    | 143  50336          | 143  48907    | 1429   |
| 1        | 8  -1  -8   | 0  3    | 288  29034          | 288  24005    | 5029   |
| -22      | 5  1  -I    | 1  3    | 293  62905          | 293  60128    | 2777   |
| 13       | 1  3  -1    | I  -6   | 337  92000          | 337  87663    | 4337   |
| 1        | 2  9  -4    | -4  0   | 351  56250          | 351  53041    | 3209   |
| 3        | 3  0  4     | 2  -7   | 627  52536          | 627  48517    | 4019   |
| -26      | 10  530     |         | 671  10351          | 671  08864    | 1487   |
| 3  -13   | 10  -2      | 0  0    | 781  25000          | 781  21827    | 3173   |
| 8  -2    | -10  4      | 1  1    | 878  95808          | 878  90625    | 5183   |
| 25       | 1  -4  o-5  | 0       | 1006  63296         | 1006  56875   | 6421   |
| -6       | 1  -2  -6   | 0  7    | 1882  45551         | 1882  38400   | 7151   |
| 8  -13   | 0  3-2      | 3       | 1929  14176         | 1929  13083   | 1093   |
| 1  -13   | -3  7       | 2  0    | 1992  97406         | 1992  90375   | 7031   |
| -4  -I   | -4  l-4     | I       | 4392  39619         | 4392  3OOKI   | 9619   |
| -4       | 2  -II  2   | 6  0    | 7812  58401         | 7812  5oooO   | 8401   |
| 16  -3   | 5  1        | -1  -6  | 14336  00000        | 14335  62273  | 37727  |
| -8       | 8  0  -8    | 3  2    | 14758  24779        | 14757  89056  | 35723  |
| -5  -2   | -5  11      | 0  -3   | 19773  26743        | 19773  oooo0  | 26743  |
| -25      | I  1  o-2   | 5       | 40600  88955        | 40600  86272  | 2683   |
| 2        | 0  13  -9   | -2  0   | 48828  12500        | 48827  86447  | 26053  |
-  14  19  -2  -4  1  -1  1 27848  76137  1 27848  44800  31337
| -24  -1  | -2  12-l  | 0   | 1 38412  87201  | 1 38412  03200  | 84001  |
| -------- | --------- | --- | --------------- | --------------- | ------ |
-5  5  10  0  1  -8  2 61035  15625  2  61033  83072  I  32553
2  -4  -9  3  7  -2  2  67363  98612  2  67363  28125  70487
18  7  0  -13  0  2  9  68892  08832  9  68890  10407  1 98425
7  -5  3  -9-3  8  1305  16915  36COO  1305  16881  72831  33  63169
-  10  10  -6  5  -6  4  2834  49801  04623  2834  49760  00000  41  04623

|     |     |     | DIOPHANTINE  |     | EQUATIONS  |     |     |     | 347  |
| --- | --- | --- | ------------ | --- | ---------- | --- | --- | --- | ---- |
There  are  143 vectors  in  r4  satisfying  (4.16)  and  121<  5 x 105. Of  them,  2
correspond  to  solutions  of (4.1),  namely  the vectors  with
|     | (x ,,..., x6) = (7, -5,  |     |     | 3, -9,       | -3,     | 8)  | ,I = 257674,  |          |     |
| --- | ------------------------ | --- | --- | ------------ | ------- | --- | ------------- | -------- | --- |
|     | (x , ,..., x6) = (-      |     |     | 10, 10, -6,  | 5, -6,  | 4)  | A=            | 144817.  |     |
Both  also  satisfy  (4.17).  Hence  all  solutions  of (4.1)  satisfy (4.17).
At  this  point  it seems inefficient  to  choose  appropriate  parameters  Co, y
to repeat  the procedure  with.  But  the bounds  of (4.17)  are small  enough  to
admit  enumeration.  Doing  so, we found  605 solutions  of (4.1). We  cannot
list  them  all  here.  Instead  we give  the  following  result,  from  which  the
reader  should  be able  to find  all  solutions  without  much  effort.
| THEOREM  | 4.6.  | The diophantine  |     |     | inequality  |     |     |     |     |
| -------- | ----- | ---------------- | --- | --- | ----------- | --- | --- | --- | --- |
o<x-y<y’J’
in  x,  yES={2.“...  13”?xi~Z2,  xi20  (i=  l,...,  6))  with  (x,y)=  1  has
| exactly  | 605 solutions.  |        | Among  | those, 571 satisfy  |     |        |           |       |     |
| -------- | --------------- | ------ | ------ | ------------------- | --- | ------ | --------- | ----- | --- |
|          | ord,(xy)        | < 19,  |        |                     |     | d 12,  | ord,(xy)  | < 8,  |     |
ord,(xy)
|                | ord,(xy)  | d 7,          |     | ord,,(xy)   |     | < 5,       | ord,,(xy)  | d 5.  |     |
| -------------- | --------- | ------------- | --- | ----------- | --- | ---------- | ---------- | ----- | --- |
| The remaining  |           | 34 solutions  |     | are listed  | in  | Table IV.  |            |       |     |
The  computation  of  the  reduced  basis  of  rI  took  113 set,  where  we
applied  the L3-BRA  as we described  it in  Section  3, in  12 steps. The  direct
search for the solutions  of (4.17)  took  228 sec. The  remaining  computations
(computation  of the  log pi  up to 250 decimal  digits,  of the reduced  basis of
r2,  and  of the  short  vectors  in  r3  and  r,)  took  8 sec. Hence  in  total  we
used 349 sec. The  numerical  details  can be obtained  from  the  author.
5. A DIOPHANTINE
EQUATION
Let p1 <  ...  <pr  be prime  numbers,  where t > 3, and  let  S be the  set of
all  positive  rational  integers  composed  of those  primes  only.  In  this  section
| we study  | the exponential  |     | diophantine  |     | equation  |     |     |     |     |
| --------- | ---------------- | --- | ------------ | --- | --------- | --- | --- | --- | --- |
x+y=z
(5.1)
in  x, y,  z E S. Without  loss  of generality  we may  assume  that  x, y,  z are
| relatively  | prime.  | For  | any a E S we define  |         |     |            |     |     |     |
| ----------- | ------- | ---- | -------------------- | ------- | --- | ---------- | --- | --- | --- |
|             |         |      | m(u)                 | = ,yy,  |     | or-d,(a).  |     |     |     |
.,
64112613-S

| 348  |     |     | R.M.  | M. DE WEGER  |     |     |
| ---- | --- | --- | ----- | ------------ | --- | --- |
It  was proved  by Mahler  that  m(xyz)  is bounded  for the solutions  of (5.1).
An  explicit  bound  can  be  computed  (cf.  Shorey  and  Tijdeman  [ 18,
Corollary  1.21).  We  do  so  in  Section  5.A.  In  Section  5.B  we introduce
multi-dimensional  p-adic  approximation  lattices,  and  in  Sections  5.C  and
5.D  we show  how  to  reduce  the  found  upper  bound,  and  to  solve  (5.1)
completely,  in  the  cases t = 3 and  t 3 4,  respectively.  We  conclude  with
some  remarks  on  a conjecture  of Oesterlt  and  Masser,  which  is related  to
| Eq. (5.1)    | in  Section  | 5.E.                     |              |      |                |                      |
| ------------ | ------------ | ------------------------ | ------------ | ---- | -------------- | -------------------- |
| 5.A.  Upper  | Bounds       |                          |              |      |                |                      |
| THEOREM      | 5.1.         | In  the above notation,  |              |      | put            |                      |
|              |              |                          | s = [2t/3],  |      | p=p,  “‘P,,    |                      |
|              | V, = max(e,  |                          | log pi)      | (i’  | I,..., t), Q=  | V,p,r+,.‘.  v,,      |
| G,=2,        |              | G,=6,                    | GDx=p,-      |      | 1  ifp,>5,     | G=  ,~~~tGp,llOg~i,  |
.-.
|              |                                |              | C, = 29” + 26ss+4 Q log(e V,  |          |                            | , ).  |
| ------------ | ------------------------------ | ------------ | ----------------------------- | -------- | -------------------------- | ----- |
| Choose p, K  | with 2/(s + 1) < p 6 2, 0 < K  |              |                               |          |                            | put   |
|              |                                |              |                               |          | <  p/2,                    | and   |
|              |                                | E=(P--K)/(l  | +K)(l                         | +PL)(J+  | I),                        |       |
|              |                                |              | (I+l/X)(S+-I),                |          | (8/E)(1+Pc)(S+i),1 61/C},  |       |
k=max{(l6s)
| C,=4(s+  |     | I)(s+‘)kcl+p’GfZ,  |     |     |     |     |
| -------- | --- | ------------------ | --- | --- | --- | --- |
~,=4(~,+~~~~~(~/P,))fl~~Pl~
| c,        | = Cdl%     | c, J2,         |     |         | C,.  = max( C,,  | C,(log  C,)2).  |
| --------- | ---------- | -------------- | --- | ------- | ---------------- | --------------- |
| Then all  | solutions  | (5.1) satisfy  |     | m(xyz)  | < Cl,,.          |                 |
of
ProoJ  If  we consider  instead  of (5.1)  the  equivalent  equation
x f y = 2,  (5.2)
then  we may  assume  that  xy  has at  most  s prime  divisors.  Suppose  that
m(xy)  < 7. Then
|     |     | py(‘)  | d z <  | 2 max(x,  | y) <  2(P/p,  | I’,  |
| --- | --- | ------ | ------ | --------- | ------------- | ---- |
hence
|     |     |     | m(z)  | G ww/P,)‘)/l%  |     | PI 3  |
| --- | --- | --- | ----- | -------------- | --- | ----- |
and it follows  that  m(xyz)  < C,,.  Now  let m(xy)  2 8, and suppose m(z)  > 2.
Then  for some p =pi,
|     | m(z) = ord,(z)  |     | = ord,(  | +x/y  | -  1) = ord,(log,(x/y)).  |     |
| --- | --------------- | --- | -------- | ----- | ------------------------- | --- |

349
|     |     |     | DIOPHANTINE  | EQUATIONS  |     |     |     |
| --- | --- | --- | ------------ | ---------- | --- | --- | --- |
Put  x/y = pi+, *..,>.  Then  m(xy)  =max((xi,l,...,  IxJ).  On  applying  Lemma
2.2 we obtain
|     |     |     | m(z) < C,(log  | m(xy))2.  |     |     | (5.3)  |
| --- | --- | --- | -------------- | --------- | --- | --- | ------ |
Obviously  (5.3)  is also  true  if m(z) < 2. If in  the plus  sign holds,  then
(5.2)
|               |       | (P/p,)““‘>  | z > max(x,      |     | y) >pyC”?‘).   |     |        |
| ------------- | ----- | ----------- | --------------- | --- | -------------- | --- | ------ |
| By  (5.3) it  | then  | follows     | that            |     |                |     |        |
|               |       | MXY         | 1-c G  l”z;E1)  |     | (log  m(xy))!  |     | (5.4)  |
If  in  (5.2)  the  minus  sign  holds,  then  we apply  Lemma  2.1  as follows.
Suppose  that
|     | 4XY)  | l%P,  | 3 (Cc + c7 logwP,)wg  |     |     | WY))‘.  |     |
| --- | ----- | ----- | --------------------- | --- | --- | ------- | --- |
(5.5)
| Then  | it  follows  | that  |     |     |     |     |     |
| ----- | ------------ | ----- | --- | --- | --- | --- | --- |
C,~log~(xY))210g(~/P,)6~(xY)logP,-log2.
| Note     | that  by (5.3)  |        |     |     |     |     |     |
| -------- | --------------- | ------ | --- | --- | --- | --- | --- |
| so that  | /y/x-  II<+.    | Hence  |     |     |     |     |     |
C7hw(xv)Y
WA)
|     | llog(Ylx)l  | G 2 log 2 I5 -l  |     | 162 log2  |     |     |     |
| --- | ----------- | ---------------- | --- | --------- | --- | --- | --- |
mkv)
Pl
| On  the  | other  hand,  | Lemma  | 2.1 yields       |     |                |     |     |
| -------- | ------------- | ------ | ---------------- | --- | -------------- | --- | --- |
|          | lb3(ylx)l     |        | >expi  -  G(log  | I   | + log(e~,))}.  |     |     |
Thus  we obtain
|     | WY)  | l%P,  | < wag          | 1%wP,)        |     | +log(2  log  |     |
| --- | ---- | ----- | -------------- | ------------- | --- | ------------ | --- |
|     |      |       | wY))2          |               |     | 2)           |     |
|     |      |       | + G(log  m(v)  | + log(eV,)).  |     |              |     |
Obviously,
|     | G(log  | m(w))*  | > log(2  log 2) + G(log  |     |      |               |     |
| --- | ------ | ------- | ------------------------ | --- | ---- | ------------- | --- |
|     |        |         |                          |     | WY)  | + log(eV,)),  |     |

| 350  |     | B.M.  M. DE WISER  |     |     |
| ---- | --- | ------------------ | --- | --- |
and we have a contradiction  with  (5.5). So from  (5.4) or from  the negation
of (5.5 ) we infer
and  from  Lemma  2.3 we obtain  rn(-~y) < C,.  Now  the result  follows  from
(5.3).  I
EXAMPLES.  With  t = 3, p, = 2, pz = 3, p3 = 5 we find  a minimal  value  for
k i+lc  on  taking  p=  1, K-A,  namely  k’+jf=2’08.  Then  C,,<6.75  x 104’.
With  t=6,  p ,,..., pb=2 ,..., 13  we  take  p=l,  ti=+,  and  we  find
107’.
c 10< 33.7 x
| 5.B. Approximation  | Lattices  |     |     |     |
| ------------------- | --------- | --- | --- | --- |
In  [23]  the  concept  of  (2-dimensional)  approximation  lattices  of  a
p-adic  number  was introduced.  In  this  subsection  we generalize  this notion
to multi-dimensional  approximation  lattices  of a linear  form  of p-adic  num-
bers. We confine  ourselves  to  the particular  lattices  that  we use for solving
Eq. (5.2),  and  indicate  how  a  basis  of  such  a  lattice  can  be  computed
explicitly.
Let p be any of the primes  p, ,..., pt.  We may  assume that  p [ ~JY Rename
the  other  primes  as po,...,p,~2,  such  that  ord,(log,(p,))  is mmimal.  For
| i = l,..., t-2  | and  mEN,                | put   |                |             |
| --------------- | ------------------------ | ----- | -------------- | ----------- |
|                 |                          | %     |                | m-l         |
|                 |                          |       | P’,  l9j’“’ =  | c  u,.,p’,  |
|                 | @;=  -lo~p(P~)llo~p(PO)  | =  1  | ui.l           |             |
|                 |                          | /= I  |                | I= I        |
where u,,, E (0,  l,..., p -  13. Then  0, is a p-adic  integer  by the choice  of po,
and  6!“’  is the  unique  rational  integer  satisfying  ord,((!Ij  -  Sj”))  > m and
0 d 0:‘)  <pm. The  Ojmr can  be computed  for  the  desired  m by  using  the
| Taylor  series for the p-adic  |                            | logarithm,  |            |                 |
| ------------------------------ | -------------------------- | ----------- | ---------- | --------------- |
|                                | log,(~)=$log,(I+(%~-l))=~  |             | i  (-1)“’  | (Xk -  1 ,‘/I,  |
/= I
where k is the  smallest  positive  integer  such that  ord,(Xk  -  1) 2 1.
Consider  the  lattice  r,  c Zr-’  generated  by  the  column  vectors
| b ,,..., b,_*,  | b,  of the matrix  |     |     |     |
| --------------- | ------------------ | --- | --- | --- |

351
DIOPHANTINE  EQUATIONS
| Put  m,  = ord,(log,(p,)).  |     | Then  |
| --------------------------- | --- | ----- |
{(x I)...) X,&Z,  x0) E Z’-  l: 1x,8,+  .‘.  +X,_*e,-*-X&<p-m}
rt?l=
| = {c%...,xt-2r  | x,)EZ’-‘:  | (log,(p~...p:L-:)l,~~--‘“+“o’}.  |
| --------------- | ---------- | -------------------------------- |
We  call  such a lattice  an  approximation  lattice  of the p-adic  linear  form
x, 8, +  . . . + X, _ 2 6, ~ 2. For  t = 3 we have exactly  the approximation  lattice
of 0,  in  the  sense of  [23].  (Note  that  there  is a different  matrix  notation
| there).  Further,  | consider  | also the  set  |
| ------------------ | --------- | -------------- |
It  is clear  that  rz  is a sublattice  of r,,,.  In  general,  the two are not  equal,
since  (x ,,..., x,+~,  x0) E r,,,  only  implies  p$.  . . p::;  = i  (mod  pm +“‘O)  for
some  (p -  1)th  root  of unity  5, not  necessarily  + 1. (Recall  that  log,([)  = 0
if and only  if [ is a root  of unity).  For  p = 2, 3 the only  roots  of unity  in  Q,
| are  +I,  so then  | rz=r,,,.  |     |
| ------------------ | --------- | --- |
For  p > 3 we show how  a basis b:,...,  b:-  *, b,* of rz  can  be computed
from  a known  basis  b, ,..., b, ~ 2, b,  of r,,,.  Let  < be a primitive  (p -  1)th
root  of unity  in Qep. For  any x = (x, ,..., x, ~ 2, x0) E r,  we define  k(x)  E:Z  by
|     | p:L-;  E jW  | (mod  pm + "o),  |
| --- | ------------ | ---------------- |
P?..  O<k(x)<p-2.
Then  k( x ) is (mod(  p -  1)) a linear  function  on  r,,  and  x E f 2 if and  only
| if $(p -  1) ( k(x).  | Put  |     |
| --------------------- | ---- | --- |
k = gcW(bo),..., k(b, ~ 2)h
and compute  (by the euclidean  algorithm)  a basis b;,...,  b;-  2r bb of r,  such
| that  k(bb) = k.  | Put  for  i =  | l,...,  t -  2,  |
| ----------------- | -------------- | ---------------- |
(mod(p  -  1)/2),
y,r  k(bj)/k  IYil 6 (P-  I)/43
b*  = b/ -  y,bb.
Then  k(bT)  z k(bj)  -  yik(bb)  = 0 (mod(p  -  1)/2)  (i = l,...,  t -  2). Put
y. = lcm(k  (P -  I)/2 )lk,
which  is  the  smallest  positive  integer  such  that  y,k  = 0  (mod(p  -  1)/2).
| Every  x E r,  | can be written  | as                    |
| -------------- | --------------- | --------------------- |
|                | x=y,b:+         | ...  +y,~zbT_2+yob;,  |
Y,E&
| since bf ,..., b:_ 2, bb is a basis of I-,,,.  |       | Now,                      |
| ---------------------------------------------- | ----- | ------------------------- |
|                                                | k(x)  | = y,k  (mod(p  -  1)/2).  |

352
|            |     |         |                      | B.  M.  M.  | DE  WEGER  |     |     |     |
| ---------- | --- | ------- | -------------------- | ----------- | ---------- | --- | --- | --- |
| So x E fz  |     | if and  | only  if ‘J(, ( yo,  | Hence       | put        |     |     |     |
then  it follows  that  b:,...,  bT_ 2, b,* is a basis of r,$  In  practice  it may  occur
that  p0 can be chosen such that  it is a primitive  root  (modp).  Then  choose
i 5 p0 (mod  p), and  it  follows  from  k(b,)  =  1 that  b: = b, (i = O,..., t -  2).  If
| pi sp;  | (mod  | p),  | then  |     |     |     |     |     |
| ------- | ----- | ---- | ----- | --- | --- | --- | --- | --- |
m-1
|     | y,ra,+8]“‘=ai+  |     |     | 1  u,,,  | (mod(p-  | 1)/2)  | (i=  l,..., t-2).  |     |
| --- | --------------- | --- | --- | -------- | -------- | ------ | ------------------ | --- |
/=O
|     | Yo = (P -  |     | 1 J/2.  |     |     |     |     |     |
| --- | ---------- | --- | ------- | --- | --- | --- | --- | --- |
So in  this  special  case it  is simple  to  find  a basis of L’,$
For  any solution  x, y, z of (5.2)  put  x/y =p$  .  . p;‘~:;,  and  consider  the
point  x = (x, ,..., xrM2, xO)e Z’-  ‘. Suppose  that  ord,(z)82.  Then
|     |     | ord,(z)  | = ord,(x/y   | k   | 1) = ord,(log,(x/~v))   |     |     |     |
| --- | --- | -------- | ------------ | --- | ----------------------- | --- | --- | --- |
|     |     |          | =ord,(x,8,+  |     | ...  +~,~~~,~~-x~)+m~.  |     |     |     |
Hence  x E rz  for m < ord,(z)  -  m,.  With  this  notation  we have the follow-
ing  useful lemma:
|       | LEMMA                   | 5.2.  | Let  me  | N  and X,>O          | be constants such that  |        |     |        |
| ----- | ----------------------- | ----- | -------- | -------------------- | ----------------------- | ------ | --- | ------ |
|       |                         |       |          | l(l-2)>              | (t-  l)“Z               | x0.    |     | (5.6)  |
| Then  | (5.2) has no solutions  |       |          | x, y, z with         |                         |        |     |        |
|       |                         |       | m + m,   | 6 ord,( z) 6 m(xyz)  |                         | < X0.  |     | (5.7)  |
ProoJ  Suppose  (5.7)  holds.  By ord,(z)  B m + m,  we have x E I%  x # 0.
| Further,  |     | ixil  < m(xyz)  | < X0 (i = O,..., t -  |     | 2). Hence  |     |     |     |
| --------- | --- | --------------- | --------------------- | --- | ---------- | --- | --- | --- |
r-2
|     |     |     | l(r;)2dIx12=  |     | c  xfd(t-1)X&  |     |     |     |
| --- | --- | --- | ------------- | --- | -------------- | --- | --- | --- |
r=O
| which  | contradicts  |     | (5.6).  | 1   |     |     |     |     |
| ------ | ------------ | --- | ------- | --- | --- | --- | --- | --- |
Suppose  that  we know  that  m(xyz)  < X0.  We may  expect that  l(rz)  is of
size (det(rz))“‘‘-*‘,  which  is about  p *A-  ’ ), Thus  we may  expect  that  it
will  suffice to  take  m somewhat  larger  than  (t  -  1) log(m  X,)/log  p. If
(5.6)  does  not  hold  then,  we may  try  some  larger  m.  If  (5.6)  holds,  then
(5.7)  yields  ord,(z)  <m  + mo.  We  repeat  this  procedure  for  p =p,  ,..., p,.
Since  (5.2)  is invariant  under  permutation  of x, y, z we find  a new upper
| bound  | for m(xyz),  |     | which  | is of size m N log  |     | X0.  |     |     |
| ------ | ------------ | --- | ------ | ------------------- | --- | ---- | --- | --- |

353
DIOPHANTINE  EQUATIONS
| 5.C.  The Case  | t = 3  |     |     |     |
| --------------- | ------ | --- | --- | --- |
We  illustrate  the  use of the p-adic  analogue  of the one-dimensional  con-
| tinued  fraction  | algorithm  | by solving  the  | equation  |     |
| ----------------- | ---------- | ---------------- | --------- | --- |
xfy=wz,  (5.8)
| wherex,y,zE(pk:p=2,3,5,kEiZ,k~0},andwEZ,  |     |     | lw1<106,(w,z)=1.  |     |
| ----------------------------------------- | --- | --- | ----------------- | --- |
Put  X = maxp = 2,3,5o rd,(xyz).  The  example  at the end of Section  5.A shows
that  in  the case 1W  I =  1 we have. X-C 6.75 x 104’. It  can be checked  without
difficulties  that  the  effect of the  w with  IwJ d lo6  can be neglected,  so that
for the  solutions  of (5.8) also  X < 6.75 x 104’ holds.  Put  for p = 2, 3, or  5,
such that
|     |     | 0 =  -log,  PI /log,  | PO  |     |
| --- | --- | --------------------- | --- | --- |
is a p-adic  integer.  Then  define  the  lattices  r,,,  and rz  as in Section  5.B, so
| r,,,  is generated  | by          |     |           |     |
| ------------------- | ----------- | --- | --------- | --- |
|                     | b,=(D:“,).  |     | bo=(,“:)  |     |
For  p = 2, 3, we have r;  = r,,  and  for p = 5 a basis of r;?  is
|     | b:=b,-yb,,,  |     | b,* =2b,,  |     |
| --- | ------------ | --- | ---------- | --- |
where y = 0 if t?( m) is odd,  y = 1 if 8 ‘m) is even. Using  the  algorithm  of [23,
Sect. 31, we can compute  a basis c, , c2 of rz  that  is reduced  in  the  sense
that
( )
Cl.1
c,  =
Cl.2
has minimal  norm  @(c,)=max(lc,,,l,  Jc~.~/) in  r:\(O).  We  choose p, po,
and  as  in  the  foliowing  table,  where  m  is chosen  so  that  is
| p,,  m            |                        |     |     | pm  |
| ----------------- | ---------------------- | --- | --- | --- |
| somewhat  larger  | than  (6.75 x 1041)‘:  |     |     |     |
1x01d   1x11G
| P  p.  | pi  m.  m  | y  O(q)>  | u<  w          |           |
| ------ | ---------- | --------- | -------------- | --------- |
| 2  3   | 5  2  297  | 2         | 298  1O6x2298  | 222  152  |
148
| 3  2  | 5  1  189  | 3   | 189  lo6 x 3’89  | 354  152  |
| ----- | ---------- | --- | ---------------- | --------- |
94
| 5  2  | 3  1  135  | 0  567  | 135  lo6 x 513s  | 370  233  |
| ----- | ---------- | ------- | ---------------- | --------- |
We  give  the  values  of eCrn)i n  Table  V, and  the reduced  bases of the rz  in
Table  VI.  From  this  table  we find  the lower  bounds  for  @(c,) given  above.

)C5
noitceS(
V
ELBAT
)
.
+
2p.c
+ p.b
+
a
=
...cba.O
:noitaton
cida-p(
=
3
,gal/5
,gol-
=
ateht
10000
00oJ@
01011
loOOO
00111
11010
00001
01101
11001
I.GOo1
01000
10111
10010
QCOOO
10101
oooll
01111
10mc
10111
10101.0
10111
01010
01110
11110
11000
00100
01100
10100
OowO
01111
01010
01110
01010
m11
10110
10010
11101
00111
00111
01000
11010
11011
10111
00111
01110
01000
00110
10110
10100
OOOOO
01101
11000
11110
11111
10000
11100
00101
10000
10010
01001
....o
11
101
=
2
,gol/S
,gol-
=
ateht
02020
21000
10012
22020
21021
02022
00001
22012
12012
10222
21101
01002
01202
22001
01201
20112
01021
10022
12121
22011.0
....122?2
12102
00001
22202
10011
12111
11112
10210
22122
22201
00120
02101
12021
11200
02101
00000
00221
20221
01212
=
2
,gal/3
,gol-
=
ateht
11321
17-030
23441-
33423
40144
20201
20304
02434
31421
33341
32000
04303
40234
44000
11010
21044
02132
11440
30020
20033.0
....0113
00441
23241
24200
03233
21140
13204
44043

 !=  4.Fi
|     |        |                      |  3  %  s                    |  m     |     |
| --- | ------ | -------------------- | --------------------------- | ------ | --- |
|     |  01111 |  11101  01101  11000 |  01010  01101  00100  01001 |        |     |
|     |        |                      |  00021  ooo20  20202        |  10020 |     |
|     |  10100 |  10011  01001  10110 |  10000  10101  11101  01111 |        |     |
|     |        |                      |  22001  10222  22000        |  21222 |     |
|     |  01110 |  01001  10011  01010 |  11101  00110  01000        |        |     |
 oooll
|     |     |     |  02001  22201 |  22222 |     |
| --- | --- | --- | ------------- | ------ | --- |
 10210
|     |  01010 |  11101  10010  00101 |  11110  11100  10001  00111 |        |     |
| --- | ------ | -------------------- | --------------------------- | ------ | --- |
|     |        |                      |  21122  11211  61221        |  22110 |     |
 OOOOO
|           |  10101 |  10010  11100  01111 |  10101  00001  01110        |        |                      |
| --------- | ------ | -------------------- | --------------------------- | ------ | -------------------- |
|           |        |                      |  22002  22210  00110        |  22001 |                      |
|           |  00111 |  01111  00000  11111 |  11101  11010  00001  10101 |        |                      |
|           |        |                      |  10122  10111  01202        |  11001 |                      |
|           |  11000 |  00010  11000  01100 |  10110  10100  01111  01100 |  41324 |  22034  10331  21002 |
|           |        |                      |  21102  21002  02100        |  21022 |                      |
|           |  10011 |  10110  11010  11010 |  10101  01010  01110  11101 |  33224 |  32311  02000  34433 |
|           |        |                      |  01111  22221  00200        |  02102 |                      |
|           |        |  11001  10111  11010 |  00100  10110  00110        |  33213 |  22304  30102  24403 |
|  )C5      |  101-  |                      |  10ool                      |        |                      |
|           |        |                      |  20211  20011  12212        |  02021 |                      |
|  noitceS( |        |  00110               |  1101  11000  10010         |  12022 |  43034  03122  31113 |
|           |        |  0101-               |  0101-                      |        |                      |
 1lm
|     |     |               |  20110  02001  00221 |  02101 |                      |
| --- | --- | ------------- | -------------------- | ------ | -------------------- |
|     |     |  01111  11001 |  000ol  01011        |  34124 |  13112  43141  40304 |
 IV
|     |     |     |  20221  21201 |     |     |
| --- | --- | --- | ------------- | --- | --- |
 11020  00122
|  ELBAT |     |  11000  11011 |  10100  00010 |  30333 |  23014  21002  04322 |
| ------ | --- | ------------- | ------------- | ------ | -------------------- |
|        |     |               |  02202  22002 |  02122 |                      |
 12010
|     |               |  10001  10101 |  10011  10101                   |  44131            |  44144  12324  14132 |
| --- | ------------- | ------------- | ------------------------------- | ----------------- | -------------------- |
|     |               |               |  10001  10122  00021            |  12200            |                      |
|     |               |  00001  00100 |  00110  11000                   |  20304            |  01431  23000  03203 |
|     |               |               |  22001  01201  22200            |  22120            |                      |
|     |               |  01110  10010 |  01101  01111                   |  02400            |  31101  20144  02123 |
|     |               |               |  00102  20101  11110            |  00201            |                      |
|     |               |  10011        |  10101                          |                   |  42421               |
|     |               |  11000        |  10110                          |  00030            |  12214  44234        |
|     |               |               |  01022  21101  10122            |  02200            |                      |
|     |               |  11001  10111 |  11111  10111                   |  11012            |  32301  23231  40042 |
|     |               |               |  11201  11112  10020            |  01012            |                      |
|     |               |  00111  00110 |  11001  01111                   |  44002            |  44104  30434  31024 |
|     |               |               |  )noitaton  20100  01111  21112 |  20001  )noitaton |                      |
|     |  )noitaton    |  00011  10000 |  10001  00011                   |  14012            |  12210  21002  42410 |
|     |               |               |  0111  0002  201 210021-(       |                   |                      |
|     |               |  00001  11100 |  01011  01010  3-esab( 3 = p    |  5-esab( 5 = p    |  002-  332           |
|     |  2-esab(2 = p |               |                                 |  312-             |  041-                |
 (
|     |     |      |  = zb  = ,b |  = ,b |  = 2b |
| --- | --- | ---- | ----------- | ----- | ----- |
|     |     |  =,b |  =zb        |       |       |

356
|     |     |     | B.  M.  | M.  DE  | WEGER  |     |
| --- | --- | --- | ------- | ------- | ------ | --- |
They  are  all  larger  than  6.75 x 10“‘.  Hence  for  the  solutions  of  (5.8)  we
have u <m  + m,,  and  Iu’I  z 6  W, as shown in the table  above.  We now find
the  new upper  bounds  for  IxOI,  lx,/  as follows.  If  in  (5.8)  the  minus  sign
holds,  then,  on  supposing  that  min(x,  y) > W”19,  we infer
|     |     | Ix-),1  | =  IkV 16  | W<rnin(,~,4:)~“~.  |     |     |
| --- | --- | ------- | ---------- | ------------------ | --- | --- |
By Theorem  4.3a and  Table  II,  the inequality  Ix - yl < min(x,  Y)~“’  has no
solutions  with  min(x,  y) >  since  10’“.  Hence  min(x,  v) <
|     |     |     | W,  | W>  |     | W10i9,  |
| --- | --- | --- | --- | --- | --- | ------- |
and  we infer
|     |     | max(x,  | y) < min(x,  | y) + 1~11z  <  | W’O”  | + W.  |
| --- | --- | ------- | ------------ | -------------- | ----- | ----- |
If in  (5.8)  the  plus  sign  holds,  this  inequality  follows  at  once. So now  the
| bounds  | for  1x01, lx11 follow  |                            | from  |     |                    |      |
| ------- | ----------------------- | -------------------------- | ----- | --- | ------------------ | ---- |
|         |                         | lxij  log pi < log max(x,  |       |     | y) 6 log( W1o’9 +  | W).  |
We  repeat  the  procedure  with  m as in the  following  table:
|     | m   |     | @(Cl)>  | UG  | W         |                  |
| --- | --- | --- | ------- | --- | --------- | ---------------- |
| P   |     | Y   |         |     |           | 1x01 6  I-~‘1 6  |
| 2   | 17  |     | 260     | 18  | 106x2’*   | 31  21           |
| 3   | 13  |     | 531     | 13  | 106x 3”   | 49  21           |
| 5   | 8   | 1   | 818     | 8   | lo6 x 58  | 49  31           |
The  numbers  are now so small  that  the computations  can be performed  by
hand.  For  example,  for p = 5 the lattice  f,*  is generated  by
|                |     | b:        | = (-3:,,,7)9  |     | b,* = i7xp250)~  |     |
| -------------- | --- | --------- | ------------- | --- | ---------------- | --- |
| and a reduced  |     | basis is  |               |     |                  |     |
|                |     |           | c’=(, :k),    |     | c2=(y$           |     |
Now,  in  all  three  cases, W””  <  1015. On  supposing  min(x,  y) > 1015 we
infer
|     |     | lx-y1  | =  Iwl 26  | 1015X9~10<min(x,y)9~10.  |     |     |
| --- | --- | ------ | ---------- | ------------------------ | --- | --- |
W<
By  Theorem  4.3a  and  Table  II  we  see  that  the  inequality
Ix -  yl < min(x,  Y)~“’  has only  two  solutions:  (x, y) = (265, 5**),  (284, 353).
However,  both  have  Ix -yl  > 10”  x9’*o. So we infer  min(x,  y) < 1015, hence
by max(x,  y) d 1015 +  W we obtain  the bounds  for 1x01, (~‘1 as given  above.

357
|     | DIOPHANTINE  | EQUATIONS      |       |     |
| --- | ------------ | -------------- | ----- | --- |
|     | TABLE        | VII  (Theorem  | 5.3)  |     |
p=2,p,=3,p,=5
|     | XI  | P;’  | sign  u  | w   |
| --- | --- | ---- | -------- | --- |
-
| 2   | 9  10        | 9165625    | -1  4  | -610351   |
| --- | ------------ | ---------- | ------ | --------- |
| 10  | 59049  10    | 9765625    | -1  4  | -606661   |
| 4   | 81  12       | 244140625  | -1  9  | -416831   |
| 6   | 729  10      | 9765625    | -1  5  | -305153   |
| 2   | 9  8         | 390625     | -1  3  | -48827    |
| 6   | 729  8       | 390625     | -1  3  | -48737    |
| 10  | 59049  8     | 390625     | -1  3  | -41447    |
| 14  | 4182969  10  | 9165625    | -1  7  | -  38927  |
| 4   | 81  8        | 390625     | -1  4  | -  24409  |
| 0   | 1  8         | 390625     | -1  5  | -  12207  |
| 8   | 6561  8      | 390625     | -1  6  | -6001     |
| 0   | 1  6         | 15625      | -1  3  | -  1953   |
| 4   | 81  6        | 15625      | -1  3  | -  1943   |
| 8   | 6561  6      | 15625      | -1  3  | -1133     |
| 6   | 129  6       | 15625      | -1  4  | -931      |
| 2   | 9  4         | 625        | -1  3  | -17       |
| 2   | 9  6         | 15625      | -1  8  | -61       |
| 0   | 1  4         | 625        | -1  4  | -39       |
| 4   | 81  4        | 625        | -1  5  | -17       |
| 0   | 1  2         | 25         | -1  3  | -3        |
| 2   | 9  2         | 25         | -1  4  | -1        |
| 1   | 3  1         | 5          | 1  3   | 1         |
| 1   | 3            |            |        |           |
|     | 3            | 125        | 1  I   | 1         |
| 2   | 9  0         | 1          | -1  3  |           |
1
| 3   | 27     |     |        |     |
| --- | ------ | --- | ------ | --- |
|     | 1      | 5   | 1  5   | 1   |
| 4   | 81  0  |     | -1  4  | 5   |
4
|     | 81  2      | 25    | -1  3  | 1    |
| --- | ---------- | ----- | ------ | ---- |
| 6   | 729  2     | 25    | -1  6  | 11   |
| 6   | 729  4     | 625   | -1  3  | 13   |
| 3   | 27  3      | 125   | 1  3   | 19   |
| 5   | 243  3     | 125   | 1  4   | 23   |
| 5   | 243  1     | 5     | 1  3   | 31   |
| I   | 2187  5    | 3125  | 1  6   | 83   |
| 6   | 129  0     | 1     | -1  3  | 91   |
| 7   | 2187  1    | 5     | 1  4   | 137  |
| 11  | 177147  1  | 5     | 1  10  | 173  |
| 3   | 27  5      | 3125  | 1  4   | 197  |
| 8   | 6561  0    | 1     | -1  5  | 205  |
| I   | 2187  3    | 125   | 1  3   | 289  |
| 8   | 6561  4    | 625   | -1  4  | 371  |
Table  continued

358
B.  M.  M.  DE  WEGER
|     | TABLE  VII  (Theorem  | S.3)pCon~inud  |        |       |
| --- | --------------------- | -------------- | ------ | ----- |
| I   | 3                     | 3125           | 3      | 391   |
| 5   | 243                   | 3125           | 3      | 421   |
| 9   | 19683                 | 125            | 5      | 619   |
| 8   | 6561                  | 25             | -1  3  | 817   |
| 10  | 59049                 | 15625          | -1  5  | I357  |
| 5   | 243                   | 78125          | 1  5   | 2449  |
| 9   | 19683                 |                | 3      | 2461  |
| 9   | 19683                 | 3125           |        | 2851  |
|     | 5                     |                | 3      |       |
| IO  | 59049  2              | 25             | 4      | 3689  |
| I2  | 531441  4             | 625            | -I  7  | 4147  |
3
| I   |              | 78125     | 4      | 4883      |
| --- | ------------ | --------- | ------ | --------- |
| 9   | 19683        | 78125     | 4      | 6113      |
| 13  | 1594323      | 78125     | 8      | 6533      |
| IO  | 59049  4     | 625       | 3      | 7303      |
| 10  | 59049  0     |           | -I  3  | 7381      |
| 12  | 531441       | 390625    | -I  4  | 8801      |
| 3   | 27           | 78125     | 3      | 9769      |
| I   | 2187         | 78125     | 3      | 10039     |
| 11  | 177147       | 3125      | 4      | 11267     |
| 3   | 27  9        | 1953125   | 7      | 15259     |
| II  | 177147       | 125       | 3      | 22159     |
| 11  | 177147       | 78125     | 3      | 31909     |
| 12  | 531441       |           | -I  4  | 33215     |
| 12  | 531441       | 15625     | 3      | 64477     |
| 12  | 531441       | 25        | 3      | 66427     |
| II  | 177147       | 1953125   | 5      | 66571     |
| 13  | 1594323      | 125       | 4      | 99653     |
| 1   | 2187  9      | 1953125   | 4      | 122207    |
| 14  | 4782969  2   | 25        | 5      | 149467    |
| 13  | 1594323      |           | 3      | 199291    |
| 13  | 1594323      | 3125      | 3      | 199681    |
| 1   | 3            | 1953125   | 3      | 244141    |
| 5   | 243          | 1953125   | 3      | 244171    |
| 9   | 19683        | 1953125   | 3      | 24660  1  |
| 14  | 4782969      | I5625     | -1  4  | 297959    |
| 13  | 1594323      | 1953125   | 3      | 443431    |
| 15  | 14348907     | 3125      | 5      | 448501    |
| 14  | 4782969  8   | 390625    | 3      | 549043    |
| 14  | 4782969  4   | 625       | 3      | 597793    |
| 14  | 4782969  0   |           | -I  3  | 597871    |
| 16  | 43046721  0  |           | 6      | 672605    |
| 9   | 19683  11    | 48828125  | 6      | 763247    |
| 15  | 14348907     |           | 4      | 896807    |
Table  continued

|     |     | TABLE  VII  (Theorem  | 5.3+Continued  |     |     |
| --- | --- | --------------------- | -------------- | --- | --- |
p=3,po=2,p,=5
| 14  | 16384     | 10    | 9765625   | -1  4  | -  120361  |
| --- | --------- | ----- | --------- | ------ | ---------- |
| 9   | 512       | 9     | 1953125   | -1  3  | -72319     |
| 4   | 16        | 8     | 390625    | -1  3  | -  14467   |
| 12  | 4096      | 6     | 15625     | -1  3  | - 427      |
| 7   | 128       | 5     | 3125      | -1  4  | -37        |
| 2   | 4         | 4     | 625       | -1  3  | -23        |
| 1   | 2         | 2     | 25        | 1  3   | 1          |
| 5   | 32        | 1     | c         | -1  3  | 1          |
| 6   | 64        | 3     | 12;       | 1  3   | 7          |
| 11  | 2048      | 4     | 625       | 1  5   | 11         |
| 9   | 512       |       | 1         | 1  3   | 19         |
| 10  | 1024      |       | 25        | -1  3  | 37         |
| 3   | 8         |       | 15625     | 1  4   | 193        |
| 15  | 32768     |       | 125       | -1  4  | 403        |
| 14  | 16384     |       | 5         | 1  3   | 607        |
| 17  | 131072    |       | 78125     | -1  3  | 1961       |
| 16  | 65536     |       | 3125      | 1  3   | 2543       |
| 8   | 256       |       | 78125     | 1  3   | 2903       |
| 19  | 524288    |       | 25        | 1  4   | 6473       |
| 18  | 262144    |       | 1         | -1  3  | 9709       |
| 23  | 8388608   | 1     | 5         | -1  6  | 11507      |
| 13  | 8192      | 8     | 390625    | 1  3   | 14771      |
| 22  | 4194304   | 8     | 390625    | -1  5  | 15653      |
| 10  | 1024      | 11    | 48828125  | 1  7   | 22327      |
| 18  | 262144    | 9     | 1953125   | 1  4   | 27349      |
| 20  | 1048576   | 4     | 625       | -1  3  | 38813      |
| 0   |           | 1  9  | 1953125   | 1  3   | 72338      |
| 21  | 2097152   | 6     | 15625     | 1  3   | 78251      |
| 5   | 32        | 10    | 9765625   | 1  3   | 361691     |
| 24  | 16717216  | 3     | 125       | 1  3   | 621383     |
23
|     | 8388608   | 10  | 9765625  | 1  3  | 672379  |
| --- | --------- | --- | -------- | ----- | ------- |
| 26  | 67108864  | 7   | 78125    | 1  4  | 829469  |
p=5,po=2,p,=3
| 12  | 4096      | 16  | 43046721  | -1  3  | -344341  |
| --- | --------- | --- | --------- | ------ | -------- |
| 5   | 32        | 15  | 14348907  | -1  3  | -114791  |
| 7   | 128       | 1   | 3         | -1  3  | 1        |
| 6   | 64        | 8   | 6561      | 1  3   | 53       |
| 14  | 16384     | 2   | 9         | -1  3  | 131      |
| 13  | 8192      | 9   | 19683     | 1  3   | 223      |
| 20  | 1048576   | 10  | 59049     | 1  3   | 8861     |
| 21  | 2097 152  | 3   | 27        | -1  3  | 16777    |

360
B. M.M.  DE WEGER
Those  bounds  are  small  enough  to  admit  enumeration  of the  remaining
| cases. Thus  | we obtain  | the following  |     | result.  |     |     |     |     |     |
| ------------ | ---------- | -------------- | --- | -------- | --- | --- | --- | --- | --- |
5.3.  The diophantine equation
THEOREM
where x = p$, y = p ;I,  3, 5), (3,2,  5), or (5,2,3),  -x0,
|     |     | = =  | p”,  (P,  | po,  P[)  | =  (2,  |     |     |     |     |
| --- | --- | ---- | --------- | --------- | ------- | --- | --- | --- | --- |
x, , u are nonnegative integers, M’E  L,  1w ( < 106, and p l w has exactly  29 1
solutions for  p = 2, 412  solutions .for p = 3, and 570 solutions for  p = 5. In
| Table VII  | all solutions with u > 3 are given.  |     |     |     |     |     |     |     |     |
| ---------- | ------------------------------------ | --- | --- | --- | --- | --- | --- | --- | --- |
The  computer  calculations  for the proof  of this  theorem  took  3 sec.
5.D.  The Case t 3 4
In  this  section  we present an elaborate  example  of the use of the L3-BRA
for solving  an equation  of type (5.2) in the multi-dimensional  case. Let S be
the set of positive  integers  composed  of the primes  2, 3, 5, 7, 11, 13 only.  In
the example  at the end of Section  5.A. we have seen that  the solutions  x, y,
ZE S  of  (5.2)  satisfy  m(xyz)<  3.37 x 1073. We  show  how  to  reduce  this
bound,  and  thus  we are  able  to  find  all  solutions.  With  the  notation  of
| Section  | 5.B we choose  | the following  |     | -parameters:  |     |     |     |     |     |
| -------- | -------------- | -------------- | --- | ------------- | --- | --- | --- | --- | --- |
m
| P  PO  | PI    | Pz  P3  | P.%  | m.  |       | 70  | YI  Y1  | Y3     | Y4  |
| ------ | ----- | ------- | ---- | --- | ----- | --- | ------- | ------ | --- |
| 2      | 3  5  | 7  11   | 13   | 2   | 1320  |     |         |        |     |
| 3      | 2  5  | 7  11   | 13   | 1   | 840   |     |         |        |     |
| 5      | 2  3  | 7  11   | 13   | 1   | 600   | 2   | 1       | 0  0   | 1   |
| 7      | 3  2  | 5  11   | 13   | 1   | 480   | 3   | 0       | O-l    | 1   |
| 11     | 2  3  | 5  7    | 13   | 1   | 360   | 5   | -2  -1  | 2      | 0   |
| 13     | 2  3  | 5  7    | 11   | 1   | 360   | 6   | 3       | 1  -2  | 1   |
We  computed  the  six  values  of  the  0j”’  (i=  1, 2, 3,4),  and  the  reduced
| bases of the  | six lattices  | r,$,. Thus  |      | we obtained  |     |             |     |     |     |
| ------------- | ------------- | ----------- | ---- | ------------ | --- | ----------- | --- | --- | --- |
|               |               | l(r,        | *)>  | lc,l/4>      |     | ord,(xyz)d  |     |     |     |
P
|     |     | 2   | 6.34 x 107’  |     |     | 1321  |     |     |     |
| --- | --- | --- | ------------ | --- | --- | ----- | --- | --- | --- |
|     |     | 3   | 2.50 x 1O79  |     |     | 840   |     |     |     |
|     |     | 5   | 2.02 x 1os3  |     |     | 600   |     |     |     |
|     |     | 7   | 2.39 x 1oso  |     |     | 480   |     |     |     |
|     |     | 11  | 2.28 x 1O74  |     |     | 360   |     |     |     |
|     |     | 13  | 4.23 x 107’  |     |     | 360   |     |     |     |

361
|     |     |     | DIOPHANTINE  | EQUATIONS  |     |     |     |
| --- | --- | --- | ------------ | ---------- | --- | --- | --- |
These  lower  bounds  for  l(r2)  are  all  larger  than  ,,,$  x 3.37 x 10”.  So we
may  apply  Lemma  5.2 with  X0 = 3.37 x 1073, which  is the theoretical  upper
bound  for  m(xyz).  For  every  p  we  thus  find  ord,(z)  <m+m,.  Since
Eq. (5.2)  is  invariant  under  permutations  of  x,  y,  z,  we  even  have
ord,(xyz)  < m + m,,  as shown in  the  above  table.  Hence  m(xyz)  < 1321.
We  repeated  the  procedure  with  X0 =  1321  and  m  as in  the  following
table.  After  computing  the reduced  bases of the six lattices  rz  we found  the
following  data  (Note  that  in  all  cases l(Z-2) >fix  1321.)
| P   | m      | YI  |     |     |     | /(Cl)  >  ord,(xyz)  | <   |
| --- | ------ | --- | --- | --- | --- | -------------------- | --- |
|     | YO     |     | Y2  | Y3  | y4  |                      |     |
| 2   | 77     |     |     |     |     | 8342                 | 78  |
| 3   | 49     |     |     |     |     | 9026                 | 49  |
| 5   | 35  2  | 0   | 1   | 1   | 0   | 22325                | 35  |
| 7   |        | 0   | -1  | 1   | 0   | 14403                | 28  |
28  3
| 11  | 21  5  | 1   | 1   | 1   | -2  | 5162   | 21  |
| --- | ------ | --- | --- | --- | --- | ------ | --- |
| 13  | 21  6  | 0   | 0   | 1   | 2   | 14779  | 21  |
Hence  m(xyz)  < 78. Next,  we repeated  the  procedure  with  X0 = 78, and  m
| as in  the following  |     | table.  | We  found  |     |     |                      |     |
| --------------------- | --- | ------- | ---------- | --- | --- | -------------------- | --- |
| P  m                  | y.  | yI      | y2         |     |     | Z(rz)  >  ord,(xyz)  | 6   |
|                       |     |         |            | Y3  | Y4  |                      |     |
| 2  55                 |     |         |            |     |     | 364                  | 56  |
3  35
|                |        |     |     |     |     | 301  | 35  |
| -------------- | ------ | --- | --- | --- | --- | ---- | --- |
| 5  25          | 2      | 1   | 1   | 1   | 0   | 622  | 25  |
| 7  20          | 3      | 1   | -1  | 1   | 0   | 693  | 20  |
| 11  15         | 5      | 1   | 2   | -2  | -2  | 192  | 15  |
| 13  15         | 6      | 1   | 0   | 3   | 2   | 658  | 15  |
| Hence  m(xyz)  | < 56.  |     |     |     |     |      |     |
To  find  the  solutions  of (5.2)  with  ord,(xyz)  below  the bounds  given  in
the above  table,  we followed  the following  procedure.  Suppose  that  we are
at  a  certain  moment  interested  in  finding  the  solutions  with
ord,(xyz)  <f(p),  where f(p)  is given  for p = 2,..., 13. Choose  a p and  an
m<f(p)  -  mo,  and  consider  the  lattice  l$.  If  a solution  x, y,  z of  (5.2)
| exists with  | ord,(z)  2 m + m,,  |     | then  | the  vector  |     |     |     |
| ------------ | ------------------- | --- | ----- | ------------ | --- | --- | --- |
(9
Xl
|     |     |     | xc  | :   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
x4
x0

362
B.  M.  M.  DE  WEGER
|         | TABLE  VIII  (Section  | 5D)   |     |
| ------- | ---------------------- | ----- | --- |
| P  m    | n                      | P  m  | n   |
| 2  44   |                        | 7     |     |
| 3  28   |                        | 6     |     |
| 5  20   |                        | 5     | 6   |
| I  16   |                        | 7     |     |
| II  12  |                        | 6     |     |
| 13  12  | -                      | 7  5  | 1   |
| 2  33   |                        | 7  4  | 4   |
-.
| 3  21  |     | 11  5  |     |
| ------ | --- | ------ | --- |
| 5  15  |     | 11  4  | 1   |
| I  12  |     | 11  3  | 4   |
| 11  9  |     | 13  5  |     |
| 13  9  |     | 13  4  |     |
| 2  22  |     | 13  3  | 1   |
| 3  14  | -   | 2  10  | 2   |
| 5  10  |     | 2  9   | 3   |
| 7  8   |     | 2  8   | 6   |
| 11  6  |     | 2  7   | 15  |
| 13  6  |     | 2  6   | 16  |
| 2  21  |     | 2  5   | 26  |
| 2  20  |     | 2  4   | 31  |
| 2  19  |     | 3      | 44  |
|        |     | 6      | 5   |
2  18
| 2  17  |     | 5   | 8   |
| ------ | --- | --- | --- |
| 2  16  |     | 4   | 16  |
|        |     | 3   | 35  |
2  15
| 2  14  | -   | 3  2  | 54  |
| ------ | --- | ----- | --- |
| 2  13  | 1   | 3  1  | 87  |
|        |     | 5  4  | 1   |
| 2  12  | 2   |       |     |
|        | 2   | 5  3  | 5   |
2  11
|     |     | 5  2  | 18  |
| --- | --- | ----- | --- |
3  13
|     | .-  | 5  1  | 36  |
| --- | --- | ----- | --- |
3  12
|     |     | 7  3  | -   |
| --- | --- | ----- | --- |
3  11
|     | 1   | 7  2  | 6   |
| --- | --- | ----- | --- |
3  10
|                            | 1        | 7  I   | 18  |
| -------------------------- | -------- | ------ | --- |
| 3  9                       |          |        |     |
|                            |          | 11  2  | 1   |
| 3  8                       | 1        |        |     |
| 3  I                       | 6        | 11  I  | 8   |
|                            | -        | 13  2  | -   |
| 5  9                       |          |        |     |
|                            |          | 13  1  | 4   |
| 5  8                       |          |        |     |
| (n = number  of solutions  | found.)  |        |     |

363
|     |     | DIOPHANTINE  | EQUATIONS  |     |
| --- | --- | ------------ | ---------- | --- |
with  x, = ord,,(x/y)  (i = O,..., 4)  is in  the  lattice.  Its  length  is bounded  by
(f(Po)*+  ...  +f(p4)  * 1“ * . All  vectors  in  rz  with  length  below  this  bound
can  be computed  by  the  algorithm  of  Fincke  and  Pohst  [7]  (we omit
details).  Then  all  solutions  of (5.2)  corresponding  to  lattice  points  can  be
selected.  Then  we replace  f(p)  by  m + m,  -  1, and  we may  repeat  the
| procedure  | for newly  chosen p, m.  |     |     |     |
| ---------- | ------------------------ | --- | --- | --- |
We  performed  this  procedure,  starting  with  the  bounds  for  ord,(xyz)
given  in  the  above  table  for f(p),  and  with  p, m  as in  Table  VIII.  At  the
end we have f(2)  = 4, f(p)  =  1 for p = 3,..., 13. The  remaining  solutions  can
be found  by hand.  Thus  we obtained  the following  result.
|     | 5.4.  The diophantine  | equation  |     |     |
| --- | ---------------------- | --------- | --- | --- |
THEOREM
x+y=z
in  x, y,  ZES=  {2”‘...  13”6: x~EZ,  xi>0  (i=  l,..., 6))  with  (x,y)=  1 and
| x 6 y, has exact1.v 545 solutions.  |                   | Of          | them,  514 satisfy  |                  |
| ----------------------------------- | ----------------- | ----------- | ------------------- | ---------------- |
|                                     | ord,(xyz)  6 12,  | ord,(xyz)   | 6 7,                | ord,(xyz)  6 5,  |
|                                     | ord,(xyz)  < 4,   | ord,,(xyz)  | < 3,                | ord,,(xyz)  < 3  |
| The remaining                       | 31 solutions      | are given   | in  Table           | IX.              |
The  computer  calculations  for the proof  of this  theorem  took  2856 set, of
which  2830 set were used for the first  reduction  step. In  this  first  step, we
applied  the L3-BRA  in  12 steps (cf. Sect. 3)  which  costed on average about
400 sec. The  remaining  430 set were mainly  used for the computation  of the
24 8j”)‘s.  Full  numerical  details  can be obtained  from  the  author.
| 5.E.  Examples  | Related              | to the Oesterk-Masser  |        | Conjecture  |
| --------------- | -------------------- | ---------------------- | ------ | ----------- |
| Let             | x, y, z be positive  | integers.  Put         |        |             |
|                 |                      | G=                     | n  p.  |             |
p I x.vz
p prime
| For  all  | x, y, z with  (x, y) = 1 and  |     |     |     |
| --------- | ----------------------------- | --- | --- | --- |
x+y=z
we define
|     |     | c(x, y, z) = log z/log  |     | G.  |
| --- | --- | ----------------------- | --- | --- |

364
B.  M.  M.  DE  WEGER
| 00C40N000c-l-  | 0000  -00000     | rrmooorl-oom   | -   |
| -------------- | ---------------- | -------------- | --- |
| 3000000~~-0    | o--oomo--0       | OOOdONOONO     | 0   |
| b--0-0000-     | NC-IO-  OONPlOO  | 0000  -oocfoo  | -   |
| 0m0m000000     | o-00m000miD      | 0-60000-00     | 0   |
| 000N006000     | oowoo-o+oo       | -000000000     | 0   |
| 30000606’~     | 000m000mb0       | 00*0000000     | 0   |

|     |           |     | DIOPHANTINE  |                | EQUATIONS  |                    |            | 365  |
| --- | --------- | --- | ------------ | -------------- | ---------- | ------------------ | ---------- | ---- |
|     |           |     |              | TABLE          | X          |                    |            |      |
|     |           |     |              |                | (Section   | 5E)                |            |      |
|     |           | x   |              | Y              |            | z                  | 44  Y, z)  |      |
|     | 121=112   |     | 48234315     | = 3256?3       |            | 48234496  = 2=‘23  | 1.62599    |      |
|     | 1         |     |              | 4314  = 2 37   |            | 4375  = 547        | 1.56789    |      |
|     | 343 = 13  |     |              | 59049  = 3 ‘O  |            | 59392  = 2”29      | 1.54708    |      |
198425  = 5=7931  96889010407  = 713  96889208832  = 2’*3’13’  1.49762
|     | 121=11’  |       | 255879   | = 3913        |     | 256000  = 2”53   | 1.48887  |     |
| --- | -------- | ----- | -------- | ------------- | --- | ---------------- | -------- | --- |
|     | 37       |       |          | 32768  = 215  |     | 32805  = 3*5     | 1.48291  |     |
|     | 3200     | =2’S  | 4823609  | = 7641        |     | 4826809  =  136  | 1.46192  |     |
|     | 1        |       |          | 2400=2s3      | 52  | 2401  = I4       | 1.45567  |     |
702021632  = 21913  103  1977326743  = 7”  2679348375  = 3”531  1”  1.45261
|     | 1     |         |           | 512000  = 2125’  |     | 512001  = 357243  | 1.4433   | 1   |
| --- | ----- | ------- | --------- | ---------------- | --- | ----------------- | -------- | --- |
|     | 1     |         | 19140624  | = 2437547        |     | 19140625  = 5V    | 1.43906  |     |
|     | 7168  | = 2r07  |           | 78125  = 5’      |     | 85293  = 3*13     | 1.43501  |     |
|     | 3     |         |           | 125=5’           |     | 128=27            | 1.42657  |     |
|     | 5     |         |           | 177147=3”        |     | 177152  =2”‘173   | 1.41268  |     |
Recently,  Oesterle  posed  the  problem  to  decide  whether  there  exists  an
absolute  constant  C such that  c(x, y, z) < C for all  x, y, z. Masser  conjec-
tured  the  stronger  assertion  that  c(x, y, z) < 1 + E, when  z exceeds some
bound  depending  on E only.  For  a survey of related  results and  conjectures
| see Stewart  |     | and  Tijdeman  |     | [19].  |     |     |     |     |
| ------------ | --- | -------------- | --- | ------ | --- | --- | --- | --- |
It  might  be interesting  to  have  some  empirical  results  on c(x, y, z), and
to search for x, y, z for which  it is large.  From  the preceding  sections it may
be  clear  that  such  x,  y,  z  correspond  to  relatively  short  vectors  in
appropriate  approximation  lattices.  As  a  byproduct  of  the  proofs  of
Theorems  4.6 and  5.4 we computed  the value  of c(x, y, z), corresponding  to
many  short  vectors  that  we came  across  in  performing  the  algorithm  of
Fincke  and  Pohst.  All  examples  that  we found  with  c(x, y, z) > 1.4 are
listed  in  Table  X.  Our  search  was rather  unsystematic,  so  we do  not
guarantee  that  this  list  is  complete  in  any  sense. The  largest  value  for
| c(x, y, z) that  |     | occurred  | is 1.626, which  |              | was reached  | by         |     |     |
| ---------------- | --- | --------- | ---------------- | ------------ | ------------ | ---------- | --- | --- |
|                  |     | x=  112,  |                  | y=32x56x73,  |              | ~=2~‘x23.  |     |     |
These  results  do not  seem to yield  any heuristical  evidence  for the truth  or
| falsity  | of the  | above  | mentioned  | conjecture.  |     |     |     |     |
| -------- | ------- | ------ | ---------- | ------------ | --- | --- | --- | --- |
ACKNOWLEDGMENTS
The  author  wishes  to  thank  Professor  R.  Tijdeman  and  Dr.  F.  Beukers  for  their  helpful
remarks.  He  was  supported  by  the  Netherlands  Foundation  for  Mathematics  (SMC)  with

366
|     |     |     | B. M.  | M.  DE  | WEGER  |     |     |
| --- | --- | --- | ------ | ------- | ------ | --- | --- |
linancial  aid  from  the  Netherlands  Organization  for  the  Advancement  of  Pure  Research
(ZWO).  All  machine  computations  were  performed  on  the  IBM-3083  computer  at  the
| Centraal  Reken Instituut  |     | of the University  |     | of Leiden.  |     |     |     |
| -------------------------- | --- | ------------------ | --- | ----------- | --- | --- | --- |
REFERENCES
1. M. K. AGRAWAL,  J. H. COAX.  D. C. HUNT, AND A. J. VAN DERP OCIRTENE, lliptic  curves
| of conductor  | 11,  | Math.  Compuf.  | 35  | (1980), 991-1002.  |     |     |     |
| ------------- | ---- | --------------- | --- | ------------------ | --- | --- | --- |
2. L. J. ALEX,  Diophantine  equations  related  to  finite  groups.  (1976),
|     |     |     |     |     |     | Comm.  Algebra  | 4   |
| --- | --- | --- | --- | --- | --- | --------------- | --- |
77-100.
3. A. BAKER, “Transcendental  Number  Theory,”  Cambridge  Univ. Press, London,  1975.
| 4. A.          | H.   |             | The       | equations  | 3x’-  2 =$  | and  8x2 - 7 = ?,  |             |
| -------------- | ---- | ----------- | --------- | ---------- | ----------- | ------------------ | ----------- |
| BAKER          | AND  | DAVENPORT,  |           |            |             |                    | Quart.  J.  |
|                |      | (1969).     | 129-137.  |            |             |                    |             |
| Math.  Oxford  | (2)  | 20          |           |            |             |                    |             |
5. A. J.  “Multi-dimensional  Continued  Fraction  Algorithms,”  Dissertation,
BRENTJES,
| University  | of Leiden,  | 1981.  |     |     |     |     |     |
| ----------- | ----------- | ------ | --- | --- | --- | --- | --- |
6. W. J. ELLISON, “Recipes for Solving  Diophantine  Problems  by Baker’s Method,”  SCm. de
| Theorie  des Nombres,  |     | Talence,  | 197&1971,  |     | exp. No. 11.  |     |     |
| ---------------------- | --- | --------- | ---------- | --- | ------------- | --- | --- |
7. I-J. FINCKE AND M.  POHST,I mproved  methods for calculating  vectors of short  length in a
lattice, including  a complexity  analysis, Math.  Comput.  44  (1985), 463471.
8. J. C. LAGARIAS AND A. M.  ODLYZKO. Solving low-density  subset sum problems,  J.  Assoc.
| Compur.  Mach.  | 32  | (1985),  229-246.  |     |     |     |     |     |
| --------------- | --- | ------------------ | --- | --- | --- | --- | --- |
9. A. K. LENSTRA, H. W. LENSTRAJ R., AND L. LovAsz, Factoring  polynomials  with  rational
| coefficients, Math.  |     | Ann.  261 (1982),  |     | 515-534.  |     |     |     |
| -------------------- | --- | ------------------ | --- | --------- | --- | --- | --- |
10. A.  K.  LENSTRA. “Polynomial-Time  Algorithms  for  the  Factorization  of Polynomials,”
| Dissertation,  | University  | of Amsterdam.  |     | 1984.  |     |     |     |
| -------------- | ----------- | -------------- | --- | ------ | --- | --- | --- |
11. K.  MAHLER, “Lectures  on  Diophantine  Approximations  I, g-adic  Numbers  and  Roth’s
| Theorem,”  | Univ. of Notre  | Dame Press, Notre  |     |     | Dame,  1961.  |     |     |
| ---------- | --------------- | ------------------ | --- | --- | ------------- | --- | --- |
12. M.  M~GNO~TE AND M.  WALDSCHMIDT. Linear  forms in  two  logarithms  and  Schneider’s
| method,  Math.  | Ann.  | 231 (1978),  | 241-267.  |     |     |     |     |
| --------------- | ----- | ------------ | --------- | --- | --- | --- | --- |
13. A. M.  ODLYZKO AND  H. J. J. TE  RIELE, Disproof  of the  Mertens  conjecture,  J.  Reine
| Anger.  Math.  | 357  | (1985).  138-160.  |     |     |     |     |     |
| -------------- | ---- | ------------------ | --- | --- | --- | --- | --- |
14. A.  PETHO AND  B. M.  M.  DE WEGER, Products  of prime  powers  in  binary  recurrence
sequences, Part  I: the hyperbolic  case, with  an application  to the generalized  Ramanujan-
| Nagell  equation,  |     | Math.  Comput.  | 47  | (1986), 713-727.  |     |     |     |
| ------------------ | --- | --------------- | --- | ----------------- | --- | --- | --- |
15. A. J. VAN  DER POORTEN,L inear  forms in logarithms  in the p-adic  case, in “Transcendence
Theory:  Advances  and  Applications”  (A.  Baker  and  D. W.  Masser,  Eds.),  Chap. 2,
| Academic  | Press, New  | York,  | 1977.  |     |     |     |     |
| --------- | ----------- | ------ | ------ | --- | --- | --- | --- |
16. H.  RUMSEY  ANU  E. C.  POSNER,  On  a class of exponential  equations,  Proc.  Amer.  Math.
| Sot. 15 (1964).  | 974-978.  |     |     |     |     |     |     |
| ---------------- | --------- | --- | --- | --- | --- | --- | --- |
17. A.  SCHINZEL,  On two  theorems of Gelfond  and some of their  applications,  Acfa  Arith.  13
| (1967),  177-236.  |     |     |     |     |     |     |     |
| ------------------ | --- | --- | --- | --- | --- | --- | --- |
18. T. N.  SHOREY  AND  R.  TIJDEMAN,  “Exponential  Diophantine  Equations,”  Cambridge  Univ.
| Press, London,  | 1986.  |     |     |     |     |     |     |
| --------------- | ------ | --- | --- | --- | --- | --- | --- |
19. C. L. STEWART  AND  R.  TIJDEMAN,  On  the Oesterl&Masser  conjecture,  Monatsh.  Math.
102 (1986), 251-257.
20. R. J. STROEKERA ND  R. TIJDEMAN, Diophantine  equations,  in “Computational  Methods  in
Number  Theory”  (H. W. Lenstra,  Jr. and R. Tijdeman,  Eds.), Part II, MC  Tract  No. 155,
| pp. 321-369,  | Mathematisch  |     | Centrum,  | Amsterdam,  | 1982.  |     |     |
| ------------- | ------------- | --- | --------- | ----------- | ------ | --- | --- |
21. S. S. WAGSTAFF,  Solution  of  Nathanson’s  exponential  congruence,  Math.  Compuf.  33
| (1979),  1097-l  | loo.  |     |     |     |     |     |     |
| ---------------- | ----- | --- | --- | --- | --- | --- | --- |

|     | DIOPHANTINE  | EQUATIONS  |     | 367  |
| --- | ------------ | ---------- | --- | ---- |
22. M.  A lower  bound  for linear  forms in logarithms,  Acta  Arifh.  37  (1980),
WALDSCHMIDT,
257-283.
| 23. B.              | Approximation  | lattices  of p-adic  | numbers,    |             |
| ------------------- | -------------- | -------------------- | ----------- | ----------- |
| M.  M.  DE  WEGER,  |                |                      | J.  Number  | Theory  24  |
(1986),  7Ck88.
24. B. M. M.  DE WEGER, “Products  of prime  powers  in binary  recurrence  sequences. Part  II:
The  elliptic  case, with  an application  to a mixed  quadratic-exponential  equation,
Math.
(1986),  729-739.
Comput.  47