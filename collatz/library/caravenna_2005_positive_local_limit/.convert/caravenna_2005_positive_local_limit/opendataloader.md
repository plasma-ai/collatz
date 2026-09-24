arXiv:math/0406182v2 [math.PR] 5 Nov 2005

A LOCAL LIMIT THEOREM FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE

FRANCESCO CARAVENNA

Abstract. We consider a real random walk Sn = X1 + . .. + Xn attracted (without centering) to the normal law: this means that for a suitable norming sequence an we have the weak convergence Sn/an ⇒ ϕ(x)dx, ϕ(x) being the standard normal density. A local reﬁnement of this convergence is provided by Gnedenko’s and Stone’s Local Limit Theorems, in the lattice and nonlattice case respectively.

Now let Cn denote the event (S1 &gt; 0,.. .,Sn &gt; 0) and let Sn+ denote the random variable Sn conditioned on Cn: it is known that Sn+/an ⇒ ϕ+(x)dx, where ϕ+(x) := xexp(−x2/2)1(x≥0). What we establish in this paper is an equivalent of Gnedenko’s and Stone’s Local Limit Theorems for this weak convergence. We also consider the particular case when X1 has an absolutely continuous law: in this case the uniform convergence of the density of Sn+/an towards ϕ+(x) holds under a standard additional hypothesis, in analogy to the classical case. We ﬁnally discuss an application of our main results to the asymptotic behavior of the joint renewal measure of the ladder variables process. Unlike the classical proofs of the LLT, we make no use of characteristic functions: our techniques are rather taken from the so–called Fluctuation Theory for random walks.

1. Introduction and results

- 1.1. The nonlattice case. Let Sn = X1 + ... + Xn be a real random walk attracted (without centering) to the normal law. This means that {Xk} is an IID sequence of real random variables, and for a suitable norming sequence an we have the weak convergence


1 √2π

e−x2/2 . (1.1)

Sn/an ⇒ ϕ(x)dx, ϕ(x) :=

This is the case for example when E(X1) = 0 and E(X12) =: σ2 ∈ (0,∞) with an := σ√n, by the Central Limit Theorem.

We recall that, by the standard theory of stability [10, §IX.8 &amp; §XVII.5], for equation

- (1.1) to hold it is necessary and suﬃcient that E(X1) = 0, that the truncated variance V (t) := E(X12 1(|X1|≤t)) be slowly varying at ∞ (that is V (ct)/V (t) → 1 as t → ∞ for every c &gt; 0) and that the sequence an satisfy the condition a2n ∼ nV (an) as n → ∞.


For the moment we assume that the law of X1 is nonlattice, that is not supported in (b+cZ) for any b ∈ R,c &gt; 0. Then a local reﬁnement of (1.1) is provided by Stone’s Local Limit Theorem [16, 17], that in our notations reads as (cf. [2, §8.4])

an P Sn ∈ [x,x + h) = hϕ(x/an) + o(1) (n → ∞), (1.2) uniformly for x ∈ R and h in compact sets in R+.

In this paper we consider the asymptotic behavior of the random walk {Sn} conditioned to stay positive. More precisely, let Cn := (S1 &gt; 0,... ,Sn &gt; 0) and let Sn+ denote the

2000 Mathematics Subject Classiﬁcation. 60G50, 60F05, 60K05. Key words and phrases. Local Limit Theorem, Random Walks, Renewal Theory, Fluctuation Theory.

1

random variable Sn under the conditional probability P(·|Cn): if (1.1) holds then one has an analogous weak convergence result for Sn+/an, namely

Sn+/an ⇒ ϕ+(x)dx, ϕ+(x) := xe−x2/2 1(x≥0) . (1.3) This is an immediate consequence of the fact [13, 3, 6] that, whenever (1.1) holds, the whole process {S⌊nt⌋/an}t∈[0,1] under P(·|Cn) converges weakly as n → ∞ to the standard Brownian meander process {Bt+}t∈[0,1], and ϕ+(x)dx is the law of B1+, cf. [15].

Our main result is an analogue of Stone’s LLT for the weak convergence (1.3).

- Theorem 1. If X1 is nonlattice and (1.1) holds, then an P Sn ∈ [x,x + h) Cn = hϕ+(x/an) + o(1) (n → ∞), (1.4)

uniformly for x ∈ R and h in compact sets in R+.

The main diﬃculty with respect to the classical case is given by the fact that under the conditional probability P(·|Cn) the increments of the walk {Xk} are no longer independent. This is a major point in that the standard proof of Stone’s LLT relies heavily on characteristic functions methods. As a matter of fact, we make no use of characteristic functions: our methods are rather of combinatorial nature, and we make an essential use of the so–called Fluctuation Theory for random walks. The core of our proof consists in expressing the law of Sn under P(·|Cn) as a suitable mixture of the laws of {Sk}0≤k≤n under the unconditioned measure P, to which Stone’s LLT can be applied. Thus our “Positive LLT” is in a sense directly derived from Stone’s LLT.

We point out that our methods may in principle be applied to the case when the random walk is attracted to a generic stable law (the analogue of (1.3) in this case is also provided by [6]), so that it should be possible to obtain an equivalent of Theorem 1 in this general setting.

1.2. The lattice case. Let us consider now the lattice case: we assume that X1 is supported in (b + cZ), for the least such c. In this case the local version of (1.1) is given by Gnedenko’s Local Limit Theorem [2, §8.4], which says that

an c

P Sn = bn + cx = ϕ (bn + cx)/an + o(1) (n → ∞), (1.5) uniformly for x ∈ Z.

We can derive the local version of (1.3) also in this setting.

- Theorem 2. If X1 is lattice with span 1 and (1.1) holds, then


an c

P Sn = bn + cx Cn = ϕ+ (bn + cx)/an + o(1) (n → ∞), uniformly for x ∈ Z.

The proof is omitted since it can be recovered from the proof of Theorem 1 with only slight modiﬁcations (some steps are even simpler).

- 1.3. The density case. When the law of X1 is absolutely continuous with respect to Lebesgue measure and (1.1) holds, one may ask whether the density of Sn/an converges to ϕ(x) in some pointwise sense. However, it is easy to build examples [11, §46] satisfying

- (1.1), such that for every n the density of Sn/an is unbounded in any neighborhood of 0: therefore without some extra–assumption one cannot hope for convergence to hold at each point. Nevertheless, if one looks for the uniform convergence of the density, then there is a simple condition which turns out to be necessary and suﬃcient.


Assumption 1. The law of X1 is absolutely continuous, and for some k ∈ N the density fk(x) of Sk is essentially bounded: fk(x) ∈ L∞(R,dx).

It is easy to see that if this assumption holds, then for large n the density fn(x) admits a bounded and continuous version. A proof that Assumption 1 yields the uniform convergence of the (continuous versions of the) density of Sn/an towards ϕ(x), namely

