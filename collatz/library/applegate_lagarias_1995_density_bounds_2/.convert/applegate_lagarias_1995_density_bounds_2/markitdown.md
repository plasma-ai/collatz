MATHEMATICSO F COMPUTATION
VOLUME6 4, NUMBER2 09
JANUARY 1995, PAGES 427-438
DENSITY BOUNDS FOR THE 3x + 1 PROBLEM.
II. KRASIKOVI NEQUALITIES
DAVID APPLEGATEA ND JEFFREY C. LAGARIAS
Dedicated to the memory ofD. H. Lehmer
Abstract. The 3x + 1 function T(x) takes the values (3x+l)/2 if x is
odd and x/2 if x is even. Let a be any integer with a £ 0 (mod 3). If
na(x) counts the number of n with |«| < x which eventually reach a under
iteration by T, then for all sufficiently large x , na(x) > xsx . The proof is
based on solving nonlinear programming problems constructed using difference
inequalities of Krasikov.
1. Introduction
The 3x+1 problem concerns the iteration of the function T: Z —►Z defined
by
^ti if;ç = 1 (mod2),
(1.1) T(x) = -
ifx = 0(mod2).
The 3x+1 conjecture asserts that, for all « > 1, some iterate T^k\n) = 1 (see
[4]). This paper studies, for a e Z, the function
(1.2) na(x) = #{«: |«| < x and some T{k)(n) = a, k>0}.
It is well known that the growth of na(x) depends on the residue class of
a (mod 3). If a = 0 (mod 3), then the preimages of a under T are exactly
{2ka: k > 0} ; hence na(x) grows logarithmically with x . Consequently, we
assume a ^ 0 (mod 3), and our object is to prove lower bounds of the form
(1.3) 7ta(x) > xy for x > Xo(a),
for some constant y > 0. In part I we showed one can take y = .65 using an
approach initiated by Crandall [2] and extended by Sander [5].
In this paper we derive bounds (1.3) using systems of difference inequalities
found by Krasikov [3]. For each k > 2 there is a system J^k of such inequali-
ties; Krasikov [3] used J$ to obtain y = .43 in (1.3), and Wirsching [6] used
J^ to obtain y = .48. We extract information from the inequalities J^, by
constructing families of auxiliary linear programs whose entries depend (non-
linearly) on a parameter X := 2y. These linear programs have the property that
a nonzero feasible solution yields a proof of (1.3) for its associated value of y.
In this fashion, using a well-chosen linear program derived from Jg, we obtain
by a computer-assisted proof the following result.
Received by the editor May 3, 1993 and, in revised form, December 17, 1993.
1991 MathematicsS ubject Classification.P rimary 11B37,2 6A18;S econdary3 9B12, 58F08.
©1995 American Mathematical Society
0025-5718/95 $1.00+ $.25 per page
427

