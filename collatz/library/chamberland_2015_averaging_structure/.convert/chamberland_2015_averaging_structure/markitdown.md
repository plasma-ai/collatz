| Averaging |     | Structure  |                            | in          | the | 3x+1       | Problem |     |
| --------- | --- | ---------- | -------------------------- | ----------- | --- | ---------- | ------- | --- |
|           |     |            | Marc                       | Chamberland |     |            |         |     |
|           |     | Department | of                         | Mathematics | and | Statistics |         |     |
|           |     | Grinnell   | College,                   | Grinnell,   | IA, | 50112,     | U.S.A.  |     |
|           |     | E-mail:    | chamberl@math.grinnell.edu |             |     |            |         |     |
1 Introduction
|          |         |          |          |        |          |       | :Z+ →Z+ |            |
| -------- | ------- | -------- | -------- | ------ | -------- | ----- | ------- | ---------- |
| The 3x+1 | problem | concerns | iterates | of the | function | T     |         | defined as |
|          |         |          |          | n/2,   | n        | even, |         |            |
T(n)=
|     |     |     |    | (3n+1)/2, | n   | odd. |     |     |
| --- | --- | --- | --- | --------- | --- | ---- | --- | --- |
|     |     |     |    |           |     | Z+   |     |     |
The (still) open conjecture is that for each n ∈ there exists a k such that
T(k)(n)=1, that is, the kth iterate of n equals one. Despite its simplicity, this
beguiling problem has withstood many challenges, including over 300 related
papers which have barely made a dent into a resolution. A comprehensive
| resource | [7] contains | articles,       | surveys, | and         | an annotated |     | bibliography. |                  |
| -------- | ------------ | --------------- | -------- | ----------- | ------------ | --- | ------------- | ---------------- |
| One      | of the       | main challenges |          | of the 3x+1 | problem      |     | is the        | apparent lack of |
structure of the iterates. While the process is deterministic, broad mixing pat-
terns are witnessed experimentally, which agree with stochastic models for this
problem; see Kontorovich and Lagarias[5]. Lagarias [7, p.21] noted that the
pseudorandomness of the 3x+1 problem make it extremely resistant to analy-
sis. Moreover, he states: “If one could rigorously show a sufficient amount of
mixing is guaranteed to occur, in a controlled number of iterations in terms
of the input size n, then one could settle part of the 3x+1 conjecture, namely
prove the non-existence of divergent trajectories. Here we have the fundamen-
tal difficulty of proving in effect that the iterations actually do have an explicit
pseudo-randomproperty.”Theaveragingpropertiesreportedinthispaperoffer
| evidence | towards | this goal. |     |     |     |     |     |     |
| -------- | ------- | ---------- | --- | --- | --- | --- | --- | --- |
1

Anintriguingapproachtothe3x+1problemstartedbyBergandMeinardus[1,
| 2] uses generating | functions |     |     |     |     |     |     |     |
| ------------------ | --------- | --- | --- | --- | --- | --- | --- | --- |
∞
|     |     |     | f (x)= | T(n)(k)xk. |     |     |     |     |
| --- | --- | --- | ------ | ---------- | --- | --- | --- | --- |
n
kX=1
Theydevelopaformulawhichconnectsf n tof n+1 (whichwegeneralizeinThe-
orem 3.2) and a statement concerning a functional equation which is equivalent
to the 3x+1 problem. If the 3x+1 map behaves as expected, then the two se-
quences{f (x)}and{f (x)}shouldeachconvergeincoefficientspace. The
|     | 2n  | 2n+1 |     |     |     |     |     |     |
| --- | --- | ---- | --- | --- | --- | --- | --- | --- |
pseudorandomness of this process suggests that the functions f or averages
n
over its coefficients can offer insightful structure. However, the erratic behav-
ior of the orbits of T means the tail of the generating functions is difficult to
analyze.
| This | paper finds | new properties |     | of these generating |     | functions | (Section | 2)  |
| ---- | ----------- | -------------- | --- | ------------------- | --- | --------- | -------- | --- |
which leads to new averaging structure concerning the function T (Sections 3
| and 4). | We work with | a broader | class | of functions | T q,r  | defined as |     |     |
| ------- | ------------ | --------- | ----- | ------------ | ------ | ---------- | --- | --- |
|         |              |           |       | n/2,         | n even |            |     |     |
T q,r (n)=

|         |               |              |     | (qn+r)/2, | n odd          |           |     |     |
| ------- | ------------- | ------------ | --- | --------- | -------------- | --------- | --- | --- |
| where q | and r are odd | numbers,and |     | we study  | the generating | functions |     |     |
∞
|     |     | f   | (x)=  | T(n)(k)xk. |     |     |     |     |
| --- | --- | --- | ----- | ---------- | --- | --- | --- | --- |
|     |     |     | n,q,r | q,r        |     |     |     |     |
kX=1
| Usually | the values | of q | and r | will be generic, | so  | unless special | values | are |
| ------- | ---------- | ---- | ----- | ---------------- | --- | -------------- | ------ | --- |
called for, the subscripts will be omitted so that the long calculations will be
less dense.
| 2 The | Generating |     | Functions |     |     |     |     |     |
| ----- | ---------- | --- | --------- | --- | --- | --- | --- | --- |
Before building and examining the generating functions, a general property of
T will be developed. This requires the auxiliary function O(n)(k) defined as
q,r
{k,T(1)(k),T(2)(k),...,T(n−1)(k)}.
| the number | of odd | terms in | the | set |     |     |     | The |
| ---------- | ------ | -------- | --- | --- | --- | --- | --- | --- |
|            |        |          |     | q,r | q,r | q,r |     |     |
first result generalizes a well-known fact for the 3x+1 case; see Terras[8] or
Lagarias[6].
2