sup

x∈R

anfn(anx) − ϕ(x) → 0 (n → ∞),

can be found in [11, §46]. On the other side, the necessity of Assumption 1 for the above convergence to hold is evident.

We can derive a completely analogous result for Sn+.

- Theorem 3. Assume that X1 satisﬁes Assumption 1, and that (1.1) holds. Then:


- (1) Sn+ has an absolutely continuous law, whose density fn+(x) is bounded and continuous (except at x = 0) for large n;
- (2) the (continuous version of the) density of Sn+/an converges uniformly to ϕ+(x):


sup

x∈R

anfn+(anx) − ϕ+(x) → 0 (n → ∞). This Theorem can be proved following very closely the proof of Theorem 1: in fact

equation (3.1) in Section 3 provides an explicit expression for fn+(x), that can be shown to converge to ϕ+(x) with the very same arguments given in Section 4.

- 1.4. Asymptotic behavior of the ladder renewal measure. As a by–product of the Local Limit Theorems described above, we have a result on the asymptotic behavior of the renewal measure of the ladder variables process. For simplicity we take the arithmetic


setting, assuming that X1 is supported by Z and it is aperiodic, but everything works similarly in the general lattice and nonlattice cases. The renewal mass function u(n,x) of the ladder variables process is deﬁned for n ∈ N, x ∈ Z by

∞

P Tr = n,Hr = x = P n is a ladder epoch,Sn = x , (1.6)

u(n,x) :=

r=0

where {(Tk,Hk)} is the (strict, ascending) ladder variables process associated to the random walk (the deﬁnitions are given in Section 2). Generalizing some earlier result of [14],

in [1] it has been shown that, for {xn} such that xn/an → 0, u(n,xn) ∼

1 n

1 √2π nan

P Sn = xn U(xn − 1) (n → ∞), (1.7)

U(xn − 1) ∼

where U(x) := ∞r=0 P(Hr ≤ x) is the distribution function of the renewal measure associated to the ladder heights process (as a matter of fact, the proof of (1.7) given in [1]

is carried out under the assumption that E(X12) &lt; ∞, but it can be easily extended to the general case).

With the methods of the present paper we are able to show that the same relation is valid for x = O(an), with no further restriction on X1 other than the validity of (1.1).

- Theorem 4. Let X1 be arithmetic with span 1 and such that equation (1.1) holds. Then for x ∈ Z


1 n

P Sn = x U(x − 1) 1 + o(1) (n → ∞), (1.8) uniformly for x/an ∈ [ε,1/ε], for every ﬁxed ε &gt; 0.

u(n,x) =

The proof of this theorem is a direct consequence of Theorem 2: the details are worked out in Section 2.5.

Notice that in the r.h.s. of (1.8) we could as well write U(x) instead of U(x − 1), since x → ∞ as n → ∞. Also observe that putting together equation (1.7) with Theorem 4 one has the stronger result that equation (1.8) holds uniformly for x/an ∈ [0,K], for every ﬁxed K &gt; 0.

We point out that Theorem 4 has been obtained also in [4], where the authors study random walks conditioned to stay positive in a diﬀerent sense.

- 1.5. Outline of the paper. The exposition is organized as follows: in Section 2 we recall some basic facts on Fluctuation Theory and stable laws, and we set the relative notation; we also give the proof of Theorem 4. The rest of the paper is devoted to the proof of Theorem 1, which has been split in two parts. The ﬁrst one, in Section 3, contains the core of the proof: using Fluctuation Theory we obtain an alternative expression for the


law of Sn+, see equation (3.1), and we prove a crucial weak convergence result connected to the renewal measure of the ladder variables process. Then in Section 4 we apply these preliminary results, together with Stone’s LLT, to complete the proof. Finally, some minor points have been deferred to the appendix.

2. Fluctuation Theory and some applications

In this section we are going to recall some basic facts about Fluctuation Theory for random walks, especially in connection with the theory of stable laws, and to derive some preliminary results. Standard references on the subject are [10] and [2].

- 2.1. Regular variation. A positive sequence dn is said to be regularly varying of index α ∈ R (we denote this by dn ∈ Rα) if dn ∼ Ln nα as n → ∞, where Ln is slowly varying at ∞ in that L⌊tn⌋/Ln → 1 as n → ∞, for every t &gt; 0. If dn ∈ Rα with α = 0, up to asymptotic equivalence we can (and will) always assume [2, Th.1.5.3] that dn = d(n), with d(·) a continuous, strictly monotone function, whose inverse will be denoted by d−1(·). Observe that if dn ∈ Rα then d−1(n) ∈ R1/α and 1/dn ∈ R−α.


Let us recall two basic facts on regularly varying sequences that will be used a number of times in the sequel. The ﬁrst one is a uniform convergence property [2, Th.1.2.1]: if dn ∈ Rα, then

d⌊tn⌋ = tα dn 1 + o(1) (n → ∞), (2.1) uniformly for t ∈ [ε,1/ε], for every ﬁxed ε &gt; 0. The second basic fact [2, Prop.1.5.8] is that if dn ∈ Rα with α &gt; −1, then

n

ndn α + 1

(n → ∞). (2.2)

dk ∼

k=1

- 2.2. Ladder variables and stability. The ﬁrst (strict ascending) ladder epoch T1 of a random walk Sn = X1 +...+Xn is the ﬁrst time the random walk enters the positive half line, and the corresponding ladder height H1 is the position of the walk at that time:


T1 := inf{n &gt; 0 : Sn &gt; 0} H1 := ST1 . Iterating these deﬁnitions one gets the following ladder variables: more precisely, for k &gt; 1 one deﬁnes inductively

Tk := inf{n &gt; Tk−1 : Sn &gt; Hk−1} Hk := STk , and for convenience we put (T0,H0) := (0,0). The weak ascending ladder variables are deﬁned in a similar way, just replacing &gt; by ≥ in the relations (Sn &gt; 0) and (Sn &gt; Hk−1) above. In the following we will rather consider the weak descending ladder variables (Tk,Hk), which are by deﬁnition the weak ascending ladder variables of the walk {−Sn}. Observe that, by the strong Markov property, both {(Tk,Hk)}k and {(Tk,Hk)}k are bidimensional renewal processes, that is random walks on R2 with step law supported in the ﬁrst quadrant.

It is known that X1 is in the domain of attraction (without centering) of a stable law if and only if (T1,H1) lies in a bivariate domain of attraction, cf. [12, 7, 8]. This fact will play a fundamental role in our derivation: let us specialize it to our setting. By hypothesis X1 is attracted to the normal law, that is Sn/an ⇒ ϕ(x)dx, so that by the standard theory of stability an ∈ R1/2. We deﬁne two sequences bn, cn by

