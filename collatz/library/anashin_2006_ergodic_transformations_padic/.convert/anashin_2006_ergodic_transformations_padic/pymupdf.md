# Ergodic Transformations in the Space of p-adic Integers

### Vladimir Anashin

Faculty of Information Security, Russian State University for the Humanities,

Kirovogradskaya Str., 25/2, Moscow 113534, Russia


Abstract. Let L1 be the set of all mappings f : Zp → Zp of the space of all p-adic integers
Zp into itself that satisfy Lipschitz condition with a constant 1. We prove that the mapping
f ∈L1 is ergodic with respect to the normalized Haar measure on Zp if and only if f induces
a single cycle permutation on each residue ring Z/p [k] Z modulo p [k], for all k = 1, 2, 3,.... The
multivariate case, as well as measure-preserving mappings, are considered also.

Results of the paper in a combination with earlier results of the author give explicit
description of ergodic mappings from L1. This characterization is complete for p = 2.

As an application we obtain a characterization of polynomials (and certain locally
analytic functions) that induce ergodic transformations of p-adic spheres. The latter result
implies a solution of a problem (posed by A. Khrennikov) about the ergodicity of a perturbed
monomial mapping on a sphere.

### 1. INTRODUCTION



Let L1 be the set of all functions f : Zp → Zp defined on (and valuated in) the
space Zp of all p-adic [1] integers that satisfy Lipschitz condition with a constant 1
with respect to the p-adic metric ∥·∥p: ∥f (x) - f (y)∥p ≤∥x - y∥p for all x,y ∈ Zp.
For p = 2 this class is of particular practical importance for computer science since
it includes all mappings combined of standard microprocessor instructions, such
as arithmetic ones (integer addition, multiplication, etc.) and bitwise logical ones
(such as AND, bitwise logical ‘and’; OR, bitwise logical ‘or’, etc.); see [5] and [4] for
details.

Any mapping f ∈L1 naturally induces a well-defined mapping f [¯] k = f mod
p [k] : Z/p [k] Z → Z/p [k] Z of the residue ring Z/p [k] Z into itself by letting f [¯] k(z) = f (z) mod
p [k], the least non-negative residue of f (z) modulo p [k] . That is, f [¯] k(z) is the smallest
non-negative rational integer v such that ∥v − f (z)∥p ≤ p [−][k] or, in other words,

¯
fk(z) = v0 + v1 · p + v2 · p [2] + ··· + vk−1 · p [k][−][1], whenever f (z) = v0 + v1 · p + v2 · p [2] +
··· + vk−1 · p [k][−][1] + ··· is a canonic p-adic representation of f (z); vi = δi(f (z)) ∈
{0, 1,...,p −1}, i = 0, 1, 2,.... In view of what has been just said, x ≡ y (mod p [k] ) for
x,y ∈ Zp means that ∥x - y∥p ≤ p [−][k] . We use the same notation in the multivariate
case also, i.e. for functions F : Z [n] [→] [Z][m][,] [(][m][ ≤] [n][)] [that] [satisfy] [Lipschitz] [condition]




[n] p [→] [Z] p [m]



case also, i.e. for functions F : Z [n] p [→] [Z] p [m][,] [(][m][ ≤] [n][)] [that] [satisfy] [Lipschitz] [condition]

with a constant 1.



1 throughout the paper p is a prime


Note that under this notation, the function f : Zp → Zp satisfy Lipschitz condition with a constant 1 if and only if f (x) ≡ f (y) (mod p [k] ) whenever x ≡ y
(mod p [k] ). Thus, functions that satisfy Lipschitz conditions with a constant 1 are
exactly those ones that preserve all congruences of the ring Zp; i.e., they map cosets
into cosets: f (a + p [k] Zp) ⊂ f (a)+ p [k] Zp for any a ∈ Zp and any k = 1, 2,....

In algebra, functions which preserve all congruences of an algebraic system are
called compatible; so throughout the paper we use for short the term ‘compatible’
instead of ‘satisfying Lipschitz condition with a constant 1’. Note that a coset
a + p [k] Zp of the ring Zp with respect to the ideal p [k] Zp is a ball of radius p [−][k] in the
space Zp. Hence, in our case compatible mappings are exactly ones that map balls
into balls. This is an exercise to prove that an analytic function which is defined
by a power series i=0 [a][i][x][i] [(with] [a][i] [∈] [Z][p] [for] [all] [i] [=] [0][,] [1][,] [2][,...][)] [that] [converges]

everywhere on Zp, is compatible. We denote this class of analytic functions via
C. Natural examples [�][∞] of these functions are polynomials over Z, certain p-adic



by a power series i=0 [a][i][x][i] [(with] [a][i] [∈] [Z][p] [for] [all] [i] [=] [0][,] [1][,] [2][,...][)] [that] [converges]

everywhere on Zp, is compatible. We denote this class of analytic functions via
C. Natural examples [�][∞] of these functions are polynomials over Zp, certain p-adic
logarithms (e.g., lnp(1 + px) = i=1 [(][−][1)][i][+1][ p][i] i [x][i] [),] [some] [rational] [functions] [(e.g.,]

1+1px [=] i=0 [(][−][1)][i][p][i][x][i][),] [etc.]

[�][∞]

[∞]



i=1 [(][−][1)][i][+1][ p][i] i [x][i]

[∞]



logarithms (e.g., lnp(1 + px) = i=1 [(][−][1)][i][+1] i [),] [some] [rational] [functions] [(e.g.,]

1+1px [=][ �] i [∞] =0 [(][−][1)][i][p][i][x][i][),] [etc.]

[�]

1.1 Definition. We say that f : Zp → Zp is bijective modulo p [k] whenever f mod p [k]



1.1 Definition. We say that f : Zp → Zp is bijective modulo p [k] whenever f mod p [k]
is a permutation of elements of the ring Z/p [k] Z; and we say that f is transitive
modulo p [k] whenever f mod p [k] is a permutation with a single cycle.

We say that the multivariate function F : Z [n] p [→] [Z] p [m] [(][m][ ≤] [n][)] [is] [balanced] [modulo]

p [k] whenever the induced mapping F [¯] k = F mod p [k] : (Z/p [k] Z) [n] → (Z/p [k] Z) [m] of the
corresponding Cartesian powers of the residue ring modulo p [k] satisfy the following
condition: For each v ∈ (Z/p [k] Z) [m] the cardinality # F [¯][−][1][(][v][)] [of] [the] [full] [preimage]



We say that the multivariate function F : Z [n]




[n] p [→] [Z] p [m]



condition: For each v ∈ (Z/p [k] Z) [m] the cardinality Fk [(][v][)] [of] [the] [full] [preimage]

F¯ [−][1][(][v][) =][ {][w][ ∈] [(][Z][/p][k][Z][)][n][ :] [F][¯][k][(][w][) =][ v][}][ of][ v][ does not depend on][ v][; that is # ¯][F][ −][1][(][v][) =]



k [−][1][(][v][) =][ {][w][ ∈] [(][Z][/p][k][Z][)][n][ :] [F][¯][k][(][w][) =][ v][}][ of][ v][ does not depend on][ v][; that is # ¯][F] k [ −][1]



Fk [(][v][) =][ {][w][ ∈] [(][Z][/p][k][Z][)][n] [F][k][(][w][) =][ v][}][ of][ v][ does not depend on][ v] [F] k [ −] [(][v][) =]

# F [¯] k [−][1][(][w][)] [for] [any] [two] [v,w][ ∈] [(][Z][/p][k][Z][)][m][.][2]

Further in the paper we say that the function f : Zp → Zp (or F : Z [n] p [→] [Z] p [m][)] [is]

measure-preserving whenever it preserves the unique Haar measure µp, which is
normalized so that the measure of the whole space is 1. Accordingly, we say that
f is ergodic whenever f is ergodic with respect to µp.

The paper study measure-preserving (in particular, ergodic) transformations of
the space of p-adic integers; within this context the paper is a contribution to the
theory of p-adic dynamical systems. The latter are of growing interest now because
of their possible applications in different areas: For instance, applications of the padic dynamics to physics, cognitive sciences, and neural networks are discussed
in [17]. Recently ergodic transformations of the space of 2-adic integers were
successfully applied to pseudorandom number generation for computer simulations
and especially for cryptography (stream cipher design), see [2], [10] as well as

[7, 8, 6]. The following theorem was announced in [5]:


1.2 Theorem. For m = n = 1, a compatible function F : Z [n] p [→] [Z] p [m] [is] [measure-]

preserving (or, accordingly, ergodic) if and only if it is bijective (accordingly,


2 We used the term equiprobable instead of balanced in [5]; however, the latter is more common
in cryptographic literature



k [−][1][(][w][)] [for] [any] [two] [v,w][ ∈] [(][Z][/p][k][Z][)][m][.][2]



Further in the paper we say that the function f : Zp → Zp (or F : Z [n] p




[n] p [→] [Z] p [m]


transitive) modulo p [k] for all k = 1, 2, 3,....

For n ≥ m, the function F is measure-preserving if and only if it is balanced
modulo p [k], for all k = 1, 2, 3,....


In the paper we prove this theorem, see Sections 2, 3 and 4. It worth notice here
that from further considerations it follows that a compatible measure-preserving
function F : Z [n] [→] [Z][n] [is] [an] [isometry,] [see] [Note] [2.5][.] [Theorem] [1.2] [in] [a] [combination]




[n] p [→] [Z] p [n]



function F : Z [n] p [→] [Z] p [n] [is] [an] [isometry,] [see] [Note] [2.5][.] [Theorem] [1.2] [in] [a] [combination]

with earlier results of the author on transitivity modulo p [k] (see [3], [5] and [9]) is
used further to obtain the following characterization of ergodic transformations of
spheres:


1.3 Theorem. Let f be a C-function (e.g., a polynomial over the ring Zp). In case
p odd, the mapping z �→ f (z) is an ergodic [3] transformation of each sufficiently
small sphere with a center at y ∈ Zp if and only if the following two conditions hold
simultaneously:


  - f (y) = y, and

  - the derivative f [′] (y) of the function f at the point y ∈ Zp generates modulo p [2]
the whole group of units (Z/p [2] Z) [∗] of the residue ring Z/p [2] Z. [4]


In case p = 2 no C-function exists such that the mapping z �→ f (z) is ergodic on
all spheres around y ∈ Z2 of radii less than ε, whatever ε > 0 is taken.


As a matter of fact, Theorem 1.3 remains true for a class B of functions that
is wider than C, and even for a class A that is bigger than B. Both these classes
A and B contain functions that are not necessarily analytic Zp, yet only locally
analytic of order 1. Moreover, Theorem 1.3 is an immediate consequence of a more
general Theorem 5.7 dealing with the ergodicity on a single sphere around y ∈ Zp
rather than on all sufficiently small spheres around y ∈ Zp, see Section 5 for details.

Earlier in [15] and [14] ergodicity of monomial mappings z �→ z [ℓ] on spheres
Sp−r(1) of a radius p [−][r] with a center at 1 was studied: It was shown that for
odd p and r > 1 the mapping is ergodic iff ℓ is a generator of the group (Z/p [2] Z) [∗] .
Mentioned Theorem 5.7 is a generalization of that result. Moreover, with the use of
this theorem we are able to solve a problem that was put at the 2 [nd] Int’l Conference
on p-adic Mathematical Physics by Professor Andrei Khrennikov (see also [15], [14],
and [16]):


We know for which ℓ and p the dynamical system f (x) = x [ℓ] is ergodic on
the sphere Sp−r(1). Let us consider the ergodicity of a perturbed system
f (x) = x [ℓ] + q(x) for some polynomial q(x) ∈ Zp[x] such that all coefficients
of q(x) are p-adicaly smaller than p [−][r] . This condition is necessary in order
to guarantee that Sp−r (1) is invariant. For such a system to be ergodic it
is necessary that ℓ is a generator of (Z/p [2] Z) [∗] . Is this sufficient?


3 with respect to the induced measure
4 In this case they also say that f ′(y) is primitive modulo p2, or f ′(y) is a generator of the
multiplicative group (Z/p [2] Z) [∗] of the residue ring Z/p [2] Z.


We prove that the answer is affirmative if the radius p [−][r] is sufficiently small
(actually, if r - 1), see Proposition 5.10. Note that in view of Theorem 1.3 the
mentioned perturbed mapping is ergodic on all spheres around 1 of radii less than
p [−][r] if and only if one more condition holds: 1 is a root of the polynomial q(x).

It worth notice also that with the use of Theorem 5.7 it is possible to prove the
ergodicity of the ‘perturbed’ analogs of mappings considered in [11] and [12] on all
sufficiently small spheres, namely, of mappings z �→ az [ℓ] + q(z) and z �→ az + b+ q(z),
where q is a ‘p-adically small’ perturbation. See Section 5 for details.

### 2. MEASURE-PRESERVING ISOMETRIES



In this section we prove that a compatible function F : Z [n]




[n] p [→] [Z] p [n]



In this section we prove that a compatible function F : Z [n] p [→] [Z] p [n] [preserves] [measure]

if and only if it is bijective modulo p [k], for all k = 1, 2,.... We consider a case n = 1
just to simplify notation; all statements of this section hold for a general case, their
proofs are quite similar to ones of the case n = 1. It worth notice here that the
main result of this section could be deduced also from a more general result of
Section 3. However, we present a separate proof for the considered case since the
proof gives us some extra information about the functions of considered type.

2.1 Proposition. A compatible and measure-preserving function f : Zp → Zp is a
bijection of Zp onto itself.


Proof. We prove that f is both injective and surjective.


Claim 1: Under conditions of Proposition 2.1 the function f is injective.


Indeed, if there exist a,b ∈ Zp (a = b) such that f (a) = f (b) = z then for some k the
balls a+ p [k] Zp and b+ p [k] Zp are disjoint, whereas f (a+ p [k] Zp),f (a+ p [k] Zp) ⊂ z + p [k] Zp.
Hence µp(f [−][1] (z + p [k] Zp)) ≥ 2 · p [−][k] since f [−][1] (z + p [k] Zp)) ⊃ f [−][1] (a + p [k] Zp)),f [−][1] (b +
p [k] Zp)); so f does not preserve µp.