| 428 |     | DAVID APPLEGATEA  | ND J. C. LAGARIAS |     |     |
| --- | --- | ----------------- | ----------------- | --- | --- |
Theorem 1.1. For each a^O  (mod 3),  there is a positive constant  ca such that
| (1.4)  |     | na(x) > caxiX   for all x>  |     |     | a.  |
| ------ | --- | --------------------------- | --- | --- | --- |
The proof  of Theorem  1.1 consists of writing down the linear program  and
an explicit  nonzero  feasible  solution.  This  proof  is too  long to  write  down
conveniently,  as the linear  program  has  5(39 -  1) variables.  In §3 we indicate
how the linear program is obtained.
The Krasikov  inequality  approach  for bounding  y in (1.3) appears  superior
to the tree-search  approach  studied  in part  I. The weakness of the tree-search
approach  is that  it does not  make full use of the fact that  the leaves of the
trees are somewhat  well distributed  in congruence  classes  (mod  3k),  so that
the worst-case behavior  assumed in the estimate  of Theorem  2.1 of [1] cannot
occur.  Krasikov  inequalities  capture  this "mixing"  effect to some degree, even
while searching to a much smaller depth  k.  On the other hand, the Krasikov
inequality  approach  cannot give bounds  for the quantities  nk(a)  studied  in part
I, nor does it seem adaptable  to obtain  any sort of upper bound  estimates.
In §4 we discuss Krasikov's  conjecture  that,  for any  e > 0,  a bound  of the
form
| (1.5)  |     | ita{x)>xx~E  |   forx>xo(a,e), |     |     |
| ------ | --- | ------------ | --------------- | --- | --- |
is implied by the inequalities  J% , for sufficiently large  k . The numerical ev-
idence strongly suggests that  this is true.  We indicate  obstacles to obtaining  a
rigorous proof of ( 1.5).
|     |     | 2. Krasikov-based  |     | lower  | bounds |
| --- | --- | ------------------ | --- | ------ | ------ |
Krasikov  [3] developed a set of difference inequalities  for counting  the num-
| ber of  3x + 1 iterates  |     | below a given bound.  |     | Define |     |
| ------------------------ | --- | --------------------- | --- | ------ | --- |
(2.1)
n'a(x) :=#{«:  |«| <x,  some  TU)(n) = a,  all \T{,)(n)\ < x for 0 < i < j}.
Note  that  n*(x)  < na(x).  For  each  residue  class  m  (mod  3*)  with  m  ^  0
| (mod  3),  | Krasikov  | defines the function |     |     |     |
| ---------- | --------- | -------------------- | --- | --- | --- |
(2.2)  (¡/¡¡(y) := inf{n*(2ya):  a = m (mod 3k) and a is not in a cycle}.
This is well defined because there always exists some  a = m (mod  3*) not in a
cycle, namely  a = 2l for suitable1  / > 3, because 2 is a primitive  root  (mod 3*)
for all k > 1. The definition immediately implies that
| (2.3)  | W_x{y=)  min{^00,  |     | 0?+3'"'OO.¿ r2'3*"'O0}> |     |     |
| ------ | ------------------ | --- | ----------------------- | --- | --- |
and also that
| (2.4a)  |     | <l>k(y)i s a nondecreasing  |     | function  | of y, |
| ------- | --- | --------------------------- | --- | --------- | ----- |
| (2.4b)  |     | <f>km(y)> l   fory>0.       |     |           |       |
'The  infimum  in (2.2) is actually attained  by some  a = 2l . The infimum  is attained  because
4>™(y) is integer-valued,  so let  a0  be the minimal  choice of  a =  m (mod 3*)  attaining  it, and
let  j  be maximal  with  T^(n)  =  <zo.  for any  n  counted  in  n* (2yao).  It suffices to choose
2'sao  (mod3J+í:).

|     |     | DENSITYB  | OUNDSF OR THE 3x + 1  PROBLEM.I I |     | 429 |
| --- | --- | --------- | --------------------------------- | --- | --- |
It is easy to see that
| (2.5)  |     | 0?lv) = $"lv-l),  |     |    if m =1  | (mod 3), |
| ------ | --- | ----------------- | --- | ----------- | -------- |
and this relation  can be used to express information  purely in terms of  (j)k(y)
with  m = 2 (mod 3).  Krasikov's  inequalities2  are as follows.
Proposition 2.1. Set a = log23  = 1.585. Then,f or all k>2,
(2.6a)   <t>Z{y)><pt?(y-2)+  <pk*?-2)/3+(y a -2)    if m = 2 (mod 9),
| (2.6b)   (bk"(y)>(b4km(y-2)  |     |     |     |     | if m = 5 (mod 9), |
| ---------------------------- | --- | --- | --- | --- | ----------------- |
(2.6c)   W(y)><pim(y-2)  + <l>k2?-l)%+  a-l)    if m = 8 (mod 9).
Proof.  Let  (T*)~x denote the inverse operator to  T  on the domain  {«: « = 1
or 2 (mod 3)} , which is
|     | (T*)-U                        | ï = i{2"}  |     | if»sl,4,5,               | or7(mod9), |
| --- | ----------------------------- | ---------- | --- | ------------------------ | ---------- |
|     | 1    '    [n)     \{2n,2^fi}  |            |     |   if « = 2 or 8 (mod 9). |            |
The  inequalities  essentially encode  (T*)~x  iterated  the  minimal  number  of
times necessary to give images in the set  {«: « = 2 (mod 3)} , which is
|     |     |                | ' {4«, ^}           |    if « = 2 (mod 9), |              |
| --- | --- | -------------- | ------------------- | -------------------- | ------------ |
|     |     | (7—)-'(») = |  | {4«}                | if « = 5 (mod 9),    |              |
|     |     |                | . {4«, 2«^i}   if«  |                      | = 8 (mod 9). |
For more details, see [3, Lemma 4].   G
| For convenience  |     | in what follows, we use the abbreviation |     |               |     |
| ---------------- | --- | ---------------------------------------- | --- | ------------- | --- |
| (2.7)            |     | [3*] := {m (mod 3k):m                    |     | = 2 (mod 3)}. |     |
Let Jfc  denote the system of inequalities  (2.6) for  {(j)k(y): m e [3*]}.  We
want to use these  difference inequalities  to get lower bounds  for the  j>k(y).
These inequalities  relate the functions  (f)k at a value  y  to  </>£"a,t'  other values
y',  some of which are retarded values y' <y  , while others are advanced values
y'  > y.  We cannot  immediately  extract lower bounds,  owing to the presence
of advanced  values.  We can get lower bounds  directly  from  sets of inequalities
containing  no advanced  values.  Property  (2.4) allows us to obtain  weaker in-
equalities  containing  only retarded  values, by replacing each  y'  > y  with the
value  y —p   for some  p > 0.  We call this replacement  operation  p-truncation.
Next,  note that  the right sides of the inequalities  (2.6a)-(2.6c)  involve only
(j)" with  «  =  2 (mod  3).  We can  obtain  new inequalities  by replacing  any
term  <f>"(y')a ppearing  on the right side of such an inequality  by substituting
the Krasikov  inequality  (2.6) for  4>"(y').  We call this procedure  splitting the
term.  Splitting operations  can be applied repeatedly, in many possible orders.
We consider the following general method to obtain a set of inequalities start-
ing from the  3k~x inequalities  J^  • Perform  some finite sequence of splittings
of terms for each of these inequalities,  and after this,  /¿-truncate each inequality
| to obtain a system of  |     | 3*"'    | inequalities of the form |                      |     |
| ---------------------- | --- | ------- | ------------------------ | -------------------- | --- |
| (2.8)                  |     | W>EC0'  |                          | -a')>    all«ze[3*]. |     |
ieim
2Krasikov  actually  proves  the slightly stronger  bound  4>^(y) > <pkm{y-   2) + \y + a],  if  m =
5 (mod 9), but we will not make use of this.

