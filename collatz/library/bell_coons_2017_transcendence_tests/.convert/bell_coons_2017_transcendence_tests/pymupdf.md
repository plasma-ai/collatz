TRANSCENDENCE TESTS FOR MAHLER FUNCTIONS


JASON P. BELL AND MICHAEL COONS


Abstract. We give two tests for transcendence of Mahler functions. For our
first, we introduce the notion of the eigenvalue λF of a Mahler function F (z),
and develop a quick test for the transcendence of F (z) over C(z), which is
determined by the value of the eigenvalue λF . While our first test is quick
and applicable for a large class of functions, our second test, while a bit slower
than our first, is universal; it depends on the rank of a certain Hankel matrix
determined by the initial coefficients of F (z). We note that these are the first
transcendence tests for Mahler functions of arbitrary degree. Several examples
and applications are given.


1. Introduction

A function F (z) ∈ C[z] is called a k-Mahler function provided there are integers
k ⩾ 2 and d ⩾ 1 such that

(1) a0(z)F (z) + a1(z)F (z [k] ) + + ad(z)F (z [k][d] ) = 0,
                                         - · ·

for some polynomials a0(z), . . ., ad(z) C[z]. The minimal such positive integer d
∈
is called the degree of the k-Mahler function F (z).

These functions were introduced by Mahler [18, 19, 20], who was interested in
the transcendence of several specific Mahler functions and their special values. The
classical example is the Fredholm number n⩾0 [2][−][2][n][,] [the] [transcendence] [of] [which]

follows from the transcendence of the associated function A(z) = n⩾0 [z][2][n] [that]

[�]



classical example is the Fredholm number n⩾0 [2][−][2][n][,] [the] [transcendence] [of] [which]

follows from the transcendence of the associated function A(z) = n⩾0 [z][2][n] [that]

[�]

satisfies the Mahler functional equation

[�]



follows from the transcendence of the associated function A(z) = n⩾0 [z][2][n] [that]

satisfies the Mahler functional equation

[�]



zA(z) − (z + 1)A(z [2] ) + A(z [4] ) = 0.



The function A(z) is the canonical example of a function that has the unit circle
as a natural boundary, and so it is transcendental; indeed, this example is included
in Whittaker and Watson’s classic text, A Course of Modern Analysis [24, Section 5·501], which first appeared well-before the work of Mahler.

In a step towards classifying the diffeo-algebraic nature of Mahler functions,
B´ezivin [4] showed that a Mahler function, which satisfies a homogeneous linear
differential equation, is necessarily rational. Since algebraic functions satisfy such
differential equations, his result shows that an irrational Mahler function cannot be
algebraic. Thus in order to determine the transcendence of a Mahler function, one
need only show irrationality.

Until now, only ad hoc methods have been used to prove the transcendence of
various Mahler functions. In this short paper, we rectify this situation by providing
two tests for transcendence of Mahler functions. Our first test is formulated by
associating a characteristic polynomial to a Mahler function. If this characteristic


Date: April 17, 2018.
2010 Mathematics Subject Classification. Primary 11J91; Secondary 39A06, 30B30.
Key words and phrases. Transcendence, Mahler functions, radial asymptotics.
The research of J. P. Bell was supported by NSERC grant 31-611456 and the research of
M. Coons was supported by ARC grant DE140100223.


1


2 JASON P. BELL AND MICHAEL COONS


polynomial has distinct nonzero roots (in C), then there is a root λF that is naturally associated to F (z), which we call the eigenvalue of F (z). Our first test is
stated in Figure 1.


Eigenvalue test for transcendence of Mahler functions.


Let k ⩾ 2 and d ⩾ 1 be integers and F (z) be a k-Mahler function converging
inside the unit disc satisfying



a0(z)F (z) + a1(z)F (z [k] ) + + ad(z)F (z [k][d] ) = 0,
                         - · ·