∞

ρm m

n √2

m

e−

bn cn := a(bn), (2.3)

=

log

m=1

where ρm := P(Sm &gt; 0): then bn ∈ R2, cn ∈ R1 and we have the weak convergence

e−1/2x √2π x3/2

Hn cn ⇒ Z , P Z ∈ (dx, dy) =

Tn bn

,

1(x≥0) dx · δ1(dy), (2.4) where δ1(dy) denotes the Dirac measure at y = 1.

Thus the ﬁrst ladder epoch T1 is attracted to the positive stable law of index 1/2, as for the simple random walk case:

e−1/2x √2π x3/2

Tn bn ⇒ Y, P Y ∈ dx =

1(x≥0) dx,

while for {Hk} one has a generalized law of large numbers, with norming sequence cn: Hn/cn ⇒ 1 (that is H1 is relatively stable, cf. [2, §8.8]).

We stress that we choose the sequence an to be increasing, and by (2.3) bn and cn are increasing too. We also recall that the norming sequence bn is sharply linked to the probability tail of the random variable T1, by the relation

1 n

2 π

. (2.5)

P T1 &gt; bn ∼

In fact, this condition is necessary and suﬃcient in order that a sequence bn be such that Tn/bn ⇒ Y , cf. [10, §XIII.6].

Remark 1. It has already been noticed that when the step X1 has ﬁnite (nonzero) variance and zero mean,

E X1 = 0 E X12 =: σ2 ∈ (0,∞),

by the Central Limit Theorem one can take an = σ√n in order that equation (1.1) holds. In other words, X1 is in the normal domain of attraction of the normal law. In this case the ﬁrst ladder height H1 is integrable [5] and the behavior of the tail of T1 is given by

1 √n

2E(H1) σ√2π

P T1 &gt; n ∼

(n → ∞),

cf. [10, Th.1 in §XII.7 &amp; Th.1 in §XVIII.5]. This means that also T1 and H1 belong to the normal domain of attraction of their respective limit law, and one can take

E(H1)2 σ2

n2 cn = E(H1)n

bn =

in order that (2.4) holds (we have used the law of large numbers for H1 and relation (2.5) for T1).

- 2.3. An asymptotic result. As an application of the results exposed so far, we derive

the asymptotic behavior of P(Cn) as n → ∞, which will be needed in the sequel. The connection with Fluctuation Theory is given by the fact that

Cn := S1 &gt; 0,... ,Sn &gt; 0 = T1 &gt; n . In analogy to what we have seen for T1, the fact that the random walk is attracted to the normal law implies that T1 lies in the domain of attraction of the positive stable law of index 1/2. Therefore P(Cn) ∈ R−1/2, and denoting by ψ(t) := E(exp(−tT1)) the Laplace transform of T1, by standard Tauberian theorems [10, Ex.(c) in §XIII.5] we have that

P(Cn) ∼

1 √π

1 − ψ(1/n) (n → ∞). Now, for ψ(t) we have the following explicit expression [10, Th.1 in §XII.7]: −log(1 − ψ(t)) =

∞

m=1

ρm m

e−mt = −log(1 − e−t) −

∞

m=1

ρm m

e−mt ,

where ρm := P(Sm ≤ 0). A look to (2.3) then yields the desired asymptotic behavior: P(Cn) ∼

1 √2π

b−1(n) n

(n → ∞). (2.6)

- 2.4. Two combinatorial identities. The power of Fluctuation Theory for the study of random walks is linked to some fundamental identities. The most famous one is the so-called Duality Lemma [10, §XII] which can be expressed as


P n is a ladder epoch,Sn ∈ dx = P Cn,Sn ∈ dx , (2.7)

where by (n is a ladder epoch) we mean of course the disjoint union ∪k≥0(Tk = n), and by P(A,Z ∈ dx) we denote the ﬁnite measure B  → P(A,Z ∈ B). A second important identity, recently discovered by Alili and Doney [1], will play a fundamental role for us:

k n

P Hk−1 &lt; Sn ≤ Hk,Sn ∈ dx . (2.8)

P Tk = n,Hk ∈ dx =

We point out that both the above identities are of purely combinatorial nature, in the sense that they can be proved by relating the events on the two sides with suitable one to one, measure preserving transformations on the sample paths space.

- 2.5. Proof of Theorem 4. We recall that by hypothesis ε is a ﬁxed positive number. We start from the deﬁnition (1.6) of u(n,x): applying the Duality Lemma (2.7) we get


u(n,x) = P Cn,Sn = x = P Cn P Sn = x Cn . (2.9) Observe that

ϕ+(z) &gt; 0 inf

inf

ϕ(z) &gt; 0,

z∈[ε,1/ε]

z∈[ε,1/ε]

which implies that both Theorem 2 and Gnedenko’s LLT (1.5) hold also in a ratio sense, namely

1 an

ϕ+(x/an) 1 + o(1) (n → ∞)

P Sn = x Cn =

1 an

P Sn = x =

ϕ(x/an) 1 + o(1) (n → ∞), uniformly for x/an ∈ [ε,1/ε]. Since ϕ+(z) = √2π z ϕ(z) for z &gt; 0, it follows that P Sn = x Cn =

√

x an

2π

P Sn = x 1 + o(1) (n → ∞), (2.10) uniformly for x/an ∈ [ε,1/ε].

The asymptotic behavior of P(Cn) is given by (2.6), and comparing equation (1.8) with

- (2.10) and (2.9) we are left with proving that

U(x) = x

b−1(n) a(n)

1 + o(1) (n → ∞),

uniformly for x/an ∈ [ε,1/ε]. We recall that U(x) is the distribution function of the renewal measure associated to the ladder height process {Hk}, which is relatively stable, since Hn/cn ⇒ 1 as n → ∞. Then Theorem 8.8.1 in [2] gives that U(x) ∼ c−1(x) as x → ∞, hence it rests to show that

x c−1(x)

b−1(n) a(n) → 1 (n → ∞), uniformly for x/an ∈ [ε,1/ε], or equivalently, setting x = z an, that z b−1(n) c−1(z a(n)) → 1 (n → ∞), uniformly for z ∈ [ε,1/ε]. However, as c−1(·) ∈ R1, by (2.1) we have that

c−1(z a(n)) ∼ z c−1(a(n)) (n → ∞), uniformly for z ∈ [ε,1/ε], and the proof is completed observing that c−1(a(n)) = b−1(n), by the deﬁnition (2.3) of cn.

3. Proof of Theorem 1: first part

- 3.1. A fundamental expression. We are going to use Fluctuation Theory to express the law of Sn+ in a more useful way. For x &gt; 0 and n &gt; 1 we have