| 430  |     | DAVID APPLEGATEA  |     | ND J. C. LAGARIAS |     |
| ---- | --- | ----------------- | --- | ----------------- | --- |
Here, each  Im is a different finite indexing set, and in this system of inequalities
all arguments are strictly retarded, i.e., all a, > 0.  As an example of this method
| applied to a single inequality,  |     |     | start with |     |     |
| -------------------------------- | --- | --- | ---------- | --- | --- |
<P?(y)>(t>f(y-2) + <l)\(+y  a-i),
split the last term to obtain
|     | <t>f{y>)  4>f(y'   |     | 2) + <P52+( ya- 3)  |     | + (f>2(+y 2 a-2), |
| --- | ------------------ | --- | ------------------- | --- | ----------------- |
then split the second term to obtain
|     | <r?(y) > 4>?{y- 2)  |     | + (b22(+y  a-5)  |     | + 4>2x+(y  2a-2), |
| --- | ------------------- | --- | ---------------- | --- | ----------------- |
then  /¿-truncate to get
<t>?(y>)  4>?{y-  2) + éA(y+  a - 5) + (j)2x-( yp ).
For a fixed  k,  one can obtain  infinitely  many different  systems (2.8) by this
method.  It is important  that  p > 0, to apply Theorem 2.1 below.
Let ¿¿?ud enote a system of  3k~x inequalities  (2.8) obtained  by this method,
where  p  indicates  the value of the  /¿-truncation  parameter.  Any such system
potentially  yields exponential  lower bounds  for all  (j)k(y), of the form
|     |     | Wiy)>a<%V,  |     |    all y > 0, |     |
| --- | --- | ----------- | --- | ------------- | --- |
where  a  >  0  and  X >  1 is fixed, by associating  to it a linear  program  (L¿)
given by
|     | maximize  |     | c\  |     |     |
| --- | --------- | --- | --- | --- | --- |
(2.9a)
|     | ^<Zieim^-a'>  |     |     |     | all me  [3*], |
| --- | ------------- | --- | --- | --- | ------------- |
(2.9b) c] < cj#'3' ,1  = 0,1,2,  all n e [3>],  1 < j < k -  1,
(La) i
| (2.9c) | c] >0,  |     |     |     | aline  [&],  l<j<k, |
| ------ | ------- | --- | --- | --- | ------------------- |
| (2.9d) | c2<     | 1.  |     |     |                     |
The key ingredients  in this linear  program  are (2.9a) and  (2.9b), which encode
a reversing  of the inequalities  (2.8) and the inequalities  (2.3), respectively.
Theorem  2.1. Suppose  that  the linear  program  (L¿)  associated  with a system
of inequalities (2.8) has a feasible solution with c2 > 0.  Then  c" > 0 for all
« G [3j],  1 < j  < k,  and there exists a positive constant  a  such that
| (2.10)  |     | (P1(y)>ac]Xy  ,  ally>0, |     |     |     |
| ------- | --- | ------------------------ | --- | --- | --- |
for all n e [3-'], l<j<k.
Proof.  Let  p  =  min{a,:  i  in  some  Im},  and  note  that  necessarily  p  >  0
because  /¿-truncation  was used.  We prove, by induction  on the integer  /,  that
(2.10) holds for all y £ [0, Ip].  To handle the base case, define the integer M
by
|     | (M -i)p<  |     | max{a,  | : i in some  | Im) < M p. |
| --- | --------- | --- | ------- | ------------ | ---------- |
Since  <t>"j(y>)   1, if we choose  a > 0  small enough, then  (2.10) will hold for
all y e [0, M p.]. For the induction  step, suppose  / > M  and that (2.10) holds

DENSITY BOUNDS FOR THE 3x + I PROBLEM.I I 431
on [0, lp]. If y e (lp, (I + l)/¿], then all y - a¡■e [0, Ip .], and the induction
hypothesis and (2.9a) give
cw>EC^-a'')
ieim
IG/m \l6/m
> acknXy, all m G [3fc].
It remains to treat 0"(y) having 1 < /' < /c. We proceed by a second, downward
induction on _/', the base case j = k being proved. Now suppose case j +1 is
proved; then
V¡[y) = min(^+1(y), ^(y), ^^(y))
> min^-A' , acn+? Xy, ac^2'3'Xy)
= aXymin(c]+x,c]:fJ,cj:2'y)
> ac)Xy, all « G [V],
using the induction hypothesis and (2.9b). This completes the second induction
which in turn completes the first induction. Finally, c\ > 0 implies that all
c] >0, on using (2.9b). D
We now have two problems: first, for a given system Sfu to maximize the
allowable value of X, and second, to find that system .5^ maximizing this
quantity. We consider these in order.
For any fixed system =2^ given by (2.8), if it has a solution with c\ > 0, it
has one with c2 = 1 by rescaling the variables. Hence the problem of finding
the maximal X attainable using Theorem 2.1 is just the nonlinear programming
problem
J maximize X
\ (L0 has a feasible solution with c\ = 1.
Let X*(J*?ß)d enote the optimal value of (N); note that this value is attained.
We let p -+ 0 and consider the limiting system obtained with p = 0, since one
has
lim X*(£?„)=X*(3G).
tí—>o+
However, for the limiting system Sf§ we can only conclude via Theorem 2.1
that there are values c" > 0 such that for each e > 0 there is some a(e) > 0
with
<PHy>) a(e)c](X*(3>0)f-e)y , all y > 0.
To solve the system (N) for a given .26. we treat it for each fixed value of X as
a linear programming program (L0 and see if the optimal solution3 has c\ > 0.
Now we numerically locate an approximation Â*(-26) to the maximal value
3S ince all the constraints in (L¿i) are homogeneous except the last constraint c2 < 1 , and since
taking all cj = 0 is always a feasible solution, the optimal solution has either c2 = 0 or c2 = 1 .

| 432  | DAVID APPLEGATEA  | ND J. C. LAGARIAS |     |
| ---- | ----------------- | ----------------- | --- |
X*( .26) by a bisection  search, starting  from the a priori  bounds  1 < X* < 2,
such that
| (2.11) | Â*(-26)<A*(.So)<Â*(+.2 1ê)0 - |     |     |
| ------ | ----------------------------- | --- | --- |
The a priori  upper bound  X* < 2  follows because a  3x + 1 tree has at most
two branches  at each node, hence no more than  2k  nodes at depth  k ; hence
| all (¡)k(y) < 2y . We discard any system J26 having X*<  |     |     |  1. |
| -------------------------------------------------------- | --- | --- | --- |
It remains to choose .26 to maximize  A*( -26), over all systems .26 derivable
from  Krasikov's  inequalities  J^  .  This  seems to be a difficult problem  which
very likely does not  have  a nice answer.  The  splitting  procedure  and  the  p-
truncation  operation  interact  in a complicated  fashion,  as we now show.
|     | 3. Solving  | linear  programs |     |
| --- | ----------- | ---------------- | --- |
We consider  several splitting procedures  based on heuristic  splitting rules.
The simplest case to consider is No Splitting:  directly  /¿-truncate the original
inequalities  (2.6).  The resulting values  A*( .26) appear in Table 3.1, up to k = 9.
| Table  | 3.1. Krasikov lower bounds:  | No Splitting |     |
| ------ | ---------------------------- | ------------ | --- |
K
y'k
1.330924 0.412428
1.455956
0.541967
1.506537 0.591237
1.523923 0.607790
1.543372 0.626086
1.553768 0.635771
1.561429 0.642867
1.568114 0.649031
This table gives also the corresponding  value for  y in (1.3), which is computed
for X = X*(5?o)b y
logX
| (3.1) | y = iog2(A) = |     |     |
| ----- | ------------- | --- | --- |
log 2'
In Table 3.2 we give an optimal  solution  to the linear program  (Lf)  for  k = 2
and 3, for X = X*0(5?■o)
| Table  3.2. Optimal L. P. solution: No Splitting  |     |     | (k = 2,3) |
| ------------------------------------------------- | --- | --- | --------- |
c\ = 2.516443     c\ = 1.037679     c\ = 1.489515
c\ = 1.771362
| c¡ = 1.000000 | c\x =2.119809  | .14 _ 1.187108 | c]7 = 2.679816 |
| ------------- | -------------- | -------------- | -------------- |
| c¡ = 1.564538 | c20 = 2.199682 |                | c26= 1.961256  |
c323= 1.000000
| depth k = 2 |     | depth k = 3 |     |
| ----------- | --- | ----------- | --- |
A theoretical  upper  bound  for the value  of  X*(S?)  attainable  using the No
Splitting rule on Sk  for any k  is X = 1.596823, the positive root of
| (3.2) | 1 = X~2 + \(Xa~2 + 1), | a = log2 3. |     |
| ----- | ---------------------- | ----------- | --- |