for polynomials a0(z), . . ., ad(z) C[z]. Set ai := ai(1) and form the polynomial
∈



pF (λ) := a0λ [d] + a1λ [d][−][1] + · · · + ad−1λ + ad.



If a0ad = 0 and pF (λ) has distinct roots, then the function F (z) is transcendental
over C(z) provided

   - thep(k [n] eigenvalue) = 0 for allλFn= ∈ kZ [n] orfor any n Z.

   - ∈

If λF = k [n] for some n Z, the test is inconclusive.
∈


Figure 1. Eigenvalue test for transcendence of Mahler functions.


While our first test can be completed quickly, it applies only to Mahler functions
satisfying certain conditions, such as analyticity in the unit disc. Our second test
is unconditional; it is stated in Figure 2.


Universal test for transcendence of Mahler functions.


Let k ⩾ 2 and d ⩾ 1 be integers and F (z) be a k-Mahler function satisfying



a0(z)F (z) + a1(z)F (z [k] ) + + ad(z)F (z [k][d] ) = 0,
                         - · ·



for polynomials a0(z), . . ., ad(z) C[z]. Set H := max deg ai(z) : i = 0, . . ., d
∈ { }
and



κ := ⌊H(k − 1)/(k [d][+1] - 2k [d] + 1)⌋ + ⌊H/k [d][−][1] (k − 1)⌋ + 1.



Step 1. Compute the coefficient, f (i), of z [i] of F (z) for



Step 2. Form the



i = 0, 1, . . ., κ + H + κ(k [d][+1] - 1)/(k − 1).



(1 + κ) × (1 + H + κ(k [d][+1]           - 1)/(k − 1))

matrix M whose (i, j)-entry if f (i + j − 2).
Step 3. Put this matrix in echelon form and verify whether it has full rank (i.e.,

rank equal to 1 + κ).
Step 4. If it does, then F (z) is transcendental; otherwise it is rational.


Figure 2. Universal test for transcendence of Mahler functions.


This paper contains three further sections. In Section 2, we prove the validity of
our eigenvalue transcendence test via a result on the radial asymptotics of Mahler
functions, which itself is of independent interest. In Section 3, we focus on our


TRANSCENDENCE TESTS FOR MAHLER FUNCTIONS 3


universal transcendence test. In the last section, we list a few examples and remarks
about the our two tests.


Remark 1. Our transcendence tests should be compared with two earlier results
of Coons, [7, Theorem 2.2] and [8, Theorem 3.1], which established transcendence
tests for very specific families of Mahler functions of degree one and two.


2. Eigenvalues and transcendence of Mahler functions


Suppose that F (z) is a k-Mahler function satisfying (1) that converges inside
the unit disc and for i = 0, . . ., d define ai := ai(1). Then the function f (x) :=
F (z [k][d] ) = F (e [−][k][d][t] ), where z = e [−][t] and t = k [−][x], satisfies the Poincar´e difference
equation
�a0 + O(k [−][x] )� f (x + d)+ - · · + �ad−1 + O(k [−][x] )� f (x +1)+ �ad + O(k [−][x] )� f (x) = 0,




- f (x + d)+ - · · +



�ad−1 + O(k [−][x] )



�ad + O(k [−][x] )




- f (x) = 0,



which has limiting characteristic polynomial




- f (x +1)+



(2) pF (λ) := a0λ [d] + a1λ [d][−][1] + · · · + ad−1λ + ad.



If a0ad = 0 and λ1, . . ., λd are distinct, a direct application of a theorem of
Evgrafov [14] (see also [13] for background) gives the existence of an eigenvalue
λF λ1, . . ., λd such that
∈{ }



f (x) = Cλ [˜] [x]



F [(1 +][ o][(1))]



as x along x x0(mod Z) for some C [˜] = C [˜] (x0) = 0. Note that C [˜] (x) is
→∞ ≡
a 1-periodic real-analytic function in an interval x - σ0 because of the analytic
dependence of the solution of the difference equation on the initial data.