nP Cn, Sn ∈ dx (2.7)= nP n is a ladder epoch, Sn ∈ dx

∞

∞

nP Tr = n, Sn ∈ dx (2.8)=

r P Hr−1 &lt; x ≤ Hr, Sn ∈ dx ,

=

r=1

r=1

where we have used both the combinatorial identities (2.7), (2.8). With a simple manipulation we get

∞

∞

r−1

r P Hr−1 &lt; x ≤ Hr, Sn ∈ dx =

P Hr−1 &lt; x ≤ Hr, Sn ∈ dx

r=1

r=1

k=0

∞

∞

∞

P Hk &lt; x, Sn ∈ dx ,

P Hr−1 &lt; x ≤ Hr, Sn ∈ dx =

=

k=0

r=k+1

k=0

and using the Markov property

n−1

P Tk = m, Hk ∈ dz P Sn−m ∈ dx − z .

P Hk &lt; x, Sn ∈ dx =

m=0 [0,x)

In conclusion we obtain the following relation (which is essentially the same as equation (10) in [1]):

P Sn/an ∈ dx Cn

∞

n−1

1 nP(Cn)

=

P Tk = m, Hk ∈ dz P Sn−m ∈ andx − z

m=0 [0,anx)

k=0

b−1(n) nP(Cn) [0,1)×[0,x)

S⌊n(1−α)⌋

=

dµn(α,β) P

an ∈ dx − β , (3.1) where µn is the ﬁnite measure on [0,1) × [0,∞) deﬁned by

∞

Hk an ∈ A , (3.2)

Tk n

1 b−1(n)

,

µn(A) :=

P

k=0

for n ∈ N and for any Borel set A ⊆ [0,1)×[0,∞). Notice that µn is nothing but a suitable rescaling of the renewal measure associated to the ladder variables process. Also observe

that the sum deﬁning µn can be stopped at k = n − 1, since by deﬁnition Tk ≥ k for every k; hence µn is indeed a ﬁnite measure.

Before proceeding, we would like to stress the importance of equation (3.1), which is in a sense the core of our proof. The reason is that in the r.h.s. the conditioning on Cn has disappeared: we are left with a mixture, governed by the measure µn, of the laws of {S⌊n(1−α)⌋}α∈[0,1) without conditioning, and the asymptotic behavior of these laws can be controlled with Stone’s Local Limit Theorem (1.2) (if we exclude the values of α close to 1).

In the following subsection we study the asymptotic behavior of the sequence of measures {µn}, and in the next section we put together these preliminary results to conclude the proof of Theorem 1.

- 3.2. A weak convergence result. We are going to show that as n → ∞ the sequence of measure {µn} converges weakly to the ﬁnite measure µ deﬁned by


β √2π α3/2

e−β2/2α , (3.3)

dαdβ

µ(A) :=

A

for any Borel set A ⊆ [0,1)×[0,∞) (it is easy to check that µ is really a ﬁnite measure, see below). Since we are not dealing with probability measures, we must be most precise: we mean weak convergence with respect to the class Cb of bounded and continuous functions

on R2: µn ⇒ µ iﬀ hdµn → hdµ for every h ∈ Cb. If we introduce the distribution functions Fn, F of the measures µn, µ:

Fn(a,b) := µn [0,a] × [0,b] F(a,b) := µ [0,a] × [0,b] ,

then proving that µn ⇒ µ as n → ∞ is equivalent to showing that Fn(a,b) → F(a,b) for every (a,b) ∈ [0,1]×[0,∞] (notice that ∞ is included, because the total mass of µn is not ﬁxed).

Proposition 5. The sequence of measures {µn} converges weakly to the measure µ. Proof. We start checking the convergence of the total mass:

1 b−1(n)

Fn(1,∞) =

∞

1 b−1(n)

G(n),

P Tk ≤ n =:

k=0

where G(n) is the distribution function of the renewal measure associated to the ladder epochs process {Tk}. There is a sharp link between the asymptotic behavior as n → ∞ of G(n) and that of P(T1 &gt; n), given by [10, Lem. in §XIV.3]:

1 P(T1 &gt; n)

2 π

(n → ∞). (3.4) Since from relation (2.5) we have that

G(n) ∼

P T1 &gt; n ∼

1 b−1(n)

2 π

(n → ∞),

it follows that Fn(1,∞) → 2/π as n → ∞. On the other hand, the check that F(1,∞) = 2/π is immediate:

1 √2π

F(1,∞) =

1

1 α3/2

dα

0

∞

1 √2π

dβ β e−β2/2α =

0

1

1 √α

=

dα

0

2 π

.

Since the total mass converges, we claim that it suﬃces to show that liminf

µn (a1,a2] × (b1,b2] ≥ µ (a1,a2] × (b1,b2] (3.5)

n→∞

for all 0 &lt; a1 &lt; a2 &lt; 1, 0 &lt; b1 &lt; b2 &lt; ∞, and weak convergence will be proved. The (simple) proof of this claim can be found in Appendix A.

Directly from the deﬁnition of µn we have

∞

1 b−1(n)

µn (a1,a2] × (b1,b2] =

P

k=0

Hk an ∈ (b1,b2] .

Tk n ∈ (a1,a2],

We simply restrict the sum to the set of k such that k/b−1(n) ∈ (b1 + ε,b2 − ε], ε being a small ﬁxed positive number, getting

µn (a1,a2] × (b1,b2] ≥

1 b−1(n)

ξn(s), (3.6)

s∈b−1Z(n)∩(b1+ε,b2−ε]

where

ξn(s) := P

T⌊sb−1(n)⌋ n ∈ (a1,a2],

H⌊sb−1(n)⌋ an ∈ (b1,b2] .

By the deﬁnition (2.3) of cn, we have that an = c(b−1(n)): then, using the weak convergence

- (2.4) and the uniform convergence property of regularly varying sequences (2.1), it is not diﬃcult to check that


a2 s2

a1 s2

,

=: ξ(s) (n → ∞), uniformly for s ∈ (b1 + ε,b2 − ε].

ξn(s) → P Y ∈

Observe that the term in the r.h.s. of (3.6) is a Riemann sum of the function ξn(s) over the bounded interval (b1 +ε,b2 −ε]. Since the sequence of functions {ξn(s)} is clearly equibounded and converges uniformly to ξ(s), it is immediate to check that the r.h.s. of (3.6) does converge to the integral of ξ(s) over (b1 + ε,b2 − ε]. Therefore

b2−ε

a1 s2

a2 s2

ds P Y ∈

µn (a1,a2] × (b1,b2] ≥

,

liminf

n→∞

b1+ε

a2/s2

se−s2/2t √2π t3/2

a2

b2−ε

b2−ε

e−1/2z √2π z3/2

dt

ds

=

ds

dz

=

a1/s2

a1

