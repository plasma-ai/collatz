# Averaging Structure in the 3x+1 Problem Marc Chamberland

Department of Mathematics and Statistics Grinnell College, Grinnell, IA, 50112, U.S.A. E-mail: chamberl@math.grinnell.edu

# 1 Introduction

The 3x+1 problem concerns iterates of the function T : Z+ → Z+ deﬁned as

 

n/2, n even, (3n + 1)/2, n odd.

T(n) =



The (still) open conjecture is that for each n ∈ Z+ there exists a k such that T(k)(n) = 1, that is, the kth iterate of n equals one. Despite its simplicity, this beguiling problem has withstood many challenges, including over 300 related papers which have barely made a dent into a resolution. A comprehensive resource [7] contains articles, surveys, and an annotated bibliography.

One of the main challenges of the 3x+1 problem is the apparent lack of structure of the iterates. While the process is deterministic, broad mixing patterns are witnessed experimentally, which agree with stochastic models for this problem; see Kontorovich and Lagarias[5]. Lagarias [7, p.21] noted that the pseudorandomness of the 3x+1 problem make it extremely resistant to analysis. Moreover, he states: “If one could rigorously show a suﬃcient amount of mixing is guaranteed to occur, in a controlled number of iterations in terms of the input size n, then one could settle part of the 3x+1 conjecture, namely prove the non-existence of divergent trajectories. Here we have the fundamental diﬃculty of proving in eﬀect that the iterations actually do have an explicit pseudo-random property.” The averaging properties reported in this paper oﬀer evidence towards this goal.

An intriguing approach to the 3x+1 problem started by Berg and Meinardus[1,

- 2] uses generating functions


fn(x) =

∞

T(n)(k)xk.

k=1

They develop a formula which connects fn to fn+1 (which we generalize in Theorem 3.2) and a statement concerning a functional equation which is equivalent to the 3x+1 problem. If the 3x+1 map behaves as expected, then the two sequences {f2n(x)} and {f2n+1(x)} should each converge in coeﬃcient space. The pseudorandomness of this process suggests that the functions fn or averages over its coeﬃcients can oﬀer insightful structure. However, the erratic behavior of the orbits of T means the tail of the generating functions is diﬃcult to analyze.

This paper ﬁnds new properties of these generating functions (Section 2) which leads to new averaging structure concerning the function T (Sections 3 and 4). We work with a broader class of functions Tq,r deﬁned as

 

n/2, n even (qn + r)/2, n odd

Tq,r(n) =



where q and r are odd numbers, and we study the generating functions

∞

Tq,r(n)(k)xk.

fn,q,r(x) =

k=1

Usually the values of q and r will be generic, so unless special values are called for, the subscripts will be omitted so that the long calculations will be less dense.

# 2 The Generating Functions

Before building and examining the generating functions, a general property of T will be developed. This requires the auxiliary function Oq,r(n)(k) deﬁned as the number of odd terms in the set {k,Tq,r(1)(k),Tq,r(2)(k),... ,Tq,r(n−1)(k)}. The ﬁrst result generalizes a well-known fact for the 3x+1 case; see Terras[8] or Lagarias[6].

- Theorem 2.1 For ﬁxed odd (q,r) and for all n,k,j ≥ 0 there holds

Tq,r(n) (2nk + j) = qO

(n)

q,r(j)k + Tq,r(n)(j).

Proof: The proof follows by induction on n. The n = 0 case is trivial since each side equals k + j. Using the inductive hypothesis, one sees that

T(n+1)(2n+1k + j) =

 



qT(n)(2n+1k+j)+r

2 , , T(n)(2n+1k + j) odd, T(n)(2n+1k+j)

2 , , T(n)(2n+1k + j) even

=

 



q(qO(n)(j)2k+T(n)(j))+r

2 , T(n)(j) odd qO(n)(j)2k+T(n)(j)

2 , T(n)(j) even

=

 



qO

(n)(j)+1k + qT

(n)(j)+r

2 , T(n)(j) odd qO

(n)(j)k + T

(n)(j)

2 , T(n)(j) even

= qO

(n+1)(j)k + T(n+1)(j).

✷

Theorem 2.1 yields a straightforward observation.

- Theorem 2.2 The functions fn,q,r(x) are rational functions which converge on


n

)2 in which Pn,q,r is a polynomial of degree 2n+1 − 1 and x divides Pn,q,r(x). This polynomial satisﬁes

