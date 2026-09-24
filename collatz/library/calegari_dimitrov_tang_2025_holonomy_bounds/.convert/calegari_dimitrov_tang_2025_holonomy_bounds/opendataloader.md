# arXiv:2510.04156v1 [math.NT] 5 Oct 2025

## Arithmetic holonomy bounds and effective Diophantine approximation∗

### Frank Calegari†, Vesselin Dimitrov‡, and Yunqing Tang§

Abstract. In this paper, we explore several threads arising from our recent joint work on arithmetic holonomy bounds, which were originally devised to prove new irrationality results based on the method of Apéry limits. We propose a new method to address effective Diophantine approximation on the projective line and the multiplicative group. This method, and all our other results in the paper, emerged from quantifying our holonomy bounds in a way that directly yields effective measures of irrationality and linear independence. Applying these to a dihedral algebraic construction, we derive good effective irrationality measures for high order roots of an algebraic number, in an approach that might be considered a multivalent continuation of the classical hypergeometric method of Thue, Siegel, and Baker. A well-known Dirichlet approximation argument of Bombieri allows one to derive from this the classical effective Diophantine theorems, hitherto only approachable by Baker’s linear forms in logarithms or by Bombieri’s equivariant Thue–Siegel method. These include the algorithmic resolution of the two-variable S-unit equation, the Thue–Mahler equation, and the hyperelliptic and superelliptic equations, as well as the Baker–Feldman effective power sharpening of Liouville’s theorem. We also give some other applications, including irrationality measures for the classical L(2,χ−3) and the 2-adic ζ(5), and a new proof of the transcendence of π. Due to space limitations, a full development of these ideas will be deferred to future work.

1 Effective Diophantine approximation on Gm. Denote by h : Gm(Q) → [0,∞) the canonical logarithmic absolute Weil height on the multiplicative group of the field of algebraic numbers, and by H := exp(h) its exponentiated (“multiplicative”) version. We refer to Bombieri and Gubler’s book [23, § 1.5.7] for the definitions and basic properties of these notions, and in particular [23, § 1.4.3] for the normalization | · |v we will be using of the absolute value in the place v ∈ MK of a number field K. These are the normalizations (see also subsection 1.1) such that, with log+(t) := max(0,log |t|) and α ∈ Q is arbitrary, we have h(α) = v∈M

log+ |α|v independently

K

of a choice of number field K containing α. A landmark theorem in Diophantine analysis takes on the following minimalistic but structurally robust form. Theorem 1.1. Consider the following data:

- a number field K;
- a place v of K;
- a finitely generated subgroup Γ &lt; K× of the multiplicative group Gm(K) = K×;
- a positive number ε &gt; 0.


From these data, one can extract an effectively computable function C(K,v,Γ,ε) ∈ R, for which the following Diophantine boundedness property takes place: For every A ∈ K×, all solutions γ ∈ Γ of the Diophantine inequality

- (1.1) |1 − Aγ|v ≤ H(γ)−ε satisfy the effective height bound
- (1.2) h(γ) ≤ C(K,v,Γ,ε)(1 + h(A)).


∗2020 Mathematics Subject Classification. 11J68, 11J72 †The University of Chicago, 5734 S University Ave, Chicago, IL 60637, USA. Supported in part by NSF Grants DMS-2001097 and

DMS-2450123. (fcale@math.uchicago.edu) ‡Department of Mathematics, California Institute of Technology, Pasadena, CA 91125, USA. (dimitrov@caltech.edu) §Department of Mathematics, University of California, Berkeley, Evans Hall, Berkeley, CA 94720, USA. Supported in part by NSF

Grant DMS-2231958 and a Sloan Research Fellowship. (yunqing.tang@berkeley.edu).

One goal of this paper is to outline a new proof of Theorem 1.1. We begin, however, with an abridged history. Theorem 1.1 was first proved by Alan Baker [7] in the Archimedean case (enhancing his original method for lower bounds on linear forms in logarithms in many variables through ideas of Stark and Feldman), and Kunrui Yu [65] in the nonarchimedean case. The effectivity clause is the important one—it is the feature allowing for an algorithmic output of all solutions to many Diophantine equations and inequalities (in the spirit of Hilbert’s Tenth Problem). In contrast, the mere existence of some C(K,v,Γ,ε) ∈ R follows easily from Roth’s (or indeed from Siegel’s) ineffective Diophantine exponent of an arbitrary algebraic number, as Gelfond observed based on Siegel’s argument with collecting coset representatives under a high degree isogeny [r] : Gm → Gm. (See, for example, [62, Theorem 1.9] for how the A = 1 case follows ineffectively from Roth’s theorem. The general argument for A ∈ K× is similar and implicit in this reduction scheme, see also section 4 below.)

By a standard and easy argument (see [23, § 5.4.3]), the special case A = 1 of Theorem 1.1 (formulated as Theorem 5.4.1 in [23]) provides an effective height bound on the general S-unit equation x+y = 1 in two variables, to be solved in the group of S-units x,y ∈ OK,S× in a number field K, with S ⊂ MK signifying an arbitrary finite set of places that contains all Archimedean places, namely:

- (1.3) h(x) + h(y) ≤ log 16 + 2max

v∈S

C K,v,OK,S× ,

- 1

- 2|S|


.

In turn, by the classical arguments of Siegel and Mahler (see [23, § 5.3] or [42, § 9.6]), an effective height bound (1.3) leads in theory to an algorithmic resolution of the general Thue–Mahler F(x,y) ∈ OK,S× and superelliptic ym = f(x) equations in S-integers x,y ∈ OK,S, and more broadly to compute the set of integral points on various other (although far from all) affine algebraic curves. Here, F(x,y) ∈ K[x,y] is an arbitrary homogeneous form and f(x) ∈ K[x] is an arbitrary polynomial. Furthermore, the linear dependence in Equation (1.2) on the parameter h(A), which in the Archimedean case is formulated and proved as Baker’s Theorem 1.10 in [30, §§ 1, 4, 11, E], also allows one (via the Thue equation, see [30, §§ 4.3, 4.4]) to derive a form of the Baker–Feldman theorem [43] on the effective improvement µeff(α) ≤ deg α−ϵ(Q(α)) of Liouville’s Diophantine exponent d = deg α for an arbitrary algebraic number of a degree d ≥ 3.

The best (known) dependence

- (1.4) C(K,v,Γ,ε) ≪[K:Q],v,ε,t


t

(1 + h(ξi))

i=1

on the heights of a set of generators ξ1,...,ξt of Γ (apart from an absolute numerical coefficient involved, which however is frequently quite important in practical applications) comes from Baker’s theory of linear forms in logarithms in many variables, cf. [9] or [61, 62] in the Archimedean case, and [66, 67, 68] in the nonarchimedean case. Note that the ultimate Baker–Wüstholz dependency in the form (1.4) eliminates the special role of the coset AΓ, and A = 1 is no longer any loss of generality in this formulation. The form (1.4) has no reason to have any finality; the most optimistic folklore conjecture closely related to abc speculates that the product in (1.4) should get replaced by a sum. For simplicity of the exposition, we shall hence stick to the minimalistic essential form of Theorem 1.1, including the distinguished coset parameter A in the shape of Baker’s Sharpening II [7], and we abstain from pursuing here the refinement to the form (1.4). A number of different and easier proofs [16, 29], [30, § 4.1], [62, Corollary 10.18] of Theorem 1.1 were obtained using Bombieri’s geometry of numbers argument. The most rudimentary form of Bombieri’s idea [30, Lemma 4.2] goes back to an observation of Stark [58, page 262] which we will use ourselves in section 4. This argument only requires relatively simpler-to-prove bounds [51, 52, 31] for two logarithms, and in particular it does not require the optimal (logarithmic) dependence on the variables of the linear form (or the exponents, as one frequently says). What they do require, however, is that they come with Waldschmidt’s optimal range of uniformity in the arguments (inputs) of the logarithms. (This feature was first introduced in [61, parameter M on page 179], see also [62, Theorem 9.1 (ii) with the modified parameter B].)

Once the reduction to softer bounds on linear forms in two logarithms (given Waldschmidt’s uniformity feature) had been made, it opened up a second and more algebraic path to Theorem 1.1 independent from the analytic theory of linear forms in logarithms. This was carried out by Bombieri in the 1990s, grounded in a Galois equivariant form of the Thue–Siegel principle found by Bombieri, van der Poorten, and Vaaler [18, 24]. A general and completely explicit bound (1.2), which for large enough h(A) is also of the Baker–Wüstholz form (1.4) (although with an inferior dependence on the implicit parameters [K : Q],v,ε, and t = rank(Γ)), can be found in

Bombieri [17] in the Archimedean case, and Bombieri–Cohen [21] and [22] in the nonarchimedean case. Bombieri’s original work [17] was founded upon Viola’s geometric form [60] of Dyson’s nonvanishing lemma, whereupon the introduction of an extrapolation parameter thereafter in [21, 22] denoted “M” led in [21] (worked out in detail only in the nonarchimedean case) to a logarithmically improved implicit coefficient in the final estimate of the form (1.4). Finally in [22] the appeal to Viola’s theorem was bypassed and replaced by an elementary Wronskian argument, and the final implicit coefficient in the form (1.4) (once again for h(A) ≫[K:Q],v,ε,t 1, and worked out there in the nonarchimedean case) was improved some further.

Ultimately, both the Baker–Waldschmidt and the Thue–Siegel (Bombieri) paths to Theorem 1.1 (the only known proofs) remain fairly complicated, and there is no easy path known to such a theorem, even in the special case A = 1. This is despite the central role of Theorem 1.1 in modern Diophantine analysis, and after several decades of intensive research (see [30, 8, 10, 54] for a panorama of this subject, and to [19, 20, 39] for an introduction to the paradigm’s history and some speculation about its future in the light of the famous and elusive abc conjecture). In this paper, we give a new—and perhaps simpler—proof of Theorem 1.1 by applying our quantitative arithmetic holonomy bounds that we develop below. Explicit bounds will be given in a future paper as we continue to explore the potential of the method we outline here. Two longstanding unsolved problems in the area are to give an effective height bound on the multivariable S-unit equation, and to effectivize Thue’s theorem for general algebraic numbers besides those of the binomial form

a/b.

r

1.1 Notation. As we already said in the introduction, all our conventions and notations for heights and absolute values are the ones found in Bombieri and Gubler’s book [23]. We spell out, in particular, that | · |v is normalized so that |p|v = p−

[Kv:R] [K:Q]

[Kv:Qp]

∞ for v | ∞ and | · |∞ the Euclidean norm on Kv ⊂ C. We let Dv(R) and Dv(R) denote the open and closed unit discs of radius R in Cv, and Tv(R) = ∂Dv(R) := {|x|v = R}; we sometimes omit the subscript when v = ∞, and we also abridge Dv := Dv(1), Dv := Dv(1), Tv := Tv(1). More generally, we follow the notation of [34]. We will use c0, c1,... to denote a sequence of effective constants readily computable in a constructive function of a datum indicated within (possibly empty) brackets. Similarly, the Vinogradov symbols ≪, ≍, and ≫ used without subscripts will imply absolute effective constants, and in general implicit constants that are effectively and straightforwardly computable in terms of the data listed in the subscript. The semantical meaning of every occurrence of those symbols is that effective implicit conditions can be written down for which the given statement holds.

