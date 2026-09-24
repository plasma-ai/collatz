A LOCAL LIMIT THEOREM FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE

FRANCESCO CARAVENNA

Abstract. We consider a real random walk Sn = X₁ +... + Xn attracted (without centering) to the normal law: this means that for a suitable norming sequence an we have the weak convergence Sn/an ⇒ ϕ(x)dx, ϕ(x) being the standard normal density. A local refinement of this convergence is provided by Gnedenko’s and Stone’s Local Limit Theorems, in the lattice and nonlattice case respectively. Now let Cn denote the event (S₁ > 0,..., Sn > 0) and let Sn + denote the random variable Sn conditioned on Cn: it is known that Sn + /an ⇒ ϕ +

(x)dx, where ϕ
+

(x) :=
x exp(−x²/2)1(x≥0). What we establish in this paper is an equivalent of Gnedenko’s and Stone’s Local Limit Theorems for this weak convergence. We also consider the particular case when X₁ has an absolutely continuous law: in this case the uniform convergence of the density of Sn + /an towards ϕ +

(x) holds under a standard additional hypothesis, in
analogy to the classical case. We finally discuss an application of our main results to the asymptotic behavior of the joint renewal measure of the ladder variables process. Unlike the classical proofs of the LLT, we make no use of characteristic functions: our techniques are rather taken from the so–called Fluctuation Theory for random walks.

1. Introduction and results
1.1. The nonlattice case. Let Sn= X₁ + ... + Xnbe a real random walk attracted (without centering) to the normal law. This means that {Xk} is an IID sequence of real random variables, and for a suitable norming sequence anwe have the weak convergence
1−x2/2 Sn/an⇒ ϕ(x) dx, ϕ(x) := √ e. (1.1) 2π 2 √ This is the case for example when E(X₁) = 0 and E(X₁₂) =: σ ∈ (0, ∞) with an:= σ n, by the Central Limit Theorem. We recall that, by the standard theory of stability [10, §IX.8 & §XVII.5], for equation

# arXiv:math/0406182v2 [math.PR] 5 Nov 2005

(1.1) to hold it is necessary and sufficient that E(X₁) = 0, that the truncated variance V (t) := E(X₁₂ 1(|X 1 |≤t)) be slowly varying at ∞ (that is V (ct)/V (t) → 1 as t → ∞ for every c > 0) and that the sequence ansatisfy the condition a²n∼ nV (an) as n → ∞. For the moment we assume that the law of X₁ is nonlattice, that is not supported in (b + cZ) for any b ∈ R,c > 0. Then a local refinement of (1.1) is provided by Stone’s Local Limit Theorem [16, 17], that in our notations reads as (cf. [2, §8.4]) () anP Sn∈ [x,x + h) = hϕ(x/an) + o(1) (n → ∞), (1.2)

uniformly for x ∈ R and h in compact sets in R +. In this paper we consider the asymptotic behavior of the random walk {Sn} conditioned to stay positive. More precisely, let Cn:= (S₁ > 0,...,Sn> 0) and let Sn + denote the

2000 *Mathematics Subject Classification.* 60G50, 60F05, 60K05. *Key words and phrases.* Local Limit Theorem, Random Walks, Renewal Theory, Fluctuation Theory.

2 FRANCESCO CARAVENNA

random variable Snunder the conditional probability P( · | Cn): if (1.1) holds then one has an analogous weak convergence result for Sn + /an, namely

+ + + −x²/2 Sn/an⇒ ϕ (x) dx, ϕ (x) := xe 1(x≥0). (1.3)

This is an immediate consequence of the fact [13, 3, 6] that, whenever (1.1) holds, the whole process {S⌊nt⌋/an}t∈[0,1]under P( · | Cn) converges weakly as n → ∞ to the standard Brownian meander process {Bt+}t∈[0,1], and ϕ +

(x) dx is the law of B
1+, cf. [15].

Our main result is an analogue of Stone’s LLT for the weak convergence (1.3).

Theorem 1. *If* X₁ *is nonlattice and* (1.1) *holds, then* ( ∣) + anP Sn∈ [x,x + h) ∣ Cn= hϕ (x/an) + o(1) (n → ∞), (1.4)

*uniformly for* x ∈ R *and* h *in compact sets in* R + *.*

The main difficulty with respect to the classical case is given by the fact that under the conditional probability P( · | Cn) the increments of the walk {Xk} are no longer inde- pendent. This is a major point in that the standard proof of Stone’s LLT relies heavily on characteristic functions methods. As a matter of fact, we make no use of characteristic functions: our methods are rather of combinatorial nature, and we make an essential use of the so–called Fluctuation Theory for random walks. The core of our proof consists in ex- pressing the law of Snunder P( · | Cn) as a suitable mixture of the laws of {Sk}0≤k≤nunder the unconditioned measure P, to which Stone’s LLT can be applied. Thus our “Positive LLT” is in a sense directly derived from Stone’s LLT.

We point out that our methods may in principle be applied to the case when the random walk is attracted to a generic stable law (the analogue of (1.3) in this case is also provided by [6]), so that it should be possible to obtain an equivalent of Theorem 1 in this general setting.

1.2. The lattice case. Let us consider now the lattice case: we assume that X₁ is sup- ported in (b + cZ), for the least such c. In this case the local version of (1.1) is given by Gnedenko’s Local Limit Theorem [2, §8.4], which says that
an() () P Sn= bn + cx = ϕ (bn + cx)/an+ o(1) (n → ∞), (1.5) c

## uniformly for x ∈ Z.

We can derive the local version of (1.3) also in this setting.

Theorem 2. *If* X₁ *is lattice with span 1 and* (1.1) *holds, then*

an( ∣∣)+() P Sn= bn + cx Cn= ϕ (bn + cx)/an+ o(1) (n → ∞), c

## uniformly for x ∈ Z.

The proof is omitted since it can be recovered from the proof of Theorem 1 with only slight modifications (some steps are even simpler).

LLT FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE 3

1.3. The density case. When the law of X₁ is absolutely continuous with respect to Lebesgue measure and (1.1) holds, one may ask whether the density of Sn/anconverges to ϕ(x) in some pointwise sense. However, it is easy to build examples [11, §46] satisfying (1.1), such that for every n the density of Sn/anis unbounded in any neighborhood of 0: therefore without some extra–assumption one cannot hope for convergence to hold at each point. Nevertheless, if one looks for the uniform convergence of the density, then there is a simple condition which turns out to be necessary and sufficient. Assumption 1. *The law of* X₁ *is absolutely continuous, and for some* k ∈ N *the density* fk(x) *of* Sk*is essentially bounded:* fk(x) ∈ L
∞ (R, dx)*.*

It is easy to see that if this assumption holds, then for large n the density fn(x) ad- mits a bounded and continuous version. A proof that Assumption 1 yields the uniform convergence of the (continuous versions of the) density of Sn/antowards ϕ(x), namely ∣ ∣ sup ∣anfn(anx) − ϕ(x)∣ → 0 (n → ∞), x∈R can be found in [11, §46]. On the other side, the necessity of Assumption 1 for the above convergence to hold is evident.

We can derive a completely analogous result for Sn +.