| Theorem |     | 2.1 For | fixed odd | (q,r) | and for | all n,k,j | ≥0 there | holds |     |
| ------- | --- | ------- | --------- | ----- | ------- | --------- | -------- | ----- | --- |
(n )(j)k+T(n)(j).
|     |     |     | T(n)(2nk+j)=qO |     | q   | ,r  |     |     |     |
| --- | --- | --- | -------------- | --- | --- | --- | --- | --- | --- |
|     |     |     | q,r            |     |     |     | q,r |     |     |
Proof: The proof follows by induction on n. The n = 0 case is trivial since
| each | side equals | k+j. | Using | the | inductive | hypothesis, | one sees | that |     |
| ---- | ----------- | ---- | ----- | --- | --------- | ----------- | -------- | ---- | --- |
qT(n)(2n+1k+j)+r,
|                 |     |     |     |     |     |     | , T(n)(2n+1k+j) | odd, |     |
| --------------- | --- | --- | --- | --- | --- | --- | --------------- | ---- | --- |
| T(n+1)(2n+1k+j) |     |     | =   |     | 2   |     |                 |      |     |

|     |     |     |     |    | T(n)(2n+1k+j), |     | , T(n)(2n+1k+j) | even |     |
| --- | --- | --- | --- | --- | -------------- | --- | --------------- | ---- | --- |
2
 q(qO(n)(j)2k+T(n)(j))+r,
|     |     |     |     |     |     |     | T(n)(j) | odd |     |
| --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- |
2
= 
qO(n)(j)2k+T(n)(j),
|     |     |     |     |    |     |     | T(n)(j) | even |     |
| --- | --- | --- | --- | --- | --- | --- | ------- | ---- | --- |
2
|     |     |     |     |             |     | qT(n)(j)+r, |         |     |     |
| --- | --- | --- | --- | ------------ | --- | ----------- | ------- | --- | --- |
|     |     |     |     | qO(n)(j)+1k+ |     |             | T(n)(j) | odd |     |
2
= 
|     |     |     |     |     | qO(n)(j)k+ | T(n)(j), |         |      |     |
| --- | --- | --- | --- | --- | ---------- | -------- | ------- | ---- | --- |
|     |     |     |     |    |            |          | T(n)(j) | even |     |
2
qO(n+1)(j)k+T(n+1)(j).
=
✷
| Theorem |     | 2.1 yields | a straightforward |     | observation. |     |     |     |     |
| ------- | --- | ---------- | ----------------- | --- | ------------ | --- | --- | --- | --- |
Theorem 2.2 The functions f (x) are rational functions which converge on
n,q,r
| the disc |     | 1. They | take | the form |         | (x)/(1−x2n | )2 in | which   | is a |
| -------- | --- | ------- | ---- | -------- | ------- | ---------- | ----- | ------- | ---- |
|          | |x| | <       |      |          | P n,q,r |            |       | P n,q,r |      |
polynomial of degree 2n+1−1 and x divides P (x). This polynomial satisfies
n,q,r
|         |      |          | 2n   |              |       |      | 2n          |         |     |
| ------- | ---- | -------- | ---- | ------------ | ----- | ---- | ----------- | ------- | --- |
|         |      | 1        |      |              |       | 1    |             |         |     |
|         |      |          |      | qO (n )(j)xj |       |      | ( n )(j)−qO | (n )(j) | xj. |
| f n,q,r | (x)= |          |      | q ,r         | +     |      | T q , r     | q ,r    | (1) |
|         |      | (1−x2n)2 |      |              | 1−x2n |      |             |         |     |
|         |      |          | Xj=1 |              |       | Xj=1 | h           | i       |     |
Proof:
We have
∞
T(n)(k)xk
| f   | (x) | =   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
n,q,r
kX=1
|     |     | ∞   | 2n  |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
T(n)(2nm+j)x2nm+j
=
mX=0Xj=1
|     |     | ∞   | 2n                |     |     |          |     |     |     |
| --- | --- | --- | ----------------- | --- | --- | -------- | --- | --- | --- |
|     |     | =   | qO(n)(j)m+T(n)(j) |     |     | x2nm+j   |     |     |     |
|     |     |     | (cid:16)          |     |     | (cid:17) |     |     |     |
mX=0Xj=1
3