Claim 2: Under conditions of Proposition 2.1 the function f is bijective modulo
p [k] for all k = 1, 2,....


Otherwise for suitable a,b ∈ Zp (a = b), and k the balls a + p [k] Zp and b + p [k] Zp
are disjoint, whereas f (a + p [k] Zp),f (a + p [k] Zp) ⊂ z + p [k] Zp. Yet this leads to a
contradiction, see Claim 1.


Claim 3: Under conditions of Proposition 2.1 the function f is surjective.



Take arbitrary z ∈ Zp. Then in view of Claim 2 there exists exactly one x1 ∈ Z/pZ
such that f (x1) ≡ z (mod p) (here and further we identify elements of the residue
ring Z/p [k] Z with non-negative rational integers 0, 1,...,p [k] - 1 in an obvious way).
Similarly, there exists exactly one x2 ∈ Z/p [2] Z such that f (x2) ≡ z (mod p [2] ); whence
necessarily x2 ≡ x1 (mod p), etc.

So we obtain a sequence x2,x2,... such that ∥f (xi) −z∥p ≤ p [−][i] and ∥xi+1 −xi∥p ≤
p [−][i] for i = 1, 2,.... It is an exercise to show now that the sequence x2,x2,... is a
Cauchy sequence (which hence converges to some x ∈ Zp), and that f (x) = z.


2.2 Note. As a bonus we have that whenever a compatible function g : Zp → Zp is
bijective modulo p [k] for all k = 1, 2,..., it is a bijection of Zp onto Zp, see proofs of
Claims 2 and 3 of the proof of Proposition 2.1.

2.3 Proposition. Let a compatible function g : Zp → Zp be bijective modulo p [k] for
all k = 1, 2,.... Then g preserves measure.


Proof. In view of Note 2.2 the function g is a bijection of Zp onto Zp; whence, there
exist an inverse function f = g [−][1], which is also a bijection of Zp onto Zp. Moreover,
f is continuous since g is continuous.


Claim 1: f is compatible.


If there are a,b ∈ Zp such that a ≡ b (mod p [k] ) and f (a)̸ ≡ f (b) (mod p [k] ) then
assuming a = g(u), b = g(v) for uniquely defined u,v ∈ Zp we have g(u) ≡ g(v)
(mod p [k] ) and f (g(u))̸ ≡ f (g(v)) (mod p [k] ); that is, g(u) ≡ g(v) (mod p [k] ) and u̸ ≡ v
(mod p [k] ). The latter contradicts conditions of Proposition 2.3.


Claim 2: f (a + p [k] Zp) = f (a)+ p [k] Zp for every a ∈ Zp and every k = 1, 2,....


In view of Claim 1, f (a + p [k] Zp) ⊂ f (a) + p [k] Zp. To prove the inverse inclusion,
denote f (a) = b; then g(b) = a. Since g is compatible, g(b + p [k] Zp) ⊂ g(b) + p [k] Zp.
Applying a bijection f to the both sides of this inclusion, one obtains b + p [k] Zp ⊂
f (g(b) + p [k] Zp), since f is compatible (see Claim 1); that is, f (a) + p [k] Zp ⊂ f (a +
p [k] Zp), the needed inverse inclusion.


Claim 3: f is bijective modulo p [k] for all k = 1, 2,....


Assuming there exist u,v ∈ Zp and k ∈{1, 2,...} such that u ≡ v (mod p [k] ) and
f (u)̸ ≡ f (v) (mod p [k] ) one obtains that u + p [k] Zp = v + p [k] Zp, yet f (u) + p [k] Zp =
f (v)+ p [k] Zp, a contradiction in view of Claim 2.


Claim 4: f satisfies conditions of Proposition 2.3.


See Claims 1 and 3.


Claim 5: g(a + p [k] Zp) = g(a)+ p [k] Zp for every a ∈ Zp and every k = 1, 2,....


See Claim 4.


Claim 6: µp(g(M)) = µp(M), for every measurable M ⊂ Zp.


Since M is measurable, then


µp(M) = inf{µp(V ): V ⊃ M,V is open in Zp}.



Since V is open, it is a disjoint union of a countable number of balls Vj of nonzero radius each: V = j∈J [V][j][. Then] [g][(][V][ ) =][ �] j∈J [g][(][V][j][), since] [g] [is a bijection.] [Note]

that in view of Claim 5, each g(Vj) is a ball of a radius that is equal to the one

[�]



j∈J [V][j][. Then] [g][(][V][ ) =][ �]

each g(Vj) is a ball



zero radius each: V = j∈J [V][j][. Then] [g][(][V][ ) =] j∈J [g][(][V][j][), since] [g] [is a bijection.] [Note]

that in view of Claim 5, each g(Vj) is a ball of a radius that is equal to the one

[�]


of the ball Vj; that is, µp(g(Vj)) = µp(Vj), for all j ∈ J. Moreover, the balls are
disjoint: g(Vi) [�] g(Vj) = ∅ whenever i = j (since f (g(Vi) [�] g(Vj)) = Vi Vj in view

of Claim 2). This implies that µp(g(V )) = µp(V ). Note that g(V ) is open� since g is
a continuous bijection. Hence,


µp(g(M)) ≤ inf{µp(g(V )): V ⊃ M,V is open in Zp} = µp(M).


In view of Claim 4, one has then µp(f (R)) ≤ µp(R), for every measurable R ⊂ Zp.
Now we take R = g(M) (whence f (R) = M) and obtain µp(M) ≤ µp(g(M)), thus
proving the Proposition.


2.4 Corollary. A compatible function f : Zp → Zp preserves measure if and only
if it is bijective modulo p [k] for all k = 1, 2,....


Proof. Necessity of the conditions is proved by Claim 2 of Proposition 2.1, whereas
their sufficiency is proved by Proposition 2.3.


2.5 Note. As a bonus we have that every compatible measure-preserving function
f : Zp → Zp is an isometry: A distance between two points is just a radius of
the smallest ball that contains them both; however, as it was shown, a measurepreserving compatible mapping is a bijection that merely permutes balls of the
same radius.

### 3. MEASURE-PRESERVING FUNCTIONS



In this section we prove that a compatible function F : Z [n]




[n] p [→] [Z] p [m]



In this section we prove that a compatible function F : Z [n] p [→] [Z] p [m][,] [m][ ≤] [n][,] [preserves]

measure if and only if it is balanced modulo p [k], for all k = 1, 2,....



3.1 Lemma. Let a compatible function F : Z [n] p [→] [Z] p [m]



3.1 Lemma. Let a compatible function F : Z [n] p [→] [Z] p [m][,] [m][ ≤] [n][,] [be] [balanced] [modulo]

p [k], for all k = 1, 2,.... Then for every b ∈ Z [m] [a] [full] [preimage] [F][ −][1][(][b] [+][ p][s][Z][m][)] [is] [a]