This implies that as t → 0 [+]

F (e [−][t] ) =



Cˆ(t)
t [log][k][ λ][F] [(1 +][ o][(1))][,]



and further



C(z)
F (z) = (1 − z) [log][k][ λ][F] [(1 +][ o][(1))][,]



as z → 1 [−], where C(z) is real-analytic and satisfies C(z) = C(z [k] ) for z ∈ (0, 1).
Here we have used logk to denote the principal value of the base-k logarithm.



In the notation of the previous paragraph, we have proved the following theorem.



Theorem 1. Let F (z) be a k-Mahler function satisfying (1) whose characteristic
polynomial pF (λ) has distinct roots. Then there is an eigenvalue λF with pF (λF ) =
0, such that as z → 1 [−]



C(z)
F (z) = (1 − z) [log][k][ λ][F] [(1 +][ o][(1))][,]



where logk denotes the principal value of the base-k logarithm and C(z) is a realanalytic nonzero oscillatory term, which on the interval (0, 1) is bounded away from
0 and ∞, and satisfies C(z) = C(z [k] ).

Remark 2. Questions about the asymptotic behaviour of Mahler functions are
quite classical, and some special cases of Theorem 1 are known. See, e.g., Mahler [21],
de Bruijn [9], Dumas [11], Dumas and Flajolet [12], and most recently Brent, Coons,
and Zudilin [5].


Our next result proves the validity of our eigenvalue transcendence test; it is a
near-immediate corollary of Theorem 1.


Theorem 2. Let F (z) be a k-Mahler function converging inside the unit disc. If the
eigenvalue λF exists and is not an integral power of k, then F (z) is transcendental
over C(z).


4 JASON P. BELL AND MICHAEL COONS


Proof. We use B´ezivin’s result (discussed in the Introduction), so that we only need
prove the irrationality of F (z).

To this end, suppose that F (z) is a k-Mahler function converging inside the unit
disc, and that the eigenvalue λF exists and is not an integral power of k. Then
Theorem 1 implies that

0 < lim inf (1 z) [β] F (z) <,
z→1 [−] [(1][ −] [z][)][β][F] [(][z][)][ ⩽] [lim sup] z→1 [−]         - ∞

where β := logk λF is not integral. This immediately implies that F (z) is irrational,
as a rational function can have only integral order zeros and poles, and cannot
exhibit strange oscillatory behaviour. 

Theorem 1 asserts the existence of an eigenvalue associated to F (z), which we
call λF, and Theorem 2 uses the value of λF to give a transcendence result. Our
next result of this section gives a way to calculate λF, so that one may apply the
above results to specific examples.


Proposition 1. Let F (z) be a k-Mahler function, converging inside the unit disc,
for which λF exists. Then



lim
z→1 [−]



F (z)
F (z [k] ) [=][ λ][F][ .]



Proof. This follows directly from Theorem 1. To see this, note that using the
identity



1 − z [k] = (1 − z)(1 + z + · · · + z [k][−][1] ) = (1 − z)k(1 + o(1)),
valid as z → 1 [−], applying Theorem 1 to F (z [k] ) gives



Thus



C(z [k] ) 1 C(z)
F (z [k] ) = (1 z [k] ) [log][k][ λ][F] [(1 +][ o][(1)) =] k [log][k][ λ][F] (1 z) [log][k][ λ][F] [(1 +][ o][(1))][.]
     - [·]      


F (z)
F (z [k] ) [=][ k][log][k][ λ][F][ (1 +][ o][(1)) =][ λ][F][ (1 +][ o][(1))][,]



which is the desired result. 

This proposition gives the following corollary.

Corollarydisc, for which1. LetλF Fexists.(z) ∈ RThen[[z]] λbeF a kR-Mahler. function, converging inside the unit
∈

Corollary 1 should be compared to Perron’s Theorem and the Perron-Frobenius
Theorem regarding the spectral radius of a real matrix with positive or nonnegative
entries; see [15, 16, 17, 22, 23].