[K:Q] if v | p, and |x|v = |x|

#### 2 Arithmetic holonomy bounds: a quantitative theory.

2.1 Holonomy bounds and irrationality. Let us recall the framework in [34, § 1.2, § 2] for proving the irrationality of certain periods η. We start (typically) with A(x) ∈ Z x and B(x) ∈ Q x such that B(x)−ηA(x) has larger convergence radius than both A(x) and B(x) as power series in R x . By analogy with [59, 15], we call η an Apéry limit. We pick a holomorphic mapping φ : (D,0) → (C,0) such that φ∗(B(x) − ηA(x)) is meromorphic on D ⊂ D. We then bound the largest number of Q(x)-linearly independent power series f1,...,fm ∈ Q x such that the denominators of their coefficients have the same shape (or better) as those of B(x), and additionally that φ∗fi is meromorphic on D for all i. If we assume for contradiction that η ∈ Q, then we can take some of these fi’s to be B(x) − ηA(x) and its derivatives, but there may exist (unconditionally) additional such functions. Our holonomy bound (see Theorem 2.1 below) provides an upper bound of m in terms of φ and denominator types when |φ′(0)| is sufficiently large comparing to the denominators. We deduce that η ∈/ Q precisely when we find more functions fi (including B(x) − ηA(x) and its derivatives) than the upper bound provided by the following theorem proved in [34, Theorem 2.5.1].

Theorem 2.1. Consider two positive integers m,r ∈ N&gt;0 and an m×r rectangular array of nonnegative real numbers b := bi,j 1≤i≤m,1≤j≤r, all of whose columns have the form 0 = b1,j = ··· = bu

j+1,j = ··· = bm,j =: bj, ∀j = 1,...,r, for some uj ∈ {0,1,...,m} depending on the column. Let σi := bi,1 + ... + bi,r, i = 1,...,m be the i-th row sum, and define τ(b) :=

j,j &lt; bu

m

r

1 m2

1 m2

u2jbj ∈ [0,σm].

(2i − 1)σi = σm −

i=1

j=1

Consider a holomorphic mapping φ : (D,0) → (C,0) as above with derivative (conformal size) satisfying the condition log |φ′(0)| &gt; τ(b). Suppose there exists an m-tuple f1,...,fm ∈ Q x of Q(x)-linearly independent

formal functions with denominator types of the form

- (2.1) fi(x) =

∞

n=0

ai,n

xn [1,...,bi,1 · n]···[1,...,bi,r · n]

, ai,n ∈ Z,

such that fi(φ(z)) ∈ C z is the germ of a meromorphic function on |z| &lt; 1 for all i = 1,...,m; assume that all fi are holonomic. Then

- (2.2) m ≤ T2

log |φ(z) − φ(w)|µHaar(z)µHaar(w) log |φ′(0)| − τ(b)

.

Let ⃗b := (b1,...,br) and V(φ,⃗b) denote the Q(x)-span of power series f where φ∗f is meromorphic on D and

- (2.3) f(x) =

∞

n=0

an

xn [1,...,b1 · n]···[1,...,br · n]

, an ∈ Z.

When log |φ′(0)| &gt; rj=1 bj, Theorem 2.1 provides an upper bound of dimQ(x) V(φ,⃗b).

Remark 2.2. In [34, §§ 6–8], we allow more general denominators of fi, and we have various improvements and alternative bounds. For the rest of this section, we will discuss upper bounds on the irrationality measure of η and use the bound (2.2) as a showcase. We hope it will be clear to the reader how the proof idea of Theorem 2.6 can be used to refine all our qualitative holonomy bounds in [34, §§ 6–8] to include an irrationality measure. By the same token, simpler proofs of the bounds needed for the application to Theorem 1.1 can be more directly obtained with the Perelli–Zannier dynamic box principle technique that we explain in [34, Appendix B].

2.2 Irrationality measures. We recall the definition of irrationality measure. Definition 2.3. Let v be a place of Q. The irrationality exponent/measure of η ∈ Qv∖Q, denoted by µ(η), is

the supremum of the set of numbers κ such that 0 &lt; η −

p q v

&lt;

1 qκ

is satisfied by infinitely many (p,q) ∈ Z×Z&gt;0. In other words, for κ &gt; µ(η), the above inequality only has finitely many solutions (p,q) as above; thus there exists a constant C = C(η,κ) ∈ R&gt;0 such that for all (p,q) ∈ Z × Z&gt;0, we have η −

- p

- q v


&gt;

C qκ

. When η is

algebraic of degree d ≥ 2, Liouville’s theorem [54, ch. 1 § 1.6] gives κ = d with an effective constant C, and in this case there is a distinction to be made between Definition 2.3 (which, by Roth’s theorem, reads µ(η) = 2 whenever 2 ≤ [Q(η) : Q] &lt; ∞), and exponents κ for which an explicit C(η,κ) can be provided. The infimum of the latter κ, though this not a mathematical definition, is commonly denoted µeff(η), and it is the notion featured in all our theorems in this paper (see Theorem 2.7). We denote by µeff,K,v(η) the straightforward generalization over a number field K and place v ∈ MK for v-adic K-rational approximations to an η ∈ Kv ∖ K.

Theorem 2.1 extends to a quantitative refinement that includes an explicit upper bound on the irrationality measure µ(η) for an Apéry limit η ∈ R ∖ Q as considered in subsection 2.1; for concreteness we formulate our next proposition for the case of the Archimedean place of Q. Let V(φ,⃗b,η) denote the R(x)-span of power series g ∈ R x of form g(x) = B(x) − ηA(x) such that φ∗g is meromorphic on D and A(x),B(x) satisfy (2.3).

Proposition 2.4. Fix φ : (D,0) → (C,0) and a denominator type ⃗b with |φ′(0)| &gt; e

r

j=1 bj. Let m = dimR(x) V(φ,⃗b,η) ≥ dimQ(x) V(φ,⃗b) = γ · m, γ ∈ Q ∩ (0,1].

Take ρ ∈ (0,1] so that there exists a basis {gi = Bi − ηAi} of V(φ,⃗b,η) where φ∗Ai and φ∗Bi both individually converge on |z| &lt; ρ. Consider b as in Theorem 2.1 such that Ai,Bi satisfy (2.1). Assume that all gi are holonomic. Then

- (2.4) m ≤ T2


log |φ(z) − φ(w)|µHaar(z)µHaar(w) log |φ′(0)| − τ(b) − (1 − γ)(2µ(η)−1 − (1 − γ)µ(η)−2)log ρ1

,

conditionally on the positive denominator.

If we set µ(η) → ∞ in (2.4), we recover (2.2). In particular, every qualitative irrationality proof by the holonomy bounds method of Theorem 2.1 automatically refines via (2.4) to an explicit measure of irrationality. It must be said, however, that in this form of the result, the extra coefficient 2 of µ(η)−1 in (2.4) means that, when the usual Apéry limit works, Proposition 2.4 does not recover the most basic standard bound on the irrationality measure. It remains an open problem to give an ε-improvement over the usual irrationality measure in every single case.

Remark 2.5. Consider the general denominator type as in [34, Thm 6.0.2 and 7.0.1], i.e., Ai,Bi are of the form

∞

xn nei[1,...,bi,1 · n]···[1,...,bi,r · n]

, ai,n ∈ Z,

ai,0 +

ai,n

n=1

where e = (e1,...,em) ∈ Nm. Define τ♯(e) as in [34, §6]. Then we have the following bound on µ(η): log |φ(z) − φ(w)|µHaar(z)µHaar(w) log |φ′(0)| − τ(b) − τ♯(e) − (1 − γ)(2µ(η)−1 − (1 − γ)µ(η)−2)log ρ1

- (2.5) m ≤ T2


.

Proposition 2.4 is a special case, with K = Q and S = {v} a singleton, of Theorem 2.6 below. For our more general setup, we consider a number field K together with a finite subset S ⊂ MK of its places, whereby K-rational approximations (sometimes restricted to be from a subfield of K) are to be made simultaneously in all places from S. We organize the targets of the approximation into a “soft” collection η = (ηu)u∈S of local elements ηu ∈ Ku, which in theory do not have to be related, but in practice always have some sort of structural connection, although not always by a rule as simple as to take the u-embedding of an underlying element η ∈ K. One central example of this, which in a Kummer equivariant form occurs within the proofs of Propositions 3.3 and 3.4, is similar to the equivariant setup [18, page 75] of Bombieri, van der Poorten, and Vaaler: the approximants β are to be drawn from a subfield F ⊂ K, with K/F being Galois and the set S ⊂ MK being Gal(K/F)-stable, and the assignment u ⇝ ηu transforms according to a given projective representation π : Gal(K/F) → PGL2(F).

Following the framework of André [2, § VIII] but now combined with axiomatics of Apéry limits, we consider a collection (φv)v∈M

of analytic functions on an unspecified open neighborhood of Dv, with φv(z) = z for all but finitely many v; and a collection (ρu)u∈S of radii ρu ∈ (0,1]. These data are to be used for imposing and controlling convergence properties of the formal functions in the Apéry limits method. Though one may consider more general linear independence settings, the focus here on single Apéry limits, but used in a power system {1,H,...,Hk}, compels us to consider only the powers ηj := (ηuj)u∈S of the original Apéry limit, along with the implied K-rational approximations βj. We define V({φv},{ρu},⃗b,η,ν) to be the formal1 K(η,x)-linear span of all formal power series g ∈ K(η) x of the form g(x) = νj=0 ηjAj(x) such that:

K

- 1. For all u ∈ S, φ∗ug ∈ M(Du) is meromorphic on Du, and every individual φ∗uAj is convergent on |z|u &lt; ρu.
- 2. For all v ∈ MK ∖ S, every individual φ∗vAj is meromorphic on Dv.
- 3. There exists a finite subset S′ ⊂ MK for which A0,...,Aν ∈ ∞n=0


xn OK,S′

[1,...,b1·n]···[1,...,br·n]. Theorem 2.6. Given (φv)v∈M

,η = (ηu)u∈S,(ρu)u∈S ∈ (0,1]S as above, consider r,µ ∈ N and, for ν = 0,1,...,µ, a vector ⃗bν ∈ [0,∞)r, and a list of holonomic (over K(x)) elements

K

ν ∈ V({φv},{ρu},⃗bν,η,ν) ∖ V({φv},{ρu},⃗bν,η,ν − 1) satisfying conditions (1)–(3) above. Assume the totality {gν,i}0≤ν≤µ,1≤i≤mν

gν,1,...,gν,m

of these m = m0+...+mµ holonomic functions to be K(η,x)-linearly independent, and order them in some arbitrary way. Consider for the chosen ordering a denominators capping m × r-matrix b obeying the constraint spelled out in Theorem 2.1, and having its k-th row vector dominate entrywise the ⃗b-vector ⃗bν of the k-th function gν,i.

1This we take to mean to consider in every realization u ∈ S the Ku(x)-linear span of the power series νj=0 ηuj Aj(x) ∈ Ku x . A K(η, x)-linear dependence is defined to be a K(η, x)-linear form which evaluates to a Ku(x)-linear dependence simultaneously in all places u ∈ S.

