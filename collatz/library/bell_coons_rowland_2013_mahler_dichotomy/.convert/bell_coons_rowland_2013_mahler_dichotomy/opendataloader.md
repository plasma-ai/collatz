- 2 Journal of Integer Sequences, Vol. 16 (2013),
- 3


1

Article 13.2.10

47

6

23 11

# The Rational-Transcendental Dichotomy of Mahler Functions

Jason P. Bell Department of Mathematics Simon Fraser University Burnaby, BC Canada jpb@math.sfu.ca

Michael Coons School of Mathematical and Physical Sciences The University of Newcastle Callaghan, NSW Australia Michael.Coons@newcastle.edu.au

Eric Rowland LaCIM Universite´ du Que´bec `a Montre´al Montre´al, QC Canada rowland@lacim.ca

To Jean-Paul Allouche on his (2 + 3 + 1 + 9 + 5) · 3-th birthday.

Abstract

In this paper, we give a new proof of a result due to B´ezivin that a D-ﬁnite Mahler function is necessarily rational. This also gives a new proof of the rationaltranscendental dichotomy of Mahler functions due to Nishioka. Using our method of

proof, we also provide a new proof of a P´olya-Carlson type result for Mahler functions due to Rand´e; that is, a Mahler function which is meromorphic in the unit disk is either rational or has the unit circle as a natural boundary.

## 1 Introduction

The Thue-Morse sequence {t(n)}n≥0 over the alphabet {−1,1} is given by t(n) = (−1)s(n) where s(n) is the number of 1s in the base 2 expansion of the number n. Using this deﬁnition it is immediate that the sequence {t(n)}n≥0 is 2-automatic. That is, there is a deterministic ﬁnite automaton that takes the base 2 expansion of n as input and outputs the value t(n) (see Figure 1); the deﬁnition of an automatic sequence will be discussed in more detail below.

✬✩ ✲

✬✩

0

0

1

☛

✙

❘

−1

1

✫✪

✫✪

1 ✯

Figure 1: The generating 2-automaton of the Thue-Morse sequence.

It is also immediate using the deﬁnition that the Thue-Morse sequence is the unique sequence given by t(0) = 1, t(2n) = t(n) and t(2n + 1) = −t(n). Thus, writing the generating power series for t(n) as T(z) = n≥0 t(n)zn, we have that T(z) satisﬁes the functional equation

(1 − z)T(z2) = T(z).

The Thue-Morse number is the evaluation of the generating power series for {t(n)}n≥0 at z = 1/2; that is, the number T(1/2) = n≥0 t(n)2−n. Due to the nature of the construction of the Thue-Morse sequence and the functional equation satisﬁed by its generating power series, the Thue-Morse number and those numbers with similar attributes are a natural class of numbers to consider from the perspectives of transcendental number theory and Diophantine approximation.

Focusing on the functional equation aspect, in the late 1920s and early 1930s, Mahler [6, 7, 8] showed that if F(z) ∈ Q[[z]] satisﬁes

a(z)F(zk) = b(z)F(z) (1)

for some a(z),b(z) ∈ Q[z] and F(z) is transcendental over Q(z), then for all but ﬁnitely many algebraic points α in radius of convergence of F(z), F(α) is transcendental over Q. One of the main goals of Mahler’s above-cited work was to provide a proof of the transcendence of the Thue-Morse number, a goal which Mahler accomplished [6]. Extensions of Mahler’s work in this area have been, and are still, a vital area of research in number theory under the heading Mahler’s method. In this paper, we are concerned with the following generalization of (1).

Let k ≥ 2 be a positive integer. We say that a function F(z) ∈ C[[z]] is k-Mahler (or sometimes just Mahler) provided there exist a non-negative integer d and polynomials a0(z),...,ad(z) ∈ C[z] with a0(z)ad(z) = 0 such that

d

a0(z)F(z) + a1(z)F(zk) + ··· + ad(z)F(zk

) = 0. (2)

The functional equation in (2) is called a Mahler-type functional equation. Loxton and van der Poorten [5] claimed an analogue of Mahler’s above-mentioned result for functions F(z) ∈ Z[[z]] satisfying (2), although their proof is not complete [2, remark following Corollary 2].

One may also wish to possibly avoid the functional equation approach and focus on generalizing the automatic aspect inspired by the Thue-Morse sequence. While the deﬁnition of automaticity based on computability by ﬁnite state automata is useful in a computational setting, we will use an equivalent and combinatorial (or sequential) deﬁnition which is more suitably generalized in a mathematical context. Let f := {f(n)}n≥0 be a sequence with values in a ring R. We deﬁne the k-kernel of f to be the set

{f(kln + r)}n≥0 : l ≥ 0 and 0 ≤ r &lt; kl .

Given k ≥ 2, we say a sequence f is k-automatic if and only if the k-kernel of f is ﬁnite. Note that by the deﬁnition, an automatic sequence can only take on a ﬁnite number of values. To expand the notion of automatic sequences to sequences which can have values from an inﬁnite set, we take the following deﬁnition from Allouche and Shallit [1]. We say that a sequence f taking values in a Z-module R is a k-regular sequence (or just k-regular) provided there exist a ﬁnite number of sequences over R, say {f1,...,fm}, with the property that every sequence in the k-kernel of f is a Z-linear combination of the fi; that is, f is k-regular provided the k-kernel of f is contained in a ﬁnitely generated Z-module. We say that the series n≥0 f(n)zn is k-regular (resp. k-automatic) when f is k-regular (resp. k-automatic). Note that with these deﬁnitions in mind, it is easy to see that any k-automatic function is also k-regular.

While the generalizations put forth in the preceding two paragraphs seem to branch into unrelated territories, they are in fact closely related. Indeed, in 1994 Becker [2] showed that a k-regular series is k-Mahler; this was previously known for k-automatic series [5]. Thus to consider questions of transcendence of regular or automatic numbers, it may be enough to focus on Mahler’s method. In the application of Mahler’s method, as in the approach of Loxton and van der Poorten [5], one must have in hand a transcendence result for the series F(z). Fortunately, Nishioka [9, Theorem 5.1.7] established a rational-transcendental dichotomy for solutions of certain systems of functional equations; in particular, a k-Mahler function F(z) ∈ C[[z]] is either rational or transcendental. Also in 1994, B´ezivin [3, Th´eor`eme 1-3] provided an extension of the special case of Nishioka’s theorem to diﬀerentiably ﬁnite power series. Recall that a function is said to be diﬀerentiably ﬁnite (or D-ﬁnite) if it satisﬁes a homogeneous linear diﬀerential equation with polynomial coeﬃcients [11].