[m] p [a] [full] [preimage] [F][ −][1][(][b] [+][ p][s][Z][m] p



p [k], for all k = 1, 2,.... Then for every b ∈ Z [m] p [a] [full] [preimage] [F][ −][1][(][b] [+][ p][s][Z][m] p [)] [is] [a]

union of p [s][(][n][−][m][)] pairwise disjoint balls aj + p [s] Z [n] p [,] [j][ = 1][,] [2][,...,p][s][(][n][−][m][)][.]




[n] p [,] [j][ = 1][,] [2][,...,p][s][(][n][−][m][)][.]



Proof. We start with proving the lemma ‘modulo p [k] ’.

Claim 1. For every [¯] bk ∈ (Z/p [k] ) [m], a full preimage F [¯] k [−][1][(¯][b][k][ +][ p][s][(][Z][/p][k][Z][)][m][)] [of] [the]

coset [¯] bk + p [s] (Z/p [k] Z) [m] ⊂ (Z/p [k] Z) [m] (modulo the ideal p [k] (Z/p [k] Z) [m] of the ring
(Z/p [k] Z) [m] ) is a disjoint union of p [s][(][n][−][m][)] suitable pairwise disjoint cosets (modulo
the ideal p [s] (Z/p [k] Z) [n] of the ring (Z/p [k] Z) [n] ):



F¯k [−][1][(¯][b][k][ +] [p][s][(][Z][/p][k][Z][)][m][) =]



p [s][(][n][−][m][)]

j�=1



(¯ak,j + p [s] (Z/p [k] Z) [n] ).



Here and further we assume that s ≤ k. In this case #( [¯] bk + p [s] (Z/p [k] Z) [m] ) =
p [m][(][k][−][s][)], and since F is balanced modulo p [k], then

#Fk [−][1][(¯][b][k][ +] [p][s][(][Z][/p][k][Z][)][m][) =][ p][k][(][n][−][m][)][ ·] [p][m][(][k][−][s][)][ =][ p][kn][−][ms][.] (3.1.1)


Further, since F is balanced modulo p [s], then #Fs [−][1][(¯][b][s][) =][ p][s][(][n][−][m][)][,] [for] [every] [¯][b][s][ ∈]

{0, 1,...,p [s] - 1} [m] = (Z/p [s] Z) [m] . Take [¯] bs ≡ [¯] bk (mod p [s] ) and let

Fs [−][1][(¯][b][s][) =][ {][a][¯][s,][1][,...,] [a][¯] s,p [s][(][n][−][m][)][} ⊂] [(][Z][/p][s][Z][)][n][ =][ {][0][,] [1][,...,p][s][ −] [1][}][n][.]



For j = 1, 2,...,p [s][(][n][−][m][)] choose (and fix) ¯ak,j ∈ (Z/p [k] Z) [n] so that ¯ak,j ≡ a¯s,j (mod p [s] ).
Note that the latter congruence, in accordance with what has been agreed in Section
1, just means that ∥a¯k,j − a¯s,j∥p ≤ p [−][s] ; that is a¯k,j [(][i][)] [≡] [a][¯] s,j [(][i][)] [(mod] [p][s][)] [for] [each] [i][th]

component a¯ [(] k,j [i][)] [of] [a][¯][k,j][ ∈] [(][Z][/p][k][Z][)][n][ =][ {][0][,] [1][,...,p][k][ −] [1][}][n][,] [i][ = 1][,] [2][,...,n][.]

Now for j = 1, 2,...,p [s][(][n][−][m][)] take aˆk,j ∈ (Z/p [k] Z) [n] so that aˆk,j ≡ a¯s,j (mod p [s] );
that is, aˆk,j ∈ a¯k,j + p [s] (Z/p [k] Z) [n], and vice versa. Since F is compatible, F [¯] k(ˆak,j) ≡
¯bs (mod p [s] ); thus, F¯k(ˆak,j) ∈ ¯bk + p [s] (Z/p [k] Z) [m] (recall that ¯bs ≡ ¯bk (mod p [s] ) by
our choice). So every aˆk,j is an F [¯] k-preimage of a certain element of the coset
bk + p [s] (Z/p [k] Z) [m], and there are exactly p [s][(][n][−][m][)] - p [n][(][k][−][s][)] = p [nk][−][ms] these elements
aˆk,j. Comparing this number with what is given by equation (3.1.1), we conclude
that all these ˆak,j constitute the full preimage F [¯] k [−][1][(¯][b][k][ +] [p][s][(][Z][/p][k][Z][)][m][), which is then]



component a¯ [(][i][)]



s,j [i] [(mod] [p][s][)] [for] [each] [i][th]



that all these ˆak,j constitute the full preimage F [¯] k [−][1][(¯][b][k][ +] [p][s][(][Z][/p][k][Z][)][m][), which is then]

just the union of cosets ¯ak,j + p [s] (Z/p [k] Z) [n] over j ∈{1,...,p [s][(][n][−][m][)] }. These cosets are
disjoint since all a¯k,j are different modulo p [s] .


Claim 2. For j = 1, 2,...,p [s][(][n][−][m][)] fix aj ∈ Z [n] p [such] [that] [a][j] [≡] [a][¯][s,j] [(mod] [p][s][),] [where]

a¯s,j are defined as above for [¯] bk ≡ b (mod p [k] ). Then



Claim 2. For j = 1, 2,...,p [s][(][n][−][m][)] fix aj ∈ Z [n] p



F [−][1] (b + p [s] Z [m] p [) =]



p [s][(][n][−][m][)]

j�=1



(aj + p [s] Z [n] p [)][.]



First note that in this setting the definition of a¯s,j (whence, of aj) does not
depend on k, only on b and s, since for [¯] bk ≡ b (mod p [k] ) the set {a¯s,1,..., a¯s,ps(n−m)}
is just a full F [¯] s-preimage of (b mod p [s] ); here (b mod p [s] ) is a unique non-negative
rational integer that lays at the distance p [−][s] from the point b; an approximation
of b by a non-negative rational integer with precision p [−][s] with respect to a padic metric. In other words, given b ∈ Z [m][,] [we] [put] [¯][b][s] [≡] [b] [(mod] [p][s][),] [where] [¯][b][s] [∈]



adic metric. In other words, given b ∈ Z [m] p [,] [we] [put] [¯][b][s] [≡] [b] [(mod] [p][s][),] [where] [¯][b][s] [∈]

{1, 2,...,p [s] - 1} [m], then take all solutions a¯s,j ∈{1, 2,...,p [s] - 1} [n] of the congruence

¯ ¯
Fs(x) ≡ bs (mod p [s] ) in indeterminate x, and after that, for each of these p [s][(][n][−][m][)]
solutions a¯s,j, we choose an arbitrary aj ∈ Z [n] p [so] [that] [a][j] [≡] [a][¯][s,j] [(mod] [p][s][).]



solutions a¯s,j, we choose an arbitrary aj ∈ Z [n] p [so] [that] [a][j] [≡] [a][¯][s,j] [(mod] [p][s][).]

Form the definition of a¯j it follows immediately that for every h ∈ (Zp) [n], F (aj +
p [s] - h) ≡ b (mod p [s] ) since F is compatible; whence F [−][1] (b + p [s] Z [m][)][ ⊃] [p][s][(][n][−][m][)] (aj +



p [s] - h) ≡ b (mod p [s] ) since F is compatible; whence F [−][1] (b + p [s] Z [m] p [)][ ⊃] [�] j=1 (aj +

p [s] Z [n] p [).] [Thus,] [we] [must] [prove] [the] [inverse] [inclusion] [only.]

Given c ∈ b + p [s] Z [m] p [,] for every k ≥ s from Claim 1 it follows that

F [−][1] (c) ∈ F [¯][−][1][(][c][ mod][ p][k][) +][ p][k][Z][n][,] [where] F¯ [−][1][(][c][ mod][ p][k][)] [is] [a] [subset] [of] [a] [finite]




[n] p [).] [Thus,] [we] [must] [prove] [the] [inverse] [inclusion] [only.]

Given c ∈ b + p [s] Z [m][,] for every k ≥ s from




[m] p [)][ ⊃] [�] j [p] =1 [s][(][n][−][m][)]




[n] p [,] [where] F¯k [−][1]



j=1 (¯ak,j + p [s] ·{0, 1,...,p [k][−][s] - 1} [n] ).

[p][s][(][n][−][m][)]



k [−][1][(][c][ mod][ p][k][)] [is] [a] [subset] [of] [a] [finite]



set j=1

[�][p][s][(][n][−][m][)]



k [−][1][(][c][ mod][ p][k][) +][ p][k][Z] p [n]


Thus, applying Claim 1 we obtain:



p [)]



F [−][1] (c) ∈



∞

k�=s



