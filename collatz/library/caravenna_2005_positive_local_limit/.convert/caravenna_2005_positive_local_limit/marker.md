# A LOCAL LIMIT THEOREM FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE

#### FRANCESCO CARAVENNA

ABSTRACT. We consider a real random walk  $S_n = X_1 + \ldots + X_n$  attracted (without centering) to the normal law: this means that for a suitable norming sequence  $a_n$  we have the weak convergence  $S_n/a_n \Rightarrow \varphi(x) dx$ ,  $\varphi(x)$  being the standard normal density. A local refinement of this convergence is provided by Gnedenko's and Stone's Local Limit Theorems, in the lattice and nonlattice case respectively.

Now let  $C_n$  denote the event  $(S_1 > 0, \ldots, S_n > 0)$  and let  $S_n^+$  denote the random variable  $S_n$  conditioned on  $C_n$ : it is known that  $S_n^+/a_n \Rightarrow \varphi^+(x) \mathrm{d} x$ , where  $\varphi^+(x) := x \exp(-x^2/2) \mathbf{1}_{(x \geq 0)}$ . What we establish in this paper is an equivalent of Gnedenko's and Stone's Local Limit Theorems for this weak convergence. We also consider the particular case when  $X_1$  has an absolutely continuous law: in this case the uniform convergence of the density of  $S_n^+/a_n$  towards  $\varphi^+(x)$  holds under a standard additional hypothesis, in analogy to the classical case. We finally discuss an application of our main results to the asymptotic behavior of the joint renewal measure of the ladder variables process. Unlike the classical proofs of the LLT, we make no use of characteristic functions: our techniques are rather taken from the so-called Fluctuation Theory for random walks.

## <span id="page-0-0"></span>1. Introduction and results

1.1. The nonlattice case. Let  $S_n = X_1 + \ldots + X_n$  be a real random walk attracted (without centering) to the normal law. This means that  $\{X_k\}$  is an IID sequence of real random variables, and for a suitable norming sequence  $a_n$  we have the weak convergence

$$S_n/a_n \Rightarrow \varphi(x) \,\mathrm{d}x \,, \qquad \varphi(x) := \frac{1}{\sqrt{2\pi}} e^{-x^2/2} \,.$$
 (1.1)

This is the case for example when  $\mathbf{E}(X_1) = 0$  and  $\mathbf{E}(X_1^2) =: \sigma^2 \in (0, \infty)$  with  $a_n := \sigma \sqrt{n}$ , by the Central Limit Theorem.

We recall that, by the standard theory of stability [10, §IX.8 & §XVII.5], for equation (1.1) to hold it is necessary and sufficient that  $\mathbf{E}(X_1) = 0$ , that the truncated variance  $V(t) := \mathbf{E}(X_1^2 \mathbf{1}_{(|X_1| \leq t)})$  be slowly varying at  $\infty$  (that is  $V(ct)/V(t) \to 1$  as  $t \to \infty$  for every c > 0) and that the sequence  $a_n$  satisfy the condition  $a_n^2 \sim nV(a_n)$  as  $n \to \infty$ .

For the moment we assume that the law of  $X_1$  is nonlattice, that is not supported in  $(b+c\mathbb{Z})$  for any  $b \in \mathbb{R}, c > 0$ . Then a local refinement of (1.1) is provided by Stone's Local Limit Theorem [16, 17], that in our notations reads as (cf. [2, §8.4])

<span id="page-0-1"></span>
$$a_n \mathbf{P}(S_n \in [x, x+h)) = h \varphi(x/a_n) + o(1) \qquad (n \to \infty),$$
 (1.2)

uniformly for  $x \in \mathbb{R}$  and h in compact sets in  $\mathbb{R}^+$ .

In this paper we consider the asymptotic behavior of the random walk  $\{S_n\}$  conditioned to stay positive. More precisely, let  $\mathcal{C}_n := (S_1 > 0, \dots, S_n > 0)$  and let  $S_n^+$  denote the

<sup>2000</sup> Mathematics Subject Classification. 60G50, 60F05, 60K05.

Key words and phrases. Local Limit Theorem, Random Walks, Renewal Theory, Fluctuation Theory.

random variable  $S_n$  under the conditional probability  $\mathbf{P}(\cdot | \mathcal{C}_n)$ : if (1.1) holds then one has an analogous weak convergence result for  $S_n^+/a_n$ , namely

<span id="page-1-0"></span>
$$S_n^+/a_n \Rightarrow \varphi^+(x) \, \mathrm{d}x \,, \qquad \varphi^+(x) := x \, e^{-x^2/2} \, \mathbf{1}_{(x \ge 0)} \,.$$
 (1.3)

This is an immediate consequence of the fact [13, 3, 6] that, whenever (1.1) holds, the whole process  $\{S_{\lfloor nt \rfloor}/a_n\}_{t \in [0,1]}$  under  $\mathbf{P}(\cdot | \mathcal{C}_n)$  converges weakly as  $n \to \infty$  to the standard Brownian meander process  $\{B_t^+\}_{t \in [0,1]}$ , and  $\varphi^+(x)$  dx is the law of  $B_1^+$ , cf. [15].

Our main result is an analogue of Stone's LLT for the weak convergence (1.3).

<span id="page-1-1"></span>**Theorem 1.** If  $X_1$  is nonlattice and (1.1) holds, then

<span id="page-1-4"></span>
$$a_n \mathbf{P}(S_n \in [x, x+h) \mid \mathcal{C}_n) = h \,\varphi^+(x/a_n) + o(1) \qquad (n \to \infty),$$
(1.4)

uniformly for  $x \in \mathbb{R}$  and h in compact sets in  $\mathbb{R}^+$ .

The main difficulty with respect to the classical case is given by the fact that under the conditional probability  $\mathbf{P}(\cdot | \mathcal{C}_n)$  the increments of the walk  $\{X_k\}$  are no longer independent. This is a major point in that the standard proof of Stone's LLT relies heavily on characteristic functions methods. As a matter of fact, we make no use of characteristic functions: our methods are rather of combinatorial nature, and we make an essential use of the so-called Fluctuation Theory for random walks. The core of our proof consists in expressing the law of  $S_n$  under  $\mathbf{P}(\cdot | \mathcal{C}_n)$  as a suitable mixture of the laws of  $\{S_k\}_{0 \le k \le n}$  under the unconditioned measure  $\mathbf{P}$ , to which Stone's LLT can be applied. Thus our "Positive LLT" is in a sense directly derived from Stone's LLT.

We point out that our methods may in principle be applied to the case when the random walk is attracted to a generic stable law (the analogue of (1.3) in this case is also provided by [6]), so that it should be possible to obtain an equivalent of Theorem 1 in this general setting.

1.2. **The lattice case.** Let us consider now the lattice case: we assume that  $X_1$  is supported in  $(b + c\mathbb{Z})$ , for the least such c. In this case the local version of (1.1) is given by Gnedenko's Local Limit Theorem [2, §8.4], which says that

<span id="page-1-3"></span>
$$\frac{a_n}{c}\mathbf{P}(S_n = bn + cx) = \varphi((bn + cx)/a_n) + o(1) \qquad (n \to \infty),$$
(1.5)

<span id="page-1-2"></span>uniformly for  $x \in \mathbb{Z}$ .

We can derive the local version of (1.3) also in this setting.

**Theorem 2.** If  $X_1$  is lattice with span 1 and (1.1) holds, then

$$\frac{a_n}{c} \mathbf{P}(S_n = bn + cx \mid C_n) = \varphi^+((bn + cx)/a_n) + o(1) \qquad (n \to \infty),$$

uniformly for  $x \in \mathbb{Z}$ .

The proof is omitted since it can be recovered from the proof of Theorem 1 with only slight modifications (some steps are even simpler).

1.3. The density case. When the law of  $X_1$  is absolutely continuous with respect to Lebesgue measure and (1.1) holds, one may ask whether the density of  $S_n/a_n$  converges to  $\varphi(x)$  in some pointwise sense. However, it is easy to build examples [11, §46] satisfying (1.1), such that for every n the density of  $S_n/a_n$  is unbounded in any neighborhood of 0: therefore without some extra—assumption one cannot hope for convergence to hold at each point. Nevertheless, if one looks for the uniform convergence of the density, then there is a simple condition which turns out to be necessary and sufficient.

<span id="page-2-0"></span>**Assumption 1.** The law of  $X_1$  is absolutely continuous, and for some  $k \in \mathbb{N}$  the density  $f_k(x)$  of  $S_k$  is essentially bounded:  $f_k(x) \in L^{\infty}(\mathbb{R}, dx)$ .

It is easy to see that if this assumption holds, then for large n the density  $f_n(x)$  admits a bounded and continuous version. A proof that Assumption 1 yields the uniform convergence of the (continuous versions of the) density of  $S_n/a_n$  towards  $\varphi(x)$ , namely

$$\sup_{x \in \mathbb{R}} \left| a_n f_n(a_n x) - \varphi(x) \right| \to 0 \qquad (n \to \infty),$$

can be found in [11,  $\S46$ ]. On the other side, the necessity of Assumption 1 for the above convergence to hold is evident.

We can derive a completely analogous result for  $S_n^+$ .

**Theorem 3.** Assume that  $X_1$  satisfies Assumption 1, and that (1.1) holds. Then:

- (1)  $S_n^+$  has an absolutely continuous law, whose density  $f_n^+(x)$  is bounded and continuous (except at x = 0) for large n;
- (2) the (continuous version of the) density of  $S_n^+/a_n$  converges uniformly to  $\varphi^+(x)$ :

$$\sup_{x \in \mathbb{R}} \left| a_n f_n^+(a_n x) - \varphi^+(x) \right| \to 0 \qquad (n \to \infty).$$

This Theorem can be proved following very closely the proof of Theorem 1: in fact equation (3.1) in Section 3 provides an explicit expression for  $f_n^+(x)$ , that can be shown to converge to  $\varphi^+(x)$  with the very same arguments given in Section 4.