b1+ε

b1+ε

= µ (a1,a2] × (b1 + ε,b2 − ε] , and letting ε → 0 relation (3.5) follows.

4. Proof of Theorem 1: second part

- 4.1. General strategy. Now we are ready to put together the results obtained in the last


section. We start by rephrasing relation (1.4), which is our ﬁnal goal, in terms of Sn/an, a form that is more convenient for our purposes: we have to prove that

∀K &gt; 0 limsup

an sup

n→∞

x∈R+, h≤K/an

P Sn/an ∈ x + Ih Cn − hϕ+(x) = 0, (4.1)

where Ih := [0,h), and x + Ih := [x,x + h).

Altough the idea behind the proof is quite simple, our arguments depend on an approximation parameter ε and there are a number of somewhat technical points. In order to keep the exposition as transparent as possible, it is convenient to introduce the following notation: given two real functions f(n,x,h,ε) and g(n,x,h,ε) of the variables n ∈ N, x ∈ R+, h ∈ R+ and ε ∈ (0,1), we say that f ∼⋆ g if and only if

an sup

∀K &gt; 0 limsup

limsup

n→∞

ε→0

x∈R+, h≤K/an

f(n,x,h,ε) − g(n,x,h,ε) = 0.

With this terminology we can reformulate (4.1) as

P Sn/an ∈ x + Ih Cn ∼ ⋆ h ϕ+(x). (4.2) To obtain a more explicit expression of the l.h.s. of (4.2), we resort to equation (3.1):

with an easy integration we get P Sn/an ∈ x + Ih Cn =

b−1(n) nP(Cn) Dx+h

dµn(α,β) Gx,hn (α,β), (4.3)

1

where we have introduced the notation Dab := [0,a) × [0,b), and Gx,hn (α,β) := P

S⌊n(1−α)⌋ an ∈ (x − β) + Ih ∩ [0,∞) . (4.4)

In order to determine the asymptotic behavior of the r.h.s. of (4.3), we recall that:

- from (2.6) we have b−1(n) nP(Cn) →

√

2π ;

- from Proposition 5 we have that µn ⇒ µ;
- from Stone’s LLT (1.2) it follows that, for large n, Gx,hn (α,β) is close to


1 √1 − α

x − β √1 − α

Gx,h(α,β) := h

ϕ

, (4.5)

√1 − α an as n → ∞, by (2.1). In fact, the rest of this section is devoted to showing that

where we have used that an(1−α) ∼

√

P Sn/an ∈ x + Ih Cn ∼ ⋆

dµ(α,β) Gx,h(α,β). (4.6)

2π

D1x

It may not be a priori obvious whether this coincides with our goal (4.2), that is whether ϕ+(x) =

√

1 √1 − α

x − β √1 − α

dµ(α,β)

2π

. (4.7)

ϕ

D1x

Indeed this relation holds true: in fact (4.6) implies the weak convergence of Sn/an under P(·|Cn) towards a limiting law with the r.h.s. of (4.7) as density, and we already know from (1.3) that Sn/an under P(·|Cn) converges weakly to ϕ+(x)dx. Anyway, a more direct veriﬁcation of (4.7) is also given in Appendix B.

Thus we are left with proving (4.6), or equivalently

dµn(α,β) Gx,hn (α,β) ∼⋆

dµ(α,β) Gx,h(α,β).

D1x+h

D1x

Since ∼⋆ is an equivalence relation, this will be done through a sequence of intermediate equivalences:

dµn Gx,hn ∼⋆ ... ∼⋆ ... ∼⋆ ... ∼⋆

dµ Gx,h ,

D1x+h

D1x

and for ease of exposition the proof has been accordingly split in four steps. The idea is quite simple: we ﬁrst restrict the domain from D1x+h to D1x−ε (steps 1–2), then we will be able to apply Stone’s LLT and Proposition 5 to pass from ( Gx,hn ,µn) to (Gx,h,µ) (step 3), and ﬁnally we come back to the domain D1x (step 4).

Before proceeding, we deﬁne a slight variant Gx,hn of Gx,hn : Gx,hn (α,β) := P

S⌊n(1−α)⌋

an ∈ (x − β) + Ih (4.8) (notice that we have simply removed the set [0,∞), see (4.4)) and we establish a preliminary lemma.

Lemma 6. For every K &gt; 0 there exists a positive constant C = C(K) such that Gx,hn (α,β) ≤

C

a⌊(1−α)n⌋ ∀n ∈ N, ∀x,β ∈ R, ∀α ∈ [0,1), ∀h ≤ K/an , and the same relation holds also for Gx,hn (α,β).

Proof. Since by deﬁnition Gx,hn (α,β) ≤ Gx,hn (α,β), it suﬃces to prove the relation for Gx,hn . However, this is a simple consequence of Stone’s LLT (1.2), that we can rewrite in terms of Sn/an as

al sup

∀K &gt; 0 limsup

y∈R, h′≤K/al

l→∞

P Sl/al ∈ y + Ih′ − h′ ϕ(y) = 0. (4.9)

In fact from this relation, using the triangle inequality and the fact that supx∈R |ϕ(x)| &lt; ∞, it follows easily that for every K &gt; 0

al P Sl/al ∈ y + Ih′ ≤ C ∀l ∈ N, ∀y ∈ R, ∀h′ ≤ K/al , (4.10)

for some positive constant C = C(K). Now it suﬃces to observe that Gx,hn can be written as

S⌊n(1−α)⌋ a⌊n(1−α)⌋ ∈

an a⌊n(1−α)⌋

Gx,hn (α,β) = P

(x − β) + I han

, (4.11) so that we can apply (4.10) with l = ⌊n(1 − α)⌋ and analogous substitutions.

a⌊n(1−α)⌋

- 4.2. First step. In the ﬁrst intermediate equivalence we pass from the domain D1x+h to D1x−+εh, that is we are going to show that


dµn Gx,hn ∼⋆

dµn Gx,hn . This means by deﬁnition that for every K &gt; 0

D1x−+εh

D1x+h

Rnε = 0, (4.12) where Rnε := sup{x∈R+, h≤K/an} rnε(x,h) and

limsup

limsup

n→∞

ε→0

dµn(α,β) Gx,hn (α,β). Applying Lemma 6 and enlarging the domain of integration, we get Rnε ≤ Can

rnε(x,h) := an

[1−ε,1)×[0,x+h)

1 a⌊(1−α)n⌋

dµn(α,β)

[1−ε,1)×[0,∞)

∞

n−1

1 an−m

1 b−1(n)

P Tk = m

= Can

k=0

m=⌊(1−ε)n⌋

n−1

an b−1(n)

u(m) an−m

= C

,

m=⌊(1−ε)n⌋

(4.13)