( F [¯][−][1]



k [−][1][(][c][ mod][ p][k][)+] [p][k][Z] p [n]



⊂


=


=



∞

k�=s



∞

k�=s



p [s][(][n][−][m][)]

j�=1


p [s][(][n][−][m][)]

j�=1



p [s][(][n][−][m][)]

j�=1



∞

k�=s


∞

k�=s



(¯ak,j + p [s] ·{0, 1,...,p [k][−][s] - 1} [n] + p [k] Z [n] p [)]



(¯ak,j + p [s] ·{0, 1,...,p [k][−][s] - 1} [n] + p [k] Z [n] p



(¯as,j + p [s] ·{0, 1,...,p [k][−][s] - 1} [n] + p [k] Z [n] p [)]



(¯as,j + p [s] ·{0, 1,...,p [k][−][s] - 1} [n] + p [k] Z [n] p



(¯ak,j + p [s] ·{0, 1,...,p [k][−][s] - 1} [n] + p [k] Z [n] p [)]



(¯ak,j + p [s] ·{0, 1,...,p [k][−][s] - 1} [n] + p [k] Z [n] p



p [s][(][n][−][m][)]

j�=1



(aj + p [s] Z [n] p [)]



=


This finishes the proof of Lemma 3.1.



p [s][(][n][−][m][)]

j�=1



(¯as,j + p [s] Z [n] p [) =]



3.2 Corollary. µp(F [−][1] (b + p [s] Z [m] p [))] [=] j=1 µp(aj + p [s] Z [n] p [)] [=] [p][s][(][n][−][m][)][ ·][ p][−][sn] [=]

p [−][sm] = µp(b + p [s] Z [m] p [))][.]

[�][p][s][(][n][−][m][)]



3.2 Corollary. µp(F [−][1] (b + p [s] Z [m] p [))] [=] j=1

p [−][sm] = µp(b + p [s] Z [m] p [))][.]

[�][p][s][(][n][−][m][)]



j=1 µp(aj + p [s] Z [n] p

[p]




[m] p [))][.]



3.3 Proposition. Under conditions of Lemma 3.1, the function F preserves
measure.



Proof. Balls of form b + p [s] Z [m]



Proof. Balls of form b + p [s] Z [m] p [constitute] [a] [base] [of] [a] [σ][-ring] [of] [all] [measurable] [sets]

of the space Z [m][.] [In] [view] [of] [Corollary] [3.2][,] [F] [is] [then] [a] [measurable] [mapping;] [that]



of the space Z [m] p [.] [In] [view] [of] [Corollary] [3.2][,] [F] [is] [then] [a] [measurable] [mapping;] [that]

is, any preimage of a measurable set is measurable. Now let’s find µp(F [−][1] (M) for
a measurable M ⊂ Z [m] p [.]

Any open measurable subset A ⊂ Z [m] p [is] [a] [disjoint] [union] [of] [such] [balls;] [hence,]

F [−][1] (A) is open measurable subset of Z [n][,] [and] [µ][p][(][F][ −][1][(][A][))] [=] [µ][p][(][A][)] [in] [view] [of]



measurable M ⊂ Z [m] p [.]

Any open measurable subset A ⊂ Z [m]



F [−][1] (A) is open measurable subset of Z [n] p [,] [and] [µ][p][(][F][ −][1][(][A][))] [=] [µ][p][(][A][)] [in] [view] [of]

Corollary 3.2. Further, for a measurable M one has µp(M) = inf{µp(V ): V ⊃
M,V is open in Z [m][}][;] [thus,]




[m] p [}][;] [thus,]



µp(F [−][1] (M)) ≤ inf{µp(F [−][1] (V )): V ⊃ M,V is open in Z [m] p [}][ =][ µ][p][(][M][)][.]



On the other hand, µp(M) = sup{µp(W ): W ⊂ M,W is closed in Z [m] p



On the other hand, µp(M) = sup{µp(W ): W ⊂ M,W is closed in Z [m] p [}][.] [Since] [each]

ball b + p [s] Z [m] [is] [closed] [in] [Z][m][,] [each] [closed] [subset] [W] [⊂] [Z][m] [is] [a] [countable] [union] [of]




[m] p [is] [closed] [in] [Z][m] p




[m] p [,] [each] [closed] [subset] [W] [⊂] [Z][m] p



ball b + p [s] Z [m] p [is] [closed] [in] [Z][m] p [,] [each] [closed] [subset] [W] [⊂] [Z][m] p [is] [a] [countable] [union] [of]

such balls (and, maybe, points); hence, the union is disjoint, whence µp(F [−][1] (W ))
is a closed subset of Z [n][,] [and] [µ][p][(][F][ −][1][(][W] [)) =][ µ][p][(][W] [)] [in] [view] [of] [Corollary] [3.2][.] [Thus,]




[n] p [,] [and] [µ][p][(][F][ −][1][(][W] [)) =][ µ][p][(][W] [)] [in] [view] [of] [Corollary] [3.2][.] [Thus,]



µp(F [−][1] (M)) ≥ sup{µp(F [−][1] (W )): W ⊂ M,W is closed in Z [m] p [}][ =][ µ][p][(][M][)][.]



Finally we get µp(F [−][1] (M)) = µp(M), thus proving the Proposition.


To finish considerations of this Section, we must now prove the inverse statement.



3.4 Proposition. Any compatible measure-preserving function F : Z [n] p [→] [Z] p [m] is

balanced modulo p [k], for all k = 1, 2,....


Proof. Let for some k there exists x,¯ ¯y ∈ (Z/p [k] ) [m] = {0, 1,...,p [k] - 1} [m] such that
# F [¯][−][1][(¯][x][)][ = # ¯][F][ −][1][(¯][y][); note that both][ F][ −][1][(¯][x][) and][ F][ −][1][(¯][y][) lie in a finite set (][Z][/p][k][)][n][ =]



# F [¯] k [−][1][(¯][x][)][ = # ¯][F] k [ −][1][(¯][y][); note that both][ F] k [ −][1][(¯][x][) and][ F] k [ −][1][(¯][y][) lie in a finite set (][Z][/p][k][)][n][ =]

{0, 1,...,p [k] - 1} [n] . Consider two balls x¯ + p [k] Z [m] [and] [y][¯][ +] [p][k][Z][m] [in] [Z][m][.] [Then]



k [−][1][(¯][x][)][ = # ¯][F] k [ −][1]



k [ −][1][(¯][x][) and][ F] k [ −][1]



k [ −][1][(¯][y][); note that both][ F] k [ −][1]




[m] p [and] [y][¯][ +] [p][k][Z][m] p




[m] p [in] [Z][m] p




[m] p [.] [Then]



F [−][1] (¯x + p [k] Z [m] p [) =]



(z + p [k] Z [n] p [)][,]



z∈F [¯][−][1]



k (¯x)



F [−][1] (¯y + p [k] Z [m] p [) =]




[¯] �k [−][1]

[¯] - [−][1]



(z + p [k] Z [n] p [)][.]



z∈F [¯][−][1]



k (¯y)



Thus, µp(F [−][1] (¯x + p [k] Z [m] p




[m] p [))][ =][ µ][p][(][F][ −][1][(¯][y][ +] [p][k][Z][m] p




[m] p [));] [a] [contradiction.]


### 4. ERGODIC FUNCTIONS



In dynamical systems theory an ergodic mapping is, by the definition, a metric
endomorphism T (i.e., a measure-preserving mapping of a measurable space X
into itself) that has no non-trivial (that is, of positive measure < 1) invariant sets
(we assume as usual that the measure is normalized so that the measure of X is 1).
In this section we characterize ergodic functions among all compatible functions
F : Z [n] p [→] [Z] p [n][.]

4.1 Proposition. A compatible function F : Z [n] p [→] [Z] p [n] [is] [ergodic] [if] [and] [only] [if] [F]

is transitive modulo p [k], for all k = 1, 2,....




[n] p [→] [Z] p [n]




[n] p [.]



4.1 Proposition. A compatible function F : Z [n] p [→] [Z] p [n]



Proof. We start with the ‘if’ part of the statement. By the definition, the function
F is ergodic whenever F [−][1] (A) = A implies either µp(A) = 1 or µp(A) = 0, for any
measurable A ⊂ Z [n][.] [Let] [F] [be] [transitive] [modulo] [p][k] [for] [every] [k][ = 1][,] [2][,...][,] [yet] [let]



measurable A ⊂ Z [n] p [.] [Let] [F] [be] [transitive] [modulo] [p][k] [for] [every] [k][ = 1][,] [2][,...][,] [yet] [let]

F be not ergodic. That is, let there exist a measurable non-empty A ⊂ Z [n] [such]



F be not ergodic. That is, let there exist a measurable non-empty A ⊂ Z [n] p [such]

that 0 < µp(A) < 1 and F [−][1] (A) = A (whence F (A) = A, since F is a bijection, see
Section 2).

We claim that then there exists a closed F -invariant subset C ⊂ A (that is,
F [−][1] (C) = C) such that 1 > µp(C) > 0. Moreover, this closed subset C is a union
of some finite number of balls of pairwise equal radii.

Indeed, as any open subset of Z [n] p [is] [a] [countable] [union] [of] [balls,] [and] [since] [a]

complement of a ball of a positive radius r is a union of a finite number of balls of
this radius r each, every closed subset of Z [n] [is] [a] [countable] [union] [of] [balls,] [some] [of]



Indeed, as any open subset of Z [n]



this radius r each, every closed subset of Z [n] p [is] [a] [countable] [union] [of] [balls,] [some] [of]

which are, maybe, of zero radius (i.e., points). However,



µp(A) = sup{µp(S): S ⊂ A,S is closed in Z [n] p [}][,]



since µp is a regular measure. Thus, there exists a closed subset B ⊂ A such that
µp(B) > 0 since µp(A) > 0. Hence, there exists a subset C ⊂ B, which is a ball of


a positive radius r; thus, µp(C) > 0. Since in force of Section 2 the mapping F is
a compatible and measure-preserving bijection, both F [−][1] (C) and F (C) are balls
of the same radius r. Thus, the set C = s=−∞ [F][ s][(][C][)] [is] [an] [F] [-invariant] [subset] [of]

A: F [−][1] (C) = C, and C ⊂ A. As the union s=−∞ [F][ s][(][C][)] [is] [a] [union] [of] [balls] [of] [the]

[�][∞]

[∞]



of the same radius r. Thus, the set C = s=−∞ [F][ s][(][C][)] [is] [an] [F] [-invariant] [subset] [of]

A: F [−][1] (C) = C, and C ⊂ A. As the union s=−∞ [F][ s][(][C][)] [is] [a] [union] [of] [balls] [of] [the]

[�]

same radius r, then C is a union of a finite number of balls of radius r, since there

[�][∞]



A: F [−][1] (C) = C, and C ⊂ A. As the union s=−∞ [F][ s][(][C][)] [is] [a] [union] [of] [balls] [of] [the]

same radius r, then C is a union of a finite number of balls of radius r, since there

[�]

are only finitely many balls of the radius r. Obviously, µp(C) < 1 since µp(A) < 1
by our assumption. Also, µp(C) ≥ µp(C) > 0.

Now, to prove the ‘if’ part of the proposition we may additionally suggest that
A is either a ball (of radius, say, 1 > p [k] - 0), or A is not a ball, yet a union of
a finite number of balls of radius r = p [k] - 0 each. In all cases the mapping F [¯] k is
not transitive since it has a proper invariant subset, which consists of all images
modulo p [k] of these balls. Yet this contradicts our assumption that F is transitive
modulo p [k] for all k = 1, 2,....

Now we prove the ‘only if’ part of the proposition. Let F be ergodic. Then
F preserves measure, so in view of Section 2 for each k = 1, 2,... the mapping

F¯k is a permutation of the elements of the ring (Z/p [k] Z) [n] . In case for some k
the permutation F [¯] k has more than one cycle, we have that there exists a proper
subset A [¯] ⊂ (Z/p [k] Z) [n] = {0, 1,...,p [k] - 1} [n] such that F [¯] k( A [¯] ) = A [¯] . This implies that
F ( A [¯] + p [k] Z [n][) =] [A][¯] [+][ Z][n][,] [i.e.] [F][ −][1][( ¯][A] [+][ p][k][Z][n][) =] [A][¯] [+][ p][k][Z][n][,] [since] [F] [is] [a] [bijection,] [see]




[n] p [) =] [A][¯] [+][ Z][n] p




[n] p [) =] [A][¯] [+][ p][k][Z][n] p




[n] p [,] [i.e.] [F][ −][1][( ¯][A] [+][ p][k][Z][n] p



F A + p [k] Z [n] p [) =] [A] [+][ Z][n] p [,] [i.e.] [F][ −][1] [A] [+][ p][k][Z][n] p [) =] [A] [+][ p][k][Z][n] p [,] [since] [F] [is] [a] [bijection,] [see]