Theorem 3. *Assume that* X₁ *satisfies Assumption 1, and that* (1.1) *holds. Then:*

(1) Sn + *has an absolutely continuous law, whose density* fn+(x) *is bounded and contin-* *uous (except at* x = 0*) for large* n*;*
(2) *the (continuous version of the) density of* Sn
+ /an*converges uniformly to* ϕ +

(x)*:*
∣ + ∣ sup ∣anfn+(anx) − ϕ (x)∣ → 0 (n → ∞). x∈R

This Theorem can be proved following very closely the proof of Theorem 1: in fact equation (3.1) in Section 3 provides an explicit expression for fn+(x), that can be shown to converge to ϕ +

(x) with the very same arguments given in Section 4.
1.4. Asymptotic behavior of the ladder renewal measure. As a by–product of the Local Limit Theorems described above, we have a result on the asymptotic behavior of the renewal measure of the ladder variables process. For simplicity we take the arithmetic setting, assuming that X₁ is supported by Z and it is aperiodic, but everything works similarly in the general lattice and nonlattice cases. The renewal mass function u(n,x) of the ladder variables process is defined for n ∈ N, x ∈ Z by
∑ ∞ () () u(n,x) := P Tr= n,Hr= x = P n is a ladder epoch,Sn= x, (1.6) r=0 where {(Tk,Hk)} is the (strict, ascending) ladder variables process associated to the ran- dom walk (the definitions are given in Section 2). Generalizing some earlier result of [14], in [1] it has been shown that, for {xn} such that xn/an→ 0, 1 1 () u(n,xn)∼√ U (xn− 1) ∼ P Sn= xnU (xn− 1) (n → ∞), (1.7) 2πnann ∑ ∞ where U (x) := r=0 P(Hr≤ x) is the distribution function of the renewal measure associated to the ladder heights process (as a matter of fact, the proof of (1.7) given in [1] is carried out under the assumption that E(X₁₂)<∞, but it can be easily extended to the general case).

4 FRANCESCO CARAVENNA

With the methods of the present paper we are able to show that the same relation is valid for x = O(an), with no further restriction on X₁ other than the validity of (1.1).

Theorem 4. *Let* X₁ *be arithmetic with span 1 and such that equation* (1.1) *holds. Then* *for* x ∈ Z 1 () () u(n,x) = P Sn= x U (x − 1) 1 + o(1) (n → ∞), (1.8) n *uniformly for* x/an∈ [ε, 1/ε]*, for every fixed* ε > 0*.*

The proof of this theorem is a direct consequence of Theorem 2: the details are worked out in Section 2.5. Notice that in the r.h.s. of (1.8) we could as well write U (x) instead of U (x − 1), since x → ∞ as n → ∞. Also observe that putting together equation (1.7) with Theorem 4 one has the stronger result that equation (1.8) holds uniformly for x/an∈ [0,K], for every fixed K > 0. We point out that Theorem 4 has been obtained also in [4], where the authors study random walks conditioned to stay positive in a different sense.

1.5. Outline of the paper. The exposition is organized as follows: in Section 2 we recall some basic facts on Fluctuation Theory and stable laws, and we set the relative notation; we also give the proof of Theorem 4. The rest of the paper is devoted to the proof of Theorem 1, which has been split in two parts. The first one, in Section 3, contains the core of the proof: using Fluctuation Theory we obtain an alternative expression for the law of Sn +, see equation (3.1), and we prove a crucial weak convergence result connected to the renewal measure of the ladder variables process. Then in Section 4 we apply these preliminary results, together with Stone’s LLT, to complete the proof. Finally, some minor points have been deferred to the appendix.
2. Fluctuation Theory and some applications
In this section we are going to recall some basic facts about Fluctuation Theory for random walks, especially in connection with the theory of stable laws, and to derive some preliminary results. Standard references on the subject are [10] and [2].

2.1. Regular variation. A positive sequence dnis said to be regularly varying of index α ∈ R (we denote this by dn∈ Rα) if dn∼ Lnn
α as n → ∞, where Lnis slowly varying at ∞ in that L⌊tn⌋/Ln→ 1 as n → ∞, for every t > 0. If dn∈ Rαwith α 6= 0, up to asymptotic equivalence we can (and will) always assume [2, Th.1.5.3] that dn= d(n), with d(·) a continuous, strictly monotone function, whose inverse will be denoted by d −1

(·).
Observe that if dn∈ Rαthen d −1

(n) ∈ R1/αand 1/dn∈ R−α.
Let us recall two basic facts on regularly varying sequences that will be used a number of times in the sequel. The first one is a uniform convergence property [2, Th.1.2.1]: if dn∈ Rα, then () d⌊tn⌋= t α dn1 + o(1) (n → ∞), (2.1) uniformly for t ∈ [ε, 1/ε], for every fixed ε > 0. The second basic fact [2, Prop.1.5.8] is that if dn∈ Rαwith α > −1, then ∑ n ndn dk∼ (n → ∞). (2.2) α + 1 k=1

2.2. Ladder variables and stability. The first (strict ascending) ladder epoch T₁ of a random walk Sn= X₁ +... + Xnis the first time the random walk enters the positive half line, and the corresponding ladder height H₁ is the position of the walk at that time:
T₁ := inf{n > 0 : Sn> 0} H₁ := ST₁.

Iterating these definitions one gets the following ladder variables: more precisely, for k > 1 one defines inductively

Tk:= inf{n > Tk−1: Sn> Hk−1} Hk:= ST k,

and for convenience we put (T₀,H₀) := (0, 0). The weak ascending ladder variables are defined in a similar way, just replacing > by ≥ in the relations (Sn> 0) and (Sn> Hk−1) above. In the following we will rather consider the weak descending ladder variables (Tk, Hk), which are by definition the weak ascending ladder variables of the walk {−Sn}. Observe that, by the strong Markov property, both {(Tk,Hk)}kand {(Tk, Hk)}kare bidi- mensional renewal processes, that is random walks on R² with step law supported in the first quadrant. It is known that X₁ is in the domain of attraction (without centering) of a stable law if and only if (T₁,H₁) lies in a bivariate domain of attraction, cf. [12, 7, 8]. This fact will play a fundamental role in our derivation: let us specialize it to our setting. By hypothesis X₁ is attracted to the normal law, that is Sn/an⇒ ϕ(x) dx, so that by the standard theory of stability an∈ R1/2. We define two sequences bn, cnby

∑ ρ ∞ nm −m log √ = ebncn:= a(bn), (2.3) 2 m=1 m

where ρm:= P(Sm> 0): then bn∈ R₂, cn∈ R₁ and we have the weak convergence () −1/2x TnHn() e, ⇒ Z, PZ∈ (dx, dy) = √ 1(x≥0)dx · δ₁(dy), (2.4) b ncn 2πx 3/2

where δ₁(dy) denotes the Dirac measure at y = 1. Thus the first ladder epoch T₁ is attracted to the positive stable law of index 1/2, as for the simple random walk case:

Tn() e −1/2x ⇒ Y, P Y ∈ dx = √ 1(x≥0)dx, b n 2πx 3/2