Consider a vector of exponents κ = (κu)u∈S ∈ RS&gt;0 subjected to the inequalities:

- (2.6)

m &gt; v∈MK,v|∞ T

2 v

log |φv(z) − φv(w)|µHaar + v∈M

K,v∤∞ supz∈T

v

log |φv(z)|v

v∈MK log |φ′(0)|v − τ(b) − u∈S log ρ−u1 +

(

u∈S κu− µν=0 νmν/m)2

u∈S

κ2

u log ρ−1 u

,

κu ≤

log ρ−u1 v∈S κ

2 v

log ρ−v 1

v∈S κv − µν=0 νmν/m

, ∀u ∈ S.

Then there exists a constant C ∈ R&gt;0 such that the following Diophantine property is in place:

- (2.7) For all β ∈ K with height h(β) &gt; C, there exists a place v ∈ S where |ηv − β|v ≥ H(β)−κ


.

v

Remark 2.7. By Northcott’s theorem [23, Theorem 1.6.8], (2.7) is another way to say that all but finitely many β ∈ K have some v = v(β) where |ηv − β|v ≥ H(β)−κ

v. As in Theorem 1.1, the point of writing it this way is that C in our proof can readily be made explicit in terms of meromorphic presentations φ∗ugν,i = Rν,iu /Vν,iu and φ∗vAν,i,j = Sν,i,jv /Wν,i,jv with Vν,iv (0) = Wν,i,jv (0) = 1 along with the data |ηu|u,κu,ρu u∈S, b, supT

log |Rν,iu |, supT

v

v(ρv) log |Wν,i,ju | for all u ∈ S and v ∈ MK (extending ρv := 1 to v ∈ MK ∖ S), in a linear dependence on those four suprema uniformly in terms of the Chudnovsky–Osgood functional bad approximability constant for the system {Aν,i,j}, as discussed in [34, § 3.2] and bounded explicitly by Chudnovsky’s [34, Theorem 3.2.10] in the case of a differentially closed system.

log |Vν,iu |, supT

v(ρv) log |Sν,i,ju |, and supT

v

Remark 2.8. Comparing to (2.2), the extra term subtracted off in the denominator of (2.6) is u∈S αu −

u∈S κu − E 2 / u∈S κ2u/αu , where αu := log ρ−u1, γν := mν/m with µν=0 γν = 1, E := µν=0 νγν ∈ [0,µ]. The positivity of this term for the case u∈S κu &gt; E follows by the Cauchy–Schwarz inequality. In the proportionality regime κu := αuT, the second condition in (2.6) is automatically fulfilled, and the subtracted term reduces to 2/(ET) − (E/T)2/( u αu). This with T → ∞ is how Theorem 2.6 subsumes Theorem 2.1.

2.3 Proof of Theorem 2.6. We use the framework of Bost’s slopes method [25, §§4.1, 4.2]. Without loss of generality upon permuting the columns of b, the indices ui in the condition spelled out in Theorem 2.1 satisfy

- u1 ≤ u2 ≤ ... ≤ ur. In our ordering, let us denote by gi the i-th function {gν,j}, and by ν(i) the index for which


gi ∈ V({φv},{ρu},⃗b,η,ν(i)) ∖ V({φv},{ρu},⃗b,η,ν(i) − 1).

We present the argument in its qualitative form: assume for contradiction that the constant C does not exist. This means there is some ε &gt; 0 and an infinite sequence of β ∈ K with H(β) → ∞ along which |ηu − β|u &lt; H(β)−κ

u+ε, simultaneously for all u ∈ S. (We shall let ε → 0 at the end of the proof.) Consider the following OK-module of rank m(D + 1):

uh+1

r

1 [1,...,uh+1bh+1D]···[1,...,urbrD]

yi · OK[1/x]≤D,

ED :=

i=uh+1

h=0

where the orthogonal direct sum is in the category of Hermitian vector bundles over SpecOK: for v ∤ ∞, the vectors yi,yix−1,...,yix−D are equipped with the norm ∥yixk∥v := max(|β|v,1)ν(i)(maxT

log |φv|v)k. For v | ∞, the Hermitian metric is defined (as in [34, §§ 7.3.1, 7.3.3]) for s ∈ OK[1/x]≤D by ∥yis∥v := max(|β|v,1)ν(i)∥s∥BC, where ∥ · ∥BC signifies the Bost–Charles metric [26, §§ 8.2-8.3]. We use ED to denote ED with this Hermitian metric. Approximately speaking, we will choose an optimizing D in linear proportion with h(β) = log H(β). This allows us to focus on D → ∞ asymptotic estimates as we will let h(β) → ∞ running along our sequence of counterexamples β ∈ K. It will be apparent from the local estimates that the argument is actually effective.

v

By the arithmetic Hilbert–Samuel theorem and a theorem of Bost and Charles [26, Theorem 5.4.1 and Proposition 5.4.2], we have

 m

 

  +

 D2

r

u2hbh

log |φv|v

log |φv(z) − φv(w)|µHaar +

deg ED =

sup

2

Tv

v|∞ T2v

v∤∞

h=1

µ

νγν h(β)mD + o(D2 + Dh(β)).

−

ν=0

Write gi(x) = µj=0 ηjAi,j(x). We evaluate ED on yi := µj=0 βjAi,j(x), and thus for h(β) ≫ 1 we obtain an injective homomorphism ψD : ED → x−DK x . We filter x−DK x as x−DK x ⊇ x1−DK x ⊇ ... ⊇ xn−DK x ⊇ ..., and we metricize the graded quotients xn−DK x /xn+1−DK x by ∥xn−D∥v = 1 for all

- v ∈ MK. We define ED(n) := ψD−1 xn−DK x . For each n ∈ N, the evaluation map ψD induces an injective homomorphism ψD(n) : ED(n)/ED(n+1) → xn−DK x /xn+1−DK x . Therefore, rank ED(n)/ED(n+1) ∈ {0,1}. Let


VD := n ∈ N : rank ED(n)/ED(n+1) = 1 . We have #VD = rankED = m(D +1). By the Chudnovsky–Osgood functional bad approximability theorem [34, Theorem 3.2.13], we have VD ⊂ {0,1,...,(m + δ)D} once δ &gt; 0 and D ≫δ 1.

Bost’s slopes inequality in our setting gives deg ED ≤ n∈VD v∈MK hv(ψD(n)). We provide an upper bound on each local evaluation height hv(ψD(n)) as follows. For the ease of notation, we will adopt the convention that

02 log1−1 = 0 and set ρv := 1, κv := 0, and ηv := β for v ∈/ S. Write hi(x) := fi(x) − gi(x) = µj=0(βj − ηj)Ai,j(x). Let L denote the line bundle O([0]) on P1O

. Lemma 2.9. For v | ∞, we have (here we can replace ε by 0 if v ∈/ S) the local evaluation height upper bound:

K

hv(ψD(n)) ≤ −nlog |φ′v(0)|v + D

log |φv(z) − φv(w)|µHaar + (−(κv − ε)h(β) + nlog(1/ρv))+ + o(n).

T2v

Proof. For simplicity of notation, we drop v from the subscript and set |β|+ := max(|β|,1). An easy reduction, see [34, Lemma 7.4.1], lets us to assume that all φ∗gi ∈ O(D), as well as all φ∗Ai,j ∈ O(Dρ), are holomorphic on their respective closed discs, rather than merely meromorphic on the open discs.