Section 2. Yet µp( A [¯] + p [k] Z [n] p [) = (# ¯][A][)][ ·][ p][−][kn][,] [and] [0][ <][ (# ¯][A][)][ ·][ p][−][kn] [<][ 1,] [since] [A][¯] [is]



Section 2. Yet µp( A [¯] + p [k] Z [n] p [) = (# ¯][A][)][ ·][ p][−][kn][,] [and] [0][ <][ (# ¯][A][)][ ·][ p][−][kn] [<][ 1,] [since] [A][¯] [is]

a proper subset in {0, 1,...,p [k] - 1} [n] . This contradicts our assumption that F is
ergodic.


### 5. THE ERGODICITY ON SPHERES

In this section we study compatible ergodic transformations of spheres centered at
y ∈ Zp. Let Sp−r(y) be a sphere of radius p1 [r] [<][ 1] [with] [a] [center] [at] [y][ ∈] [Z][p][;] [that] [is]



.




Sp−r(y) =



z ∈ Zp : ∥z − y∥p = [1]

- p [r]



Note that this sphere is a disjoint union of balls of radius p [r] 1 [+1] [each,]



Sp−r(y) =



p−1

(y + p [r] s + p [r][+1] Zp), (5.0.1)

s�=1



since Sp−r (y) is a set-theoretic complement of the ball y + p [r][+1] Zp to the ball
y + p [r] Zp. So Sp−r(y) is a closed and simultaneously an open (whence, a measurable)
subset of Zp. We consider a measure µˆp induced on Sp−r(y) by the Haar measure
µp on the whole space Zp; we assume that µˆp is normalized so that µˆp(Sp−r(y)) = 1.
Now, if f ∈L1 is a compatible mapping of Zp into Zp such that the sphere Sp−r(y)
is invariant under the action of f (that is, f (Sp−r(y)) ⊂ Sp−r (y)), we can consider


a restriction of f (which we denote by the same symbol f ) on the sphere Sp−r(y)
and study ergodicity of the restriction f with respect to the measure µˆp. We say
then that f is ergodic on the sphere Sp−r(y) whenever Sp−r(y) is invariant under
action of f, and the action is ergodic with respect to µˆp, in the above mentioned
meaning.

The following easy proposition holds:


5.1 Proposition. Whenever Sp−r(y) is invariant under action of f ∈L1, f (y) ≡ y
(mod p [r] ).


Proof. Since Sp−r(y) is invariant, and since f maps balls into balls, f (y + p [r] s +
p [r][+1] Zp) ⊂ y + p [r] sˆ+ p [r][+1] Zp for a suitable sˆ ∈{1, 2,...,p - 1} (see (5.0.1)). However,
f (y + p [r] s) ≡ f (y) (mod p [r] ) since f ∈L1, and the result follows.


From this Proposition we immediately get the following


5.2 Corollary. Let all spheres around y ∈ Zp of radii less than ε > 0 are invariant
under action of f ∈L1. Then f (y) = y.


Further, as it follows from their proofs, all results of preceding sections hold
not only for the whole space Zp, but (up to a proper re-statement) for any finite
disjoint union of balls of pairwise equal radii as well [5] . This implies the following
important note:
5.3 Note. A compatible mapping f : Zp → Zp is ergodic on the sphere Sp−r(y) if
and only if it induces on the residue ring Z/p [k][+1] Z a mapping which acts on the
subset


Sp−r(y) mod p [k][+1] = {y + p [r] s + p [r][+1] Z : s = 1, 2,...,p    - 1} ⊂ Z/p [k][+1] Z


as a permutation with a single cycle, for all k = r,r +1,....

It worth notice also that whenever a compatible mapping f is ergodic on the
sphere Sp−r(y), f is a bijection of this sphere onto itself; moreover, it is an isometry
of this sphere, see Notes 2.2 and 2.5. The same holds for balls.

From these notices we deduce the following lemma:


5.4 Lemma. A compatible mapping f : Zp → Zp is ergodic on the sphere Sp−r(y)
if and only if the following two conditions hold simultaneously:


1) the mapping z �→ f (z) mod p [r][+1] permutes cyclically elements of the set


Sp−r (y) mod p [r][+1] = {y + p [r] s : s = 1, 2,...,p        - 1} ⊂ Z/p [r][+1] Z;


2) the mapping z �→ f [p][−][1] (z) mod p [r][+][t][+1] permutes cyclically elements of the set


Bp−(r+1)(y + p [r] s) mod p [r][+][t][+1] = {y + p [r] s + p [r][+1] S : S = 0, 1, 2,...,p [t]     - 1},


5 Moreover, following the ideas of these proofs the corresponding results could be proved for
arbitrary measurable subset of Zp of a positive measure, instead of the whole space Zp.


for all t = 1, 2,... and some (equivalently, all ) s ∈{1, 2,...,p − 1}. Here f [k]
stands for the k [th] iterate of f



f [k] (a) = f (f ... (f

k times

    - ��     


(a)) ...).



Condition 2) holds if and only if f [p][−][1] is an ergodic transformation of the ball
1
Bp−(r+1)(y + p [r] s) = y + p [r] s + p [r][+1] Zp of radius p [r][+1] [with] [center] [at] [the] [point] [y][ +] [p][r][s][,]
for some (equivalently, all ) s ∈{1, 2,...,p - 1}.


Proof. As every compatible and ergodic transformation f of the sphere is bijective
on this sphere, and f is an isometry on this sphere as well (see above notions),
f (a + p [k] Zp) = f (a) + p [k] Zp, for all a ∈ Zp and all k = 1, 2,.... Thus, the mapping
z �→ f (z) mod p [k][+1] (k > r) permutes cyclically elements of the set


Sp−r(y) mod p [k][+1] = {y + p [r] s + p [r][+1] S : s = 1, 2,...,p  - 1; S = 0, 1, 2,...,p [k][−][r]  - 1}


if and only if conditions 1) and 2) hold simultaneously for t = k − r. This proves
the first part of the statement of the lemma, in view of Note 5.3. The second part
of the statement is just an analogue of Note 5.3 for balls instead of spheres.


To state the central result of this section, which describes ergodic mappings of
a sphere into itself in a rather wide class B of compatible mappings, we introduce
this class first: Consider the following class B of mappings from Zp into Zp



, (5.4.1)




: [a][i] i = 0, 1, 2,...

- i! [∈] [Z][p][,]



∞
�i=0



B =



f (x) =




ai



x

- i



which was studied in detail in [5]. In view of the well-known criterion for the
convergence of Mahler’s series (see e.g. [20]), the series of the definition of B is
convergent everywhere on Zp and defines a uniformly continuous function on Zp.
Note that, obviously, B is the class of all functions that could be represented by
‘descending factorial’ power series with p-adic integer coefficients, that is, f ∈B if
and only if f (x) = i=0 [b][i][x][i][,] [(][b][i][ ∈] [Z][p][),] [where] [x][0][ = 1,] [x][i][ =][ x][(][x] [−] [1)] [···] [(][x] [−] [i] [+1).]

The class B is endowed with a non-Archimedean norm maxz∈Zp ∥f (z)∥p, which
defines a metric Dp [�] on [∞] B. The following is proved in [5]:


  - B ⊂L1, i.e., all functions of B are compatible;

  - B is a completion (with respect to the metric Dp) of the class P of all
polynomials over Zp;

  - the class C of all analytic on Zp functions that could be represented by
convergent power series with coefficients of Zp, is a proper subclass of B;

  - B is closed with respect to addition, multiplication, compositions, and derivations of functions.


We stress that, in a contrast to the class C, which consists of analytic functions,
the class B is closed under compositions of functions. Further we intensively use
this property without special remarks.

Despite among B-functions there exist functions that are not analytic on Zp
(e.g., the function i=0 [i][!] xi = i=0 [x][i][),] [all][ B][-functions] [are analytic on all] [balls of]

radii less than 1; namely, [�][∞] �the� following [�][∞] theorem holds:



x
i




(e.g., the function i=0 [i][!] xi = i=0 [x][i][),] [all][ B][-functions] [are analytic on all] [balls of]

radii less than 1; namely, [�] �the� following [�] theorem holds:

5.5 Theorem (Taylor theorem for B-functions). For every f ∈B, a,h ∈ Zp
and k = 1, 2, 3,... the following equality holds:



i=0 [i][!]



= i

- [�][∞]



f (a + p [k] h) = f (a)+ f [′] (a) - p [k] h + [f][ ′′][(][a][)] - p [2][k] h [2] + [f][ ′′′][(][a][)] - p [3][k] h [3] + ···, (5.5.1)

2! 3!



where, as usual, f [(][j][)] (a) stands for the j [th] derivative of the function f at the point
a ∈ Zp. Moreover, all [f] [(][j] j [)] ! [(][a][)] are p-adic integers, j = 0, 1, 2,....


Proof. We prove the second claim of the theorem first:

5.6 Lemma. Under conditions of Theorem 5.5, all [f] [(][j] j [)] ! [(][a][)] are p-adic integers.



Proof of Lemma 5.6. As we have demonstrated in [5], for every f ∈B and every
x ∈ Zp



f [′] (x) =



∞
�i=1



(−1) [i][+1] [∆][i][f] [(][x][)], [6] (5.6.1)

i



where ∆is a difference operator; ∆f (x) = f (x +1) - f (x). Thus, as ∆ xi = i−x1,

from (5.4.1) we have f [′] (x) = k=0 xk ∞i=1 [(][−][1)][i][+1][ a][k] i [+][i] and further by�induction,� - 
                 - ��

∞

[�][∞]



x
i−1




where ∆is a difference operator; ∆f (x) = f (x +1) - f (x). Thus, as ∆



=




∞
i=1 [(][−][1)][i][+1][ a][k] i [+][i]
��



x
i




k=0



x
k




i [+][i] and further by induction,



i1,i2,...,in≥1



(−1) [n][+][i][1][+][i][2][+][···][+][i][n] .



f [(][n][)] (x) =



∞
�k=0



ak+i1+i2+···+in



i1 · i2 ··· in



k=0



x
�k





i1,i2�,...,i



However,


i1,i2�,...,in≥1



i1,i2�,...,in≥1
i1+i2+...+in=s



ak+i1+i2+···+in

i1 · i2 ··· in



ak+s

(−1) [n][+][s],

i1 · i2 ··· in



(−1) [n][+][i][1][+][i][2][+][···][+][i][n] =



∞
�s=n



(5.6.2)
and i1a·ik2+···sin [=] [a][k] s [+] ! [s] i1·i2s···! in [∈] [Z][p] [since] [both] [(][i][1][+] i1 [i][2] ·i [+] 2··· [···] i [+] n [i][n][)!] ∈ Z and (akk++ss)! [∈] [Z][p][,] [see] [the]



and i1a·ik2+···sin [=] [a][k] s [+] ! [s] i1·i2s···! in [∈] [Z][p] [since] [both] [(][i][1][+] i1 [i][2] ·i [+] 2··· [···] i [+] n [i][n][)!] ∈ Z and (akk++ss)! [∈] [Z][p][,] [see] [the]

definition of a B-function (5.4.1) for the latter. Thus, the sum



s!



i1·i2s···! in [∈] [Z][p] [since] [both] [(][i][1][+] i1 [i][2] ·i [+] 2··· [···] i [+] n [i][n][)!]



i1,i2�,...,in≥1
i1+i2+...+in=s



ak+s
i1 · i2 ··· in



σs =



�,...,i



(−1) [n][+][s]



6 However, it is well known that whenever the left-hand side is convergent, it converges to f ′(x)