while for {Hk} one has a generalized law of large numbers, with norming sequence cn: Hn/cn⇒ 1 (that is H₁ is relatively stable, cf. [2, §8.8]). We stress that we choose the sequence anto be increasing, and by (2.3) bnand cn are increasing too. We also recall that the norming sequence bnis sharply linked to the probability tail of the random variable T₁, by the relation √ () 2 1 P T₁ > bn∼. (2.5) π n In fact, this condition is necessary and sufficient in order that a sequence bnbe such that Tn/bn⇒ Y, cf. [10, §XIII.6].

Remark 1. It has already been noticed that when the step X₁ has finite (nonzero) variance and zero mean, () () E X₁ = 0 E X₁₂ =: σ ∈ (0, ∞),

6 FRANCESCO CARAVENNA

√ by the Central Limit Theorem one can take an= σ n in order that equation (1.1) holds. In other words, X₁ is in the normal domain of attraction of the normal law. In this case the first ladder height H₁ is integrable [5] and the behavior of the tail of T₁ is given by () 2 E(H₁) 1 P T₁ > n ∼ √ √ (n → ∞), σ 2π n cf. [10, Th.1 in §XII.7 & Th.1 in §XVIII.5]. This means that also T₁ and H₁ belong to the normal domain of attraction of their respective limit law, and one can take

E(H₁) 2 2 b n=2n cn= E(H₁) n σ in order that (2.4) holds (we have used the law of large numbers for H₁ and relation (2.5) for T₁).

2.3. An asymptotic result. As an application of the results exposed so far, we derive the asymptotic behavior of P(Cn) as n → ∞, which will be needed in the sequel. The connection with Fluctuation Theory is given by the fact that
() () Cn:= S₁ > 0,...,Sn> 0 = T₁ > n.

In analogy to what we have seen for T₁, the fact that the random walk is attracted to the normal law implies that T₁ lies in the domain of attraction of the positive stable law of index 1/2. Therefore P(Cn)∈R−1/2, and denoting by ψ(t) := E(exp(−tT₁)) the Laplace transform of T₁, by standard Tauberian theorems [10, Ex.(c) in §XIII.5] we have that 1 () P(Cn)∼√ 1 − ψ(1/n) (n → ∞). π

Now, for ψ(t) we have the following explicit expression [10, Th.1 in §XII.7]:

∑ ∞ ρ ∑ ∞ ρm − log(1 − ψ(t)) = m e −mt = − log(1 − e −t ) − e −mt, m m m=1 m=1 where ρm:= P(Sm≤ 0). A look to (2.3) then yields the desired asymptotic behavior:

1 b −1

(n)
P(Cn)∼√ (n → ∞). (2.6) 2π n

2.4. Two combinatorial identities. The power of Fluctuation Theory for the study of random walks is linked to some fundamental identities. The most famous one is the so-called Duality Lemma [10, §XII] which can be expressed as
() () P n is a ladder epoch,Sn∈ dx = P Cn,Sn∈ dx, (2.7)

where by (n is a ladder epoch) we mean of course the disjoint union ∪k≥0(Tk= n), and by P(A,Z ∈ dx) we denote the finite measure B 7→ P(A,Z ∈ B). A second important identity, recently discovered by Alili and Doney [1], will play a fundamental role for us: () k () P Tk= n,Hk∈ dx = P Hk−1< Sn≤ Hk,Sn∈ dx. (2.8) n We point out that both the above identities are of purely combinatorial nature, in the sense that they can be proved by relating the events on the two sides with suitable one to one, measure preserving transformations on the sample paths space.

2.5. Proof of Theorem 4. We recall that by hypothesis ε is a fixed positive number. We start from the definition (1.6) of u(n,x): applying the Duality Lemma (2.7) we get
() () ( ∣) u(n,x) = P Cn,Sn= x = P CnP Sn= x ∣ Cn. (2.9)

Observe that inf ϕ +

(z) > 0 inf ϕ(z) > 0,
z∈[ε,1/ε] z∈[ε,1/ε] which implies that both Theorem 2 and Gnedenko’s LLT (1.5) hold also in a ratio sense, namely ( ∣) 1 + () P Sn= x ∣ Cn= ϕ (x/an) 1 + o(1) (n → ∞) an () 1 () P Sn= x = ϕ (x/an) 1 + o(1) (n → ∞), an √ uniformly for x/an∈ [ε, 1/ε]. Since ϕ +

(z) = 2πzϕ(z) for z > 0, it follows that
( ∣) √ x ()() P Sn= x ∣ Cn= 2π P Sn= x 1 + o(1) (n → ∞), (2.10) an uniformly for x/an∈ [ε, 1/ε]. The asymptotic behavior of P(Cn) is given by (2.6), and comparing equation (1.8) with (2.10) and (2.9) we are left with proving that

b −1

(n) ()
U (x) = x 1 + o(1) (n → ∞), a(n)

uniformly for x/an∈ [ε, 1/ε]. We recall that U (x) is the distribution function of the renewal measure associated to the ladder height process {Hk}, which is relatively stable, since Hn/cn⇒ 1 as n → ∞. Then Theorem 8.8.1 in [2] gives that U (x) ∼ c −1

(x) as
x → ∞, hence it rests to show that

x b −1

(n)
−1 → 1 (n → ∞), c (x) a(n)

uniformly for x/an∈ [ε, 1/ε], or equivalently, setting x = zan, that

zb −1

(n)
−1 → 1 (n → ∞), c (za(n))

uniformly for z ∈ [ε, 1/ε]. However, as c −1

(·) ∈ R₁, by (2.1) we have that
c −1 (za(n)) ∼ zc −1 (a(n)) (n → ∞),

uniformly for z ∈ [ε, 1/ε], and the proof is completed observing that c −1 (a(n)) = b −1

(n),
by the definition (2.3) of cn.

3. Proof of Theorem 1: first part
3.1. A fundamental expression. We are going to use Fluctuation Theory to express the law of Sn
+ in a more useful way. For x > 0 and n > 1 we have ()(2.7)() n P Cn, Sn∈ dx = n P n is a ladder epoch, Sn∈ dx

∑ ∞ ()(2.8)∑ ∞ () = n P Tr= n, Sn∈ dx = r P Hr−1< x ≤ Hr, Sn∈ dx, r=1 r=1

8 FRANCESCO CARAVENNA

where we have used both the combinatorial identities (2.7), (2.8). With a simple manipu- lation we get

|∞||∞ r−1||
|---|---|---|---|
|r=1|r−1 ∞ ∞ k=0 r=k+1|r=1 k=0 r n|r−1 ∞ k=0|

∑ () ∑ ∑ () r P H < x ≤ Hr, Sn∈ dx = P H < x ≤ Hr, Sn∈ dx

∑ ∑ () ∑ () = P Hr−1< x ≤ H, S ∈ dx = P Hk< x, Sn∈ dx,

and using the Markov property n ∑ −1∫ () () () P Hk< x, Sn∈ dx = P Tk= m, Hk∈ dz P Sn−m∈ dx − z. m=0 [0,x)

In conclusion we obtain the following relation (which is essentially the same as equa- tion (10) in [1]): ( ∣) P Sn/an∈ dx ∣ Cn

