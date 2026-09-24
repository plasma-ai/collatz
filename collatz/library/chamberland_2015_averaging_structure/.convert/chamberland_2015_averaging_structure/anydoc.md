# Averaging Structure in the 3x+1 Problem

# Marc Chamberland

## Department of Mathematics and Statistics

## Grinnell College, Grinnell, IA, 50112, U.S.A.

## E-mail: chamberl@math.grinnell.edu

# 1 Introduction

The 3x+1 problem concerns iterates of the function T : Z + → Z + defined as   n/2, n even, T (n) =  (3n + 1)/2, n odd.

The (still) open conjecture is that for each n ∈ Z + there exists a k such that

T

(k)
(n) = 1, that is, the k
th iterate of n equals one. Despite its simplicity, this

beguiling problem has withstood many challenges, including over 300 related

papers which have barely made a dent into a resolution. A comprehensive

resource [7] contains articles, surveys, and an annotated bibliography.

One of the main challenges of the 3x+1 problem is the apparent lack of

structure of the iterates. While the process is deterministic, broad mixing pat-

terns are witnessed experimentally, which agree with stochastic models for this

problem; see Kontorovich and Lagarias[5]. Lagarias [7, p.21] noted that the

pseudorandomness of the 3x+1 problem make it extremely resistant to analy-

sis. Moreover, he states: “If one could rigorously show a sufficient amount of

mixing is guaranteed to occur, in a controlled number of iterations in terms

of the input size n, then one could settle part of the 3x+1 conjecture, namely

prove the non-existence of divergent trajectories. Here we have the fundamen-

tal difficulty of proving in effect that the iterations actually do have an explicit

pseudo-random property.” The averaging properties reported in this paper offer

## evidence towards this goal.