1.4. Asymptotic behavior of the ladder renewal measure. As a by-product of the Local Limit Theorems described above, we have a result on the asymptotic behavior of the renewal measure of the ladder variables process. For simplicity we take the arithmetic setting, assuming that  $X_1$  is supported by  $\mathbb{Z}$  and it is aperiodic, but everything works similarly in the general lattice and nonlattice cases. The renewal mass function u(n, x) of the ladder variables process is defined for  $n \in \mathbb{N}$ ,  $x \in \mathbb{Z}$  by

<span id="page-2-2"></span><span id="page-2-1"></span>
$$u(n,x) := \sum_{r=0}^{\infty} \mathbf{P}(T_r = n, H_r = x) = \mathbf{P}(n \text{ is a ladder epoch}, S_n = x), \qquad (1.6)$$

where  $\{(T_k, H_k)\}$  is the (strict, ascending) ladder variables process associated to the random walk (the definitions are given in Section 2). Generalizing some earlier result of [14], in [1] it has been shown that, for  $\{x_n\}$  such that  $x_n/a_n \to 0$ ,

$$u(n,x_n) \sim \frac{1}{\sqrt{2\pi} n a_n} U(x_n - 1) \sim \frac{1}{n} \mathbf{P}(S_n = x_n) U(x_n - 1) \qquad (n \to \infty), \qquad (1.7)$$

where  $U(x) := \sum_{r=0}^{\infty} \mathbf{P}(H_r \leq x)$  is the distribution function of the renewal measure associated to the ladder heights process (as a matter of fact, the proof of (1.7) given in [1] is carried out under the assumption that  $\mathbf{E}(X_1^2) < \infty$ , but it can be easily extended to the general case).

<span id="page-3-2"></span>With the methods of the present paper we are able to show that the same relation is valid for  $x = O(a_n)$ , with no further restriction on  $X_1$  other than the validity of (1.1).

<span id="page-3-1"></span>**Theorem 4.** Let  $X_1$  be arithmetic with span 1 and such that equation (1.1) holds. Then for  $x \in \mathbb{Z}$ 

$$u(n,x) = \frac{1}{n} \mathbf{P}(S_n = x) U(x-1) (1 + o(1)) \qquad (n \to \infty),$$
 (1.8)

uniformly for  $x/a_n \in [\varepsilon, 1/\varepsilon]$ , for every fixed  $\varepsilon > 0$ .

The proof of this theorem is a direct consequence of Theorem 2: the details are worked out in Section 2.5.

Notice that in the r.h.s. of (1.8) we could as well write U(x) instead of U(x-1), since  $x \to \infty$  as  $n \to \infty$ . Also observe that putting together equation (1.7) with Theorem 4 one has the stronger result that equation (1.8) holds uniformly for  $x/a_n \in [0, K]$ , for every fixed K > 0.

We point out that Theorem 4 has been obtained also in [4], where the authors study random walks conditioned to stay positive in a different sense.

1.5. Outline of the paper. The exposition is organized as follows: in Section 2 we recall some basic facts on Fluctuation Theory and stable laws, and we set the relative notation; we also give the proof of Theorem 4. The rest of the paper is devoted to the proof of Theorem 1, which has been split in two parts. The first one, in Section 3, contains the core of the proof: using Fluctuation Theory we obtain an alternative expression for the law of  $S_n^+$ , see equation (3.1), and we prove a crucial weak convergence result connected to the renewal measure of the ladder variables process. Then in Section 4 we apply these preliminary results, together with Stone's LLT, to complete the proof. Finally, some minor points have been deferred to the appendix.

## 2. Fluctuation Theory and some applications

<span id="page-3-0"></span>In this section we are going to recall some basic facts about Fluctuation Theory for random walks, especially in connection with the theory of stable laws, and to derive some preliminary results. Standard references on the subject are [10] and [2].

2.1. **Regular variation.** A positive sequence  $d_n$  is said to be regularly varying of index  $\alpha \in \mathbb{R}$  (we denote this by  $d_n \in R_{\alpha}$ ) if  $d_n \sim L_n \, n^{\alpha}$  as  $n \to \infty$ , where  $L_n$  is slowly varying at  $\infty$  in that  $L_{\lfloor tn \rfloor}/L_n \to 1$  as  $n \to \infty$ , for every t > 0. If  $d_n \in R_{\alpha}$  with  $\alpha \neq 0$ , up to asymptotic equivalence we can (and will) always assume [2, Th.1.5.3] that  $d_n = d(n)$ , with  $d(\cdot)$  a continuous, strictly monotone function, whose inverse will be denoted by  $d^{-1}(\cdot)$ . Observe that if  $d_n \in R_{\alpha}$  then  $d^{-1}(n) \in R_{1/\alpha}$  and  $1/d_n \in R_{-\alpha}$ .

<span id="page-3-3"></span>Let us recall two basic facts on regularly varying sequences that will be used a number of times in the sequel. The first one is a uniform convergence property [2, Th.1.2.1]: if  $d_n \in R_{\alpha}$ , then

<span id="page-3-4"></span>
$$d_{|tn|} = t^{\alpha} d_n \left( 1 + o(1) \right) \qquad (n \to \infty), \tag{2.1}$$

uniformly for  $t \in [\varepsilon, 1/\varepsilon]$ , for every fixed  $\varepsilon > 0$ . The second basic fact [2, Prop.1.5.8] is that if  $d_n \in R_\alpha$  with  $\alpha > -1$ , then

$$\sum_{k=1}^{n} d_k \sim \frac{nd_n}{\alpha + 1} \qquad (n \to \infty). \tag{2.2}$$

2.2. Ladder variables and stability. The first (strict ascending) ladder epoch  $T_1$  of a random walk  $S_n = X_1 + \ldots + X_n$  is the first time the random walk enters the positive half line, and the corresponding ladder height  $H_1$  is the position of the walk at that time:

$$T_1 := \inf\{n > 0 : S_n > 0\}$$
  $H_1 := S_{T_1}$ .

Iterating these definitions one gets the following ladder variables: more precisely, for k > 1 one defines inductively

$$T_k := \inf\{n > T_{k-1} : S_n > H_{k-1}\} \qquad H_k := S_{T_k},$$

and for convenience we put  $(T_0, H_0) := (0, 0)$ . The weak ascending ladder variables are defined in a similar way, just replacing > by  $\ge$  in the relations  $(S_n > 0)$  and  $(S_n > H_{k-1})$  above. In the following we will rather consider the weak descending ladder variables  $(\overline{T}_k, \overline{H}_k)$ , which are by definition the weak ascending ladder variables of the walk  $\{-S_n\}$ . Observe that, by the strong Markov property, both  $\{(T_k, H_k)\}_k$  and  $\{(\overline{T}_k, \overline{H}_k)\}_k$  are bidimensional renewal processes, that is random walks on  $\mathbb{R}^2$  with step law supported in the first quadrant.

It is known that  $X_1$  is in the domain of attraction (without centering) of a stable law if and only if  $(T_1, H_1)$  lies in a bivariate domain of attraction, cf. [12, 7, 8]. This fact will play a fundamental role in our derivation: let us specialize it to our setting. By hypothesis  $X_1$  is attracted to the normal law, that is  $S_n/a_n \Rightarrow \varphi(x) dx$ , so that by the standard theory of stability  $a_n \in R_{1/2}$ . We define two sequences  $b_n$ ,  $c_n$  by

<span id="page-4-1"></span><span id="page-4-0"></span>
$$\log \frac{n}{\sqrt{2}} = \sum_{m=1}^{\infty} \frac{\rho_m}{m} e^{-\frac{m}{b_n}} \qquad c_n := a(b_n),$$
 (2.3)

where  $\rho_m := \mathbf{P}(S_m > 0)$ : then  $b_n \in R_2$ ,  $c_n \in R_1$  and we have the weak convergence

$$\left(\frac{T_n}{b_n}, \frac{H_n}{c_n}\right) \Rightarrow Z, \qquad \mathbf{P}\left(Z \in (\mathrm{d}x, \,\mathrm{d}y)\right) = \frac{e^{-1/2x}}{\sqrt{2\pi} \, x^{3/2}} \mathbf{1}_{(x \ge 0)} \,\mathrm{d}x \cdot \delta_1(\mathrm{d}y), \qquad (2.4)$$

where  $\delta_1(\mathrm{d}y)$  denotes the Dirac measure at y=1.

Thus the first ladder epoch  $T_1$  is attracted to the positive stable law of index 1/2, as for the simple random walk case:

$$\frac{T_n}{b_n} \Rightarrow Y, \qquad \mathbf{P}(Y \in \mathrm{d}x) = \frac{e^{-1/2x}}{\sqrt{2\pi} x^{3/2}} \mathbf{1}_{(x \ge 0)} \,\mathrm{d}x,$$

while for  $\{H_k\}$  one has a generalized law of large numbers, with norming sequence  $c_n$ :  $H_n/c_n \Rightarrow 1$  (that is  $H_1$  is relatively stable, cf. [2, §8.8]).

We stress that we choose the sequence  $a_n$  to be increasing, and by (2.3)  $b_n$  and  $c_n$  are increasing too. We also recall that the norming sequence  $b_n$  is sharply linked to the probability tail of the random variable  $T_1$ , by the relation

<span id="page-4-2"></span>
$$\mathbf{P}(T_1 > b_n) \sim \sqrt{\frac{2}{\pi}} \, \frac{1}{n} \,. \tag{2.5}$$

In fact, this condition is necessary and sufficient in order that a sequence  $b_n$  be such that  $T_n/b_n \Rightarrow Y$ , cf. [10, §XIII.6].

**Remark 1.** It has already been noticed that when the step  $X_1$  has finite (nonzero) variance and zero mean,

$$\mathbf{E}(X_1) = 0$$
  $\mathbf{E}(X_1^2) =: \sigma^2 \in (0, \infty),$ 

by the Central Limit Theorem one can take  $a_n = \sigma \sqrt{n}$  in order that equation (1.1) holds. In other words,  $X_1$  is in the normal domain of attraction of the normal law. In this case the first ladder height  $H_1$  is integrable [5] and the behavior of the tail of  $T_1$  is given by

$$\mathbf{P}(T_1 > n) \sim \frac{2\mathbf{E}(H_1)}{\sigma\sqrt{2\pi}} \frac{1}{\sqrt{n}} \qquad (n \to \infty),$$