|     |     |     | x2n      | 2n   |            |     |       | 2n               |     |     |     |
| --- | --- | --- | -------- | ---- | ---------- | --- | ----- | ---------------- | --- | --- | --- |
|     |     |     |          |      | qO(n)(j)xj |     | 1     |                  |     |     |     |
|     |     | =   |          |      |            | +   |       | T(n)(j)xj        |     |     |     |
|     |     |     | (1−x2n)2 |      |            |     | 1−x2n |                  |     |     |     |
|     |     |     |          | Xj=1 |            |     |       | Xj=1             |     |     |     |
|     |     |     |          | 2n   |            |     |       | 2n               |     |     |     |
|     |     |     | 1        |      |            |     | 1     |                  |     |     |     |
|     |     |     |          |      | qO(n)(j)xj |     |       | T(n)(j)−qO(n)(j) |     | xj. |     |
|     |     | =   |          |      |            | +   |       |                  |     |     |     |
|     |     |     | (1−x2n)2 |      |            |     | 1−x2n |                  |     |     |     |
|     |     |     |          | Xj=1 |            |     |       | Xj=1 h           |     | i   |     |
✷
|     | The | first four | functions | for | 3x+1 | case are |     |     |     |     |     |
| --- | --- | ---------- | --------- | --- | ---- | -------- | --- | --- | --- | --- | --- |
x
| f   | (x) | =   |     | ,   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
0,3,1
(1−x)2
|         |     |     | x x2+x+2                                                   |         |         |     |     |         |     |     |         |
| ------- | --- | --- | ---------------------------------------------------------- | ------- | ------- | --- | --- | ------- | --- | --- | ------- |
| f 1,3,1 | (x) | =   |                                                            |         | ,       |     |     |         |     |     |         |
|         |     |     | (cid:0)(1−x2)2                                             | (cid:1) |         |     |     |         |     |     |         |
|         |     |     | x x6+x5+2x4+x3+8x2+2x+1                                    |         |         |     |     |         |     |     |         |
| f       | (x) | =   |                                                            |         |         |     |     | ,       |     |     |         |
| 2,3,1   |     |     | (cid:0)                                                    |         | (1−x4)2 |     |     | (cid:1) |     |     |         |
|         |     |     | x x14+x13+x12+x11+5x10+2x9+7x8+x7+26x6+8x5+2x4+2x3+4x2+x+2 |         |         |     |     |         |     |     |         |
| f       | (x) | =   |                                                            |         |         |     |     |         |     |     | .       |
| 3,3,1   |     |     | (cid:0)                                                    |         |         |     |     | (1−x8)2 |     |     | (cid:1) |
s2n
Theorem 2.2 implies that the poles of f n,q,r are exactly the roots s of = 1.
In an attempt to find structure in f , a contour integral of f around the
|     |     |     |     |     | n,q,r |     |     |     | n,q,r |     |     |
| --- | --- | --- | --- | --- | ----- | --- | --- | --- | ----- | --- | --- |
curve |x|=2 (which contains all the poles) was performed. Amazingly, for the
| 3x+1 | problem, |     | numerical | integration |         | suggested |     |     |     |     |     |
| ---- | -------- | --- | --------- | ----------- | ------- | --------- | --- | --- | --- | --- | --- |
|      |          |     |           |             | f n,3,1 | (x)dx=2πi |     |     |     | (2) |     |
I
|x|=2
for all n. To generalize and prove this observation, it is easier to work in
the exterior of the contour. To this end, we establish a result which connects
two different generating functions on two different domains. This paper will
usually only consider the function T (x), but an extra wrinkle will be helpful.
q,r
| Let | T     | (x) | = T (x), | while | T     | (x) | = T    | . Studying | T     | on the |     |
| --- | ----- | --- | -------- | ----- | ----- | --- | ------ | ---------- | ----- | ------ | --- |
|     | +,q,r |     | q,r      |       | −,q,r |     | +,q,−r |            | +,q,r |        |     |
negative integers is equivalent to studying T −,q,r on the positive integers since
T(n) (−j)=−T(n) (j). ArelatedobservationisO(n) (−j)=O(n) (j). Both
|     | +,q,r |       | −,q,r |             |     |         |             | +,q,r | −,q,r |     |     |
| --- | ----- | ----- | ----- | ----------- | --- | ------- | ----------- | ----- | ----- | --- | --- |
| T   | and   | T     | can   | be combined | in  | another | interesting | way.  |       |     |     |
|     | +,q,r | −,q,r |       |             |     |         |             |       |       |     |     |
n∈Z+
| Theorem |     | 2.3 | For each |     | there | holds | the | equality of rational | functions |     |     |
| ------- | --- | --- | -------- | --- | ----- | ----- | --- | -------------------- | --------- | --- | --- |
1
|     |     |     |     | f     | (x)=f |        |     | .   |     |     |     |
| --- | --- | --- | --- | ----- | ----- | ------ | --- | --- | --- | --- | --- |
|     |     |     |     | n,q,r |       | n,q,−r |     |     |     |     |     |
(cid:18)x(cid:19)
4

Proof:
∞
f (x) = T(n)(k)xk
n +
kX=1
= (1− x2 x n 2n)2 2n qO + (n)(j)xj + 1− 1 x2n 2n T + (n)(j)xj
Xj=1 Xj=1
2n 2n
= 1− 1 x2 1 n 2 Xj=1 qO + (n)(j)xj−2n − 1− 1 x2 1 n Xj=1 T + (n)(j)xj−2n
(cid:0) (cid:1) 2n−1 2n−1
= 1− 1 x2 1 n 2 Xj=0 qO + (n)(2n−j)x−j − 1− 1 x2 1 n Xj=0 T + (n)(2n−j)x−j
(cid:0) (cid:1) 2n−1 2n−1
= 1− 1 x2 1 n 2 Xj=0 qO + (n)(−j)x−j − 1− 1 x2 1 n Xj=0 (cid:16) qO + (n)(−j)+T + (n)(−j) (cid:17) x−j
(cid:0) (cid:1) 2n−1 2n−1
= x2n 1− 1 x2 1 n 2 Xj=0 qO + (n)(−j)x−j − 1− 1 x2 1 n Xj=0 T + (n)(−j)x−j
(cid:0) (cid:1) 2n 2n
= x2n 1− 1 x2 1 n 2 Xj=1 qO + (n)(−j)x−j − 1− 1 x2 1 n Xj=1 T + (n)(−j)x−j
(cid:0) (cid:1) 2n 2n
= 1 qO− (n)(j)x−j + 1 T(n)(j)x−j
x2n 1− x2 1 n 2 Xj=1 1− x2 1 n Xj=1 −
∞ (cid:0) (cid:1)
1
= T(n)(k) .
− xk
kX=1
✷
BergandMeinardus[1]claimthatthisresult(inthe3x+1case)followsfrom
a general theorem; see [4, p.205]. Theorem 2.3 shows that only one generating
function is needed to represent both the qx+r and the qx-r problems. However,
asn→∞,thesetofpolesoff (x)becomesdenseontheunitcircle,ineffect
n,q,r
separating the function’s domain into two components.
We now can prove a generalization of the contour result conjectured earlier.
Theorem 2.4 For fixed odd (q,r) and each m,n≥1 we have
f (x)xm−1dx=2πiT(n) (m). (3)
I n,q,r −,q,r
|x|=2
5