3. Universal test for transcendence of Mahler functions


As recalled in the Introduction, a result of B´ezivin [4] allows one to determine
transcendence of a Mahler function by proving only irrationality. So let’s suppose
that we have a rational solution to (1). What can we say then? Our first result of
this section gives bounds on the degrees of the numerator and the denominator of
a rational Mahler function.


Proposition 2. Let F (z) = P (z)/Q(z) be a rational k-Mahler function satisfying
(1) with gcd(P (z), Q(z)) = 1 and set H := max deg ai(z) : i = 0, . . ., d . Then
{ }

deg Q(z) ⩽ ⌊H(k − 1)/(k [d][+1]          - 2k [d] + 1)⌋,

and

deg P (z) ⩽ deg Q(z) + ⌊H/k [d][−][1] (k − 1)⌋.


TRANSCENDENCE TESTS FOR MAHLER FUNCTIONS 5



Proof. Write F (z) = P (z)/Q(z) with gcd(P (z), Q(z)) = 1. Since F (z) is a power
series, Q(0) = 0. Then we have



d
�i=0



ai(z)P (z [k][i] )/Q(z [k][i] ) = 0.



In particular, if we multiply both sides by



R(z) :=



d−1

j�=0



Q(z [k][j] ),



we see that Q(z [k][d] ) must divide ad(z)P (z [k][d] )R(z). Since gcd(P (z), Q(z)) = 1, we
then have that Q(z [k][d] ) divides ad(z)R(z). Let D denote the degree of Q(z). Then
considering degrees, we have



k [d] D ⩽ deg ad(z) + deg R(z) ⩽ H + D + kD + + k [d][−][1] D.
                                            - · ·



In other words, (k [d] - k [d][−][1] −· · · − 1)D ⩽ H. Since



k [d] - k [d][−][1] −· · · − 1 = k [d] - (k [d] - 1)/(k − 1) ⩾ k [d] (k − 2)/(k − 1),



if k - 2, we have

D ⩽ H(k − 1)/k [d] (k − 2).
If k = 2, then all we get is D ⩽ H. In any case, setting

A(H, k, d) := ⌊H(k − 1)/(k [d][+1]          - 2k [d] + 1)⌋,

we have D = deg Q(z) ⩽ A(H, k, d).

Similarly, we can bound the degree of P (z), but this is slightly more subtle.
Suppose that F (z) = P (z)/Q(z) has a pole at z = ∞ of order M - 0 with
Mk [d][−][1] + H < Mk [d] . Since F (z) satisfies (1), we have



d−1

(3) F (z [k][d] )ad(z) =
                
�i=0



ai(z)F (z [k][i] ).



Now, the right-hand side of (3) has a pole at z = ∞ of order at most k [d][−][1] M + H
and the left-hand side of (3) has a pole at z = ∞ of order at least k [d] M . Since
the equality (3) must hold, we conclude that Mk [d][−][1] + H ⩾ Mk [d] and so M ⩽
H/(k [d] - k [d][−][1] ). In other words,

deg P (z) ⩽ deg Q(z) + H/k [d][−][1] (k − 1).           


While we can bound the degrees of the numerator and the denominator of a
rational Mahler function, unfortunately, deciding whether a general power series is
a rational function is still not effectively determinable. After all, one can imagine
that the function is very close to some rational function and one must go very far
out when looking at its coefficients to see that it is irrational. Fortunately, as we
now show, deciding whether a Mahler function is a rational function is effective.


Lemma 1. Let F (z) be a Mahler function satisfying (1). If P (z)/Q(z) is a rational
function with Q(0) = 0 and the degrees of P (z) and Q(z) are strictly less than
some positive integer κ, then F (z) − P (z)/Q(z) is either identically zero or it has
a nonzero coefficient of z [i] for some i ⩽ H + κ · k [d][+1] /(k − 1).