- Theorem 1 (B´ezivin [3]). Let k ≥ 2 be an integer and F(z) ∈ C[[z]] be a k-Mahler function. If F(z) is D-ﬁnite, then F(z) is a rational function.


Rand´e in his doctoral thesis [10] proved a Po´lya-Carlson type theorem for Mahler functions. Unfortunately, Rand´e’s result has not appeared in the literature.

- Theorem 2 (Rand´e [10]). Let k ≥ 2 be an integer and F(z) ∈ C[[z]] be a k-Mahler function. Then F(z) is a rational function or it has the unit circle as a natural boundary.

In this paper, we provide new proofs of the theorems of B´ezivin and Rand´e. These theorems appear here in English for the ﬁrst time. We note that the main ingredient of our proofs of Theorems 1 and 2 is that a meromorphic k-Mahler function is necessarily rational.

2 Rational-transcendental dichotomy

We use the following result of Dumas [4, Theorem 31].

- Theorem 3 (Structure Theorem of Dumas [4]). A k-Mahler function is the quotient of a series and an inﬁnite product which are k-regular and analytic in the unit disk. That is, if F(z) is the solution of the Mahler functional equation


d

a0(z)F(z) + a1(z)F(zk) + ··· + ad(z)F(zk

) = 0,

where a0(z)ad(z) = 0, the ai(z) are polynomials, then there exists a k-regular series H(z) such that

H(z) j≥0 Γ(zkj)

F(z) =

,

where a0(z) = ρzδ

Γ(z), with ρ = 0 and Γ(0) = 1.

0

Dumas’ theorem yields the following immediate corollary, which we note here as a lemma. We denote the open ball of radius r &gt; 0 centered at the origin by B(0,r).

- Lemma 4. Let k ≥ 2 be an integer and let F(z) ∈ C[[z]] be a k-Mahler function. Then F(z) has a positive radius of convergence. Proof. Let k ≥ 2 be an integer and F(z) ∈ C[[z]] be a k-Mahler function satisfying, say,

d

j=0

aj(z)F(zk

j

) = 0,