Proof:
We simply use Theorem 2.3:
1 −1
f (x)xm−1dx = − f y1−m dy
I n I n (cid:18)y(cid:19) (cid:18)y2 (cid:19)
|x|=2 |y|=1/2
∞
= T(n)(k)yky−1−mdy
I −
|y|=1/2kX=1
= 2πiT(n)(m).
−
✷
Equation (2) follows as a special case of Equation (3) with m = 1 since
T(n) (1)=1 for all n.
−,3,1
3 Interpolating Polynomials A ( s ) and B ( s )
n,q,r n,q,r
Inthissectionwederiveanewformulafortherationalfunctionsf (x)which
n,q,r
displays more of their properties as rational functions of x.
Thisformulaisbasedonexplicitlycalculatingthepolarsingularitiesoff
n,q,r
which are at most double poles at the 2n-roots of unity. One can use it to give
another derivation of Equation (3) without using Theorem 2.3. This approach
requires more work but reveals another representation for f . The follow-
n,q,r
ing theorem gives a partial fractions decomposition of the rational functional
f (x).
n,q,r
Theorem 3.1 For fixed odd (q,r) we have for each n≥1
s2 s
f (x)= B (s)+ (A (s)+B (s)) (4)
n,q,r (cid:20)(x−s)2 n,q,r x−s n,q,r n,q,r (cid:21)
s2Xn=1
in which for a 2n-th root of unity s we have the constants
2n 2n
1 1
A n,q,r (s)=− 2n T q ( , n r )(j)sj + 4n qO q (n ,r )(j)jsj
Xj=1 Xj=1
6

and
2n
1
B n,q,r (s)= 4n qO q (n ,r )(j)sj.
Xj=1
The expression A (s) is the residue term while B is the double pole
n,q,r n,q,r
contribution at the 2n-th root of unity s.
Proof:
Suppose
s2n
=1. An asymptotic expansion around x=s produces
x−s s 1 1
=− + 1− (x−s)+O (x−s)2 .
1−x2n 2n 2(cid:18) 2n(cid:19)
(cid:0) (cid:1)
Expanding near the singularity x=s generates
x2n 2n
1
2n
f (x) = qO(n)(j)xj + T(n)(j)xj
n (1−x2n)2 1−x2n
Xj=1 Xj=1
s 1 1 1 2 2n 2n x−s 2n
= − + 1− · 1+ (x−s) ·
qO(n)(j)sj
+
qO(n)(j)jsj
(cid:20) 2nx−s 2(cid:18) 2n(cid:19)(cid:21) (cid:20) s (cid:21) s
Xj=1 Xj=1
 
2n
s 1 1 1
+ − + 1− · T(n)(j)sj+O(1)
(cid:20) 2nx−s 2(cid:18) 2n(cid:19)(cid:21)
Xj=1
 
1 s2
2n
1 s 1
2n
=
qO(n)(j)sj
+ − 1−
qO(n)(j)sj
(x−s)24n
Xj=1
x−s 2n (cid:18) 2n(cid:19)
Xj=1
s2 2n
2n
s2 1
2n 
s
2n
+ qO(n)(j)sj + qO(n)(j)jsj − T(n)(j)sj+O(1)
4n s Xj=1 4n s Xj=1 2n Xj=1 
1 s2
2n
1 s
2n 
s
2n
= qO(n)(j)sj +  qO(n)(j)(j+1)sj − T(n)(j)sj
(x−s)24n
Xj=1
x−s4n
Xj=1
2n
Xj=1 
+O(1)  
s2 s
= B (s)+ (A (s)+B (s))+O(1).
(x−s)2 n x−s n n
This implies that f (x) takes the form
n
s2 s
B (s)+ (A (s)+B (s)) +p (x)
(cid:20)(x−s)2 n x−s n n (cid:21) n
s2Xn=1
where p (x) is a polynomial for each n. But since f (0) = 0 and Equation (1)
n n
implies
lim f
(x)=T(n)(2n)−qO(n)(2n)
=1−1=0,
n
|x|→∞
7