where in the second line we have applied the deﬁnition (3.2) of µn, and in the third line we have introduced u(m) := ∞k=0 P(Tk = m), which is the mass function of the renewal measure associated to the ladder epochs process {Tk}. In the proof of Proposition 5 we have encountered the asymptotic behavior of the distribution function G(n) := nm=1 u(m), see (3.4). The corresponding local asymptotic behavior for u(m) follows since the sequence u(m) is decreasing in m (this is a simple consequence of the Duality Lemma (2.7), see also [9, Th.4]): hence

1 π

u(m) ∼

b−1(m) m

1 mP(T1 &gt; m) ∼

1 √2π

(m → ∞),

having used (2.5). It follows that u(m) ≤ C1 b−1(m)/m for every m, for some positive constant C1. Recalling that b−1(·) is increasing, from (4.13) we get

n−1

b−1(m) man−m

an b−1(n)

Rnε ≤ CC1

m=⌊(1−ε)n⌋

⌊εn⌋

an a⌊εn⌋

1 ak ≤ CC1C2

ε 1 − ε

an ⌊(1 − ε)n⌋

,

≤ CC1

k=1

for some positive constant C2: in the last inequality we have used (2.2), since an ∈ R1/2. Now from (2.1) we have that an/a⌊εn⌋ → 1/√ε as n → ∞, hence

√ε 1 − ε

Rnε ≤ C

,

limsup

n→∞

with C := CC1C2, and (4.12) follows.

- 4.3. Second step. Now we show that we can restrict the domain from D1x−+εh to D1x−ε:


dµn Gx,hn ∼⋆

D1x−+εh

dµn Gx,hn =

D1x−ε

dµn Gx,hn ,

D1x−ε

where the equality simply follows from the fact that by deﬁnition (see (4.4) and (4.8))

Gx,hn (α,β) = Gx,hn (α,β) for β ≤ x. We have to show that for every K &gt; 0

Qεn = 0, (4.14)

limsup

limsup

n→∞

ε→0

where Qεn := sup{x∈R+, h≤K/an} qnε(x,h) and qnε(x,h) := an

dµn(α,β) Gx,hn (α,β).

[0,1−ε)×[x,x+h)

From Lemma 6 and from the fact that an is increasing we easily get qnε(x,h) ≤ C

an a⌊εn⌋

µn [0,1 − ε) × [x,x + h) .

As an ∈ R1/2, we have an/a⌊εn⌋ → 1/√ε as n → ∞ by (2.1), hence for ﬁxed ε &gt; 0 we can ﬁnd a positive constant C1 = C1(ε) such that for all n ∈ N

qnε(x,h) ≤ CC1 µn [0,1 − ε) × [x,x + h) .

However the term in the r.h.s. can be easily estimated: using the deﬁnition (3.2) of µn, for h ≤ K/an we get

∞

1 b−1(n)

µn [0,1 − ε) × [x,x + h) =

P Tk &lt; (1 − ε)n, Hk ∈ [anx,anx + anh)

k=0

∞

1 b−1(n)

1 b−1(n)

P Hk ∈ [anx,anx + K) ≤

sup

U [z,z + K) ,

≤

z∈R+

k=0

where U(dx) := ∞k=0 P(Hk ∈ dx) is the renewal measure associated to the ladder heights process {Hk}, that we have already encountered in the proof of Theorem 4. Notice that

∀K &gt; 0 sup

U [z,z + K) =: C2 &lt; ∞,

z∈R+

which holds whenever {Hk} is a transient random walk, cf. [10, Th.1 in §VI.10]. Thus for every ﬁxed ε &gt; 0

1

Qεn = sup

qnε(x,h) ≤ CC1C2

b−1(n) → 0 (n → ∞), and (4.14) follows.

x∈R+, h≤K/an

- 4.4. Third step. This is the central step: we prove that


that is for every K &gt; 0

dµn Gx,hn ∼⋆

D1x−ε

dµ Gx,h ,

D1x−ε

limsup

limsup

sup

an

n→∞

ε→0

x∈R+, h≤K/an

By the triangle inequality

dµn Gx,hn −

D1x−ε

dµGx,h = 0. (4.15)

D1x−ε

an

dµn Gx,hn −

D1x−ε

dµGx,h

D1x−ε

≤ an

dµn Gx,hn − Gx,h + an

D1x−ε

dµn Gx,h −

D1x−ε

and we study separately the two terms in the r.h.s. above. First term. With a rough estimate we have

dµGx,h ,

D1x−ε

(4.16)

dµn Gx,hn − Gx,h

an

D1x−ε

(4.17)

an Gx,hn (α,β) − Gx,h(α,β) ,

µn D1∞ sup

≤ sup

(α,β)∈D1∞−ε

n∈N

and notice the prefactor in the r.h.s. is bounded since µn(D1∞) → µ(D1∞). For the remaining term, we use the triangle inequality and the deﬁnition (4.5) of Gx,h, getting

an Gx,hn (α,β) − Gx,h(α,β) ≤

an a⌊(1−α)n⌋

an (x − β) a⌊(1−α)n⌋

han a⌊(1−α)n⌋

a⌊(1−α)n⌋ Gx,hn (α,β) −

ϕ

(4.18)

an (x − β) a⌊(1−α)n⌋ −

1 √1 − α

x − β √1 − α

an a⌊(1−α)n⌋

ϕ

ϕ

+ (han)

.

Let us look at the ﬁrst term in the r.h.s. above: by the by the uniform convergence property of regularly varying sequences (2.1) we have

sup

α∈(0,1−ε)

1 √1 − α → 0 (n → ∞), (4.19)

an a⌊(1−α)n⌋ −

hence the prefactor is uniformly bounded. For the remaining part, from the expression (4.11) for Gx,hn it is clear that one can apply Stone’s LLT, see (4.9), yielding

an (x − β)

han a⌊(1−α)n⌋

a⌊(1−α)n⌋ Gx,hn (α,β) −

a⌊(1−α)n⌋ → 0 as n → ∞.

ϕ

sup

(α,β)∈D1∞−ε, x∈R+, h≤K/an

For the second term in the r.h.s. of (4.18), notice that the prefactor (han) gives no problem since h ≤ K/an in our limit. On the other hand, it is easily seen that the absolute value is vanishing as n → ∞, uniformly for (α,β) ∈ D1∞−ε and for x ∈ R+: this is thanks to relation (4.19) and to the fact that the function ϕ(x) is uniformly continuous. Coming back to equation (4.17), we have shown that

limsup

sup

an

n→∞

x∈R+, h≤K/an

dµn Gx,hn − Gx,h = 0. (4.20)

D1x−ε

Second term. Using the deﬁnition (4.5) of Gx,h, the second term in the r.h.s. of equation (4.16) can be written as

an

dµn Gx,h −