Proof. Suppose not. Then F (z) − P (z)/Q(z) = z [M] T (z) for some nonzero power
series T (z) with T (0) nonzero and some M - H + κ · k [d][+1] /(k − 1). Then we have



d
�i=0



ai(z)z [Mk][i] T (z [k][i] ).



(4)



d
�i=0



ai(z)P (z [k][i] )/Q(z [k][i] ) =



i=0


6 JASON P. BELL AND MICHAEL COONS



Notice the right-hand side of (4) has a zero of at least order M at z = 0. On
the other hand, we can write the left-hand side of (4) as a rational function with
denominator Q(z)Q(z [k] ) · · · Q(z [k][d] ) and numerator



d
�i=0



ai(z)P (z [k][i] )Ri(z),



where Ri(z) := j=i [Q][(][z][k][j] [).] [Thus] [the] [numerator of the] [left-hand] [side] [of] [(4)] [when]

written in lowest terms has degree at most [�] H +κ(k [d] +· · ·+k+1). But this can occur
only if the left-hand side of (4) is identically zero since M - H +κ(k [d][+1] −1)/(k−1),
a contradiction. 

We can now show that our universal transcendence test (see Figure 2 in the
Introduction) is valid.



Proof of Universal test for transcendence of Mahler functions. Let M be the matrix formed in Step 2 of our universal transcendence test described in Figure 2.

Suppose that M does not have full rank. Then there is a nonzero row vector
q := [q0, q1, . . ., qκ] such that q M = 0. In other words,
                           


(qκ + qκ−1z + · · · + q0z [κ] )F (z)



has the property that 0 is the coefficient of z [i] for i = κ, . . ., κ + H + κ(k [d][+1] 1)/(k − 1); that is, there is a polynomial P (z) of degree less than κ such that



(qκ + qκ−1z + · · · + q0z [κ] )F (z) − P (z)



has a zero of order at least κ + H + κ(k [d][+1] - 1)/(k - 1) at z = 0. Then P (z)
must have an order of zero at z = 0 that is at least as great as the order of zero of
Q(z) := qκ +qκ−1z + +q0z [κ] at z = 0. This means that P (z)/Q(z) can be reduced

                   - · ·
to be written as a ratio of polynomials of degree less than κ with the denominator
being nonzero at z = 0 and such that F (z) − P (z)/Q(z) has a zero at z = 0 of
order at least H + κ(k [d][+1] - 1)/(k − 1). Lemma 1 gives then that F (z) - P (z)/Q(z)
is identically zero and hence F (z) is rational.

Conversely, if F (z) is rational, then we write F (z) = P (z)/Q(z) with the degree
of P (z) and Q(z) less than κ and use Q(z) to provide a nonzero row vector q as
above with q · M = 0. 

4. Some examples and remarks


Before giving some examples using both our tests, we consider the complexity of
our universal transcendence test. Notice the functional equation (1) for F (z) allows
one to compute the coefficients of F (z) up to z [n] in O(n) steps. Row reduction of an
m × n matrix can certainly be done in O(mn [2] ) steps, so in principle our universal
transcendence test can be done in O(κ [3] k [2][d] ) = O(H [3] k [2][d] ) operations, where κ and
H are as defined in Figure 2. Of course, for small Mahler degrees, our eigenvalue
test (when applicable) can be very fast, and sometimes even done by inspection
(e.g., when F (z) is a degree-2 Mahler function using the quadratic formula).

To begin our examples, we note that our eigenvalue transcendence test (via
Theorem 2) implies the following general result for degree-1 Mahler functions.

Corollarythe unit disc with2. Let r(1)k ⩾ defined and not equal to2 be a positive integer kand [n] for somer(z) ∈ C n(z ∈) beZ. convergentThen the infiniteinside
product



r(z [k][n] )



F (z) :=



n�⩾0



is transcendental over C(z).


TRANSCENDENCE TESTS FOR MAHLER FUNCTIONS 7