| this forces | p (x) | to be | identically | zero | and we | have | the desired | result. |     |
| ----------- | ----- | ----- | ----------- | ---- | ------ | ---- | ----------- | ------- | --- |
n
✷
| In the | hope            | of eventually |      | gaining   | more understanding |                | about | the functions |     |
| ------ | --------------- | ------------- | ---- | --------- | ------------------ | -------------- | ----- | ------------- | --- |
| f , we | also generalize | a             | main | result of | Berg               | and Meinardus. |       |               |     |
n
| Theorem | 3.2 | Suppose |      | are    | both odd. | Letting    | µ=e2πi/q, | we have |     |
| ------- | --- | ------- | ---- | ------ | --------- | ---------- | --------- | ------- | --- |
|         |     |         | q >r | >0     |           |            |           |         |     |
|         |     |         |      |        | 1 q−1     |            |           |         |     |
|         |     | (xq)=f  |      | (x2q)+ |           | µ(q−r)k/2f |           | (µkx2)  |     |
f
|     | n+1,q,r |     | n,q,r |     | qxr |     | n,q,r |     |     |
| --- | ------- | --- | ----- | --- | --- | --- | ----- | --- | --- |
kX=0
Proof:
Bysplittingthegeneratingfunctionintoevenandoddcomponents,wehave
∞
| f (xq) | =   | T(n+1)(k)xqk |     |     |     |     |     |     |     |
| ------ | --- | ------------ | --- | --- | --- | --- | --- | --- | --- |
n+1
kX=1
|     |     | ∞               |     |      | ∞                    |     |          |     |     |
| --- | --- | --------------- | --- | ---- | -------------------- | --- | -------- | --- | --- |
|     | =   | T(n+1)(2k)x2qk+ |     |      | T(n+1)(2k−1)x(2k−1)q |     |          |     |     |
|     |     | kX=1            |     | kX=1 |                      |     |          |     |     |
|     |     | ∞               |     | ∞    |                      | r−q |          |     |     |
|     |     | T(n)(k)x2qk+    |     |      | T(n)                 |     | x(2k−1)q |     |     |
|     | =   |                 |     |      | qk+                  |     |          |     |     |
|     |     |                 |     |      | (cid:18)             | 2   | (cid:19) |     |     |
|     |     | kX=1            |     | kX=1 |                      |     |          |     |     |
∞
|     |     |          | 1   |      |     | r−q            |     |     |     |
| --- | --- | -------- | --- | ---- | --- | -------------- | --- | --- | --- |
|     | =   | f (x2q)+ |     | T(n) | qk+ | x2(qk+(r−q)/2) |     |     |     |
n
|     |     |     | xr  |     | (cid:18) | 2 (cid:19) |     |     |     |
| --- | --- | --- | --- | --- | -------- | ---------- | --- | --- | --- |
kX=1
∞
1
= f (x2q)+ T(n)(j)x2j 1+µ(q−r)/2+j +µ2((q−r)/2+j)+···+µ(q−1)((q−r)/2+j)
|     |     | n   | qxr |      |     |     |     |     |     |
| --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- |
|     |     |     |     | Xj=1 |     | h   |     |     | i   |
q−1
1
|     | =   | f (x2q)+ |     | µ(q−r)k/2f |     | (µkx2). |     |     |     |
| --- | --- | -------- | --- | ---------- | --- | ------- | --- | --- | --- |
|     |     | n        |     |            | n   |         |     |     |     |
qxr
kX=0
✷
| 4 Averaging |     |     | Properties |     | of  | T   |     |     |     |
| ----------- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- |
Wenowstudythestructureofthepolarpartsofthedoublepolesoff n,q,r which
| aregivenbytheresiduetermA |     |     |     | (s)andthedoublepolepartB |     |     |     | (s),where |     |
| ------------------------- | --- | --- | --- | ------------------------ | --- | --- | --- | --------- | --- |
|                           |     |     |     | n,q,r                    |     |     |     | n,q,r     |     |
s is the 2n-th root of unity. We treat s as a fixed 2N-th root of unity and study
| how these | polar | parts | change | for n≥N. |     |     |     |     |     |
| --------- | ----- | ----- | ------ | -------- | --- | --- | --- | --- | --- |
8

WesawthatTheorem2.4wasinspiredbynumericalevidencepointingtoan
invariance in a contour integral. Equation (4) gives a new representation of the
generating functions by calculating the residues at each of the poles. These two
theorems hint that there may be some invariance of the residues themselves.
That is the finding of the next theorem which gives some senseof the averaging
which takes place among the iterates. Note the difference when q = 3 versus
q ≥5.
| Theorem | 4.1 Suppose | s2N =1. Then |     |     |     |     |
| ------- | ----------- | ------------ | --- | --- | --- | --- |
q+1
|     |     | B (s)=  | B (s) |     |     |     |
| --- | --- | ------- | ----- | --- | --- | --- |
|     |     | n+1,q,r | n,q,r |     |     |     |
4
| for all n≥N. | If s6=1, | then |     |     |     |     |
| ------------ | -------- | ---- | --- | --- | --- | --- |
q+1
|     |     | A (s)=  | A (s) |     |     |     |
| --- | --- | ------- | ----- | --- | --- | --- |
|     |     | n+1,q,r | n,q,r |     |     |     |
4
| for all n≥N, | and |     |     |     |     |     |
| ------------ | --- | --- | --- | --- | --- | --- |
n
|     |     | r   | q+1 − r , q 6=3 |     |     |     |
| --- | --- | --- | --------------- | --- | --- | --- |
|     |     | 3−q | 4 3−q           |     |     |     |
A n,q,r (1)=
|     |     |  (cid:0) | (cid:1) −rn, |     |     |     |
| --- | --- | --------- | ------------ | --- | --- | --- |
q =3
4