cf. [10, Th.1 in §XII.7 & Th.1 in §XVIII.5]. This means that also  $T_1$  and  $H_1$  belong to the normal domain of attraction of their respective limit law, and one can take

$$b_n = \frac{\mathbf{E}(H_1)^2}{\sigma^2} n^2 \qquad c_n = \mathbf{E}(H_1) n$$

in order that (2.4) holds (we have used the law of large numbers for  $H_1$  and relation (2.5) for  $T_1$ ).

2.3. An asymptotic result. As an application of the results exposed so far, we derive the asymptotic behavior of  $\mathbf{P}(\mathcal{C}_n)$  as  $n \to \infty$ , which will be needed in the sequel. The connection with Fluctuation Theory is given by the fact that

$$C_n := (S_1 > 0, \dots, S_n > 0) = (\overline{T}_1 > n).$$

In analogy to what we have seen for  $T_1$ , the fact that the random walk is attracted to the normal law implies that  $\overline{T}_1$  lies in the domain of attraction of the positive stable law of index 1/2. Therefore  $\mathbf{P}(\mathcal{C}_n) \in R_{-1/2}$ , and denoting by  $\psi(t) := \mathbf{E}(\exp(-t\overline{T}_1))$  the Laplace transform of  $\overline{T}_1$ , by standard Tauberian theorems [10, Ex.(c) in §XIII.5] we have that

$$\mathbf{P}(C_n) \sim \frac{1}{\sqrt{\pi}} (1 - \psi(1/n)) \qquad (n \to \infty).$$

Now, for  $\psi(t)$  we have the following explicit expression [10, Th.1 in §XII.7]:

$$-\log(1-\psi(t)) = \sum_{m=1}^{\infty} \frac{\overline{\rho}_m}{m} e^{-mt} = -\log(1-e^{-t}) - \sum_{m=1}^{\infty} \frac{\rho_m}{m} e^{-mt},$$

where  $\overline{\rho}_m := \mathbf{P}(S_m \leq 0)$ . A look to (2.3) then yields the desired asymptotic behavior:

<span id="page-5-2"></span><span id="page-5-1"></span><span id="page-5-0"></span>
$$\mathbf{P}(\mathcal{C}_n) \sim \frac{1}{\sqrt{2\pi}} \frac{b^{-1}(n)}{n} \qquad (n \to \infty).$$
 (2.6)

2.4. **Two combinatorial identities.** The power of Fluctuation Theory for the study of random walks is linked to some fundamental identities. The most famous one is the so-called Duality Lemma [10, §XII] which can be expressed as

$$\mathbf{P}(n \text{ is a ladder epoch}, S_n \in dx) = \mathbf{P}(C_n, S_n \in dx),$$
 (2.7)

where by (n is a ladder epoch) we mean of course the disjoint union  $\bigcup_{k\geq 0}(T_k=n)$ , and by  $\mathbf{P}(A,Z\in \mathrm{d}x)$  we denote the finite measure  $B\mapsto \mathbf{P}(A,Z\in B)$ . A second important identity, recently discovered by Alili and Doney [1], will play a fundamental role for us:

$$\mathbf{P}(T_k = n, H_k \in \mathrm{d}x) = \frac{k}{n} \mathbf{P}(H_{k-1} < S_n \le H_k, S_n \in \mathrm{d}x). \tag{2.8}$$

We point out that both the above identities are of purely combinatorial nature, in the sense that they can be proved by relating the events on the two sides with suitable one to one, measure preserving transformations on the sample paths space.

<span id="page-6-1"></span>2.5. **Proof of Theorem 4.** We recall that by hypothesis  $\varepsilon$  is a fixed positive number. We start from the definition (1.6) of u(n,x): applying the Duality Lemma (2.7) we get

$$u(n,x) = \mathbf{P}(\mathcal{C}_n, S_n = x) = \mathbf{P}(\mathcal{C}_n) \mathbf{P}(S_n = x \mid \mathcal{C}_n).$$
(2.9)

Observe that

<span id="page-6-3"></span><span id="page-6-2"></span>
$$\inf_{z \in [\varepsilon, 1/\varepsilon]} \varphi^+(z) > 0 \qquad \inf_{z \in [\varepsilon, 1/\varepsilon]} \varphi(z) > 0,$$

which implies that both Theorem 2 and Gnedenko's LLT (1.5) hold also in a ratio sense, namely

$$\mathbf{P}(S_n = x \mid \mathcal{C}_n) = \frac{1}{a_n} \varphi^+(x/a_n) (1 + o(1)) \qquad (n \to \infty)$$

$$\mathbf{P}(S_n = x) = \frac{1}{a_n} \varphi(x/a_n) (1 + o(1)) \qquad (n \to \infty),$$

uniformly for  $x/a_n \in [\varepsilon, 1/\varepsilon]$ . Since  $\varphi^+(z) = \sqrt{2\pi} z \varphi(z)$  for z > 0, it follows that

$$\mathbf{P}(S_n = x \mid \mathcal{C}_n) = \sqrt{2\pi} \, \frac{x}{a_n} \, \mathbf{P}(S_n = x) \, (1 + o(1)) \qquad (n \to \infty) \,, \tag{2.10}$$

uniformly for  $x/a_n \in [\varepsilon, 1/\varepsilon]$ .

The asymptotic behavior of  $\mathbf{P}(\mathcal{C}_n)$  is given by (2.6), and comparing equation (1.8) with (2.10) and (2.9) we are left with proving that

$$U(x) = x \frac{b^{-1}(n)}{a(n)} (1 + o(1)) \qquad (n \to \infty),$$

uniformly for  $x/a_n \in [\varepsilon, 1/\varepsilon]$ . We recall that U(x) is the distribution function of the renewal measure associated to the ladder height process  $\{H_k\}$ , which is relatively stable, since  $H_n/c_n \Rightarrow 1$  as  $n \to \infty$ . Then Theorem 8.8.1 in [2] gives that  $U(x) \sim c^{-1}(x)$  as  $x \to \infty$ , hence it rests to show that

$$\frac{x}{c^{-1}(x)} \frac{b^{-1}(n)}{a(n)} \to 1 \qquad (n \to \infty),$$

uniformly for  $x/a_n \in [\varepsilon, 1/\varepsilon]$ , or equivalently, setting  $x = z a_n$ , that

$$\frac{z b^{-1}(n)}{c^{-1}(z a(n))} \to 1 \qquad (n \to \infty),$$

uniformly for  $z \in [\varepsilon, 1/\varepsilon]$ . However, as  $c^{-1}(\cdot) \in R_1$ , by (2.1) we have that

$$c^{-1}(z a(n)) \sim z c^{-1}(a(n)) \qquad (n \to \infty),$$

uniformly for  $z \in [\varepsilon, 1/\varepsilon]$ , and the proof is completed observing that  $c^{-1}(a(n)) = b^{-1}(n)$ , by the definition (2.3) of  $c_n$ .

## 3. Proof of Theorem 1: first part

<span id="page-6-0"></span>3.1. A fundamental expression. We are going to use Fluctuation Theory to express the law of  $S_n^+$  in a more useful way. For x > 0 and n > 1 we have

$$n \mathbf{P}(C_n, S_n \in dx) \stackrel{(2.7)}{=} n \mathbf{P}(n \text{ is a ladder epoch, } S_n \in dx)$$
$$= \sum_{r=1}^{\infty} n \mathbf{P}(T_r = n, S_n \in dx) \stackrel{(2.8)}{=} \sum_{r=1}^{\infty} r \mathbf{P}(H_{r-1} < x \le H_r, S_n \in dx),$$