Setting r(z) = (1 + z + z [2] )/z, Corollary 2 provides a new proof of the transcendence of the generating function of the Stern sequence, which was first proved
in [6].

We proceed with some examples of degree-2 and degree-3 Mahler functions.


Example 1. The canonical examples of degree-2 Mahler functions are the pair
F (z) and G(z) defined by Dilcher and Stolarsky [10]. That is, let F (z) and G(z)
be the two 2-Mahler functions of degree 2 with coefficients in {0, 1} for which

F (z) − (1 + z + z [2] )F (z [4] ) + z [4] F (z [16] ) = 0,

and

zG(z) − (1 + z + z [2] )G(z [4] ) + G(z [16] ) = 0.

Using our eigenvalue transcendence test, we note that in both cases the characteristic polynomial is pF (λ) = pG(λ) = λ [2] - 3λ + 1, which has roots (3 ± √5)/3. As



√



istic polynomial is pF (λ) = pG(λ) = λ [2] - 3λ + 1, which has roots (3 ± 5)/3. As

neither of these roots is a power of 2, both F (z) and G(z) are transcendental. This
result was previous proved by us [6] and independently by Adamczewski [1].

Repeating using our universal transcendence test for F (z) as defined in the previous paragraph, we have k = 4, d = 2, and H = 4. We get


κ = ⌊12/33⌋ + ⌊4/12⌋ + 1 = 1.

Thus we must check the rank of the 2 × 26 matrix M and see whether or not it has
rank 2. Computing just first three columns we see that



M =



1 1 1  - · ·

- 1 1 0

            - · ·



,




and so M has full rank and thus F (z) is transcendental. Our universal transcendence test for the function G(z) is done similarly.


We provide two more results of degree-2 Mahler functions that are of interest
to communities in theoretical computer science and combinatorics on words. Both
examples contain 2-automatic sequences whose generating functions are 2-Mahler
functions. In both cases, transcendence is known, and can be deduced from results
of Adamczewski and Bugeaud [2], Adamczewski and Rivoal [3], or even from more
na¨ıve approaches.


Example 2. The Rudin-Shapiro sequence is given by the recurrences r0 = 1, r2n =
rn, r4n+1 = rn, and r4n+3 = r2n+1. The sequence rn n⩾0 is 2-automatic and

         - { }
as a consequence of the above relations, its generating function R(z) = n⩾0 [r][n][z][n]

satisfies the 2-Mahler equation

[�]



satisfies the 2-Mahler equation



n⩾0 [r][n][z][n]



R(z) − (1 − z)R(z [2] ) − 2zR(z [4] ) = 0.



The function R(z) has the characteristic polynomial pR(λ) = λ [2] 2. Since the

                   values of rn are 1, we have that the root corresponding to R(z) is λR = √2,
±



√



values of rn are 1, we have that the root corresponding to R(z) is λR = 2,
±

which is not a power of 2. Transcendence of R(z) now follows from Theorem 2.

To apply our universal transcendence test, we see k = 2, d = 2, H = 1, and we
get κ = 2. Thus we look at the associated 3 × 16 matrix and determine whether or
not it has rank 3. Looking at the first 3 columns, we have



,





M =









1 1 1 - · ·
1 1 −1 - · ·
1 −1 1 - · ·



which has full rank and so we have transcendence of R(z).


8 JASON P. BELL AND MICHAEL COONS



Example 3. The Baum-Sweet sequence is given by the recurrences b0 = 1, b4n =
b2n+1 = bn, and b4n+2 = 0. The sequence bn n⩾0 is also 2-automatic and as
{ }
a consequence of the above relations, its generating function B(z) = n⩾0 [b][n][z][n]

satisfies the 2-Mahler equation

[�]



satisfies the 2-Mahler equation



n⩾0 [b][n][z][n]



B(z) − zB(z [2] ) − B(z [4] ) = 0.