D1x−ε

dµGx,h

D1x−ε

(4.21)

= (han)

dµn Ψ(α,x − β) −

D1∞−ε

dµΨ(α,x − β)

D1∞−ε

where we have introduced the shorthand Ψ(s,t) :=

1 √1 − s

t √1 − s

1(t≥0) .

ϕ

As usual, for us (han) ≤ K and we can thus concentrate on the absolute value in the r.h.s. of (4.21). Observe that, for ﬁxed x ≥ 0, the function (α,β)  → Ψ(α,x − β) on the domain D1∞−ε is bounded, and continuous except on the line β = x: since µn ⇒ µ, it follows that for ﬁxed x the r.h.s. of (4.21) is vanishing as n → ∞. However, we would like the convergence to be uniform in x ∈ R+: this stronger result holds true too, as one can verify by approximating Ψ with a sequence of uniformly continuous functions (the details are carried out in Appendix C). The net result is

limsup

sup

an

n→∞

x∈R+, h≤K/an

dµn Gx,h −

D1x−ε

dµGx,h = 0. (4.22)

D1x−ε

Putting together relations (4.16), (4.20) and (4.22) it is easily seen that (4.15) holds (even without taking the limit in ε), and the step is completed.

- 4.5. Fourth step. We ﬁnally show that


dµ Gx,h ∼⋆

D1x−ε

dµ Gx,h ,

D1x

that is, for every K &gt; 0 limsup

limsup

sup

an

n→∞

ε→0

x∈R+, h≤K/an

dµ(α,β)Gx,h(α,β) = 0. (4.23)

[1−ε,1)×[0,x)

This is very easy: observe that Gx,h(α,β) ≤

h √2π √1 − α

,

as one can check from the explicit expressions for Gx,h (4.5) and ϕ(x) (1.1). Hence

1 √1 − α

(han) √2π [1−ε,1)×[0,∞)

dµ(α,β)Gx,h(α,β) ≤

dµ(α,β)

,

an

[1−ε,1)×[0,x)

and (4.23) follows, because the function

(α,β)  → (1 − α)−1/2 ∈ L1 D1∞, dµ , as on can easily verify. This completes the proof of Theorem 1.

Appendix A. An elementary fact

We prove the claim stated in the proof of Proposition 5, in a slightly more general context. Namely, let µn, µ be ﬁnite measures on the domain D := [0,1) × [0,∞), with µ(∂D) = 0. Assume that µn(D) → µ(D) as n → ∞, and that

µn (a1,a2] × (b1,b2] ≥ µ (a1,a2] × (b1,b2] , (A.1) for all 0 &lt; a1 &lt; a2 &lt; 1, 0 &lt; b1 &lt; b2 &lt; ∞. What we are going to show is that

liminf

n→∞

µn (a1,a2] × (b1,b2] = µ (a1,a2] × (b1,b2] , (A.2) for all 0 &lt; a1 &lt; a2 &lt; 1, 0 &lt; b1 &lt; b2 &lt; ∞, and this implies that µn ⇒ µ.

∃ lim

n→∞

Suppose that (A.2) does not hold: then for some rectangle Q := (x1,x2] × (y1,y2] contained in the interior of D and for some ε &gt; 0 one has

limsup

µn(Q) ≥ µ(Q) + ε. (A.3)

n→∞

We introduce for η ∈ (0,1/2) the rectangle W := (η,1 − η] × (η,1/η]: by choosing η suﬃciently small we can assume that W ⊇ Q and that

µ(W) ≥ µ(D) − ε/2 (A.4)

(we recall that by hypothesis µ(∂D) = 0). The rectangle W can be easily written as a disjoint union

4

Qi ,

W = Q ∪

i=1

where the rectangles Qi (whose exact deﬁnition however is immaterial) are deﬁned by Q1 := (η,1 − η] × (η,y1] Q2 := (η,x1] × (y1,y2]

Q3 := (x2,1 − η] × (y1,y2] Q4 := (η,1 − η] × (y2,1/η]. Now, on the one hand we have

limsup

µn(W) ≤ limsup

µn(D) = µ(D),

n→∞

n→∞

but on the other hand limsup

µn(W) = limsup

µn Q ∪

n→∞

n→∞

4

Qi ≥ limsup

µn(Q) + liminf

µn

n→∞

n→∞

i=1

- (A.3) ≥ µ(Q) + ε +

4

i=1

liminf

n→∞

µn(Qi)

(A.1)

≥ µ(Q) + ε +

4

i=1

µ(Qi) = ε + µ(W)

- (A.4) ≥ µ(D) + ε/2,


which evidently is absurd, hence (A.2) holds true.

4

Qi

i=1

Appendix B. An integral

We are going to give a more direct proof of relation (4.7): substituting the explicit expressions for ϕ(x), ϕ+(x), µ given in equations (1.1), (1.3), (3.3) and performing an elementary change of variable, we can rewrite it as

1

1

x2 √2π

2

x2 2

w2

w z3/2(1 − z)1/2

z +(1−w)

e−

xe−x2/2 =

(1−z) . (B.1)

dz

dw

0

0

Altough it is possible to perform explicitly the integration in the r.h.s. above, it is easier to proceed in a diﬀerent way. Let {Bt} be a standard Brownian motion and let Ta := inf{t : Bt = a} be its ﬁrst passage time: then the law of Ta is given by

a √2π t3/2

e−a2/2t .

P Ta ∈ dt = g(a,t)dt, g(a,t) :=

By the strong Markov property, for x &gt; 0 and w ∈ (0,1) we have the equality in law Tx ∼ Twx + T(1−w)x , where we mean that Twx and T(1−w)x are independent. Therefore

1

dz g wx,z g (1 − w)x,1 − z , and integrating over w ∈ (0,1) we get

g(x,1) =

0

1

1

dz g wx,z g (1 − w)x,1 − z . (B.2) Now observe that relation (B.1) can be written as

dw

g(x,1) =

0

0

1

1

1 − z 1 − w

dz

dw

g(x,1) =

g wx,z g (1 − w)x,1 − z

0

0

1

1

z w

g wx,z g (1 − w)x,1 − z , and comparing with (B.2) we are left with showing that

dz

dw

=

0

0

1

1

z w

dz 1 −

dw

g wx,z g (1 − w)x,1 − z = 0 However, the l.h.s. above can be decomposed in

0

0

w

1

1

1

dz ... =: I1 + I2 , and with a change of variable one easily veriﬁes that I1 = −I2.

dw

dz ... +

dw

0

0

w

0

Appendix C. A uniformity result We are going to show that

dµn Ψ(α,x − β) −

limsup

sup

n→∞

x∈R+ D1∞−ε

dµΨ(α,x − β) = 0, (C.1)

D1∞−ε