for all n.
Proof:
| We start | with the claim | for B (s). | We have |     |     |     |
| -------- | -------------- | ---------- | ------- | --- | --- | --- |
n,q,r
2n+1
qO(n+1)(j)sj
| 4n+1B (s) | =   |     |     |     |     |     |
| --------- | --- | --- | --- | --- | --- | --- |
n+1
Xj=1
2n
= sjqO(n+1)(j)+s2n+jqO(n+1)(2n+j)
h i
Xj=1
2n
sjqO(n+1)(j)+s1−jqO(n+1)(2n+1+1−j)
=
Xj=1 h i
|     | 2n  | qO(n)(j), |              | qO(n)(2n+1+1−j), |                |      |
| --- | --- | --------- | ------------ | ---------------- | -------------- | ---- |
|     |     |           | T(n)(j) even |                  | T(n)(2n+1+1−j) | even |
= sj +s1−j

 qO(n)(j)+1, T(n)(j) odd  qO(n)(2n+1+1−j)+1, T(n)(2n+1+1−j) odd
Xj=1
|     |    |     |     |     |     |    |
| --- | --- | --- | --- | --- | --- | --- |
|     |     |    |    |     |     |     |
9

We then have
|       |     |     | 2n     |             | qO(n)(j), | T(n)(j) |     | even   | qO(n)(1−j),    |         | T(n)(1−j)  |      | even |
| ----- | --- | --- | ------ | ----------- | --------- | ------- | --- | ------ | -------------- | ------- | ---------- | ---- | ---- |
| 4n+1B |     | (s) | = sj |             |           |         |     | +s1−j |                |         |            |      |     |
|       | n+1 |     |        | qO(n)(j)+1, |           |         |     |        | qO(n)(1−j)+1,  |         |            |      |      |
|       |     |     | Xj=1   |            |           | T(n)(j) |     | odd    |               |         | T(n)(1−j)  |      | odd  |
|       |     |     |       |             |           |         |     |        |                |         |            |      |     |
|       |     |     |        |            |           |         |     |        |               |         |            |      |      |
|       |     |     | 2n     |             | qO(n)(j), | T(n)(j) |     | even   | qO(n)(j−2n),   |         | T(n)(j−2n) | even |      |
|       |     |     | = sj |             |           |         |     | +     |                |         |            |      |     |
|       |     |     |        | qO(n)(j)+1, |           |         |     |        | qO(n)(j−2n)+1, |         |            |      |      |
|       |     |     | Xj=1   |            |           | T(n)(j) |     | odd   |                |         | T(n)(j−2n) | odd  |      |
|       |     |     |        |            |           |         |     |        |                |         |            |      |     |
|       |     |     | 2n     |            |           |         |     |       |                |         |            |      |      |
|       |     |     |        |             | qO(n)(j), | T(n)(j) |     | even   | qO(n)(j),      | T(n)(j) | odd        |      |      |
sj
|     |     |     | =       |             |     |         |     | +    |             |         |      |    |     |
| --- | --- | --- | ------- | ----------- | --- | ------- | --- | ----- | ----------- | ------- | ---- | --- | --- |
|     |     |     |         | qO(n)(j)+1, |     |         |     |       | qO(n)(j)+1, |         |      |     |     |
|     |     |     | Xj=1    |            |     | T(n)(j) |     | odd  |             | T(n)(j) | even |     |     |
|     |     |     |         |            |     |         |     |       |             |         |      |    |     |
|     |     |     |         | 2n         |     |         |     |      |             |         |      |     |     |
|     |     |     | = (q+1) | qO(n)(j)sj  |     |         |     |       |             |         |      |     |     |
Xj=1
(q+1)4nB
|     |     |     | =   | n   | (s). |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
This yields
q+1
|     |              |     |                  | B   | (s)=  |             | B (s). |     |     |     |     |     |     |
| --- | ------------ | --- | ---------------- | --- | ----- | ----------- | ------ | --- | --- | --- | --- | --- | --- |
|     |              |     |                  | n+1 |       | 4           | n      |     |     |     |     |     |     |
|     | In a similar |     | way, an identity |     | for A | is derived: |        |     |     |     |     |     |     |
n
|     |     |     | 2n+1 |     |     | 2n+1 |     |     |     |     |     |     |     |
| --- | --- | --- | ---- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- |
qO(n+1)(j)jsj
| 4n+1A | (s) | =   |     |     | −2n+1 |     | T(n+1)(j)sj |     |     |     |     |     |     |
| ----- | --- | --- | --- | --- | ----- | --- | ----------- | --- | --- | --- | --- | --- | --- |
n
|     |     |     | Xj=1          |             |      | Xj=1                            |      |                      |     |     |     |     |     |
| --- | --- | --- | ------------- | ----------- | ---- | ------------------------------- | ---- | -------------------- | --- | --- | --- | --- | --- |
|     |     |     | 2n            |             | 2n   |                                 |      |                      |     |     |     |     |     |
|     |     | =   | qO(n+1)(j)jsj |             | +    | qO(n+1)(2n+j)(2n+j)sj           |      |                      |     |     |     |     |     |
|     |     |     | Xj=1          |             | Xj=1 |                                 |      |                      |     |     |     |     |     |
|     |     |     | 2n            |             |      |                                 | 2n   |                      |     |     |     |     |     |
|     |     |     | −2n+1         | T(n+1)(j)sj |      | −2n+1                           |      | T(n+1)(2n+j)sj       |     |     |     |     |     |
|     |     |     | Xj=1          |             |      |                                 | Xj=1 |                      |     |     |     |     |     |
|     |     |     | 2n            |             | 2n   |                                 |      |                      |     |     |     |     |     |
|     |     |     | qO(n+1)(j)jsj |             |      | qO(n+1)(2n+1+1−j)(2n+1+1−j)s1−j |      |                      |     |     |     |     |     |
|     |     | =   |               |             | +    |                                 |      |                      |     |     |     |     |     |
|     |     |     | Xj=1          |             | Xj=1 |                                 |      |                      |     |     |     |     |     |
|     |     |     | 2n            |             |      |                                 | 2n   |                      |     |     |     |     |     |
|     |     |     | −2n+1         | T(n+1)(j)sj |      | −2n+1                           |      | T(n+1)(2n+1+1−j)s1−j |     |     |     |     |     |
|     |     |     | Xj=1          |             |      |                                 | Xj=1 |                      |     |     |     |     |     |
|     |     |     | 2n            | qO(n)(j),   |      | T(n)(j)                         | even |                      |     |     |     |     |     |
|     |     | =   | jsj          |             |      |                                 |      |                      |     |     |     |     |     |
qO(n)(j)+1,
|     |     |     | Xj=1             |     |     | T(n)(j) | odd              |     |           |      |     |     |     |
| --- | --- | --- | ----------------- | --- | --- | ------- | ---------------- | --- | --------- | ---- | --- | --- | --- |
|     |     |     | 2n               |     |     |         | qO(n)(2n+1+1−j), |     | T(n)(1−j) | even |     |     |     |
|     |     |     | + (2n+1+1−j)s1−j |     |     |         |                  |     |           |      |     |     |     |
qO(n)(2n+1+1−j)+1,
|     |     |     | Xj=1 |     |     |    |     |     | T(n)(1−j) | odd |     |     |     |
| --- | --- | --- | ---- | --- | --- | --- | --- | --- | --------- | --- | --- | --- | --- |