|∫|( ∑||
|---|---|---|
|n−1|∞||
|n m=0 [0,a|x) k=0|k|
||n||
|n [0,1)×[0,x)|||
|||∞|
|n|−1|k=0|

) ∑ () () 1 = P T = m, Hk∈ dz P Sn−m∈ andx − z nP(C) n −1 ∫ () b (n) S⌊n(1−α)⌋ = dµ (α,β) P ∈ dx − β, (3.1) nP(C) an

where µnis the finite measure on [0, 1) × [0, ∞) defined by

∑

(())
1 TkHk µ (A) := P, ∈ A, (3.2) b (n) n an

for n ∈ N and for any Borel set A ⊆ [0, 1) × [0, ∞). Notice that µnis nothing but a suitable rescaling of the renewal measure associated to the ladder variables process. Also observe that the sum defining µncan be stopped at k = n − 1, since by definition Tk≥ k for every k; hence µnis indeed a finite measure. Before proceeding, we would like to stress the importance of equation (3.1), which is in a sense the core of our proof. The reason is that in the r.h.s. the conditioning on Cn has disappeared: we are left with a mixture, governed by the measure µn, of the laws of {S⌊n(1−α)⌋}α∈[0,1)without conditioning, and the asymptotic behavior of these laws can be controlled with Stone’s Local Limit Theorem (1.2) (if we exclude the values of α close to 1). In the following subsection we study the asymptotic behavior of the sequence of measures {µn}, and in the next section we put together these preliminary results to conclude the proof of Theorem 1.

3.2. A weak convergence result. We are going to show that as n → ∞ the sequence of measure {µn} converges weakly to the finite measure µ defined by
∫ β−β2/2α µ(A) := dα dβ √ e, (3.3) A2πα 3/2

for any Borel set A ⊆ [0, 1) × [0, ∞) (it is easy to check that µ is really a finite measure, see below). Since we are not dealing with probability measures, we must be most precise: we mean weak convergence with respect to the class Cbof bounded and continuous functions

2 ∫ ∫ on R : µn⇒ µ iff h dµn→ h dµ for every h ∈ Cb. If we introduce the distribution functions Fn, F of the measures µn, µ: () () Fn(a,b) := µn[0,a] × [0,b] F (a,b) := µ [0,a] × [0,b],

then proving that µn⇒ µ as n → ∞ is equivalent to showing that Fn(a,b) → F (a,b) for every (a,b) ∈ [0, 1] × [0, ∞] (notice that ∞ is included, because the total mass of µnis not fixed).

Proposition 5. *The sequence of measures* {µn} *converges weakly to the measure* µ*.*

*Proof.* We start checking the convergence of the total mass:

∑ ∞ () 1 1 Fn(1, ∞) = −1 P Tk≤ n =: −1 G(n), b (n) b (n) k=0

where G(n) is the distribution function of the renewal measure associated to the ladder epochs process {Tk}. There is a sharp link between the asymptotic behavior as n → ∞ of G(n) and that of P(T₁ > n), given by [10, Lem. in §XIV.3]:

2 1 G(n) ∼ (n → ∞). (3.4) π P(T₁ > n)

Since from relation (2.5) we have that √ () 2 1 P T₁ > n ∼ −1 (n → ∞), π b (n) √ it follows that Fn(1, ∞) → 2/π as n → ∞. On the other hand, the check that F (1, ∞) = √ 2/π is immediate:

|∫ ∫|∫|
|---|---|
|1|1|
|0 3/2|0|

∞ √ 1 1−β2/2α1 1 2 F (1, ∞) = √ dα dββe = √ dα √ =. 2π α02π α π

Since the total mass converges, we claim that it suffices to show that () () lim inf µn(a₁,a₂] × (b₁,b₂] ≥ µ (a₁,a₂] × (b₁,b₂] (3.5) n→∞ for all 0 < a₁ < a₂ < 1, 0 < b₁ < b₂ < ∞, and weak convergence will be proved. The (simple) proof of this claim can be found in Appendix A. Directly from the definition of µnwe have ∞() () 1 ∑ T kHk µn(a₁,a₂] × (b₁,b₂] = −1 P ∈ (a₁,a₂], ∈ (b₁,b₂]. b (n) n an k=0

We simply restrict the sum to the set of k such that k/b −1

(n) ∈ (b₁ + ε,b₂ − ε], ε being a
small fixed positive number, getting () 1 ∑ µn(a₁,a₂] × (b₁,b₂] ≥ −1 ξ n(s), (3.6) b (n) Z s∈ b−1 (n) ∩(b₁+ε,b₂−ε]

where () T⌊sb−1(n)⌋H⌊sb−1(n)⌋ ξ n(s) := P ∈ (a₁,a₂], ∈ (b₁,b₂]. n an

10 FRANCESCO CARAVENNA

−1 By the definition (2.3) of cn, we have that an= c(b (n)): then, using the weak convergence (2.4) and the uniform convergence property of regularly varying sequences (2.1), it is not difficult to check that ( (]) a₁ a₂ ξn(s) → P Y ∈2,2=: ξ(s) (n → ∞), s s

uniformly for s ∈ (b₁ + ε,b₂ − ε]. Observe that the term in the r.h.s. of (3.6) is a Riemann sum of the function ξn(s) over the bounded interval (b₁ + ε,b₂ − ε]. Since the sequence of functions {ξn(s)} is clearly equibounded and converges uniformly to ξ(s), it is immediate to check that the r.h.s. of (3.6) does converge to the integral of ξ(s) over (b₁ + ε,b₂ − ε]. Therefore ∫ ( (]) ()b2−εa₁ a₂ lim inf µn(a₁,a₂] × (b₁,b₂] ≥ ds P Y ∈, n→∞ s s

||b +ε||2 2|
|---|---|---|---|
|a /s|−1/2z|b −ε|a|
|a /s|3/2|b +ε|a|

1 ∫ ∫ 2 ∫ ∫ 2 b2−ε2 2 2 −s /2t e se = ds dz √ = ds dt √ 3/2 b1+ε1 22πz1 12πt () = µ (a₁,a₂] × (b₁ + ε,b₂ − ε],

and letting ε → 0 relation (3.5) follows.