for aj(z) ∈ C[z] with a0(z)ad(z) = 0. Noting that a k-regular series is analytic in the unit disk (see Allouche and Shallit [1, Theorem 2.10]), Theorem 3 gives that F(z) converges in B(0,r), where r ∈ (0,1) is the minimal distance from 0 to a nonzero root of a0(z)(z−1).

| |
|---|


- Lemma 5. Let k ≥ 2 be an integer and let F(z) ∈ C[[z]] be a k-Mahler function. The function F(z) is meromorphic if and only if it has ﬁnitely many singularities. Moreover, if F(z) is not meromorphic then it has inﬁnitely many non-polar singularities on the unit circle. Proof. Let k ≥ 2 be an integer and F(z) ∈ C[[z]] be a k-Mahler function satisfying, say,


d

j

aj(z)F(zk

) = 0,

j=0

for aj(z) ∈ C[z] with a0(z)ad(z) = 0. Write

d−1

aj(z) ad(z)

j

d

F(zk

F(zk

). (3)

) = −

j=0

Suppose that F(z) is not meromorphic on the plane, and let α = Reiϑ be a non-polar singularity of F(z) with R ≥ 1 minimal and ϑ ∈ [0,2π); note that such a minimal singularity exists since the singularity set is closed and F(z) has only polar singularities in the unit circle (see Theorem 3).

We note here that the case R &gt; 1 cannot occur. To see this, suppose that z = Reiϑ

is a non-polar singularity of F(z) of minimal distance R &gt; 1 to the origin and ϑ0 ∈ [0,2π). Then F(zkd) has a non-polar singularity at z = Rk−deiϑ

0

0k−d, and so by (3) it must be the case that the right-hand side of (3) has a non-polar singularity at z = Rk−deiϑ

0k−d. Since this cannot be contributed by the rational functions, there is some j0 ∈ {0,...,d − 1} such that F(zkj0) has a non-polar singularity at z = Rk−deiϑ

0k−d, which in turns implies that F(z) has a non-polar singularity at z = Rk−d+j0eiϑ

0k−d+j0. Since Rk−d+j0 &lt; R and R was chosen minimally we arrive at a contradiction. Thus it must be the case that R = 1.

Supposing that R = 1, we will show that F(z) has inﬁnitely many singularities on the unit circle. To this end suppose that F(z) has a non-polar singularity at z = eiϑ

with ϑ0 ∈ (0,2π]. Then F(zkd) has a non-polar singularity at z = eiϑ

0

0k−d, and so by (3) it must be the case that the right-hand side of (3) has a non-polar singularity at z = eiϑ

0k−d. Since this cannot be contributed by the rational functions, there is some j0 ∈ {0,...,d − 1} such that F(zkj0) has a non-polar singularity at z = eiϑ

0k−d, which in turns implies that F(z) has a non-polar singularity at z = eiϑ

0k−d+j0. Now set ϑ1 := ϑ0k−d+j

,

0

and repeat this process to construct an inﬁnite sequence of distinct non-polar singularities {eiϑ

}n≥0 of F(z) with the property that lim

n

eiϑ

= 1. (4)

n

n→∞

Thus if F(z) has ﬁnitely many singularities, it is meromorphic. Note also, we have shown that if F(z) has a non-polar singularity, then it has a non-polar singularity at z = 1, since the singularity set is closed and the polar singularities are isolated.

On the other hand, suppose that F(z) is meromorphic and for the sake of a contradiction, suppose that it has inﬁnitely many singularities. We may assume that there is a sequence of these singularities, say {Rneiϑ

}n≥0, which tend to inﬁnity in modulus, since if not there would be an accumulation point of singularities and that accumulation point would be a non-isolated singularity, which would contradict that F(z) is meromorphic. We will show that under these conditions the function F(z) has inﬁnitely many singularities in a bounded region. To this end, let L &gt; 1 be ﬁxed, but large enough so that all zeros of the polynomials a0(z),...,ad(z) have modulus strictly less than L. Let M ∈ N be such that M &gt; 1 and α = Reiϑ is a singularity of F(z) with LkMd ≤ R &lt; Lk(M+1)d and ϑ ∈ (0,2π]. Deﬁne the region

n

2π k(M−1)d

2d

S(M) := z ∈ C : |z| ∈ [L,Lk

],arg z ∈ 0,

.

