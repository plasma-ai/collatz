1 Journal of Integer Sequences, Vol. 16 (2013),
2
3 Article 13.2.10
|     | 47                      | 6          |                   |      |           |     |
| --- | ----------------------- | ---------- | ----------------- | ---- | --------- | --- |
|     | 23                      | 11         |                   |      |           |     |
| The | Rational-Transcendental |            |                   |      | Dichotomy | of  |
|     |                         | Mahler     | Functions         |      |           |     |
|     |                         |            | Jason P.          | Bell |           |     |
|     |                         | Department | of Mathematics    |      |           |     |
|     |                         | Simon      | Fraser University |      |           |     |
|     |                         |            | Burnaby,          | BC   |           |     |
Canada
jpb@math.sfu.ca
|     |        |                 | Michael Coons |           |          |     |
| --- | ------ | --------------- | ------------- | --------- | -------- | --- |
|     | School | of Mathematical | and           | Physical  | Sciences |     |
|     |        | The University  | of            | Newcastle |          |     |
|     |        |                 | Callaghan,    | NSW       |          |     |
Australia
Michael.Coons@newcastle.edu.au
Eric Rowland
LaCIM
|     |     | Universit´e | du Qu´ebec | `a Montr´eal |     |     |
| --- | --- | ----------- | ---------- | ------------ | --- | --- |
|     |     |             | Montr´eal, | QC           |     |     |
Canada
rowland@lacim.ca
|     | To Jean-Paul | Allouche | on his (2+3+1+9+5)·3-th |     | birthday. |     |
| --- | ------------ | -------- | ----------------------- | --- | --------- | --- |
Abstract
In this paper, we give a new proof of a result due to B´ezivin that a D-finite
Mahler function is necessarily rational. This also gives a new proof of the rational-
transcendental dichotomy of Mahler functions due to Nishioka. Using our method of
1

proof, we also provide a new proof of a P´olya-Carlson type result for Mahler functions
due to Rand´e; that is, a Mahler function which is meromorphic in the unit disk is
either rational or has the unit circle as a natural boundary.
1 Introduction
The Thue-Morse sequence {t(n)} over the alphabet {−1,1} is given by t(n) = (−1)s(n)
n≥0
where s(n) is the number of 1s in the base 2 expansion of the number n. Using this definition
it is immediate that the sequence {t(n)} is 2-automatic. That is, there is a deterministic
n≥0
finite automaton that takes the base 2 expansion of n as input and outputs the value t(n)
(see Figure 1); the definition of an automatic sequence will be discussed in more detail below.
0 1 0
☛
❘ ✙
✲✬
1
✩ ✬
−1
✩
1 ✯
Figure 1: The generat✫ing 2-au✪tomaton✫of the T✪hue-Morse sequence.
ItisalsoimmediateusingthedefinitionthattheThue-Morsesequenceistheuniquesequence
given by t(0) = 1, t(2n) = t(n) and t(2n+1) = −t(n). Thus, writing the generating power
series for t(n) as T(z) = t(n)zn, we have that T(z) satisfies the functional equation
n≥0
P (1−z)T(z2) = T(z).
The Thue-Morse number is the evaluation of the generating power series for {t(n)} at
n≥0
z = 1/2; that is, the number T(1/2) = t(n)2−n. Due to the nature of the construction
n≥0
of the Thue-Morse sequence and the functional equation satisfied by its generating power
P
series, the Thue-Morse number and those numbers with similar attributes are a natural
class of numbers to consider from the perspectives of transcendental number theory and
Diophantine approximation.
Focusing on the functional equation aspect, in the late 1920s and early 1930s, Mahler
[6, 7, 8] showed that if F(z) ∈ Q[[z]] satisfies
a(z)F(zk) = b(z)F(z) (1)
forsomea(z),b(z) ∈ Q[z]andF(z)istranscendentaloverQ(z), thenforallbutfinitelymany
algebraic points α in radius of convergence of F(z), F(α) is transcendental over Q. One of
the main goals of Mahler’s above-cited work was to provide a proof of the transcendence
of the Thue-Morse number, a goal which Mahler accomplished [6]. Extensions of Mahler’s
work in this area have been, and are still, a vital area of research in number theory under the
heading Mahler’s method. In this paper, we are concerned with the following generalization
of (1).
2

Let k ≥ 2 be a positive integer. We say that a function F(z) ∈ C[[z]] is k-Mahler
(or sometimes just Mahler) provided there exist a non-negative integer d and polynomials
C[z]
| a (z),...,a | (z) ∈ | with        | a (z)a | (z) 6= 0       | such that |          |        |     |
| ----------- | ----- | ----------- | ------ | -------------- | --------- | -------- | ------ | --- |
| 0           | d     |             | 0      | d              |           |          |        |     |
|             |       | a (z)F(z)+a |        | (z)F(zk)+···+a |           | (z)F(zkd | ) = 0. | (2) |
|             |       | 0           |        | 1              |           | d        |        |     |
The functional equation in (2) is called a Mahler-type functional equation. Loxton and van
der Poorten [5] claimed an analogue of Mahler’s above-mentioned result for functions F(z) ∈
Z[[z]]
satisfying (2), although their proof is not complete [2, remark following Corollary 2].
One may also wish to possibly avoid the functional equation approach and focus on
generalizing theautomatic aspect inspired by theThue-Morsesequence. While thedefinition
of automaticity based on computability by finite state automata is useful in a computational
setting, we will use an equivalent and combinatorial (or sequential) definition which is more
suitably generalized in a mathematical context. Let f := {f(n)} be a sequence with
n≥0
| values | in a ring R. | We define | the        | k-kernel | of f to be  | the set |     |     |
| ------ | ------------ | --------- | ---------- | -------- | ----------- | ------- | --- | --- |
|        |              |           | {f(kln+r)} |          |             |         | kl  |     |
|        |              |           |            |          | : l ≥ 0 and | 0 ≤ r < | .   |     |
n≥0
|     |     | n   |     |     |     |     | o   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
Given k ≥ 2, we say a sequence f is k-automatic if and only if the k-kernel of f is finite. Note
that by the definition, an automatic sequence can only take on a finite number of values.
To expand the notion of automatic sequences to sequences which can have values from an
infinite set, we take the following definition from Allouche and Shallit [1]. We say that a
sequence f taking values in a Z-module R is a k-regular sequence (or just k-regular) provided
there exist a finite number of sequences over R, say {f ,...,f }, with the property that
|     |     |     |     |     |     | 1   | m   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
every sequence in the k-kernel of f is a Z-linear combination of the f ; that is, f is k-regular
i
provided the k-kernel of f is contained in a finitely generated Z-module. We say that the
series f(n)zn is k-regular (resp. k-automatic) when f is k-regular (resp. k-automatic).
n≥0
Note that with these definitions in mind, it is easy to see that any k-automatic function is
P
also k-regular.
While the generalizations put forth in the preceding two paragraphs seem to branch into
unrelated territories, they are in fact closely related. Indeed, in 1994 Becker [2] showed that
a k-regular series is k-Mahler; this was previously known for k-automatic series [5]. Thus to
consider questions of transcendence of regular or automatic numbers, it may be enough to fo-
cusonMahler’smethod. IntheapplicationofMahler’smethod, asintheapproachofLoxton
and van der Poorten [5], one must have in hand a transcendence result for the series F(z).
Fortunately, Nishioka [9, Theorem 5.1.7] established a rational-transcendental dichotomy
for solutions of certain systems of functional equations; in particular, a k-Mahler function
F(z) ∈ C[[z]] is either rational or transcendental. Also in 1994, B´ezivin [3, Th´eor`eme 1-3]
provided an extension of the special case of Nishioka’s theorem to differentiably finite power
|     |     |     |     |     | differentiably | finite | D-finite) |     |
| --- | --- | --- | --- | --- | -------------- | ------ | --------- | --- |
series. Recall that a function is said to be (or if it satisfies a
homogeneous linear differential equation with polynomial coefficients [11].
Theorem 1 [3]). Let be an integer and C[[z]] be a k-Mahler function.
|         | (B´ezivin    |           | k   | ≥ 2        |           | F(z) ∈ |     |     |
| ------- | ------------ | --------- | --- | ---------- | --------- | ------ | --- | --- |
| If F(z) | is D-finite, | then F(z) | is  | a rational | function. |        |     |     |
Rand´e in his doctoral thesis [10] proved a Po´lya-Carlson type theorem for Mahler func-
tions. Unfortunately, Rand´e’s result has not appeared in the literature.
3

Theorem 2 (Rand´e [10]). Let k ≥ 2 be an integer and F(z) ∈ C[[z]] be a k-Mahler function.
Then F(z) is a rational function or it has the unit circle as a natural boundary.
In this paper, we provide new proofs of the theorems of B´ezivin and Rand´e. These
theorems appear here in English for the first time. We note that the main ingredient of our
proofs of Theorems 1 and 2 is that a meromorphic k-Mahler function is necessarily rational.
| 2   | Rational-transcendental |     |                 |             | dichotomy |      |     |
| --- | ----------------------- | --- | --------------- | ----------- | --------- | ---- | --- |
| We  | use the following       |     | result of Dumas | [4, Theorem |           | 31]. |     |
Theorem 3 (Structure Theorem of Dumas [4]). A k-Mahler function is the quotient of a
series and an infinite product which are k-regular and analytic in the unit disk. That is, if
| F(z) | is the solution | of  | the Mahler | functional     | equation |          |     |
| ---- | --------------- | --- | ---------- | -------------- | -------- | -------- | --- |
|      |                 |     |            | (z)F(zk)+···+a |          | (z)F(zkd |     |
a (z)F(z)+a ) = 0,
|     |     |     | 0   | 1   |     | d   |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
where 0, the are polynomials, then there exists a k-regular series
|     | a 0 (z)a d | (z) 6= | a i (z) |     |     |     | H(z) |
| --- | ---------- | ------ | ------- | --- | --- | --- | ---- |
such that
H(z)
|     |     |     |     | F(z) = |     | ,   |     |
| --- | --- | --- | --- | ------ | --- | --- | --- |
Γ(zkj)
j≥0
| where | a (z) = | ρzδ0Γ(z), | with ρ | 6= 0 and Γ(0Q) | = 1. |     |     |
| ----- | ------- | --------- | ------ | -------------- | ---- | --- | --- |
0
Dumas’ theorem yieldsthefollowing immediatecorollary, which wenotehereasalemma.
We denote the open ball of radius r > 0 centered at the origin by B(0,r).
Lemma 4. Let k ≥ 2 be an integer and let F(z) ∈ C[[z]] be a k-Mahler function. Then F(z)
| has | a positive | radius | of convergence. |     |     |     |     |
| --- | ---------- | ------ | --------------- | --- | --- | --- | --- |
Proof. Let k ≥ 2 be an integer and F(z) ∈ C[[z]] be a k-Mahler function satisfying, say,
d
(z)F(zkj
|     |     |     |     | a j | )   | = 0, |     |
| --- | --- | --- | --- | --- | --- | ---- | --- |
j=0
X
for a (z) ∈ C[z] with a (z)a (z) 6= 0. Noting that a k-regular series is analytic in the unit
|     | j   |     | 0 d |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
disk (see Allouche and Shallit [1, Theorem 2.10]), Theorem 3 gives that F(z) converges in
B(0,r), where r ∈ (0,1) is the minimal distance from 0 to a nonzero root of a (z)(z−1).
0
Lemma 5. Let k ≥ 2 be an integer and let F(z) ∈ C[[z]] be a k-Mahler function. The
function F(z) is meromorphic if and only if it has finitely many singularities. Moreover,
if F(z) is not meromorphic then it has infinitely many non-polar singularities on the unit
circle.
Proof. Let k ≥ 2 be an integer and F(z) ∈ C[[z]] be a k-Mahler function satisfying, say,
d
|     |     |     |     | a (z)F(zkj | )   | = 0, |     |
| --- | --- | --- | --- | ---------- | --- | ---- | --- |
j
j=0
X
4

| for a (z) | ∈ C[z] | with | a (z)a | (z) 6= | 0. Write |     |     |     |     |
| --------- | ------ | ---- | ------ | ------ | -------- | --- | --- | --- | --- |
| j         |        |      | 0      | d      |          |     |     |     |     |
d−1
a (z)
|     |     |     |     | F(zkd | ) = − | j   | F(zkj ). |     | (3) |
| --- | --- | --- | --- | ----- | ----- | --- | -------- | --- | --- |
a (z)
d
X j=0
Suppose that F(z) is not meromorphic on the plane, and let α = Reiϑ be a non-polar
singularity of F(z) with R ≥ 1 minimal and ϑ ∈ [0,2π); note that such a minimal singularity
exists since the singularity set is closed and F(z) has only polar singularities in the unit circle
| (see Theorem |     | 3). |     |     |     |     |     |     |     |
| ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Reiϑ0
We note here that the case R > 1 cannot occur. To see this, suppose that z = is
a non-polar singularity of F(z) of minimal distance R > 1 to the origin and ϑ 0 ∈ [0,2π).
Then F(zkd) has a non-polar singularity at z = Rk−deiϑ0k−d, and so by (3) it must be the
Rk−deiϑ0k−d.
case that the right-hand side of (3) has a non-polar singularity at z = Since
this cannot be contributed by the rational functions, there is some j ∈ {0,...,d−1} such
0
| F(zkj0) |     |     |     |     |     | Rk−deiϑ0k−d, |     |     |     |
| ------- | --- | --- | --- | --- | --- | ------------ | --- | --- | --- |
that has a non-polar singularity at z = which in turns implies that F(z)
|     |     |     |     |     | Rk−d+j0eiϑ0k−d+j0. |     | Rk−d+j0 |     |     |
| --- | --- | --- | --- | --- | ------------------ | --- | ------- | --- | --- |
has a non-polar singularity at z = Since < R and R was chosen
minimally we arrive at a contradiction. Thus it must be the case that R = 1.
Supposing that R = 1, we will show that F(z) has infinitely many singularities on the
eiϑ0
unit circle. To this end suppose that F(z) has a non-polar singularity at z = with
|     |     | F(zkd) |     |     |     |     | eiϑ0k−d, |     |     |
| --- | --- | ------ | --- | --- | --- | --- | -------- | --- | --- |
ϑ 0 ∈ (0,2π]. Then has a non-polar singularity at z = and so by (3) it must
be the case that the right-hand side of (3) has a non-polar singularity at z = eiϑ0k−d. Since
this cannot be contributed by the rational functions, there is some j ∈ {0,...,d−1} such
0
eiϑ0k−d,
that F(zkj0) has a non-polar singularity at z = which in turns implies that F(z) has
eiϑ0k−d+j0.
| a non-polar | singularity |     | at  | z = | Now    | set     |     |     |     |
| ----------- | ----------- | --- | --- | --- | ------ | ------- | --- | --- | --- |
|             |             |     |     |     | ϑ := ϑ | k−d+j0, |     |     |     |
|             |             |     |     |     | 1      | 0       |     |     |     |
and repeat this process to construct an infinite sequence of distinct non-polar singularities
| {eiϑn} | of F(z) | with | the | property | that |     |     |     |     |
| ------ | ------- | ---- | --- | -------- | ---- | --- | --- | --- | --- |
n≥0
|     |     |     |     |     | eiϑn | 1.  |     |     |     |
| --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- |
|     |     |     |     |     | lim  | =   |     |     | (4) |
n→∞
Thus if F(z) has finitely many singularities, it is meromorphic. Note also, we have shown
that if F(z) has a non-polar singularity, then it has a non-polar singularity at z = 1, since
the singularity set is closed and the polar singularities are isolated.
On the other hand, suppose that F(z) is meromorphic and for the sake of a contradiction,
suppose that it has infinitely many singularities. We may assume that there is a sequence
of these singularities, say {R eiϑn} , which tend to infinity in modulus, since if not there
|     |     |     |     | n   | n≥0 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
would be an accumulation point of singularities and that accumulation point would be a
non-isolated singularity, which would contradict that F(z) is meromorphic. We will show
that under these conditions the function F(z) has infinitely many singularities in a bounded
region. To this end, let L > 1 be fixed, but large enough so that all zeros of the polynomials
a (z),...,a (z) have modulus strictly less than L. Let M ∈ N be such that M > 1 and
| 0   | d   |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
α = Reiϑ is a singularity of F(z) with LkMd ≤ R < Lk(M+1)d and ϑ ∈ (0,2π]. Define the
region
2π
|     |     | S(M) | :=  | z ∈ | C : |z| ∈ [L,Lk2d | ],argz | ∈ 0, | .   |     |
| --- | --- | ---- | --- | --- | ----------------- | ------ | ---- | --- | --- |
k(M−1)d
|     |     |     |     | (cid:26) |     |     | (cid:18) | (cid:21)(cid:27) |     |
| --- | --- | --- | --- | -------- | --- | --- | -------- | ---------------- | --- |
5

Note that we have assumed without loss of generality that there are infinitely many such M
(and α) with the above constraints and so to prove this direction of the lemma it is enough
to show that there is a singularity of F(z) in S(M) for such an M as this implies that there
| are | infinitely | many | singularities |     | in  | the | annulus | |z| | ∈ [L,Lk2d]. |     |     |     |
| --- | ---------- | ---- | ------------- | --- | --- | --- | ------- | --- | ----------- | --- | --- | --- |
To this end, using (3) as above, since α = Reiϑ is a singularity of F(z), Rk−deiϑk−d is
Rk−d+j1eiϑk−d+j1
a singularity of F(zkd) and so for some j ∈ {0,...,d−1}, is a singularity
1
of F(z). Continuing in this manner, we have that for some j ,...,j ∈ {0,...,d − 1},
|     |     |     |     |     |     |     |     |     |     | 1   | m   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Rk−md+j1+···+jmeiϑk−md+j1+···+jm
|     |     |     |     |     | is a | singularity |     | of F(z) | for | each m. Now | let n be | such that |
| --- | --- | --- | --- | --- | ---- | ----------- | --- | ------- | --- | ----------- | -------- | --------- |
nd−(j +···+j ) ∈ [(M −1)d,Md); note that since md−(j +···+j ) grows at least by
|     | 1   |     | n   |     |     |     |     |     |     | 1   | m   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1 and at most by d for each increment in m such an n exists in [M,Md]. Set
Rk−nd+j1+···+jneiϑk−nd+j1+···+jn.
|     |     |     |     |     | α := |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- |
M
| Since | LkMd  | < R   | < Lk(M+1)d,       |     | we have         |                 |                 |     |                        |          |     |     |
| ----- | ----- | ----- | ----------------- | --- | --------------- | --------------- | --------------- | --- | ---------------------- | -------- | --- | --- |
|       |       |       | LkMd−nd+j1+···+jn |     |                 | Rk−nd+j1+···+jn |                 |     | Lk(M+1)d−nd+j1+···+jn, |          |     |     |
|       |       |       |                   |     |                 | <               |                 |     | <                      |          |     |     |
| and   | since | nd−(j | +···+j            |     | ) ∈ [(M         | −1)d,Md),       |                 | we  | thus                   | have     |     |     |
|       |       |       | 1                 |     | n               |                 |                 |     |                        |          |     |     |
|       |       |       |                   |     | Rk−nd+j1+···+jn |                 | Lk(M+1)d−(M−1)d |     |                        |          |     |     |
|       |       |       |                   | L   | <               |                 | <               |     |                        | = Lk2d . |     |     |
[L,Lk2d].
| Thus | |α  | | ∈ |     | Also, |     |     |     |     |     |     |     |     |
| ---- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
M
|     |     |     |     |     |          |     |                 | ϑ   |     | 2π      |     |     |
| --- | --- | --- | --- | --- | -------- | --- | --------------- | --- | --- | ------- | --- | --- |
|     |     |     |     |     | 0 < argα | =   |                 |     | ≤   | .       |     |     |
|     |     |     |     |     |          | M   | knd−(j1+···+jn) |     |     | k(M−1)d |     |     |
Hence α ∈ S(M). Since α is a singularity, we obtain the result.
|     | M   |     |     |     | M   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Lemma 6. Let be an integer and C[[z]] be a k-Mahler function. If is
|         |      |      | k ≥  | 2           |     |     | F(z) | ∈   |     |     |     | F(z) |
| ------- | ---- | ---- | ---- | ----------- | --- | --- | ---- | --- | --- | --- | --- | ---- |
| entire, | then | F(z) | is a | polynomial. |     |     |      |     |     |     |     |      |
Proof. Let k ≥ 2 be an integer and F(z) ∈ C[[z]] be an entire k-Mahler function satisfying
d
(z)F(zkj
|     |     |     |     |     |     |     | a   | )   | = 0, |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- |
j
j=0
X
for a (z) ∈ C[z] with a (z)a (z) 6= 0. As in the proof of Lemma 5, write
|     | j   |     |     | 0   | d   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
d−1
a (z)
|     |     |     |     |     | F(zkd |     |     | j   | F(zkj |     |     |     |
| --- | --- | --- | --- | --- | ----- | --- | --- | --- | ----- | --- | --- | --- |
|     |     |     |     |     |       | ) = | −   |     |       | ).  |     | (5) |
a (z)
d
j=0
X
Pick L > 1 such that all of the zeros of a (z) are in the open disk B(0,L) of radius L
d
centered at the origin. Notice that since the a (z) are polynomials, there is an N > 1 and a
i
| constant |     | C > 1 | such | that | for |z| ≥ | L, we | have |     |     |     |     |     |
| -------- | --- | ----- | ---- | ---- | --------- | ----- | ---- | --- | --- | --- | --- | --- |
a (z)
|     |     |     |     |     | max     |     | i     |     | < C|z|N; |     |     | (6) |
| --- | --- | --- | --- | --- | ------- | --- | ----- | --- | -------- | --- | --- | --- |
|     |     |     |     |     | 0≤i≤d−1 |     | a (z) |     |          |     |     |     |
d
|     |     |     |     |     |     |     | (cid:26)(cid:12) | (cid:12)(cid:27) |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---------------- | ---------------- | --- | --- | --- | --- |
|     |     |     |     |     |     |     | (cid:12)         | (cid:12)         |     |     |     |     |
|     |     |     |     |     |     |     | (cid:12)         | (cid:12)         |     |     |     |     |
|     |     |     |     |     |     |     | (cid:12) 6       | (cid:12)         |     |     |     |     |

| in particular, |       |            | the value | N   | = max |         | {dega |     | (z),2} | is sufficient. |     |     |
| -------------- | ----- | ---------- | --------- | --- | ----- | ------- | ----- | --- | ------ | -------------- | --- | --- |
|                |       |            |           |     |       | 0≤i≤d−1 |       |     | i      |                |     |     |
|                | For ℓ | ≥ 0 denote |           |     |       |         |       |     |        |                |     |     |
Lkℓ
|     |     |     |     |     | M   | :=  | max | |F(z)| | : |z| | =   | ,   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | ----- | --- | --- | --- |
ℓ
|     |     |     |     |     |     |     |     | n   |     |     | o   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
where L is as chosen above. Using (5), (6), and the Maximum Modulus Theorem, we have
| for  | j ≥ d        | that |     |      |          |           |       |             |     |        |     |     |
| ---- | ------------ | ---- | --- | ---- | -------- | --------- | ----- | ----------- | --- | ------ | --- | --- |
|      |              |      |     |      |          |           | Lkj−d | N           |     | CdLNkj |     |     |
|      |              |      |     |      | M ≤      | d·C       |       | M           | ≤   |        | M . |     |
|      |              |      |     |      | j        |           |       |             | j−1 |        | j−1 |     |
| Thus | recursively, |      | we  | have | for each | n(cid:0)≥ | d     | t(cid:1)hat |     |        |     |     |
|      |              |      |     |      |          | M         | ≤ M   | (Cd)nLNkn+1 |     | .      |     |     |
|      |              |      |     |      |          | n         |       | d−1         |     |        |     |     |
But since L > 1, this implies that there is some constant b > 0 such that for n ≥ d we have
Lbkn
|     |     |     |     |     |     |     | M   | ≤   | .   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
n
Now let m ≥ b+2 be a natural number, fix an α ∈ C and consider
|     |     |     |     |     |     |     |     | 1   |     | F(z) |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- |
F(m−1)(α)
|     |     |     |     |     |     |     | =   |     |     |      | dz, |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- |
|     |     |     |     |     |     |     |     | 2πi | (z  | −α)m |     |     |
Zγn
Lkn
where γ is the circle of radius with n large enough so that α is inside the circle of radius
n
Lkn/2
|     | centered |     | at the | origin. | Then |     | for all | z on | γ n we | have | that |     |
| --- | -------- | --- | ------ | ------- | ---- | --- | ------- | ---- | ------ | ---- | ---- | --- |
|z|
|     |     |     |     |     |     |     |     | ≤ |z | −α|. |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | ---- | --- | --- | --- |
2
| Thus | for | n large | enough, |     | we have |     |     |     |     |     |     |     |
| ---- | --- | ------- | ------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
|      |     |         |         |     |         |     |     | 2mM |     | 2mM |     |     |
1
|        |      |     | |F(m−1)(α)| |     | ≤        | ·2πLkn | ·   |        | n =      | n   | ≤ 2mLkn(b−m+1). |     |
| ------ | ---- | --- | ----------- | --- | -------- | ------ | --- | ------ | -------- | --- | --------------- | --- |
|        |      |     |             |     | 2π       |        |     | (Lkn)m | (Lkn)m−1 |     |                 |     |
| Recall | that | m   | ≥ b+2       | so  | that the | above  |     | gives  | that     |     |                 |     |
2m
|     |     |     |     |     |     |     | |F(m−1)(α)| |     | ≤   | .   |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----------- | --- | --- | --- | --- | --- |
Lkn
Since n can be taken arbitrarily large, we have that F(m−1)(α) = 0. But α ∈ C was arbitrary,
| and | so F(m−1)(z) |     | is  | identically |     | zero; | hence | F(z) | is a | polynomial. |     |     |
| --- | ------------ | --- | --- | ----------- | --- | ----- | ----- | ---- | ---- | ----------- | --- | --- |
Theorem 7. Let k ≥ 2 be an integer and F(z) ∈ C[[z]] be a k-Mahler function. If F(z) has
| only | finitely | many |     | singularities, |     | then | F(z) | is a | rational | function. |     |     |
| ---- | -------- | ---- | --- | -------------- | --- | ---- | ---- | ---- | -------- | --------- | --- | --- |
Proof. Let k ≥ 2 be an integer and F(z) ∈ C[[z]] be a k-Mahler function satisfying
d
|     |     |     |     |     |     |     | a   | (z)F(zkj | ) = | 0,  |     | (7) |
| --- | --- | --- | --- | --- | --- | --- | --- | -------- | --- | --- | --- | --- |
j
j=0
X
7

for a (z) ∈ C[z] with a (z)a (z) 6= 0. If F(z) has only finitely many singularities, then there
| j   |     |     | 0   | d   |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
is a non-zero polynomial q(z) ∈ C[z] such that q(z)F(z) is entire. For j ∈ {0,...,d−1} set
d
1
|     |     |     |     | q   | (z) := |     |     | q(zki ) | ∈ C[z]. |     |     |     |
| --- | --- | --- | --- | --- | ------ | --- | --- | ------- | ------- | --- | --- | --- |
j
q(zkj)
Y i=0
q(zki)
| Multiplying | (7) | by  | d   | ∈   | C[z] | we then | have | that |     |     |     |     |
| ----------- | --- | --- | --- | --- | ---- | ------- | ---- | ---- | --- | --- | --- | --- |
i=0
|     |     |     | Q   |     | d      |          |     |        |        |     |     |     |
| --- | --- | --- | --- | --- | ------ | -------- | --- | ------ | ------ | --- | --- | --- |
|     |     |     |     |     |        | (z)q(zkj |     | )F(zkj |        |     |     |     |
|     |     |     |     |     | a (z)q |          |     |        | ) = 0, |     |     |     |
|     |     |     |     |     | j      | j        |     |        |        |     |     |     |
j=0
X
wheresinceq(z)isnotidenticallyzerowehavethata (z)q (z)a (z)q (z) 6= 0.Henceq(z)F(z)
|     |     |     |     |     |     |     |     | 0   | 0 d d |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- |
is an entire k-Mahler function and thus, by the preceding lemma, a polynomial. This proves
| that F(z) | is a | rational | function. |     |     |     |     |     |     |     |     |     |
| --------- | ---- | -------- | --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Proof of Theorem 1. AD-finiteserieshasfinitelymanysingularities; namely, ifF(z)satisfies
|             |                | (z)F′(z)+···+p |            |     | (z)F(m)(z) |          |     |         |                  |         |      |         |
| ----------- | -------------- | -------------- | ---------- | --- | ---------- | -------- | --- | ------- | ---------------- | ------- | ---- | ------- |
| p (z)F(z)+p |                |                |            |     |            |          | =   | 0 then  | each singularity | of F(z) | is a | zero of |
| 0           | 1              |                |            |     | m          |          |     |         |                  |         |      |         |
| p (z).      | An application |                | of Theorem |     | 7          | provides | the | desired | result.          |         |      |         |
m
| The | following | corollary |     | is a | result | of Nishioka |     | [9, Theorem | 5.1.7]. |     |     |     |
| --- | --------- | --------- | --- | ---- | ------ | ----------- | --- | ----------- | ------- | --- | --- | --- |
Corollary 8 (Nishioka [9]). Let k ≥ 2 be an integer and F(z) ∈ C[[z]] be a k-Mahler
| function. | If F(z) | is  | algebraic, | then | F(z) | is  | a rational |     | function. |     |     |     |
| --------- | ------- | --- | ---------- | ---- | ---- | --- | ---------- | --- | --------- | --- | --- | --- |
Proof. An algebraic series is D-finite; see Stanley [11, Theorem 2.1].
| 3 A | P´olya-Carlson |     |     |     | type |     | result |     |     |     |     |     |
| --- | -------------- | --- | --- | --- | ---- | --- | ------ | --- | --- | --- | --- | --- |
Proof of Theorem 2. Suppose that F(z) ∈ C[[z]] is k-Mahler and not rational. By the struc-
ture theorem, we have that F(z) has only polar singularities in the unit disk. Note that we
have already shown that if F(z) is meromorphic, then it is a rational function, so we may
suppose that there is some non-polar singularity of F(z). By Lemma 5 we have that there
are infinitely many non-polar singularities of F(z) on the unit circle.
Let S be the closure of the non-polar singularities of F(z) on the unit circle. We will show
that S is the entire unit circle. Towards a contradiction, suppose there are points β,γ ∈ S
with argβ < argγ such that the points on the small arc of the unit circle strictly between β
| and γ | are not | singularities |     | of F(z). |     |     |     |     |     |     |     |     |
| ----- | ------- | ------------- | --- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
Let
d
(z)F(zki
|     |     |     |     |     |     | p   |     | ) = | 0   |     |     | (8) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
i
i=0
X
be a non-trivial Mahler functional equation for F(z) which is minimal with respect to d, and
| define | the vector | space |     |     |     |     |     |     |     |     |     |     |
| ------ | ---------- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
C(z)F(zki
|     |     |     |     |     | V   | :=  |     |     | ).  |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
i≥0
X
8

It is quite easy to see that V has dimension d as a C(z)-vector space since d is minimal
| with respect |     | to the | relation | (8). | Indeed, |     | suppose | that |     |     |     |     |
| ------------ | --- | ------ | -------- | ---- | ------- | --- | ------- | ---- | --- | --- | --- | --- |
n
(z)F(zki
|     |     |     |     |     |     |     | q   | )   | ∈ V |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
i
i=0
X
with q (z) 6= 0 and n ≥ d. Then multiplying by 1 and subtracting zero using (8), we have
n
that
n−1
n
|     |     | (z)F(zki |         |     | (z)F(zki |     |          |     |     |                   |     |     |
| --- | --- | -------- | ------- | --- | -------- | --- | -------- | --- | --- | ----------------- | --- | --- |
|     | q   |          | ) =     | q   |          | )   |          |     |     |                   |     |     |
|     | i   |          |         |     | i        |     |          |     |     |                   |     |     |
|     | i=0 |          |         | i=0 |          |     |          |     |     |                   |     |     |
|     | X   |          |         | X   |          |     |          |     |     |                   |     |     |
|     |     |          | 1       |     |          |     |          |     |     | d                 |     |     |
|     |     |          |         |     | (zkn−d   |     | (z)F(zkn |     |     | (zkn−d )F(zkn−d+i |     |     |
|     |     | +        |         |     | p        | )q  |          | )−q | (z) | p                 | )   |     |
|     |     |          | (zkn−d) |     | d        |     | n        |     | n   | i                 |     |     |
|     |     |          | p       |     |          |     |          |     |     |                   | !   |     |
|     |     |          | d       |     |          |     |          |     |     | i=0               |     |     |
X
|     |     |     |     | n−1 |          |     |         |     |       | d−1               |     |     |
| --- | --- | --- | --- | --- | -------- | --- | ------- | --- | ----- | ----------------- | --- | --- |
|     |     |     |     |     | (z)F(zki |     |         | 1   |       | (zkn−d )F(zkn−d+i |     |     |
|     |     |     | =   | q   |          | )−  |         |     | q (z) | p                 | )   |     |
|     |     |     |     |     | i        |     | (zkn−d) |     | n     | i                 |     |     |
p
|     |     |     |     |       |     |     | d   |     |     |       | !   |     |
| --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | ----- | --- | --- |
|     |     |     |     | X i=0 |     |     |     |     |     | X i=0 |     |     |
n−1
|     |     |     | ∈   | C(z)F(zki |     | ).  |     |     |     |     |     |     |
| --- | --- | --- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
X i=0
| Continuing | in  | this | manner | shows | that |     |     |     |     |     |     |     |
| ---------- | --- | ---- | ------ | ----- | ---- | --- | --- | --- | --- | --- | --- | --- |
d−1
n
|     |     |     |     |     | (z)F(zki |     |     | C(z)F(zki |     |     |     |     |
| --- | --- | --- | --- | --- | -------- | --- | --- | --------- | --- | --- | --- | --- |
|     |     |     |     |     | q        |     | ) ∈ |           |     | ).  |     |     |
i
|     |     |     |     |     | i=0 |     |     | i=0 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     | X   |     |     | X   |     |     |     |     |
Thusdim V ≤ d.Sincedwaschosenminimallysothat(8)holds,wehavethatdim V =
|     | C(z) |     |     |     |     |     |     |     |     |     | C(z) |     |
| --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- |
d.
| Similarly, |     | for | all integers | L   | > 0, | the | C(z)-vector |     | space |     |     |     |
| ---------- | --- | --- | ------------ | --- | ---- | --- | ----------- | --- | ----- | --- | --- | --- |
d−1
C(z)F(zki+L
)
i=0
X
| is d-dimensional, |     |     | and since | it  | is a subspace |     | of  | V it | is equal | to V. |     |     |
| ----------------- | --- | --- | --------- | --- | ------------- | --- | --- | ---- | -------- | ----- | --- | --- |
Thus since F(z) ∈ V, there are then polynomials q (z),..., q (z) with q (z) nonzero
|     |     |     |     |     |     |     |     |     | 0,L | d,L | 0,L |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
such that
d
(z)F(zki+L−1
|     |     |     |     | q   | (z)F(z) |     | =   | q   |     | ).  |     | (9) |
| --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     | 0,L     |     |     | i,L |     |     |     |     |
X i=1
Since S is the closure of the non-polar singularities, and polar singularities are isolated,
we can pick a non-polar singularity α of F(z) as close as we wish to β. Pick such an α and
an L > 0 big enough so that αωj is in the arc between β and γ for j = 1,...,d+1 where
e2πi/kL.
ω := Notice that q (z)F(z) has a non-polar singularity at z = α since q (z) is
|     |     |     |     | 0,L |     |     |     |     |     |     | 0,L |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
nonzero.
9

Define
C(z)d
| W := | (s (z),...,s |     | (z)) ∈ |     | :   |     |     |     |     |     |     |
| ---- | ------------ | --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
|      | 1            | d   |        |     |     |     |     |     |     |     |     |
n
d
(z)F(zki+L−1
|     |     |     |     | s   |     | ) has | at  | most a | polar singularity | at z = | α . |
| --- | --- | --- | --- | --- | --- | ----- | --- | ------ | ----------------- | ------ | --- |
i
|     |     |     |     | i=1 |     |     |     |     |     |     | o   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
X
Note that W is a C(z)-vector space. Then sending z 7→ ωjz in (9) for j = 1,...,d+1, we
have
d
(ωjz)F((ωjz)ki+L−1
|     |     |     | q (ωjz)F(ωjz) |     | =   | q   |     |     | ).  |     | (10) |
| --- | --- | --- | ------------- | --- | --- | --- | --- | --- | --- | --- | ---- |
|     |     |     | 0,L           |     |     | i,L |     |     |     |     |      |
i=1
X
By construction, the left-hand side of (10) has no non-polar singularity at z = α. Since ω is
a kLth root of unity, F((ωjz)ki+L−1) = F(zki+L−1) for all j and all i ≥ 1, and thus
|     |     |     |     |         | (ωjz),...,q |     |     | (ωjz)   |     |     |     |
| --- | --- | --- | --- | ------- | ----------- | --- | --- | ------- | --- | --- | --- |
|     |     |     | u   | (z) :=  | q           |     |     | ∈       | W   |     |     |
|     |     |     |     | j       | 1,L         |     | d,L |         |     |     |     |
|     |     |     |     | (cid:0) |             |     |     | (cid:1) |     |     |     |
for j = 1,...,d+1. Since dim W < d+1, there is some t ∈ {1,...,d+1} such that
C(z)
|            |            |      | u (z) | = g (z)u     | (z)+···+g     |        |     | (z)u    | (z).    |     |      |
| ---------- | ---------- | ---- | ----- | ------------ | ------------- | ------ | --- | ------- | ------- | --- | ---- |
|            |            |      | t     | 1            | 1             |        | t−1 | t−1     |         |     |      |
| In other   | words, we  | have | that  |              |               |        |     |         |         |     |      |
|            |            |      | (ωtz) |              |               |        |     |         | (ωt−1z) |     |      |
|            |            | q    |       | = g (z)q     | (ωz)+···+g    |        |     | (z)q    |         |     | (11) |
|            |            | i,L  |       | 1            | i,L           |        |     | t−1     | i,L     |     |      |
| for each i | = 1,...,d. |      |       |              |               |        |     |         |         |     |      |
| Replacing  | z with     | ωz,  | using | (11)         | gives         | that   |     |         |         |     |      |
|            |            |      | u (z) | := q         | (ωt+1z),...,q |        |     | (ωt+1z) | ∈ W.    |     |      |
|            |            |      | t+1   |              | 1,L           |        | d,L |         |         |     |      |
|            |            |      |       | (cid:0)      |               |        |     |         | (cid:1) |     |      |
|            |            |      |       | (ωkLz),...,q |               | (ωkLz) |     |         | ωkL     |     |      |
Continuing, we get that q 1,L d,L ∈ W. Since = 1, we have that
|     |     |     | (cid:16) |     |           |     | (cid:17) |      |     |     |     |
| --- | --- | --- | -------- | --- | --------- | --- | -------- | ---- | --- | --- | --- |
|     |     |     |          | (q  | (z),...,q |     | (z))     | ∈ W, |     |     |     |
|     |     |     |          | 1,L |           | d,L |          |      |     |     |     |
and thus (9) gives that q (z)F(z) is non-singular at z = α, a contradiction. This proves
0,L
the theorem.
4 Acknowledgements
We thank Jean-Paul B´ezivin for pointing out his paper to us and the referee for a careful
reading. The research of J. P. Bell was supported by NSERC grant 31-611456 and the
research of M. Coons was supported in part by a Fields-Ontario Fellowship and NSERC.
10

References
[1] J.-P. Allouche and J. O. Shallit, The ring of k-regular sequences, Theoret. Comput. Sci.
| 98  | (1992), | 163–197. |     |     |     |     |     |     |     |
| --- | ------- | -------- | --- | --- | --- | --- | --- | --- | --- |
[2] P.-G. Becker, k-regular power series and Mahler-type functional equations, J. Number
49
| Theory |     | (1994), | 269–286. |     |     |     |     |     |     |
| ------ | --- | ------- | -------- | --- | --- | --- | --- | --- | --- |
[3] J.-P.B´ezivin,Suruneclassed’equationsfonctionnellesnonlin´eaires,Funkcialaj Ekvacioj
| 37  | (1994), | 263–271. |     |     |     |     |     |     |     |
| --- | ------- | -------- | --- | --- | --- | --- | --- | --- | --- |
´
[4] P. Dumas, R´ecurrences Mahl´eriennes, Suites Automatiques, Etudes Asymptotiques, In-
stitut National de Recherche en Informatique et en Automatique (INRIA), Rocquen-
| court, | 1993, | Th`ese, | Universit´e | de  | Bordeaux |     | I, Talence, | 1993. |     |
| ------ | ----- | ------- | ----------- | --- | -------- | --- | ----------- | ----- | --- |
[5] J. H. Loxton and A. J. van der Poorten, Arithmetic properties of automata: regular
|            |     | J. Reine | Angew. | Math. | 392 |         |        |     |     |
| ---------- | --- | -------- | ------ | ----- | --- | ------- | ------ | --- | --- |
| sequences, |     |          |        |       |     | (1988), | 57–69. |     |     |
[6] K. Mahler, Arithmetische Eigenschaften der L¨osungen einer Klasse von Funktionalgle-
| ichungen, |     | Math. Ann. | 101 | (1929), | 342–366. |     |     |     |     |
| --------- | --- | ---------- | --- | ------- | -------- | --- | --- | --- | --- |
[7] K. Mahler, Arithmetische Eigenschaften einer Klasse transzendental-transzendenter
| Funktionen, |     | Math. | Z. 32 | (1930), | 545–585. |     |     |     |     |
| ----------- | --- | ----- | ----- | ------- | -------- | --- | --- | --- | --- |
¨
[8] K. Mahler, Uber das Verschwinden von Potenzreihen mehrerer Vera¨nderlichen in
|            |     |              |     | Math. Ann. | 103 |         |          |     |     |
| ---------- | --- | ------------ | --- | ---------- | --- | ------- | -------- | --- | --- |
| speziellen |     | Punktfolgen, |     |            |     | (1930), | 573–587. |     |     |
[9] Ku. Nishioka, Mahler Functions and Transcendence, Lecture Notes in Mathematics,
| Vol. | 1631, | Springer-Verlag, |     | 1996. |     |     |     |     |     |
| ---- | ----- | ---------------- | --- | ----- | --- | --- | --- | --- | --- |
´
[10] B. Rand´e, Equations Fonctionnelles de Mahler et Applications aux Suites p-r´eguli`eres,
Institut National de Recherche en Informatique et en Automatique (INRIA), Rocquen-
| court, | 1992, | Th`ese, | Universit´e | de  | Bordeaux |     | I, Talence, | 1992.      |     |
| ------ | ----- | ------- | ----------- | --- | -------- | --- | ----------- | ---------- | --- |
|        |       |         |             |     |          |     | European    | J. Combin. | 1   |
[11] R. P. Stanley, Differentiably finite power series, (1980), 175–188.
2010 Mathematics Subject Classification: Primary 30D05 Secondary 11B37, 05A15.
| Keywords:  | Mahler | function, |           | finite automata, |     | k-regular |     | sequence. |     |
| ---------- | ------ | --------- | --------- | ---------------- | --- | --------- | --- | --------- | --- |
| (Concerned | with   | sequence  | A010060.) |                  |     |           |     |           |     |
Received July 3 2012; revised version received October 2 2012. Published in Journal of
| Integer | Sequences, | March      | 2 2013. |           |      |       |     |     |     |
| ------- | ---------- | ---------- | ------- | --------- | ---- | ----- | --- | --- | --- |
| Return  | to Journal | of Integer |         | Sequences | home | page. |     |     |     |
11