DENSITY BOUNDS FOR THE 3x + 1  PROBLEM. II 433
To show this, note that (2.9b) implies that
„n+2-3*
| (3.3) |     |     | <3Wt + <£+3" +*i |     |     |
| ----- | --- | --- | ---------------- | --- | --- |
Lfc-i
The No Splitting inequalities (2.9a) are
Am +44m-2)/3A"-
| (3.4a) |     | <c  |     | if m = 2 (mod 9), |     |
| ------ | --- | --- | --- | ----------------- | --- |
Lk  ^Ht
| (3.4b) |     | <c 4m |     | if «i = 5 (mod 9), |     |
| ------ | --- | ----- | --- | ------------------ | --- |
4m ,      J2m-l)/3
| (3.4c) |     | ck   ^ ck |       +  c | if m = 8 (mod 9). |     |
| ------ | --- | --------- | ---------- | ----------------- | --- |
k-l
Let
|     |     |     | Ck=   £  | «T- |     |
| --- | --- | --- | -------- | --- | --- |
me[3*]
Then, adding up all the inequalities  (3.4) over  {m: m £ [3k]} and substituting
| (3.3) on the right side of the resulting  |     |     | inequality                 | yields |     |
| ----------------------------------------- | --- | --- | -------------------------- | ------ | --- |
|                                           |     |     | ck<ckX-2  + \ck(Xa~2 + l). |        |     |
Since ck > 0, the upper bound (3.2) on A follows. The k = 9 bound in Table
3.1 is quite close to the upper bound A = 1.596823.
Next we consider  the effect of splitting  some terms  in (2.6).  We start  with
Advanced Splitting:  if a term  c"(y')  is advanced,  i.e.,  y'  > y,  then  split  it.
Do this until no more  splitting is possible, which occurs when all remaining
advanced  terms  are  c2.  Advanced  Splitting  appears  reasonable  because  p-
truncation  only weakens advanced  terms.  The resulting optimal  values  Â*(.26)
and  exponents  y  for  Advanced  Splitting  appear  in Table  3.3.  It shows that
splitting terms helps in getting better exponent bounds, and these bounds exceed
| the theoretical  | limit possible using the No Splitting rule. |                 |                |           |           |
| ---------------- | ------------------------------------------- | --------------- | -------------- | --------- | --------- |
|                  | Table                                       | 3.3.  Krasikov  | lower bounds:  | Advanced  | Splitting |
n
|     |     |     | 1.330924 | 0.412428 |     |
| --- | --- | --- | -------- | -------- | --- |
|     |     |     | 1.454167 | 0.540193 |     |
|     |     |     | 1.533045 | 0.616400 |     |
|     |     |     | 1.598484 | 0.676704 |     |
|     |     |     | 1.651222 | 0.723534 |     |
|     |     |     | 1.688407 | 0.755663 |     |
|     |     |     | 1.716310 | 0.779311 |     |
|     |     |     | 1.738468 | 0.797817 |     |
In Table 3.4 we give optimal  solutions  to the linear program  (L¿) for  k = 2
| and 3 for X=  |  X*(3b)- |     |     |     |     |
| ------------- | -------- | --- | --- | --- | --- |
Table  3.4. Optimal L. P. solution: Advanced Splitting  (k = 2,3)
| c¡ = 1.771362 |     |     | .2 _ 2.665871    cl = 1.193517 |     | c\ = 1.809290 |
| ------------- | --- | --- | ------------------------------ | --- | ------------- |
c\ = 1.000000 ,11 _ 2.114611    c14 _ 1.260696   c17 _ 2.661316
3    _
c\ = 1.564538 cf  = 2.523814   cf  = 1.000000   cf  = 2.061603
|     | depth k = 2 |     |     | depth k = 3 |     |
| --- | ----------- | --- | --- | ----------- | --- |