where we have used both the combinatorial identities [\(2.7\)](#page-5-0), [\(2.8\)](#page-5-2). With a simple manipulation we get

$$\sum_{r=1}^{\infty} r \mathbf{P} (H_{r-1} < x \le H_r, S_n \in dx) = \sum_{r=1}^{\infty} \sum_{k=0}^{r-1} \mathbf{P} (H_{r-1} < x \le H_r, S_n \in dx)$$
$$= \sum_{k=0}^{\infty} \sum_{r=k+1}^{\infty} \mathbf{P} (H_{r-1} < x \le H_r, S_n \in dx) = \sum_{k=0}^{\infty} \mathbf{P} (H_k < x, S_n \in dx),$$

and using the Markov property

$$\mathbf{P}\big(H_k < x, \, S_n \in \mathrm{d}x\big) = \sum_{m=0}^{n-1} \int_{[0,x)} \mathbf{P}\big(T_k = m, \, H_k \in \mathrm{d}z\big) \, \mathbf{P}\big(S_{n-m} \in \mathrm{d}x - z\big) \,.$$

In conclusion we obtain the following relation (which is essentially the same as equation (10) in [\[1\]](#page-18-9)):

$$\mathbf{P}(S_{n}/a_{n} \in dx \mid \mathcal{C}_{n})$$

$$= \frac{1}{n\mathbf{P}(\mathcal{C}_{n})} \sum_{m=0}^{n-1} \int_{[0,a_{n}x)} \left( \sum_{k=0}^{\infty} \mathbf{P}(T_{k} = m, H_{k} \in dz) \right) \mathbf{P}(S_{n-m} \in a_{n} dx - z)$$

$$= \frac{b^{-1}(n)}{n\mathbf{P}(\mathcal{C}_{n})} \int_{[0,1)\times[0,x)} d\mu_{n}(\alpha,\beta) \mathbf{P}\left(\frac{S_{\lfloor n(1-\alpha)\rfloor}}{a_{n}} \in dx - \beta\right), \tag{3.1}$$

where µ<sup>n</sup> is the finite measure on [0, 1) × [0,∞) defined by

<span id="page-7-1"></span><span id="page-7-0"></span>
$$\mu_n(A) := \frac{1}{b^{-1}(n)} \sum_{k=0}^{\infty} \mathbf{P}\left(\left(\frac{T_k}{n}, \frac{H_k}{a_n}\right) \in A\right), \tag{3.2}$$

for <sup>n</sup> <sup>∈</sup> <sup>N</sup> and for any Borel set <sup>A</sup> <sup>⊆</sup> [0, 1)×[0,∞). Notice that <sup>µ</sup><sup>n</sup> is nothing but a suitable rescaling of the renewal measure associated to the ladder variables process. Also observe that the sum defining µ<sup>n</sup> can be stopped at k = n − 1, since by definition T<sup>k</sup> ≥ k for every k; hence µ<sup>n</sup> is indeed a finite measure.

Before proceeding, we would like to stress the importance of equation [\(3.1\)](#page-7-0), which is in a sense the core of our proof. The reason is that in the r.h.s. the conditioning on C<sup>n</sup> has disappeared: we are left with a mixture, governed by the measure µn, of the laws of {S⌊n(1−α)⌋}α∈[0,1) without conditioning, and the asymptotic behavior of these laws can be controlled with Stone's Local Limit Theorem [\(1.2\)](#page-0-1) (if we exclude the values of α close to 1).

In the following subsection we study the asymptotic behavior of the sequence of measures {µn}, and in the next section we put together these preliminary results to conclude the proof of Theorem [1.](#page-1-1)

3.2. A weak convergence result. We are going to show that as n → ∞ the sequence of measure {µn} converges weakly to the finite measure µ defined by

<span id="page-7-2"></span>
$$\mu(A) := \int_A d\alpha \, d\beta \, \frac{\beta}{\sqrt{2\pi} \, \alpha^{3/2}} \, e^{-\beta^2/2\alpha} \,, \tag{3.3}$$

for any Borel set A ⊆ [0, 1)×[0,∞) (it is easy to check that µ is really a finite measure, see below). Since we are not dealing with probability measures, we must be most precise: we mean weak convergence with respect to the class C<sup>b</sup> of bounded and continuous functions on  $\mathbb{R}^2$ :  $\mu_n \Rightarrow \mu$  iff  $\int h \, d\mu_n \to \int h \, d\mu$  for every  $h \in C_b$ . If we introduce the distribution functions  $F_n$ , F of the measures  $\mu_n$ ,  $\mu$ :

$$F_n(a,b) := \mu_n([0,a] \times [0,b]) \qquad F(a,b) := \mu([0,a] \times [0,b]),$$

then proving that  $\mu_n \Rightarrow \mu$  as  $n \to \infty$  is equivalent to showing that  $F_n(a,b) \to F(a,b)$  for every  $(a,b) \in [0,1] \times [0,\infty]$  (notice that  $\infty$  is included, because the total mass of  $\mu_n$  is not fixed).

<span id="page-8-2"></span>**Proposition 5.** The sequence of measures  $\{\mu_n\}$  converges weakly to the measure  $\mu$ .

*Proof.* We start checking the convergence of the total mass:

$$F_n(1,\infty) = \frac{1}{b^{-1}(n)} \sum_{k=0}^{\infty} \mathbf{P}(T_k \le n) =: \frac{1}{b^{-1}(n)} G(n),$$

where G(n) is the distribution function of the renewal measure associated to the ladder epochs process  $\{T_k\}$ . There is a sharp link between the asymptotic behavior as  $n \to \infty$  of G(n) and that of  $\mathbf{P}(T_1 > n)$ , given by [10, Lem. in §XIV.3]:

<span id="page-8-3"></span>
$$G(n) \sim \frac{2}{\pi} \frac{1}{\mathbf{P}(T_1 > n)} \qquad (n \to \infty).$$
 (3.4)

Since from relation (2.5) we have that

<span id="page-8-1"></span>
$$\mathbf{P}(T_1 > n) \sim \sqrt{\frac{2}{\pi}} \frac{1}{b^{-1}(n)} \qquad (n \to \infty),$$

it follows that  $F_n(1,\infty) \to \sqrt{2/\pi}$  as  $n \to \infty$ . On the other hand, the check that  $F(1,\infty) = \sqrt{2/\pi}$  is immediate:

$$F(1,\infty) = \frac{1}{\sqrt{2\pi}} \int_0^1 d\alpha \, \frac{1}{\alpha^{3/2}} \int_0^\infty d\beta \, \beta \, e^{-\beta^2/2\alpha} = \frac{1}{\sqrt{2\pi}} \int_0^1 d\alpha \, \frac{1}{\sqrt{\alpha}} = \sqrt{\frac{2}{\pi}} \,.$$

Since the total mass converges, we claim that it suffices to show that

$$\liminf_{n \to \infty} \mu_n ((a_1, a_2] \times (b_1, b_2]) \ge \mu ((a_1, a_2] \times (b_1, b_2])$$
(3.5)

for all  $0 < a_1 < a_2 < 1$ ,  $0 < b_1 < b_2 < \infty$ , and weak convergence will be proved. The (simple) proof of this claim can be found in Appendix A.

Directly from the definition of  $\mu_n$  we have

$$\mu_n((a_1, a_2] \times (b_1, b_2]) = \frac{1}{b^{-1}(n)} \sum_{k=0}^{\infty} \mathbf{P}\left(\frac{T_k}{n} \in (a_1, a_2], \frac{H_k}{a_n} \in (b_1, b_2]\right)$$

We simply restrict the sum to the set of k such that  $k/b^{-1}(n) \in (b_1 + \varepsilon, b_2 - \varepsilon]$ ,  $\varepsilon$  being a small fixed positive number, getting

<span id="page-8-0"></span>
$$\mu_n((a_1, a_2] \times (b_1, b_2]) \ge \frac{1}{b^{-1}(n)} \sum_{s \in \frac{\mathbb{Z}}{b^{-1}(n)} \cap (b_1 + \varepsilon, b_2 - \varepsilon]} \xi_n(s),$$
 (3.6)

where

$$\xi_n(s) := \mathbf{P}\left(\frac{T_{\lfloor sb^{-1}(n)\rfloor}}{n} \in (a_1, a_2], \frac{H_{\lfloor sb^{-1}(n)\rfloor}}{a_n} \in (b_1, b_2]\right).$$

By the definition (2.3) of  $c_n$ , we have that  $a_n = c(b^{-1}(n))$ : then, using the weak convergence (2.4) and the uniform convergence property of regularly varying sequences (2.1), it is not difficult to check that

$$\xi_n(s) \to \mathbf{P}\left(Y \in \left(\frac{a_1}{s^2}, \frac{a_2}{s^2}\right]\right) =: \xi(s) \qquad (n \to \infty),$$

uniformly for  $s \in (b_1 + \varepsilon, b_2 - \varepsilon]$ .

Observe that the term in the r.h.s. of (3.6) is a Riemann sum of the function  $\xi_n(s)$  over the bounded interval  $(b_1 + \varepsilon, b_2 - \varepsilon]$ . Since the sequence of functions  $\{\xi_n(s)\}$  is clearly equibounded and converges uniformly to  $\xi(s)$ , it is immediate to check that the r.h.s. of (3.6) does converge to the integral of  $\xi(s)$  over  $(b_1 + \varepsilon, b_2 - \varepsilon]$ . Therefore

$$\lim_{n \to \infty} \inf \mu_n \left( (a_1, a_2] \times (b_1, b_2] \right) \ge \int_{b_1 + \varepsilon}^{b_2 - \varepsilon} ds \, \mathbf{P} \left( Y \in \left( \frac{a_1}{s^2}, \frac{a_2}{s^2} \right] \right) \\
= \int_{b_1 + \varepsilon}^{b_2 - \varepsilon} ds \int_{a_1/s^2}^{a_2/s^2} dz \, \frac{e^{-1/2z}}{\sqrt{2\pi} z^{3/2}} = \int_{b_1 + \varepsilon}^{b_2 - \varepsilon} ds \int_{a_1}^{a_2} dt \, \frac{s \, e^{-s^2/2t}}{\sqrt{2\pi} t^{3/2}} \\
= \mu \left( (a_1, a_2] \times (b_1 + \varepsilon, b_2 - \varepsilon) \right),$$

<span id="page-9-0"></span>and letting  $\varepsilon \to 0$  relation (3.5) follows.

## 4. Proof of Theorem 1: second part

4.1. **General strategy.** Now we are ready to put together the results obtained in the last section. We start by rephrasing relation (1.4), which is our final goal, in terms of  $S_n/a_n$ , a form that is more convenient for our purposes: we have to prove that

$$\forall K > 0 \quad \limsup_{n \to \infty} a_n \left[ \sup_{x \in \mathbb{R}^+, h \le K/a_n} \left| \mathbf{P} \left( S_n / a_n \in x + I_h \mid \mathcal{C}_n \right) - h \varphi^+(x) \right| \right] = 0, \quad (4.1)$$

where  $I_h := [0, h)$ , and  $x + I_h := [x, x + h)$ .

Altough the idea behind the proof is quite simple, our arguments depend on an approximation parameter  $\varepsilon$  and there are a number of somewhat technical points. In order to keep the exposition as transparent as possible, it is convenient to introduce the following notation: given two real functions  $f(n,x,h,\varepsilon)$  and  $g(n,x,h,\varepsilon)$  of the variables  $n\in\mathbb{N}$ ,  $x\in\mathbb{R}^+$ ,  $h\in\mathbb{R}^+$  and  $\varepsilon\in(0,1)$ , we say that  $f\stackrel{\star}{\sim} g$  if and only if

$$\forall K > 0 \quad \limsup_{\varepsilon \to 0} \limsup_{n \to \infty} a_n \left[ \sup_{x \in \mathbb{R}^+, h \le K/a_n} \left| f(n, x, h, \varepsilon) - g(n, x, h, \varepsilon) \right| \right] = 0.$$

With this terminology we can reformulate (4.1) as

<span id="page-9-4"></span><span id="page-9-2"></span>
$$\mathbf{P}(S_n/a_n \in x + I_h \mid \mathcal{C}_n) \stackrel{\star}{\sim} h \varphi^+(x). \tag{4.2}$$

<span id="page-9-1"></span>

To obtain a more explicit expression of the l.h.s. of (4.2), we resort to equation (3.1): with an easy integration we get

<span id="page-9-3"></span>
$$\mathbf{P}(S_n/a_n \in x + I_h \mid \mathcal{C}_n) = \frac{b^{-1}(n)}{n\mathbf{P}(\mathcal{C}_n)} \int_{D_1^{x+h}} d\mu_n(\alpha, \beta) \, \widehat{G}_n^{x,h}(\alpha, \beta) \,, \tag{4.3}$$

where we have introduced the notation  $D_a^b := [0, a) \times [0, b)$ , and

$$\widehat{G}_n^{x,h}(\alpha,\beta) := \mathbf{P}\left(\frac{S_{\lfloor n(1-\alpha)\rfloor}}{a_n} \in \left\{ (x-\beta) + I_h \right\} \cap [0,\infty) \right). \tag{4.4}$$

In order to determine the asymptotic behavior of the r.h.s. of (4.3), we recall that:

• from (2.6) we have

<span id="page-10-4"></span><span id="page-10-1"></span>
$$\frac{b^{-1}(n)}{n\mathbf{P}(\mathcal{C}_n)} \to \sqrt{2\pi}\,;$$

- from Proposition 5 we have that  $\mu_n \Rightarrow \mu$ ;
- from Stone's LLT (1.2) it follows that, for large n,  $\widehat{G}_{n}^{x,h}(\alpha,\beta)$  is close to

<span id="page-10-0"></span>
$$\mathcal{G}^{x,h}(\alpha,\beta) := h \frac{1}{\sqrt{1-\alpha}} \varphi\left(\frac{x-\beta}{\sqrt{1-\alpha}}\right),$$
 (4.5)

where we have used that  $a_{n(1-\alpha)} \sim \sqrt{1-\alpha} \ a_n$  as  $n \to \infty$ , by (2.1).

In fact, the rest of this section is devoted to showing that

$$\mathbf{P}(S_n/a_n \in x + I_h \mid \mathcal{C}_n) \stackrel{\star}{\sim} \sqrt{2\pi} \int_{D_1^x} d\mu(\alpha, \beta) \, \mathcal{G}^{x,h}(\alpha, \beta) \,. \tag{4.6}$$

It may not be a priori obvious whether this coincides with our goal (4.2), that is whether

$$\varphi^{+}(x) = \sqrt{2\pi} \int_{D_{x}^{*}} d\mu(\alpha, \beta) \frac{1}{\sqrt{1-\alpha}} \varphi\left(\frac{x-\beta}{\sqrt{1-\alpha}}\right). \tag{4.7}$$

Indeed this relation holds true: in fact (4.6) implies the weak convergence of  $S_n/a_n$  under  $\mathbf{P}(\cdot | \mathcal{C}_n)$  towards a limiting law with the r.h.s. of (4.7) as density, and we already know from (1.3) that  $S_n/a_n$  under  $\mathbf{P}(\cdot | \mathcal{C}_n)$  converges weakly to  $\varphi^+(x) \, \mathrm{d}x$ . Anyway, a more direct verification of (4.7) is also given in Appendix B.

Thus we are left with proving (4.6), or equivalently

$$\int_{D_1^{x+h}} d\mu_n(\alpha,\beta) \ \widehat{G}_n^{x,h}(\alpha,\beta) \ \stackrel{\star}{\sim} \ \int_{D_1^x} d\mu(\alpha,\beta) \ \mathcal{G}^{x,h}(\alpha,\beta).$$

Since  $\stackrel{\star}{\sim}$  is an equivalence relation, this will be done through a sequence of intermediate equivalences:

$$\int_{D_1^{x+h}} d\mu_n \ \widehat{G}_n^{x,h} \ \stackrel{\star}{\sim} \ \dots \ \stackrel{\star}{\sim} \ \dots \ \stackrel{\star}{\sim} \ \dots \ \stackrel{\star}{\sim} \ \int_{D_1^x} d\mu \ \mathcal{G}^{x,h} ,$$

and for ease of exposition the proof has been accordingly split in four steps. The idea is quite simple: we first restrict the domain from  $D_1^{x+h}$  to  $D_{1-\varepsilon}^x$  (steps 1–2), then we will be able to apply Stone's LLT and Proposition 5 to pass from  $(\widehat{G}_n^{x,h}, \mu_n)$  to  $(\mathcal{G}^{x,h}, \mu)$  (step 3), and finally we come back to the domain  $D_1^x$  (step 4).

Before proceeding, we define a slight variant  $G_n^{x,h}$  of  $\widehat{G}_n^{x,h}$ :

<span id="page-10-3"></span>
$$G_n^{x,h}(\alpha,\beta) := \mathbf{P}\left(\frac{S_{\lfloor n(1-\alpha)\rfloor}}{a_n} \in (x-\beta) + I_h\right)$$
 (4.8)

<span id="page-10-2"></span>(notice that we have simply removed the set  $[0, \infty)$ , see (4.4)) and we establish a preliminary lemma.

**Lemma 6.** For every K > 0 there exists a positive constant C = C(K) such that

$$G_n^{x,h}(\alpha,\beta) \le \frac{\mathtt{C}}{a_{\lfloor (1-\alpha)n\rfloor}} \qquad \forall n \in \mathbb{N}, \ \forall x,\beta \in \mathbb{R}, \ \forall \alpha \in [0,1), \ \forall h \le K/a_n,$$

and the same relation holds also for  $\widehat{G}_n^{x,h}(\alpha,\beta)$ .

<span id="page-11-4"></span>*Proof.* Since by definition  $\widehat{G}_n^{x,h}(\alpha,\beta) \leq G_n^{x,h}(\alpha,\beta)$ , it suffices to prove the relation for  $G_n^{x,h}$ . However, this is a simple consequence of Stone's LLT (1.2), that we can rewrite in terms of  $S_n/a_n$  as

$$\forall K > 0 \quad \limsup_{l \to \infty} a_l \left[ \sup_{y \in \mathbb{R}, h' < K/a_l} \left| \mathbf{P} \left( S_l / a_l \in y + I_{h'} \right) - h' \varphi(y) \right| \right] = 0.$$
 (4.9)

In fact from this relation, using the triangle inequality and the fact that  $\sup_{x \in \mathbb{R}} |\varphi(x)| < \infty$ , it follows easily that for every K > 0

<span id="page-11-0"></span>
$$a_l \mathbf{P}(S_l/a_l \in y + I_{h'}) \le \mathbf{C} \qquad \forall l \in \mathbb{N}, \ \forall y \in \mathbb{R}, \ \forall h' \le K/a_l,$$
 (4.10)

<span id="page-11-3"></span>for some positive constant C = C(K). Now it suffices to observe that  $G_n^{x,h}$  can be written as

$$G_n^{x,h}(\alpha,\beta) = \mathbf{P}\left(\frac{S_{\lfloor n(1-\alpha)\rfloor}}{a_{\lfloor n(1-\alpha)\rfloor}} \in \frac{a_n}{a_{\lfloor n(1-\alpha)\rfloor}}(x-\beta) + I_{\frac{h a_n}{a_{\lfloor n(1-\alpha)\rfloor}}}\right), \tag{4.11}$$

so that we can apply (4.10) with  $l = |n(1 - \alpha)|$  and analogous substitutions.

4.2. **First step.** In the first intermediate equivalence we pass from the domain  $D_1^{x+h}$  to  $D_{1-\varepsilon}^{x+h}$ , that is we are going to show that

$$\int_{D_1^{x+h}} d\mu_n \, \widehat{G}_n^{x,h} \stackrel{\star}{\sim} \int_{D_{1-\varepsilon}^{x+h}} d\mu_n \, \widehat{G}_n^{x,h} \, .$$

This means by definition that for every K > 0

<span id="page-11-2"></span><span id="page-11-1"></span>
$$\limsup_{\varepsilon \to 0} \limsup_{n \to \infty} R_n^{\varepsilon} = 0, \qquad (4.12)$$

where  $R_n^{\varepsilon} := \sup_{\{x \in \mathbb{R}^+, h \leq K/a_n\}} r_n^{\varepsilon}(x, h)$  and

$$r_n^{\varepsilon}(x,h) := a_n \int_{[1-\varepsilon,1)\times[0,x+h)} d\mu_n(\alpha,\beta) \ \widehat{G}_n^{x,h}(\alpha,\beta).$$

Applying Lemma 6 and enlarging the domain of integration, we get

$$R_{n}^{\varepsilon} \leq C a_{n} \int_{[1-\varepsilon,1)\times[0,\infty)} d\mu_{n}(\alpha,\beta) \frac{1}{a_{\lfloor(1-\alpha)n\rfloor}}$$

$$= C a_{n} \sum_{m=\lfloor(1-\varepsilon)n\rfloor}^{n-1} \left[ \frac{1}{b^{-1}(n)} \sum_{k=0}^{\infty} \mathbf{P}(T_{k}=m) \right] \frac{1}{a_{n-m}}$$

$$= C \frac{a_{n}}{b^{-1}(n)} \sum_{m=\lfloor(1-\varepsilon)n\rfloor}^{n-1} \frac{u(m)}{a_{n-m}},$$

$$(4.13)$$

where in the second line we have applied the definition (3.2) of  $\mu_n$ , and in the third line we have introduced  $u(m) := \sum_{k=0}^{\infty} \mathbf{P}(T_k = m)$ , which is the mass function of the renewal measure associated to the ladder epochs process  $\{T_k\}$ . In the proof of Proposition 5 we have encountered the asymptotic behavior of the distribution function  $G(n) := \sum_{m=1}^{n} u(m)$ , see (3.4). The corresponding local asymptotic behavior for u(m) follows since the sequence u(m) is decreasing in m (this is a simple consequence of the Duality Lemma (2.7), see also [9, Th.4]): hence

$$u(m) \sim \frac{1}{\pi} \frac{1}{m \mathbf{P}(T_1 > m)} \sim \frac{1}{\sqrt{2\pi}} \frac{b^{-1}(m)}{m} \qquad (m \to \infty),$$

having used (2.5). It follows that  $u(m) \leq C_1 b^{-1}(m)/m$  for every m, for some positive constant  $C_1$ . Recalling that  $b^{-1}(\cdot)$  is increasing, from (4.13) we get

$$\begin{split} R_n^{\varepsilon} &\leq \mathtt{C} \, C_1 \frac{a_n}{b^{-1}(n)} \sum_{m = \lfloor (1 - \varepsilon)n \rfloor}^{n-1} \frac{b^{-1}(m)}{m \, a_{n-m}} \\ &\leq \mathtt{C} C_1 \frac{a_n}{\lfloor (1 - \varepsilon)n \rfloor} \sum_{k=1}^{\lfloor \varepsilon n \rfloor} \frac{1}{a_k} \leq \mathtt{C} C_1 C_2 \frac{\varepsilon}{1 - \varepsilon} \frac{a_n}{a_{\lfloor \varepsilon n \rfloor}}, \end{split}$$

for some positive constant  $C_2$ : in the last inequality we have used (2.2), since  $a_n \in R_{1/2}$ . Now from (2.1) we have that  $a_n/a_{|\varepsilon n|} \to 1/\sqrt{\varepsilon}$  as  $n \to \infty$ , hence

$$\limsup_{n \to \infty} R_n^{\varepsilon} \le C \frac{\sqrt{\varepsilon}}{1 - \varepsilon},$$

with  $C := CC_1C_2$ , and (4.12) follows.

4.3. **Second step.** Now we show that we can restrict the domain from  $D_{1-\varepsilon}^{x+h}$  to  $D_{1-\varepsilon}^x$ :

$$\int_{D_{1-\varepsilon}^{x+h}} d\mu_n \,\, \widehat{G}_n^{x,h} \,\, \stackrel{\star}{\sim} \,\, \int_{D_{1-\varepsilon}^x} d\mu_n \,\, \widehat{G}_n^{x,h} \,\, = \,\, \int_{D_{1-\varepsilon}^x} d\mu_n \,\, G_n^{x,h} \,,$$

where the equality simply follows from the fact that by definition (see (4.4) and (4.8))

<span id="page-12-0"></span>
$$\widehat{G}_n^{x,h}(\alpha,\beta) = G_n^{x,h}(\alpha,\beta)$$
 for  $\beta \le x$ .

We have to show that for every K > 0

$$\limsup_{\varepsilon \to 0} \limsup_{n \to \infty} Q_n^{\varepsilon} = 0, \qquad (4.14)$$

where  $Q_n^{\varepsilon} := \sup_{\{x \in \mathbb{R}^+, h \le K/a_n\}} q_n^{\varepsilon}(x, h)$  and

$$q_n^{\varepsilon}(x,h) := a_n \int_{[0,1-\varepsilon)\times[x,x+h)} \mathrm{d}\mu_n(\alpha,\beta) \ \widehat{G}_n^{x,h}(\alpha,\beta) \,.$$

From Lemma 6 and from the fact that  $a_n$  is increasing we easily get

$$q_n^\varepsilon(x,h) \leq \mathtt{C} \; \frac{a_n}{a_{|\varepsilon n|}} \; \mu_n \big( [0,1-\varepsilon) \times [x,x+h) \big) \, .$$

As  $a_n \in R_{1/2}$ , we have  $a_n/a_{\lfloor \varepsilon n \rfloor} \to 1/\sqrt{\varepsilon}$  as  $n \to \infty$  by (2.1), hence for fixed  $\varepsilon > 0$  we can find a positive constant  $C_1 = C_1(\varepsilon)$  such that for all  $n \in \mathbb{N}$ 

$$q_n^{\varepsilon}(x,h) \le \mathsf{C} C_1 \, \mu_n \big( [0,1-\varepsilon) \times [x,x+h) \big) \, .$$

However the term in the r.h.s. can be easily estimated: using the definition (3.2) of  $\mu_n$ , for  $h \leq K/a_n$  we get

$$\mu_n([0, 1 - \varepsilon) \times [x, x + h)) = \frac{1}{b^{-1}(n)} \sum_{k=0}^{\infty} \mathbf{P}(T_k < (1 - \varepsilon)n, H_k \in [a_n x, a_n x + a_n h))$$

$$\leq \frac{1}{b^{-1}(n)} \sum_{k=0}^{\infty} \mathbf{P}(H_k \in [a_n x, a_n x + K)) \leq \frac{1}{b^{-1}(n)} \sup_{z \in \mathbb{R}^+} U([z, z + K)),$$

where  $U(\mathrm{d}x) := \sum_{k=0}^{\infty} \mathbf{P}(H_k \in \mathrm{d}x)$  is the renewal measure associated to the ladder heights process  $\{H_k\}$ , that we have already encountered in the proof of Theorem 4. Notice that

$$\forall K > 0$$
  $\sup_{z \in \mathbb{R}^+} U([z, z + K)) =: C_2 < \infty,$ 

which holds whenever  $\{H_k\}$  is a transient random walk, cf. [10, Th.1 in §VI.10]. Thus for every fixed  $\varepsilon > 0$ 

$$Q_n^{\varepsilon} = \sup_{x \in \mathbb{R}^+, h \le K/a_n} q_n^{\varepsilon}(x, h) \le \mathsf{C}C_1 C_2 \frac{1}{b^{-1}(n)} \to 0 \qquad (n \to \infty),$$

and (4.14) follows.

4.4. **Third step.** This is the central step: we prove that

$$\int_{D_1^x} d\mu_n G_n^{x,h} \stackrel{\star}{\sim} \int_{D_1^x} d\mu \mathcal{G}^{x,h},$$

that is for every K > 0

<span id="page-13-4"></span><span id="page-13-3"></span>
$$\limsup_{\varepsilon \to 0} \limsup_{n \to \infty} \sup_{x \in \mathbb{R}^+, h \le K/a_n} a_n \left| \int_{D_{1-\varepsilon}^x} d\mu_n G_n^{x,h} - \int_{D_{1-\varepsilon}^x} d\mu \mathcal{G}^{x,h} \right| = 0.$$
 (4.15)

By the triangle inequality

$$a_{n} \left| \int_{D_{1-\varepsilon}^{x}} d\mu_{n} G_{n}^{x,h} - \int_{D_{1-\varepsilon}^{x}} d\mu \mathcal{G}^{x,h} \right|$$

$$\leq a_{n} \int_{D_{1-\varepsilon}^{x}} d\mu_{n} \left| G_{n}^{x,h} - \mathcal{G}^{x,h} \right| + a_{n} \left| \int_{D_{1-\varepsilon}^{x}} d\mu_{n} \mathcal{G}^{x,h} - \int_{D_{1-\varepsilon}^{x}} d\mu \mathcal{G}^{x,h} \right|,$$

$$(4.16)$$

and we study separately the two terms in the r.h.s. above.

First term. With a rough estimate we have

<span id="page-13-2"></span>
$$a_{n} \int_{D_{1-\varepsilon}^{x}} d\mu_{n} \left| G_{n}^{x,h} - \mathcal{G}^{x,h} \right|$$

$$\leq \left[ \sup_{n \in \mathbb{N}} \mu_{n} \left( D_{1}^{\infty} \right) \right] \left( \sup_{(\alpha,\beta) \in D_{1-\varepsilon}^{\infty}} a_{n} \left| G_{n}^{x,h} (\alpha,\beta) - \mathcal{G}^{x,h} (\alpha,\beta) \right| \right),$$

$$(4.17)$$

and notice the prefactor in the r.h.s. is bounded since  $\mu_n(D_1^{\infty}) \to \mu(D_1^{\infty})$ . For the remaining term, we use the triangle inequality and the definition (4.5) of  $\mathcal{G}^{x,h}$ , getting

$$a_{n} \left| G_{n}^{x,h}(\alpha,\beta) - \mathcal{G}^{x,h}(\alpha,\beta) \right|$$

$$\leq \left( \frac{a_{n}}{a_{\lfloor (1-\alpha)n \rfloor}} \right) a_{\lfloor (1-\alpha)n \rfloor} \left| G_{n}^{x,h}(\alpha,\beta) - \frac{h \, a_{n}}{a_{\lfloor (1-\alpha)n \rfloor}} \, \varphi \left( \frac{a_{n} \, (x-\beta)}{a_{\lfloor (1-\alpha)n \rfloor}} \right) \right|$$

$$+ \left( h \, a_{n} \right) \left| \frac{a_{n}}{a_{\lfloor (1-\alpha)n \rfloor}} \, \varphi \left( \frac{a_{n} \, (x-\beta)}{a_{\lfloor (1-\alpha)n \rfloor}} \right) - \frac{1}{\sqrt{1-\alpha}} \, \varphi \left( \frac{x-\beta}{\sqrt{1-\alpha}} \right) \right|.$$

$$(4.18)$$

Let us look at the first term in the r.h.s. above: by the by the uniform convergence property of regularly varying sequences (2.1) we have

<span id="page-13-1"></span><span id="page-13-0"></span>
$$\sup_{\alpha \in (0, 1 - \varepsilon)} \left| \frac{a_n}{a_{|(1 - \alpha)n|}} - \frac{1}{\sqrt{1 - \alpha}} \right| \to 0 \qquad (n \to \infty), \tag{4.19}$$

hence the prefactor is uniformly bounded. For the remaining part, from the expression (4.11) for  $G_n^{x,h}$  it is clear that one can apply Stone's LLT, see (4.9), yielding

$$\sup_{(\alpha,\beta)\in D^{\infty}_{1-\varepsilon},\,x\in\mathbb{R}^{+},\,h\leq K/a_{n}}\,a_{\lfloor(1-\alpha)n\rfloor}\left|G^{x,h}_{n}(\alpha,\beta)-\frac{h\,a_{n}}{a_{\lfloor(1-\alpha)n\rfloor}}\,\varphi\bigg(\frac{a_{n}\,(x-\beta)}{a_{\lfloor(1-\alpha)n\rfloor}}\bigg)\right|\,\,\rightarrow\,\,0$$

as  $n \to \infty$ .

For the second term in the r.h.s. of (4.18), notice that the prefactor  $(h a_n)$  gives no problem since  $h \leq K/a_n$  in our limit. On the other hand, it is easily seen that the absolute value is vanishing as  $n \to \infty$ , uniformly for  $(\alpha, \beta) \in D_{1-\varepsilon}^{\infty}$  and for  $x \in \mathbb{R}^+$ : this is thanks to relation (4.19) and to the fact that the function  $\varphi(x)$  is uniformly continuous. Coming back to equation (4.17), we have shown that

<span id="page-14-1"></span>
$$\limsup_{n \to \infty} \sup_{x \in \mathbb{R}^+, h \le K/a_n} a_n \int_{D_{1-\varepsilon}^x} d\mu_n \left| G_n^{x,h} - \mathcal{G}^{x,h} \right| = 0.$$
 (4.20)

Second term. Using the definition (4.5) of  $\mathcal{G}^{x,h}$ , the second term in the r.h.s. of equation (4.16) can be written as

<span id="page-14-0"></span>
$$a_{n} \left| \int_{D_{1-\varepsilon}^{x}} d\mu_{n} \mathcal{G}^{x,h} - \int_{D_{1-\varepsilon}^{x}} d\mu \mathcal{G}^{x,h} \right|$$

$$= (h a_{n}) \left| \int_{D_{1-\varepsilon}^{\infty}} d\mu_{n} \Psi(\alpha, x - \beta) - \int_{D_{1-\varepsilon}^{\infty}} d\mu \Psi(\alpha, x - \beta) \right|$$

$$(4.21)$$

where we have introduced the shorthand

<span id="page-14-2"></span>
$$\Psi(s,t) := \frac{1}{\sqrt{1-s}} \varphi\left(\frac{t}{\sqrt{1-s}}\right) \mathbf{1}_{(t \ge 0)}.$$

As usual, for us  $(h a_n) \leq K$  and we can thus concentrate on the absolute value in the r.h.s. of (4.21). Observe that, for fixed  $x \geq 0$ , the function  $(\alpha, \beta) \mapsto \Psi(\alpha, x - \beta)$  on the domain  $D_{1-\varepsilon}^{\infty}$  is bounded, and continuous except on the line  $\beta = x$ : since  $\mu_n \Rightarrow \mu$ , it follows that for fixed x the r.h.s. of (4.21) is vanishing as  $n \to \infty$ . However, we would like the convergence to be uniform in  $x \in \mathbb{R}^+$ : this stronger result holds true too, as one can verify by approximating  $\Psi$  with a sequence of uniformly continuous functions (the details are carried out in Appendix C). The net result is

$$\limsup_{n \to \infty} \sup_{x \in \mathbb{R}^+, h \le K/a_n} a_n \left| \int_{D_{1-\varepsilon}^x} d\mu_n \, \mathcal{G}^{x,h} - \int_{D_{1-\varepsilon}^x} d\mu \, \mathcal{G}^{x,h} \right| = 0.$$
 (4.22)

Putting together relations (4.16), (4.20) and (4.22) it is easily seen that (4.15) holds (even without taking the limit in  $\varepsilon$ ), and the step is completed.

## 4.5. Fourth step. We finally show that

$$\int_{D_{1-\varepsilon}^x} d\mu \, \mathcal{G}^{x,h} \stackrel{\star}{\sim} \int_{D_1^x} d\mu \, \mathcal{G}^{x,h} \,,$$

that is, for every K > 0

<span id="page-14-3"></span>
$$\limsup_{\varepsilon \to 0} \limsup_{n \to \infty} \sup_{x \in \mathbb{R}^+, h \le K/a_n} a_n \int_{[1-\varepsilon, 1) \times [0, x)} d\mu(\alpha, \beta) \, \mathcal{G}^{x, h}(\alpha, \beta) = 0.$$
 (4.23)

This is very easy: observe that

$$\mathcal{G}^{x,h}(\alpha,\beta) \le \frac{h}{\sqrt{2\pi}\sqrt{1-\alpha}},$$

as one can check from the explicit expressions for  $\mathcal{G}^{x,h}$  (4.5) and  $\varphi(x)$  (1.1). Hence

$$a_n \int_{[1-\varepsilon,1)\times[0,x)} d\mu(\alpha,\beta) \,\mathcal{G}^{x,h}(\alpha,\beta) \, \leq \, \frac{(ha_n)}{\sqrt{2\pi}} \int_{[1-\varepsilon,1)\times[0,\infty)} d\mu(\alpha,\beta) \frac{1}{\sqrt{1-\alpha}} \,,$$

and (4.23) follows, because the function

$$\{(\alpha,\beta)\mapsto (1-\alpha)^{-1/2}\}\in \mathbb{L}^1(D_1^\infty, d\mu),$$

as on can easily verify. This completes the proof of Theorem 1.

## <span id="page-15-3"></span>APPENDIX A. AN ELEMENTARY FACT

<span id="page-15-0"></span>We prove the claim stated in the proof of Proposition 5, in a slightly more general context. Namely, let  $\mu_n$ ,  $\mu$  be finite measures on the domain  $D := [0,1) \times [0,\infty)$ , with  $\mu(\partial D) = 0$ . Assume that  $\mu_n(D) \to \mu(D)$  as  $n \to \infty$ , and that

$$\liminf_{n \to \infty} \mu_n ((a_1, a_2] \times (b_1, b_2]) \ge \mu ((a_1, a_2] \times (b_1, b_2]), \tag{A.1}$$

for all  $0 < a_1 < a_2 < 1$ ,  $0 < b_1 < b_2 < \infty$ . What we are going to show is that

$$\exists \lim_{n \to \infty} \mu_n ((a_1, a_2] \times (b_1, b_2]) = \mu ((a_1, a_2] \times (b_1, b_2]), \tag{A.2}$$

for all  $0 < a_1 < a_2 < 1$ ,  $0 < b_1 < b_2 < \infty$ , and this implies that  $\mu_n \Rightarrow \mu$ .

Suppose that (A.2) does not hold: then for some rectangle  $Q := (x_1, x_2] \times (y_1, y_2]$  contained in the interior of D and for some  $\varepsilon > 0$  one has

<span id="page-15-2"></span><span id="page-15-1"></span>
$$\limsup_{n \to \infty} \mu_n(Q) \ge \mu(Q) + \varepsilon. \tag{A.3}$$

We introduce for  $\eta \in (0,1/2)$  the rectangle  $W := (\eta, 1 - \eta] \times (\eta, 1/\eta]$ : by choosing  $\eta$  sufficiently small we can assume that  $W \supseteq Q$  and that

<span id="page-15-4"></span>
$$\mu(W) > \mu(D) - \varepsilon/2 \tag{A.4}$$

(we recall that by hypothesis  $\mu(\partial D) = 0$ ). The rectangle W can be easily written as a disjoint union

$$W = Q \cup \bigcup_{i=1}^{4} Q_i \,,$$

where the rectangles  $Q_i$  (whose exact definition however is immaterial) are defined by

$$Q_1 := (\eta, 1 - \eta] \times (\eta, y_1] \qquad Q_2 := (\eta, x_1] \times (y_1, y_2]$$
  
$$Q_3 := (x_2, 1 - \eta] \times (y_1, y_2] \qquad Q_4 := (\eta, 1 - \eta] \times (y_2, 1/\eta].$$

Now, on the one hand we have

$$\limsup_{n \to \infty} \mu_n(W) \le \limsup_{n \to \infty} \mu_n(D) = \mu(D),$$

but on the other hand

$$\limsup_{n \to \infty} \mu_n(W) = \limsup_{n \to \infty} \mu_n \left( Q \cup \bigcup_{i=1}^4 Q_i \right) \ge \limsup_{n \to \infty} \mu_n(Q) + \liminf_{n \to \infty} \mu_n \left( \bigcup_{i=1}^4 Q_i \right) \\
\stackrel{\text{(A.3)}}{\ge} \mu(Q) + \varepsilon + \sum_{i=1}^4 \liminf_{n \to \infty} \mu_n(Q_i) \stackrel{\text{(A.1)}}{\ge} \mu(Q) + \varepsilon + \sum_{i=1}^4 \mu(Q_i) = \varepsilon + \mu(W) \\
\stackrel{\text{(A.4)}}{\ge} \mu(D) + \varepsilon/2,$$

<span id="page-16-0"></span>which evidently is absurd, hence (A.2) holds true.

## <span id="page-16-1"></span>Appendix B. An integral

We are going to give a more direct proof of relation (4.7): substituting the explicit expressions for  $\varphi(x)$ ,  $\varphi^+(x)$ ,  $\mu$  given in equations (1.1), (1.3), (3.3) and performing an elementary change of variable, we can rewrite it as

$$x e^{-x^2/2} = \frac{x^2}{\sqrt{2\pi}} \int_0^1 dw \int_0^1 dz \, \frac{w}{z^{3/2} (1-z)^{1/2}} e^{-\frac{x^2}{2} \left[ \frac{w^2}{z} + \frac{(1-w)^2}{(1-z)} \right]} \,. \tag{B.1}$$

Altough it is possible to perform explicitly the integration in the r.h.s. above, it is easier to proceed in a different way. Let  $\{B_t\}$  be a standard Brownian motion and let  $T_a := \inf\{t : B_t = a\}$  be its first passage time: then the law of  $T_a$  is given by

$$\mathbb{P}(T_a \in dt) = g(a, t) dt, \qquad g(a, t) := \frac{a}{\sqrt{2\pi} t^{3/2}} e^{-a^2/2t}$$

By the strong Markov property, for x > 0 and  $w \in (0,1)$  we have the equality in law  $T_x \sim T_{wx} + T_{(1-w)x}$ , where we mean that  $T_{wx}$  and  $T_{(1-w)x}$  are independent. Therefore

<span id="page-16-2"></span>
$$g(x,1) = \int_0^1 dz \, g(wx,z) \, g((1-w)x, 1-z),$$

and integrating over  $w \in (0,1)$  we get

$$g(x,1) = \int_0^1 dw \int_0^1 dz \, g(wx,z) \, g((1-w)x, 1-z) \,. \tag{B.2}$$

Now observe that relation (B.1) can be written as

$$g(x,1) = \int_0^1 dw \int_0^1 dz \frac{1-z}{1-w} g(wx,z) g((1-w)x, 1-z)$$
$$= \int_0^1 dw \int_0^1 dz \frac{z}{w} g(wx,z) g((1-w)x, 1-z),$$

and comparing with (B.2) we are left with showing that

$$\int_0^1 dw \int_0^1 dz \left(1 - \frac{z}{w}\right) g(wx, z) g((1 - w)x, 1 - z) = 0$$

However, the l.h.s. above can be decomposed in

$$\int_0^1 dw \int_w^1 dz \, (\dots) + \int_0^1 dw \int_0^w dz \, (\dots) =: I_1 + I_2,$$

and with a change of variable one easily verifies that  $I_1 = -I_2$ .

## <span id="page-17-3"></span>APPENDIX C. A UNIFORMITY RESULT

<span id="page-17-0"></span>We are going to show that

$$\limsup_{n \to \infty} \sup_{x \in \mathbb{R}^+} \left| \int_{D_{1-\varepsilon}^{\infty}} d\mu_n \, \Psi(\alpha, x - \beta) - \int_{D_{1-\varepsilon}^{\infty}} d\mu \, \Psi(\alpha, x - \beta) \right| = 0, \quad (C.1)$$

where we recall that  $D_a^b := [0, a) \times [0, b)$  and the function  $\Psi$  is defined by

$$\Psi(s,t) := \frac{1}{\sqrt{1-s}} \varphi\left(\frac{t}{\sqrt{1-s}}\right) \mathbf{1}_{(t \ge 0)}.$$

Let us consider the fixed domain  $T := [0, 1 - \varepsilon] \times \mathbb{R}$ . Here the function  $\Psi$  is bounded,  $\|\Psi\|_{\infty,T} = 1/\sqrt{2\pi\varepsilon}$ , and continuous except on the line t = 0. We can easily build a family of approximations  $\{\Psi_{\delta}\}$  of  $\Psi$  that are bounded and uniformly continuous on the whole T, setting for  $\delta > 0$ 

$$\Psi_{\delta}(s,t) := \begin{cases} \Psi(s,t) & t \ge 0 \\ \Psi(s,0) \cdot (1+t/\delta) & t \in [-\delta,0] \\ 0 & t \le -\delta \end{cases}.$$

Notice that  $\|\Psi_{\delta}\|_{\infty,T} = \|\Psi\|_{\infty,T}$ , and that for  $(s,t) \in T$ 

<span id="page-17-2"></span><span id="page-17-1"></span>
$$|\Psi(s,t) - \Psi_{\delta}(s,t)| \le ||\Psi||_{\infty,T} \mathbf{1}_{[-\delta,0]}(t).$$
 (C.2)

Let us introduce for short the notation  $\Psi^x(\alpha, \beta) := \Psi(\alpha, x - \beta)$ , and analogously for  $\Psi_{\delta}$ . From the triangle inequality we get

$$\left| \int_{D_{1-\varepsilon}^{\infty}} d\mu_n \, \Psi^x - \int_{D_{1-\varepsilon}^{\infty}} d\mu \, \Psi^x \right| \leq \int_{D_{1-\varepsilon}^{\infty}} d\mu_n \, \left| \Psi^x - \Psi_{\delta}^x \right|$$

$$+ \int_{D_{1-\varepsilon}^{\infty}} d\mu \, \left| \Psi^x - \Psi_{\delta}^x \right| + \left| \int_{D_{1-\varepsilon}^{\infty}} d\mu_n \, \Psi_{\delta}^x - \int_{D_{1-\varepsilon}^{\infty}} d\mu \, \Psi_{\delta}^x \right|.$$
(C.3)

Using relation (C.2), the first two terms in the r.h.s. above can be estimated by

$$\|\Psi\|_{\infty,T} \left(\mu_n([0,1-\varepsilon]\times[x,x+\delta]) + \mu([0,1-\varepsilon]\times[x,x+\delta])\right).$$

Since  $\mu$  is an absolutely continuous and finite measure, its distribution function is uniformly continuous: therefore for every  $\eta > 0$  we can take  $\delta_0$  sufficiently small so that

$$\sup_{x \in \mathbb{R}^+} \mu([0, 1 - \varepsilon] \times [x, x + \delta_0]) \le \frac{\eta}{4\|\Psi\|_{\infty, T}}.$$

On the other hand, we know that for every  $x \ge 0$ 

$$\mu_n([0, 1-\varepsilon] \times [x, x+\delta_0]) \to \mu([0, 1-\varepsilon] \times [x, x+\delta_0]) \qquad (n \to \infty)$$

and this convergence is uniform for  $x \in \mathbb{R}^+$ , as it can be easily checked. Hence by the triangle inequality we can choose  $n_0$  so large that

$$\sup_{n \ge n_0} \sup_{x \in \mathbb{R}^+} \mu_n ([0, 1 - \varepsilon] \times [x, x + \delta_0]) \le \frac{\eta}{2 \|\Psi\|_{\infty, T}}.$$

Finally, observe that for fixed  $\delta_0$  the family of functions  $\{\Psi_{\delta_0}^x\}_{x\in\mathbb{R}^+}$  is equibounded and equicontinuous: since  $\mu_n \Rightarrow \mu$ , from a classical result [10, Cor. in §VIII.1] we have that the third term in the r.h.s. of (C.3) with  $\delta = \delta_0$  is vanishing as  $n \to \infty$  uniformly for  $x \in \mathbb{R}^+$ . Therefore we can assume that  $n_0$  has been chosen so large that

$$\sup_{n \ge n_0} \sup_{x \in \mathbb{R}^+} \left| \int_{D_{1-\varepsilon}^{\infty}} \mathrm{d}\mu_n \, \Psi_{\delta_0}^x \, - \, \int_{D_{1-\varepsilon}^{\infty}} \mathrm{d}\mu \, \Psi_{\delta_0}^x \, \right| \, \le \, \frac{\eta}{4} \, .$$

Applying the preceding bounds to equation (C.3) with  $\delta = \delta_0$ , we have shown that for every  $\eta > 0$  we can find  $n_0$  such that for every  $n \geq n_0$ 

$$\sup_{x \in \mathbb{R}^+} \left| \int_{D_{1-\varepsilon}^{\infty}} \mathrm{d}\mu_n \, \Psi^x - \int_{D_{1-\varepsilon}^{\infty}} \mathrm{d}\mu \, \Psi^x \right| \leq \eta,$$

and equation (C.1) is proved.

## ACKNOWLEDGMENTS

I'm grateful to my Ph.D. supervisor Giambattista Giacomin for his help and suggestions and to Paolo Lorenzoni and Lorenzo Zambotti for their comments on the manuscript. After the submission of this paper I received reference [4] from Ron A. Doney and I would like to thank him for that. I also want to express all my gratitude to the referee for a number of important remarks that led to the improvement of several results.

## References

- <span id="page-18-9"></span>[1] L. Alili and R. A. Doney (1999), Wiener-Hopf factorization revisited and some applications, Stoc. Stoc. Rep. 66, 87–102.
- <span id="page-18-4"></span><span id="page-18-2"></span>[2] N. H. Bingham, C. H. Goldie and J. L. Teugels (1989), Regular variation, Cambridge University Press.
- [3] E. Bolthausen (1976), On a functional central limit theorem for random walks conditioned to stay positive, Ann. Prob. 4, No. 3, 480–485.
- <span id="page-18-14"></span><span id="page-18-10"></span>[4] A. Bryn-Jones and R. A. Doney (2004), A functional central limit theorem for random walks conditional to stay non-negative, M.C.S.S. report.
- <span id="page-18-5"></span>[5] R. A. Doney (1980), Moments of ladder heights in random walks, J. Appl. Prob. 17, 248–252.
- [6] R. A. Doney (1985), Conditional Limit Theorems for Asymptotically Stable Random Walks,
   Z. Wahrscheinlichkeitstheorie verw. Gebiete 70, 351–360.
- <span id="page-18-12"></span>[7] R. A. Doney and P. E. Greenwood (1993), On the joint distribution of ladder variables of random walks, Prob. Theory Rel. Fields 94, 457–472.
- <span id="page-18-13"></span>[8] R. A. Doney (1995), Spitzer's condition and ladder variables in random walks, Prob. Theory Rel. Fields 101, 577-580.
- <span id="page-18-15"></span>[9] R. A. Doney (1997), One-sided local large deviation and renewal theorems in the case of infinite mean, Prob. Theory Rel. Fields 107, 451–465.
- <span id="page-18-0"></span>[10] W. Feller (1971), An Introduction to Probability Theory and Its Applications, vol. 2, 2nd ed., John Wiley and Sons, New York.
- <span id="page-18-7"></span>[11] B. V. Gnedenko and A. N. Kolmogorov (1954), Limit distributions for sums of independent random variables (Transl. by K. L. Chung), Addison-Wesley.
- <span id="page-18-11"></span>[12] P. E. Greenwood, E. Omey and J. L. Teugels (1982), Harmonic renewal measures and bivariate domains of attraction in fluctuation theory, J. Aust. Math. Soc., Ser. A 32, 412–422.
- <span id="page-18-3"></span>[13] D. L. Iglehart (1974), Functional central limit theorems for random walks conditioned to stay positive, Ann. Prob. 2, 608–619.
- <span id="page-18-8"></span><span id="page-18-6"></span>[14] R. W. Keener (1992), Limit theorems for random walks conditioned to stay positive, Ann. Probab. 20, 801–824.
- [15] D. Revuz and M. Yor (1994), Continuous martingales and Brownian motion, 3rd ed., Springer-Verlag, Berlin.
- <span id="page-18-1"></span>[16] C. Stone (1965), A local limit theorem for nonlattice multi-dimensional distribution functions, Ann. Math. Stat. 36, 546-551.

<span id="page-19-0"></span>[17] C. Stone (1967), *On local and ratio limit theorems*, in *Proc. Fifth Berkeley Symposium Math. Stat. Prob.* (ed. J. Neyman), vol. II, part 2, pp. 217–224, Univ. Calif. Press, Berkeley, Ca.

Universita di Milano-Bicocca, Dipartimento di Matematica e Applicaz ` ioni, Edificio U5, via Cozzi 53, 20125 Milano, Italy

*and*

Laboratoire de Probabilit´es de P 6 & 7 and Universit´e Paris 7, U.F.R. Mathematiques, Case 7012, 2 place Jussieu, 75251 Paris cedex 05, France

*Home page:* <http://www.matapp.unimib.it/~fcaraven/>

*E-mail address*: f.caravenna@sns.it