Note that we have assumed without loss of generality that there are inﬁnitely many such M (and α) with the above constraints and so to prove this direction of the lemma it is enough to show that there is a singularity of F(z) in S(M) for such an M as this implies that there are inﬁnitely many singularities in the annulus |z| ∈ [L,Lk2d].

To this end, using (3) as above, since α = Reiϑ is a singularity of F(z), Rk−deiϑk−d is a singularity of F(zkd) and so for some j1 ∈ {0,...,d − 1}, Rk−d+j1eiϑk−d+j1 is a singularity of F(z). Continuing in this manner, we have that for some j1,...,jm ∈ {0,...,d − 1}, Rk−md+j1+···+jmeiϑk−md+j1+···+jm is a singularity of F(z) for each m. Now let n be such that nd − (j1 + ··· + jn) ∈ [(M − 1)d,Md); note that since md − (j1 + ··· + jm) grows at least by 1 and at most by d for each increment in m such an n exists in [M,Md]. Set

−nd+j1+···+jn. Since LkMd &lt; R &lt; Lk(M+1)d, we have

−nd+j1+···+jneiϑk

αM := Rk

(M+1)d−nd+j1+···+jn, and since nd − (j1 + ··· + jn) ∈ [(M − 1)d,Md), we thus have

−nd+j1+···+jn &lt; Lk

Md−nd+j1+···+jn &lt; Rk

Lk

(M+1)d−(M−1)d

2d

−nd+j1+···+jn &lt; Lk

= Lk

L &lt; Rk

. Thus |αM| ∈ [L,Lk2d]. Also,

ϑ knd−(j1+···+jn) ≤

2π k(M−1)d

0 &lt; arg αM =

.

Hence αM ∈ S(M). Since αM is a singularity, we obtain the result.

| |
|---|


- Lemma 6. Let k ≥ 2 be an integer and F(z) ∈ C[[z]] be a k-Mahler function. If F(z) is entire, then F(z) is a polynomial. Proof. Let k ≥ 2 be an integer and F(z) ∈ C[[z]] be an entire k-Mahler function satisfying


d

j

aj(z)F(zk

) = 0,

j=0

for aj(z) ∈ C[z] with a0(z)ad(z) = 0. As in the proof of Lemma 5, write

d−1

aj(z) ad(z)

d

j

F(zk

F(zk

) = −

). (5)

j=0

Pick L &gt; 1 such that all of the zeros of ad(z) are in the open disk B(0,L) of radius L centered at the origin. Notice that since the ai(z) are polynomials, there is an N &gt; 1 and a constant C &gt; 1 such that for |z| ≥ L, we have

max

0≤i≤d−1

ai(z) ad(z)

&lt; C|z|N; (6)

in particular, the value N = max0≤i≤d−1{deg ai(z),2} is suﬃcient. For ℓ ≥ 0 denote

ℓ

Mℓ := max |F(z)| : |z| = Lk

,

where L is as chosen above. Using (5), (6), and the Maximum Modulus Theorem, we have for j ≥ d that

j−d NMj−1 ≤ CdLNk

j

Mj ≤ d · C Lk

Mj−1. Thus recursively, we have for each n ≥ d that

n+1

Mn ≤ Md−1(Cd)nLNk

. But since L &gt; 1, this implies that there is some constant b &gt; 0 such that for n ≥ d we have Mn ≤ Lbk

n

. Now let m ≥ b + 2 be a natural number, ﬁx an α ∈ C and consider F(m−1)(α) =

- 1

- 2πi γ


F(z) (z − α)m

dz,

n

where γn is the circle of radius Lkn with n large enough so that α is inside the circle of radius Lkn/2 centered at the origin. Then for all z on γn we have that

Thus for n large enough, we have

- 1

- 2π


|F(m−1)(α)| ≤

· 2πLk

|z| 2

≤ |z − α|.

2mMn (Lkn)m

n

·

=

2mMn (Lkn)m−1

n(b−m+1).

≤ 2mLk

Recall that m ≥ b + 2 so that the above gives that

2m Lkn

|F(m−1)(α)| ≤

.

Since n can be taken arbitrarily large, we have that F(m−1)(α) = 0. But α ∈ C was arbitrary, and so F(m−1)(z) is identically zero; hence F(z) is a polynomial.

| |
|---|


Theorem 7. Let k ≥ 2 be an integer and F(z) ∈ C[[z]] be a k-Mahler function. If F(z) has only ﬁnitely many singularities, then F(z) is a rational function. Proof. Let k ≥ 2 be an integer and F(z) ∈ C[[z]] be a k-Mahler function satisfying