in the right-hand side of (5.6.2) is a p-adic integer. Moreover, as i1a·ik2+···sin [=] j1a·jk2+···sjn
whenever j1,j2,...,jn is a permutation of i1,i2,...,in, the sum σs is a multiple of
n!, i.e., [σ] n [s] ! [∈] [Z][p][.] [This] [proves] [the] [lemma.]

The rest of the proof of the theorem follows from a general result of Y. Amice,

[1]: The result implies that any B-function is analytic of order 1; this constitutes
the first claim of Theorem 5.5.

Indeed, according to [1, Ch. III, Sec. 10, Th. 3, Cor. 1(c)] the function f (x) =
∞i=0 [a][i][ ·][ i][!] xi (ai ∈ Qp) is locally analytic of order n on Zp (that is, f (a + p [n] h) =

∞

- [p][in][h][i f] - [(][n] - [)][(][a][)] for h ∈ Z ) if and only if



∞i=0 [a][i][ ·][ i][!] xi (ai ∈ Qp) is locally analytic of order n on Zp (that is, f (a + p [n] h) =

∞

�i=0 [p][in][h][i f] - [(][n] �i [)] ! [(][a][)] for h ∈ Zp) if and only if




x
i

[(]




i! for h ∈ Zp) if and only if



1 - [1]

- p [n]




 - logp ∥ai∥p




= +∞,




lim
i→∞



i
�p - 1 [·]



which obviously holds with n = 1 for any B-function f in force of the definition of
the class B, see (5.4.1).


Now we state the main result of the section.


5.7 Theorem. Let the function f lie in B. The function f is ergodic on the
sphere Sp−r(y) of sufficiently small [7] radius p [−][r] if and only if one of the following
alternatives holds:


1. Whenever p is odd, then simultaneously

    - f (y) ≡ y (mod p [r][+1] ),

    - f [′] (y) generates the whole group of units modulo p [2] .
2. Whenever p = 2, then simultaneously

    - f (y) ≡ y (mod 2 [r][+1] ),

    - f (y)̸ ≡ y (mod 2 [r][+2] ),

    - f [′] (y) ≡ 1 (mod 4).


Proof. As it immediately follows from Theorem 5.5, for every g ∈B and all k ∈ Zp,
k = 1, 2, 3,... the following equality holds


g(a + p [k] h) = g(a)+ g [′] (a)          - p [k] h + p [2][k] h [2]          - ˆg(h), (5.7.1)


for a suitable C-function gˆ of variable h. [8]

Since f (y) = y + p [r] z for a suitable z ∈ Zp in view of Proposition 5.1, we deduce
from (5.7.1) that the following equalities hold:


f (y + p [r] s + p [r][+1] S) = f (y)+(p [r] s + p [r][+1] S)  - f [′] (y)+ p [2][r]  - (s + pS) [2]  - wˆ(s + pS) =

y + p [r] z + p [r] s        - f [′] (y)+ p [r][+1] S · f [′] (y)+ p [2][r]        - v(s)+ p [2][r][+1]        - w(S), (5.7.2)


7 p−r < 1 in case p > 3, and p−r < p1 [in] [case] [p][ ≤] [3]
8 Of course, coefficients of series (5.4.1) that represents the function p2k · g ∈B depend also on a
and k, but this is of no importance at the moment


where v, wˆ and w are C-functions in the respective variables (note that we have
used (5.7.1) twice; with g = f, a = y, p [k] h = p [r] s + p [r][+1] S, for the first time, and with
g = w, a = s, p [k] h = p [S] ), for the second time. Note that w depends also on s, yet
this is of no importance in future argument.

Iterating (5.7.2) we obtain



p [2][r] - ˘v(s)+ p [2][r][+1] - w˘(S), (5.7.3)



f [p][−][1] (y + p [r] s + p [r][+1] S) = y + p [r] z



p−2
�i=0



(f [′] (y)) [i] + p [r] s - (f [′] (y)) [p][−][1] + p [r][+1] S · (f [′] (y)) [p][−][1] +



for suitable v˘ and w˘, which are B-functions now (since they are obtained with the
use of compositions of C-functions).

Now, to satisfy condition (2) of Lemma 5.4, the ball y + p [r] s + p [r][+1] Zp must be
invariant under action of f [p][−][1], and f [p][−][1] must act ergodically on this ball. However,
5.7.3 implies that the ball is invariant if and only if



σ(z,s) = z



p−2
�i=0



(f [′] (y)) [i] + s - (f [′] (y)) [p][−][1] ≡ s (mod p). (5.7.4)



Assuming the ball is invariant, we have σ(z,s) = s + p - γ(z,s) for a suitable p-adic
integer γ(z,s). So, having s fixed, from 5.7.3 we see under this assumption that


f [p][−][1] (y +p [r] s+p [r][+1] S) = y +p [r] s+p [r][+1] ·(γ(z,s)+S ·(f [′] (y)) [p][−][1] +p [r][−][1] ·v˘(s)+p [r] - ˘w(S));


Thus, to satisfy condition (2) of Lemma 5.4, the following B-function


Gz,s(S) = γ(z,s)+ S · (f [′] (y)) [p][−][1] + p [r][−][1]       - ˘v(s)+ p [r]       - w˘(S) (5.7.5)


in variable S must be ergodic on Zp.

However, B-functions (in particular, polynomials with p-adic integer coefficients)
that are ergodic on Zp are completely characterized in [5]. [9] We state the result as
the following lemma.


5.8 Lemma. A B-function is ergodic on Zp if and only if it is transitive modulo
p [3] for p ∈{2, 3}, or modulo p [2], otherwise.


Hence, if r  - 1 in case p > 3, or if r  - 2 in case p ≤ 3, we conclude that the
B-function Gz,s(S) of (5.7.5) is ergodic on Zp if and only if the polynomial


Lz,s(S) = γ(z,s)+ p [r][−][1]          - ˘v(s)+ S · (f [′] (y)) [p][−][1] (5.8.1)


of degree 1 in variable S is transitive modulo p [2] for p > 3, or modulo p [3] for p ≤ 3.


9 As for polynomials with integer coefficients, M. V. Larin was the first who gave the characterization in the beginning of 1980 [th] . He used different terminology and techniques and published
his result in [19] only in 2002. Also the characterization for polynomials over Zp with odd p could
be derived from a general study of cycle structure of polynomial mappings in [13]


Necessary and sufficient conditions providing the polynomial α + β · x ∈ Zp[x] is
transitive modulo p [k] for k ≥ 2 are well known, see e.g. [18, Section 3.2.1]. We again
state the result as the lemma.

5.9 Lemma. The polynomial α + β · x ∈ Zp[x] is transitive modulo p [k] for some
k ≥ 2 (equivalently, for all k = 1, 2,...) [10] if and only if the following conditions hold
simultaneously:


  - α̸ ≡ 0 (mod p);

  - β ≡ 1 (mod p) for odd p, and β ≡ 1 (mod 4) for p = 2.


From this lemma in view of (5.8.1) we immediately conclude that f [′] (y)̸ ≡ 0
(mod p). Now 5.7.2 immediately implies that to satisfy condition (1) of Lemma
5.4, the mapping s �→ z + sf [′] (y) (mod p) must cyclically permute elements of the
multiplicative group (i.e., the whole group of units) (Z/pZ) [∗] of the field Z/pZ.
Hence, z ≡ 0 (mod p) (that is, f (y) ≡ y (mod p [r][+1] )) since otherwise s �→ 0 (mod p)
for s ≡− f [′] z(y) [(mod] [p][). From this moment we start considering] [the two cases][ p][ = 2]
and p > 2 separately.


Case 1: p > 2. In this case the mapping s �→ sf [′] (y) (mod p) cyclically permutes
elements of (Z/pZ) [∗] if and only if f [′] (y) is a primitive element of the field Zp (that
is, f [′] (y) generates the cyclic group (Z/pZ) [∗] ).

Whenever this holds, each ball y + p [r] s + p [r][+1] Zp, s ∈{1, 2,...,p  - 1} is invariant
under action of f [p][−][1] in view of (5.7.4). Moreover, since z ≡ 0 (mod p), in case f [′] (y)
is primitive modulo p we have that σ(z,s) ≡ s · (f [′] (y)) [p][−][1] (mod p [2] ) and whence
γ(z,s) ≡ bs (mod p), where (f [′] (y)) [p][−][1] = 1 + pb, b ∈ Zp (see (5.7.4) and the text
thereafter for the definition of σ(z,s) and γ(z,s)).

Now, the polynomial (5.8.1) in variable S is ergodic on Zp (and so condition (2)
of Lemma 5.4 is satisfied) if and only if b̸ ≡ 0 (mod p), see Lemma 5.9. Yet this
means that f [′] (y) must be a generator of the multiplicative group (Z/p [2] Z) [∗] .


Case 2: p = 2. In this case the sphere S2−r (y) = y + 2 [r] + 2 [r][+1] Z2 is a ball, see
(5.0.1). Moreover, the above condition f [′] (y)̸ ≡ 0 (mod p) means that f [′] (y) ≡ 1
(mod 2), and so the condition that the mapping s �→ sf [′] (y) (mod p) is a single
cycle permutation on the multiplicative group (Z/pZ) [∗], which just means that
z + f [′] (y) ≡ 1 (mod 2) in this case, is automatically satisfied since we have already
proved that z ≡ 0 (mod p), (i.e., z = pc for suitable c ∈ Zp) for any p.

Further, the condition that the polynomial Lz,s(S) in variable S is transitive
modulo p [3] implies that f [′] (y) ≡ 1 (mod 4), see (5.8.1) and Lemma 5.9. That is,
f [′] (y) = 1 + 4b for some b ∈ Z2. Hence γ(z,s) = c + 2b (see (5.7.4) and the text
thereafter), so in view of (5.8.1) and Lemma 5.9, to provide the polynomial Lz,s(S)
is transitive modulo 8, must be c ≡ 1 (mod 2); that is, f (y) = y +2 [r] z = y +2 [r][+1] c̸ ≡ y
(mod 2 [r][+2] ). This proves Theorem 5.7.


10 So in view of Theorem 1.2, the lemma states necessary and sufficient conditions providing a
polynomial of degree 1 over Zp is ergodic on Zp: It must be transitive modulo p for odd p, or
modulo 4 for p = 2.


The first important consequence of Theorem 5.7 is a solution of the problem of
A. Khrennikov mentioned in Section 1:


5.10 Proposition. The perturbed monomial mapping f : x �→ x [ℓ] + q(x), where
q(x) = p [r][+1] u(x) for some function u ∈B (e.g., for a polynomial u(x) ∈ Zp[x]) is
ergodic on the sphere Sp−r(1) (where r > 1) if and only if ℓ is a generator of the
multiplicative group (Z/p [2] Z) [∗] .