the disc |x| &lt; 1. They take the form Pn,q,r(x)/(1 − x2

2n

1 (1 − x2n)2

fn,q,r(x) =

j=1

2n

1 1 − x2n

(n)

qO

q,r(j)xj +

j=1

Proof: We have

fn,q,r(x) =

=

=

∞

T(n)(k)xk

k=1

2n

∞

nm+j

T(n)(2nm + j)x2

m=0

j=1

2n

∞

(n)(j)m + T(n)(j) x2

qO

m=0

j=1

(n)

q,r(j) xj. (1)

Tq,r(n)(j) − qO

nm+j

=

=

2n

n

x2

(1 − x2n)2

j=1

2n

1 (1 − x2n)2

j=1

1 1 − x2n

(n)(j)xj +

qO

1 1 − x2n

(n)(j)xj +

qO

2n

T(n)(j)xj

j=1

2n

(n)(j) xj.

T(n)(j) − qO

j=1

✷

The ﬁrst four functions for 3x+1 case are

- f0,3,1(x) =

x (1 − x)2

,

- f1,3,1(x) =

x x2 + x + 2 (1 − x2)2

,

- f2,3,1(x) =

x x6 + x5 + 2x4 + x3 + 8x2 + 2x + 1 (1 − x4)2

,

- f3,3,1(x) =


x x14 + x13 + x12 + x11 + 5x10 + 2x9 + 7x8 + x7 + 26x6 + 8x5 + 2x4 + 2x3 + 4x2 + x + 2 (1 − x8)2

.

- Theorem 2.2 implies that the poles of fn,q,r are exactly the roots s of s2

n

= 1. In an attempt to ﬁnd structure in fn,q,r, a contour integral of fn,q,r around the curve |x| = 2 (which contains all the poles) was performed. Amazingly, for the 3x+1 problem, numerical integration suggested

|x|=2

fn,3,1(x)dx = 2πi (2) for all n. To generalize and prove this observation, it is easier to work in the exterior of the contour. To this end, we establish a result which connects two diﬀerent generating functions on two diﬀerent domains. This paper will usually only consider the function Tq,r(x), but an extra wrinkle will be helpful. Let T+,q,r(x) = Tq,r(x), while T−,q,r(x) = T+,q,−r. Studying T+,q,r on the negative integers is equivalent to studying T−,q,r on the positive integers since T+(n,q,r) (−j) = −T−(n,q,r) (j). A related observation is O+(n,q,r) (−j) = O−(n,q,r) (j). Both T+,q,r and T−,q,r can be combined in another interesting way.

- Theorem 2.3 For each n ∈ Z+ there holds the equality of rational functions


fn,q,r(x) = fn,q,−r

1 x

.

fn(x) =

=

=

=

=

=

=

=

=

∞

T+(n)(k)xk

k=1

2n

n

x2

(1 − x2n)2

j=1

2n

1 1 − x1

2

2n

j=1

2n−1

1 1 − x1

2

2n

j=0

2n−1

1 1 − x1

2

2n

j=0

1 x2n 1 − x1

2

2n

1 x2n 1 − x1

2

2n

1 x2n 1 − x1

2

2n

∞

1 xk

T−(n)(k)

.

k=1

2n

1 1 − x2n

(n)

T+(n)(j)xj

qO

+ (j)xj +

j=1

2n

1 1 − x1

(n)

n

n

T+(n)(j)xj−2

qO

+ (j)xj−2

−

2n

j=1

2n−1

1 1 − x1

(n)

+ (2n−j)x−j −

T+(n)(2n − j)x−j

qO

2n

j=0

2n−1

1 1 − x1

(n)

(n)

+ (−j) + T+(n)(−j) x−j

qO

qO

+ (−j)x−j −

2n

j=0

2n−1

2n−1

1 1 − x1

(n)

T+(n)(−j)x−j

qO

+ (−j)x−j −

2n

j=0

j=0

2n

2n

1 1 − x1

(n)

T+(n)(−j)x−j

qO

+ (−j)x−j −

2n

j=1

j=1

2n

2n

1 1 − x1

(n)

T−(n)(j)x−j

qO

− (j)x−j +

2n

j=1

j=1

✷

Berg and Meinardus [1] claim that this result (in the 3x+1 case) follows from a general theorem; see [4, p.205]. Theorem 2.3 shows that only one generating function is needed to represent both the qx+r and the qx-r problems. However, as n → ∞, the set of poles of fn,q,r(x) becomes dense on the unit circle, in eﬀect separating the function’s domain into two components.

We now can prove a generalization of the contour result conjectured earlier.

- Theorem 2.4 For ﬁxed odd (q,r) and each m,n ≥ 1 we have


fn,q,r(x)xm−1dx = 2πiT−(n,q,r) (m). (3)

|x|=2

We simply use Theorem 2.3:

−1 y2

1 y

y1−m

fn(x)xm−1dx = −

dy

fn

|x|=2

|y|=1/2

∞

T−(n)(k)yky−1−mdy

=

|y|=1/2

k=1

= 2πiT−(n)(m).

✷

Equation (2) follows as a special case of Equation (3) with m = 1 since T−(n,3),1(1) = 1 for all n.

# 3 Interpolating Polynomials An,q,r(s) and Bn,q,r(s)

In this section we derive a new formula for the rational functions fn,q,r(x) which displays more of their properties as rational functions of x.

This formula is based on explicitly calculating the polar singularities of fn,q,r which are at most double poles at the 2n-roots of unity. One can use it to give another derivation of Equation (3) without using Theorem 2.3. This approach requires more work but reveals another representation for fn,q,r. The following theorem gives a partial fractions decomposition of the rational functional fn,q,r(x).

- Theorem 3.1 For ﬁxed odd (q,r) we have for each n ≥ 1


fn,q,r(x) =

s2n=1

s2 (x − s)2

Bn,q,r(s) +

s x − s

(An,q,r(s) + Bn,q,r(s)) (4)

in which for a 2n-th root of unity s we have the constants

- 1

- 2n


An,q,r(s) = −

2n

1 4n

Tq,r(n)(j)sj +

j=1

2n

(n)

q,r(j)jsj

qO

j=1

and

Bn,q,r(s) =

2n

1 4n

(n)

q,r(j)sj.

qO

j=1

The expression An,q,r(s) is the residue term while Bn,q,r is the double pole contribution at the 2n-th root of unity s. Proof:

n

Suppose s2

= 1. An asymptotic expansion around x = s produces

- 1

- 2n


s 2n

- 1

- 2


x − s 1 − x2n

(x − s) + O (x − s)2 . Expanding near the singularity x = s generates

1 −

= −

+

2n

2n

n

x2

1 1 − x2n

(n)(j)xj +

T(n)(j)xj

qO

fn(x) =

(1 − x2n)2

j=1

j=1

 

 

2n

2n

2

2n s

s 2n

- 1

- 2n


x − s s

1 x − s

- 1

- 2


(n)(j)sj +

(n)(j)jsj

qO

qO

= −

1 −

· 1 +

+

(x − s) ·

j=1

j=1

 

  + O(1)

2n

s 2n

- 1

- 2n


1 x − s

- 1

- 2


T(n)(j)sj

+ −

1 −

·

+

j=1

 

2n

2n

s2 4n

- 1

- 2n


s 2n

1 x − s

1 (x − s)2

(n)(j)sj

(n)(j)sj +

qO

qO

1 −

−

=



j=1

j=1

 

2n

2n

2n

s2 4n

2n s

s2 4n

1 s

s 2n

(n)(j)sj +

(n)(j)jsj −

qO

qO

T(n)(j)sj

+

+ O(1)



j=1

j=1

j=1

 

 

2n

2n

2n

s2 4n

s 4n

1 (x − s)2

1 x − s

s 2n

(n)(j)sj +

(n)(j)(j + 1)sj −

qO

qO

T(n)(j)sj

=





j=1

j=1

j=1

+O(1)

s2 (x − s)2

s x − s

=

(An(s) + Bn(s)) + O(1). This implies that fn(x) takes the form

Bn(s) +

s2 (x − s)2

s x − s

Bn(s) +

(An(s) + Bn(s)) + pn(x)

s2n=1

where pn(x) is a polynomial for each n. But since fn(0) = 0 and Equation (1) implies

(n)(2n) = 1 − 1 = 0,

fn(x) = T(n)(2n) − qO

lim

|x|→∞

this forces pn(x) to be identically zero and we have the desired result.

✷

In the hope of eventually gaining more understanding about the functions fn, we also generalize a main result of Berg and Meinardus.

- Theorem 3.2 Suppose q &gt; r &gt; 0 are both odd. Letting µ = e2πi/q, we have


1 qxr

fn+1,q,r(xq) = fn,q,r(x2q) +

q−1

µ(q−r)k/2fn,q,r(µkx2)

k=0

Proof: By splitting the generating function into even and odd components, we have

∞

T(n+1)(k)xqk

fn+1(xq) =

k=1

∞

∞

T(n+1)(2k − 1)x(2k−1)q

T(n+1)(2k)x2qk +

=

k=1

k=1

∞

∞

r − q 2

T(n) qk +

T(n)(k)x2qk +

x(2k−1)q

=

k=1

k=1

∞

1 xr

r − q 2

= fn(x2q) +

x2(qk+(r−q)/2)

T(n) qk +

k=1

∞

1 qxr

T(n)(j)x2j 1 + µ(q−r)/2+j + µ2((q−r)/2+j) + ··· + µ(q−1)((q−r)/2+j)

= fn(x2q) +

j=1

q−1

1 qxr

= fn(x2q) +

µ(q−r)k/2fn(µkx2).

k=0

✷

# 4 Averaging Properties of T

We now study the structure of the polar parts of the double poles of fn,q,r which are given by the residue term An,q,r(s) and the double pole part Bn,q,r(s), where s is the 2n-th root of unity. We treat s as a ﬁxed 2N-th root of unity and study how these polar parts change for n ≥ N.

We saw that Theorem 2.4 was inspired by numerical evidence pointing to an invariance in a contour integral. Equation (4) gives a new representation of the generating functions by calculating the residues at each of the poles. These two theorems hint that there may be some invariance of the residues themselves. That is the ﬁnding of the next theorem which gives some sense of the averaging which takes place among the iterates. Note the diﬀerence when q = 3 versus q ≥ 5.

N

- Theorem 4.1 Suppose s2


= 1. Then

Bn+1,q,r(s) =

for all n ≥ N. If s = 1, then

An+1,q,r(s) =

for all n ≥ N, and

for all n.

 

An,q,r(1) =



r 3−q

q+1 4

q + 1 4

Bn,q,r(s)

q + 1 4

An,q,r(s)

n − 3−rq, q = 3 −rn4 , q = 3

Proof: We start with the claim for Bn,q,r(s). We have

4n+1Bn+1(s) =

=

=

=

2n+1

(n+1)(j)sj

qO

j=1

2n

(n+1)(j) + s2

(n+1)(2n+j)

n+jqO

sjqO

j=1

2n

(n+1)(j) + s1−jqO

(n+1)(2n+1+1−j)

sjqO

j=1

 

 sj

2n

(n)(j), T(n)(j) even qO

qO

+ s1−j

(n)(j)+1, T(n)(j) odd



j=1

 

(n)(2n+1+1−j), T(n)(2n+1 + 1 − j) even qO

qO

(n)(2n+1+1−j)+1, T(n)(2n+1 + 1 − j) odd



 

We then have

 

 sj

2n

(n)(j), T(n)(j) even qO

qO

4n+1Bn+1(s) =

(n)(j)+1, T(n)(j) odd



j=1

 

 

2n

(n)(j), T(n)(j) even qO

qO

sj

=

(n)(j)+1, T(n)(j) odd



j=1

 

 

2n

(n)(j), T(n)(j) even qO

qO

sj

=

(n)(j)+1, T(n)(j) odd



j=1

2n

(n)(j)sj

qO

= (q + 1)

j=1

= (q + 1)4nBn(s). This yields

q + 1 4

Bn+1(s) =

Bn(s). In a similar way, an identity for An is derived:

 

 

(n)(1−j), T(n)(1 − j) even qO

qO

+ s1−j

(n)(1−j)+1, T(n)(1 − j) odd



 

 

(n)(j−2n), T(n)(j − 2n) even qO

qO

+

(n)(j−2n)+1, T(n)(j − 2n) odd



 

 

(n)(j), T(n)(j) odd qO

qO

+

(n)(j)+1, T(n)(j) even



4n+1An(s) =

=

=

=

2n+1

2n+1

(n+1)(j)jsj − 2n+1

qO

T(n+1)(j)sj

j=1

j=1

2n

2n

(n+1)(2n+j)(2n + j)sj

(n+1)(j)jsj +

qO

qO

j=1

j=1

2n

2n

−2n+1

T(n+1)(j)sj − 2n+1

T(n+1)(2n + j)sj

j=1

j=1

2n

2n

(n+1)(2n+1+1−j)(2n+1 + 1 − j)s1−j

(n+1)(j)jsj +

qO

qO

j=1

j=1

2n

2n

−2n+1

T(n+1)(j)sj − 2n+1

T(n+1)(2n+1 + 1 − j)s1−j

j=1

j=1

 

2n

(n)(j), T(n)(j) even qO

qO

jsj

(n)(j)+1, T(n)(j) odd



j=1

 

2n

(n)(2n+1+1−j), T(n)(1 − j) even qO

qO

(2n+1 + 1 − j)s1−j

+

(n)(2n+1+1−j)+1, T(n)(1 − j) odd



j=1

 

2n

T(n)(j), T(n)(j) even qT(n)(j) + r, T(n)(j) odd

−2n

sj



j=1

2n

(n+1)(1−j) + T(n+1)(1 − j)

s1−j qO

−2n+1

j=1

 

 

2n

2n

(n)(1−j), T(n)(1 − j) even qO

(n)(j), T(n)(j) even qO

qO

qO

(2n+1 + 1 − j)s1−j

jsj

+

=

(n)(1−j)+1, T(n)(1 − j) odd

(n)(j)+1, T(n)(j) odd





j=1

j=1

 

 

2n

2n

(n)(1−j), T(n)(1 − j) even qO

T(n)(j), T(n)(j) even qT(n)(j) + r, T(n)(j) even

qO

−2n

− 2n+1

sj

s1−j

(n)(1−j)+1, T(n)(1 − j) odd





j=1

j=1

 

2n

T(n)(j), T(n)(j) even qT(n)(j) + r, T(n)(j) even

−2n

s1−j



j=1

 

 

2n

2n

(n)(j−2n), T(n)(j − 2n) even qO

(n)(j), T(n)(j) even qO

qO

qO

(j − 2n)sj

jsj

+

=

(n)(j−2n)+1, T(n)(j − 2n) odd

(n)(j)+1, T(n)(j) odd





j=1

j=1

 

2n

T(n)(j), T(n)(j) even qT(n)(j) + r, T(n)(j) even

−2n

sj



j=1

 

2n

T(n)(j − 2n), T(n)(j − 2n) even qT(n)(j − 2n) + r, T(n)(j − 2n) even

−2n

sj



j=1

 

 

 

 

2n

(n)(j), T(n)(j) odd qO

(n)(j), T(n)(j) even qO

qO

qO

jsj

+

=

(n)(j)+1, T(n)(j) even

(n)(j)+1, T(n)(j) odd





j=1

 

2n

(n)(j), T(n)(j) odd qO

qO

−2n

jsj

(n)(j)+1, T(n)(j) even



j=1

 

 

 

 

2n

T(n)(j), T(n)(j) odd qT(n)(j) + r, T(n)(j) even

T(n)(j), T(n)(j) even qT(n)(j) + r, T(n)(j) odd

−2n

sj

+





j=1

 

2n

(n)(j), T(n)(j) odd qO

qO

+2n

jsj

(n)(j)+1, T(n)(j) even



j=1

2n

2n

(n)(j)jsj(q + 1) − 2n

qO

(q + 1)T(n)(j) + r sj

=

j=1

j=1

2n

sj.

= (q + 1)4nAn(s) − 2nr

j=1

If s = 1, then the last sum equals zero and

q + 1 4

An+1(s) =

An(s).

If s = 1, we have

q + 1 4

r 4

An+1(1) =

An(1) −

.

Solving this linear diﬀerence equation, coupled with A0(1) = 0 produces

 

An(1) =



r 3−q

q+1 4

n − 3−rq, q = 3, −rn4 , q = 3.

✷

We can use Theorem 4.1 to express the iterates of T in terms of An,q,r(s) and Bn,q,r(s) directly.

- Theorem 4.2 For ﬁxed (q,r) the nth iterate of Tq,r(·) at m ≥ 1 is given by


1 sm

Tq,r(n)(m) =

s2n=1

Proof: For ﬁxed m ≥ 1, we have

[mBn,q,r(s) − An,q,r(s)].

2n

1 sm

1 sm

m 4n

[mBn,q,r(s) − An,q,r(s)] =

s2n=1

s2n=1

k=1

2n

m 4n

qO

=

k=1 s2n=1

m 4n

qO

=

s2n=1

= T(n)(m)

(n)(k)sk +

qO

- 1

- 2n


1 4n

T(n)(k)sk −

(n)(k)ksk

qO

- 1

- 2n


(n)(k) +

T(n)(k) −

(n)(m) +

- 1

- 2n


m 4n

T(n)(m) −

k 4n

(n)(k) sk−m

qO

(n)(m)

qO

✷

In the q = 3 case, these theorems can be used to heuristically argue that any orbit is bounded. Theorem 4.1 asserts that if s is a 2n-th root of unity, then the functions An,3,r(s) and Bn,3,r(s) remain ﬁxed for all higher values of n. Equation (4) then suggests that the family of functions {fn,3,r(x), n ≥ 1} are uniformly bounded on any compact set in the open unit disk. Montel’s Theorem[3] then implies that this sequence of functions is normal, that is, there is a subsequence which converges uniformly. This would imply that the coefﬁcients in the generating functions each enter a cycle, and so the T-orbit of

every positive integer eventually enters a cycle. This same observation about the functions An,3,r(s) and Bn,3,r(s), coupled with Theorem 4.2, also suggests that the T-orbits of every positive integer are bounded.

If q ≥ 5, Theorem 4.1 asserts that both An,3,r(s) and Bn,3,r(s) diverge as n → ∞ if they take non-zero values for some choice of n. Equation (4) or Theorem 4.2 suggest that the T-orbits of positive integers diverge. Care must be taken here, however, since some orbits may converge. For example, when q = 5 and r = 1, there is the cycle {1,3,8,4,2}. It is conjectured (see [5]) that the set of points which diverge has density one.

# 5 The x + 1 Problem

We illustrate our theorems with the very special case q = r = 1. This case, the x + 1 problem, is completely understood: for m ≥ 1, the iterates of T1,1(m) strictly decrease until they reach the ﬁxed point m = 1. However, it is instructive to compute the generating functions An,1,1(s) and Bn,1,1(s).

It is not diﬃcult to show that T1(,n1)(j) = 1 for all 1 ≤ j ≤ 2n (thinking in binary helps). Theorem 2.2 is then used to show that

x 1 − x

fn,1,1(x) =

·

1 1 − x2n

.

This family of functions is clearly uniformally bounded on any compact subset of the interior of the unit disk. We also have that

Bn,1,1(s) = 0

if s = 1 is a root of unity and Bn,1,1(1) = 1/2n. Moreover,

s s − 1

·

An,1,1(s) =

- 1

- 2n


if s = 1 is a root of unity and An,1,1(1) = (2−n − 1)/2. Equation (4) then gives

- 1

- 2n


fn,1,1(x) =

1 (1 − x)2

·

1 x − 1

+

3 2

·

- 1

- 2


- 1

- 2n


−

s x − s

+

·

s2n=1,s =1

s s − 1

·

- 1

- 2n


.

The structure of the expressions for An,1,1(s) and Bn,1,1(s) conﬁrm Theorem 4.1. Lastly, Theorem 4.2 yields

j 2n

- 1

- 2


T1(,n1)(j) =

+

- 1

- 2n


1 −

1 sj

−

s2n=1,s =1

s s − 1

·

- 1

- 2n


.

Acknowledgement: The author thanks the anonymous referee for many helpful suggestions.

# References

- [1] Lothar Berg and Gu¨nter Meinardus. Functional Equations Connected with the Collatz Problem. Results in Mathematics, 25, (1994), 1–12.

- [2] Lothar Berg and Gu¨nter Meinardus. The 3n+1 Collatz Problem and Functional Equations. Rostock Math. Kolloq., 48, (1995), 11–18.

- [3] John B. Conway. Functions of One Complex Variable. Springer, New York, 1973
- [4] Walter B. Ford. Studies on Divergent Series and Summability and The Asymptotic Developments of Functions Deﬁned by Maclaurin Series. Chelsea, New York, 1960
- [5] A.V. Kontorovich and J.C. Lagarias, Stochastic models for the 3x+1 and 5x+1 problems and related problems. in The Ultimate Challenge: The 3x+1 Problem, 131–188, Amer. Math. Soc., Providence, RI, 2010.
- [6] Jeﬀrey C. Lagarias, The 3x+1 problem and its generalizations. American Mathematical Monthly, 92, (1985) 3–23.

- [7] The Ultimate Challenge: the 3x+1 problem. Edited by Jeﬀrey C. Lagarias. American Mathematical Society, Providence, RI, 2010.
- [8] R. Terras. A Stopping Time Problem on the positive integers. Acta Arithmetica, 30,


(1976) 241–252.