The function B(z) has the characteristic polynomial pB(λ) = λ [2] λ 1. Since the

                  -                   values of bn are 0 or 1, we have that λB = (1 + √5)/2. Theorem 2 implies that



√



values of bn are 0 or 1, we have that λB = (1 + 5)/2. Theorem 2 implies that

B(z) is transcendental.

Our universal transcendence test is completed similar to the Rudin-Shapiro example; we leave it for the interested reader.


The following is an example concerning a Mahler function of degree 3. This
example seems to be the first transcendence result in the literature for a Mahler
function of degree larger than 2.


Example 4. Consider the following example of Dumas [11, Example 64] of a 2Mahler function of degree 3; that is, consider the function H(z) beginning

H(z) = z + z [2] + 2z [3] + z [4] + 5z [5] + 2z [6] + 7z [7] + z [8] + 9z [9] + 5z [10] + · · ·,

which satisfies



z [3] H(z) + z [2] (2z [4] - 2z [2] - z − 2)H(z [2] )




- (4z [8] + 5z [6] + z [4] - 2z [2] - 1)H(z [4] )



+ (4z [8] + 2z [4] - 1 − 6z [12] )H(z [8] ) = 0.



The function H(z) has the characteristic polynomial pH (λ) = λ [3] 3λ [2] 7λ 1,

                   -                   -                   which has distinct roots. Moreover, we see that λH 4.577089445, which is not a
≈
power of 2, and so H(z) is transcendental.

To apply our universal transcendence test here one has H = 12, k = 2, d = 3,
and so since κ = 15 one needs to compute a 16 × 253 matrix. While, as before, one
could probably get by with many fewer columns, our eigenvalue test works much
faster in this case.


We end our paper with the canonical example of a degree-1 Mahler function,
and a function for which our eigenvalue transcendence test is not applicable.


Example 5. The Thue-Morse sequence t(n) n⩾0 is given by t(n) = ( 1) [s][2][(][n][)],
{ }                   where s2(n) is the number of ones in the binary expansion of n. The generating
function T (z) = [�] n⩾0 [t][(][n][)][z][n] T [satisfies] (z) (1 z)T (z [2] ) = 0.



n⩾0 [t][(][n][)][z][n] [satisfies]



T (z) − (1 − z)T (z [2] ) = 0.



Here pT (z) = λ + 0, so since a1 = 0, our eigenvalue transcendence test cannot be
applied.

To apply our universal test, we note that d = 1, k = 2, and H = 1. So κ = 2,
and we compute the rank of the 3 × 9 matrix



−1 1 −1 1 1 −1 −1 1 1
1 −1 1 1 −1 −1 1 1 −1
−1 1 1 −1 −1 1 1 −1 1



 .





M =









Here one need only consider columns 2 through 4 to see that M has full rank, and
indeed T (z) is transcendental.


TRANSCENDENCE TESTS FOR MAHLER FUNCTIONS 9


References