Proof. Immediately follows from Theorem 5.7 with the only exception of the case
p = 3 and r = 2. To handle this case, some extra efforts should be undertaken.
Namely, for p = 3 in view of Theorem 5.5 one obtains


f [2] (1+3 [r] s +3 [r][+1] S) = f [2] (1)+(3 [r] s +3 [r][+1] S)  - f [′] (f (1))  - f [′] (1)+

1

[w][ˆ][(][S][)][,] (5.10.1)
2 [(3][r][s] [+3][r][+1][S][)][2][ ·] [(][f][ ′′][(][f] [(1))] [·] [(][f][ ′][(1))][2][ +] [f][ ′][(][f] [(1))] [·] [f][ ′′][(1))+3][3][r][+1][ ·]


where wˆ(S) is a B-function in variable S. Now taking f (x) = x [ℓ] + 3 [r][+1] q(x), from
(5.10.1) we obtain


f [2] (1+3 [r] s +3 [r][+1] S) = 1+(ℓ +1)3 [r][+1] u(1)+(3 [r] s +3 [r][+1] S)  - ℓ [2] +

1
(5.10.2)
2 [(3][r][s] [+3][r][+1][S][)][2][ ·] [ℓ][2][(][ℓ] [−] [1)(][ℓ] [+1)+3][2][r][+1][v][(][s][)+3][2][r][+2][w][(][S][)][,]


where v and w are B-functions in variables s and S, respectively. However, ℓ must
be primitive modulo 3 (see Case 2 of the proof of Theorem 5.7); so ℓ ≡ 2 (mod 3).
Hence, ℓ [2] = 1 + 3b for a suitable b ∈ Z. Also, ℓ(ℓ - 1)(ℓ + 1) is a multiple of 3;
combining this altogether with (5.10.2) we obtain:


f [2] (1+3 [r] s +3 [r][+1] S) = 1+3 [r] s +3 [r][+1]  - (b +(ℓ +1)  - u(1)+ Sℓ [2] +

3 [r]                       - ˘v(s)+3 [r][+1]                       - w˘(S)), (5.10.3)


for suitable B-functions v˘ and w˘. Now we must check whether the B-function


L(S) = b +(ℓ +1)        - u(1)+ Sℓ [2] +3 [r]        - ˘v(s)+3 [r][+1]        - w˘(S)


is ergodic on Z3; cf. (5.7.5) where the residue term is p [r] - ˘w(S) rather than 3 [r][+1] - ˘w(S)
as in the case under consideration. The reason for this is that now extra factor 3
in the fourth term of 5.10.2 arises because of the multiplier ℓ(ℓ - 1)(ℓ +1).

Applying Lemmas 5.8 and 5.9 to the B-function L in variable S we see that L
is ergodic on Zp if and only if b̸ ≡ 0 (mod 3) (since (ℓ + 1)q(1) ≡ 0 (mod 3); we
remind that ℓ ≡ 2 (mod 3)). Thus, we finally conclude that ℓ must be primitive
modulo p [2] .


There are some more consequences of Theorem 5.7. To start with, Theorem 1.3,
which is stated in Section 1, becomes now obvious in view of Theorem 5.7 and
Corollary 5.2.

Yet another immediate consequence follows:


5.11 Corollary. Let y ∈ Zp be a fixed point of the function f ∈B, and let p be odd.
Then, f is ergodic on all spheres around y of sufficiently small radii if and only if
f is ergodic on some sphere around y of a sufficiently small radius.


Some known results on ergodicity of polynomial mappings also follow from
Theorem 5.7. For instance, [11] concerns ergodicity of simple polynomial mappings
Ma,ℓ : z �→ az [ℓ] on spheres, where ℓ> 0 is rational integer, a ∈ Zp. From Hensel’s
Lemma it follows that whenever ℓ ≡ 1 (mod p) and a ∈ Bp−1(1), the mapping
Ma,ℓ has a unique fixed point x0 ∈ Bp−1(1) (see [11, Lemma 8.2]). Under these
assumptions, from Theorem 5.7 it immediately follows that Ma,ℓ is ergodic on
Sp−r(x0) (for p odd) if and only if a - ℓ is primitive modulo p [2], that is, if and only if
ℓ is primitive modulo p [2] since a ≡ 1 (mod p) by the assumption; cf. [11, Theorem
8.4]. Similarly, the translation Ta,b : z �→ az + b, with a,b ∈ Zp, has a fixed point
y0 = 1−b a [∈] [Q][p] [whenever] [a][ = 1. In] [case][ y][ ∈] [Z][p][, Theorem] [5.7][ yields] [T][a,b] [is ergodic on]
Sp−r(y) if and only if a is primitive modulo p [2], cf. [11, Theorem 7.3]. [11]

In view of Theorem 5.7 it is obvious that these results remain true in a ‘perturbed
form’, that is, for mappings z �→ Ma,ℓ(z)+ p [r][+1] v(z) and z �→ Ta,b + p [r][+1] v(z), where
v is an arbitrary polynomial over Zp (or even a B-function), despite in this case x0
(respectively, y0) are not necessarily fixed points of the corresponding mappings.

Some important functions (for instance, some compatible integer-valued polynomials over Qp; i.e., those polynomials, which have not necessarily integer p-adic
coefficients, that map Zp into itself, and that satisfy Lipschitz condition with a
constant 1 everywhere on Zp) do not lie in B. However, they lie in a wider class
A, which is also introduced and studied in [5]: By the definition, the function
f : Zp → Zp lies in A if and only if f is compatible (i.e., satisfies Lipschitz condition with a constant 1), and p [n] f ∈B for some non-negative rational integer n. It
is important to note that Theorem 5.7 remains true for A-functions.

Namely, since f = p1 [n] [f][¯] [for] [a] [suitable] [B][-function] [f][¯] [and] [suitable] [non-negative]
rational integer n, from Theorem 5.5 we immediately conclude that Taylor theorem
for every A-function f holds in the following form:


5.12 Theorem (Taylor theorem for A-functions). For every f ∈A, a,h ∈ Zp
and k = 1, 2, 3,... the function f (a + p [k] h) in variable h could be represented via
convergent Taylor series


f (a + p [k] h) = f (a)+ f [′] (a)   - p [k] h + [f][ ′′][(][a][)]   - p [2][k] h [2] + [f][ ′′′][(][a][)]   - p [3][k] h [3] + ··· . (5.12.1)

2! 3!


Note that [f] [(][j] j [)] ! [(][a][)] are not necessarily p-adic integers now; however, in view of the

second claim of Theorem 5.5, ∥ [f] [(][j] j [)] ! [(][a][)] ∥p ≤ p [n] for all j = 0, 1, 2,.... Moreover, f [′] (a)

is a p-adic integer: It is not difficult to prove that a derivative of a compatible
function is a p-adic integer at any point the derivative exists, see e.g. [5].


11 We note however that we prove not exactly the same results as in [11] since we impose
conditions that are slightly different from the ones in [11].


Thus, we can re-write key equation 5.7.1 of Theorem 5.7 in the following form:


g(a + p [k] h) = g(a)+ g [′] (a)         - p [k] h + p [2][k][−][n]         - h [2]         - ˆg(h), (5.12.2)


where gˆ ∈C and k is sufficiently large (to make 2k − n positive). Then from (5.7.2)
we obtain (for a sufficiently large r) that


f (y + p [r] s + p [r][+1] S) = f (y)+(p [r] s + p [r][+1] S)  - f [′] (y)+ p [2][r][−][n]  - (s + pS) [2]  - wˆ(s + pS) =

y + p [r] z + p [r] s     - f [′] (y)+ p [r][+1] S · f [′] (y)+ p [2][r][−][n]     - v(s)+ p [2][r][+1][−][n]     - w(S), (5.12.3)


where v, wˆ and w are C-functions in the respective variables. Now we assume that
r is so large that 2r − n ≥ r +3 and finish the proof in the same way as in the one
of Theorem 5.7. Note that now how small the sphere Sp−r(y) must be to satisfy
the theorem depends not only on p (as it is in case of Theorem 5.7) but also on n,
i.e., on the function f .

Now in the same manner we could re-state the rest of results of the section for
A-functions rather than for B-functions. We omit details.

We note in conclusion that Theorems 5.5 and 5.12 imply that despite a Bfunction (or, an A-function) f may be non-analytic on Zp, it is analytic on every
ball a + pZp; that is, f is locally analytic of order 1, in terminology of [22].

### 6. DISCUSSION


Main results of the paper are Theorem 1.2, which characterizes measure-preserving
(or ergodic) transformations of the space of p-adic integers Zp, and Theorem 5.7,
which characterizes ergodic transformations of a p-adic sphere, and which gives
a solution to the problem of A. Khrennikov mentioned in the introduction. All
the transformations are assumed to be compatible, that is, satisfying Lipschitz
condition with a constant 1 (the latter class is denoted via L1).

To demonstrate the importance of Theorem 1.2 for the p-adic ergodic theory, we
use for some time the already mentioned mappings, translations Ta,b : z �→ az + b
and simple polynomial mappings Ma,ℓ : z �→ az [ℓ] as running examples, since these
mappings have seemingly attracted certain attention in the p-adic ergodic theory:
We already have refer to [11] in this connection. Also, paper [12] considers the
ergodicity of the mapping Ma : z �→ az on the sphere Sp−1(0) in connection with
a distribution modulo p [n] of Fibonacci numbers. In [21] ergodic decompositions of
continuous automorphisms of the additive group Zp were studied; the latter are of
the form Ma for a ∈ S1(0).

We see the role Theorem 1.2 (together with Note 5.3, with notes that precede
Note 5.3, and with Lemma 5.4) plays in study of ergodicity of mappings on spheres
and balls, as follows: These results act like a bridge connecting together results from
the p-adic ergodic theory with the number-theoretic results concerning residue rings
Z/p [n] Z.

For instance, Theorem 1.2 implies that the translation Ta,b is ergodic on Zp
if and only if the mapping T [¯] a,b : z �→ az + b (mod p [n] ) is transitive for all n =


1, 2,.... However, the latter mapping is the recurrence law of the so-called ‘linear
congruential generator’, which is very well known to computer scientists, and which
is often used in software to produce pseudorandom sequences, see [18, Section 3.2.1].
In the latter case it is important that the period of the sequence is a maximum
possible, i.e., p [n] . We already have quoted the corresponding criterion during the
proof of Theorem 5.7, see Lemma 5.9 there; here we mention only that this Lemma
is a 40-year old result of Hull and Dobell, see [18, Section 3.2.1, Theorem A].

Moreover, using the same approach (and Lemma 5.4) we immediately conclude
that the translation Ma is ergodic on the sphere Sp−r(0) if and only if a is a
generator of the multiplicative group Z/p [n] Z for all n = 1, 2,.... Again, it is wellknown (the result goes back to Gauss, see [18, Section 3.2.1, Theorem B, Exercise
12]) that this holds if and only if a is primitive modulo p, and a [p][̸ ] ≡ 1 (mod p [2] );
that is, if and only if a is a generator of the cyclic group (Z/p [2] Z) [∗] . Now cf. [12,
Theorem 1] and [11, Theorem 7.2].