d

j

aj(z)F(zk

) = 0, (7)

j=0

for aj(z) ∈ C[z] with a0(z)ad(z) = 0. If F(z) has only ﬁnitely many singularities, then there is a non-zero polynomial q(z) ∈ C[z] such that q(z)F(z) is entire. For j ∈ {0,...,d − 1} set

1 q(zkj)

qj(z) :=

d

i

q(zk

) ∈ C[z].

i=0

Multiplying (7) by di=0 q(zki) ∈ C[z] we then have that

d

j

j

aj(z)qj(z)q(zk

)F(zk

) = 0,

j=0

where since q(z) is not identically zero we have that a0(z)q0(z)ad(z)qd(z) = 0. Hence q(z)F(z) is an entire k-Mahler function and thus, by the preceding lemma, a polynomial. This proves that F(z) is a rational function.

| |
|---|


- Proof of Theorem 1. A D-ﬁnite series has ﬁnitely many singularities; namely, if F(z) satisﬁes p0(z)F(z) + p1(z)F′(z) + ··· + pm(z)F(m)(z) = 0 then each singularity of F(z) is a zero of pm(z). An application of Theorem 7 provides the desired result.

| |
|---|


The following corollary is a result of Nishioka [9, Theorem 5.1.7]. Corollary 8 (Nishioka [9]). Let k ≥ 2 be an integer and F(z) ∈ C[[z]] be a k-Mahler function. If F(z) is algebraic, then F(z) is a rational function. Proof. An algebraic series is D-ﬁnite; see Stanley [11, Theorem 2.1].

| |
|---|


3 A P´olya-Carlson type result

- Proof of Theorem 2. Suppose that F(z) ∈ C[[z]] is k-Mahler and not rational. By the structure theorem, we have that F(z) has only polar singularities in the unit disk. Note that we have already shown that if F(z) is meromorphic, then it is a rational function, so we may suppose that there is some non-polar singularity of F(z). By Lemma 5 we have that there are inﬁnitely many non-polar singularities of F(z) on the unit circle.


Let S be the closure of the non-polar singularities of F(z) on the unit circle. We will show that S is the entire unit circle. Towards a contradiction, suppose there are points β,γ ∈ S with arg β &lt; arg γ such that the points on the small arc of the unit circle strictly between β and γ are not singularities of F(z).

Let

d

i

pi(z)F(zk

) = 0 (8)

i=0

be a non-trivial Mahler functional equation for F(z) which is minimal with respect to d, and deﬁne the vector space

i

C(z)F(zk

V :=

).

i≥0

It is quite easy to see that V has dimension d as a C(z)-vector space since d is minimal with respect to the relation (8). Indeed, suppose that

n

i

qi(z)F(zk

) ∈ V

i=0

with qn(z) = 0 and n ≥ d. Then multiplying by 1 and subtracting zero using (8), we have that

n

n−1

i

qi(z)F(zk

) =

i=0

i=0

1 pd(zkn−d)

+

n−1

=

i=0

n−1

∈

i=0

i

qi(z)F(zk

)

d

n−d

n

pd(zk

)qn(z)F(zk

) − qn(z)

i=0

d−1

1 pd(zkn−d)

i

qi(z)F(zk

) −

qn(z)

i=0

i

C(z)F(zk

).

n−d+i

n−d

pi(zk

)F(zk

)

n−d+i

n−d

pi(zk

)F(zk

)

Continuing in this manner shows that

n

i

qi(z)F(zk

) ∈

i=0

d−1

i

C(z)F(zk

).

i=0

Thus dimC(z) V ≤ d. Since d was chosen minimally so that (8) holds, we have that dimC(z) V = d.

Similarly, for all integers L &gt; 0, the C(z)-vector space

d−1

i+L

C(z)F(zk

)

i=0

is d-dimensional, and since it is a subspace of V it is equal to V .

Thus since F(z) ∈ V , there are then polynomials q0,L(z),..., qd,L(z) with q0,L(z) nonzero such that

d

i+L−1

qi,L(z)F(zk

q0,L(z)F(z) =

). (9)

i=1

Since S is the closure of the non-polar singularities, and polar singularities are isolated, we can pick a non-polar singularity α of F(z) as close as we wish to β. Pick such an α and an L &gt; 0 big enough so that αωj is in the arc between β and γ for j = 1,... ,d + 1 where ω := e2πi/kL. Notice that q0,L(z)F(z) has a non-polar singularity at z = α since q0,L(z) is nonzero.