An intriguing approach to the 3x+1 problem started by Berg and Meinardus[1,

## 2] uses generating functions

∑ ∞ f n(x) = T

(n)
(k)x k.
k=1

They develop a formula which connects fnto fn+1(which we generalize in The-

orem 3.2) and a statement concerning a functional equation which is equivalent

to the 3x+1 problem. If the 3x+1 map behaves as expected, then the two se-

quences {f2n(x)} and {f2n+1(x)} should each converge in coefficient space. The

pseudorandomness of this process suggests that the functions fnor averages

over its coefficients can offer insightful structure. However, the erratic behav-

ior of the orbits of T means the tail of the generating functions is difficult to

analyze.

This paper finds new properties of these generating functions (Section 2)

which leads to new averaging structure concerning the function T (Sections 3

and 4). We work with a broader class of functions Tq,rdefined as   n/2, n even Tq,r(n) =  (qn + r)/2, n odd

where q and r are odd numbers, and we study the generating functions

∑ ∞ f n,q,r(x) = Tq,r

(n)
(k)x k.
k=1 Usually the values of q and r will be generic, so unless special values are

called for, the subscripts will be omitted so that the long calculations will be

less dense.

# 2 The Generating Functions

Before building and examining the generating functions, a general property of

(n)
T will be developed. This requires the auxiliary function Oq,r(k) defined as

(1) (2) (n−1)
the number of odd terms in the set {k, Tq,r(k), Tq,r(k),..., Tq,r(k)}. The

first result generalizes a well-known fact for the 3x+1 case; see Terras[8] or

Lagarias[6].

Theorem 2.1 For fixed odd (q, r) and for all n, k, j ≥ 0 there holds

(n) n O
(n)
(j) (n)
Tq,r(2 k + j) = qq,rk + Tq,r(j).

Proof: The proof follows by induction on n. The n = 0 case is trivial since

each side equals k + j. Using the inductive hypothesis, one sees that 

(n) n+1

|qT (2 k+j)+r||
|---|---|
|2||
|T (2|k+j)|
|2||
|q(q 2k+T|(j))+r|
|2||
|q|2k+T (j)|
||2|
|O (j)+1|qT 2 (j)+r|
|O (j)|T 2 (j)|

 ,, T

(n) (2 n+1 k + j) odd,
T (n+1) (2 n+1 k + j) =(n) n+1  ,, T

(n) (2 n+1 k + j) even
 O(n) (j) (n) , T

(n)
(j) odd
= O(n) (j) (n) , T

(n)
(j) even


(n)
 q

(n) k +, T
(n)
(j) odd
=

(n) (n)
 q k +, T

(n)
(j) even
O (n+1)

(j) (n+1)
= q k + T (j).

✷

## Theorem 2.1 yields a straightforward observation.

Theorem 2.2 The functions fn,q,r(x) are rational functions which converge on 2 n 2 the disc |x| < 1. They take the form Pn,q,r(x)/(1 − x) in which Pn,q,ris a

polynomial of degree 2 n+1 − 1 and x divides Pn,q,r(x). This polynomial satisfies

∑ 2 n ∑ [ 2 n] <u>1</u>O q,r

(n)
(j) j<u>1</u>(n) Oq,r
(n)
(j) j
f n,q,r(x) =2n2q x +2nTq,r(j) − q x. (1) (1 − x) j=1 1 − x j=1

Proof:

We have

∑ ∞ f n,q,r(x) = T

(n)
(k)x k
k=1 ∑ ∞∑2 n n

= T

(n) (2 n m + j)x²
m+j

m=0 j=1

∑ ∞∑2(

(n)
) n n

= q O (j) m + T

(n)
(j) x² m+j
m=0 j=1

n

|2 2 O (j)|2 (n)|
|---|---|
|2 2 j=1|2 j=1|
|2 O (j)|2 (n)|
|2 2 j=1|2 j=1|

∑ n ∑ n x (n)j<u>1</u>j =nq x +nT (j)x (1 − x) 1 − x

∑ n ∑ [ n] 1 (n)j<u>1</u>O(n)(j) j =nq x +nT (j) − q x. (1 − x) 1 − x

✷

The first four functions for 3x+1 case are

x f 0,3,1(x) =2, (1 − x) ( 2 ) <u>x x + x + 2</u> f 1,3,1(x) =2, (1 − x²) ( 6 5 4 3 2 ) <u>x x + x + 2 x + x + 8 x + 2 x + 1</u> f 2,3,1(x) =2, (1 − x⁴) ( 14 13 12 11 10 9 8 7 6 5 4 3 2 ) <u>x x + x + x + x + 5x + 2x + 7x + x + 26x + 8x + 2x + 2x + 4x + x + 2</u> f 3,3,1(x) =2. (1 − x⁸)

2 n Theorem 2.2 implies that the poles of fn,q,rare exactly the roots s of s = 1.

In an attempt to find structure in fn,q,r, a contour integral of fn,q,raround the

curve |x| = 2 (which contains all the poles) was performed. Amazingly, for the

3x+1 problem, numerical integration suggested ∮ f n,3,1(x)dx = 2πi (2) |x|=2

for all n. To generalize and prove this observation, it is easier to work in

the exterior of the contour. To this end, we establish a result which connects

two different generating functions on two different domains. This paper will

usually only consider the function Tq,r(x), but an extra wrinkle will be helpful.

Let T+,q,r(x) = Tq,r(x), while T−,q,r(x) = T+,q,−r. Studying T+,q,ron the

negative integers is equivalent to studying T−,q,ron the positive integers since

(n) (n) (n) (n)
T+,q,r(−j) = −T−,q,r(j). A related observation is O+,q,r(−j) = O−,q,r(j). Both

T+,q,rand T−,q,rcan be combined in another interesting way.

Theorem 2.3 For each n ∈ Z + there holds the equality of rational functions () <u>1</u> f n,q,r(x) = fn,q,−r. x

Proof:

|∞ (n)|k|||
|---|---|---|---|
|k=1 +||||
|2|2 O 2 2 j=1 2 O 1 2|(j) j (j) j−2|2 (n) j=1 + 2 (n) 1 +|
|x|j=1 2 −1|O (2 −j)|x j=1 2 −1|
||1 2||1|
|x|j=0 2 −1|O (−j) −j|x j=0 2 −1|
||1 2||1|
|x|j=0 2|−1 O (−j)|x j=0 2 −1|
||1 2 x j=0||1 x j=0|
||2|O (−j)|2|
||1 2 x j=1||1 x j=1|
|∞ (n)|2 1 2 x j=1|O (j)|2 1 − x j=1|
|k=1 −|k|||

∑ fn(x) = T (k)x

n n n x ∑(n)<u>1</u> ∑ +j =nq x +2nT (j)x (1 − x) 1 − x n n 1 ∑(n) n <u>1</u> ∑n +j−2 = () q x − T (j)x 1 −2n1 −2n n n 1 ∑(n) n∑ +−j1(n) n −j = () q x − T+(2 − j)x 1 −2n1 −2n n n ∑) 1(n)1 ∑ (O(n)(n) −j =+ +(−j) () q x − q + T+(−j) x 1 −2n1 −2n n n 1 ∑(n)<u>1</u> ∑(n) −j =+−j () q x − T+(−j)x n x² 1 −2n1 −2n n n 1 ∑(n)1 ∑(n) −j =+−j () q x − T+(−j)x n x² 1 −2n1 −2n n n 1 ∑(n)1 ∑(n) −j =−−j () q x + T (j)x n x² 1 −2n1 −2n

∑ <u>1</u> = T (k). x

✷

Berg and Meinardus [1] claim that this result (in the 3x+1 case) follows from

a general theorem; see [4, p.205]. Theorem 2.3 shows that only one generating

function is needed to represent both the qx+r and the qx-r problems. However,

as n → ∞, the set of poles of fn,q,r(x) becomes dense on the unit circle, in effect

separating the function’s domain into two components.

We now can prove a generalization of the contour result conjectured earlier.

Theorem 2.4 For fixed odd (q, r) and each m, n ≥ 1 we have ∮ m−1 (n) fn,q,r(x)x dx = 2πiT−,q,r(m). (3) |x|=2

Proof:

## We simply use Theorem 2.3:

∮ ∮ () () m−1<u>1</u>1−m<u>−1</u> f n(x)x dx = − fny2dy |x|=2 |y|=1/2y y ∮ ∑ ∞

(n) k −1−m
= T−(k)y y dy |y|=1/2 k=1

(n)
= 2πiT−(m).

✷

Equation (2) follows as a special case of Equation (3) with m = 1 since

(n)
T−,3,1(1) = 1 for all n.

# 3 Interpolating Polynomials An,q,r(s) and Bn,q,r(s)

In this section we derive a new formula for the rational functions fn,q,r(x) which

displays more of their properties as rational functions of x.

This formula is based on explicitly calculating the polar singularities of fn,q,r

which are at most double poles at the 2 n -roots of unity. One can use it to give

another derivation of Equation (3) without using Theorem 2.3. This approach

requires more work but reveals another representation for fn,q,r. The follow-

ing theorem gives a partial fractions decomposition of the rational functional

f n,q,r(x).

Theorem 3.1 For fixed odd (q, r) we have for each n ≥ 1

∑ [ <u>s² s</u>] f n,q,r(x) =2Bn,q,r(s) + (An,q,r(s) + Bn,q,r(s)) (4) 2n (x − s) x − s s =1

in which for a 2 n -th root of unity s we have the constants

∑ 2 n ∑ 2 n <u>1</u>(n) j<u>1</u>O q,r

(n)
(j) j
An,q,r(s) = − n Tq,r(j)s + n q js 2 j=1 4 j=1

and n ∑2 <u>1</u>O(n) q,r(j) j Bn,q,r(s) = q s. 4n j=1

The expression An,q,r(s) is the residue term while Bn,q,ris the double pole n contribution at the 2-th root of unity s.

Proof: n 2 Suppose s = 1. An asymptotic expansion around x = s produces () x − s s 1 1 (2) 2n= −n+ 1 −n(x − s) + O (x − s). 1 − x 2 2 2

Expanding near the singularity x = s generates n n n

|2 2 O (j)|2 (n)||
|---|---|---|
|2 2 j=1|2 j=1 2 n|j 2 O (j)|
|n||j=1|

x ∑(n)j1 ∑j fn(x) =nq x +nT (j)x (1 − x) 1 − x   [ ()] []n n ∑2∑(n) s 1 1 1 2O(n)(j)x − sj = − + 1 − · 1 + (x − s) ·  q s + q js  2 x − s 2 2ns s j=1   [ ()]n ∑2 s 1 1 1(n) j + − + 1 − ·  T (j)s +O(1) 2nx − s 2 2n j=1  n n

|||(|)||
|---|---|---|---|---|
|2 2 O|||2 O|(j) j|
|2 n j=1||n|n j=1||
|n 2 O|2 O|(j) j|2 (n)|j|
|j=1|j=1||n j=1||
|2 2 O||2 O|(j)|2 (n)|
|2 n j=1||n j=1||n j=1|

1 s ∑(n)(j) j1  s 1 ∑(n) = q s + − 1 − q s (x − s) 4 x − s  2 2  n n n 2 ∑ 2 ∑  s 2 (n)(j) js 1 ∑ (n) s + q s + q js − T (j)s + O(1) 4ns 4ns 2 

  n n n ∑  s ∑ ∑  1 s (n)(j) j1 (n)jsj = q s + q (j + 1)s − T (j)s (x − s) 4 x − s  4 2 

+O(1) s² <u>s</u> = Bn(s) + (An(s) + Bn(s)) + O(1). (x − s)2x − s

This implies that fn(x) takes the form [] ∑ <u>s² s</u> Bn(s) + (An(s) + Bn(s)) + pn(x) (x − s)2x − s s2n=1

where pn(x) is a polynomial for each n. But since fn(0) = 0 and Equation (1)

implies

(n) n
(n) n O (2)
lim fn(x) = T (2) − q = 1 − 1 = 0, |x|→∞

this forces pn(x) to be identically zero and we have the desired result.

✷

In the hope of eventually gaining more understanding about the functions

f n, we also generalize a main result of Berg and Meinardus.

Theorem 3.2 Suppose q > r > 0 are both odd. Letting µ = e 2πi/q, we have

∑ q−1 q 2q<u>1</u>(q−r)k/2 k 2 f n+1,q,r(x) = fn,q,r(x) +rµ fn,q,r(µ x) qx k=0

Proof:

By splitting the generating function into even and odd components, we have

|∞ (n+1)|qk||
|---|---|---|
|k=1|||
|∞ (n+1)|2qk|∞ (n+1)|
|k=1||k=1|
|∞ (n)|2qk|∞ (n)|
|k=1|k=1||
|2q|∞|(n)|
|n|r k=1||
|2q|∞|(n) 2j|
|n|r j=1||
|2q|q−1|(q−r)k/2|
|n|r k=0||

∑ f n+1(x q ) = T (k)x

∑ ∑ = T (2k)x + T (2k − 1)x (2k−1)q

∑ ∑ ( <u>r − q</u> ) = T (k)x + T qk + x (2k−1)q 2

∑ () 1 <u>r − q</u>2(qk+(r−q)/2) = f (x) + T qk + x x 2

∑ [] 1(q−r)/2+j 2((q−r)/2+j) (q−1)((q−r)/2+j) = f (x) + T (j)x 1 + µ + µ + · · · + µ qx

∑ 1k 2 = f (x) + µ fn(µ x). qx

✷

# 4 Averaging Properties of T

We now study the structure of the polar parts of the double poles of fn,q,rwhich

are given by the residue term An,q,r(s) and the double pole part Bn,q,r(s), where

s is the 2 n -th root of unity. We treat s as a fixed 2 N -th root of unity and study

how these polar parts change for n ≥ N.

We saw that Theorem 2.4 was inspired by numerical evidence pointing to an

invariance in a contour integral. Equation (4) gives a new representation of the

generating functions by calculating the residues at each of the poles. These two

theorems hint that there may be some invariance of the residues themselves.

That is the finding of the next theorem which gives some sense of the averaging

which takes place among the iterates. Note the difference when q = 3 versus

## q ≥ 5.

2 N Theorem 4.1 Suppose s = 1. Then

<u>q + 1</u> Bn+1,q,r(s) = Bn,q,r(s) 4

for all n ≥ N. If s 6= 1, then

<u>q + 1</u> An+1,q,r(s) = An,q,r(s) 4

for all n ≥ N, and  ()  <u>r q+1</u> n − <u>r</u>, q 6= 3 An,q,r(1) = 3−q 4 3−q  − <u>rn</u>, q = 3 4

## for all n.

Proof:

We start with the claim for Bn,q,r(s). We have

2 ∑ n+1 n+1 O (n+1)

(j) j
4 Bn+1(s) = q s j=1

∑ 2[ (n+1) n (n+1) n] n

= s j q O (j) + s² +j q O (2 +j)

j=1

∑ 2[ (n+1) (n+1) n+1] n

= s j q O (j) + s 1−j q O (2 +1−j)

j=1 n     ∑ 2  q O (j), T

(n)
(j) even
 q O (2 +1−j), T

(n) (2 n+1 + 1 − j) even
(n) (n) n+1
= s j

(n)
+ s 1−j

(n) n+1
  q O (j)+1, T

(n)
(j) odd
 q O (2 +1−j)+1, T

(n) (2 n+1 + 1 − j) odd
j=1

We then have n     ∑ 2  q O (j), T

(n)
(j) even
 q O (1−j), T

(n) (1 − j) even
(n) (n)
4 n+1 Bn+1(s) = s j

(n)
+ s 1−j

(n)


|| q|| q|
|---|---|---|---|
|j=1||O (j)+1|O (1−j)+1|
|2|j|O|O (j−2|
|j=1||O (j)+1|O (j−2)+1|
|2|j|O|O (j)|
|j=1|2|O (j)+1 O (j)|O (j)+1|
||j=1|||

, T

(n)
(j) odd, T
(n) (1 − j) odd
n    ∑  q(j), T(n)(j) even  q), T(n)(j − 2n) even

(n) (n) n
= s 

(n)
+

(n) n
  q, T

(n)
(j) odd
 q, T

(n) (j − 2 n ) odd
n    ∑  q(j), T(n)(j) even  q, T(n)(j) odd

(n) (n)
= s 

(n)
+

(n)
  q, T

(n)
(j) odd
 q, T

(n)
(j) even
∑(n) n

= (q + 1) q s j

= (q + 1)4 n Bn(s).

This yields <u>q + 1</u> Bn+1(s) = Bn(s). 4 In a similar way, an identity for Anis derived:

2 ∑ n+1 2 ∑ n+1 n+1 O (n+1)

(j) j n+1 (n+1) j

|q|js|− 2|T (j)s|
|---|---|---|---|
|2||2||
|O|(j) j|O|(2 +j)|
|j=1||j=1||
|n+1|2 (n+1)|j|n+1 2 (n+1)|
|j=1|||j=1|
|2||2||
|O|(j) j|O|(2 +1−j)|
|j=1||j=1||
|n+1|2 (n+1)|j|n+1 2 (n+1)|
|j=1|||j=1|
|2 j|O|(j) (n)||
|j=1|O (j)+1|(n)||
|2|n+1|1−j|O (2|
|j=1|||O (2|
|n 2 j=1|j|(n) (n)|(n) (n)|

4 An(s) = j=1 j=1

∑ 2 (n+1)∑ 2 (n+1) n n n

= q js + q (2 n + j)s j

∑ ∑ n n

−2 T (j)s − 2 T (2 n + j)s j

∑(n+1)∑(n+1) n+1 n n

= q js + q (2 n+1 + 1 − j)s 1−j

∑ ∑ n n

−2 T (j)s − 2 T (2 n+1 + 1 − j)s 1−j

n  ∑  q, T (j) even

(n)
= js

(n)
 q, T (j) odd n  ∑  q+1−j), T(n)(1 − j) even

(n) n+1
+ (2 + 1 − j)s

(n) n+1
 q +1−j)+1, T

(n) (1 − j) odd
n  ∑  T (j), T (j) even −2 s  qT (j) + r, T (j) odd

n ∑2[] (n+1) n+1 1−j O (1−j) (n+1) q + T

|−2 s|(1 − j)||
|---|---|---|
|j=1|||
|2 j|2 n+1||
|j=1|j=1||
|n 2 j||n+1 2 1−j|
|j=1 2||j=1|

  n (n) n (n) ∑  qO (j), T(n)(j) even ∑  qO (1−j), T(n)(1 − j) even 1−j = js + (2 + 1 − j)s

(n) (n)
 O (j)+1 (n)  O (1−j)+1 (n) q, T (j) odd q, T (1 − j) odd   n n (n) ∑  T(n)(j), T(n)(j) even ∑  qO (1−j), T(n)(1 − j) even −2 s − 2 s

(n)
 (n) (n)  O (1−j)+1 (n) qT (j) + r, T (j) even q, T (1 − j) odd  n ∑  T(n)(j), T(n)(j) even n 1−j −2 s  (n) (n) j=1qT (j) + r, T (j) even   n (n) n (n) n

|2 j|O (j)|(n)|2|O (j−2|
|---|---|---|---|---|
|j=1|O (j)+1|(n)|j=1|O (j−2)+1|
|n 2|j|(n)|||
|j=1|(n)||||
|n 2|j|(n) n|(n) n||
|j=1|(n)|n|(n) n||
|2 j|O|(j) (n)||(n)|
|j=1|O (j)+1|(n)|O|(n)|
|n 2|j|(j) (n)|||
|j=1|O|(j)+1 (n)|||
|n 2|j|(n)||(n)|
|j=1||||(n)|
|n 2|j|(j) (n)|||
|j=1|O|(j)+1 (n)|||
|2 O|(j) j|n 2|(n)||
|j=1|n n|j=1 n 2 j j=1|||

∑  q, T (j) even ∑  q), T(n)(j − 2n) even n j = js + (j − 2)s

(n) (n) n
  (n) n q, T (j) odd q, T (j − 2) odd  n ∑  T (j), T(n)(j) even −2 s  (n) qT (j) + r, T (j) even  n ∑  T (j − 2), T (j − 2) even −2 s  qT (j − 2) + r, T (j − 2) even    n (n) (n) ∑  q, T (j) even  qO (j), T (j) odd = js  + 

(n) (n)
  (j)+1 q, T (j) odd q, T (j) even  n (n) ∑  qO, T (j) odd −2 js

(n)
 q, T (j) even    n ∑  T (j), T(n)(j) even  T(n)(j), T (j) odd −2 s  +   (n) (n)  (n) qT (j) + r, T (j) odd qT (j) + r, T (j) even  n (n) ∑  qO, T (j) odd +2 js

(n)
 q, T (j) even n n ∑(n)∑ [] j = q js (q + 1) − 2 (q + 1)T (j) + r s

n ∑ = (q + 1)4 A (s) − 2 r s.

If s 6= 1, then the last sum equals zero and

<u>q + 1</u> An+1(s) = An(s). 4

If s = 1, we have <u>q + 1 r</u> An+1(1) = An(1) −. 4 4

Solving this linear difference equation, coupled with A₀(1) = 0 produces  ()  <u>r q+1</u> n − <u>r</u>, q 6= 3, An(1) = 3−q 4 3−q  − <u>rn</u>, q = 3. 4

✷

We can use Theorem 4.1 to express the iterates of T in terms of An,q,r(s)

## and Bn,q,r(s) directly.

Theorem 4.2 For fixed (q, r) the n th iterate of Tq,r(·) at m ≥ 1 is given by

∑ <u>1</u> Tq,r

(n)
(m) =
m [mBn,q,r(s) − An,q,r(s)]. 2n s s =1

Proof: For fixed m ≥ 1, we have

2 n[ m] ∑ 1 ∑ 1 ∑(n) 1 1 (n) m [mBn,q,r(s) − An,q,r(s)] = m n q O (k) s k + n T

(n)
(k)s k − n q
O (k) ks k

2n s 2n s 4 2 4 s =1 s =1 k=1 ∑ 2∑ [ m (n) 1 k (n)] n

= n q O (k) + n T

(n)
(k) − n q O (k)
s k−m

2n 4 2 4 k=1 s =1 ∑ [ m

(n) 1 m (n)
] = n q O (m) + n T

(n)
(m) − n q O (m)
2n 4 2 4 s =1 = T

(n)
(m)
✷

In the q = 3 case, these theorems can be used to heuristically argue that

any orbit is bounded. Theorem 4.1 asserts that if s is a 2 n -th root of unity,

then the functions An,3,r(s) and Bn,3,r(s) remain fixed for all higher values of

n. Equation (4) then suggests that the family of functions {fn,3,r(x), n ≥ 1} are uniformly bounded on any compact set in the open unit disk. Montel’s Theorem[3] then implies that this sequence of functions is normal, that is, there is a subsequence which converges uniformly. This would imply that the coef- ficients in the generating functions each enter a cycle, and so the T -orbit of

every positive integer eventually enters a cycle. This same observation about

the functions An,3,r(s) and Bn,3,r(s), coupled with Theorem 4.2, also suggests

that the T -orbits of every positive integer are bounded.

If q ≥ 5, Theorem 4.1 asserts that both An,3,r(s) and Bn,3,r(s) diverge as

n → ∞ if they take non-zero values for some choice of n. Equation (4) or

Theorem 4.2 suggest that the T -orbits of positive integers diverge. Care must

be taken here, however, since some orbits may converge. For example, when

q = 5 and r = 1, there is the cycle {1, 3, 8, 4, 2}. It is conjectured (see [5]) that

the set of points which diverge has density one.

# 5 The x + 1 Problem

We illustrate our theorems with the very special case q = r = 1. This case,

the x + 1 problem, is completely understood: for m ≥ 1, the iterates of T1,1(m)

strictly decrease until they reach the fixed point m = 1. However, it is instruc-

tive to compute the generating functions An,1,1(s) and Bn,1,1(s).

(n) n
It is not difficult to show that T1,1(j) = 1 for all 1 ≤ j ≤ 2 (thinking in

binary helps). Theorem 2.2 is then used to show that

<u>x 1</u> f n,1,1(x) = ·2n. 1 − x 1 − x

This family of functions is clearly uniformally bounded on any compact subset

of the interior of the unit disk. We also have that

## Bn,1,1(s) = 0

if s 6= 1 is a root of unity and Bn,1,1(1) = 1/2 n. Moreover,

<u>s 1</u> An,1,1(s) = · n s − 1 2

if s 6= 1 is a root of unity and An,1,1(1) = (2 −n − 1)/2. Equation (4) then gives [] ∑ 1 1 1 3 1 1 s s 1 f n,1,1(x) =n·2+ ·n− + · ·n. 2 (1 − x) x − 1 2 2 2 2n x − s s − 1 2 s =1,s6=1

The structure of the expressions for An,1,1(s) and Bn,1,1(s) confirm Theorem

4.1. Lastly, Theorem 4.2 yields
() ∑

(n)j 1 1 1 s 1
T1,1(j) = n + 1 − n − j · n. 2 2 2 2n s s − 1 2 s =1,s6=1

Acknowledgement: The author thanks the anonymous referee for many help-

ful suggestions.

# References

[1] Lothar Berg and G¨unter Meinardus. *Functional Equations Connected with the Collatz* *Problem.* Results in Mathematics, 25, (1994), 1–12.

[2] Lothar Berg and G¨unter Meinardus. *The 3n+1 Collatz Problem and Functional Equa-* *tions.* Rostock Math. Kolloq., 48, (1995), 11–18.

[3] John B. Conway. *Functions of One Complex Variable.* Springer, New York, 1973

[4] Walter B. Ford. *Studies on Divergent Series and Summability and The Asymptotic* *Developments of Functions Defined by Maclaurin Series.* Chelsea, New York, 1960

[5] A.V. Kontorovich and J.C. Lagarias, *Stochastic models for the 3x+1 and 5x+1 problems* *and related problems.* in *The Ultimate Challenge: The 3x+1 Problem*, 131–188, Amer. Math. Soc., Providence, RI, 2010.

[6] Jeffrey C. Lagarias, *The 3x+1 problem and its generalizations.* American Mathematical Monthly, 92, (1985) 3–23.

[7] *The Ultimate Challenge: the 3x+1 problem.* Edited by Jeffrey C. Lagarias. American Mathematical Society, Providence, RI, 2010.

[8] R. Terras. *A Stopping Time Problem on the positive integers.* Acta Arithmetica, <u>30</u>, (1976) 241–252.