Another use of Theorem 1.2 is that it brings a number of examples of ergodic
transformations of balls and spheres, and moreover, invokes earlier results in order
to obtain complete characterizations (in various forms) of ergodic transformations
of the space Zp. Actually, in [3, 5, 7, 9, 8] we have proved a number of results
on transitivity of compatible mappings modulo p [n] for all n. That is, in view of
Theorem 1.2 these are statements about ergodicity of the mappings. Among them,
the following results are of interest:


  - ‘Closed’ form of ergodic functions: For arbitrary v ∈L1, the function
f (x) = 1+ x + p   - (v(x +1)   - v(x)) is ergodic on Zp; in case p = 2 the converse
is true: Any ergodic function f ∈L1 is of the form f (x) = 1+ x +2   - (v(x +1)   v(x)), for a suitable v ∈L1.

  - Representation via Mahler’s series: For p = 2 the function f : Zp → Zp is
compatible [12] and ergodic on Zp if and only if



x

,

- i 


f (x) = 1+ x +



∞
�i=1



ci · p [⌊][log][p][(][i][+1)][⌋][+1]



for suitable ci ∈ Zp. For p = 2 the conditions remain sufficient, and not
necessary.

  - Ergodicity of polynomials over Qp: A polynomial f (x) ∈ Qp[x] of degree
d with rational (and not necessarily integer) coefficients is integer-valued (i.e.,
f (Zp) ⊂ Zp)) compatible, and ergodic on Zp if and only if f takes values
in Zp at the points 0, 1,...,p [⌊][log][p][ d][⌋][+3]   - 1, and the mapping z �→ f (z) mod
p [⌊][log][p][ d][⌋][+3] is compatible and transitive on the residue ring Z p [⌊][log][p][ d][⌋][+3] Z. Thus,

to check whether the polynomial f (x) ∈ Qp[x] is, simultaneously,� integervalued, satisfies Lipschitz condition with a constant 1, and is ergodic, it is
enough to evaluate it at approximately dp [3] points.


12
this means, we recall, that f lies in L1


Theorem 5.7 gives a complete description of B-functions that are ergodic on a
p-adic sphere. The class B (which is, loosely speaking, a closure in the sense of
Stone-Weierstrass theorem of the class P of all polynomials over Zp) contains the
class C of all functions that could be represented by everywhere convergent power
series over Zp (thus, all C-functions are analytic on Zp). However, B is wider than
C, a B-function is not necessarily analytic on Zp.

With the use of Theorem 5.7 we immediately obtain a number of examples of
various functions that are ergodic on a p-adic sphere: For instance, whenever a
positive rational integer ℓ generates modulo p [2] the whole group of units of the
residue ring Z/p [2] Z, the functions 1+ ℓ - (−1+ x + p [2] - v(x)) and ℓ - (ax + a [x] - 2a)+1
are ergodic on all (sufficiently small) spheres around 1, for every a ∈ 1 + p [2] Zp
and every B-function v (say, for v being a polynomial over Zp); accordingly, the
functions ℓ - x +lnp(1+ p [2] x) and 1+ℓ·px [2] x [are ergodic on all (sufficiently] [small) spheres]
around 0 (here lnp stands for the p-adic logarithm).

With respect to the problem of A. Khrennikov on ergodicity of perturbed
monomial mappings on spheres, it worth notice that in virtue of Theorem 5.7
the answer for the problem is affirmative if the perturbations are ‘p-adically small’
B-functions (and even A-functions), and not only ‘p-adically small’ polynomials
over Zp, as in the original statement of the problem: e.g., x [ℓ] + [1] [(][x][p][ −] [x][)][2][.]



over Zp, as in the original statement of the problem: e.g., x [ℓ] + p [1] [(][x][p][ −] [x][)][2][.]

Also, with the use of the above mentioned criterion of ergodicity for B-functions
on Zp (see Lemma 5.8) we immediately conclude that the following functions are
ergodic on Zp: ax + a [x] with a ∈ 1+ pZp, 1+ x + p [3] [,] [1+] [x] [+] [p][3][ ·] [(1+] [px][)] 1+1px, etc.



ergodic on Zp: ax + a [x] with a ∈ 1+ pZp, 1+ x + 1+p [3] px [,] [1+] [x] [+] [p][3][ ·] [(1+] [px][)] 1+1px, etc.

Some important functions (e.g., the above mentioned compatible and integervalued polynomials over Qp) do not lie in B. However, they lie in a wider class A:
By the definition, f ∈A if and only if f is compatible and p [n] f ∈B for some nonnegative rational integer n. Theorem 5.7, as well as the consequences it implies,
remain true for A-functions. Here are examples of A-functions (which are not Bfunctions) that are ergodic on all sufficiently small spheres around 0 (ℓ is the same
as above): ℓ - x +lnp(1+ p [2] x)+ [1][(][x][p][ −] [x][)][2] [and] ℓ·x [2] [+] [1][(][x][p][ −] [x][)][2][.]



as above): ℓ - x +lnp(1+ p [2] x)+ p [1][(][x][p][ −] [x][)][2] [and] 1+ℓ·px [2] x [+] [1] p [(][x][p][ −] [x][)][2][.]

We have demonstrated also that all A-functions (whence, all B-functions) are
locally analytic of order 1, in terminology of [22]. Within this context it would be
interesting to study whether it is possible to expand Theorem 5.7 to the class of
all compatible functions that are locally analytic of order n, n = 1, 2,....


### ACKNOWLEDGMENTS

I am grateful to Professor Andrei Khrennikov for (a number of!) fruitful discussions,
and also for his hospitality during my stay at the University of V¨axj¨o. I am indebted
to Professor Franco Vivaldy for his stimulating questions, and to Professor Igor
Volovich for his interest to my area of research. Last, but not the lest, I wold like
to express my admire with Professor Branko Dragovich for his really great work
of organizing this excellent conference, the 2 [nd] International Conference on p-adic
Mathematical Physics.


### REFERENCES

1. Y. Amice. Interpolation p-adique. Bull. Soc. Math. France, 92:117–180, 1964.
2. V. Anashin, A. Bogdanov, and I. Kizhvatov. ABC: A New Fast Flexible Stream Cipher,
Version 2. Available from [http://crypto.rsuh.ru/papers/abc-spec-v2.pdf,](http://crypto.rsuh.ru/papers/abc-spec-v2.pdf) 2005.
3. V. S. Anashin. Uniformly distributed sequences of p-adic integers. Mathematical Notes,
55(2):109–133, 1994.
4. V. S. Anashin. Uniformly distributed sequences in computer algebra, or how to constuct
program generators of random numbers. J. Math. Sci., 89(4):1355–1390, 1998.
5. V. S. Anashin. Uniformly distributed sequences of p-adic integers, II. Discrete Math. Appl.,
12(6):527–590, 2002. A preprint available from [http://arXiv.org/math.NT/0209407.](http://arXiv.org/math.NT/0209407)
6. V. S. Anashin. On finite pseudorandom sequences. In Kolmogorov and contemporary
mathematics., pages 382–383, Moscow, June 2003. Russian Academy of Sciences, Moscow
State University. Abstracts of the Int’l Conference.
7. V. S. Anashin. Pseudorandom number generation by p-adic ergodic transformations. Available from [http://arxiv.org/abs/cs.CR/0401030,](http://arxiv.org/abs/cs.CR/0401030) January 2004.
8. V. S. Anashin. Pseudorandom number generation by p-adic ergodic transformations: An
addendum. Available from [http://arxiv.org/abs/cs.CR/0402060,](http://arxiv.org/abs/cs.CR/0402060) February 2004.
9. Vladimir Anashin. Uniformly distributed sequences over p-adic integers. In I. Shparlinsky
A. J. van der Poorten and H. G. Zimmer, editors, Number theoretic and algebraic methods
in computer science. Proceedings of the Int’l Conference (Moscow, June–July, 1993), pages
1–18. World Scientific, 1995.
10. Vladimir Anashin, Andrey Bogdanov, and Ilya Kizhvatov. Increasing
the ABC Stream Cipher Period. Technical report, ECRYPT, July 2005.
[http://www.ecrypt.eu.org/stream/papersdir/050.pdf.](http://www.ecrypt.eu.org/stream/papersdir/050.pdf)
11. J. Bryk and C. E. Silva. Measurable dynamics of simple p-adic polynomials. Amer. Math.
Monthly, 112(3):212–232, 2005.
12. Z. Coelho and W. Parry. Ergodicity of p-adic multiplications and the distribution of
Fibonacci numbers. In Topology, Ergodic Theory, Real Algebraic Geometry, number 2 in
Amer. Math. Soc. Transl. Ser. 2, pages 51–70. American Mathematical Society, Providence,
2001.
13. D. L. Desjardins and M. E. Zieve. On the structure of polynomial mappings modulo an odd
prime power. Available at [http://arXiv.org/math.NT/0103046,](http://arXiv.org/math.NT/0103046) 2001.
14. M. Gundlach, A. Khrennikov, and K.-O. Lindahl. Ergodicity on p-adic sphere. In German
Open Conference on Probability and Statistics, page 61, University of Hamburg, March 21–24
2000.
15. A. Khrennikov and K.-O. Lindahl. On ergodic behavior of p-adic dynamical systems. Infinite
Dimensional Analysis, Quantum Probability and Related Topics, 4(4):569–577, 2001.
16. A. Yu. Khrennikov, K.-O. Lindahl, and M. Gundlach. Ergodicity in the p-adic framework.
In S. Albeverio, N. Elander, W. N. Everitt, and P. Kurasov, editors, Operator Methods in
Ordinary and Partial Differential Equations (S.Kovalevski Symproium, Univ. of Stockholm,
June 2000), volume 132 of Operator Methods: Advances and Applications. Birkh¨auser, BaselBoston-Berlin, 2002.
17. A. Yu. Khrennikov and M. Nilsson. p-adic deterministic and random dynamics. Kluver
Academic Publ., Dordrecht etc., 2004.
18. D. Knuth. The Art of Computer Programming, volume 2/Seminumerical Algorithms.
Addison-Wesley, Third edition, 1998.
19. M. V. Larin. Transitive polynomial transformations of residue class rings. Discrete Mathematics and Applications, 12(2):141–154, 2002.
20. K. Mahler. p-adic numbers and their functions. Cambridge Univ. Press, 1981. (2nd edition).
21. R. Oselies and H. Zieschang. Ergodische Eigenschaften der Automorphismen p-adischer
Zahlen. Arch. Math., 26:144–153, 1975.
22. W. H. Schikhof. Ultrametric calculus. Cambridge University Press, 1984.