|     |     |     | 2n   |               | T(n)(j | ),  | T(n)(j) | even |     |     |     |     |     |
| --- | --- | --- | ---- | ------------- | ------ | --- | ------- | ---- | --- | --- | --- | --- | --- |
|     |     |     | −2n  | sj           |        |     |         |      |     |     |     |     |     |
|     |     |     | Xj=1 |  qT(n)(j)+r, |        |     | T(n)(j) | odd  |     |     |     |     |     |

10

2n
−2n+1 s1−j qO(n+1)(1−j)+T(n+1)(1−j)
Xj=1 h i
2n qO(n)(j), T(n)(j) even 2n qO(n)(1−j), T(n)(1−j) even
= jsj + (2n+1+1−j)s1−j
Xj=1  qO(n)(j)+1, T(n)(j) odd Xj=1  qO(n)(1−j)+1, T(n)(1−j) odd
2n T(n)(j), T(n)(j) even 2n  qO(n)(1−j), T(n)(1−j) even
−2n sj −2n+1 s1−j
Xj=1  qT(n)(j)+r, T(n)(j) even Xj=1  qO(n)(1−j)+1, T(n)(1−j) odd
2n  T(n)(j), T(n)(j) even 
−2n s1−j
Xj=1  qT(n)(j)+r, T(n)(j) even
2n q  O(n)(j), T(n)(j) even 2n qO(n)(j−2n), T(n)(j−2n) even
= jsj + (j−2n)sj
Xj=1  qO(n)(j)+1, T(n)(j) odd Xj=1  qO(n)(j−2n)+1, T(n)(j−2n) odd
2n
T(n)(j), T(n)(j) even

−2n sj
Xj=1  qT(n)(j)+r, T(n)(j) even
2n  T(n)(j−2n), T(n)(j−2n) even
−2n sj
Xj=1  qT(n)(j−2n)+r, T(n)(j−2n) even
2n  qO(n)(j), T(n)(j) even qO(n)(j), T(n)(j) odd
= jsj + 
Xj=1  qO(n)(j)+1, T(n)(j) odd  qO(n)(j)+1, T(n)(j) even
 
2n  qO(n)(j), T(n)(j) odd 
−2n jsj
Xj=1  qO(n)(j)+1, T(n)(j) even
2n  T(n)(j), T(n)(j) even T(n)(j), T(n)(j) odd
−2n sj + 
Xj=1  qT(n)(j)+r, T(n)(j) odd  qT(n)(j)+r, T(n)(j) even
 
2n  qO(n)(j), T(n)(j) odd 
+2n jsj
Xj=1  qO(n)(j)+1, T(n)(j) even
2n  2n
= qO(n)(j)jsj(q+1)−2n (q+1)T(n)(j)+r sj
Xj=1 Xj=1 h i
2n
= (q+1)4nA (s)−2nr sj.
n
Xj=1
If s6=1, then the last sum equals zero and
q+1
A (s)= A (s).
n+1 n
4
11

If s=1, we have
q+1 r
A (1)= A (1)− .
n+1 n
4 4
Solving this linear difference equation, coupled with A (1)=0 produces
0
r q+1 n − r , q 6=3,
A (1)= 3−q 4 3−q
n (cid:0) (cid:1)
 −rn, q =3.
4
 ✷