Given {Pi}mi=1 ⊂ K[1/x]≤D with ∥yiPi∥ ≤ 1, set s := mi=1 Pifi = cnxn−D + ..., which is a section of the line bundle L⊗D on the formal neighborhood of 0 in P1K; we write s1 := mi=1 Pigi and s2 := mi=1 Pihi. Let (hi(φ(z))≤n denote the O(zn+1) truncation of the z-power series hi(φ(z)). Note that xD · s is a formal function on P1K and φ∗(xD · s) = cnφ′(0)nzn + .... The function F(z) := φ∗(xD · s1) + mi=1 φ∗(xDPi) · (hi(φ(z))≤n is holomorphic on D and has the same lowest order term as φ∗(xD ·s). Therefore log |z−nF(z)| is subharmonic, and

log |cn| + nlog |φ′(0)| ≤

log |F(z)|µHaar

T

{|φ∗(xDPi) · φ∗gi|,|φ∗(xDPi) · (hi(φ(z))≤n|}µHaar + O(1)

≤

log sup

1≤i≤m

T

{|φ∗(xDPi)| · |β|ν+(i)}µHaar + (−κh(β) + nlog(1/ρ))+ + O(1)

≤

log sup

1≤i≤m

T

log ∥φ∗x−D∥φ

∥φ∗Pi∥φ

= (−κh(β) + nlog(1/ρ))+ −

∗L⊗DµHaar +

log sup

1≤i≤m

T

T

= (−κh(β) + nlog(1/ρ))+ + D

log |φv(z) − φv(w)|µHaar +

log sup

1≤i≤m

T2

T

∗L⊗D · |β|ν+(i)µHaar + O(1)

∗L⊗D · |β|ν+(i)µHaar + O(1).

∥φ∗Pi∥φ

For the third inequality, note that on T,

|φ∗gi| · |β|−+ν(i) = O(1), |(hi(φ(z))≤n| · |β|−+ν(i) = O |β − η| max

|bi,j,l| = O(H(β)−κ+ερ−n),

0≤l≤n,1≤i≤m,0≤j≤µ

where bi,j,l is the zl-coefficient of φ∗Ai,j. At the fourth and the fifth lines, by a mild abuse of notation upon embedding by the given v : K → C, we use L to denote the line bundle LC equipped with the Bost–Charles Hermitian metric as in [34, § 7.3.1] (i.e., we ignore all other places, only focus on v : K → C). The final equality is a computation due to Bost and Charles performed in [34, (7.3.5), (7.4.3)].

It remains to bound

∗L⊗D · |β|ν+(i)µHaar under the condition log sup1≤i≤m ∥yiPi∥ ≤ 0:

∥φ∗Pi∥φ

log sup

1≤i≤m

T

∗L⊗D · |β|ν+(i)µHaar ≤ log

∗L⊗D · |β|ν+(i)µHaar

∥φ∗Pi∥φ

∥φ∗Pi∥φ

log sup

sup

1≤i≤m

1≤i≤m

T

T

m

m

∗L⊗D · |β|ν+(i)µHaar ≤ log sup

∗L⊗D · |β|ν+(i)µHaar = log

∥φ∗Pi∥φ

∥φ∗Pi∥φ

≤ log

T

i=1 T

i=1

∥yiPi∥ + log m + o(n) ≤ o(n).

| |
|---|


1≤i≤m

The estimate for v ∤ ∞ is similar, with the subharmonicity of log |z−nF(z)| being replaced by the maximum principle for z−nF(z). Summing the local estimates we derive for the n-th global evaluation height:

r

hv(ψD(n)) =

log |φ′v(0)|v + D

bh max{n,uhD} − n

log |φv|v

sup

Tv

h=1

v∈MKfin

v∈MKfin

v∈MKfin

(n log(1/ρu) − (κu − ε)h(β))+ + o(n).

+

u∈S

We plug our estimates of deg ED and hv(ψD(n)) into the slopes inequality deg ED ≤ n∈VD v∈MK hv(ψD(n)). The optimal choice of D for a given h(β) is found by minimizing

µ

m

max{0,t log ρ−u1 − (κu − ε)h(β)/D}dt.

- (2.8)


νγν mh(β)/D +

0

ν=0

u∈S

u−ε)q

Set q := h(β)/D, χu := (κ

logρ−u1 for ρu &lt; 1, and χu := 0 otherwise. Later we will pick q so that χu ≤ m for all u ∈ S. Under this condition χu ≤ m, a direct computation transforms (2.8) into

µ

m2 − χ2u 2

log ρ−u1 − (κu − ε)(m − χu)q

νγν mq +

ν=0

u∈S

µ

(κu − ε)2 log ρ−u1

q2 2 −

m2 2

log ρ−u1

(κu − ε) −

=

νγν mq +

,

ν=0

u∈S

u∈S

u∈S

(κu − ε) − µν=0 νγν

This is a quadratic form in q, with minimum taken at q := u∈S

m. Note that the condition

(κv−ε)2 log ρ−u1

u∈S

χu &lt; m does indeed follow from (2.6) for ε sufficiently small. Now we let h(β) → ∞ and take D := ⌊qh(β)⌋. The leading (order D2) terms in the slopes inequality give

 

 

(κu − ε) − µν=0 νγν 2

m2 2

log ρ−u1 + u∈S

log |φ′v(0)|v − τ(b) −

(κu−ε)2 log ρ−u1

v∈MK

u∈S

u∈S

 

 ,

m 2

≤

log |φv(z) − φv(w)|µHaar +

log |φv|v

sup

z∈Tv

v|∞ T2v

v∤∞

which with ε → 0 converges to the thesis of the theorem.

3 A dihedral method. We begin by recalling the classical hypergeometric method [54, ch. 1, § 3], by which Thue originally proved his ineffective finiteness theorem on the integer solutions (X,Y ) ∈ Z2 of the equation aXr − bY r = c for r ≥ 3 and a,b,c ∈ Z ∖ {0}. The hypergeometric equation with three parameters α,β,γ is the second-order linear ODE

d2F dx2

dF dx

+ ((α + β + 1)x − γ)

x(x − 1)

+ αβF = 0,

with one solution, regular at the singular point x = 0, being given by the power series

F(x) = 2F1

∞

xk k!

α(α + 1)···(α + k − 1) · β(β + 1)···(β + k − 1) γ(γ + 1)···(γ + k − 1)

α β γ

;x :=

.

k=0

A well-known fact going back to Gauss and Jacobi [48, page 160] is that the Hermite–Padé approximants to the hypergeometric functions of the special form 2F1 αγ1;x are all explicitly given in terms of hypergeometric polynomials themselves. This applies in particular to the logarithm function log(1 − x) = −x · 2F1 121;x as well

- as the binomial functions (1 − x)ν = 2F1 −ν1 1;x , and we have:


- (3.1)


2F1 −ν − n − m −m − n

ν − m − n −m − n

;x − (1 − x)ν · 2F1

;x

n+ν m+n+1 m+n m

n+ν m+n+1 m+n m

2F1 −ν + m + 1 n + 1 m + n + 2

;x xm+n+1 = (−1)m

= (−1)m

xm+n+1 + O(xm+n+2).

In a famous paper [4] in 1964 preceding his first general lower bounds on linear forms in logarithms of algebraic numbers, Baker followed the method of Thue and Siegel [57] to establish the explicit Diophantine inequality | 3

√2 − p/q| &gt; 10−6q−2.955 by considering the sequence of rational approximations to √3 2 obtained from the specializations m = n, ν = 1/3, and x := 3/128 in (3.1). A crucial point of the numerology is that the linear forms thus specialized in 1 and

1 − 3/128 = (5/8)√3 2 have exponentially small denominators, for instance of

3

the form 2nn 27n3⌊n/2⌋. More in line with the Apéry limits method and our holonomy bounds, the generating function of those linear forms is a G-function in the sense of Siegel [69, § VII, page 43], obeying a certain third-

order linear homogeneous ODE on the domain P1 ∖ 0,∞, (1 ± 1 − 3/128)/2 −2 , overconvergent at the first singularity ((1 + 1 − 3/128)/2)−2 ≈ 1.012, and, as a result, holomorphic all the way up to the next singularity ((1 − 1 − 3/128)/2)−2 ≈ 28784.766. Chudnovsky’s improvements in [38] came from a close study of which primes dividing 2nn actually appear in the denominator, and therefore to compute the exact asymptotics of the true denominator. In more recent times, Bennett has refined the hypergeometric method, improving [11] Baker’s example to the clean bound | 3

√2 − p/q| &gt; q−2.5/4, and establishing in collaboration with de Weger the striking theorem [12, 13] that for every r ≥ 3 and a,b ∈ Z the original Thue equation aXr − bY r = 1 has not more than one solution in positive integers (X,Y ) ∈ N2 (in particular, by bridging the gap to the wholly complementary range of applicability of the theory of linear forms in logarithms).

3.1 Multivalence. The behavior of the generating functions of the m = n diagonal specializations of the Hermite–Padé forms (3.1)—namely, that they are holonomic and overconvergent at the smallest non-zero singularity—exemplifies the mechanism of overconvergence for Apéry limits described in subsection 2.1. Following [34], we seek to continue the traditional hypergeometric method by considering the analytic continuations of these functions beyond their convergence discs. Ideally, we can find conformally large, possibly multivalent analytic mappings φ : (D,0) → (C,0), and then apply our holonomy bounds. To obtain better multivalence properties, it turns out to be advantageous to ignore the arithmetic denominator savings in [38], and instead take the generating function of (3.1) after first clearing through the binomial coefficient. For ν ∈ Q—as it turns out—we obtain an algebraic (dihedral) generating function on the domain y ∈ P1 ∖ ((1 ±

√1 − x)/x)2,∞ (y = 0 is no longer a singularity!). We have the clean hypergeometric polynomial generating function identity

∞

2F1 −ν − n − m −m − n

;x

m,n=0

m + n m

(1 − xy)ν 1 − y − z + xyz

ymzn =

.

On the m = n diagonal, this gives, by a standard Cauchy integral (over a “vanishing cycle” [44, 41]):

Proposition 3.1. For ν ∈ Q rational of denominator r, the functions

- (3.2)

Aν(x,y) :=

∞

n=0

n

k=0

(n − ν)(n − 1 − ν)···(k + 1 − ν) (n − k)!

n + k k

(−x)n−k yn

=

∞

n=0

2F1 −ν − n − n −2n

;x

2n n

yn ∈ Z y,xy/r2 ,

Bν(x,y) := A−ν(x,y) =

∞

n=0

2F1

ν − n − n −2n

;x

2n n

yn ∈ Z y,xy/r2

are algebraic functions of y over Q(x), with Galois group the spherical triangle group of signature (2,2,r), that is Dr, if r is odd, and Dr/2, if r is even. They form a C-basis of y = 0 formal solutions to the second-order linear ODE of “associated Legendre kind” on y ∈ P1 ∖ ((1 ±

√1 − x)/x)2,∞ :

- (3.3) (1 − 4y + 2xy + x2y2)

d2f dy2

+ 3(x2y + x − 2)

df dy

+ x2(1 − ν2)f = 0.

Another C-basis of solutions to (3.3) are the basic dihedral functions

- (3.4)


2y+x−2 2√1−x

2y+x−2 2√1−x

cos ν arccos x

sin ν arccos x

and

.

1 − 4y + 2xy + x2y2

1 − 4y + 2xy + x2y2

For |x| ≤ 1, the particular linear combination Bν(x,y)−(1−x)νAν(x,y) spans the one-dimensional C-vector space of solutions of (3.3) that are regular (“overconverge”) at the singularity y = ((1 −

√1 − x)/x)2. The functions Aν(x,y),Bν(x,y) of (3.2) have the property that, at every finite place v ∈ MQfin(x,

p|r−1 p1/(p−1)) when x ∈ Q is algebraic, they map the closed v-adic disc |y|v ≤ max(1,|x|v)−1 |r p|r p1/(p−1)|v to the closed unit disc |Y |v ≤ 1.

√1 − x)/x)2, and Z/rZ

The local monodromies of (3.3) are Z/2Z at the finite singularities y = ((1 ±

- at y = ∞. We take up David and Gregory Chudnovskys’ arithmetic algebraization method [37] for cases of Grothendieck’s p-curvature conjecture (as extended by André [2, §§ 1.2–1.4] and Bost [25] when the monodromy group is a priori virtually solvable). The exponential map to a commutative algebraic group gives rise [55] to certain entire meromorphic resolutions φ (generally in several variables) of growth order ≤ 2. One then exploits these resolutions to prove algebraicity (under the running hypotheses) in a manner similar to that of section 2. In our situation, we have an a priori algebraic function H = B − ηA with holonomic rank 2, but one of a high


√a (if we specialize x := 1 − a with a ∈ Q); and we can take the entire map φ ∈ O(C) to be holomorphic in just one single variable, and with growth order 1 (for A and B simultaneously), or 1/2 (for the overconvergent combination H := B − ηA). This pair of maps is universal for the general (“spherical triangle type (2,2,∞)”) ODE on P1 ∖ {α,β,∞} having order 2 local monodromies around the two finite singularities α and β. The latter map—crucially for our application, of growth order strictly &lt; 1—has never apparently been considered in this circle of problems before. In these arrangements, even though both our functions as well as our Apéry limits are a priori algebraic, we continue to get striking conclusions when we apply the Diophantine extensions in section 2 of the holonomy bounds to the case of the system {1,H,H2,...,Hk}, for an optimal choice of the power k &lt; r. We can write down explicit entire holomorphic maps φ that apply to every local system of ramification type (2,2,•) on P1 ∖ {α,β,∞}, as follows:

algebraicity degree ∈ {r,2r}, with an algebraic Apéry limit of the form η =

r

Lemma 3.2. Let α ̸= β, and let f ∈ C x be a holomorphic function germ which analytically continues as a meromorphic function along all paths in P1 ∖ {α,β,∞}, with monodromy of order 2 around both α and β.

- 1. ψα,β∗ f is meromorphic on C, where ψα,β(z) =

α + β 2 · 1 − cosh

z √αβ

+ αβ · sinh

z √αβ

= z+....

- 2. Suppose moreover that f extends analytically at z = α along some path γ from 0 to α. Then, for some


√β + √α √β −

- 1

- 2


and tanh2(u) = α/β, the pullback φ∗α,βf is meromorphic on C, where

choice of u with u :=

√α

log

   = z + ...

  1 −

2

sinh u(u − z tanh(u)/α

(3.5) φα,β(z) = α

sinh2(u)

The entire holomorphic maps ψα,β and φα,β have growth orders 1 and 1/2, respectively.

If |α| &lt; |β|, and the path γ lies within the disc of radius |α|, then one can take u = tanh−1( α/β) to be given by the corresponding convergent power series. Lemma 3.2 can be verified by an elementary but unenlightening calculation, so instead we give some hints as to where these formulas come from. For the first claim, we can pull back via a quadratic map ramifying over α and β, and thus reduce to the case P1 ∖ {1,∞} with monodromy Z and universal covering map ψ(z) = 1−e−z. For the second claim, there is a unique quadratic map h : P1 → P1 with h(z) = z +O(z2) that ramifies over {β,∞}, so h−1(∞) = {∞} and the order 2 singularity at β is resolved; explicitly, h(z) = z − z2/(4β). Let h−1(α) = { α, β}. The overconvergence along γ pulls back to an overconvergence along a path γ from 0 to α (which distinguishes α from β). Moreover, the monodromy of h∗f is once again of type (2,2,•). One can now successively iterate these quadratic maps, and the limit converges—in some neighborhood of z = 0—to φα,β (where the choice of γ determines u).

3.2 An effective irrationality type for high order roots. Whereas the x = −1/n specialization to √r 1 − x in (3.1) directly constructs a sequence of rational approximations to

1 + 1/n which converge fast enough to supply an effective irrationality measure µ → 2 in the limit n ≫r 1, historically it was not easy to obtain any nontrivial effective irrationality measure for √r 2 for large r. This had to wait until 1971 with the first of Baker’s Sharpening series of papers [5]. The asymptotic bound µeff(√r 2) ≪ log r in [6] is, up to the absolute constant, still the state-of-art today. But Theorem 2.6 with the dihedral algebraic construction work together to directly supply a sub-Liouville effective bound µeff(√r 2) ≪ r(log r)3. This irrationality measure is essentially of Siegel’s strength, but it is effective, and applies just as well to any binomial algebraic number

r

a/b. In a way, our argument effectivizes Mahler’s explicit Hermite–Padé treatment [53] of Siegel’s [56] ineffective exponent 2√r for the particular case of binomial numbers

r

a/b with 0 &lt; a &lt; b. Thue, Siegel, and Mahler worked with the explicit type I Hermite–Padé form directly for the extended binomial system {1,(1 − x)1/r,...,(1 − x)k/r} and, with an optimal choice of k &lt; r, specialized x := 1 − aq0r/bpr0 ≈ 0 for a hypothetical exceptionally good “anchoring” approximation p0/q0 ≈

r

a/b. By Baker’s theorem, such a “Thue ghost lever” p0/q0 is known to not exist, and this is the ultimate source of the ineffectivity in the whole Thue paradigm. In contrast, we work with the “dual” system {1,H,...,Hk} where H is the dihedral algebraic generating function of the Hermite–Padé forms of {1,(1−x)1/r}, specialized directly at the requisite point x = 1−a/b ∈ (0,1)∩Q. The growth properties of the entire multivalent maps of Lemma 3.2 (2) are restricted to a suitable choice of radius, and input into Proposition 2.4. The ensuing holonomy bound enables us to make a choice of k = m−1 closely similar to Siegel’s (and, by extension, Mahler’s) optimizing choice, but now the Diophantine bound is effective as we have used the multivalence of φα,β, in place of the ghost Thue lever p0/q0, for increasing the overconvergence as far as possible.

r

Concretely in our √r 2 example, consider H(y) := B1/r(−1,y) − 21/rA1/r(−1,y) ∈ Q y + 21/rQ y from Proposition 3.1, where the corresponding ODE has singularities at α = 3 − 2√2 (the overconvergent singularity) and β = 3 + 2√2. With K = Q, we have b = 0, and the p-adic convergence radii have Rp = 1, for p ∤ r, and

log p

p−1 ≥ −log r − log log r − O(1). At the Archimedean place, we select the map φ∞(z) = φ(z) := φα,β(Rz) where φα,β is given by (3.5). Conditionally on k &lt; r and the positive denominator, and making use both of the explicit formula (3.5) and its low asymptotic growth order of 1/2, our holonomy bound reads

p|r Rp−1 = r p|r p1/(p−1). Hence p∈Mfin

log Rp = −log r − p|r

Q

√

R log R − log (r log r) − c0 − (c0k/µeff(√r 2))log R

- (3.6) k + 1 ≪


.

The choices R := c1r log r and k := c2√r log r give an effective measure of irrationality µeff(√r 2) ≪ r(log r)3. This computation extends directly to the K-relative irrationality measures of arbitrary roots

√a from elements a ∈ K. But to get to Theorem 1.1 by Bombieri’s elementary geometry of numbers reduction in section 4,

r

we need a bound that has Waldschmidt’s feature of remaining asymptotically sub-Liouville in the uniformity range r ≫ 1 + h(a), as in Bombieri’s [17, Theorem 1]. The best such bounds [61, 46, 36] have the form |log a − r log b|u ≫pv −d4hmax(1,log(r/h)), with d = [K : Q], h = 1 + h(a), and a tower u | v | pv of places with u ∈ MK(√r a), pv ∈ MQ. However, any effective bound of the shape ≫ −r/g(r/h) with g(t) = gK,v(t) → ∞ is sufficient. (The papers [17, 21, 22] on the Thue–Siegel principle reach a g(t) proportional to √log t, t/(log t)7, and t/(log t)5, respectively.) Our method with applying the arithmetic holonomy bounds to Proposition 3.1 leads quite straightforwardly to a bound with g(t) = t21d (log t)−3, at least under the assumption — entirely harmless for the application to Theorem 1.1 — that r factorizes suitably.

The above example and computation, contained in the next proposition as the special case K = Q, l = 1, and a = 2, extends with Waldschmidt’s uniformity as follows. In the following, we consider a ∈ K in our arbitrary number field K. We write d := [K : Q], and we consider two alternatives on the place v ∈ MK.

√a),

Proposition 3.3 (Archimedean case). Let l,s ∈ N and r = ls. For every place u | v of K(

r

- (3.7) log |

r

√a − b|u ≫d − 1 + h(a1/r) + h(b) eh(a)/l ls

d

d+1(log s)

2d+1

d+1 , holds for all b ∈ K, provided s ≥ c3. In particular,

- (3.8) µeff,K,u(

r

√a) ≪d eh(a)/l ls

[K:Q]

[K:Q]+1(log s)

2[K:Q]+1

[K:Q]+1 .

Proof. We describe the basic idea, whose proper detail is deferred to a subsequent publication. By a standard reduction, we may replace a by a±m for some 1 ≤ m ≤ 6 so that |1 − a1/l|u ≤ 1. Apply Proposition 3.1 to the exponent ν := 1/s and the specialization x := 1 − a1/l of height h(a)/l + O(1). With H := B1/s(1 − a1/l,y) −

r

√aA1/s(1 − a1/l,y) ∈ K[a1/l] y +

r

√aK[a1/l] y , we apply Theorem 2.6 to the system {1,H,...,Hk}, changing the variable notation x of section 2 to our present variable y, and working over the number field K′ := K(a1/l) to replace the field denoted K there. The extension K′/K has degree at most l. At each place w ∈ MK′ extending v, we select ηw := ζ

r

√a for the l-th root of unity ζ = ζw for which the w-place of ζ

r

√a is equal to the u-place of

r

√a. Here again, k &lt; s is a parameter to optimize. With α,β ∈ C the dihedral ODE singularities, we take the map φw(z) := φα,β(R2z) of Lemma 3.2, for w | v, and the map φw(z) := ψα,β(Rz), for the other Archimedean places w ∤ v. This time the holonomy quotient (3.6) reads (upon a positive denominator):

- (3.9) k + 1 ≪

R

d+1

d log R − log (slog s) − c0 − h(a)/l − c4 − (c4 kl/µeff,K,u(

r

√a))log R

.

The similar choices of R and k as in the √r 2 illustrative example now lead directly to the bound (3.8). The uniform dependence on the height h(a) is traced back to the dependence of the constant C in Theorem 2.7.

| |
|---|


In the nonarchimedean case we have a closely similar bound, now based on an Archimedean multivalence in Lemma 3.2 together with the special circumstance of Teichmüller representatives: limn→∞ ap

n

∈ µp∞(Kv), if

- p is the residual characteristic of Kv.


Proposition 3.4 (Nonarchimedean case). Let p = pv be the residual characteristic of v and h ∈ [1,r/e] a parameter. Consider r = ls with l ≡ 1 mod p, where s ≍ r/h and l ≍

√

rh. Then, for all a ∈ K with h(a) ≤ h, and at every place u | v of K(

r

√a),

- (3.10) µeff,K,u(

r

√a) ≪v,d h(r/h)

2d−1 2d

log2(r/h). More precisely, for all b ∈ K, the condition r ≥ c5h implies

- (3.11) log |


##### √a − b|u ≫v,d − 1 + h(

##### √a) + h(b) h(r/h)

2d−1 2d

log2(r/h).

r

r

Proof. We indicate only a brief guideline. A standard reduction allows us to assume that (1 − a)/p is an algebraic p-integer. Write q := pn with n a parameter, and apply Proposition 3.1 to the exponent ν := 1/(qs) and the specialization x := 1 − aq/l, with |x|w ≤ |q|w for all w | p, and of height qh(a)/l + O(1). As in subsection 5.2 below, the multivalence input will be Archimedean with a choice of radius R, this time applied to a map

from Lemma 3.2 (1) at all Archimedean places. Now the holonomy quotient reads (upon a positive denominator):

- (3.12) k + 1 ≪v,d

R + d−1 log q log R + d−1 log q − log (slog s) − c6 − qh(a)/l − (c6 kl/µeff,K,u(

r

√a))log q

.

Select q ≍p s ≍ r/h, so that qh(a)/l ≪ 1, and R ≍c6

(slog s)/q1/d ≍ s1−1/d log s. With k := ⌊c7 s1−1/d log s⌋ the holonomy bound (3.12) amounts to (3.10). The refinement to (3.11) is once again routine from tracking the constant C in Theorem 2.7, as we will do in proper detail in a subsequent paper.

| |
|---|


3.3 A new proof of the transcendence of π and other logarithms. If we take the ν → 0 limit of (3.3), we obtain an ODE whose solutions are given by A(x,y) := 1 − 4y + 2xy + x2y2 −1/2 and B(x,y) := 2A(x,y)log 1 − x 1 + xy − 1 − 4y + 2xy + x2y2 /2 , and such that H := B(x,y) − log(1 − x)A(x,y) is the y-generating series of the diagonal Hermite–Padé approximants of the logarithm function [34, § 3.3.7]. The domain y ∈ P1 ∖ {((1 ±

√1 − x)/x),∞} and overconvergence property of H are exactly the same as in the discussion with the algebraic dihedral functions in subsection 3.1, but now H is a transcendental function with an infinite dihedral monodromy D∞ ∼= (Z/2Z)∗(Z/2Z), and correspondingly B ∈ Q[x] y has [1,...,n] type denominators. Examining the analog of the holonomy quotients (3.9) and (3.12) leads in this context to a new proof of the transcendence of the complex and p-adic logarithms log a at all algebraic arguments a = 1 − x ∈ Q× ∖ {1} → C or a ∈ Q× ∖ µp∞ → Cp with |1 − a|p &lt; 1. We illustrate this on the case of π (with x = 2). Replacing y by iz, we apply the dihedral method to H(z) := B(z) − πA(z) on z ∈ P1 ∖ {−1/2,1/2,∞}, where:

- (3.13) A(z) := (1 − 4z2)−1/2 ∈ Z z , B(z) := −2A(z)arcsin(2z) ∈ n≥0


zn Z [1,...,n]

.

If π were contained by some number field K of some degree d, the system {1,H,...,Hk} would fit Theorem 2.6 with type [1,...,n][1,...,n/2]···[1,...,n/k], which has τ(b) = kj=1 1/j = log k + O(1). At this point, taking again the maps φ−1/2,1/2(R2z) at one (the “overconvergent”) embedding K → C and ψ−1/2,1/2(Rz) at the d − 1 other complex embeddings, the—qualitative, for simplicity—holonomy quotient bound similar to (3.9) becomes k + 1 ≪ R d+1d log R − kj=1 1/j , provided a positive denominator. With the choice of radius R := (4k)

d

d+1, this yields a contradiction for k ≫d 1.

The alternate specialization x = −1 recovers exactly the approximations used by [1, 59] to produce an explicit irrationality measure for log 2. In contrast, the x = 2 specialization considered above does not even directly give a sequence of rational numbers converging to π, but yet still leads to the transcendence of π, and even to explicit (if not impressive) irrationality measures such as µ(π) ≤ 15.086.

4 Conclusion of the new proof of Theorem 1.1. In Propositions 3.3 and 3.4 we constructed a monotonic function g = gK,v : R≥0 → R&gt;1 which can be made fully explicit, depending only on K and v and having limx→∞ g(x) = ∞, such that, for all r ∈ N possessing a factor l ≍ 1+h(a), resp. a factor l ≍ r(1 + h(a)) congruent to 1 mod p, the following lower bound in two logarithms holds uniformly for all places u | v of K(

√a) and all elements a,η ∈ K:

r

- (4.1) log |1 − a1/rη|u ≥ − log 2 + h(a1/r) + h(η) r g(r/h(a)).

Construct c8(K,v,ε) ∈ R≥1 so that gK,v(x) ≥ 2/ε for all x ≥ c8(K,v,ε). Then, for all exponents r that meet our ad hoc factorizability condition for (4.1), we derive:

- (4.2) a,η ∈ K with r ≥ c8(K,v,ε)h(a) =⇒ |1 − a1/rη|u ≥ H(a)−ε/2(2H(η))−εr/2.

The next type of argument to conclude Theorem 1.1 is due to Bombieri [17, § 8] and is now standard. The simplest form of [17, Lemma 4] is:

Lemma 4.1. Consider n1,...,nt ∈ Z and two integer parameters Q,N ∈ N. There exists a positive integer r of the form r = Q!N/q for some q ∈ {1,...,Q} and rational integers p1,...,pt ∈ Z satisfying

- (4.3) |ni − rpi| ≤ rQ−1/t, i = 1,...,t.


Proof. Dirichlet’s approximation theorem applied to the vector (n1/Q!N,...,nt/Q!N) and with Q as the Dirichlet parameter gives a simultaneous rational approximation (p1/q,...,pt/q) with some common denominator

- q ∈ {1,...,Q} for which (4.3) holds with r := Q!N/q ∈ N.


| |
|---|


Remark 4.2. Of course, one can replace Q! in this argument by the lowest common multiple [1,...,Q]. Bombieri and Cohen used a slightly more involved version [17, Lemma 4], [21, § 6] with weights, which for large h(A) leads to the bounds with (1.4). We suppress this feature for our introductory purposes in this paper.

##### 1 ···ξn

Consider an arbitrary γ = ζξn

t as in Theorem 1.1, where ζ ∈ Γtors is a root of unity and ξ1,...,ξt are generators for the free part Γ/Γtors. To bound the height of γ means to bound the largest absolute value of an exponent ni. With the r and the p1,...,pt coming from Lemma 4.1, there exists a decomposition

t

1

t−rpt

1−rp1

1 ···ξn

##### 1 ···ξp

t , a0 := ζξn

γ = a0ηr, η := ξp

t , with h(a0) ≤ c9(Γ)rQ−1/t. We arrive at a coset representative a := Aa0 ∈ AγΓr &lt; AΓ with height satisfying

t

1

- (4.4) |h(a) − h(A)| ≤ h(a0) ≤ c9(Γ)rQ−1/t. In Lemma 4.1, we select
- (4.5) Q = Q(K,v,Γ,ε) := ⌈(2c8(K,v,ε))tc9(Γ)t⌉,

getting by (4.4) the bound h(a) ≤ h(A) + r/(2c8(K,v,ε)). Upon changing the coset representative A of AΓ, for the purpose of proving Theorem 1.1 we may and do assume that h(A) ≥ L, with another and arbitrary constructive function L := L(K,v,Γ,ε) of the data which we are free to select later. Choose α :=

r

√a in a place u | v of L := K(

r

√a) to be the branch closest to the K-rational element η−1 ∈ Γ ⊂ K. Then (αη)r = Aγ. To supply the requisite exponent factorization r = ls, we will take the parameter N in Lemma 4.1 to be a prime power N = gm, where g ∈ {2,3} is 2 unless v is nonarchimedean of residual characteristic 2, and g = 3 in the latter case. Define N to be the smallest power of g that exceeds 2c8(K,v,ε)h(A)/(Q−1)!. Our remark regarding h(A) &gt; L then allows us to assume N &gt; Q!2. This in turn ensures that r = NQ!/q does indeed possess both requisite factorizations. The bound (4.1) is therefore in place, and (4.2) follows.

Our (or rather Bombieri’s) choices of Q and N were selected precisely to supply the condition r ≥ c8(K,v,ε)h(a) for (4.2). First, (4.4) with the choice (4.5) give h(a) ≤ h(A) + r/(2c8(K,v,ε)). Then the requisite bound r ≥ c8(K,v,ε)h(a) follows from the implication

- (4.6) r ≥ (Q − 1)!N ≥ 2c8(K,v,ε)h(A) =⇒ r ≥ c8(K,v,ε)(h(A) + r/(2c8(K,v,ε))) ≥ c8(K,v,ε)h(a), In the direction opposite to (4.2), as in [17, Equation (8.4)], we have
- (4.7) |1 − αη|u &lt; 2r|1 − Aγ|v ≤ 2rH(γ)−ε ≤ 2Q!NH(A)εH(Aγ)−ε = 2Q!NH(A)εH(αη)−εr,


under our assumption (1.1) in the theorem-under-proof. Together these conditions bound h(αη) ≤ c10(K,v,Γ,ε), therefore h(Aγ) ≤ c10(K,v,Γ,ε)r ≤ c10(K,v,Γ,ε)Q!N. Hence ultimately h(γ) ≤ h(A) + h(Aγ) ≤ h(A) + c10(K,v,Γ,ε)Q!N ≤ c11(K,v,Γ,ε)(1 + h(A)) due to the choice of N. We arrive at C(K,v,Γ,ε) := c11(K,v,Γ,ε).

5 Irrationality measures: Examples. We finish with two illustrative examples of Theorem 2.6 and its variants. The first is an irrationality measure for L(2,χ−3), making one of the main irrationality results of [34] effective (see Theorem 2.7). The second is the irrationality of ζ2(5) ∈ Q2, which in early 2020 had been our first joint result in this collaboration.

5.1 An irrationality measure for L(2,χ−3). We can apply Proposition 2.4 (in the form Theorem 2.5) to give an explicit irrationality measure for L(2,χ−3) using the explicit template φ(z) = h(ψ(z)) of [34, Def A.4.2]. The overconvergent singularity in this setting corresponds to −1/72. The unique preimage x of −1/72 of h in the image of ψ(z) is computed in ([34, Lemma A.4.4]); the ρ with ψ(ρ) = x and thus φ(ρ) = −1/72 is

ρ ∼ 0.000049668 − 0.000070341i, |ρ−1| &lt; 11614.

Precisely 7 of our m = 14 functions are genuine (Lemma [34, 12.1.1]), and so γ = 1/2. Thus (2.5) becomes

- (5.1) 14 &lt;

11.845 log 256 ·

5448339453535586608000000000 8658833407565631122430056127 −

27 80

+

191 49 − log(11614)

κ − (1/4) κ2

As κ → ∞, the RHS converges to 13.9938... &lt; 14 (cf. [34, A.5.1]), which shows that L(2,χ−3) ∈/ Q. From (5.1), we deduce a contradiction as soon as κ is sufficiently large. Explicitly, we deduce:

Theorem 5.1. For all p/q ∈ Q except possibly a finite and computable list, we have L(2,χ−3) −

- p

- q


&gt;

1 q24781

.

The same theorem (and proof) holds with L(2,χ−3) replaced by any Q-linear combination of L(2,χ−3) and π2. 5.2 The irrationality of ζ2(5) ∈ Q2. Let W+ be the space of continuous homomorphisms κ : Z×p → C×p

with κ(−1) = 1. The p-adic zeta function ζp(κ) is a rigid analytic function on W+ away from the point κ = 1, at which it has a simple pole. If κ has the form x  → χ(x)xk for an integer k, then ζp(κ) = Lp(χ,1 − k), where Lp(χ,k) is the Kubota–Leopoldt p-adic L-function [47]. If κ has the form x  → x2k for an integer k, then we write ζp(1 + 2k) := ζp(κ). For complex s, write ζ∗(s) = (1 − p−s)ζ(s) for the p-deprived zeta function, that is, the usual Riemann zeta function with the local factor at p removed. For a negative integer k, there is an equality

- (5.2) ζp(1 + 2k) = ζ∗(1 + 2k)

which should be interpreted as meaning that both values (a priori elements of Cp and C respectively) are both inside Q and are equal. For a positive integer k, the continuity of ζp(κ) together with (5.2) implies the equality

- (5.3) ζp(1 + 2k) = lim m→k

ζ∗(1 + 2m),

where the limit is is over m ∈ Z subject to the condition that 2m ≡ 2k mod p − 1 and the topology on Z is induced from the inclusion Z ⊂ Zp. One can view (5.3) as interpolating the Kummer congruences on the Bernoulli numbers. The characterization of ζp(1+2k) relevant for us is that, for any 2k ∈ Z∖{0}, it is the unique p-adic number for which the formal power series

- (5.4) E−∗2k :=

ζp(1 + 2k) 2

+

∞

n=1

 

d|n, p∤d

d−2k−1

 qn ∈ Qp + q Q q

is the q-expansion of an overconvergent p-adic modular form of level Γ0(p) and weight −2k ([40, §2.2]). The specializations E2∗k when k is a positive integer are just the classical p-stabilized Eisenstein series of level Γ0(p); they have coefficients in Q by (5.2). We now prove that the 2-adic zeta value ζ2(5) ∈ Q2 is irrational.

Theorem 5.2. For sufficiently large p or q, we have ζ2(5) −

- p

- q 2


&gt;

1 max(|p|,|q|)20

.

Proof. We begin with the same setup as [33], where it is proved that ζ2(3) ∈/ Q. The new input is to consider a non-trivial template φ(z) at the Archimedean place. We have an identification X0(2) ∼= P1x with the Hauptmodul

- (5.5) x = x(q) :=


∞

∆(2τ) ∆(τ)

(1 + qn)24,

= q

n=1

where the ordinary locus of X0(2) is given by the two components |x|2 ≤ 1 and |x|2 ≥ 212 and the complementary annulus is the supersingular locus. We may formally invert (5.5) to obtain the expansion

q = x − 24x2 + 852x3 − 35744x4 + ··· ∈ x + x2Z x . We now consider (for p = 2) the following pair of Eisenstein series (5.4):

ζ2(1 + 2k) 2

E2∗k ∈ Q + xZ x , E−∗2k ∈

+ xQ x .

We have τ(E2∗k(x)) = 0 in the x-coordinate and τ(E−′ 2k(x)) = 2k + 1 in the x-coordinate, where E−′ 2k ∈ xQ x is E−∗2k with the constant term omitted. Suppose for contradiction that ζ2(2k + 1) ∈ Q, so that E−∗2k ∈ Q x . It follows that the overconvergent modular function H := E2∗kE−∗2k for Γ0(2) has rational coefficients and satisfies τ(H) = 2k + 1. One finds that radii Rp = 1 for p ∈/ {2,∞}. For p = 2, Buzzard’s theorem [32, Thm 5.2] gives analyticity of E2∗k and thus of H on the union of the component of the ordinary locus containing ∞ and the entire supersingular locus. This region is precisely the disk |x|2 &lt; R2 of radius R2 = 212: hence this is (a lower bound for) the 2-adic convergence radius of the power series H(x). The Archimedean convergence radius of the power series H(x) is 1/64. For k = 1, the usual Apéry argument gives that ζ2(3) ∈/ Q, and this is essentially the content of [33]. For k = 2, it is crucial that we exploit the analytic continuation of H(x) to a region beyond this disc. In particular, H(x) = H(x(q)) is analytic on the larger region {|q| &lt; 1}, which has conformal radius 64 times the naïve disc in the coordinate x. As in [34, §A], the goal is to choose a simply connected region Ω ⊂ D(0,1) so that x(q) restricted to Ω is not too large and yet the conformal radius of Ω is not too small. Without trying

3 5

2 5 ≤

too hard to optimize Ω, we initially choose Ω to be the circle: Ω = Ωcirc = z ∈ D(0,1), z +

, and thus (composing x(q) with the standard uniformization D(0,1) → Ωcirc sending 0 to 0) the choice

∞

n 24

z 2z + 3

z 2z + 3

z 2z + 3

φ(z) = x

=

.

1 +

n=1

with |φ′(0)| = 1/3. By Kontsevich and Zagier ([49], the proof of Fact 1 in section 2.3), the power series H(x) satisfies a linear inhomogeneous differential equation over Q(x) of the exact minimal order 5 = 2k +1, so that the functions 1,H(x),H′(x),H′′(x),H′′′(x) and H(iv)(x) exhibit six Q(x)-linearly independent elements of the space

V φ2(z) = 2−12z, φ∞(z) = φ(z);(5)⃗ . With Rp = 1 for p ̸= 2 and R2 = 212, and with r = 1, b = (0,5,5,5,5,5) and τ(b) =

6

1 36

- 35

- 36 · 5, our holonomy bound Theorem 2.1 implies that


5(2i − 1) =

i=2

- (5.6) 6 ≤ m ≤ T

2

log |φ(z) − φ(w)| + p log Rp log |φ′(0)| + p log Rp − τ(b)

=

2.13322... + 12log 2 −log 3 + 12log 2 − 175/36

= 4.43206... &lt; 6,

which is the desired contradiction. We now turn to the irrationality measure. Of the m = 6 functions, only one lies in Q x . Hence γ = 1/6. With ρ2 = 2−12, we get an irrationality measure for any κ satisfying (cf. (5.6))

- (5.7) 6 &gt;

2.13322... + 12log 2 −log 3 + 12log 2 − 175/36 − 12log(2)2(1−γ)κ−(1−γ)

2 κ2

,

or κ ∼ 22.0724. This can be improved with a more involved choice of Ω. For example, consider the alternate choice φ(z) = x(ψ(z)) with the lune contour [34, (A.1.1)] ψ : D(0,1) −→≃ Ωlune ⊂ D(0,2/3) given explicitly by:

ψ(z) =

- 2

- 3


h −z,

2 5

=

- 2

- 3 ·


(52 + 22) 2(52 − 22)

1 + z − 1 −

2(54 − 6 · 5222 + 24) (52 + 22)2

z + z2 =

14 29 · z + ...

This leads to the estimate κ &lt; 19.7439 &lt; 20, where the analogue of (5.7) is 6 &lt;

3.92881... + 12log 2 (log 14 − log 29) + 12log 2 − 175/36 − 12log(2)2(1−γ)κ−(1−γ)

2 κ2

.

We bound the value of the Bost–Charles integral above by the rearrangement integral [34, Prop 8.1.13] which is easier to compute rigorously.

| |
|---|


Remark 5.3. As far as the qualitative irrationality in Theorem 5.2 is concerned, the proof of ζ2(5) ∈/ Q neither requires the full force of the holonomy bounds in [34], nor even of their precursors in [35]. Indeed, the proof goes through (with the same φ∞ corresponding to Ωcirc) even after replacing the Bost–Charles integral term in the numerator by supT log |φ|, and τ(b) by τ = 5. The corresponding computation for (5.6) is:

- (5.8) 6 ≤ m ≤


maxlog |φ(z)| + p log Rp log |φ′(0)| + p log Rp − τ

=

log (1/5) ∞n=1(1 + (1/5)n)24 + 12log 2 −log 3 + 12log 2 − 5

= 5.52667... &lt; 6.

We proved such bounds (together with the application to ζ2(5)) in 2020 (see [34, §15.7]), but we put the argument aside in order to work towards the main theorems of [34]; we apologize for the delay! Quite recently, Lai, Sprang, and Zudilin [50] have found a completely new proof of the irrationality of ζ2(5), more in the spirit of Apéry’s original argument, by working with a differential equation with better convergence properties. The corresponding local system in their case appears to have a genuinely different geometric origin, coming from a moduli space of Calabi–Yau 3-folds rather than a symmetric power of the Picard–Fuchs equation of a modular curve. Neither of these results, however, have any direct bearing on the (ir)rationality of the classical ζ(5).2

Acknowledgments. As discussed in [34], our work on arithmetic holonomy bounds owes an obvious debt to the mathematics of the Chudnovskys [37, 38], André [2], Bost [25], and Bost–Charles [26].

#### References

- [1] K. Alladi and M. L. Robinson, Legendre polynomials and irrationality, J. Reine Angew. Math., 318

(1980), pp. 137–155.

- [2] Y. André, G-Functions and Geometry, no. E13 in Aspects of Mathematics, Friedr. Vieweg Sohn, Braunschweig, 1989.
- [3] Y. André, Galois theory, motives and transcendental numbers, in Renormalization and Galois theories, vol. 15 of IRMA Lect. Math. Theor. Phys., Eur. Math. Soc., Zürich, 2009, pp. 165–177.
- [4] A. Baker, Rational approximations to √3 2 and other algebraic numbers, Quart. J. Math. Oxford Ser. (2), 15 (1964), pp. 375–383.


2One may wonder why one can prove the irrationality of ζ2(5) ∈ Q2 but not the irrationality of ζ(5) ∈ R. We give a heuristic explanation why the first problem is easier. Let MT (Z) denote the Tannakian category of mixed Tate motives over Z. Associated to MT (Z) is a Q-algebra of real (fixed by complex conjugation) motivic periods P [27]. The comparison theorem between Betti cohomology and de Rham cohomology (over C) induces a period map P → R, and Grothendieck’s period conjecture implies that this map is injective [3]. A consequence of this conjecture is that the Q-algebra generated by ζ(2) and the odd values ζ(2k + 1) for k ≥ 1 is free on these generators; equivalently, that these values are all transcendental and moreover algebraically independent. What is perhaps surprising at first is that the p-adic analogue of this story behaves somewhat differently [14, 45]. One of the most basic manifestations of this difference is that the p-adic comparison theorem naturally places the p-adic analogue of 2πi as an element in BdR+ which maps to zero in Cp. In particular, the only sensible definition of ζp(2) returns ζp(2) = 0 ([63, Rem 3.7]). One nonetheless conjectures [64] that the Q-algebra Q(ζp(3), ζp(5), ζp(7), . . .) is free (on the obvious generators). Let us consider how the vanishing of ζp(2) affects approaches to irrationality. The first step in any Apéry type scheme is to produce a motivic local system where the corresponding L-value arises as a period. One issue, when trying to construct such local systems is that various periods get “mixed” together and it is hard to separate the period one is particularly interested in. (One interesting discussion of these issues from a geometric point of view can be found in [28].) The point is now that, p-adically, the vanishing of ζp(2) makes it easier to realize the odd zeta values on their own. Relevantly for us, the construction in [33] directly generalizes to produce an ODE over P1 ∖ {0, −1/26, ∞} associated to ζ2(2k + 1) for any k; we know of no simple analogous construction for ζ(2k + 1) ∈ R. As another example; the ODE for the 2-adic Catalan’s constant in [33] has the form LF = 0 over P1 ∖ {0, −1/24, ∞} where

d2 dx2

d dx − 4. Up to scaling this is a hypergeometric equation which one can solve explicitly, namely, with:

+ (1 + 16x)2

L = x(1 + 16x)2

- (5.9) A(x) = (1 + 16x)1/2 · 2F1

1/2 1/2 1

; −16x , C(x) = (1 + 16x)1/2 · 2F1

1/2 1/2 1

; 1 + 16x .

The holomorphic solution B(x) ∈ Q x to the non-homogenous equation LF = 1+16x with B(0) = 0 and B′(0) = 1 is of denominator type τ = [1, 2, . . . , n]2. Another solution to this equation LF = 1 + 16x is given explicitly by

D(x) = −

1 + 16x 4 · 3F2

1 1 1 3/2 3/2

; 1 + 16x . Over the real numbers, D(x) is singular at x = 0, and we have the equality

- (5.10) D(x) = B(x) −

G 2 · A(x) −

π2 16 · C(x),

where G ∈ R is now the usual Catalan’s constant. In contrast, 2-adically, we see that D(x) converges for |1 + 16x|2 &lt; 24, or for |x|2 &lt; 28, and so it is certainly regular at x = 0. Now the 2-adic avatar of (5.10) simplifies to the formula

- (5.11) D(x) = B(x) −


G2 2 · A(x),

in which G2 ∈ Q2 is the 2-adic Catalan constant. Thus (5.11) realizes G2 as an Apéry limit. The key point is now that (5.10) is precisely the “same” equation as (5.11) as long as we interpret the 2-adic meaning of (2πi)2 to be zero, but Apéry’s method only allows one to deduce that G2 ∈ Q2 ∖Q, but not that G ∈ R∖Q. That said, while this is an argument to explain why the p-adic zeta values of small weight should be easier to study than their Archimedean counterparts, there is also the contrasting remark that we can’t as yet even rule out the possibility that ζp(3) = 0 for all sufficiently large p, let alone prove that all those values are irrational.

- [5] A. Baker, A sharpening of the bounds for linear forms in logarithms, Acta Arith., 21 (1972), pp. 117–129.
- [6] A. Baker, Recent advances in transcendence theory, Trudy Mat. Inst. Steklov., 132 (1973), pp. 67–69, 264.
- [7] A. Baker, A sharpening of the bounds for linear forms in logarithms. II, Acta Arith., 24 (1973), pp. 33–36.
- [8] A. Baker, Transcendental number theory, Cambridge Mathematical Library, Cambridge University Press, Cambridge, 2022. With an introduction by David Masser, Reprint of the 1975 original.
- [9] A. Baker and G. Wüstholz, Logarithmic forms and group varieties, J. Reine Angew. Math., 442 (1993), pp. 19–62.
- [10] A. Baker and G. Wüstholz, Logarithmic forms and Diophantine geometry, vol. 9 of New Mathematical Monographs, Cambridge University Press, Cambridge, 2007.
- [11] M. A. Bennett, Effective measures of irrationality for certain algebraic numbers, J. Austral. Math. Soc. Ser. A, 62 (1997), pp. 329–344.
- [12] M. A. Bennett, Rational approximation to algebraic numbers of small height: the Diophantine equation |axn − byn| = 1, J. Reine Angew. Math., 535 (2001), pp. 1–49.
- [13] M. A. Bennett and B. M. M. de Weger, On the Diophantine equation |axn − byn| = 1, Math. Comp., 67 (1998), pp. 413–438.
- [14] A. Besser, P. Buckingham, R. de Jeu, and X.-F. Roblot, On the p-adic Beilinson conjecture for number fields, Pure Appl. Math. Q., 5 (2009), pp. 375–434.
- [15] F. Beukers, Irrationality proofs using modular forms, 1987. Journées arithmétiques (Besançon, 1985).
- [16] Y. Bilu and Y. Bugeaud, Démonstration du théorème de Baker–Feldman via les formes linéaires en deux logarithmes, J. Théor. Nombres Bordeaux, 12 (2000), pp. 13–23.
- [17] E. Bombieri, Effective Diophantine approximation on Gm, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4), 20

(1993), pp. 61–89.

- [18] E. Bombieri, The equivariant Thue–Siegel method, in Arithmetic geometry (Cortona, 1994), vol. XXXVII of Sympos. Math., Cambridge Univ. Press, Cambridge, 1997, pp. 70–86.
- [19] E. Bombieri, Diophantine equations in low dimension, Atti Accad. Naz. Lincei Cl. Sci. Fis. Mat. Natur. Rend. Lincei (9) Mat. Appl., (2000), pp. 11–29. Mathematics towards the third millennium (Rome, 1999).
- [20] E. Bombieri, Forty years of effective results in Diophantine theory, in A panorama of number theory or the view from Baker’s garden (Zürich, 1999), Cambridge Univ. Press, Cambridge, 2002, pp. 194–213.
- [21] E. Bombieri and P. B. Cohen, Effective Diophantine approximation on Gm. II, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4), 24 (1997), pp. 205–225.
- [22] E. Bombieri and P. B. Cohen, An elementary approach to effective Diophantine approximation on Gm, in Number theory and algebraic geometry, vol. 303 of London Math. Soc. Lecture Note Ser., Cambridge Univ. Press, Cambridge, 2003, pp. 41–62.
- [23] E. Bombieri and W. Gubler, Heights in Diophantine Geometry, no. 4 in Cambridge New Mathematical Monographs, Cambridge University Press, 2006.
- [24] E. Bombieri, A. J. Van der Poorten, and J. D. Vaaler, Effective measures of irrationality for cubic extensions of number fields, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4), 23 (1996), pp. 211–248.
- [25] J.-B. Bost, Algebraic leaves of algebraic foliations over number fields, Publ. Math. Inst. Hautes Études Sci.,


(2001), pp. 161–221.

- [26] J.-B. Bost and F. Charles, Quasi-projective and formal-analytic arithmetic surfaces, 2022. arXiv:2206.14242v2.
- [27] F. Brown, Notes on motivic periods, Commun. Number Theory Phys., 11 (2017), pp. 557–655.
- [28] F. Brown and W. Zudilin, On cellular rational approximations to ζ(5), 2022. arXiv:2210.03391v2.
- [29] Y. Bugeaud, Bornes effectives pour les solutions des équations en S-unités et des équations de Thue–Mahler, J. Number Theory, 71 (1998), pp. 227–244.
- [30] Y. Bugeaud, Linear Forms in Logarithms and Applications, vol. 28 of IRMA Lectures in Mathematics and Theoretical Physics, European Mathematical Society (EMS), Zürich, 2018.
- [31] Y. Bugeaud and M. Laurent, Minoration effective de la distance p-adique entre puissances de nombres algébriques, J. Number Theory, 61 (1996), pp. 311–342.
- [32] K. Buzzard, Analytic continuation of overconvergent eigenforms, J. Amer. Math. Soc., 16 (2003), pp. 29–55.
- [33] F. Calegari, Irrationality of certain p-adic periods for small p, Int. Math. Res. Not., (2005), pp. 1235–1249.
- [34] F. Calegari, V. Dimitrov, and Y. Tang, The linear independence of 1, ζ(2), and L(2,χ−3), 2024. arXiv:2408.15403.
- [35] F. Calegari, V. Dimitrov, and Y. Tang, The unbounded denominators conjecture, J. Amer. Math. Soc., 38 (2025), pp. 627–702.
- [36] K. C. Chim, Lower bounds for linear forms in two p-adic logarithms, J. Number Theory, 266 (2025), pp. 295– 349.
- [37] D. V. Chudnovsky and G. V. Chudnovsky, Applications of Padé approximations to the Grothendieck conjecture on linear differential equations, in Number theory (New York, 1983–84), vol. 1135 of Lecture Notes in Math., Springer, Berlin, 1985, pp. 52–100.
- [38] G. V. Chudnovsky, On the method of Thue–Siegel, Ann. of Math. (2), 117 (1983), pp. 325–382.
- [39] P. B. Cohen, Perspectives de l’approximation diophantienne et de la transcendance, 2003. Rankin memorial issues.
- [40] R. Coleman and B. Mazur, The eigencurve, in Galois representations in arithmetic algebraic geometry (Durham, 1996), vol. 254 of London Math. Soc. Lecture Note Ser., CUP, Cambridge, 1998, pp. 1–113.
- [41] P. Deligne, Intégration sur un cycle évanescent, Invent. Math., 76 (1984), pp. 129–143.
- [42] J.-H. Evertse and K. Győry, Unit equations in Diophantine number theory, vol. 146 of Cambridge Studies in Advanced Mathematics, Cambridge University Press, Cambridge, 2015.
- [43] N. I. Feldman, An effective power sharpening of a theorem of Liouville, Izv. Akad. Nauk SSSR Ser. Mat., 35 (1971), pp. 973–990.
- [44] H. Furstenberg, Algebraic functions over finite fields, J. Algebra, 7 (1967), pp. 271–277.
- [45] H. Furusho, p-adic multiple zeta values. I. p-adic multiple polylogarithms and the p-adic KZ equation, Invent. Math., 155 (2004), pp. 253–286.
- [46] N. Gouillon, Explicit lower bounds for linear forms in two logarithms, J. Théor. Nombres Bordeaux, 18

(2006), pp. 125–146.

- [47] K. Iwasawa, Lectures on p-adic L-functions, Annals of Mathematics Studies, No. 74, Princeton University Press, Princeton, NJ; University of Tokyo Press, Tokyo, 1972.


- [48] C. G. J. Jacobi, Untersuchungen über die Differentialgleichung der hypergeometrischen Reihe, J. Reine Angew. Math., 56 (1859), pp. 149–165.
- [49] M. Kontsevich and D. Zagier, Periods, in Mathematics unlimited—2001 and beyond, Springer, Berlin, 2001, pp. 771–808.
- [50] L. Lai, J. Sprang, and W. Zudilin, A note on the irrationality of ζ2(5), 2025. arXiv:2505.05005.
- [51] M. Laurent, Linear forms in two logarithms and interpolation determinants, Acta Arith., 66 (1994), pp. 181–199.
- [52] M. Laurent, M. Mignotte, and Y. Nesterenko, Formes linéaires en deux logarithmes et déterminants d’interpolation, J. Number Theory, 55 (1995), pp. 285–321.
- [53] K. Mahler, Ein Beweis des Thue–Siegelschen Satzes über die Approximation algebraischer Zahlen für binomische Gleichungen, Math. Ann., 105 (1931), pp. 267–276.
- [54] A. N. Parshin and I. R. Shafarevich, Number theory. IV, vol. 44 of Encyclopaedia of Mathematical Sciences, Springer-Verlag, Berlin, 1998. Transcendental Numbers, by Naum I. Fel’dman and Yuri V. Nesterenko, Translation by N. Koblitz.
- [55] J.-P. Serre, Quelques propriétés des groupes algébriques commutatifs, Astérisque, 69–70 (1979), pp. 191– 202.
- [56] C. L. Siegel, Approximation algebraischer Zahlen, Math. Z., 10 (1921), pp. 173–213.
- [57] C. L. Siegel, Die Gleichung axn − byn = c, Math. Ann., 114 (1937), pp. 57–68.
- [58] H. M. Stark, Further advances in the theory of linear forms in logarithms, in Diophantine approximation and its applications (Proc. Conf., Washington, D.C., 1972), Academic Press, 1973, pp. 255–293.
- [59] A. van der Poorten, A proof that Euler missed...Apéry’s proof of the irrationality of ζ(3), Math. Intelligencer, 1 (1978/79), pp. 195–203. An informal report.
- [60] C. Viola, On Dyson’s lemma, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4), 12 (1985), pp. 105–135.
- [61] M. Waldschmidt, Minorations de combinaisons linéaires de logarithmes de nombres algébriques, Canad. J. Math., 45 (1993), pp. 176–224.
- [62] M. Waldschmidt, Diophantine approximation on linear algebraic groups: Transcendence properties of the exponential function in several variables, vol. 326 of Grundlehren der mathematischen Wissenschaften, Springer-Verlag, Berlin, 2000.
- [63] G. Yamashita, Bounds for the dimensions of p-adic multiple L-value spaces, Doc. Math., (2010), pp. 687– 723.
- [64] G. Yamashita, p-adic multiple zeta values, p-adic multiple L-values, and motivic Galois groups, in GaloisTeichmüller theory and arithmetic geometry, vol. 63 of Adv. Stud. Pure Math., Math. Soc. Japan, Tokyo, 2012, pp. 629–658.
- [65] K. Yu, Linear forms in p-adic logarithms. II, Compositio Math., 74 (1990), pp. 15–113.
- [66] K. Yu, p-adic logarithmic forms and group varieties. I, J. Reine Angew. Math., 502 (1998), pp. 29–92.
- [67] K. Yu, p-adic logarithmic forms and group varieties. II, Acta Arith., 89 (1999), pp. 337–378.
- [68] K. Yu, p-adic logarithmic forms and group varieties. III, Forum Math., 19 (2007), pp. 187–280.
- [69] U. Zannier, ed., On some applications of Diophantine approximations, vol. 2 of Quaderni/Monographs, Edizioni della Normale, Pisa, 2014. A translation of Carl Ludwig Siegel’s “Über einige Anwendungen diophantischer Approximationen” by Clemens Fuchs, With a commentary and the article “Integral points on curves: Siegel’s theorem after Siegel’s proof” by Fuchs and Umberto Zannier.