Deﬁne

W := (s1(z),...,sd(z)) ∈ C(z)d :

d

i+L−1

si(z)F(zk

i=1

) has at most a polar singularity at z = α .

Note that W is a C(z)-vector space. Then sending z  → ωjz in (9) for j = 1,...,d + 1, we have

d

i+L−1

q0,L(ωjz)F(ωjz) =

qi,L(ωjz)F((ωjz)k

). (10)

i=1

By construction, the left-hand side of (10) has no non-polar singularity at z = α. Since ω is a kLth root of unity, F((ωjz)ki+L−1) = F(zki+L−1) for all j and all i ≥ 1, and thus

uj(z) := q1,L(ωjz),...,qd,L(ωjz) ∈ W for j = 1,...,d + 1. Since dimC(z) W &lt; d + 1, there is some t ∈ {1,...,d + 1} such that

ut(z) = g1(z)u1(z) + ··· + gt−1(z)ut−1(z). In other words, we have that

qi,L(ωtz) = g1(z)qi,L(ωz) + ··· + gt−1(z)qi,L(ωt−1z) (11) for each i = 1,...,d.

Replacing z with ωz, using (11) gives that ut+1(z) := q1,L(ωt+1z),...,qd,L(ωt+1z) ∈ W. Continuing, we get that q1,L(ωkLz),...,qd,L(ωkLz) ∈ W. Since ωkL = 1, we have that (q1,L(z),...,qd,L(z)) ∈ W,

and thus (9) gives that q0,L(z)F(z) is non-singular at z = α, a contradiction. This proves the theorem.

| |
|---|


## 4 Acknowledgements

We thank Jean-Paul B´ezivin for pointing out his paper to us and the referee for a careful reading. The research of J. P. Bell was supported by NSERC grant 31-611456 and the research of M. Coons was supported in part by a Fields-Ontario Fellowship and NSERC.

## References

- [1] J.-P. Allouche and J. O. Shallit, The ring of k-regular sequences, Theoret. Comput. Sci. 98 (1992), 163–197.
- [2] P.-G. Becker, k-regular power series and Mahler-type functional equations, J. Number Theory 49 (1994), 269–286.
- [3] J.-P. B´ezivin, Sur une classe d’equations fonctionnelles non lin´eaires, Funkcialaj Ekvacioj 37 (1994), 263–271.
- [4] P. Dumas, Re´currences Mahle´riennes, Suites Automatiques, Etudes´ Asymptotiques, Institut National de Recherche en Informatique et en Automatique (INRIA), Rocquencourt, 1993, Th`ese, Universit´e de Bordeaux I, Talence, 1993.
- [5] J. H. Loxton and A. J. van der Poorten, Arithmetic properties of automata: regular sequences, J. Reine Angew. Math. 392 (1988), 57–69.
- [6] K. Mahler, Arithmetische Eigenschaften der L¨osungen einer Klasse von Funktionalgleichungen, Math. Ann. 101 (1929), 342–366.
- [7] K. Mahler, Arithmetische Eigenschaften einer Klasse transzendental-transzendenter Funktionen, Math. Z. 32 (1930), 545–585.
- [8] K. Mahler, Uber¨ das Verschwinden von Potenzreihen mehrerer Vera¨nderlichen in speziellen Punktfolgen, Math. Ann. 103 (1930), 573–587.
- [9] Ku. Nishioka, Mahler Functions and Transcendence, Lecture Notes in Mathematics, Vol. 1631, Springer-Verlag, 1996.
- [10] B. Rand´e, Equations´ Fonctionnelles de Mahler et Applications aux Suites p-re´gulie`res, Institut National de Recherche en Informatique et en Automatique (INRIA), Rocquencourt, 1992, Th`ese, Universit´e de Bordeaux I, Talence, 1992.
- [11] R. P. Stanley, Diﬀerentiably ﬁnite power series, European J. Combin. 1 (1980), 175–188.


2010 Mathematics Subject Classiﬁcation: Primary 30D05 Secondary 11B37, 05A15. Keywords: Mahler function, ﬁnite automata, k-regular sequence.

(Concerned with sequence A010060.)

Received July 3 2012; revised version received October 2 2012. Published in Journal of Integer Sequences, March 2 2013.

Return to Journal of Integer Sequences home page.