We can use Theorem 4.1 to express the iterates of T in terms of A (s)
n,q,r
and B (s) directly.
n,q,r
Theorem 4.2 For fixed (q,r) the nth iterate of T (·) at m≥1 is given by
q,r
1
T(n)(m)= [mB (s)−A (s)].
q,r sm n,q,r n,q,r
s2Xn=1
Proof: For fixed m≥1, we have
2n
1 1 m 1 1
[mB (s)−A (s)] = qO(n)(k)sk+ T(n)(k)sk− qO(n)(k)ksk
sm n,q,r n,q,r sm (cid:20)4n 2n 4n (cid:21)
s2Xn=1 s2Xn=1 kX=1
2n
m 1 k
= qO(n)(k)+ T(n)(k)− qO(n)(k) sk−m
(cid:20)4n 2n 4n (cid:21)
kX=1s2Xn=1
m 1 m
= qO(n)(m)+ T(n)(m)− qO(n)(m)
(cid:20)4n 2n 4n (cid:21)
s2Xn=1
= T(n)(m)
✷
In the q = 3 case, these theorems can be used to heuristically argue that
any orbit is bounded. Theorem 4.1 asserts that if s is a 2n-th root of unity,
then the functions A (s) and B (s) remain fixed for all higher values of
n,3,r n,3,r
n. Equation (4) then suggests that the family of functions {f (x), n ≥ 1}
n,3,r
are uniformly bounded on any compact set in the open unit disk. Montel’s
Theorem[3]thenimpliesthatthissequenceoffunctionsisnormal,thatis,there
is a subsequence which converges uniformly. This would imply that the coef-
ficients in the generating functions each enter a cycle, and so the T-orbit of
12

every positive integer eventually enters a cycle. This same observation about
the functions A (s) and B (s), coupled with Theorem 4.2, also suggests
n,3,r n,3,r
that the T-orbits of every positive integer are bounded.
If q ≥ 5, Theorem 4.1 asserts that both A (s) and B (s) diverge as
n,3,r n,3,r
n → ∞ if they take non-zero values for some choice of n. Equation (4) or
Theorem 4.2 suggest that the T-orbits of positive integers diverge. Care must
be taken here, however, since some orbits may converge. For example, when
q =5 and r =1, there is the cycle {1,3,8,4,2}. It is conjectured (see [5]) that
the set of points which diverge has density one.
5 The x + 1 Problem
We illustrate our theorems with the very special case q = r = 1. This case,
the x+1 problem, is completely understood: for m≥1, the iterates of T (m)
1,1
strictly decrease until they reach the fixed point m=1. However, it is instruc-
tive to compute the generating functions A (s) and B (s).
n,1,1 n,1,1
It is not difficult to show that T(n)(j) = 1 for all 1 ≤ j ≤ 2n (thinking in
1,1
binary helps). Theorem 2.2 is then used to show that
x 1
f (x)= · .
n,1,1 1−x 1−x2n
This family of functions is clearly uniformally bounded on any compact subset
of the interior of the unit disk. We also have that
B (s)=0
n,1,1
if s6=1 is a root of unity and B (1)=1/2n. Moreover,
n,1,1
s 1
A (s)= ·
n,1,1 s−1 2n
if s6=1 is a root of unity and A (1)=(2−n−1)/2. Equation (4) then gives
n,1,1
1 1 1 3 1 1 s s 1
f (x)= · + · − + · · .
n,1,1 2n (1−x)2 x−1(cid:20)2 2n 2(cid:21) x−s s−1 2n
s2nX
=1,s6=1
13

The structure of the expressions for A (s) and B (s) confirm Theorem
|              |         |     |            |     | n,1,1 | n,1,1 |     |
| ------------ | ------- | --- | ---------- | --- | ----- | ----- | --- |
| 4.1. Lastly, | Theorem |     | 4.2 yields |     |       |       |     |
|              |         |     | j 1        |     | 1     | 1     | s 1 |
T(n)(j)=
|     |     |     | +            | 1−         | −   |        | · . |
| --- | --- | --- | ------------ | ---------- | --- | ------ | --- |
|     | 1,1 |     | 2n 2(cid:18) | 2n(cid:19) |     | sj s−1 | 2n  |
s2nX
=1,s6=1
Acknowledgement: Theauthorthankstheanonymousrefereeformanyhelp-
ful suggestions.
References
[1] Lothar Berg and Gu¨nter Meinardus. Functional Equations Connected with the Collatz
| Problem. | ResultsinMathematics,25,(1994),1–12. |     |     |     |     |     |     |
| -------- | ------------------------------------ | --- | --- | --- | --- | --- | --- |
[2] Lothar Berg and Gu¨nter Meinardus. The 3n+1 Collatz Problem and Functional Equa-
| tions.            | RostockMath.Kolloq.,48,(1995),11–18. |           |     |             |           |                       |     |
| ----------------- | ------------------------------------ | --------- | --- | ----------- | --------- | --------------------- | --- |
| [3] JohnB.Conway. |                                      | Functions | of  | One Complex | Variable. | Springer,NewYork,1973 |     |
[4] Walter B. Ford. Studies on Divergent Series and Summability and The Asymptotic
| Developments |     | of Functions | Defined | by  | Maclaurin Series. | Chelsea,NewYork,1960 |     |
| ------------ | --- | ------------ | ------- | --- | ----------------- | -------------------- | --- |
[5] A.V.KontorovichandJ.C.Lagarias,Stochastic models for the 3x+1 and 5x+1 problems
| and | related problems. |     | in The Ultimate |     | Challenge: | The 3x+1 | Problem, 131–188, Amer. |
| --- | ----------------- | --- | --------------- | --- | ---------- | -------- | ----------------------- |
Math.Soc.,Providence,RI,2010.
The3x+1problemanditsgeneralizations.
| [6] JeffreyC.Lagarias, |     |     |     |     |     |     | AmericanMathematical |
| ---------------------- | --- | --- | --- | --- | --- | --- | -------------------- |
Monthly,92,(1985)3–23.
[7] The Ultimate Challenge: the 3x+1 problem. Edited by Jeffrey C. Lagarias. American
MathematicalSociety,Providence,RI,2010.
[8] R. Terras. A Stopping Time Problem on the positive integers. Acta Arithmetica, 30,
(1976)241–252.
14