|                                             | Ergodic |     | Transformations |          |          | in the | Space |     |
| ------------------------------------------- | ------- | --- | --------------- | -------- | -------- | ------ | ----- | --- |
|                                             |         |     | of              | p-adic   | Integers |        |       |     |
| 6002 beF 5  ]SD.htam[  1v3802060/htam:viXra |         |     |                 | Vladimir | Anashin  |        |       |     |
Faculty of Information Security, Russian State University for the Humanities,
|     |     |     | Kirovogradskaya | Str., 25/2, | Moscow | 113534, Russia |     |     |
| --- | --- | --- | --------------- | ----------- | ------ | -------------- | --- | --- |
Abstract. Let L1 be the set ofall mappings f: Z →Z ofthe space of all p-adic integers
|     |     |     |     |     | p   | p   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
Z p intoitselfthatsatisfyLipschitz conditionwithaconstant1.Weprovethatthemapping
f∈L1 isergodicwithrespecttothenormalizedHaarmeasureonZ p ifandonlyiff induces
a single cycle permutationoneachresiduering Z/pkZ modulo pk,for all k=1,2,3,.... The
multivariate case, as well as measure-preserving mappings, are considered also.
Results of the paper in a combination with earlier results of the author give explicit
description of ergodic mappings from L1. This characterizationis complete for p=2.
As an application we obtain a characterization of polynomials (and certain locally
analytic functions) that induce ergodic transformations of p-adic spheres. The latter result
impliesasolutionofaproblem(posedbyA.Khrennikov)abouttheergodicityofaperturbed
|     | monomial | mapping | on a sphere. |              |     |     |     |     |
| --- | -------- | ------- | ------------ | ------------ | --- | --- | --- | --- |
|     |          |         | 1.           | INTRODUCTION |     |     |     |     |
Let L be the set of all functions f: Z → Z defined on (and valuated in) the
|     | 1   |     |     |     | p p |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
p-adic1
space Z of all integers that satisfy Lipschitz condition with a constant 1
p
with respect to the p-adic metric k·k : kf(x)−f(y)k ≤kx−yk for all x,y ∈Z .
|     |     |     |     | p   |     | p   | p   | p   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
For p=2 this class is of particular practical importance for computer science since
it includes all mappings combined of standard microprocessor instructions, such
as arithmetic ones (integer addition, multiplication, etc.) and bitwise logical ones
(such as AND, bitwise logical ‘and’; OR, bitwise logical ‘or’, etc.); see [5] and [4] for
details.
¯
Any mapping f ∈ L naturally induces a well-defined mapping f = f mod
|     |     |     | 1   |     |     |     | k   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
pk: Z/pkZ→Z/pkZoftheresidueringZ/pkZintoitselfbylettingf ¯ (z)=f(z) mod
k
¯
pk, the least non-negative residue of f(z) modulo pk. That is, f (z) is the smallest
k
p−k
non-negative rational integer v such that kv−f(z)k ≤ or, in other words,
p
f ¯ (z) = v +v ·p+v ·p2+···+v ·pk−1, whenever f(z) = v +v ·p+v ·p2+
|     | k   | 0 1 | 2   | k−1 |     |     | 0 1 | 2   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
···+v ·pk−1+··· is a canonic p-adic representation of f(z); v = δ (f(z)) ∈
|     | k−1 |     |     |     |     |     | i   | i   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
{0,1,...,p−1},i=0,1,2,....Inview ofwhathasbeenjust said, x≡y (mod pk)for
|     | x,y∈Z |     |     | ≤p−k. |     |     |     |     |
| --- | ----- | --- | --- | ----- | --- | --- | --- | --- |
means that kx−yk We use the same notation in the multivariate
|     | p   |     |     | p   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
case also, i.e. for functions F: Zn →Zm, (m≤n) that satisfy Lipschitz condition
|     |                 |           |              | p   | p   |     |     |     |
| --- | --------------- | --------- | ------------ | --- | --- | --- | --- | --- |
|     | with a constant |           | 1.           |     |     |     |     |     |
|     | 1 throughout    | the paper | p is a prime |     |     |     |     |     |

|     |     |     |     |     |     |     | Z Z |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Note that under this notation, the function f: → satisfy Lipschitz con-
|     |     |     |     |     |     |     | p   | p   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
dition with a constant 1 if and only if f(x) ≡ f(y) (mod pk) whenever x ≡ y
(mod pk). Thus, functions that satisfy Lipschitz conditions with a constant 1 are
exactly thoseones that preserve all congruences ofthe ringZ ; i.e., they mapcosets
p
into cosets: f(a+pkZ )⊂f(a)+pkZ for any a∈Z and any k =1,2,....
|     |     |     | p   |     | p   |     | p   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
In algebra, functions which preserve all congruences of an algebraic system are
called compatible; so throughout the paper we use for short the term ‘compatible’
instead of ‘satisfying Lipschitz condition with a constant 1’. Note that a coset
a+pkZ of the ring Z with respect to the ideal pkZ is a ball of radius p−k in the
|     | p   |     | p   |     |     |     | p   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
space Z . Hence, in our case compatible mappings are exactly ones that map balls
p
into balls. This is an exercise to prove that an analytic function which is defined
by a power series ∞ a xi (with a ∈ Z for all i = 0,1,2,...) that converges
|     |     |     |     | i   | i   | p   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
i=0
everywhere on Z , Pis compatible. We denote this class of analytic functions via
p
C. Natural examples of these functions are polynomials over Z , certain p-adic
p
(−1)i+1pixi
logarithms (e.g., ln (1+px) = ∞ ), some rational functions (e.g.,
|      |     |               | p   |      | i=1 | i   |     |     |     |
| ---- | --- | ------------- | --- | ---- | --- | --- | --- | --- | --- |
| 1    | =   | ∞ (−1)ipixi), |     | etc. | P   |     |     |     |     |
| 1+px |     | i=0           |     |      |     |     |     |     |     |
P
1.1 Definition. We say that f: Z →Z is bijective modulo pk whenever f mod pk
|     |     |     |     |     | p p |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Z/pkZ;
is a permutation of elements of the ring and we say that f is transitive
modulo pk whenever f mod pk is a permutation with a single cycle.
We say that the multivariate function F: Zn →Zm (m≤n) is balanced modulo
p p
pk whenever the induced mapping F ¯ = F mod pk: (Z/pkZ)n → (Z/pkZ)m of the
k
pk
corresponding Cartesian powers of the residue ring modulo satisfy the following
|            |     |          |     | (Z/pkZ)m |                 |     | #F¯−1(v) |             |          |
| ---------- | --- | -------- | --- | -------- | --------------- | --- | -------- | ----------- | -------- |
| condition: |     | For each | v ∈ |          | the cardinality |     |          | of the full | preimage |
k
F¯−1(v)={w∈(Z/pkZ)n: F¯ (w)=v} of v does not depend onv; that is #F¯−1(v)=
| k   |     |     |     | k   |     |     |     |     | k   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
#F¯−1(w)
|     |     | for any | two v,w | ∈(Z/pkZ)m.2 |     |     |     |     |     |
| --- | --- | ------- | ------- | ----------- | --- | --- | --- | --- | --- |
k
Further in the paper we say that the function f: Z →Z (or F: Zn →Zm) is
|     |     |     |     |     |     |     | p   | p   | p p |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
measure-preserving whenever it preserves the unique Haar measure µ , which is
p
normalized so that the measure of the whole space is 1. Accordingly, we say that
| f is | ergodic | whenever | f   | is ergodic | with respect |     | to µ . |     |     |
| ---- | ------- | -------- | --- | ---------- | ------------ | --- | ------ | --- | --- |
p
The paper study measure-preserving (in particular, ergodic) transformations of
the space of p-adic integers; within this context the paper is a contribution to the
theory of p-adic dynamical systems. The latter are of growing interest now because
of their possible applications in different areas: For instance, applications of the p-
adic dynamics to physics, cognitive sciences, and neural networks are discussed
in [17]. Recently ergodic transformations of the space of 2-adic integers were
successfully applied to pseudorandom number generation for computer simulations
and especially for cryptography (stream cipher design), see [2], [10] as well as
| [7, 8, | 6]. | The following | theorem |     | was announced |     | in [5]: |     |     |
| ------ | --- | ------------- | ------- | --- | ------------- | --- | ------- | --- | --- |
1.2 Theorem. For m = n = 1, a compatible function F: Zn → Zm is measure-
p p
preserving (or, accordingly, ergodic) if and only if it is bijective (accordingly,
2
We used the term equiprobable instead of balanced in [5]; however, the latter is more common
| in cryptographic |     | literature |     |     |     |     |     |     |     |
| ---------------- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- |

transitive) modulo pk for all k =1,2,3,....
For n ≥ m, the function F is measure-preserving if and only if it is balanced
modulo pk, for all k =1,2,3,....
In the paper we prove this theorem, see Sections 2, 3 and 4. It worth notice here
that from further considerations it follows that a compatible measure-preserving
function F: Zn →Zn is an isometry, see Note 2.5. Theorem 1.2 in a combination
p p
with earlier results of the author on transitivity modulo pk (see [3], [5] and [9]) is
used further to obtain the following characterization of ergodic transformations of
spheres:
1.3 Theorem. Let f be a C-function (e.g., a polynomial over the ring Z ). In case
p
p odd, the mapping z 7→ f(z) is an ergodic 3 transformation of each sufficiently
small sphere with a center at y∈Z if and only if the following two conditions hold
p
simultaneously:
• f(y)=y, and
• the derivative f′(y) of the function f at the point y ∈Z p generates modulo p2
the whole group of units (Z/p2Z)∗ of the residue ring Z/p2Z.4
In case p=2 no C-function exists such that the mapping z 7→f(z) is ergodic on
all spheres around y ∈Z of radii less than ε, whatever ε>0 is taken.
2
As a matter of fact, Theorem 1.3 remains true for a class B of functions that
is wider than C, and even for a class A that is bigger than B. Both these classes
A and B contain functions that are not necessarily analytic Z , yet only locally
p
analytic of order 1. Moreover, Theorem 1.3 is an immediate consequence of a more
general Theorem 5.7 dealing with the ergodicity on a single sphere around y ∈Z
p
rather than on all sufficiently small spheres around y∈Z , see Section 5 for details.
p
Earlier in [15] and [14] ergodicity of monomial mappings z 7→ zℓ on spheres
S p−r (1) of a radius p−r with a center at 1 was studied: It was shown that for
odd p and r >1 the mapping is ergodic iff ℓ is a generator of the group (Z/p2Z)∗.
Mentioned Theorem 5.7 is a generalization of that result. Moreover, with the use of
thistheorem we areableto solve aproblem that was put atthe 2nd Int’l Conference
onp-adicMathematical Physics byProfessor Andrei Khrennikov (see also[15], [14],
and [16]):
We know for which ℓ and p the dynamical system f(x)=xℓ is ergodic on
the sphere S p−r (1). Let us consider the ergodicity of a perturbed system
f(x)=xℓ+q(x) forsomepolynomial q(x)∈Z [x] such thatall coefficients
p
ofq(x) arep-adicalysmaller thanp−r. This conditionis necessary inorder
to guarantee that S p−r (1) is invariant. For such a system to be ergodic it
is necessary that ℓ is a generator of (Z/p2Z)∗. Is this sufficient?
3 with respect to the induced measure
4 In this case they also say that f ′ (y) is primitive modulo p 2 , or f ′ (y) is a generator of the
multiplicative group (Z/p 2Z) ∗ of the residue ring Z/p 2Z.

p−r
We prove that the answer is affirmative if the radius is sufficiently small
(actually, if r > 1), see Proposition 5.10. Note that in view of Theorem 1.3 the
mentioned perturbed mapping is ergodic on all spheres around 1 of radii less than
p−r
if and only if one more condition holds: 1 is a root of the polynomial q(x).
It worth notice also that with the use of Theorem 5.7 it is possible to prove the
ergodicity of the ‘perturbed’ analogs of mappings considered in [11] and [12] on all
sufficiently small spheres, namely, ofmappings z7→azℓ+q(z) andz7→az+b+q(z),
where q is a ‘p-adically small’ perturbation. See Section 5 for details.
|     | 2.  | MEASURE-PRESERVING |     |     |     |     |     | ISOMETRIES |     |     |     |
| --- | --- | ------------------ | --- | --- | --- | --- | --- | ---------- | --- | --- | --- |
In this section we prove that a compatible function F: Zn →Zn preserves measure
|     |     |     |     |     |     |     |     |     | p p |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
pk,
if and only if it is bijective modulo for all k=1,2,.... We consider a case n=1
just to simplify notation; all statements of this section hold for a general case, their
proofs are quite similar to ones of the case n = 1. It worth notice here that the
main result of this section could be deduced also from a more general result of
Section 3. However, we present a separate proof for the considered case since the
proof gives us some extra information about the functions of considered type.
2.1 Proposition. A compatible and measure-preserving function f: Z →Z is a
|     |     |     |     |     |     |     |     |     |     | p   | p   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Z
| bijection | of  | p onto     | itself. |         |           |     |             |     |     |     |     |
| --------- | --- | ---------- | ------- | ------- | --------- | --- | ----------- | --- | --- | --- | --- |
| Proof.    | We  | prove that | f       | is both | injective | and | surjective. |     |     |     |     |
Claim 1: Under conditions of Proposition 2.1 the function f is injective.
Indeed,ifthereexista,b∈Z (a6=b)suchthatf(a)=f(b)=z thenforsomek the
p
ballsa+pkZ andb+pkZ aredisjoint, whereasf(a+pkZ ),f(a+pkZ )⊂z+pkZ .
|       |            | p        |          | p     |     |           |     |     | p         | p         | p   |
| ----- | ---------- | -------- | -------- | ----- | --- | --------- | --- | --- | --------- | --------- | --- |
|       | (f−1(z+pkZ |          |          | 2·p−k |     | f−1(z+pkZ |     |     | f−1(a+pkZ | )),f−1(b+ |     |
| Hence | µ          |          | ))       | ≥     |     | since     |     | ))  | ⊃         |           |     |
|       | p          |          | p        |       |     |           |     | p   |           | p         |     |
| pkZ   | )); so f   | does not | preserve |       | µ . |           |     |     |           |           |     |
| p     |            |          |          |       | p   |           |     |     |           |           |     |
Claim 2: Under conditions of Proposition 2.1 the function f is bijective modulo
pk
| for | all k | =1,2,.... |     |     |     |     |     |     |     |     |     |
| --- | ----- | --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Otherwise for suitable a,b ∈ Z (a 6= b), and k the balls a+pkZ and b+pkZ
|     |     |     |     |     | p   |     |     |     |     | p   | p   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
are disjoint, whereas f(a+pkZ ),f(a+pkZ ) ⊂ z +pkZ . Yet this leads to a
|                |     |     |       |     | p   |     | p   |     | p   |     |     |
| -------------- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
| contradiction, |     | see | Claim | 1.  |     |     |     |     |     |     |     |
Claim 3: Under conditions of Proposition 2.1 the function f is surjective.
| Takearbitraryz∈Z |     |     |               |     |     |                     |     |     |             | ∈Z/pZ |     |
| ---------------- | --- | --- | ------------- | --- | --- | ------------------- | --- | --- | ----------- | ----- | --- |
|                  |     |     | p .Theninview |     |     | ofClaim2thereexists |     |     | exactlyonex |       |     |
1
such that f(x )≡z (mod p) (here and further we identify elements of the residue
1
ring Z/pkZ with non-negative rational integers 0,1,...,pk−1 in an obvious way).
|                                  |     |      |      |     |      | ∈Z/p2Zsuchthatf(x |     |     |     | p2);whence |     |
| -------------------------------- | --- | ---- | ---- | --- | ---- | ----------------- | --- | --- | --- | ---------- | --- |
| Similarly,thereexistsexactlyonex |     |      |      |     |      |                   |     |     | )≡z | (mod       |     |
|                                  |     |      |      |     |      | 2                 |     |     | 2   |            |     |
| necessarily                      |     | x ≡x | (mod | p), | etc. |                   |     |     |     |            |     |
|                                  |     | 2 1  |      |     |      |                   |     |     |     |            |     |
So we obtainasequence x ,x ,... such thatkf(x )−zk ≤p−i andkx −x k ≤
|     |     |     |     | 2   | 2   |     |     | i   | p   | i+1 | i p |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
p−i for i= 1,2,.... It is an exercise to show now that the sequence x ,x ,... is a
2 2
x∈Z
Cauchy sequence (which hence converges to some p ), and that f(x)=z.

2.2 Note. As a bonus we have that whenever a compatible function g: Z →Z is
p p
bijective modulo pk for all k =1,2,..., it is a bijection of Z onto Z , see proofs of
p p
Claims 2 and 3 of the proof of Proposition 2.1.
2.3 Proposition. Let a compatible function g: Z →Z be bijective modulo pk for
p p
all k =1,2,.... Then g preserves measure.
Proof. In view of Note 2.2 the function g is a bijection of Z onto Z ; whence, there
p p
exist an inverse function f =g−1, which is also a bijection of Z onto Z . Moreover,
p p
f is continuous since g is continuous.
Claim 1: f is compatible.
If there are a,b ∈Z such that a≡b (mod pk) and f(a)6≡f(b) (mod pk) then
p
assuming a = g(u), b = g(v) for uniquely defined u,v ∈ Z we have g(u) ≡ g(v)
p
(mod pk) and f(g(u))6≡f(g(v)) (mod pk); that is, g(u)≡g(v) (mod pk) and u6≡v
(mod pk). The latter contradicts conditions of Proposition 2.3.
Claim 2: f(a+pkZ )=f(a)+pkZ for every a∈Z and every k =1,2,....
p p p
In view of Claim 1, f(a+pkZ ) ⊂f(a)+pkZ . To prove the inverse inclusion,
p p
denote f(a) = b; then g(b) = a. Since g is compatible, g(b+pkZ ) ⊂ g(b)+pkZ .
p p
Applying a bijection f to the both sides of this inclusion, one obtains b+pkZ ⊂
p
f(g(b)+pkZ ), since f is compatible (see Claim 1); that is, f(a)+pkZ ⊂ f(a+
p p
pkZ ), the needed inverse inclusion.
p
Claim 3: f is bijective modulo pk for all k =1,2,....
Assuming there exist u,v ∈Z and k ∈{1,2,...} such that u≡v (mod pk) and
p
f(u) 6≡ f(v) (mod pk) one obtains that u+pkZ = v+pkZ , yet f(u)+pkZ 6=
p p p
f(v)+pkZ , a contradiction in view of Claim 2.
p
Claim 4: f satisfies conditions of Proposition 2.3.
See Claims 1 and 3.
Claim 5: g(a+pkZ )=g(a)+pkZ for every a∈Z and every k =1,2,....
p p p
See Claim 4.
Claim 6: µ (g(M))=µ (M), for every measurable M ⊂Z .
p p p
Since M is measurable, then
µ (M)=inf{µ (V): V ⊃M,V is open in Z }.
p p p
Since V is open, it is a disjoint union of a countable number of balls V of non-
j
zero radius each: V = V . Then g(V)= g(V ), since g is a bijection. Note
j∈J j j∈J j
that in view of ClaimS5, each g(V ) is a balSl of a radius that is equal to the one
j

of the ball V ; that is, µ (g(V )) = µ (V ), for all j ∈ J. Moreover, the balls are
|     |     | j   |     | p   | j   | p j |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
disjoint: g(V ) g(V )=∅ whenever i6=j (since f(g(V ) g(V ))=V V in view
|     |     | i   | j   |     |     |     |     | i   | j   | i j |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
of Claim 2). TThis implies that µ (g(V))=µ (V). Note thTat g(V) is opTen since g is
|              |     |              |     |         | p   | p      |         |     |       |      |     |
| ------------ | --- | ------------ | --- | ------- | --- | ------ | ------- | --- | ----- | ---- | --- |
| a continuous |     | bijection.   |     | Hence,  |     |        |         |     |       |      |     |
|              | µ   | (g(M))≤inf{µ |     | (g(V)): |     | V ⊃M,V | is open | in  | Z }=µ | (M). |     |
|              | p   |              |     | p       |     |        |         |     | p     | p    |     |
In view of Claim 4, one has thenµ (f(R))≤µ (R), for every measurable R⊂Z .
|     |     |     |     |     |     | p   | p   |     |     |     | p   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Now we take R=g(M) (whence f(R)=M) and obtain µ p (M)≤µ p (g(M)), thus
| proving | the | Proposition. |     |     |     |     |     |     |     |     |     |
| ------- | --- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2.4 Corollary. A compatible function f: Z →Z preserves measure if and only
|          |           |        |     |        |                 |     | p p |     |     |     |     |
| -------- | --------- | ------ | --- | ------ | --------------- | --- | --- | --- | --- | --- | --- |
| if it is | bijective | modulo |     | pk for | all k =1,2,.... |     |     |     |     |     |     |
Proof. Necessity of the conditions is proved by Claim 2 of Proposition 2.1, whereas
| their | sufficiency | is  | proved | by Proposition |     | 2.3. |     |     |     |     |     |
| ----- | ----------- | --- | ------ | -------------- | --- | ---- | --- | --- | --- | --- | --- |
2.5 Note. As a bonus we have that every compatible measure-preserving function
f: Z → Z is an isometry: A distance between two points is just a radius of
| p   | p   |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
the smallest ball that contains them both; however, as it was shown, a measure-
preserving compatible mapping is a bijection that merely permutes balls of the
same radius.
|     | 3.  | MEASURE-PRESERVING |     |     |     |     |     | FUNCTIONS |     |     |     |
| --- | --- | ------------------ | --- | --- | --- | --- | --- | --------- | --- | --- | --- |
In this section we prove that a compatible function F: Zn →Zm, m≤n, preserves
|     |     |     |     |     |     |     |     |     | p p |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
measure if and only if it is balanced modulo pk, for all k =1,2,....
3.1 Lemma. Let a compatible function F: Zn →Zm, m≤n, be balanced modulo
|     |     |     |     |     |     |     | p   | p   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
pk, for all k =1,2,.... Then for every b∈Zm a full preimage F−1(b+psZm) is a
|       |         |          |     |          |       |        | p   |                   |     | p   |     |
| ----- | ------- | -------- | --- | -------- | ----- | ------ | --- | ----------------- | --- | --- | --- |
|       | ps(n−m) |          |     |          |       | +psZn, |     | =1,2,...,ps(n−m). |     |     |     |
| union | of      | pairwise |     | disjoint | balls | a j    | j   |                   |     |     |     |
p
pk’.
| Proof. | We start | with | proving | the | lemma | ‘modulo |     |     |     |     |     |
| ------ | -------- | ---- | ------- | --- | ----- | ------- | --- | --- | --- | --- | --- |
Claim 1. For every ¯ b ∈ (Z/pk)m, a full preimage F¯−1( ¯ b +ps(Z/pkZ)m) of the
|     |     |     |     | k   |     |     |     |     | k   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
k
coset ¯ b +ps(Z/pkZ)m ⊂ (Z/pkZ)m (modulo the ideal pk(Z/pkZ)m of the ring
k
(Z/pkZ)m) is a disjoint union of ps(n−m) suitable pairwise disjoint cosets (modulo
|           | ps(Z/pkZ)n |     |     |          | (Z/pkZ)n): |     |     |     |     |     |     |
| --------- | ---------- | --- | --- | -------- | ---------- | --- | --- | --- | --- | --- | --- |
| the ideal |            |     | of  | the ring |            |     |     |     |     |     |     |
ps(n−m)
|     |     | F¯−1( | ¯   |               |     |     |     |               |     |     |     |
| --- | --- | ----- | --- | ------------- | --- | --- | --- | ------------- | --- | --- | --- |
|     |     |       | b   | +ps(Z/pkZ)m)= |     |     | (a¯ | +ps(Z/pkZ)n). |     |     |     |
|     |     | k     | k   |               |     |     | k,j |               |     |     |     |
j[=1
Here and further we assume that s ≤ k. In this case #( ¯ b +ps(Z/pkZ)m) =
k
| pm(k−s), | and | since | F is | balanced                     | modulo | pk, | then |     |          |         |     |
| -------- | --- | ----- | ---- | ---------------------------- | ------ | --- | ---- | --- | -------- | ------- | --- |
|          |     | #F−1( | ¯    | +ps(Z/pkZ)m)=pk(n−m)·pm(k−s) |        |     |      |     | =pkn−ms. |         |     |
|          |     |       | b k  |                              |        |     |      |     |          | (3.1.1) |     |
k

Further, since F is balanced modulo ps, then #F−1( ¯ b ) = ps(n−m), for every ¯ b ∈
s s s
{0,1,...,ps−1}m =(Z/psZ)m. Take ¯ b ≡ ¯ b (mod ps) and let
s k
F−1( ¯ b )={a¯ ,...,a¯ }⊂(Z/psZ)n ={0,1,...,ps−1}n.
s s s,1 s,ps(n−m)
Forj=1,2,...,ps(n−m) choose(andfix)a¯ ∈(Z/pkZ)n sothata¯ ≡a¯ (mod ps).
k,j k,j s,j
Notethatthelattercongruence,inaccordancewithwhathasbeenagreedinSection
1, just means that ka¯ −a¯ k ≤ p−s; that is a¯ (i) ≡ a¯ (i) (mod ps) for each ith
k,j s,j p k,j s,j
component a¯ (i) of a¯ ∈(Z/pkZ)n ={0,1,...,pk−1}n, i=1,2,...,n.
k,j k,j
Now for j = 1,2,...,ps(n−m) take aˆ ∈ (Z/pkZ)n so that aˆ ≡ a¯ (mod ps);
k,j k,j s,j
that is, aˆ ∈a¯ +ps(Z/pkZ)n, and vice versa. Since F is compatible, F¯ (aˆ )≡
k,j k,j k k,j
¯ b (mod ps); thus, F¯ (aˆ ) ∈ ¯ b +ps(Z/pkZ)m (recall that ¯ b ≡ ¯ b (mod ps) by
s k k,j k s k
our choice). So every aˆ is an F¯ -preimage of a certain element of the coset
k,j k
b +ps(Z/pkZ)m, and there are exactly ps(n−m)·pn(k−s) = pnk−ms these elements
k
aˆ . Comparing this number with what is given by equation (3.1.1), we conclude
k,j
that all these aˆ constitute the full preimage F¯−1( ¯ b +ps(Z/pkZ)m), which is then
k,j k k
just the union of cosets a¯ +ps(Z/pkZ)n over j∈{1,...,ps(n−m)}. These cosets are
k,j
disjoint since all a¯ are different modulo ps.
k,j
Claim 2. For j =1,2,...,ps(n−m) fix a ∈Zn such that a ≡a¯ (mod ps), where
j p j s,j
a¯ are defined as above for ¯ b ≡b (mod pk). Then
s,j k
ps(n−m)
F−1(b+psZm)= (a +psZn).
p j p
j[=1
First note that in this setting the definition of a¯ (whence, of a ) does not
s,j j
depend on k, only on b and s, since for ¯ b ≡b (mod pk) the set {a¯ ,...,a¯ }
k s,1 s,ps(n−m)
is just a full F¯ -preimage of (b mod ps); here (b mod ps) is a unique non-negative
s
rational integer that lays at the distance p−s from the point b; an approximation
of b by a non-negative rational integer with precision p−s with respect to a p-
adic metric. In other words, given b ∈ Zm, we put ¯ b ≡ b (mod ps), where ¯ b ∈
p s s
{1,2,...,ps−1}m, then take all solutions a¯ ∈{1,2,...,ps−1}n of the congruence
s,j
F ¯ (x) ≡ ¯ b (mod ps) in indeterminate x, and after that, for each of these ps(n−m)
s s
solutions a¯ , we choose an arbitrary a ∈Zn so that a ≡a¯ (mod ps).
s,j j p j s,j
Form the definition of a¯ it follows immediately that for every h∈(Z )n, F(a +
j p j
ps·h)≡b (mod ps) since F is compatible; whence F−1(b+psZm)⊃
ps(n−m)
(a +
p j=1 j
psZn). Thus, we must prove the inverse inclusion only. S
p
Given c ∈ b + psZm, for every k ≥ s from Claim 1 it follows that
p
F−1(c) ∈ F ¯−1(c mod pk)+pkZn, where F ¯−1(c mod pk) is a subset of a finite
k p k
set
ps(n−m)
(a¯ +ps·{0,1,...,pk−s−1}n).
j=1 k,j
S

|     | Thus, | applying | Claim | 1 we obtain: |     |     |     |     |     |     |     |     |
| --- | ----- | -------- | ----- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- |
∞
|     |         |     | ¯−1(c | pk)+pkZn) |     |     |     |     |     |     |     |     |
| --- | ------- | --- | ----- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | F−1(c)∈ |     | (F    | mod       |     |     |     |     |     |     |     |     |
|     |         |     | k     |           | p   |     |     |     |     |     |     |     |
k\ =s
∞ ps(n−m)
+ps·{0,1,...,pk−s−1}n+pkZn)
|     |     |     | ⊂   | (a¯ k,j |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
p
|     |     |     | k\  | j[=1 |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
=s
ps(n−m)
∞
|     |     |     | =   | (a¯ | +ps·{0,1,...,pk−s−1}n+pkZn) |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --------------------------- | --- | --- | --- | --- | --- | --- | --- |
k,j
p
j[=1 k\
=s
ps(n−m)
∞
|     |     |     | =    | (a¯ | +ps·{0,1,...,pk−s−1}n+pkZn) |     |     |     |     |     |     |     |
| --- | --- | --- | ---- | --- | --------------------------- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |      | s,j |                             |     |     |     |     | p   |     |     |
|     |     |     | j[=1 | k\  |                             |     |     |     |     |     |     |     |
=s
|     |               |     |           |          |      | ps(n−m) |             |     | ps(n−m) |      |        |     |
| --- | ------------- | --- | --------- | -------- | ---- | ------- | ----------- | --- | ------- | ---- | ------ | --- |
|     |               |     |           |          | =    |         | (a¯ +psZn)= |     |         | (a   | +psZn) |     |
|     |               |     |           |          |      |         | s,j         |     | p       |      | j      | p   |
|     |               |     |           |          |      | j[=1    |             |     |         | j[=1 |        |     |
|     | This finishes |     | the proof | of Lemma | 3.1. |         |             |     |         |      |        |     |
ps(n−m)
|      |            |            | (F−1(b+psZm)) |     |     |     |        | +psZn) |     | ps(n−m) | ·p−sn |     |
| ---- | ---------- | ---------- | ------------- | --- | --- | --- | ------ | ------ | --- | ------- | ----- | --- |
| 3.2  | Corollary. |            | µ p           |     | =   |     | µ p (a | j      |     | =       |       | =   |
|      |            |            |               |     | p   | j=1 |        |        | p   |         |       |     |
| p−sm |            | (b+psZm)). |               |     |     |     |        |        |     |         |       |     |
|      | =µ         | p          |               |     | P   |     |        |        |     |         |       |     |
p
3.3 Proposition. Under conditions of Lemma 3.1, the function F preserves
measure.
Proof. Balls of form b+psZm constitute a base of a σ-ring of all measurable sets
p
of the space Zm. In view of Corollary 3.2, F is then a measurable mapping; that
p
is, any preimage of a measurable set is measurable. Now let’s find µ (F−1(M) for
p
| a   | measurable |     | M ⊂Zm. |     |     |     |     |     |     |     |     |     |
| --- | ---------- | --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
p
Zm
Any open measurable subset A ⊂ is a disjoint union of such balls; hence,
p
| F−1(A) |     |         |            |        | Zn, |     | (F−1(A)) |     |     |         |         |     |
| ------ | --- | ------- | ---------- | ------ | --- | --- | -------- | --- | --- | ------- | ------- | --- |
|        |     | is open | measurable | subset | of  | and | µ p      |     | =   | µ p (A) | in view | of  |
p
Corollary 3.2. Further, for a measurable M one has µ (M) = inf{µ (V): V ⊃
|     |     |         |      |       |     |     |     | p   |     |     | p   |     |
| --- | --- | ------- | ---- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
| M,V | is  | open in | Zm}; | thus, |     |     |     |     |     |     |     |     |
p
|     | µ   | (F−1(M))≤inf{µ |     | (F−1(V)): | V   | ⊃M,V | is open |     | in Zm}=µ | (M). |     |     |
| --- | --- | -------------- | --- | --------- | --- | ---- | ------- | --- | -------- | ---- | --- | --- |
|     |     | p              |     | p         |     |      |         |     | p        | p    |     |     |
On the other hand, µ (M)=sup{µ (W): W ⊂M,W is closed in Zm}. Since each
|     |        |     | p   |     | p   |     |     |     |     | p   |     |     |
| --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | b+psZm |     |     | Zm, |     |     | ⊂Zm |     |     |     |     |     |
ball is closed in each closed subset W is a countable union of
|     |     | p   |     | p   |     |     |     | p   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
such balls (and, maybe, points); hence , the union is disjoint, whence µ (F−1(W))
p
|     |     |     | Zn, | (F−1(W))=µ |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
is a closed subset of and µ p p (W) in view of Corollary 3.2. Thus,
p
|     | (F−1(M))≥sup{µ |     |     | (F−1(W)): |     |      |     |        | Zm}=µ |     |      |     |
| --- | -------------- | --- | --- | --------- | --- | ---- | --- | ------ | ----- | --- | ---- | --- |
|     | µ              |     |     |           | W   | ⊂M,W | is  | closed | in    |     | (M). |     |
|     | p              |     |     | p         |     |      |     |        |       | p   | p    |     |
Finally we get µ (F−1(M))=µ (M), thus proving the Proposition.
|     |     |     | p   |     | p   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

TofinishconsiderationsofthisSection,wemustnowprovetheinverse statement.
Zn Zm
3.4 Proposition. Any compatible measure-preserving function F: → is
p p
| balanced | modulo |     | pk, for | all | k =1,2,.... |     |     |     |     |
| -------- | ------ | --- | ------- | --- | ----------- | --- | --- | --- | --- |
Proof. Let for some k there exists x¯,y¯∈ (Z/pk)m = {0,1,...,pk−1}m such that
#F¯−1(x¯)6=#F¯−1(y¯);notethatbothF−1(x¯)andF−1(y¯)lieinafiniteset(Z/pk)n=
| k   |     | k   |     |     |     | k   |     | k   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
{0,1,...,pk−1}n. Consider two balls x¯+pkZm and y¯+pkZm in Zm. Then
|     |     |     |     |               |     |     | p   |           | p p |
| --- | --- | --- | --- | ------------- | --- | --- | --- | --------- | --- |
|     |     |     |     | F−1(x¯+pkZm)= |     |     |     | (z+pkZn), |     |
|     |     |     |     |               |     | p   |     | p         |     |
[−1(x¯)
z∈F¯
k
|     |     |     |     | F−1(y¯+pkZm)= |     |     |     | (z+pkZn). |     |
| --- | --- | --- | --- | ------------- | --- | --- | --- | --------- | --- |
|     |     |     |     |               |     | p   |     | p         |     |
[−1(y¯)
z∈F¯
k
| Thus, | µ (F−1(x¯+pkZm))6=µ |     |     |            | (F−1(y¯+pkZm)); |     |           | a contradiction. |     |
| ----- | ------------------- | --- | --- | ---------- | --------------- | --- | --------- | ---------------- | --- |
|       | p                   |     |     | p          | p               |     | p         |                  |     |
|       |                     |     |     | 4. ERGODIC |                 |     | FUNCTIONS |                  |     |
In dynamical systems theory an ergodic mapping is, by the definition, a metric
endomorphism T (i.e., a measure-preserving mapping of a measurable space X
into itself) that has no non-trivial (that is, of positive measure <1) invariant sets
(we assume as usual that the measure is normalized so that the measure of X is 1).
In this section we characterize ergodic functions among all compatible functions
Zn →Zn.
F:
|     | p   | p   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
4.1 Proposition. A compatible function F: Zn →Zn is ergodic if and only if F
|               |     |        |     |     |                 |     |     | p p |     |
| ------------- | --- | ------ | --- | --- | --------------- | --- | --- | --- | --- |
| is transitive |     | modulo | pk, | for | all k =1,2,.... |     |     |     |     |
Proof. We start with the ‘if’ part of the statement. By the definition, the function
F is ergodic whenever F−1(A)=A implies either µ (A)=1 or µ (A)=0, for any
|     |     |     |     |     |     |     |     | p   | p   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     | Zn. |     |     |     |     | pk  |     |
measurable A ⊂ Let F be transitive modulo for every k = 1,2,..., yet let
p
F be not ergodic. That is, let there exist a measurable non-empty A ⊂ Zn such
p
that 0<µ (A)<1 and F−1(A)=A (whence F(A)=A, since F is a bijection, see
p
| Section | 2). |     |     |     |     |     |     |     |     |
| ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
We claim that then there exists a closed F-invariant subset C ⊂ A (that is,
F−1(C) =C) such that 1>µ (C)>0. Moreover, this closed subset C is a union
p
| of some | finite | number |     | of balls | of pairwise |     | equal | radii. |     |
| ------- | ------ | ------ | --- | -------- | ----------- | --- | ----- | ------ | --- |
Zn
Indeed, as any open subset of is a countable union of balls, and since a
p
complement of a ball of a positive radius r is a union of a finite number of balls of
this radius r each, every closed subset of Zn is a countable union of balls, some of
p
| which | are, | maybe, | of  | zero radius | (i.e., | points). |     | However, |     |
| ----- | ---- | ------ | --- | ----------- | ------ | -------- | --- | -------- | --- |
Zn},
|     |     |     | µ (A)=sup{µ |     | (S): | S   | ⊂A,S | is closed in |     |
| --- | --- | --- | ----------- | --- | ---- | --- | ---- | ------------ | --- |
|     |     |     | p           |     | p    |     |      |              | p   |
since µ is a regular measure. Thus, there exists a closed subset B ⊂A such that
p
µ p (B)>0 since µ p (A)>0. Hence, there exists a subset C ⊂B, which is a ball of

a positive radius r; thus, µ (C)>0. Since in force of Section 2 the mapping F is
p
a compatible and measure-preserving bijection, both F−1(C) and F(C) are balls
of the same radius r. Thus, the set C = ∞ Fs(C) is an F-invariant subset of
s=−∞
A: F−1(C)=C, and C ⊂A. As the unioSn ∞ Fs(C) is a union of balls of the
s=−∞
same radius r, then C is a union of a finiteSnumber of balls of radius r, since there
are only finitely many balls of the radius r. Obviously, µ (C)<1 since µ (A)<1
p p
by our assumption. Also, µ (C)≥µ (C)>0.
p p
Now, to prove the ‘if’ part of the proposition we may additionally suggest that
A is either a ball (of radius, say, 1 > pk > 0), or A is not a ball, yet a union of
a finite number of balls of radius r =pk > 0 each. In all cases the mapping F ¯ is
k
not transitive since it has a proper invariant subset, which consists of all images
modulo pk of these balls. Yet this contradicts our assumption that F is transitive
modulo pk for all k =1,2,....
Now we prove the ‘only if’ part of the proposition. Let F be ergodic. Then
F preserves measure, so in view of Section 2 for each k = 1,2,... the mapping
F¯ is a permutation of the elements of the ring (Z/pkZ)n. In case for some k
k
the permutation F¯ has more than one cycle, we have that there exists a proper
k
subset A¯⊂ (Z/pkZ)n = {0,1,...,pk−1}n such that F¯ (A¯)= A¯. This implies that
k
F(A¯+pkZn)= A¯+Zn, i.e. F−1(A¯+pkZn) =A¯+pkZn, since F is a bijection, see
p p p p
Section 2. Yet µ (A¯+pkZn) = (#A¯)·p−kn, and 0 < (#A¯)·p−kn < 1, since A¯ is
p p
a proper subset in {0,1,...,pk−1}n. This contradicts our assumption that F is
ergodic.
5. THE ERGODICITY ON SPHERES
In this section we study compatible ergodic transformations of spheres centered at
y ∈Z p . Let S p−r (y) be a sphere of radius p 1 r <1 with a center at y ∈Z p ; that is
1
S p−r (y)= (cid:26) z ∈Z p : kz−yk p = pr(cid:27) .
Note that this sphere is a disjoint union of balls of radius 1 each,
pr+1
p−1
S p−r (y)= (y+prs+pr+1Z p ), (5.0.1)
s[=1
since S p−r (y) is a set-theoretic complement of the ball y+pr+1Z p to the ball
y+prZ p . So S p−r (y) is a closed and simultaneously an open(whence, a measurable)
subset of Z p . We consider a measure µˆ p induced on S p−r (y) by the Haar measure
µ p on the whole space Z p ; we assume that µˆ p is normalized so that µˆ p (S p−r (y))=1.
Now, if f ∈L 1 is a compatible mapping of Z p into Z p such that the sphere S p−r (y)
is invariant under the action of f (that is, f(S p−r (y))⊂S p−r (y)), we can consider

a restriction of f (which we denote by the same symbol f) on the sphere S p−r (y)
and study ergodicity of the restriction f with respect to the measure µˆ . We say
p
then that f is ergodic on the sphere S (y) whenever S (y) is invariant under
|     |     |     |     |     |     | p−r |     | p−r |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
action of f, and the action is ergodic with respect to µˆ , in the above mentioned
p
meaning.
| The | following | easy | proposition |     | holds: |     |     |     |     |     |
| --- | --------- | ---- | ----------- | --- | ------ | --- | --- | --- | --- | --- |
5.1 Proposition. Whenever S (y) is invariant under action of f ∈L , f(y)≡y
|     |     |     |     | p−r |     |     |     |     |     | 1   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(mod pr).
Proof. Since S (y) is invariant, and since f maps balls into balls, f(y+prs+
p−r
pr+1Z )⊂y+prsˆ+pr+1Z for a suitable sˆ∈{1,2,...,p−1} (see (5.0.1)). However,
|               | p   |      | p   |       |      |       |            |          |     |     |
| ------------- | --- | ---- | --- | ----- | ---- | ----- | ---------- | -------- | --- | --- |
| f(y+prs)≡f(y) |     | (mod | pr) | since | f ∈L | , and | the result | follows. |     |     |
1
| From | this | Proposition | we  | immediately |     | get | the following |     |     |     |
| ---- | ---- | ----------- | --- | ----------- | --- | --- | ------------- | --- | --- | --- |
y∈Z
5.2 Corollary. Let all spheres around p of radii less than ε>0 are invariant
| under | action | of f ∈L | . Then | f(y)=y. |     |     |     |     |     |     |
| ----- | ------ | ------- | ------ | ------- | --- | --- | --- | --- | --- | --- |
1
Further, as it follows from their proofs, all results of preceding sections hold
not only for the whole space Z , but (up to a proper re-statement) for any finite
p
disjoint union of balls of pairwise equal radii as well5. This implies the following
| important |     | note: |     |     |     |     |     |     |     |     |
| --------- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
5.3 Note. A compatible mapping f: Z → Z is ergodic on the sphere S (y) if
|     |     |     |     |     |     | p   | p   |     |     | p−r |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
and only if it induces on the residue ring Z/pk+1Z a mapping which acts on the
subset
|      |             |         | pk+1 ={y+prs+pr+1Z: |        |     |     | s=1,2,...,p−1}⊂Z/pk+1Z |     |     |     |
| ---- | ----------- | ------- | ------------------- | ------ | --- | --- | ---------------------- | --- | --- | --- |
|      | S p−r       | (y) mod |                     |        |     |     |                        |     |     |     |
| as a | permutation | with    | a single            | cycle, | for | all | k =r,r+1,....          |     |     |     |
It worth notice also that whenever a compatible mapping f is ergodic on the
sphere S (y), f is a bijection of this sphere onto itself; moreover, it is an isometry
p−r
| of this | sphere, | see Notes | 2.2       | and | 2.5. The  | same | holds  | for balls. |     |     |
| ------- | ------- | --------- | --------- | --- | --------- | ---- | ------ | ---------- | --- | --- |
| From    | these   | notices   | we deduce | the | following |      | lemma: |            |     |     |
5.4 Lemma. A compatible mapping f: Z →Z is ergodic on the sphere S p−r (y)
|        |      |                  |     |                |     | p    | p               |     |     |     |
| ------ | ---- | ---------------- | --- | -------------- | --- | ---- | --------------- | --- | --- | --- |
| if and | only | if the following |     | two conditions |     | hold | simultaneously: |     |     |     |
pr+1
1) the mapping z 7→f(z) mod permutes cyclically elements of the set
|     |             |           |     | pr+1 ={y+prs: |                | s=1,2,...,p−1}⊂Z/pr+1Z; |            |     |                   |            |
| --- | ----------- | --------- | --- | ------------- | -------------- | ----------------------- | ---------- | --- | ----------------- | ---------- |
|     |             | S p−r (y) | mod |               |                |                         |            |     |                   |            |
|     |             | 7→fp−1(z) |     |               | pr+t+1         |                         |            |     |                   |            |
| 2)  | the mapping | z         |     | mod           |                | permutes                | cyclically |     | elements          | of the set |
|     |             | (y+prs)   |     | pr+t+1        | ={y+prs+pr+1S: |                         |            |     | =0,1,2,...,pt−1}, |            |
|     | B           | p−(r+1)   | mod |               |                |                         |            | S   |                   |            |
5 Moreover, following the ideas of these proofs the corresponding results could be proved for
arbitrary measurable subset of Z of a positive measure, instead of the whole space Z .
|     |     |     |     | p   |     |     |     |     |     | p   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

fk
for all t = 1,2,... and some (equivalently, all) s ∈ {1,2,...,p−1}. Here
| stands |     | for the k th | iterate | of f |     |     |     |
| ------ | --- | ------------ | ------- | ---- | --- | --- | --- |
fk(a)=f(f...(f(a))...).
ktimes
| {z }
fp−1
Condition 2) holds if and only if is an ergodic transformation of the ball
B (y+prs)=y+prs+pr+1Z of radius 1 with center at the point y+prs,
| p−(r+1) |     |     |     | p   |     |     |     |
| ------- | --- | --- | --- | --- | --- | --- | --- |
pr+1
| for some | (equivalently, |     | all) | s∈{1,2,...,p−1}. |     |     |     |
| -------- | -------------- | --- | ---- | ---------------- | --- | --- | --- |
Proof. As every compatible and ergodic transformation f of the sphere is bijective
on this sphere, and f is an isometry on this sphere as well (see above notions),
f(a+pkZ ) = f(a)+pkZ , for all a ∈ Z and all k = 1,2,.... Thus, the mapping
|     | p   |     | p   |     | p   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
z 7→f(z) mod pk+1 (k >r) permutes cyclically elements of the set
S (y) mod pk+1 ={y+prs+pr+1S: s=1,2,...,p−1;S =0,1,2,...,pk−r−1}
p−r
if and only if conditions 1) and 2) hold simultaneously for t= k−r. This proves
the first part of the statement of the lemma, in view of Note 5.3. The second part
of the statement is just an analogue of Note 5.3 for balls instead of spheres.
To state the central result of this section, which describes ergodic mappings of
a sphere into itself in a rather wide class B of compatible mappings, we introduce
this class first: Consider the following class B of mappings from Z into Z
p p
∞
|     |     |          |       | x                 | a        |             |           |
| --- | --- | -------- | ----- | ----------------- | -------- | ----------- | --------- |
|     |     | B =      | f(x)= | a                 | : i ∈Z , | i=0,1,2,... | , (5.4.1) |
|     |     |          |       | i                 | p        |             |           |
|     |     | (cid:26) |       | (cid:18)i(cid:19) | i!       |             | (cid:27)  |
Xi=0
which was studied in detail in [5]. In view of the well-known criterion for the
convergence of Mahler’s series (see e.g. [20]), the series of the definition of B is
convergent everywhere on Z and defines a uniformly continuous function on Z .
p p
Note that, obviously, B is the class of all functions that could be represented by
‘descending factorial’ power series with p-adic integer coefficients, that is, f ∈B if
and only if f(x)= ∞ b xi, (b ∈Z ), where x0 =1, xi =x(x−1)···(x−i+1).
|     |     |     | i=0 i | i p |     |     |     |
| --- | --- | --- | ----- | --- | --- | --- | --- |
The class B is enPdowed with a non-Archimedean norm max z∈Z kf(z)k , which
p p
| defines | a metric | D p on                | B. The | following | is proved   | in [5]: |     |
| ------- | -------- | --------------------- | ------ | --------- | ----------- | ------- | --- |
| • B⊂L   |          | , i.e., all functions |        | of B are  | compatible; |         |     |
1
• B is a completion (with respect to the metric D ) of the class P of all
p
| polynomials |     | over | Z ; |     |     |     |     |
| ----------- | --- | ---- | --- | --- | --- | --- | --- |
p
Z
• the class C of all analytic on p functions that could be represented by
convergent power series with coefficients of Z , is a proper subclass of B;
p
B is closed with respect to addition, multiplication, compositions, and deriva-
•
| tions | of  | functions. |     |     |     |     |     |
| ----- | --- | ---------- | --- | --- | --- | --- | --- |

We stress that, in a contrast to the class C, which consists of analytic functions,
the class B is closed under compositions of functions. Further we intensively use
| this | property | without |     | special | remarks. |     |     |     |     |     |     |
| ---- | -------- | ------- | --- | ------- | -------- | --- | --- | --- | --- | --- | --- |
Despite among B-functions there exist functions that are not analytic on Z
p
(e.g., the function ∞ i! x = ∞ xi), all B-functions are analytic on all balls of
|       |      |      | i=0                          | i   |            | i=0 |         |        |     |     |     |
| ----- | ---- | ---- | ---------------------------- | --- | ---------- | --- | ------- | ------ | --- | --- | --- |
| radii | less | than | 1; nPamely,(cid:0)th(cid:1)e |     | foPllowing |     | theorem | holds: |     |     |     |
5.5 Theorem (Taylor theorem for B-functions). For every f ∈B, a,h∈Z
p
| and | k =1,2,3,...             |     | the | following | equality |        | holds:  |     |         |             |     |
| --- | ------------------------ | --- | --- | --------- | -------- | ------ | ------- | --- | ------- | ----------- | --- |
|     |                          |     |     |           |          | f′′(a) |         |     | f′′′(a) |             |     |
|     | f(a+pkh)=f(a)+f′(a)·pkh+ |     |     |           |          |        | ·p2kh2+ |     |         | ·p3kh3+···, |     |
(5.5.1)
|     |     |     |     |     |     |     | 2!  |     | 3!  |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
th
where, as usual, f(j)(a) stands for the j derivative of the function f at the point
f(j)(a)
| a∈Z | .   | Moreover, | all |     | are p-adic |     | integers, | j   | =0,1,2,.... |     |     |
| --- | --- | --------- | --- | --- | ---------- | --- | --------- | --- | ----------- | --- | --- |
p
j!
| Proof. | We  | prove | the second |     | claim | of the | theorem |     | first: |     |     |
| ------ | --- | ----- | ---------- | --- | ----- | ------ | ------- | --- | ------ | --- | --- |
5.6 Lemma. Under conditions of Theorem 5.5, all f(j)(a) are p-adic integers.
j!
Proof of Lemma 5.6. As we have demonstrated in [5], for every f ∈ B and every
x∈Z
p
|     |     |     |     |        |     | ∞   |         | ∆if(x) |     |     |         |
| --- | --- | --- | --- | ------ | --- | --- | ------- | ------ | --- | --- | ------- |
|     |     |     |     | f′(x)= |     |     | (−1)i+1 |        | ,6  |     | (5.6.1) |
i
Xi=1
x x
where ∆ is a difference operator; ∆f(x)=f(x+1)−f(x). Thus, as ∆ = ,
i i−1
(−1)i+1a
from (5.4.1) we have f′(x)= ∞ x ∞ k+i and further by(cid:0)in(cid:1)duc(cid:0)tion(cid:1),
|     |     |     |     |     | k=0 | k                | i=1 |     | i   |     |     |
| --- | --- | --- | --- | --- | --- | ---------------- | --- | --- | --- | --- | --- |
|     |     |     |     |     | P   | (cid:0) (cid:1)P |     |     |     |     |     |
∞
|     |     |          |      | x                 |            |     | a                                 |      |     |     |     |
| --- | --- | -------- | ---- | ----------------- | ---------- | --- | --------------------------------- | ---- | --- | --- | --- |
|     |     | f(n)(x)= |      |                   |            |     | k+i1+i2+···+in(−1)n+i1+i2+···+in. |      |     |     |     |
|     |     |          |      | (cid:18)k(cid:19) |            |     | i ·i                              | ···i |     |     |     |
|     |     |          | Xk=0 |                   | X,...,in≥1 |     | 1                                 | 2    | n   |     |     |
i1,i2
However,
|     |                  | a                                |           |     |     |     |     | ∞    |                  | a           |     |
| --- | ---------------- | -------------------------------- | --------- | --- | --- | --- | --- | ---- | ---------------- | ----------- | --- |
|     |                  | k+i1+i2+···+in(−1)n+i1+i2+···+in |           |     |     |     |     |      |                  | k+s         |     |
|     |                  |                                  |           |     |     |     | =   |      |                  | (−1)n+s,    |     |
|     |                  |                                  | i ·i ···i | n   |     |     |     |      |                  | i ·i ···i n |     |
|     | i1,i2 X,...,in≥1 |                                  | 1 2       |     |     |     |     | Xs=n | i1,i2 X,...,in≥1 | 1 2         |     |
i1+i2+...+in=s
(5.6.2)
|            | a          |      | a s!          |         |       |         | (i1+i2+···+in)! |            |     | a          |           |
| ---------- | ---------- | ---- | ------------- | ------- | ----- | ------- | --------------- | ---------- | --- | ---------- | --------- |
| and        | k+s        | =    | k+s           | ∈Z      | since | both    |                 |            | ∈Z  | and k+s ∈Z | , see the |
|            | i1·i2···in |      | s! i1·i2···in |         | p     |         |                 | i1·i2···in |     | (k+s)!     | p         |
| definition |            | of a | B-function    | (5.4.1) |       | for the | latter.         | Thus,      | the | sum        |           |
a
|     |     |     |     |     |     |     |     | k+s | (−1)n+s |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- |
|     |     |     |     | σ = |     |     |     |     |         |     |     |
s
|     |     |     |     |     |                  |     | i ·i | ···i n |     |     |     |
| --- | --- | --- | --- | --- | ---------------- | --- | ---- | ------ | --- | --- | --- |
|     |     |     |     |     | i1,i2 X,...,in≥1 |     | 1    | 2      |     |     |     |
i1+i2+...+in=s
6 However,it is well known that whenever the left-hand side is convergent, it convergesto f ′ (x)

a a
in the right-hand side of (5.6.2) is a p-adic integer. Moreover, as k+s = k+s
i1·i2···in j1·j2···jn
whenever j ,j ,...,j is a permutation of i ,i ,...,i , the sum σ is a multiple of
|     |          | 1 2  | n    |        |     |        | 1 2 |     | n   | s   |
| --- | -------- | ---- | ---- | ------ | --- | ------ | --- | --- | --- | --- |
| n!, | i.e., σs | ∈Z . | This | proves | the | lemma. |     |     |     |     |
p
n!
The rest of the proof of the theorem follows from a general result of Y. Amice,
[1]: The result implies that any B-function is analytic of order 1; this constitutes
| the | first claim | of  | Theorem |     | 5.5. |     |     |     |     |     |
| --- | ----------- | --- | ------- | --- | ---- | --- | --- | --- | --- | --- |
Indeed, according to [1, Ch. III, Sec. 10, Th. 3, Cor. 1(c)] the function f(x) =
∞ a ·i! x (a ∈Q ) is locally analytic of order n on Z (that is, f(a+pnh) =
|     | i   |     | i   | p   |     |     |     |     | p   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| i=0 |     | i   |     |     |     |     |     |     |     |     |
pinhi(cid:0)f(n(cid:1))(a)
| P∞  |     |     | for h∈Z |     | ) if and | only | if  |     |     |     |
| --- | --- | --- | ------- | --- | -------- | ---- | --- | --- | --- | --- |
| i=0 |     | i!  |         | p   |          |      |     |     |     |     |
P
|     |     |     |                |     | i   |            | 1    |      |          |     |
| --- | --- | --- | -------------- | --- | --- | ---------- | ---- | ---- | -------- | --- |
|     |     |     | lim            |     | ·   | 1−         | −log | ka k | =+∞,     |     |
|     |     |     |                |     |     | pn(cid:19) |      | p i  | p        |     |
|     |     |     | i→∞(cid:18)p−1 |     |     | (cid:18)   |      |      | (cid:19) |     |
which obviously holds with n=1 for any B-function f in force of the definition of
| the | class | B, see | (5.4.1). |      |        |        |          |     |     |     |
| --- | ----- | ------ | -------- | ---- | ------ | ------ | -------- | --- | --- | --- |
| Now | we    | state  | the      | main | result | of the | section. |     |     |     |
5.7 Theorem. Let the function f lie in B. The function f is ergodic on the
|     |     |     |     |     |     | 7   | p−r |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
sphere S p−r (y) of sufficiently small radius if and only if one of the following
| alternatives |          | holds:          |         |        |                |       |          |        |     |     |
| ------------ | -------- | --------------- | ------- | ------ | -------------- | ----- | -------- | ------ | --- | --- |
| 1.           | Whenever | p               | is odd, | then   | simultaneously |       |          |        |     |     |
|              | •        | f(y)≡y          | (mod    | pr+1), |                |       |          |        |     |     |
|              | •        | f′(y) generates |         | the    | whole          | group | of units | modulo | p2. |     |
| 2.           | Whenever | p=2,            |         | then   | simultaneously |       |          |        |     |     |
|              | •        | f(y)≡y          | (mod    | 2r+1), |                |       |          |        |     |     |
|              | •        | f(y)6≡y         | (mod    | 2r+2), |                |       |          |        |     |     |
|              | •        | f′(y)≡1         | (mod    | 4).    |                |       |          |        |     |     |
Proof. As it immediately follows from Theorem 5.5, for every g∈B and all k∈Z ,
p
| k =1,2,3,... |     | the | following |     | equality | holds |     |     |     |     |
| ------------ | --- | --- | --------- | --- | -------- | ----- | --- | --- | --- | --- |
g(a+pkh)=g(a)+g′(a)·pkh+p2kh2·gˆ(h), (5.7.1)
| for | a suitable | C-function |     | gˆ  | of variable |     | h. 8 |     |     |     |
| --- | ---------- | ---------- | --- | --- | ----------- | --- | ---- | --- | --- | --- |
Since f(y)=y+prz for a suitable z ∈Z in view of Proposition 5.1, we deduce
p
| from | (5.7.1) | that | the | following | equalities |     | hold: |     |     |     |
| ---- | ------- | ---- | --- | --------- | ---------- | --- | ----- | --- | --- | --- |
f(y+prs+pr+1S)=f(y)+(prs+pr+1S)·f′(y)+p2r·(s+pS)2·wˆ(s+pS)=
y+prz+prs·f′(y)+pr+1S·f′(y)+p2r·v(s)+p2r+1·w(S),
(5.7.2)
1
| 7 p −r<1 | in  | case p>3, |     | and p −r< |     | in case | p≤3 |     |     |     |
| -------- | --- | --------- | --- | --------- | --- | ------- | --- | --- | --- | --- |
p
| 8   |     |     |     |     |     |     |     |     | 2k·g∈B |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ------ | --- |
Of course, coefficients of series (5.4.1) that represents the function p depend also on a
| and | k, but | this is of | no importance |     | at  | the moment |     |     |     |     |
| --- | ------ | ---------- | ------------- | --- | --- | ---------- | --- | --- | --- | --- |

where v, wˆ and w are C-functions in the respective variables (note that we have
used (5.7.1) twice; with g=f, a=y, pkh=prs+pr+1S, for the first time, and with
g =w, a=s, pkh=pS), for the second time. Note that w depends also on s, yet
| this is of | no importance |     | in future | argument. |     |     |     |
| ---------- | ------------- | --- | --------- | --------- | --- | --- | --- |
| Iterating  | (5.7.2)       | we  | obtain    |           |     |     |     |
p−2
fp−1(y+prs+pr+1S)=y+prz (f′(y))i+prs·(f′(y))p−1+pr+1S·(f′(y))p−1+
Xi=0
|     |     |     |     |     | p2r·v˘(s)+p2r+1·w˘(S), |     | (5.7.3) |
| --- | --- | --- | --- | --- | ---------------------- | --- | ------- |
for suitable v˘ and w˘, which are B-functions now (since they are obtained with the
| use of compositions |     | of  | C-functions). |     |     |     |     |
| ------------------- | --- | --- | ------------- | --- | --- | --- | --- |
Now, to satisfy condition (2) of Lemma 5.4, the ball y+prs+pr+1Z must be
p
invariant under action of fp−1, and fp−1 must act ergodically on this ball. However,
| 5.7.3 implies | that | the | ball is invariant | if and only | if  |     |     |
| ------------- | ---- | --- | ----------------- | ----------- | --- | --- | --- |
p−2
|     |     | σ(z,s)=z | (f′(y))i+s·(f′(y))p−1≡s |     |     | (mod p). | (5.7.4) |
| --- | --- | -------- | ----------------------- | --- | --- | -------- | ------- |
Xi=0
Assuming the ball is invariant, we have σ(z,s)=s+p·γ(z,s) for a suitable p-adic
integer γ(z,s). So, having s fixed, from 5.7.3 we see under this assumption that
fp−1(y+prs+pr+1S)=y+prs+pr+1·(γ(z,s)+S·(f′(y))p−1+pr−1·v˘(s)+pr·w˘(S));
Thus, to satisfy condition (2) of Lemma 5.4, the following B-function
|     |     | G (S)=γ(z,s)+S·(f′(y))p−1+pr−1·v˘(s)+pr·w˘(S) |     |     |     |     | (5.7.5) |
| --- | --- | --------------------------------------------- | --- | --- | --- | --- | ------- |
z,s
| in variable | S   | must be | ergodic | on Z . |     |     |     |
| ----------- | --- | ------- | ------- | ------ | --- | --- | --- |
p
However, B-functions (inparticular, polynomials with p-adicinteger coefficients)
[5].9
that are ergodic on Z are completely characterized in We state the result as
p
| the following |     | lemma. |     |     |     |     |     |
| ------------- | --- | ------ | --- | --- | --- | --- | --- |
5.8 Lemma. A B-function is ergodic on Z if and only if it is transitive modulo
p
| p3 for p∈{2,3}, |     | or modulo | p2, | otherwise. |     |     |     |
| --------------- | --- | --------- | --- | ---------- | --- | --- | --- |
Hence, if r > 1 in case p > 3, or if r > 2 in case p ≤ 3, we conclude that the
Z
B-function G (S) of (5.7.5) is ergodic on if and only if the polynomial
|     | z,s |     |     | p   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
(S)=γ(z,s)+pr−1·v˘(s)+S·(f′(y))p−1
|     |     | L   | z,s |     |     |     | (5.8.1) |
| --- | --- | --- | --- | --- | --- | --- | ------- |
of degree 1 in variable S is transitive modulo p2 for p>3, or modulo p3 for p≤3.
9 As for polynomials with integer coefficients, M. V. Larin was the first who gave the character-
ization in the beginning of 1980 th . He used different terminology and techniques and published
hisresultin[19]onlyin2002.AlsothecharacterizationforpolynomialsoverZ p withoddpcould
be derived from a general study of cycle structure of polynomial mappings in [13]

Necessary and sufficient conditions providing the polynomial α+β·x∈Z [x] is
p
transitive modulo pk for k≥2 are well known, see e.g. [18, Section 3.2.1]. We again
state the result as the lemma.
5.9 Lemma. The polynomial α+β·x ∈ Z [x] is transitive modulo pk for some
p
k≥2 (equivalently, for all k=1,2,...)10 if and only if the following conditions hold
simultaneously:
• α6≡0 (mod p);
• β ≡1 (mod p) for odd p, and β ≡1 (mod 4) for p=2.
From this lemma in view of (5.8.1) we immediately conclude that f′(y) 6≡ 0
(mod p). Now 5.7.2 immediately implies that to satisfy condition (1) of Lemma
5.4, the mapping s7→z+sf′(y) (mod p) must cyclically permute elements of the
multiplicative group (i.e., the whole group of units) (Z/pZ)∗ of the field Z/pZ.
Hence,z≡0 (mod p)(thatis,f(y)≡y (mod pr+1))sinceotherwises7→0 (mod p)
for s≡− z (mod p). From this moment we start considering the two cases p=2
f′(y)
and p>2 separately.
Case 1: p>2. In this case the mapping s7→sf′(y) (mod p) cyclically permutes
elements of (Z/pZ)∗ if and only if f′(y) is a primitive element of the field Z (that
p
is, f′(y) generates the cyclic group (Z/pZ)∗).
Whenever this holds, each ball y+prs+pr+1Z , s∈{1,2,...,p−1} is invariant
p
under actionof fp−1 in view of (5.7.4). Moreover, since z≡0 (mod p), in case f′(y)
is primitive modulo p we have that σ(z,s) ≡ s·(f′(y))p−1 (mod p2) and whence
γ(z,s) ≡ bs (mod p), where (f′(y))p−1 = 1+pb, b ∈ Z (see (5.7.4) and the text
p
thereafter for the definition of σ(z,s) and γ(z,s)).
Now, the polynomial (5.8.1) in variable S is ergodic on Z (and so condition (2)
p
of Lemma 5.4 is satisfied) if and only if b 6≡0 (mod p), see Lemma 5.9. Yet this
means that f′(y) must be a generator of the multiplicative group (Z/p2Z)∗.
Case 2: p=2. In this case the sphere S 2−r (y) = y+2r+2r+1Z 2 is a ball, see
(5.0.1). Moreover, the above condition f′(y) 6≡ 0 (mod p) means that f′(y) ≡ 1
(mod 2), and so the condition that the mapping s 7→ sf′(y) (mod p) is a single
cycle permutation on the multiplicative group (Z/pZ)∗, which just means that
z+f′(y)≡1 (mod 2) in this case, is automatically satisfied since we have already
proved that z ≡0 (mod p), (i.e., z =pc for suitable c∈Z ) for any p.
p
Further, the condition that the polynomial L (S) in variable S is transitive
z,s
modulo p3 implies that f′(y) ≡ 1 (mod 4), see (5.8.1) and Lemma 5.9. That is,
f′(y) = 1+4b for some b ∈ Z . Hence γ(z,s) = c+2b (see (5.7.4) and the text
2
thereafter), so in view of (5.8.1) and Lemma 5.9, to provide the polynomial L (S)
z,s
istransitivemodulo8,mustbec≡1 (mod 2);thatis,f(y)=y+2rz=y+2r+1c6≡y
(mod 2r+2). This proves Theorem 5.7.
10 So in view of Theorem 1.2, the lemma states necessary and sufficient conditions providing a
polynomial of degree 1 over Z is ergodic on Z : It must be transitive modulo p for odd p, or
p p
modulo 4 for p=2.

The first important consequence of Theorem 5.7 is a solution of the problem of
| A. Khrennikov | mentioned | in Section | 1:  |     |     |
| ------------- | --------- | ---------- | --- | --- | --- |
5.10 Proposition. The perturbed monomial mapping f: x 7→ xℓ+q(x), where
q(x) = pr+1u(x) for some function u ∈ B (e.g., for a polynomial u(x) ∈ Z [x]) is
p
ergodic on the sphere S p−r (1) (where r > 1) if and only if ℓ is a generator of the
(Z/p2Z)∗.
| multiplicative | group |     |     |     |     |
| -------------- | ----- | --- | --- | --- | --- |
Proof. Immediately follows from Theorem 5.7 with the only exception of the case
p = 3 and r = 2. To handle this case, some extra efforts should be undertaken.
| Namely, | for p=3 in | view of Theorem | 5.5 one | obtains |     |
| ------- | ---------- | --------------- | ------- | ------- | --- |
f2(1+3rs+3r+1S)=f2(1)+(3rs+3r+1S)·f′(f(1))·f′(1)+
1
(3rs+3r+1S)2·(f′′(f(1))·(f′(1))2+f′(f(1))·f′′(1))+33r+1·wˆ(S), (5.10.1)
2
where wˆ(S) is a B-function in variable S. Now taking f(x) =xℓ+3r+1q(x), from
| (5.10.1) | we obtain |     |     |     |     |
| -------- | --------- | --- | --- | --- | --- |
f2(1+3rs+3r+1S)=1+(ℓ+1)3r+1u(1)+(3rs+3r+1S)·ℓ2+
1
(3rs+3r+1S)2·ℓ2(ℓ−1)(ℓ+1)+32r+1v(s)+32r+2w(S), (5.10.2)
2
where v and w are B-functions in variables s and S, respectively. However, ℓ must
be primitive modulo 3 (see Case 2 of the proof of Theorem 5.7); so ℓ≡2 (mod 3).
|     | ℓ2  |     | Z.  |     |     |
| --- | --- | --- | --- | --- | --- |
Hence, = 1+3b for a suitable b ∈ Also, ℓ(ℓ−1)(ℓ+1) is a multiple of 3;
| combining | this altogether | with (5.10.2) | we obtain: |     |     |
| --------- | --------------- | ------------- | ---------- | --- | --- |
f2(1+3rs+3r+1S)=1+3rs+3r+1·(b+(ℓ+1)·u(1)+Sℓ2+
3r·v˘(s)+3r+1·w˘(S)), (5.10.3)
for suitable B-functions v˘ and w˘. Now we must check whether the B-function
L(S)=b+(ℓ+1)·u(1)+Sℓ2+3r·v˘(s)+3r+1·w˘(S)
isergodiconZ ;cf.(5.7.5)wheretheresiduetermispr·w˘(S)ratherthan3r+1·w˘(S)
3
as in the case under consideration. The reason for this is that now extra factor 3
in the fourth term of 5.10.2 arises because of the multiplier ℓ(ℓ−1)(ℓ+1).
Applying Lemmas 5.8 and 5.9 to the B-function L in variable S we see that L
is ergodic on Z if and only if b 6≡ 0 (mod 3) (since (ℓ+1)q(1) ≡ 0 (mod 3); we
p
remind that ℓ ≡ 2 (mod 3)). Thus, we finally conclude that ℓ must be primitive
| modulo | p2. |     |     |     |     |
| ------ | --- | --- | --- | --- | --- |
Theorem 1.3,
| There | are some more | consequences | of Theorem | 5.7. To start | with, |
| ----- | ------------- | ------------ | ---------- | ------------- | ----- |
which is stated in Section 1, becomes now obvious in view of Theorem 5.7 and
| Corollary   | 5.2.      |             |          |     |     |
| ----------- | --------- | ----------- | -------- | --- | --- |
| Yet another | immediate | consequence | follows: |     |     |

y∈Z
5.11 Corollary. Let be a fixed point of the function f ∈B, and let p be odd.
p
Then, f is ergodic on all spheres around y of sufficiently small radii if and only if
f is ergodic on some sphere around y of a sufficiently small radius.
Some known results on ergodicity of polynomial mappings also follow from
Theorem 5.7. For instance, [11] concerns ergodicity of simple polynomial mappings
azℓ
M : z 7→ on spheres, where ℓ > 0 is rational integer, a ∈ Z . From Hensel’s
| a,ℓ |     |     |     |     |     |     | p   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
Lemma it follows that whenever ℓ 6≡ 1 (mod p) and a ∈ B (1), the mapping
p−1
M has a unique fixed point x ∈ B (1) (see [11, Lemma 8.2]). Under these
| a,ℓ |     |     | 0   | p−1 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
assumptions, from Theorem 5.7 it immediately follows that M is ergodic on
a,ℓ
p2,
S p−r (x ) (for p odd) if and only if a·ℓ is primitive modulo that is, if and only if
0
ℓ is primitive modulo p2 since a≡1 (mod p) by the assumption; cf. [11, Theorem
8.4]. Similarly, the translation T : z 7→ az+b, with a,b ∈ Z , has a fixed point
|     |     |     | a,b |     |     | p   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
y = b ∈Q whenever a6=1. In case y∈Z , Theorem 5.7 yields T is ergodic on
| 0 1−a | p   |     |     |     | p   |     | a,b |     |
| ----- | --- | --- | --- | --- | --- | --- | --- | --- |
S (y) if and only if a is primitive modulo p2, cf. [11, Theorem 7.3].11
p−r
InviewofTheorem5.7itisobviousthattheseresultsremaintrueina‘perturbed
form’, that is, for mappings z 7→M (z)+pr+1v(z) and z 7→T +pr+1v(z), where
|     |     |     | a,ℓ |     |     | a,b |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
v is an arbitrary polynomial over Z (or even a B-function), despite in this case x
|     |     |     | p   |     |     |     |     | 0   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
(respectively, y ) are not necessarily fixed points of the corresponding mappings.
0
Some important functions (for instance, some compatible integer-valued poly-
nomials over Q ; i.e., those polynomials, which have not necessarily integer p-adic
p
coefficients, that map Z into itself, and that satisfy Lipschitz condition with a
p
constant 1 everywhere on Z ) do not lie in B. However, they lie in a wider class
p
A, which is also introduced and studied in [5]: By the definition, the function
f: Z →Z lies in A if and only if f is compatible (i.e., satisfies Lipschitz condi-
| p   | p   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
tion with a constant 1), and pnf ∈B for some non-negative rational integer n. It
|              |         | Theorem |     | 5.7 remains | true | for A-functions. |     |     |
| ------------ | ------- | ------- | --- | ----------- | ---- | ---------------- | --- | --- |
| is important | to note | that    |     |             |      |                  |     |     |
Namely, since f = 1 f ¯ for a suitable B-function f ¯ and suitable non-negative
pn
rationalinteger n, fromTheorem 5.5we immediately conclude that Taylor theorem
| for every | A-function | f holds | in the | following | form: |     |     |     |
| --------- | ---------- | ------- | ------ | --------- | ----- | --- | --- | --- |
5.12 Theorem (Taylor theorem for A-functions). For every f ∈A, a,h∈Z
p
and k = 1,2,3,... the function f(a+pkh) in variable h could be represented via
| convergent               | Taylor | series |     |        |         |             |     |          |
| ------------------------ | ------ | ------ | --- | ------ | ------- | ----------- | --- | -------- |
|                          |        |        |     | f′′(a) |         | f′′′(a)     |     |          |
| f(a+pkh)=f(a)+f′(a)·pkh+ |        |        |     |        | ·p2kh2+ | ·p3kh3+···. |     | (5.12.1) |
|                          |        |        |     | 2!     |         | 3!          |     |          |
f(j)(a)
Note that are not necessarily p-adic integers now; however, in view of the
j!
f(j)(a)k
second claim of Theorem 5.5, k ≤pn for all j =0,1,2,.... Moreover, f′(a)
j! p
is a p-adic integer: It is not difficult to prove that a derivative of a compatible
function is a p-adic integer at any point the derivative exists, see e.g. [5].
11
We note however that we prove not exactly the same results as in [11] since we impose
| conditions | that are slightly | different | from | the ones | in [11]. |     |     |     |
| ---------- | ----------------- | --------- | ---- | -------- | -------- | --- | --- | --- |

Thus, we can re-write key equation 5.7.1 of Theorem 5.7 in the following form:
g(a+pkh)=g(a)+g′(a)·pkh+p2k−n·h2·gˆ(h), (5.12.2)
where gˆ∈C and k is sufficiently large (to make 2k−n positive). Then from (5.7.2)
we obtain (for a sufficiently large r) that
f(y+prs+pr+1S)=f(y)+(prs+pr+1S)·f′(y)+p2r−n·(s+pS)2·wˆ(s+pS)=
y+prz+prs·f′(y)+pr+1S·f′(y)+p2r−n·v(s)+p2r+1−n·w(S), (5.12.3)
where v, wˆ and w are C-functions in the respective variables. Now we assume that
r is so large that 2r−n≥r+3 and finish the proof in the same way as in the one
of Theorem 5.7. Note that now how small the sphere S p−r (y) must be to satisfy
the theorem depends not only on p (as it is in case of Theorem 5.7) but also on n,
i.e., on the function f.
Now in the same manner we could re-state the rest of results of the section for
A-functions rather than for B-functions. We omit details.
We note in conclusion that Theorems 5.5 and 5.12 imply that despite a B-
function (or, an A-function) f may be non-analytic on Z , it is analytic on every
p
ball a+pZ ; that is, f is locally analytic of order 1, in terminology of [22].
p
6. DISCUSSION
Main results of the paper are Theorem 1.2, which characterizes measure-preserving
(or ergodic) transformations of the space of p-adic integers Z , and Theorem 5.7,
p
which characterizes ergodic transformations of a p-adic sphere, and which gives
a solution to the problem of A. Khrennikov mentioned in the introduction. All
the transformations are assumed to be compatible, that is, satisfying Lipschitz
condition with a constant 1 (the latter class is denoted via L ).
1
To demonstrate the importance of Theorem 1.2 for the p-adic ergodic theory, we
use for some time the already mentioned mappings, translations T : z 7→ az+b
a,b
and simple polynomial mappings M : z 7→ azℓ as running examples, since these
a,ℓ
mappings have seemingly attracted certain attention in the p-adic ergodic theory:
We already have refer to [11] in this connection. Also, paper [12] considers the
ergodicity of the mapping M a : z 7→ az on the sphere S p−1 (0) in connection with
a distribution modulo pn of Fibonacci numbers. In [21] ergodic decompositions of
continuous automorphisms of the additive group Z were studied; the latter are of
p
the form M for a∈S (0).
a 1
We see the role Theorem 1.2 (together with Note 5.3, with notes that precede
Note 5.3, and with Lemma 5.4) plays in study of ergodicity of mappings on spheres
andballs,asfollows:Theseresultsactlikeabridgeconnectingtogetherresultsfrom
thep-adicergodictheorywiththenumber-theoreticresultsconcerningresiduerings
Z/pnZ.
For instance, Theorem 1.2 implies that the translation T is ergodic on Z
a,b p
if and only if the mapping T¯ : z 7→ az+b (mod pn) is transitive for all n =
a,b

1,2,.... However, the latter mapping is the recurrence law of the so-called ‘linear
congruential generator’, which isvery well known tocomputer scientists, andwhich
isoftenusedinsoftwaretoproducepseudorandomsequences, see[18,Section3.2.1].
In the latter case it is important that the period of the sequence is a maximum
possible, i.e., pn. We already have quoted the corresponding criterion during the
proof of Theorem 5.7, see Lemma 5.9 there; here we mention only that this Lemma
is a 40-year old result of Hull and Dobell, see [18, Section 3.2.1, Theorem A].
Moreover, using the same approach (and Lemma 5.4) we immediately conclude
that the translation M is ergodic on the sphere S (0) if and only if a is a
|     |     | a   |     |     | p−r |     |
| --- | --- | --- | --- | --- | --- | --- |
generator of the multiplicative group Z/pnZ for all n= 1,2,.... Again, it is well-
known (the result goes back to Gauss, see [18, Section 3.2.1, Theorem B, Exercise
12]) that this holds if and only if a is primitive modulo p, and ap 6≡ 1 (mod p2);
that is, if and only if a is a generator of the cyclic group (Z/p2Z)∗. Now cf. [12,
| Theorem | 1] and [11, | Theorem | 7.2]. |     |     |     |
| ------- | ----------- | ------- | ----- | --- | --- | --- |
Another use of Theorem 1.2 is that it brings a number of examples of ergodic
transformations of balls and spheres, and moreover, invokes earlier results in order
to obtain complete characterizations (in various forms) of ergodic transformations
of the space Z . Actually, in [3, 5, 7, 9, 8] we have proved a number of results
p
on transitivity of compatible mappings modulo pn for all n. That is, in view of
Theorem 1.2 these are statements about ergodicity of the mappings. Among them,
| the following | results | are of | interest: |     |     |     |
| ------------- | ------- | ------ | --------- | --- | --- | --- |
• ‘Closed’ form of ergodic functions: For arbitrary v ∈ L , the function
1
Z
f(x)=1+x+p·(v(x+1)−v(x)) is ergodic on p ; in case p=2 the converse
is true: Any ergodic function f ∈L is of the form f(x)=1+x+2·(v(x+1)−
1
| v(x)), | for a suitable | v   | ∈L . |     |     |     |
| ------ | -------------- | --- | ---- | --- | --- | --- |
1
• Representation via Mahler’s series: For p=2 the function f: Z →Z is
p p
| compatible12 | and | ergodic | on Z if | and only | if  |     |
| ------------ | --- | ------- | ------- | -------- | --- | --- |
p
|     |     |           |     | ∞        |            | x   |
| --- | --- | --------- | --- | -------- | ---------- | --- |
|     |     | f(x)=1+x+ |     | c ·p⌊log | p (i+1)⌋+1 | ,   |
i
(cid:18)i(cid:19)
Xi=1
for suitable c ∈ Z . For p 6= 2 the conditions remain sufficient, and not
|     | i   | p   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
necessary.
• Ergodicity of polynomials over Q : A polynomial f(x)∈Q [x] of degree
|     |     |     |     | p   |     | p   |
| --- | --- | --- | --- | --- | --- | --- |
d with rational (and not necessarily integer) coefficients is integer-valued (i.e.,
| f(Z | Z   |     |     |     | Z   |     |
| --- | --- | --- | --- | --- | --- | --- |
p ) ⊂ p )) compatible, and ergodic on p if and only if f takes values
in Z at the points 0,1,...,p⌊log d⌋+3−1, and the mapping z 7→ f(z) mod
|     | p   |     | p   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
p⌊log d⌋+3 is compatible and transitive on the residue ring Z p⌊log d⌋+3Z. Thus,
|     | p   |     |     |     |     | p   |
| --- | --- | --- | --- | --- | --- | --- |
to check whether the polynomial f(x) ∈ Q [x] is, simult(cid:14)aneously, integer-
p
valued, satisfies Lipschitz condition with a constant 1, and is ergodic, it is
dp3
| enough         | to evaluate | it     | at approximately |     | points. |     |
| -------------- | ----------- | ------ | ---------------- | --- | ------- | --- |
| 12 this means, | we recall,  | that f | lies in L1       |     |         |     |

Theorem 5.7 gives a complete description of B-functions that are ergodic on a
p-adic sphere. The class B (which is, loosely speaking, a closure in the sense of
Stone-Weierstrass theorem of the class P of all polynomials over Z ) contains the
p
class C of all functions that could be represented by everywhere convergent power
series over Z (thus, all C-functions are analytic on Z ). However, B is wider than
p p
C, a B-function is not necessarily analytic on Z .
p
With the use of Theorem 5.7 we immediately obtain a number of examples of
various functions that are ergodic on a p-adic sphere: For instance, whenever a
positive rational integer ℓ generates modulo p2 the whole group of units of the
residue ring Z/p2Z, the functions 1+ℓ·(−1+x+p2·v(x)) and ℓ·(ax+ax−2a)+1
are ergodic on all (sufficiently small) spheres around 1, for every a ∈ 1+p2Z
p
and every B-function v (say, for v being a polynomial over Z ); accordingly, the
p
functions ℓ·x+ln (1+p2x) and ℓ·x are ergodic on all (sufficiently small) spheres
p 1+p2x
around 0 (here ln stands for the p-adic logarithm).
p
With respect to the problem of A. Khrennikov on ergodicity of perturbed
monomial mappings on spheres, it worth notice that in virtue of Theorem 5.7
the answer for the problem is affirmative if the perturbations are ‘p-adically small’
B-functions (and even A-functions), and not only ‘p-adically small’ polynomials
over Z , as in the original statement of the problem: e.g., xℓ+1(xp−x)2.
p p
Also, with the use of the above mentioned criterion of ergodicity for B-functions
on Z (see Lemma 5.8) we immediately conclude that the following functions are
p
ergodic on Z
p
: ax+ax with a∈1+pZ
p
, 1+x+
1+
p3
px
, 1+x+p3·(1+px)1+ 1 px, etc.
Some important functions (e.g., the above mentioned compatible and integer-
valued polynomials over Q ) do not lie in B. However, they lie in a wider class A:
p
By the definition, f ∈A if and only if f is compatible and pnf ∈B for some non-
negative rational integer n. Theorem 5.7, as well as the consequences it implies,
remain true for A-functions. Here are examples of A-functions (which are not B-
functions) that are ergodic on all sufficiently small spheres around 0 (ℓ is the same
as above): ℓ·x+ln (1+p2x)+1(xp−x)2 and ℓ·x +1(xp−x)2.
p p 1+p2x p
We have demonstrated also that all A-functions (whence, all B-functions) are
locally analytic of order 1, in terminology of [22]. Within this context it would be
interesting to study whether it is possible to expand Theorem 5.7 to the class of
all compatible functions that are locally analytic of order n, n=1,2,....
ACKNOWLEDGMENTS
IamgratefultoProfessorAndreiKhrennikovfor(anumberof!)fruitfuldiscussions,
andalsoforhishospitalityduringmystayattheUniversity ofV¨axj¨o.Iamindebted
to Professor Franco Vivaldy for his stimulating questions, and to Professor Igor
Volovich for his interest to my area of research. Last, but not the lest, I wold like
to express my admire with Professor Branko Dragovich for his really great work
of organizing this excellent conference, the 2nd International Conference on p-adic
Mathematical Physics.

REFERENCES
1. Y. Amice. Interpolation p-adique. Bull. Soc. Math. France, 92:117–180,1964.
2. V. Anashin, A. Bogdanov, and I. Kizhvatov. ABC: A New Fast Flexible Stream Cipher,
Version 2. Available from http://crypto.rsuh.ru/papers/abc-spec-v2.pdf, 2005.
3. V. S. Anashin. Uniformly distributed sequences of p-adic integers. Mathematical Notes,
55(2):109–133,1994.
4. V. S. Anashin. Uniformly distributed sequences in computer algebra, or how to constuct
programgenerators of random numbers. J. Math. Sci., 89(4):1355–1390,1998.
5. V. S. Anashin. Uniformly distributed sequences of p-adic integers,II. Discrete Math. Appl.,
12(6):527–590,2002. A preprint available from http://arXiv.org/math.NT/0209407.
6. V. S. Anashin. On finite pseudorandom sequences. In Kolmogorov and contemporary
mathematics., pages 382–383, Moscow, June 2003. Russian Academy of Sciences, Moscow
State University. Abstracts of the Int’l Conference.
7. V. S. Anashin. Pseudorandomnumber generationby p-adic ergodic transformations. Avail-
able from http://arxiv.org/abs/cs.CR/0401030, January 2004.
8. V. S. Anashin. Pseudorandom number generation by p-adic ergodic transformations: An
addendum. Available from http://arxiv.org/abs/cs.CR/0402060, February 2004.
9. Vladimir Anashin. Uniformly distributed sequences over p-adic integers. In I. Shparlinsky
A. J. van der Poorten and H. G. Zimmer, editors, Number theoretic and algebraic methods
in computer science. Proceedings of the Int’l Conference (Moscow, June–July, 1993), pages
1–18.World Scientific, 1995.
10. Vladimir Anashin, Andrey Bogdanov, and Ilya Kizhvatov. Increasing
the ABC Stream Cipher Period. Technical report, ECRYPT, July 2005.
http://www.ecrypt.eu.org/stream/papersdir/050.pdf.
11. J. Bryk and C. E. Silva. Measurable dynamics of simple p-adic polynomials. Amer. Math.
Monthly, 112(3):212–232,2005.
12. Z. Coelho and W. Parry. Ergodicity of p-adic multiplications and the distribution of
Fibonacci numbers. In Topology, Ergodic Theory, Real Algebraic Geometry, number 2 in
Amer. Math. Soc. Transl. Ser. 2, pages 51–70.American Mathematical Society, Providence,
2001.
13. D. L.Desjardins and M. E.Zieve. On the structure of polynomialmappings modulo anodd
prime power. Available at http://arXiv.org/math.NT/0103046, 2001.
14. M. Gundlach, A. Khrennikov, and K.-O. Lindahl. Ergodicity on p-adic sphere. In German
OpenConferenceonProbability andStatistics,page61,UniversityofHamburg,March21–24
2000.
15. A.KhrennikovandK.-O.Lindahl. Onergodicbehaviorofp-adicdynamicalsystems. Infinite
Dimensional Analysis, Quantum Probability and Related Topics, 4(4):569–577,2001.
16. A. Yu. Khrennikov, K.-O. Lindahl, and M. Gundlach. Ergodicity in the p-adic framework.
In S. Albeverio, N. Elander, W. N. Everitt, and P. Kurasov, editors, Operator Methods in
Ordinary and Partial Differential Equations (S.Kovalevski Symproium, Univ. of Stockholm,
June2000),volume132ofOperator Methods: Advances andApplications.Birkh¨auser,Basel-
Boston-Berlin, 2002.
17. A. Yu. Khrennikov and M. Nilsson. p-adic deterministic and random dynamics. Kluver
Academic Publ., Dordrecht etc., 2004.
18. D. Knuth. The Art of Computer Programming, volume 2/Seminumerical Algorithms.
Addison-Wesley, Third edition, 1998.
19. M. V. Larin. Transitive polynomial transformations of residue class rings. Discrete Mathe-
matics and Applications, 12(2):141–154,2002.
20. K.Mahler.p-adicnumbersandtheirfunctions.CambridgeUniv.Press,1981.(2ndedition).
21. R. Oselies and H. Zieschang. Ergodische Eigenschaften der Automorphismen p-adischer
Zahlen. Arch. Math., 26:144–153,1975.
22. W. H. Schikhof. Ultrametric calculus. Cambridge University Press, 1984.