434 DAVID APPLEGATE AND J. C. LAGARIAS
Table 3.5. Krasikov lower bounds: 8 (mod 9) Splitting
n
1.353400 0.436589
1.527333 0.611015
1.583694 0.663294
1.641865 0.715335
1.674310 0.743566
1.7021 1 0.767388
1.727744 0.788890
1.746603 0.804552
This splitting rule is not optimal. In the case k = 2 it fails to do as well
as Krasikov's bound y = .43, which he analytically derived from the k = 2
inequalities.
We next consider 8 (mod 9) Splitting: split every term cj(y) having « =
8 (mod 9), and also split any advanced term that can be split. For k = 2
this agrees with the splitting rule that Krasikov [3] implicitly used. The bounds
we obtain for X*(¿¿ó) for 8 (mod 9) Splitting are given in Table 3.5; they are
superior to the Advanced Splitting bounds.
In Table 3.6 we give the optimal solutions for k = 2 and 3 for the linear
program (L0 for A = Â*(.26), and in Table 3.7 we give the value for k = 4.
We notice a regularity in these optimal solutions, namely that all c" = 1 when
« = 8 (mod 9). It seems nonintuitive that splitting all 8 (mod 9) functions,
even when they have a retarded argument, yields a larger value of A*( .26) than
that obtained by not splitting terms with a retarded argument, but it so proves.
Table 3.6. Optimal L. P. solution: 8 (mod 9) Splitting (k = 2, 3)
c\= 1.831692 c\ =2.701465 c\ = 1.064138 c¡ = 1.000000
c\ = 1.000000 c\x =2.332141 ci4 = 1.158062 c17 _ 1.000000
3 —
cf = 1.000000c20 = 2.482365 c23 _ 1.000000 ,26 _ 1.000000
depth k = 2 depth k = 3
We experimented with Partially Optimized Greedy Splitting: for each given
inequality, compute which single terms will increase A* when split individually,
then split all of these simultaneously for all inequalities, and iterate until either
A* does not increase or else no more single terms improve A* when split. In
fact this procedure continued to improve A* in smaller and smaller increments
with no sign of terminating, so we halted the process when A* increased by less
than .0001 in one step. This method improves on 8 (mod 9) Splitting for all
k > 4 that we tried. However, the regularity in an optimal solution of (L¿)
that all c" = 1 when « = 8 (mod 9) does not hold. For k = 9 it gave the
exponent y = .810454 when we halted it. The resulting linear program4 gives
a proof of Theorem 1.1.
4I mplementations of Partially Optimized Greedy Splitting are sensitive to roundoff error in
implementing the decision rule for which terms to split, so that our particular computation may not
be easily reproducible. The splitting rule used in 8 (mod 9) Splitting avoids this issue, allowing
the exponent .804 to be more easily checked.

DENSITY BOUNDS FOR THE 3x + 1  PROBLEM. II 435
Table  3.7. Optimal L. P. solution:  8 (mod 9) Splitting  (k = 4)
|     | c\  =3.179753   c\  = 1.313029 |     |     | c\  = 1.000000 |
| --- | ------------------------------ | --- | --- | -------------- |
,32 _
|     | cf  = 2.790878     |     | 1.434117           | cf = 1.000000  |
| --- | ------------------ | --- | ------------------ | -------------- |
|     | c|6 = 3.354117     |     | c¡9= 1.237611 cf   | = 1.000000     |
|     | c^1=  2.588165 cf  |     | = 1.337320 cf      | =              |
|     | rf8 = 2.647338     |     | cf  = 1.267799 cf  | = 1.000000     |
|     | cf  = 2.508088     |     | ,68 1.112751       | c 1.000000     |
|     | c20=   3.293192    |     | cP = 1.031927      | cf  = 1.000000 |
|     | cf  = 3.596892     |     | c|° = 1.055520     | c53 _ 1.000000 |
|     | c¡4 = 3.104038 cf  |     | = 1.000000 cf      | = 1.000000     |
|     | 2 (mod 9)          |     | 5 (mod 9)          | 8 (mod 9)      |
Finally we considered  Ultimate Splitting:  continue  splitting  until all terms
are  c2  for various  values  of  j.   At each level there  remain  theree  variables
c2+x, c2+f , c?*?  , and the latter  two are then  eliminated  by substituting  the
inequalities  (2.3) for them.  In this way we get a linear program  (L¿) that  in-
volves only the  k  variables  {cj:  1 < j  <  k}.  Table  3.8 gives the values of
X*(S?) and  y obtained,  up to  k = 6.  It seems evident  that  the exponents  y
are converging to a limit below 1. This procedure  splits an exponential  num-
ber of times and, empirically,  Table 3.8 indicates  that this discards  too much
| information  | to get  y —>1  as                   | k —>o o. |     |                     |
| ------------ | ----------------------------------- | -------- | --- | ------------------- |
|              | Table  3.8. Krasikov lower bounds:  |          |     | Ultimate  Splitting |
K
y'k
|     |     |                 | 1.353400 0.436589 |     |
| --- | --- | --------------- | ----------------- | --- |
|     |     |                 | 1.527463 0.611137 |     |
|     |     |                 | 1.530090 0.613616 |     |
|     |     |                 | 1.530094 0.613620 |     |
|     |     |                 | 1.530094 0.613620 |     |
|     |     | 4.  KrASIKOV'S  | CONJECTURE        |     |
Krasikov  [3] conjectures  that, for any  e > 0, bounds of the form
| (4.1)  |     | na(x)>xx~e  |   forx>x0(a) |     |
| ------ | --- | ----------- | ------------ | --- |
can be derived  from  the Krasikov  inequalities  (mod  3^),  for sufficiently large
k.  This  seems  undoubtedly  true.  The  result  could  potentially  be rigorously
proved  by guessing a feasible  solution  to a suitable  family  of linear  programs
(Lt)  derived  by the method  of §3.  To do this,  one hopes to find systems of
inequalities  (2.7)  such  that  (L¿)  has  regularities  in the  optimal  solutions  of
such linear programs.

436 DAVIDA PPLEGATEA ND J. C. LAGARIAS
Table 4.1. Krasikov lower bounds: No truncation of advanced
terms
n
2*
Âk
1.353400 0.436589
1.527595 0.611262
1.612286 0.689108
1.662760 0.733580
1.694451 0.760818
1.720191 0.782569
1.744963 0.803196
1.761532 0.816831
What is the limit of the linear programming method using just the Krasikov
inequalities J^ of level kl Consider the following linear program (L^7) which
does no truncation:
( maximize c
<%< c4kmx-2+44_T2)/3/lQ"2 tf m = 2 (mod 9) *
c™< c4mX-2 if m = 5 (mod 9),
(LD c™< c4mX-2+ ck2™~mXa-' if m = 8 (mod 9),
cn < cn+!-y ( aU „ £ r3j]; / = 0, 1,2; l<j<k 1,
ci>0, all«G[3>], 1 <j <k,
c\< 1.
Now maximize A where (L^T) has a feasible solution with c\ = 1. Approxi-
mations ¿'(L^7) to the resulting quantities A*(L^T) are given in Table 4.1, for
2 < k < 9. The values in Table 4.1 exceed all the lower bounds in §3.
It seems intuitively reasonable that the bounds A*(L^T) should be theoretical
upper bounds for the optimal value of A for any linear program (L¿) obtained
by splitting from (2.6) with fixed k , with no truncation done. So far, we cannot
prove this, although it is true on all examples we computed. However, we
also have examples showing that, for linear programs (L¿) derived by splitting
alone, with no truncation done, splitting a term can sometimes increase X*. For
definiteness we state a weaker conjecture.
Conjecture 4.1. For any linear program (L¿) derived by repeated splitting from
the Krasikov inequalities J% (possibly using also J*j for 1 < I < k) and then
truncating, one has
a*(lT)>a*(lo.
We note that A*(L^T) are strictly increasing in k. This property is easy
to prove, for a feasible solution to (L^T) can be constructed from a feasible
solution to (L^J, ) by letting
,»1+3* = Cm+2-3* :=c
k-i
for all m e [3k]. Furthermore, this feasible solution can be shown to be not

DENSITY BOUNDS FOR THE 3x + 1  PROBLEM.I I 437
| optimal5  for  | (L^T),  hence |                |     |
| -------------- | ------------- | -------------- | --- |
| (4.2)          |               | X*(LD>X*(L^1). |     |
The nontruncated  linear program  (Lj^17)i s of a particularly  simple form.  If
Conjecture  4.1 is true, then a necessary condition  for Krasikov's  Conjecture  to
hold is
| (4.3)         |                                              | A*(LJtiT)-^2   asfc^oo. |     |
| ------------- | -------------------------------------------- | ----------------------- | --- |
| Now consider  | (L^7)  and introduce the averaged variables: |                         |     |
| (4-4)         |                                              | Cj,k: = j-W £           | cf. |
me[V]
| Adding up all the J¿-equations  |               | in  (L^7) yields     |     |
| ------------------------------- | ------------- | -------------------- | --- |
| (4.5)                           | cktk<ck>kX-2  | + \ck-Uk{ka-x+ka-2). |     |
At an optimal solution of  (Lj^7), all of the  m = 2, 5, 8 (mod 9) inequalities in
(Lj^7) must hold with equality; hence (4.5) then holds with equality.  Conversely,
if  (4.5) holds  with  equality  for a feasible  solution  of  (L^17), so must  all of
the  w  =  2,5,8  (mod  9)  inequalities  in  (L^7).  It follows that  a necessary
and sufficient condition  for (4.3) to hold is that  (L^17) have optimal  solutions
satisfying
| (4.6)  |     | cJ^iJç_ _^ j    ask^œ |     |
| ------ | --- | --------------------- | --- |
Ck,k
Can any of the splitting methods  of §3 be used to prove Krasikov's  Conjec-
ture?  By (3.2), the No Splitting inequalities  are not strong enough to yield (4.1).
A proof of (4.1 ) definitely requires that  some kind of nontrivial  splitting rule
be used. Both Advanced Splitting and 8 (mod 9) Splitting empirically appear to
retain enough information  to derive (4.1). However, there is no obvious pattern
| in the optimal  | solutions  | to such  (L¿). |     |
| --------------- | ---------- | -------------- | --- |
One can experiment  with splitting rules that yield optimal  solutions to  (L¿)
having a nice structure.  For example,  8 (mod 9) Splitting had optimal  solution
with  cf  =  1 for all  m =  8 (mod 9).  We checked that splitting all terms
that  were  5 or  8 (mod  9)  and  forcing  the  solutions  to have  cf  =  1 for  all
m  =  5  or  8 (mod  9)  by adding  extra  equality  constraints  led to little  loss
on the  exponent:  we obtained  y =  .788  for  k =  9,  compared  with  .804 for
8 (mod  9)  Splitting.  In  this  approach  splitting  is essentially  being  used  to
eliminate  variables  in the  linear  program.  The  results  for Ultimate  Splitting
demonstrate that there are limitations to the amount of elimination of variables
allowed using this approach.
These experiments  show that  the bounds  implied by systems of difference
inequalities for nondecreasing functions have a surprising complexity.  It seems
| a fruitful  area for further  |     | study. |     |
| ----------------------------- | --- | ------ | --- |
5This holds because some inequality  in  J^   is strict for these values.  Otherwise, all  £•£■_=,
c™+i  =  c™_?f'3  , and  by downward  induction  on  k,  all  c^  are equal,  which  contradicts
optimality for k = 2 .

| 438 | DAVID APPLEGATE AND J. C. LAGARIAS |     |
| --- | ---------------------------------- | --- |
BIBLIOGRAPHY
1. D. Applegate and J. C. Lagarias, Density bounds for the  3x + 1  problem, I. Tree-search
method,M  ath. Comp. 64 (1995), 411-426.
2. R. E. Crandall, On the " 3x + 1 " problem, Math. Comp. 32 (1978), 1281-1292.
3. I. Krasikov, How many numbers satisfy the  3x + 1  conjecture?, Internat.  J. Math. Math.
Sei. 12(1989), 791-796.
4. J. C. Lagarias, The 3x+\  problem and its generalizations, Amer. Math. Monthly 92(1985),
3-21.
5. J. W. Sander, On the (3N + \)-conjecture,A  cta Arith. 55 (1990), 241-248.
6. G. Wirsching, An improved estimate concerning  3N + 1 predecessor sets, Acta Arith. 63
(1993), 205-210.
| AT&T Bell  Laboratories,         | Murray  Hill,           | New Jersey  07974 |
| -------------------------------- | ----------------------- | ----------------- |
| E-mail address, D. Applegate:    | davidcOreseaxch.att.com |                   |
| E-mail address, J. C. Lagarias:  | jclC5research.att.com   |                   |