1. Boris Adamczewski, Non-converging continued fractions related to the Stern diatomic sequence, Acta Arith. 142 (2010), no. 1, 67–78. MR 2601050 (2011e:11123)
2. Boris Adamczewski and Yann Bugeaud, On the complexity of algebraic numbers. I. Expansions in integer bases, Ann. of Math. (2) 165 (2007), no. 2, 547–565. MR 2299740
(2008a:11130)
3. Boris Adamczewski and Tanguy Rivoal, Irrationality measures for some automatic real
numbers, Math. Proc. Cambridge Philos. Soc. 147 (2009), no. 3, 659–678. MR 2557148
(2010i:11110)
4. Jean-Paul B´ezivin, Sur une classe d’´equations fonctionnelles non lin´eaires, Funkcial. Ekvac.
37 (1994), no. 2, 263–271. MR 1299865 (96a:39021)
5. Richard P. Brent, Michael Coons, and Wadim Zudilin, Algebraic independence of mahler
functions via radial asymptotics, Int. Math. Res. Not. IMRN, 33 pages, to appear.
6. Michael Coons, The transcendence of series related to Stern’s diatomic sequence, Int. J. Number Theory 6 (2010), no. 1, 211–217. MR 2641723 (2011i:11015)
7., Extension of some theorems of W. Schwarz, Canad. Math. Bull. 55 (2012), no. 1,
60–66. MR 2932984
8., Transcendental solutions of a class of minimal functional equations, Canad. Math.
Bull. 56 (2013), no. 2, 283–291. MR 3043056
9. N. G. de Bruijn, On Mahler’s partition problem, Nederl. Akad. Wetensch., Proc. 51 (1948),
659–669 = Indagationes Math. 10, 210–220 (1948). MR 0025502 (10,16d)
10. Karl Dilcher and Kenneth B. Stolarsky, Stern polynomials and double-limit continued fractions, Acta Arith. 140 (2009), no. 2, 119–134. MR 2558448 (2010j:11020)
11. Philippe Dumas, R´ecurrences mahl´eriennes, suites automatiques, ´etudes asymptotiques, Institut National de Recherche en Informatique et en Automatique (INRIA), Rocquencourt,
1993, Th`ese, Universit´e de Bordeaux I, Talence, 1993. MR 1346304 (96g:11021)
12. Philippe Dumas and Philippe Flajolet, Asymptotique des r´ecurrences mahl´eriennes: le cas
cyclotomique, J. Th´eor. Nombres Bordeaux 8 (1996), no. 1, 1–30. MR 1399944 (97f:39029)
13. M. A. Evgrafov, A new proof of Perron’s theorem, Izvestiya Akad. Nauk SSSR. Ser. Mat. 17
(1953), 77–82. MR 0058109 (15,323d)
14., The asymptotic behaviour of a solution of difference equations, Dokl. Akad. Nauk
SSSR 121 (1958), 26–29. MR 0106369 (21 #5102)
15. G. Frobenius, Uber [¨] Matrizen aus positiven Elementen, S.-B. Preuss. Akad. Wiss. (Berlin)
(1908), 471–476.
16., Uber Matrizen [¨] aus positiven Elementen, II, S.-B. Preuss. Akad. Wiss. (Berlin) (1909),
514–518.
17., Uber [¨] Matrizen aus nicht negativen Elementen, S.-B. Preuss. Akad. Wiss. (Berlin)
(1912), 456–477.
18. Kurt Mahler, Arithmetische Eigenschaften der L¨osungen einer Klasse von Funktionalgleichungen, Math. Ann. 101 (1929), no. 1, 342–366.
19., Arithmetische Eigenschaften einer Klasse transzendental-transzendenter Funktionen,
Math. Z. 32 (1930), no. 1, 545–585.
20., Uber das Verschwinden von Potenzreihen mehrerer Ver¨anderlichen in speziellen
Punktfolgen, Math. Ann. 103 (1930), no. 1, 573–587.
21., On a special functional equation, J. London Math. Soc. 15 (1940), 115–123.
MR 0002921 (2,133e)
22. O. Perron, Grundlagen f¨ur eine Theorie des Jacobischen Kettenbruchalgorithmus, Math. Ann.
64 (1907), 1–76.
23., Zur Theorie der Matrices, Math. Ann. 64 (1907), 248–263.
24. E. T. Whittaker and G. N. Watson, A course of modern analysis, Cambridge Mathematical
Library, Cambridge University Press, Cambridge, 1996, An introduction to the general theory
of infinite processes and of analytic functions; with an account of the principal transcendental
functions, Reprint of the fourth (1927) edition. MR 1424469 (97k:01072)


Department of Pure Mathematics, University of Waterloo, Waterloo, Canada
E-mail address: jpbell@uwaterloo.ca


School of Math. and Phys. Sciences, University of Newcastle, Callaghan, Australia
E-mail address: Michael.Coons@newcastle.edu.au