4. Proof of Theorem 1: second part
4.1. General strategy. Now we are ready to put together the results obtained in the last section. We start by rephrasing relation (1.4), which is our final goal, in terms of Sn/an, a form that is more convenient for our purposes: we have to prove that
[ ∣ ∣] ∣) ∣ (+∣ ∀K > 0 lim sup ansup ∣ P Sn/an∈ x + Ih∣ Cn− hϕ (x) ∣ = 0, (4.1) n→∞ x∈R+, h≤K/an

where Ih:= [0,h), and x + Ih:= [x,x + h).

Altough the idea behind the proof is quite simple, our arguments depend on an approx- imation parameter ε and there are a number of somewhat technical points. In order to keep the exposition as transparent as possible, it is convenient to introduce the following notation: given two real functions f (n,x,h,ε) and g(n,x,h,ε) of the variables n ∈ N, + + ⋆ x ∈ R, h ∈ R and ε ∈ (0, 1), we say that f ∼ g if and only if [] ∣ ∣ ∀K > 0 lim sup lim sup ansup ∣f (n,x,h,ε) − g(n,x,h,ε)∣ = 0. ε→0 n→∞ x∈R+, h≤K/an

With this terminology we can reformulate (4.1) as ( ∣)⋆ + P Sn/an∈ x + Ih∣ Cn∼ hϕ (x). (4.2)

To obtain a more explicit expression of the l.h.s. of (4.2), we resort to equation (3.1): with an easy integration we get ∫ ( ∣) b−1(n) x,h P Sn/an∈ x + Ih∣ Cn= dµn(α,β) Ĝn(α,β), (4.3) nP(Cn)Dx+h 1 b where we have introduced the notation Da:= [0,a) × [0,b), and () S⌊n(1−α)⌋{} ̂x,h Gn(α,β) := P ∈ (x − β) + Ih∩ [0, ∞). (4.4) an

In order to determine the asymptotic behavior of the r.h.s. of (4.3), we recall that:

- from (2.6) we have
b −1

(n) √ → 2π;
nP(Cn)

- from Proposition 5 we have that µn⇒ µ;
̂x,h

- from Stone’s LLT (1.2) it follows that, for large n, Gn(α,β) is close to
() x,h1 x − β G (α,β) := h √ ϕ √, (4.5) 1 − α 1 − α √ where we have used that an(1−α)∼ 1 − α anas n → ∞, by (2.1). In fact, the rest of this section is devoted to showing that ∫ ( ∣)⋆√ x,h P Sn/an∈ x + Ih∣ Cn∼ 2π dµ(α,β) G (α,β). (4.6) D₁x

It may not be a priori obvious whether this coincides with our goal (4.2), that is whether ∫ () √ 1 x − β ϕ +

(x) = 2π dµ(α,β) √ ϕ √. (4.7)
D1x1 − α 1 − α

Indeed this relation holds true: in fact (4.6) implies the weak convergence of Sn/anunder P( · | Cn) towards a limiting law with the r.h.s. of (4.7) as density, and we already know from (1.3) that Sn/anunder P( · | Cn) converges weakly to ϕ +

(x) dx. Anyway, a more
direct verification of (4.7) is also given in Appendix B.

Thus we are left with proving (4.6), or equivalently ∫ ∫ ̂x,h ⋆ x,h dµn(α,β) Gn(α,β) ∼ dµ(α,β) G (α,β). D₁ x+h D₁x ⋆ Since ∼ is an equivalence relation, this will be done through a sequence of intermediate equivalences: ∫ ∫ ̂x,h ⋆ ⋆ ⋆ ⋆ x,h
dµnGn∼... ∼... ∼... ∼ dµ G,
D₁ x+h D₁x and for ease of exposition the proof has been accordingly split in four steps. The idea is quite simple: we first restrict the domain from D 1x+h to D 1x−ε (steps 1–2), then we will be ̂x,h x,h able to apply Stone’s LLT and Proposition 5 to pass from (Gn,µn) to (G,µ) (step 3), and finally we come back to the domain D 1x (step 4). x,ĥx,h Before proceeding, we define a slight variant Gnof Gn: () x,h S⌊n(1−α)⌋ Gn(α,β) := P ∈ (x − β) + Ih(4.8) an

(notice that we have simply removed the set [0, ∞), see (4.4)) and we establish a prelimi- nary lemma.

Lemma 6. *For every* K > 0 *there exists a positive constant* C = C(K ) *such that*

x,hC Gn(α,β) ≤ ∀n ∈ N, ∀x,β ∈ R, ∀α ∈ [0, 1), ∀h ≤ K/an, a⌊(1−α)n⌋

̂x,h *and the same relation holds also for* Gn(α,β)*.*

12 FRANCESCO CARAVENNA

̂x,h x,h x,h *Proof.* Since by definition Gn(α,β) ≤ Gn(α,β), it suffices to prove the relation for Gn. However, this is a simple consequence of Stone’s LLT (1.2), that we can rewrite in terms of Sn/anas [ ∣ ∣] ∣ ()′∣ ∀K > 0 lim sup alsup ∣ P Sl/al∈ y + Ih′ − h ϕ(y) ∣ = 0. (4.9) l→∞ y∈R, h′≤K/al

In fact from this relation, using the triangle inequality and the fact that supx∈R|ϕ(x)| < ∞, it follows easily that for every K > 0 () ′ alP Sl/al∈ y + Ih′ ≤ C ∀l ∈ N, ∀y ∈ R, ∀h ≤ K/al, (4.10) x,h for some positive constant C = C(K). Now it suffices to observe that Gncan be written as () x,h S⌊n(1−α)⌋an Gn(α,β) = P ∈ (x − β) + I h an, (4.11) a⌊n(1−α)⌋a⌊n(1−α)⌋a⌊n(1−α)⌋ so that we can apply (4.10) with l = ⌊n(1 − α)⌋ and analogous substitutions.

4.2. First step. In the first intermediate equivalence we pass from the domain D
1x+h to D 1x− +εh, that is we are going to show that ∫ ∫ ̂x,h ⋆ ̂x,h dµnGn∼ dµnGn. D₁ x+h D₁ x−+εh

This means by definition that for every K > 0

lim sup lim sup Rn ε = 0, (4.12) ε→0 n→∞ where Rn ε := sup{x∈R+, h≤K/a n} r n ε (x,h) and ∫ r n ε (x,h) := andµn(α,β) Ĝ x,h n(α,β). [1−ε,1)×[0,x+h)

Applying Lemma 6 and enlarging the domain of integration, we get ∫ ε1 Rn≤ C andµn(α,β) a

|[1−ε,1)×[0,∞)||⌊(1−α)n⌋|
|---|---|---|
|n −1||∞|
|n m=⌊(1−ε)n⌋|−1|k=0|
||n−1||

∑ [ ∑ ()] 1 1 = C a P Tk= m b (n) an−m(4.13)

∑ anu(m) = C −1, b (n) an−m m=⌊(1−ε)n⌋

where in the second line we have applied the definition (3.2) o ∑ f µn, and in the third line ∞ we have introduced u(m) := k=0 P(Tk= m), which is the mass function of the renewal measure associated to the ladder epochs process {Tk}. In the proof of Proposition 5 we have ∑ n encountered the asymptotic behavior of the distribution function G(n) := m=1 u(m), see (3.4). The corresponding local asymptotic behavior for u(m) follows since the sequence u(m) is decreasing in m (this is a simple consequence of the Duality Lemma (2.7), see also [9, Th.4]): hence

1 b −1

(m)
u(m) ∼ ∼ √ (m → ∞), π mP(T₁ > m) 2π m

having used (2.5). It follows that u(m) ≤ C₁ b −1

(m)/m for every m, for some positive
constant C₁. Recalling that b −1

(·) is increasing, from (4.13) we get ∑ n−1 −1
εanb (m) Rn≤ C C₁ −1 b (n) man−m m=⌊(1−ε)n⌋ ⌊εn⌋ ∑ an1 ε an ≤ CC₁ ≤ CC₁C₂, ⌊(1 − ε)n⌋ ak1 − ε a⌊εn⌋ k=1

for some positive constant C₂: in the last inequality we have used (2.2), since an∈ R1/2. √ Now from (2.1) we have that an/a⌊εn⌋→ 1/ ε as n → ∞, hence √ εε lim sup Rn≤ C, n→∞1 − ε

with C := CC₁C₂, and (4.12) follows.

4.3. Second step. Now we show that we can restrict the domain from D
1x− +εh to D 1x−ε : ∫ ∫ ∫ ̂x,h ⋆ ̂x,h x,h dµnGn∼ dµnGn= dµnGn, D₁ x−+εh D₁x−εD₁x−ε

where the equality simply follows from the fact that by definition (see (4.4) and (4.8))

G ̂x,h n(α,β) = G x,h n(α,β) for β ≤ x.

We have to show that for every K > 0

lim sup lim sup Q εn = 0, (4.14) ε→0 n→∞

where Q εn := sup{x∈R+, h≤K/a n} q n ε (x,h) and ∫ q n ε (x,h) := andµn(α,β) Ĝ x,h n(α,β). [0,1−ε)×[x,x+h)

From Lemma 6 and from the fact that anis increasing we easily get

εan () q n(x,h) ≤ C µn[0, 1 − ε) × [x,x + h). a⌊εn⌋ √ As an∈ R1/2, we have an/a⌊εn⌋→ 1/ ε as n → ∞ by (2.1), hence for fixed ε > 0 we can find a positive constant C₁ = C₁(ε) such that for all n ∈ N ε () q n(x,h) ≤ C C₁ µn[0, 1 − ε) × [x,x + h).

However the term in the r.h.s. can be easily estimated: using the definition (3.2) of µn, for h ≤ K/anwe get

() 1 ∑ ∞ () µn[0, 1 − ε) × [x,x + h) = −1 P Tk< (1 − ε)n, Hk∈ [anx,anx + anh) b (n) k=0 ∑ ∞ () () ≤ −1 P Hk∈ [anx,anx + K) ≤ −1 sup U [z,z + K), b (n) b (n)z∈R+ k=0

14 FRANCESCO CARAVENNA

∑ ∞ where U (dx) := P(Hk∈ dx) is the renewal measure associated to the ladder heights k=0 process {Hk}, that we have already encountered in the proof of Theorem 4. Notice that () ∀K > 0 sup U [z,z + K) =: C₂ < ∞, z∈R+ which holds whenever {Hk} is a transient random walk, cf. [10, Th.1 in §VI.10]. Thus for every fixed ε > 0

εn ε1 Q = sup qn(x,h) ≤ CC₁C₂ → 0 (n → ∞), −1 x∈R+, h≤K/anb (n)

## and (4.14) follows.

4.4. Third step. This is the central step: we prove that
∫ ∫ x,h ⋆ x,h dµnGn∼ dµ G, D₁x−εD₁x−ε

that is for every K > 0 ∣ ∫ ∣ ∣ ∫ ∣ ∣x,h x,h∣ lim sup lim sup sup an∣ dµnGn− dµ G ∣ = 0. (4.15) ε→0 n→∞ x∈R+, h≤K/an∣Dx−εDx−ε ∣ 1 1 By the triangle inequality ∣ ∫ ∣ ∣ ∫ ∣ ∣x,h x,h∣ an∣ dµnGn− dµ G ∣ ∣DxDx ∣ 1−ε 1−ε ∣∣ ∫ ∣∣ (4.16) ∫ ∫ ∣ ∣ x,h x,h∣x,h x,h∣ ≤ andµn∣Gn− G ∣ + an∣ dµnG − dµ G ∣, D1x−ε ∣D1x−εD1x−ε ∣

and we study separately the two terms in the r.h.s. above.

*First term.* With a rough estimate we have ∫ ∣ ∣ x,h x,h andµn∣Gn− G ∣ D₁x−ε [] ( ∣ ∣) (4.17) () ∣ x,h x,h∣ ≤ sup µnD1∞sup an∣Gn(α,β) − G (α,β)∣, n∈N (α,β)∈D₁∞ −ε and notice the prefactor in the r.h.s. is bounded since µn(D) → µ(D). For the remain- 1∞ 1∞ x,h ing term, we use the triangle inequality and the definition (4.5) of G, getting ∣ ∣ ∣x,h x,h∣ an∣Gn(α,β) − G (α,β)∣ () ∣ ()∣ an∣ hanan(x − β) ∣ ≤ a⌊(1−α)n⌋∣∣Gx,h n(α,β) − ϕ ∣∣ a⌊(1−α)n⌋a⌊(1−α)n⌋a⌊(1−α)n⌋(4.18) ∣ () ()∣ ∣ a ∣ nan(x − β) 1 x − β + (han) ∣∣ ϕ − √ ϕ √ ∣∣. a⌊(1−α)n⌋a⌊(1−α)n⌋1 − α 1 − α

Let us look at the first term in the r.h.s. above: by the by the uniform convergence property of regularly varying sequences (2.1) we have ∣ ∣ ∣ a ∣ n sup ∣∣ − √ ∣∣ → 0 (n → ∞), (4.19) α∈(0,1−ε)a⌊(1−α)n⌋1 − α

hence the prefactor is uniformly bounded. For the remaining part, from the expression x,h (4.11) for Gnit is clear that one can apply Stone’s LLT, see (4.9), yielding ∣ ()∣ ∣ x,hhanan(x − β) ∣ sup a⌊(1−α)n⌋∣∣Gn(α,β) − ϕ ∣∣ → 0 (α,β)∈D1∞−ε, x∈R+, h≤K/ana⌊(1−α)n⌋a⌊(1−α)n⌋ as n → ∞. For the second term in the r.h.s. of (4.18), notice that the prefactor (han) gives no problem since h ≤ K/anin our limit. On the other hand, it is easily seen that the absolute value is vanishing as n → ∞, uniformly for (α,β) ∈ D 1∞−ε and for x ∈ R + : this is thanks to relation (4.19) and to the fact that the function ϕ(x) is uniformly continuous. Coming back to equation (4.17), we have shown that ∫ ∣ x,h x,h ∣ lim sup sup andµn∣Gn− G ∣ = 0. (4.20) n→∞ x∈R+, h≤K/anD₁x−ε

*Second term.* Using the definition (4.5) of G x,h, the second term in the r.h.s. of equation (4.16) can be written as ∣ ∫ ∫ ∣ ∣ ∣ ∣x,h x,h∣ an∣ dµnG − dµ G ∣ ∣DxDx ∣ 1−ε 1−ε ∣ ∫ ∫ ∣ (4.21) ∣ ∣ ∣ ∣ = (han) ∣ dµnΨ(α,x − β) − dµ Ψ(α,x − β) ∣ ∣D∞D∞ ∣ 1−ε 1−ε where we have introduced the shorthand () 1 t Ψ(s,t) := √ ϕ √ 1(t≥0). 1 − s 1 − s

As usual, for us (han)≤K and we can thus concentrate on the absolute value in the

r.h.s. of (4.21). Observe that, for fixed x ≥ 0, the function (α,β) 7→ Ψ(α,x − β) on the domain D1∞−εis bounded, and continuous except on the line β = x: since µn⇒ µ, it follows that for fixed x the r.h.s. of (4.21) is vanishing as n → ∞. However, we would like the convergence to be uniform in x ∈ R
+ : this stronger result holds true too, as one can verify by approximating Ψ with a sequence of uniformly continuous functions (the details are carried out in Appendix C). The net result is ∣ ∫ ∫ ∣ ∣ ∣ ∣x,h x,h∣ lim sup sup an∣ dµnG − dµ G ∣ = 0. (4.22) n→∞ x∈R+, h≤K/an∣D 1 x−εD 1 x−ε ∣

Putting together relations (4.16), (4.20) and (4.22) it is easily seen that (4.15) holds (even without taking the limit in ε), and the step is completed.

4.5. Fourth step. We finally show that
∫ ∫ x,h ⋆ x,h dµ G ∼ dµ G, D₁x−εD₁x

that is, for every K > 0 ∫ lim sup lim sup sup andµ(α,β) G x,h (α,β) = 0. (4.23) ε→0 n→∞ x∈R+, h≤K/an[1−ε,1)×[0,x)

16 FRANCESCO CARAVENNA

This is very easy: observe that

x,hh G (α,β) ≤ √ √, 2π 1 − α

as one can check from the explicit expressions for G x,h (4.5) and ϕ(x) (1.1). Hence ∫ ∫ x,h(han) 1 andµ(α,β) G (α,β) ≤ √ dµ(α,β) √, [1−ε,1)×[0,x)2π[1−ε,1)×[0,∞)1 − α

and (4.23) follows, because the function { −1/2 } 1 ( ∞ ) (α,β) 7→ (1 − α) ∈ L D₁, dµ,

as on can easily verify. This completes the proof of Theorem 1.

## Appendix A. An elementary fact

We prove the claim stated in the proof of Proposition 5, in a slightly more general context. Namely, let µn, µ be finite measures on the domain D := [0, 1) × [0, ∞), with µ(∂D) = 0. Assume that µn(D) → µ(D) as n → ∞, and that () () lim inf µn(a₁,a₂] × (b₁,b₂] ≥ µ (a₁,a₂] × (b₁,b₂], (A.1) n→∞

for all 0 < a₁ < a₂ < 1, 0 < b₁ < b₂ < ∞. What we are going to show is that () () ∃ lim µn(a₁,a₂] × (b₁,b₂] = µ (a₁,a₂] × (b₁,b₂], (A.2) n→∞

for all 0 < a₁ < a₂ < 1, 0 < b₁ < b₂ < ∞, and this implies that µn⇒ µ.

Suppose that (A.2) does not hold: then for some rectangle Q := (x₁,x₂] × (y₁,y₂] contained in the interior of D and for some ε > 0 one has

lim sup µn(Q) ≥ µ(Q) + ε. (A.3) n→∞

We introduce for η ∈ (0, 1/2) the rectangle W := (η, 1 − η] × (η, 1/η]: by choosing η sufficiently small we can assume that W ⊇ Q and that

## µ(W) ≥ µ(D) − ε/2 (A.4)

(we recall that by hypothesis µ(∂D) = 0). The rectangle W can be easily written as a disjoint union ⋃ 4 W = Q ∪ Qi, i=1 where the rectangles Qi(whose exact definition however is immaterial) are defined by

Q₁ := (η, 1 − η] × (η,y₁] Q₂ := (η,x₁] × (y₁,y₂] Q₃ := (x₂, 1 − η] × (y₁,y₂] Q₄ := (η, 1 − η] × (y₂, 1/η].

Now, on the one hand we have

lim sup µn(W) ≤ lim sup µn(D) = µ(D), n→∞ n→∞

but on the other hand

||(|)||( )|
|---|---|---|---|---|
|||4||4|
|n→∞ n|n→∞ n|i=1 i|n n→∞|n i=1 i|
|(A.3) (A.4)|4 n→∞ i=1|(A.1) n i|4 i i=1||

⋃ ⋃ lim sup µ (W) = lim sup µ Q ∪ Q ≥ lim sup µ (Q) + lim inf µ Q n→∞

∑ ∑ ≥ µ(Q) + ε + lim inf µ (Q) ≥ µ(Q) + ε + µ(Q) = ε + µ(W)

≥ µ(D) + ε/2,

which evidently is absurd, hence (A.2) holds true.

## Appendix B. An integral

We are going to give a more direct proof of relation (4.7): substituting the explicit expressions for ϕ(x), ϕ +

(x), µ given in equations (1.1), (1.3), (3.3) and performing an
elementary change of variable, we can rewrite it as 2 ∫ 1 ∫ 1[2] −x2/2x w− x2 2 w2 z + (1−w) (1−z) xe = √ dw dz 3/2 1/2

e. (B.1)
2π0 0z (1 − z) Altough it is possible to perform explicitly the integration in the r.h.s. above, it is easier to proceed in a different way. Let {Bt} be a standard Brownian motion and let Ta:= inf{t : Bt= a} be its first passage time: then the law of Tais given by () a −a2/2t P Ta∈ dt = g(a,t) dt, g(a,t) := √ e. 2πt 3/2

By the strong Markov property, for x > 0 and w ∈ (0, 1) we have the equality in law Tx∼ Twx+ T(1−w)x, where we mean that Twxand T(1−w)xare independent. Therefore ∫ 1() () g(x, 1) = dzg wx,z g (1 − w)x, 1 − z, 0 and integrating over w ∈ (0, 1) we get ∫ 1 ∫ 1() () g(x, 1) = dw dzg wx,z g (1 − w)x, 1 − z. (B.2) 0 0 Now observe that relation (B.1) can be written as ∫ 1 ∫ 1 1 − z () () g(x, 1) = dw dz g wx,z g (1 − w)x, 1 − z 0 01 − w

||∫|∫|||
|---|---|---|---|---|
||1|1|||
||0|0|||
|1|1||||
|0|0||||
|1|1||1|w|
|0|w||0|0|

z () () = dw dz g wx,z g (1 − w)x, 1 − z, w and comparing with (B.2) we are left with showing that ∫ ∫ () z () () dw dz 1 − g wx,z g (1 − w)x, 1 − z = 0 w However, the l.h.s. above can be decomposed in ∫ ∫ ∫ ∫ () ()
dw dz... + dw dz... =: I₁ + I₂,

and with a change of variable one easily verifies that I₁ = −I₂.

18 FRANCESCO CARAVENNA

## Appendix C. A uniformity result

We are going to show that ∣ ∫ ∣ ∣ ∫ ∣ ∣ ∣ lim sup sup ∣ dµnΨ(α,x − β) − dµ Ψ(α,x − β) ∣ = 0, (C.1) n→∞ x∈R+ ∣D∞ ∞ ∣ 1−εD1−ε b where we recall that Da:= [0,a) × [0,b) and the function Ψ is defined by () 1 t Ψ(s,t) := √ ϕ √ 1(t≥0). 1 − s 1 − s

Let us consider the fixed domain T := [0, 1 − ε] × R. Here the function Ψ is bounded, √ ‖Ψ‖∞,T= 1/ 2πε, and continuous except on the line t = 0. We can easily build a family of approximations {Ψδ} of Ψ that are bounded and uniformly continuous on the whole T, setting for δ > 0   Ψ(s,t) t ≥ 0 Ψδ(s,t) := Ψ(s, 0) · (1 + t/δ) t ∈ [−δ, 0].   0 t ≤ −δ

Notice that ‖Ψδ‖∞,T= ‖Ψ‖∞,T, and that for (s,t) ∈ T ∣ ∣ ∣Ψ(s,t) − Ψ (s,t)∣ ≤ ‖Ψ‖∞,T1[−δ,0](t). (C.2) δ x Let us introduce for short the notation Ψ (α,β) := Ψ(α,x − β), and analogously for Ψδ. From the triangle inequality we get ∣ ∫ ∣ ∣ ∫ ∣ ∫ ∣ ∣ ∣x x∣ ∣x x∣ ∣ dµnΨ − dµ Ψ ∣ ≤ dµnΨ − Ψδ ∣D∞D∞ ∣D∞ 1−ε 1−ε 1−ε ∣∣ ∫ ∣∣ (C.3) ∫ ∫ ∣ ∣ x x∣x x∣ + dµ ∣Ψ − Ψδ∣ + ∣ dµnΨδ− dµ Ψδ∣. D1∞−ε∣D1∞−εD1∞−ε∣

Using relation (C.2), the first two terms in the r.h.s. above can be estimated by ( () ()) ‖Ψ‖∞,Tµn[0, 1 − ε] × [x,x + δ] + µ [0, 1 − ε] × [x,x + δ].

Since µ is an absolutely continuous and finite measure, its distribution function is uniformly continuous: therefore for every η > 0 we can take δ₀ sufficiently small so that () η sup µ [0, 1 − ε] × [x,x + δ₀] ≤. x∈R+ 4‖Ψ‖∞,T

On the other hand, we know that for every x ≥ 0 () () µn[0, 1 − ε] × [x,x + δ₀] → µ [0, 1 − ε] × [x,x + δ₀] (n → ∞),

+ and this convergence is uniform for x ∈ R, as it can be easily checked. Hence by the triangle inequality we can choose n₀ so large that () η sup sup µn[0, 1 − ε] × [x,x + δ₀] ≤. n≥n0 x∈R+ 2‖Ψ‖∞,T x Finally, observe that for fixed δ₀ the family of functions {Ψ}x∈R+ is equibounded and δ0 equicontinuous: since µn⇒ µ, from a classical result [10, Cor. in §VIII.1] we have that the

third term in the r.h.s. of (C.3) with δ = δ₀ is vanishing as n → ∞ uniformly for x ∈ R +. Therefore we can assume that n₀ has been chosen so large that ∣ ∫ ∫ ∣ ∣ ∣ ∣x x∣ η sup sup ∣ dµnΨδ 0 − dµ Ψδ 0 ∣ ≤. n≥n0 x∈R+ ∣D 1 ∞ −εD1 ∞ −ε ∣ 4

Applying the preceding bounds to equation (C.3) with δ = δ₀, we have shown that for every η > 0 we can find n₀ such that for every n ≥ n₀ ∣ ∫ ∫ ∣ ∣ ∣ ∣x x∣ sup ∣ dµnΨ − dµ Ψ ∣ ≤ η, x∈R+ ∣D1∞−εD1∞−ε∣

## and equation (C.1) is proved.

Acknowledgments

I’m grateful to my Ph.D. supervisor Giambattista Giacomin for his help and suggestions and to Paolo Lorenzoni and Lorenzo Zambotti for their comments on the manuscript. After the submission of this paper I received reference [4] from Ron A. Doney and I would like to thank him for that. I also want to express all my gratitude to the referee for a number of important remarks that led to the improvement of several results.

References

[1] L. Alili and R. A. Doney (1999), *Wiener-Hopf factorization revisited and some applications*, Stoc. Stoc. Rep. 66, 87–102. [2] N. H. Bingham, C. H. Goldie and J. L. Teugels (1989), *Regular variation*, Cambridge University Press. [3] E. Bolthausen (1976), *On a functional central limit theorem for random walks conditioned to stay* *positive*, Ann. Prob. 4, No. 3, 480–485. [4] A. Bryn–Jones and R. A. Doney (2004), *A functional central limit theorem for random walks condi-* *tional to stay non-negative*, M.C.S.S. report. [5] R. A. Doney (1980), *Moments of ladder heights in random walks*, J. Appl. Prob. 17, 248–252. [6] R. A. Doney (1985), *Conditional Limit Theorems for Asymptotically Stable Random Walks*,

Z. Wahrscheinlichkeitstheorie verw. Gebiete 70, 351–360.
[7] R. A. Doney and P. E. Greenwood (1993), *On the joint distribution of ladder variables of random* *walks*, Prob. Theory Rel. Fields 94, 457–472. [8] R. A. Doney (1995), *Spitzer’s condition and ladder variables in random walks*, Prob. Theory Rel. Fields 101, 577–580. [9] R. A. Doney (1997), *One–sided local large deviation and renewal theorems in the case of infinite mean*, Prob. Theory Rel. Fields 107, 451–465. [10] W. Feller (1971), *An Introduction to Probability Theory and Its Applications*, vol. 2, 2nd ed., John Wiley and Sons, New York. [11] B. V. Gnedenko and A. N. Kolmogorov (1954), *Limit distributions for sums of independent random* *variables* (Transl. by K. L. Chung), Addison-Wesley. [12] P. E. Greenwood, E. Omey and J. L. Teugels (1982), *Harmonic renewal measures and bivariate* *domains of attraction in fluctuation theory*, J. Aust. Math. Soc., Ser. A 32, 412–422. [13] D. L. Iglehart (1974), *Functional central limit theorems for random walks conditioned to stay positive*, Ann. Prob. 2, 608–619. [14] R. W. Keener (1992), *Limit theorems for random walks conditioned to stay positive*, Ann. Probab. 20, 801–824. [15] D. Revuz and M. Yor (1994), *Continuous martingales and Brownian motion*, 3rd ed., Springer-Verlag, Berlin. [16] C. Stone (1965), *A local limit theorem for nonlattice multi-dimensional distribution functions*, Ann. Math. Stat. 36, 546–551.

20 FRANCESCO CARAVENNA

[17] C. Stone (1967), *On local and ratio limit theorems*, in *Proc. Fifth Berkeley Symposium Math. Stat.* *Prob.* (ed. J. Neyman), vol. II, part 2, pp. 217–224, Univ. Calif. Press, Berkeley, Ca.

Universita` di Milano-Bicocca, Dipartimento di Matematica e Applicazioni, Edificio U5, via Cozzi 53, 20125 Milano, Italy *and* Laboratoire de Probabilit´es de P 6 & 7 and Universit´e Paris 7, U.F.R. Mathematiques, Case 7012, 2 place Jussieu, 75251 Paris cedex 05, France *Home page:* http://www.matapp.unimib.it/~fcaraven/ *E-mail address*: f.caravenna@sns.it