where we recall that Dab := [0,a) × [0,b) and the function Ψ is deﬁned by Ψ(s,t) :=

1 √1 − s

t √1 − s

ϕ

1(t≥0) .

Let us consider the ﬁxed domain T := [0,1 − ε] × R. Here the function Ψ is bounded,

Ψ ∞,T = 1/√2πε, and continuous except on the line t = 0. We can easily build a family of approximations {Ψδ} of Ψ that are bounded and uniformly continuous on the whole T, setting for δ &gt; 0

 

Ψ(s,t) t ≥ 0 Ψ(s,0) · (1 + t/δ) t ∈ [−δ,0] 0 t ≤ −δ

Ψδ(s,t) :=

.



Notice that Ψδ ∞,T = Ψ ∞,T, and that for (s,t) ∈ T

Ψ(s,t) − Ψδ(s,t) ≤ Ψ ∞,T 1[−δ,0](t). (C.2) Let us introduce for short the notation Ψx(α,β) := Ψ(α,x−β), and analogously for Ψδ.

From the triangle inequality we get

dµn Ψx −

D1∞−ε

dµΨx ≤

D1∞−ε

dµn Ψx − Ψxδ

D1∞−ε

+

dµ Ψx − Ψxδ +

D1∞−ε

dµn Ψxδ −

D1∞−ε

dµΨxδ .

D1∞−ε

(C.3)

Using relation (C.2), the ﬁrst two terms in the r.h.s. above can be estimated by Ψ ∞,T µn [0,1 − ε] × [x,x + δ] + µ [0,1 − ε] × [x,x + δ] .

Since µ is an absolutely continuous and ﬁnite measure, its distribution function is uniformly continuous: therefore for every η &gt; 0 we can take δ0 suﬃciently small so that

η 4 Ψ ∞,T

sup

µ [0,1 − ε] × [x,x + δ0] ≤

.

x∈R+

On the other hand, we know that for every x ≥ 0

µn [0,1 − ε] × [x,x + δ0] → µ [0,1 − ε] × [x,x + δ0] (n → ∞), and this convergence is uniform for x ∈ R+, as it can be easily checked. Hence by the triangle inequality we can choose n0 so large that

η 2 Ψ ∞,T

.

sup

sup

µn [0,1 − ε] × [x,x + δ0] ≤

n≥n0

x∈R+

Finally, observe that for ﬁxed δ0 the family of functions {Ψxδ

}x∈R+ is equibounded and equicontinuous: since µn ⇒ µ, from a classical result [10, Cor. in §VIII.1] we have that the

0

third term in the r.h.s. of (C.3) with δ = δ0 is vanishing as n → ∞ uniformly for x ∈ R+. Therefore we can assume that n0 has been chosen so large that

dµn Ψxδ0 −

sup

sup

x∈R+ D1∞−ε

n≥n0

dµΨxδ0 ≤

D1∞−ε

η 4

.

Applying the preceding bounds to equation (C.3) with δ = δ0, we have shown that for every η &gt; 0 we can ﬁnd n0 such that for every n ≥ n0

dµn Ψx −

sup

x∈R+ D1∞−ε

and equation (C.1) is proved.

dµΨx ≤ η ,

D1∞−ε

Acknowledgments

I’m grateful to my Ph.D. supervisor Giambattista Giacomin for his help and suggestions and to Paolo Lorenzoni and Lorenzo Zambotti for their comments on the manuscript. After the submission of this paper I received reference [4] from Ron A. Doney and I would like to thank him for that. I also want to express all my gratitude to the referee for a number of important remarks that led to the improvement of several results.

References

- [1] L. Alili and R. A. Doney (1999), Wiener-Hopf factorization revisited and some applications, Stoc. Stoc. Rep. 66, 87–102.
- [2] N. H. Bingham, C. H. Goldie and J. L. Teugels (1989), Regular variation, Cambridge University Press.
- [3] E. Bolthausen (1976), On a functional central limit theorem for random walks conditioned to stay positive, Ann. Prob. 4, No. 3, 480–485.
- [4] A. Bryn–Jones and R. A. Doney (2004), A functional central limit theorem for random walks conditional to stay non-negative, M.C.S.S. report.
- [5] R. A. Doney (1980), Moments of ladder heights in random walks, J. Appl. Prob. 17, 248–252.
- [6] R. A. Doney (1985), Conditional Limit Theorems for Asymptotically Stable Random Walks, Z. Wahrscheinlichkeitstheorie verw. Gebiete 70, 351–360.
- [7] R. A. Doney and P. E. Greenwood (1993), On the joint distribution of ladder variables of random walks, Prob. Theory Rel. Fields 94, 457–472.
- [8] R. A. Doney (1995), Spitzer’s condition and ladder variables in random walks, Prob. Theory Rel. Fields 101, 577–580.
- [9] R. A. Doney (1997), One–sided local large deviation and renewal theorems in the case of inﬁnite mean, Prob. Theory Rel. Fields 107, 451–465.
- [10] W. Feller (1971), An Introduction to Probability Theory and Its Applications, vol. 2, 2nd ed., John Wiley and Sons, New York.
- [11] B. V. Gnedenko and A. N. Kolmogorov (1954), Limit distributions for sums of independent random variables (Transl. by K. L. Chung), Addison-Wesley.
- [12] P. E. Greenwood, E. Omey and J. L. Teugels (1982), Harmonic renewal measures and bivariate domains of attraction in ﬂuctuation theory, J. Aust. Math. Soc., Ser. A 32, 412–422.
- [13] D. L. Iglehart (1974), Functional central limit theorems for random walks conditioned to stay positive, Ann. Prob. 2, 608–619.
- [14] R. W. Keener (1992), Limit theorems for random walks conditioned to stay positive, Ann. Probab. 20, 801–824.
- [15] D. Revuz and M. Yor (1994), Continuous martingales and Brownian motion, 3rd ed., Springer-Verlag, Berlin.
- [16] C. Stone (1965), A local limit theorem for nonlattice multi-dimensional distribution functions, Ann. Math. Stat. 36, 546–551.


- [17] C. Stone (1967), On local and ratio limit theorems, in Proc. Fifth Berkeley Symposium Math. Stat. Prob. (ed. J. Neyman), vol. II, part 2, pp. 217–224, Univ. Calif. Press, Berkeley, Ca.


Universita` di Milano-Bicocca, Dipartimento di Matematica e Applicazioni, Edificio U5,

via Cozzi 53, 20125 Milano, Italy and Laboratoire de Probabilit´es de P 6 &amp; 7 and Universit´e Paris 7, U.F.R. Mathematiques,

Case 7012, 2 place Jussieu, 75251 Paris cedex 05, France Home page: http://www.matapp.unimib.it/~fcaraven/ E-mail address: f.caravenna@sns.it

