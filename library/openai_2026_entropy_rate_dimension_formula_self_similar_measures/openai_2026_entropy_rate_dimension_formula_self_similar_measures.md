# The entropy-rate dimension formula for self-similar measures on the line

#### OpenAI

#### September 24, 2026

#### **Abstract**

We prove that the Hausdorff dimension of every finite real self-similar measure equals the minimum of one and its random-walk entropy rate divided by its Lyapunov exponent. Exact overlaps are allowed, and the contraction ratios may be unequal and negative. This resolves the entropy-rate dimension conjecture.

### **Contents**

| 1 | Introduction                                            | 1  |
|---|---------------------------------------------------------|----|
|   | 1.1<br>Background and proof strategy<br>                | 3  |
|   | 1.2<br>The entropy-rate upper bound<br>                 | 4  |
| 2 | Entropy between two scales                              | 5  |
| 3 | Pair mass below a fixed scale                           | 8  |
| 4 | Conditioning on block types                             | 12 |
|   | 4.1<br>Parameters and conditional coding laws<br>       | 12 |
|   | 4.2<br>From the deficit to bands of pair mass<br>       | 14 |
| 5 | Disjoint windows of entropy gain                        | 15 |
|   | 5.1<br>A gain after averaging the unobserved future<br> | 16 |
|   | 5.2<br>Choosing disjoint block windows<br>              | 17 |
|   | 5.3<br>Summing over target depths<br>                   | 18 |
| 6 | Overlap conventions and dimension of the attractor      | 19 |

### <span id="page-0-0"></span>**1 Introduction**

Let Λ be a finite nonempty alphabet, and let

$$\Phi = (\varphi_i)_{i \in \Lambda}, \qquad \varphi_i(x) = r_i x + t_i, \qquad t_i \in \mathbb{R}, \quad 0 < |r_i| < 1.$$

The family is indexed: different symbols may specify the same map. Given a probability vector *p* = (*pi*)*i*∈<sup>Λ</sup> with *p<sup>i</sup> >* 0, its self-similar measure is the unique Borel probability measure satisfying

$$\mu = \sum_{i \in \Lambda} p_i(\varphi_i)_* \mu.$$

Equivalently, *µ* is the law of lim*n*→∞ *φI*<sup>1</sup> ◦ · · · ◦ *φI<sup>n</sup>* (0), where the symbols *I<sup>j</sup>* are independent with law *p*. The limit exists uniformly in the address: if *r*max = max*<sup>i</sup>* |*ri* | and *T*<sup>0</sup> = max*<sup>i</sup>* |*ti* |, all coding limits have absolute value at most *T*0*/*(1 − *r*max).

For a word *w* = *i*<sup>1</sup> · · ·*in*, write *φ<sup>w</sup>* = *φi*<sup>1</sup> ◦ · · · ◦ *φi<sup>n</sup>* and *p<sup>w</sup>* = *pi*<sup>1</sup> · · · *pi<sup>n</sup>* . An *exact overlap* is an equality *φ<sup>u</sup>* = *φ<sup>v</sup>* for distinct words of the same positive length. Equality here means equality of the complete affine maps, including both the signed slope and the translation. We allow all such overlaps.

The relevant entropy counts maps rather than addresses. Set

$$G_n = \varphi_{I_1} \circ \cdots \circ \varphi_{I_n}, \qquad \mathbb{P}(G_n = g) = \sum_{w \in \Lambda^n : \varphi_w = g} p_w.$$

All logarithms below have base two. For a finite-valued random variable *Z*, its Shannon entropy is *H*(*Z*) = − ∑︁ *<sup>z</sup>* P(*Z* = *z*)log P(*Z* = *z*), with 0 log 0 = 0. Define the random-walk entropy rate and the Lyapunov exponent by

$$h = h_{\text{RW}}(\Phi, p) := \lim_{n \to \infty} \frac{H(G_n)}{n} = \inf_{n \ge 1} \frac{H(G_n)}{n}, \qquad \chi = -\sum_i p_i \log|r_i| > 0.$$
 (1.1)

Indeed, a length-(*n* + *m*) map is a function of two independent maps with laws *Gn, Gm*, so *H*(*Gn*+*m*) ≤ *H*(*Gn*) + *H*(*Gm*); subadditivity gives the displayed limit and infimum. Also 0 ≤ *h* ≤ *H*(*p*) := − ∑︁ *i pi* log *p<sup>i</sup>* . The ratio *h/χ* is independent of the common logarithm base.

We use the lower Hausdorff dimension of a measure:

$$\dim_H \nu = \inf \{ \dim_H E : E \subset \mathbb{R} \text{ Borel}, \ \nu(E) > 0 \}.$$

Feng–Hu's exact-dimensionality theorem [\[7,](#page-20-0) Theorem 2.8] applies to finite self-similar systems without separation. Indeed, the maps preserve a sufficiently large compact interval, extend to contracting smooth diffeomorphisms, and have derivative norm and least singular value both equal to |*ri* |. The system is therefore conformal, and its Bernoulli coding law is ergodic. These observations also cover negative ratios and repeated indexed maps. Thus, for the measure *µ* above, there is a constant *d* such that

$$\lim_{s\downarrow 0} \frac{\log \mu(B(x,s))}{\log s} = d \quad \text{for } \mu\text{-almost every } x. \tag{1.2}$$

For an exact-dimensional measure this constant equals both dim*<sup>H</sup> µ* and inf{dim*<sup>H</sup> E* : *µ*(*E*) = 1}. To see the equivalence, restrict to countably many sets on which the local bounds *s <sup>d</sup>*+*<sup>ε</sup>* ≤ *µ*(*B*(*x, s*)) ≤ *s <sup>d</sup>*−*<sup>ε</sup>* hold uniformly for all sufficiently small *s*. The lower mass bound gives a full-measure union of sets of dimension at most *d* + *ε* by a covering argument; the upper mass bound gives dimension at least *d* − *ε* for every positive-mass set. Let *ε* ↓ 0. Consequently either Hausdorff measure-dimension convention gives the same statement below.

<span id="page-1-0"></span>**Theorem 1.1.** *For every finite nonempty indexed family φi*(*x*) = *rix* + *t<sup>i</sup> on* R *with* 0 *<* |*r<sup>i</sup>* | *<* 1*, and every strictly positive probability vector p, its self-similar measure satisfies*

$$\dim_{H} \mu_{\Phi,p} = \min \left\{ 1, \frac{h_{\text{RW}}(\Phi, p)}{\chi(\Phi, p)} \right\}.$$

*No separation assumption is required; exact overlaps and repeated generators are allowed.*

This proves the entropy-rate dimension conjecture, formulated as Conjecture 3 in Varjú's survey [\[22\]](#page-21-0). When there are no exact overlaps, *H*(*Gn*) = *nH*(*p*), and the theorem gives the usual entropyto-Lyapunov formula. Section [6](#page-18-0) records this case, the attractor formula, and the homogeneous all-weight consequence, including the three-map family {*λx, λx* + 1*, λx* + *t*}. The theorem includes critical and supercritical entropy rates. It asserts dimension, without an assertion of absolute continuity.

#### <span id="page-2-0"></span>**1.1 Background and proof strategy**

The dimension of a self-similar set is classical when its pieces are sufficiently separated. Moran's construction [\[13\]](#page-20-1) and Hutchinson's iterated-function-system framework [\[11\]](#page-20-2) give the similaritydimension formula under the open set condition. Hutchinson also established the invariant-measure construction used above [\[11,](#page-20-2) Theorem 4.4(1)]. Removing separation leads to the exact-overlap problem: can dimension fall below its natural upper bound when distinct words never define the same map? The set version is associated with Simon [\[18\]](#page-21-1); see also the formulation and historical discussion in [\[22,](#page-21-0) Section 1]. The entropy-rate formulation addresses the additional loss of information when exact overlaps do occur.

Bernoulli convolutions provide an early and influential model for this question. These are the laws of ∑︁ *j*≥0 *εjλ j* , where 0 *< λ <* 1 and the *ε<sup>j</sup>* are independent equiprobable signs. Erdős proved singularity for reciprocal Pisot parameters in (1*/*2*,* 1) [\[5\]](#page-20-3). A Pisot number is a real algebraic integer greater than one whose other conjugates have modulus less than one. Solomyak proved absolute continuity with an *L* <sup>2</sup> density for almost every parameter in (1*/*2*,* 1) [\[19\]](#page-21-2); Peres–Solomyak later gave a simpler proof [\[14\]](#page-20-4). Garsia introduced the discrete entropy rate in this setting and related it to singularity [\[9,](#page-20-5) Theorem 1.2]. These results illustrate the sensitivity to overlaps and arithmetic; absolute continuity and Hausdorff dimension are distinct questions.

Hochman showed that dim*<sup>H</sup> µ <* min{1*, H*(*p*)*/χ*} forces superexponential concentration of cylinder maps [\[10,](#page-20-6) Theorem 1.1], using inverse theorems for entropy growth under convolution. For unequal ratios his entropy formulation already keeps track of the full affine map, including its slope [\[10,](#page-20-6) Theorem 1.4]. The entropy-rate formula under weak exponential separation follows from his work; the version allowing exact collisions is proved in Bárány–Verma [\[3,](#page-20-7) Theorem 3.5]. For Bernoulli convolutions, Breuillard–Varjú developed approximation by algebraic parameters with controlled entropy [\[4\]](#page-20-8). Building on these and earlier entropy methods, Varjú proved full dimension for every transcendental parameter in (1*/*2*,* 1) [\[21,](#page-21-3) Theorem 3]. Rapaport proved the no-exact-overlap formula for algebraic contraction ratios and arbitrary real translations, allowing signed unequal ratios [\[15,](#page-20-9) Theorem 2].

Rapaport–Varjú extended entropy and approximation methods to homogeneous three-map systems [\[16\]](#page-20-10). For equal weights, their results include an exceptional parameter set of Hausdorff dimension zero and the no-overlap formula when *λ >* 2 −2*/*3 [\[16,](#page-20-10) Corollary 1.4 and Theorem 1.8]. Rapaport–Varjú proved the entropy-rate formula, including exact overlaps, for rational translations and a positive common ratio [\[16,](#page-20-10) Theorem A.1]. Feng–Feng proved the no-exact-overlap formula for algebraic translations and a signed common ratio [\[6,](#page-20-11) Theorem 1.2]. The distinction in Theorem [1.1](#page-1-0) is that the entropy rate of the full affine-map walk is sharp even when exact collisions occur, with no arithmetic or separation assumption.

Absence of exact overlaps does not itself supply a quantitative separation estimate. Baker [\[1,](#page-20-12) Theorem 1.3] and, independently, Bárány–Käenmäki [\[2,](#page-20-13) Theorem 2.1] constructed systems without exact overlaps whose distinct cylinders approach one another at arbitrarily prescribed superexponential rates. Thus the entropy carried by extremely close maps must be handled without bounding the smallest positive separation.

Our proof combines the entropy retained by this map walk with a finite-law estimate that detects information across arbitrarily fine scales. It uses translation averaging, developed by Wang [\[23,](#page-21-4) Section 4.1], and the entropy calculus and fair-pair arguments of Varjú [\[20,](#page-21-5) Section 2.2, Propositions 20–21, and Lemma 22]. Uniform nonsaturation has an antecedent for Bernoulli convolutions in Breuillard–Varjú [\[4,](#page-20-8) Lemma 13]. We prove the required entropy estimates here; the only external dimension theorem used in the proof is exact dimensionality.

The argument has three steps. First, for a finite real law *ν*, compare its exact entropy with the entropy of its grid cell at a fixed scale. The difference is information hidden inside those cells. A bound for the sum of several independent copies forces this information to be witnessed by fair (equal-weight) two-point laws at smaller scales. The estimate is independent of the smallest distance between support points.

Second, group the coding symbols into blocks and condition on their symbol counts. This is the block-type disintegration of Galicer–Saglietti–Shmerkin–Yavicoli [8, Section 6.4 and Lemma 6.6], also developed by Saglietti–Shmerkin–Solomyak [17, Lemma 6.2]; Käenmäki–Orponen [12, Section 2.2] explicitly allow repeated indexed maps in this construction. Here the counts fix each block's signed contraction. For a sequence of such blocks, its translation then identifies its complete composed map. Conditioning costs only the entropy of the counts, so the map-entropy rate gives a lower bound for the remaining translation entropy even when addresses collide. The same fixed contractions give a small sumset bound. A hypothetical dimension deficit therefore yields a linear amount of fair-pair mass across a finite band of very fine scales.

Third, each pair produces a positive entropy gain against the unobserved tail. The bands may end at arbitrarily large depths. We choose successive block lengths only after the preceding endpoints are known. At each observation scale their retained blocks are disjoint, so their gains telescope to a bounded total. Averaging over observation scales gives a fixed positive contribution from every band, a contradiction as the number of bands grows.

Section 2 proves the entropy calculus, nonsaturation, and two-point gain. Section 3 proves the finite-law estimate. Section 4 applies it to conditional map laws, and Section 5 arranges the disjoint gains and completes the proof. Section 6 derives the no-overlap measure and attractor formulas, followed by the homogeneous and three-map specializations. No quantitative bound on the fine-scale endpoints is needed.

### <span id="page-3-0"></span>1.2 The entropy-rate upper bound

We prove the upper bound before turning to the contradiction argument. Fix a positive integer n. Use the finite set of distinct maps in the support of  $G_n$  as a new alphabet, giving each map g its exact probability  $q_g = \mathbb{P}(G_n = g) > 0$ . Grouping independent coding symbols into n-blocks shows that this new system has the same measure  $\mu$ . Its one-symbol entropy is  $H(G_n)$  and its mean contraction depth is  $n\chi$ , since coincident maps have the same absolute slope.

For  $0 < \varepsilon < n\chi$ , the strong law shows that almost every address in this block system eventually has, at every length j, a prefix of probability at least  $2^{-j(H(G_n)+\varepsilon)}$  and absolute contraction at most  $2^{-j(n\chi-\varepsilon)}$ . There are at most  $2^{j(H(G_n)+\varepsilon)}$  such prefixes. For each fixed eventual starting length J, let  $E_J$  be the closed set of addresses satisfying both conditions for every  $j \geq J$ . Its compact coding image is covered by intervals of diameter at most  $C2^{-j(n\chi-\varepsilon)}$ , where C bounds the attractor diameter. The total ath power of these diameters tends to zero when  $a > (H(G_n) + \varepsilon)/(n\chi - \varepsilon)$ . The countable union over eventual starting lengths is a full-measure Borel set with this dimension bound. The case of zero attractor diameter is immediate. Letting  $\varepsilon \downarrow 0$ , then taking the infimum over n, gives

$$d < \min\{1, h/\chi\}. \tag{1.3}$$

In particular, the conclusion of Theorem 1.1 already holds when h = 0, including a single-map system. To prove equality in all other cases, it suffices to rule out

$$d < 1, \qquad d\chi < h. \tag{1.4}$$

These inequalities are the contradiction hypothesis in Sections 4 and 5.

### <span id="page-4-0"></span>2 Entropy between two scales

We first establish the entropy estimates that turn a separated pair of translations into a definite gain. The decisive property of the self-similar measure is uniform nonsaturation: if its dimension is less than one, every one-bit scale interval leaves a positive entropy deficit. The intermediate entropy identities apply to arbitrary compactly supported probability measures on the line.

For a finite-valued variable Z, write  $H(Z) = -\sum_{z} \mathbb{P}(Z=z) \log \mathbb{P}(Z=z)$ , with  $0 \log 0 = 0$ . Conditional entropy is the average entropy of the conditional law, and  $I(Z;Y) = H(Z) - H(Z \mid Y)$ ; conditional mutual information is defined similarly. We use the entropy chain rule and nonnegativity of conditional mutual information. For a bounded real random variable X and s > 0, define

$$H_s^0(X) = H(\lfloor X/s \rfloor), \qquad \mathcal{H}_s(X) = \int_0^1 H(\lfloor X/s + u \rfloor) du.$$

We use the same notation for the law of X. For s, t > 0, put

$$G_{s,t} = \mathcal{H}_s - \mathcal{H}_t, \qquad \Delta_s = 1 - G_{s,2s}.$$

As throughout the paper, all logarithms and entropies are in base 2. Write  $h(f) = -\int f \log f$  for differential entropy and  $V_s$  for an independent uniform random variable on [0, s].

The smoothing and nested-grid identities are the averaged-entropy calculus of [20, Section 2.2, Lemmas 5, 6, and 10]; we include their proofs.

<span id="page-4-3"></span>**Lemma 2.1** (Entropy calculus). For every compactly supported real law,

$$\mathcal{H}_s(X) = h(X + V_s) - \log s, \qquad \mathcal{H}_s(aX + b) = \mathcal{H}_{s/|a|}(X) \quad (a \neq 0). \tag{2.1}$$

If t/s = N is a positive integer, then  $G_{s,t}$  is concave in the law,

$$0 \le G_{s,t} \le \log N, \qquad G_{s,t}(X+Y) \ge G_{s,t}(X) \tag{2.2}$$

for independent bounded X, Y. For arbitrary  $z \geq s > 0$ ,

<span id="page-4-1"></span>
$$\mathcal{H}_s - \log(z/s + 2) \le \mathcal{H}_z \le \mathcal{H}_s + 1. \tag{2.3}$$

Furthermore,

<span id="page-4-2"></span>
$$|\mathcal{H}_s(X) - H_s^0(X)| \le 1, \qquad |H_s^0(X+b) - H_s^0(X)| \le 1.$$
 (2.4)

Proof. The density of  $X + V_s$  is  $f_s(z) = s^{-1}\mathbb{P}(X \in [z - s, z))$  almost everywhere. It is bounded by 1/s and has bounded support, so its differential entropy is finite, even when the law of X has atoms. Set  $p_j(u) = \mathbb{P}((j-u)s \leq X < (j+1-u)s)$ . At z = (j+1-u)s we have  $p_j(u) = sf_s(z)$  almost everywhere. Changing variables in the sum of the integrals  $-p_j(u) \log p_j(u)$  therefore gives

$$\mathcal{H}_s(X) = -\int_{\mathbb{R}} f_s(z) \log(s f_s(z)) dz.$$

This proves the first identity. Translation rotates the grid shift modulo 1, and positive scaling changes the cell length. Reflection also preserves averaged entropy:  $-X + V_s$  is a translate of  $-(X + V'_s)$ , where  $V'_s = s - V_s$  is independent uniform. These observations prove the signed affine identity.

Suppose t = Ns. Let A be independent uniform on [0, t) and define

$$F = \left\lfloor \frac{X+A}{s} \right\rfloor, \qquad C = \left\lfloor \frac{X+A}{t} \right\rfloor.$$

These are jointly translated nested grids, with *C* = ⌊*F/N*⌋. Averaging their entropies gives

$$G_{s,t}(X) = H(F \mid C, A). \tag{2.5}$$

Each coarse cell contains *N* fine cells, proving the two bounds. For a mixture of laws, conditioning additionally on its mixing variable can only reduce the right-hand side; this proves concavity, including for general probability mixtures. A convolution is a mixture of translates, so translation invariance proves the convolution inequality.

Finally, for any two translated grids of lengths *s* ≤ *z*, a *z*-cell intersects at most ⌊*z/s*⌋ + 2 fine cells, and an *s*-cell intersects at most two coarse cells. The chain rule bounds the two conditional entropies by log(*z/s* + 2) and 1. Averaging gives [\(2.3\)](#page-4-1). The same argument for two grids of equal length proves [\(2.4\)](#page-4-2).

The integer-ratio hypothesis is essential to our use of concavity. In the argument below it is applied only with ratios 2, a chosen integer *K*, or the square of a chosen integer *M*.

<span id="page-5-0"></span>**Lemma 2.2** (Entropy and dimension)**.** *Let ν be a compactly supported exact-dimensional probability measure on* R *of dimension d. Then*

$$\limsup_{s\downarrow 0} \frac{\max\{\mathcal{H}_s(\nu), H_s^0(\nu)\}}{\log(1/s)} \le d. \tag{2.6}$$

*Proof.* Fix *η >* 0. Exact dimensionality gives a measurable set *E* of mass at least 1 − *η* and a common threshold *r*<sup>0</sup> *>* 0 such that

$$\nu(B(x,r)) \ge r^{d+\eta}$$
  $(x \in E, 0 < r < r_0).$ 

Indeed, the sets where this eventual inequality holds below a fixed reciprocal-integer threshold exhaust a set of full measure; rational radii and monotonicity suffice to make this construction measurable.

For any translated grid of length *s <* 2*r*0, choose one point of *E* in each cell meeting *E*. Within each of the three residue classes of cell indices modulo 3, the chosen points have disjoint balls of radius *s/*2. Each ball has mass at least (*s/*2)*d*+*<sup>η</sup>* . Thus at most 3(2*/s*) *d*+*η* cells meet *E*. Compact support bounds the total number of occupied cells by *C/s*, uniformly over grid translations and small *s*. Conditioning the cell label on membership in *E* yields

$$H(\text{cell label}) \le 1 + \nu(E) \log(3(2/s)^{d+\eta}) + \nu(E^c) \log(C/s) \le (d+2\eta) \log(1/s) + O_{\eta,\nu}(1).$$

This controls both the fixed grid and its average. Divide by log(1*/s*) and let *η* ↓ 0.

For Bernoulli convolutions, the following nonsaturation property appears in Breuillard–Varjú [\[4,](#page-20-8) Lemma 13]. The stopping-time argument below extends it to unequal contractions of either sign.

<span id="page-5-1"></span>**Lemma 2.3** (Uniform nonsaturation)**.** *Let µ be a self-similar probability measure for a finite affine system x* ↦→ *rix* + *t<sup>i</sup> with* 0 *<* |*r<sup>i</sup>* | *<* 1*. If µ is exact dimensional with dimension d <* 1*, then*

$$\delta := \inf_{v>0} \Delta_v(\mu) > 0. \tag{2.7}$$

*No separation or orientation assumption is needed.*

Proof. By Lemma 2.1,  $0 \le \Delta_v \le 1$ . We show that a vanishing one-bit deficit would force almost maximal entropy in a fixed wider scale interval. Stopped self-similarity then transfers that estimate to every smaller scale, contradicting the entropy bound supplied by exact dimensionality. Suppose there are  $v_n > 0$  with  $\Delta_{v_n}(\mu) \to 0$ . For  $X \sim \mu$ , let  $\lambda_v$  be the law of  $X + V_v$ . An independent fair bit J gives

<span id="page-6-0"></span>
$$\Delta_v(\mu) = h(X + V_{2v}) - h(X + V_v) = I(J; X + V_v + vJ). \tag{2.8}$$

Thus the equal mixture of  $\lambda_v$  and its translate by v carries little information about its input label. Here is a quantitative form of that observation. For two laws P, Q, write  $||P - Q||_{\text{TV}} = \sup_{B} |P(B) - Q(B)|$ . Observing whether the mixture sample lies in B bounds the information in (2.8) below by

$$h_2((P(B) + Q(B))/2) - \frac{1}{2}h_2(P(B)) - \frac{1}{2}h_2(Q(B)),$$

where  $h_2$  is binary entropy. Since  $h_2''(u) = -1/(\ln(2)u(1-u)) \le -4/\ln 2$ , this expression is at least  $(P(B) - Q(B))^2/(2\ln 2)$ . Consequently, for  $e_v = \|\lambda_v - T_v\lambda_v\|_{TV}$ , where  $T_v$  denotes translation by v,

$$e_v \le \sqrt{2\ln(2)\Delta_v(\mu)}. (2.9)$$

Fix an integer  $K \geq 2$ . The laws  $P_i = T_{iv}\lambda_v$ ,  $0 \leq i < K$ , have densities  $f_i$  and satisfy  $||P_i - P_0||_{\text{TV}} \leq ie_v$ . Their common density  $f_* := \min_{0 \leq i < K} f_i$  has mass  $m_v$  with

$$1 - m_v \le \sum_{i=1}^{K-1} \int (f_0 - f_i)_+ \le \frac{K(K-1)}{2} e_v.$$
 (2.10)

For each input label, decompose its law into this same common submeasure and a residual submeasure of mass  $1 - m_v$ . The common/residual flag can be sampled independently of the input label. On the common branch the output gives no information; on the residual branch it gives at most  $\log K$ . The mutual information of the uniform mixture is therefore at most  $(1 - m_v) \log K$ . That mixture is  $\mu * \text{Law}(V_{Kv})$ , and all its conditional differential entropies equal  $h(X + V_v)$ . For this fixed K,

<span id="page-6-1"></span>
$$G_{v_n,Kv_n}(\mu) \longrightarrow \log K.$$
 (2.11)

We next transfer this near-saturation to every smaller scale. Put  $a_* := \min_i |r_i| > 0$ . For 0 < s < v, stop the independent coding at the first prefix whose absolute contraction is at most s/v. The stopping time is bounded because  $\max_i |r_i| < 1$ . The stopped contractions have absolute values in  $(a_*s/v, s/v]$ , and the remaining coding is independent with law  $\mu$ . Thus  $\mu$  is a finite mixture of affine images of itself with these contractions. Signed scaling and integer-ratio concavity give

$$G_{s,Ks}(\mu) \ge \inf_{z \in [v,v/a_*]} G_{z,Kz}(\mu)$$
  
 
$$\ge G_{v,Kv}(\mu) - C_*, \qquad C_* := \log(1/a_* + 2) + 1. \tag{2.12}$$

For the second inequality, apply (2.3) at (v, z) and (Kv, Kz). The loss  $C_*$  is independent of K and the scales.

Choose an integer K with  $(1-d)\log K > C_* + 2$ . Then choose one  $v = v_n$  such that  $G_{v,Kv}(\mu) > \log K - 1$ , using (2.11). For every 0 < s < v,

$$G_{s,Ks}(\mu) > B := \log K - C_* - 1 > d \log K.$$

At  $s_m = vK^{-m}$ , telescoping gives

$$\mathcal{H}_{s_m}(\mu) - \mathcal{H}_v(\mu) = \sum_{j=1}^m G_{vK^{-j}, vK^{-(j-1)}}(\mu) > mB.$$

Its entropy ratio has lower limit at least *B/* log *K > d*, contradicting Lemma [2.2.](#page-5-0) This proves the lemma.

The next estimate explains how the deficit produces gain. Unlike the concavity statements, it does not require an integer ratio of scales. The fair-pair comparison follows the method of [\[20,](#page-21-5) Proposition 20 and Lemma 22].

<span id="page-7-2"></span>**Lemma 2.4** (Two-point gain)**.** *Let X be bounded and J an independent fair bit. For* 0 *< s < v < t,*

<span id="page-7-1"></span>
$$G_{s,t}(X+vJ) - G_{s,t}(X) \ge \Delta_v(X) - s/v - v/t.$$
 (2.13)

*The same estimate holds for convolution with any fair two-point law whose two points have distance v.*

*Proof.* Put *Y* = *X* + *vJ*. For each *a >* 0, let *U<sup>a</sup>* be independent uniform on [0*,* 1) and write *Z<sup>a</sup>* = ⌊*Y /a* + *Ua*⌋. Translation invariance of the averaged entropy gives

$$D_a := \mathcal{H}_a(Y) - \mathcal{H}_a(X) = I(J; Z_a \mid U_a).$$

Uniform smoothing also gives *D<sup>v</sup>* = *h*(*X* + *V*2*v*) − *h*(*X* + *Vv*) = ∆*v*(*X*).

To compare *s* and *v*, use independent shifts *Us, U<sup>v</sup>* and the same sample *Y* . The information chain rule gives

$$I(J; Z_v \mid U_s, U_v) \le I(J; Z_s \mid U_s, U_v) + H(Z_v \mid Z_s, U_s, U_v).$$

The first two terms are *D<sup>v</sup>* and *D<sup>s</sup>* because the unused shift is independent. For each fixed fine grid and each of its cells of positive probability, the conditional sample law is independent of *Uv*. That cell, of length *s < v*, contains a boundary of the *v*-grid on a proportion *s/v* of its shifts. Otherwise the coarse label is fixed; when a boundary occurs there are at most two coarse labels. Averaging therefore gives *H*(*Z<sup>v</sup>* | *Zs, Us, Uv*) ≤ *s/v*, whence *D<sup>s</sup>* ≥ *D<sup>v</sup>* − *s/v*.

For the coarse-scale gain, adjoining *X* to the observation yields

$$D_t \le I(J; Z_t, X \mid U_t) = I(J; Z_t \mid X, U_t).$$

For fixed *X* = *x*, the two labels at *x* and *x* + *v* differ on a proportion *v/t* of shifts. Their conditional information is then one bit and is otherwise zero. Thus *D<sup>t</sup>* ≤ *v/t*. Subtracting proves [\(2.13\)](#page-7-1). The proof allows atoms, since boundary coincidences occur on null sets of shifts. Finally, any fair pair is a translate of {0*, v*} after ordering its two points; translation invariance proves the last assertion, including for reflected pairs.

### <span id="page-7-0"></span>**3 Pair mass below a fixed scale**

We next consider a finite probability law without any separation assumption. Its exact entropy may greatly exceed its entropy at a prescribed scale. The following lemma detects that excess through the mass that can be placed in fair pairs at smaller scales. An upper bound for a sumset will make the lemma useful for the block laws in the next section. Varjú's scale-local decomposition into fair two-point submeasures [\[20,](#page-21-5) Proposition 21] is a predecessor of this approach. Here the sumset term controls the total capacity over all finer bands; we prove the needed estimate by randomized nested partitions.

<span id="page-8-1"></span>**Definition 3.1** (Pair capacity). Let  $\nu$  be a probability law with finite support  $F \subset \mathbb{R}$ . For  $\ell \in \mathbb{Z}$ , let  $\mathcal{E}_{\ell}(F)$  be the set of unordered pairs  $\{x,y\} \subset F$  satisfying  $2^{-\ell} \leq |x-y| < 2^{1-\ell}$ . Define  $c_{\ell}(\nu)$  as the maximum of

$$\sum_{e \in \mathcal{E}_{\ell}(F)} w_e \quad \text{subject to} \quad w_e \ge 0, \qquad \frac{1}{2} \sum_{e \ni x} w_e \le \nu(\{x\}) \quad (x \in F).$$

When  $\mathcal{E}_{\ell}(F)$  is empty, this maximum is zero.

Thus  $c_{\ell}(\nu)$  is the largest total weight of fair two-point laws in the indicated distance band whose weighted sum is a submeasure of  $\nu$ . Summing the constraints gives  $\sum_{e} w_{e} \leq 1$ ; the feasible set is compact, so the maximum exists and  $0 \leq c_{\ell}(\nu) \leq 1$ . For example, if  $\nu = p\delta_{x} + (1-p)\delta_{y}$  with  $x \neq y$ , then the capacity in the band containing |x-y| is  $2\min\{p, 1-p\}$ , and all its other capacities vanish.

<span id="page-8-3"></span>**Lemma 3.2** (Finite-law pair bound). For every integer  $k \geq 1$  there is a finite constant  $C_k$  such that every finitely supported probability law  $\nu$  on  $\mathbb{R}$  and every  $\rho > 0$  satisfy

<span id="page-8-2"></span>
$$k(H(\nu) - H_{\rho}^{0}(\nu)) \le \log|kF| + C_{k} \sum_{\ell: 2^{-\ell} \le 2\rho} c_{\ell}(\nu), \qquad F = \operatorname{supp} \nu,$$
 (3.1)

where  $kF = \{x_1 + \dots + x_k : x_i \in F\}$ . The constant is independent of the smallest positive distance in F.

*Proof.* Let  $X_1, \ldots, X_k$  be independent with law  $\nu$ , write  $\mathbf{X} = (X_1, \ldots, X_k)$ , and put  $Y = X_1 + \cdots + X_k$ . Knowing the initial length- $\rho$  cells leaves  $k(H(\nu) - H_{\rho}^0(\nu))$  bits of uncertainty about  $\mathbf{X}$ . Revealing Y costs at most  $\log |kF|$  bits. We bound the remaining uncertainty by successively refining those cells. The refinement cuts are random, independent of the samples, to prevent atoms close to a fixed boundary from being charged too often.

The partitions. Set  $\rho_h = \rho 4^{-h}$  for integers  $h \ge 0$ , and start with the half-open grid intervals of length  $\rho$ . Suppose a parent at level h has length  $L \in [\rho_h/2, 2\rho_h]$ . Let N be a nearest integer to  $L/\rho_{h+1}$ , with ties resolved by a fixed rule. Then  $2 \le N \le 8$ . Divide the parent into N equal pieces, and perturb its internal cuts independently and uniformly by amounts in  $[-\rho_{h+1}/10, \rho_{h+1}/10]$ . The unperturbed child lengths belong to  $[0.75\rho_{h+1}, 1.25\rho_{h+1}]$ ; after perturbation they belong to  $[0.55\rho_{h+1}, 1.45\rho_{h+1}]$ . Thus the cuts remain ordered and every child has length in  $[\rho_{h+1}/2, 2\rho_{h+1}]$ . Conditional on the previous partitions, every new cut has density at most

<span id="page-8-0"></span>
$$\frac{5}{\rho_{h+1}} = \frac{20}{\rho_h}. (3.2)$$

All cuts are sampled independently of X; a parent that contains several coordinates uses the same cuts for each coordinate.

If F is a singleton, the lemma is immediate. Otherwise choose an integer J such that

$$2\rho_J < \min\{|x - y| : x, y \in F, \ x \neq y\}.$$

Every level-J cell then contains at most one point of F, for every realization of the partitions. No bound on J will be needed.

For a fixed partition scheme, denote by  $\mathbf{C}_h$  the tuple of level-h cells containing the samples. Nesting and separation at level J give

<span id="page-9-2"></span>
$$k(H(\nu) - H_{\rho}^{0}(\nu)) = H(\mathbf{X} \mid \mathbf{C}_{0})$$

$$\leq \log |kF| + H(\mathbf{X} \mid \mathbf{C}_{0}, Y)$$

$$= \log |kF| + \sum_{h=0}^{J-1} H(\mathbf{C}_{h+1} \mid \mathbf{C}_{h}, Y). \tag{3.3}$$

The whole partition scheme is sampled independently of  $\mathbf{X}$ . We now average this finite chain over the schemes; equivalently, the conditional entropies on its right also condition on that scheme. For the summand at level h, the cell labels involved use only cuts through level h+1. Conditional on those cuts, all later cuts are independent of  $\mathbf{X}$  and hence of Y and these labels, so they may be discarded from the conditioning.

One refinement after observing the sum. Fix the partitions through level h, and condition first on a tuple of current cells  $A_1, \ldots, A_k$  of positive probability. The coordinates remain independent, with laws  $\nu(\cdot \mid A_i)$ . Write  $m_i = \mathbb{E}X_i$  in this conditional law. Each mean belongs to its half-open parent, since it is an average of finitely many points of that parent. Fix the new cuts and let

$$a = \min_{\substack{1 \le i \le k \\ c \text{ a new internal cut of } A_i}} |m_i - c|.$$

This minimum is positive almost surely in the new cuts. Call coordinate i exceptional when  $|X_i - m_i| \ge a/(4k)$ , let  $p_i$  be its probability, and put  $t = \sum_i p_i$ . Let E be the event that at least two coordinates are exceptional, and write  $q = \mathbb{P}(E)$ . Independence, before conditioning on Y, gives

<span id="page-9-0"></span>
$$q \le \sum_{i < j} p_i p_j \le t^2, \qquad q \le t. \tag{3.4}$$

Also put

$$B = \left\{ \left| Y - \sum_{i} m_i \right| \ge a/2 \right\}.$$

This second event is known once Y is known, and  $\mathbb{P}(B) \leq t$ : if every coordinate is nonexceptional, the sum deviation is less than a/4.

On  $E^c \cap B^c$ , every child label equals the child label of its mean. Indeed, a changed label forces  $|X_i - m_i| \ge a$  for some i, including a change at a half-open endpoint. There is then at most one exceptional coordinate, so

<span id="page-9-1"></span>
$$\left| \sum_{j} (X_j - m_j) \right| \ge a - \frac{k-1}{4k} a > a/2,$$

a contradiction. Each coordinate has at most eight child labels. In the next display, conditioning on the fixed partitions and new cuts is implicit. By revealing the flag  $1_E$  in addition to Y, we obtain

$$H(\mathbf{C}_{h+1} \mid Y, \mathbf{C}_h = (A_i)) \le h_2(q) + 3k(q + \mathbb{P}(B))$$
  
  $\le (3 + 6k)t \le 9k \sum_i p_i.$  (3.5)

Here  $h_2(q) \leq 3\sqrt{q}$  and (3.4) were used. The elementary binary entropy bound follows from  $-(1-q)\ln(1-q) \leq q$  and  $-\sqrt{q}\ln q \leq 2/e$ . There is no binary-entropy cost for B, since it is determined by the conditioned observation Y. This distinction is what makes (3.5) linear in the exceptional probabilities.

Averaging the cuts and converting to pairs. For a fixed value of  $X_i$ , set  $u = |X_i - m_i|$ . The event  $a \le 4ku$  requires one of at most 7k cuts to be within 4ku of its corresponding mean. The density bound (3.2) and a union bound give

$$\mathbb{P}_{\text{cuts}}(a \le 4ku) \le 7k \frac{20}{\rho_h}(8ku) = 1120k^2 \frac{u}{\rho_h}.$$

Consequently

$$\mathbb{E}_{\mathrm{cuts}} p_i \le \frac{1120k^2}{\rho_h} \mathbb{E}|X_i - m_i| \le \frac{1120k^2}{\rho_h} \mathbb{E}|X_i - X_i'|,$$

where  $X'_i$  is an independent copy in the same current cell. The last inequality is Jensen's inequality. These expectations still use the current-cell conditional laws.

For a fixed level-h partition, integrating the cells out gives the symmetric coupling

$$\pi_h = \sum_{A: \nu(A) > 0} \nu(A) \big( \nu(\cdot \mid A) \otimes \nu(\cdot \mid A) \big).$$

Both its marginals equal  $\nu$ , and its pairs have distance at most  $2\rho_h$ . Each of the k coordinate contributions becomes the same integral against  $\pi_h$ . Thus (3.5), averaged over the new cuts and current cells, is at most

<span id="page-10-0"></span>
$$\frac{10080k^4}{\rho_h} \int |x - y| \, d\pi_h(x, y). \tag{3.6}$$

For each band  $2^{-\ell} \leq |x-y| < 2^{1-\ell}$ , the corresponding portion of  $\pi_h$  supplies a feasible mixture in Definition 3.1. Explicitly, the weight assigned to the unordered pair  $\{x,y\}$  is  $\pi_h(x,y) + \pi_h(y,x) = 2\pi_h(x,y)$ . The resulting submeasure has mass  $\sum_{y: 2^{-\ell} \leq |x-y| < 2^{1-\ell}} \pi_h(x,y)$  at x, which is at most  $\nu(\{x\})$ . Its total weight equals the mass of that band under  $\pi_h$ . Therefore (3.6) is at most

<span id="page-10-1"></span>
$$20160k^4 \sum_{\ell: 2^{-\ell} < 2\rho_h} \frac{2^{-\ell}}{\rho_h} c_{\ell}(\nu). \tag{3.7}$$

This estimate also holds after averaging the previous partitions; its right side refers only to the original law  $\nu$ .

Summing all finer scales. For a fixed  $\ell$ , the factors  $2^{-\ell}/\rho_h$  grow by four at each step and are summed only while they are at most two. Hence

$$\sum_{h \ge 0: \, 2^{-\ell} \le 2\rho_h} \frac{2^{-\ell}}{\rho_h} \le \frac{8}{3}.$$

Summing (3.7) in (3.3) proves (3.1); one may take  $C_k = 60000k^4$ . The separating depth J disappears from the bound. In particular, the estimate includes separations smaller than any prescribed exponential scale.

For a fixed finite law only finitely many pair capacities are nonzero. Later we will apply Lemma 3.2 to a finite family of finite laws for each fixed block count. Their nonzero capacities therefore lie in a common finite range, although the upper endpoint need not have any effective bound.

### <span id="page-11-0"></span>**4 Conditioning on block types**

Let Φ = (*φi*)*i*∈<sup>Λ</sup> be a finite affine iterated function system on R, where *φi*(*x*) = *rix* + *t<sup>i</sup>* and 0 *<* |*r<sup>i</sup>* | *<* 1. Let *p* = (*pi*)*i*∈<sup>Λ</sup> be a strictly positive probability vector, and let *µ* be its self-similar measure. Write *G<sup>n</sup>* for the random complete affine map obtained from *n* independent symbols with law *p*, and let *h* = lim*n*→∞ *H*(*Gn*)*/n* be its entropy rate. Throughout this section assume

<span id="page-11-2"></span>
$$d := \dim_H \mu < 1, \qquad d\chi < h, \qquad \chi = -\sum_{i \in \Lambda} p_i \log |r_i|. \tag{4.1}$$

All logarithms have base 2. We will find finite conditional coding laws whose exact entropy exceeds their entropy at a prescribed scale by a positive multiple of the number of blocks. Lemma [3.2](#page-8-3) will then turn this deficit into pair mass across finite bands of arbitrarily fine scales.

We condition on the number of occurrences of each symbol in a short block. These counts fix its signed contraction. Once all block contractions are fixed, the translation determines the complete composed map. The entropy cost of recording the counts is small, so the conditional translations retain almost all the map entropy. This argument allows distinct words to define the same map. The block-type disintegration is due to Galicer–Saglietti–Shmerkin–Yavicoli [\[8,](#page-20-14) Section 6.4, Lemma 6.6] and is developed further by Saglietti–Shmerkin–Solomyak [\[17,](#page-21-6) Lemma 6.2]; Käenmäki–Orponen explicitly allow repeated indexed maps [\[12,](#page-20-15) Section 2.2, Proposition 2.8]. We retain the signed contraction and estimate the entropy of the complete map after collisions have been combined.

#### <span id="page-11-1"></span>**4.1 Parameters and conditional coding laws**

Write *m* = |Λ|. The second inequality in [\(4.1\)](#page-11-2) implies *h >* 0, hence *m* ≥ 2. Choose *α > χ* such that *dα < h*. For *d >* 0 we may take *χ < α < h/d*; for *d* = 0 we may take *α* = *χ* + 1. Choose an integer *b* ≥ 1 sufficiently large that

$$m \log(b+1) < b(h-d\alpha),$$

and set

<span id="page-11-3"></span>
$$A = b\alpha, \qquad A' = \frac{b(\chi + \alpha)}{2}, \qquad h_b = bh - m\log(b+1).$$
 (4.2)

Then

$$b\chi < A' < A, \qquad \gamma := h_b - dA > 0. \tag{4.3}$$

These parameters remain fixed throughout the rest of the proof.

Group the iid symbols with law *p* into words *W*0*, W*1*, . . .* ∈ Λ *b* . For *w* ∈ Λ *b* let type(*w*) = (*κi*)*i*∈Λ, where *κ<sup>i</sup>* counts the occurrences of *i* in *w*. The set T*<sup>b</sup>* of types consists of the nonnegative integer vectors with ∑︁ *<sup>i</sup> κ<sup>i</sup>* = *b*, and has cardinality at most (*b* + 1)*m*. For *κ* ∈ T*b*, define

$$N_{\kappa} = \frac{b!}{\prod_{i} \kappa_{i}!}, \qquad q_{\kappa} = N_{\kappa} \prod_{i} p_{i}^{\kappa_{i}}, \qquad Q_{\kappa} = \text{Law}(W_{0} \mid \text{type}(W_{0}) = \kappa).$$

Every word of type *κ* has probability ∏︁ *i p κi i* , so *Q<sup>κ</sup>* is uniform on its *N<sup>κ</sup>* words. Equivalently, we can generate the original coding by first choosing independent types *ω*0*, ω*1*, . . .* with distribution *q*, then choosing the words independently with respective conditional laws *Qω*<sup>0</sup> *, Qω*<sup>1</sup> *, . . .*. This follows by multiplying the probabilities of any finite sequence of blocks. In particular it preserves the original, possibly unequal, symbol weights *p<sup>i</sup>* .

Write *ω* = (*ωh*)*h*≥<sup>0</sup> for the type sequence and *θω* = (*ωh*+1)*h*≥<sup>0</sup> for its shift. For *j* ≥ 0, let F*<sup>j</sup>* be the sigma-algebra generated by *ω*0*, . . . , ωj*−1; F<sup>0</sup> is trivial. For a type *κ* and an environment *ω*, define

$$r(\kappa) = \prod_{i \in \Lambda} r_i^{\kappa_i}, \qquad R_j = R_j(\omega) = \prod_{h < j} r(\omega_h), \qquad \sigma_j = -\log|R_j|,$$
 (4.4)

with  $R_0 = 1$  and  $\sigma_0 = 0$ . Thus  $R_j$  is  $\mathcal{F}_j$ -measurable, including its sign. Let

$$D = \max_{\kappa \in \mathcal{T}_b} (-\log |r(\kappa)|).$$

The increments of  $\sigma_j$  are iid bounded positive random variables of mean  $b\chi$ , and  $0 \le \sigma_j \le Dj$ . Given  $\omega$ , use the independent conditional block draws above to define

<span id="page-12-0"></span>
$$\nu_{\omega,n} = \text{Law}_{\omega} \left( \sum_{h=0}^{n-1} R_h \varphi_{W_h}(0) \right), \qquad \mu_{\omega} = \text{Law}_{\omega} \left( \sum_{h=0}^{\infty} R_h \varphi_{W_h}(0) \right). \tag{4.5}$$

Here  $\text{Law}_{\omega}$  denotes the law under those conditional word draws. The infinite sum converges uniformly, since the block translations form a finite set and  $\max_i |r_i| < 1$ . The law  $\nu_{\omega,n}$  depends only on  $\mathcal{F}_n$ , whereas  $\mu_{\omega}$  can depend on the entire environment. Averaging over the types gives  $\mu = \mathbb{E}\mu_{\omega}$ . For any real  $u \neq 0$  and any law  $\lambda$ , write  $\mathsf{D}_u \lambda = \mathsf{Law}(uX)$  when X has law  $\lambda$ ; this notation retains the sign of u.

For  $n \geq 1$ , let  $\Omega_n = (\omega_0, \dots, \omega_{n-1})$  be the tuple of the first n types, and put

$$\rho_n = 2^{-\lceil An \rceil}, \qquad E_n = \{\omega : \sigma_n \le A'n\}, \qquad a_n = \lceil An \rceil - 1. \tag{4.6}$$

<span id="page-12-5"></span>**Lemma 4.1** (Entropy retained by types). For a system satisfying (4.1), with the parameters (4.2) and conditional laws (4.5), for every  $n \ge 1$  and s > 0 we have

<span id="page-12-3"></span><span id="page-12-1"></span>
$$\mathbb{E}H(\nu_{\omega,n}) = H(G_{bn} \mid \Omega_n) \ge nh_b, \tag{4.7}$$

$$\mathbb{E}H_s^0(\nu_{\omega,n}) \le H_s^0(\mu) + 1. \tag{4.8}$$

Moreover, there are  $\varepsilon > 0$  and an integer  $n_0$  such that for every  $n \geq n_0$ ,

<span id="page-12-4"></span>
$$\mathbb{E}\Big[\mathbf{1}_{E_n}\big(H(\nu_{\omega,n}) - H^0_{\rho_n}(\nu_{\omega,n})\big)\Big] \ge \varepsilon n. \tag{4.9}$$

*Proof.* Fix  $\Omega_n$ . The composition corresponding to a tuple  $(w_0,\ldots,w_{n-1})$  of allowed blocks is

$$\varphi_{w_0 \cdots w_{n-1}}(x) = R_n x + \sum_{h < n} R_h \varphi_{w_h}(0).$$

Its signed slope  $R_n$  is fixed by  $\Omega_n$ , and its translation has law  $\nu_{\omega,n}$ . Thus the complete map and its translation determine one another under this conditioning, even when several words give the same map. It follows that

$$\mathbb{E}H(\nu_{\omega,n}) = H(G_{bn} \mid \Omega_n).$$

There are at most  $(b+1)^m$  types, and the block types are independent, so  $H(\Omega_n) \leq nm \log(b+1)$ . The entropy-rate definition gives  $H(G_{bn}) \geq bnh$ . Therefore

$$H(G_{bn} \mid \Omega_n) \ge H(G_{bn}) - H(\Omega_n)$$
  
  $\ge bnh - nm \log(b+1) = nh_b.$ 

This conditioning inequality does not require  $\Omega_n$  to be a function of  $G_{bn}$ ; equal maps may arise from different type tuples. This proves (4.7).

We next compare the finite sum with the original measure at a fixed grid scale. Translation changes fixed-grid entropy by at most one bit: for any bounded random variable X and  $t \in \mathbb{R}$ ,

<span id="page-12-2"></span>
$$H_s^0(X+t) \ge H_s^0(X) - 1.$$
 (4.10)

This is the fixed-grid bound in Lemma [2.1,](#page-4-3) Equation [\(2.4\)](#page-4-2).

Condition now only on F*n*. The original symbols after the first *bn* positions are still independent with law *p*, and are independent of the prefix. Consequently the full coding law conditional on F*<sup>n</sup>* is

$$\lambda_{\omega} = \nu_{\omega,n} * \mathsf{D}_{R_n} \mu, \qquad \mu = \mathbb{E} \lambda_{\omega}.$$

For each fixed type prefix this convolution is a mixture of translations of *νω,n*. Applying concavity of fixed-grid entropy first to these translations and then to the type mixture, and using [\(4.10\)](#page-12-2), gives

$$H_s^0(\mu) \ge \mathbb{E}H_s^0(\lambda_\omega) \ge \mathbb{E}H_s^0(\nu_{\omega,n}) - 1.$$

All entropies are finite because the laws have bounded support. The sign of *R<sup>n</sup>* affects only the random translation in this argument. This proves [\(4.8\)](#page-12-3).

Set *V<sup>n</sup>* = *H*(*νω,n*) − *H*<sup>0</sup> *ρn* (*νω,n*). Quantization is a function of the exact finite value, so

<span id="page-13-1"></span>
$$0 \le V_n \le H(\nu_{\omega,n}) \le nb \log m. \tag{4.11}$$

By Lemma [2.2,](#page-5-0) lim sup*s*↓<sup>0</sup> *H*<sup>0</sup> *s* (*µ*)*/* log(1*/s*) ≤ *d*. Choose *η* = *γ/*(4*A*) *>* 0. For all sufficiently large *n*, the preceding estimates give

$$\mathbb{E}V_n \ge nh_b - (d+\eta)\lceil An\rceil - 1$$
  
 
$$\ge \frac{3}{4}\gamma n - (d+\eta) - 1 \ge \frac{1}{2}\gamma n.$$

The law of large numbers and *bχ < A*′ imply P(*E<sup>c</sup> n* ) → 0. By [\(4.11\)](#page-13-1), after increasing the threshold on *n*,

$$\mathbb{E}[\mathbf{1}_{E_n^c} V_n] \le nb \log m \, \mathbb{P}(E_n^c) \le \frac{1}{4} \gamma n.$$

Thus [\(4.9\)](#page-12-4) holds with *ε* = *γ/*4.

#### <span id="page-13-0"></span>**4.2 From the deficit to bands of pair mass**

The preceding lemma produces entropy that is invisible at scale *ρn*. To apply the finite-law estimate, we must also control the number of possible sums of several independent copies of a conditional prefix. Fixing the types makes that count uniform in the environment.

<span id="page-13-3"></span>**Proposition 4.2** (Pair mass in finite scale bands)**.** *Under the assumptions and notation of Lemma [4.1,](#page-12-5) there exist c >* 0 *and an integer n*<sup>0</sup> *such that, for each n* ≥ *n*0*, there is a deterministic finite integer B<sup>n</sup>* ≥ *a<sup>n</sup> satisfying*

<span id="page-13-2"></span>
$$\mathbb{E}\left[\mathbf{1}_{E_n} \sum_{\ell=a_n}^{B_n} c_{\ell}(\nu_{\omega,n})\right] \ge cn. \tag{4.12}$$

*Here cℓ*(*ν*) *is the maximum total weight of fair two-point laws with separations in* [2−*<sup>ℓ</sup> ,* 2 1−*ℓ* ) *whose weighted sum is a submeasure of ν, as in Lemma [3.2.](#page-8-3) The constants b, A, A*′ *, c, n*<sup>0</sup> *are independent of n and ω; no growth bound on B<sup>n</sup> is asserted.*

*Proof.* Let D*<sup>b</sup>* = {*φw*(0) : *w* ∈ Λ *<sup>b</sup>*}. It has at most *m<sup>b</sup>* elements. For fixed types, write *S* = supp *νω,n*. Since every *R<sup>h</sup>* is fixed by the types,

$$S \subseteq \sum_{h < n} R_h \mathcal{D}_b, \qquad kS \subseteq \sum_{h < n} R_h (k \mathcal{D}_b) \quad (k \ge 1).$$

A sum of *k* elements of D*<sup>b</sup>* is specified by the number of occurrences of each digit. Each count belongs to {0*, . . . , k*}, so |*k*D*b*| ≤ (*k* + 1)*m<sup>b</sup>* and hence

<span id="page-14-1"></span>
$$\log|kS| \le nm^b \log(k+1). \tag{4.13}$$

This is an upper bound regardless of any collisions among the represented sums and regardless of the signs of the *Rh*.

With *b* and *ε* already fixed, choose an integer *k* so large that

$$m^b \log(k+1) < \frac{k\varepsilon}{2}.$$

Apply Lemma [3.2](#page-8-3) to each *νω,n* at scale *ρn*. Its conclusion, with a positive constant *C<sup>k</sup>* depending only on *k*, is

$$k(H(\nu_{\omega,n}) - H^0_{\rho_n}(\nu_{\omega,n})) \le \log|kS| + C_k \sum_{\ell \ge a_n} c_\ell(\nu_{\omega,n});$$

the index condition follows from 2 <sup>−</sup>*<sup>ℓ</sup>* ≤ 2*ρ<sup>n</sup>* if and only if *ℓ* ≥ *an*. Multiply by **1***E<sup>n</sup>* and take expectations. Lemma [4.1](#page-12-5) and [\(4.13\)](#page-14-1) give

$$C_k \mathbb{E}\left[\mathbf{1}_{E_n} \sum_{\ell \geq a_n} c_\ell(\nu_{\omega,n})\right] \geq k\varepsilon n - nm^b \log(k+1) \geq \frac{k\varepsilon n}{2}.$$

For fixed *n* there are finitely many type prefixes and thus finitely many laws *νω,n*, all with finite support. Collect the dyadic band indices of all distinct pairs of support points in all these laws into a finite set *J<sup>n</sup>* ⊂ Z, and set

$$B_n = \max(\{a_n\} \cup J_n).$$

For every environment, *cℓ*(*νω,n*) = 0 when *ℓ > Bn*. Thus the infinite sum in the last inequality equals the sum from *a<sup>n</sup>* to *Bn*, and [\(4.12\)](#page-13-2) follows with *c* = *kε/*(2*Ck*).

The bands in Proposition [4.2](#page-13-3) can extend far beyond the scale 2 <sup>−</sup>*An*. Their finiteness is enough: the next step will select successive block lengths after the earlier upper endpoints *B<sup>n</sup>* are known. No quantitative separation of distinct cylinder translations has been used.

## <span id="page-14-0"></span>**5 Disjoint windows of entropy gain**

Proposition [4.2](#page-13-3) supplies a linear amount of fair-pair weight in a finite interval of logarithmic depths for every sufficiently long block segment. We now turn this weight into entropy gain. The difficulty is that the depth interval may extend arbitrarily far. We choose several segments whose depth intervals are separated, and show that their gains occupy disjoint windows of block indices. At each physical scale the total gain is bounded, whereas every chosen interval contributes the same positive amount after averaging over scales.

Throughout this section, retain the environment and constants from Section [4.](#page-11-0) Thus *σ<sup>j</sup>* = − log |*R<sup>j</sup>* | is the contraction depth after *j* blocks, *D* bounds each block's depth, and F*<sup>j</sup>* = *σ*(*ω*0*, . . . , ωj*−1) records the first *j* types. In particular, *σ<sup>j</sup>* ≤ *Dj*. The logarithmic-depth bands are [*an, Bn*], where *a<sup>n</sup>* = ⌈*An*⌉ − 1, and their expected total weight on *E<sup>n</sup>* = {*σ<sup>n</sup>* ≤ *A*′*n*} is at least *cn*.

Let *θ* denote the left shift of the type sequence. Define the suffix laws, including their contraction from the initial scale, by

$$\tau_j = \mathsf{D}_{R_j} \mu_{\theta^j \omega}, \qquad j \ge 0.$$

The independent conditional block draws give the pathwise identity

<span id="page-15-1"></span>
$$\tau_j = (\mathsf{D}_{R_j} \nu_{\theta^j \omega, n}) * \tau_{j+n}, \qquad n \ge 1. \tag{5.1}$$

All these laws have compact support. The signs of *R<sup>j</sup>* are retained in the laws; only scale changes use |*R<sup>j</sup>* |.

By Lemma [2.3,](#page-5-1) choose *δ >* 0 such that

$$\Delta_v(\mu) := 1 - G_{v,2v}(\mu) \ge \delta \qquad (v > 0).$$

Fix an integer *M >* 4 with 5*/M < δ/*2. For an integer target depth *L* ≥ 1, write *r* = 2−*<sup>L</sup>* and define

<span id="page-15-2"></span>
$$g_j = G_{r/M,Mr}(\tau_j). (5.2)$$

Here and below *g<sup>j</sup>* depends on *L* and *ω*. The ratio of the two window scales is the integer *M*<sup>2</sup> . Lemma [2.1](#page-4-3) and [\(5.1\)](#page-15-1) therefore imply, for every environment,

<span id="page-15-4"></span>
$$0 \le g_j \le 2\log M, \qquad g_j \ge g_{j+1}. \tag{5.3}$$

### <span id="page-15-0"></span>**5.1 A gain after averaging the unobserved future**

An individual conditional tail need not satisfy the nonsaturation bound for *µ*. To use that bound, we condition only on the types through the end of the finite block segment producing a fair pair. The unobserved future types then average its tail law back to a scaled copy of *µ*.

<span id="page-15-3"></span>**Lemma 5.1** (Conditional pair gain)**.** *For all integers j* ≥ 0*, n* ≥ 1*, and L* ≥ 1*, with g<sup>j</sup> as in* [\(5.2\)](#page-15-2)*,*

$$\mathbb{E}[g_j - g_{j+n} \mid \mathcal{F}_{j+n}] \ge \frac{\delta}{2} c_{L-\lceil \sigma_j \rceil}(\nu_{\theta^j \omega, n}). \tag{5.4}$$

*Proof.* Condition on F*j*+*<sup>n</sup>* and put *ℓ* = *L*− ⌈*σj*⌉. The finite law *ν<sup>θ</sup> <sup>j</sup>ω,n*, the signed products *R<sup>j</sup> , Rj*+*n*, and *ℓ* are now fixed. Choose a fair-pair decomposition attaining *cℓ*(*ν<sup>θ</sup> <sup>j</sup>ω,n*). Such a choice is measurable in F*j*+*n*: for fixed *j, n, L* there are only finitely many initial type sequences, so one may fix a maximizer for each of them.

A selected pair of distance *u* ∈ [2−*<sup>ℓ</sup> ,* 2 1−*ℓ* ) has distance *v* = |*R<sup>j</sup>* |*u* after scaling. Since *r* = 2−*L*,

$$\frac{v}{r} \in \left[2^{\lceil \sigma_j \rceil - \sigma_j}, 2^{1 + \lceil \sigma_j \rceil - \sigma_j}\right) \subset [1, 4).$$

Thus *r/M < v < Mr* and

$$\frac{r/M}{v} + \frac{v}{Mr} \le \frac{5}{M}.$$

Even if *R<sup>j</sup>* is negative, the scaled pair, after ordering its endpoints, is a translate of the fair law on {0*, v*}. Translation invariance and Lemma [2.4](#page-7-2) show that this pair increases the window entropy of *τj*+*<sup>n</sup>* by at least

$$\Delta_v(\tau_{j+n}) - \frac{5}{M}.$$

The types beginning at index *j* + *n* are independent of F*j*+*n*. Since averaging *µ<sup>ω</sup>* over the environment gives *µ*, their conditional mean is the identity of measures

$$\mathbb{E}[\tau_{j+n} \mid \mathcal{F}_{j+n}] = \mathsf{D}_{R_{j+n}}\mu.$$

The functional ∆*<sup>v</sup>* = 1 − *Gv,*2*<sup>v</sup>* is convex by Lemma [2.1.](#page-4-3) Each chosen distance *v* is fixed under the present conditioning. Hence Jensen's inequality and signed scaling give

$$\mathbb{E}[\Delta_v(\tau_{j+n}) \mid \mathcal{F}_{j+n}] \ge \Delta_v(\mathsf{D}_{R_{j+n}}\mu)$$

$$= \Delta_{v/|R_{j+n}|}(\mu) \ge \delta.$$

Apply concavity of *Gr/M,Mr* to the selected pairs and the residual positive measure in the prefix law. If the residual mass is nonzero, normalize it to a probability law; convolution with that law contributes a nonnegative gain by Lemma [2.1,](#page-4-3) since the scale ratio is *M*<sup>2</sup> . The same statement is vacuous when the residual mass is zero. Summing the conditional lower bounds for all the selected pairs therefore gives

$$\mathbb{E}[g_j - g_{j+n} \mid \mathcal{F}_{j+n}] \ge \left(\delta - \frac{5}{M}\right) c_\ell(\nu_{\theta^j \omega, n}) \ge \frac{\delta}{2} c_\ell(\nu_{\theta^j \omega, n}),$$

as required.

### <span id="page-16-0"></span>**5.2 Choosing disjoint block windows**

Fix any positive integer *q*. Choose sufficiently large integers *n*<sup>1</sup> *<* · · · *< n<sup>q</sup>* successively so that Proposition [4.2](#page-13-3) applies, *an<sup>i</sup>* ≥ 1, and

<span id="page-16-1"></span>
$$a_{n_i} - A'n_i - 1 > B_{n_h} (h < i).$$
 (5.5)

This is possible because the previously chosen *Bn<sup>h</sup>* are finite and

$$a_n - A'n - 1 = \lceil An \rceil - A'n - 2 \ge (A - A')n - 2 \longrightarrow \infty.$$

In particular, the choice uses no upper bound on how fast *B<sup>n</sup>* grows. Call [*an<sup>i</sup> , Bn<sup>i</sup>* ] band *i*. Larger *i* means finer physical scales, since [\(5.5\)](#page-16-1) gives *an<sup>i</sup> > Bn<sup>h</sup>* for *h < i*.

Choose an even integer *T* with

$$\frac{T}{2} > \max_{1 \le i \le q} B_{n_i}. \tag{5.6}$$

For band *i*, use the candidate starts

$$J_i = \left\{ kn_i : k \in \mathbb{Z}, \ 0 \le k \le \left\lfloor \frac{T}{2Dn_i} \right\rfloor \right\}. \tag{5.7}$$

For each target *L* ∈ {1*, . . . , T*}, retain the window [*j, j* + *ni*), *j* ∈ *J<sup>i</sup>* , exactly on the event

<span id="page-16-2"></span>
$$\mathcal{A}_{i,j,L} = \left\{ \sigma_{j+n_i} - \sigma_j \le A' n_i, \quad a_{n_i} \le L - \lceil \sigma_j \rceil \le B_{n_i} \right\}. \tag{5.8}$$

This event belongs to F*j*+*n<sup>i</sup>* , the same sigma-algebra as the conditioning in Lemma [5.1.](#page-15-3)

The reason for the separation condition is simple. As a block start *j* moves forward, the adjusted target depth *L* − ⌈*σj*⌉ is nonincreasing. A retained window in a finer band cannot decrease this depth far enough to reach any coarser band. The next lemma makes this order precise for every environment.

$$\begin{array}{cccccccccccccccccccccccccccccccccccc$$

<span id="page-17-3"></span>Figure 1: At a fixed target depth, a retained window from a finer band ends before any retained window from a coarser band begins. Here *x<sup>j</sup>* = *L* − ⌈*σj*⌉ is nonincreasing in the block index. The schematic is not to scale.

**Lemma 5.2** (Disjoint retained windows)**.** *For each fixed environment and target L* ∈ {1*, . . . , T*}*, all the retained windows in* [\(5.8\)](#page-16-2) *are pairwise disjoint. Consequently,*

<span id="page-17-2"></span>
$$\sum_{i=1}^{q} \sum_{j \in J_i} \mathbf{1}_{\mathcal{A}_{i,j,L}} (g_j - g_{j+n_i}) \le 2 \log M.$$
 (5.9)

*Proof.* Set *x<sup>j</sup>* = *L*− ⌈*σj*⌉; this is nonincreasing in *j*. If the band-*i* window [*j, j* +*ni*) is retained, then

$$\lceil \sigma_{j+n_i} \rceil - \lceil \sigma_j \rceil \le \sigma_{j+n_i} - \sigma_j + 1 \le A' n_i + 1,$$

so

<span id="page-17-1"></span>
$$x_{j+n_i} \ge a_{n_i} - A'n_i - 1. (5.10)$$

If [*k, k* + *nh*) is a retained window in a coarser band *h < i*, then *x<sup>k</sup>* ≤ *Bn<sup>h</sup>* . By [\(5.5\)](#page-16-1) and [\(5.10\)](#page-17-1),

$$x_{j+n_i} > B_{n_h} \ge x_k.$$

Monotonicity of *x<sup>j</sup>* forces *k > j* + *n<sup>i</sup>* . Thus the window from the finer band ends before the window from the coarser band starts. Within a single band, distinct starts are distinct multiples of its length *ni* , so its half-open windows also do not overlap.

List the retained windows in increasing order as [*u*1*, v*1)*, . . . ,* [*u<sup>N</sup> , v<sup>N</sup>* ), with *v<sup>t</sup>* ≤ *ut*+1. By [\(5.3\)](#page-15-4),

$$\sum_{t=1}^{N} (g_{u_t} - g_{v_t}) \le g_{u_1} - g_{v_N} \le 2 \log M.$$

The empty sum is zero. This proves [\(5.9\)](#page-17-2).

Figure [1](#page-17-3) shows the order of retained windows from two different bands in this proof.

#### <span id="page-17-0"></span>**5.3 Summing over target depths**

The disjointness lemma bounds the total gain at one physical scale. Summing over targets recovers every pair scale in each band. Indeed, for a candidate *j* ∈ *J<sup>i</sup>* ,

$$0 \le \sigma_j \le Dj \le T/2$$
.

Because *T* is even, this also gives 0 ≤ ⌈*σj*⌉ ≤ *T /*2. Each integer *ℓ* ∈ [*an<sup>i</sup> , Bn<sup>i</sup>* ] therefore occurs exactly once as *L* − ⌈*σj*⌉ for 1 ≤ *L* ≤ *T*: take *L* = *ℓ* + ⌈*σj*⌉. Its lower bound is 1, and its upper bound is at most *Bn<sup>i</sup>* + *T /*2 *< T*.

Each band has at least *T /*(2*Dni*) candidate starts, and each contributes expected pair mass at least *cn<sup>i</sup>* after summing the targets. The block length cancels, so every band supplies a fixed multiple of *T*. Take expectations in [\(5.9\)](#page-17-2). Since the retention indicator is F*j*+*n<sup>i</sup>* -measurable, the tower property and Lemma [5.1](#page-15-3) apply to each summand. Sum the result over *L* = 1*, . . . , T* and use the preceding exact correspondence to obtain

$$2T \log M \ge \frac{\delta}{2} \sum_{i=1}^{q} \sum_{j \in J_i} \mathbb{E} \left[ \mathbf{1}_{E_{n_i}}(\theta^j \omega) \sum_{\ell=a_{n_i}}^{B_{n_i}} c_{\ell}(\nu_{\theta^j \omega, n_i}) \right]$$

$$\ge \frac{\delta c}{2} \sum_{i=1}^{q} |J_i| n_i \ge \frac{\delta cqT}{4D}. \tag{5.11}$$

The second inequality uses Proposition [4.2](#page-13-3) and the identical distribution of the type environment under *θ j* ; independence between different candidate windows is not needed. The last inequality follows from the exact count

<span id="page-18-1"></span>|*Ji* | = ⌊︃ *T* 2*Dn<sup>i</sup>* ⌋︃ + 1 ≥ *T* 2*Dn<sup>i</sup> .*

After canceling *T*, [\(5.11\)](#page-18-1) bounds the arbitrary integer *q* by 8*D* log *M/*(*δc*). All the constants in this bound were fixed before *q* was chosen, so this is impossible.

*Completion of the proof of Theorem [1.1.](#page-1-0)* The standard upper bound gives dim*<sup>H</sup> µ* ≤ min{1*, h/χ*}. If the inequality were strict, then *d* = dim*<sup>H</sup> µ* would satisfy *d <* 1 and *dχ < h*. Section [4](#page-11-0) would supply the pair bands used above, and [\(5.11\)](#page-18-1) would give a contradiction. Therefore dim*<sup>H</sup> µ* = min{1*, h/χ*} for the prescribed positive vector *p*. Since *p* was arbitrary, the conclusion holds for every such vector, including the cases *h* = *χ* and *h > χ*.

### <span id="page-18-0"></span>**6 Overlap conventions and dimension of the attractor**

We first reconcile the two usual word-length conventions for an exact overlap. The following observation also appears in [\[10,](#page-20-6) footnote 3]. The nonzero contraction hypothesis is useful here as well as in the proof of the measure theorem.

**Lemma 6.1.** *For a finite family of maps x* ↦→ *rix* + *t<sup>i</sup> with* 0 *<* |*r<sup>i</sup>* | *<* 1*, an equality of maps for two distinct nonempty words of arbitrary lengths implies such an equality for two distinct words of the same length.*

*Proof.* Suppose *φ<sup>u</sup>* = *φ<sup>v</sup>* and *u* ̸= *v*. If *u* were a proper prefix of *v*, writing *v* = *uw* and cancelling the invertible map *φ<sup>u</sup>* would give *φ<sup>w</sup>* = id. This is impossible because a nonempty word has absolute contraction less than one. The same applies with the words interchanged. Now *φuv* = *φ<sup>u</sup>* ◦ *φ<sup>v</sup>* = *φ<sup>v</sup>* ◦ *φ<sup>u</sup>* = *φvu*. The words *uv* and *vu* have the same length and are distinct: if they were equal, their first min{|*u*|*,* |*v*|} symbols would show that either *u* = *v* or the shorter word is a proper prefix of the longer.

<span id="page-18-2"></span>**Corollary 6.2** (No exact overlaps)**.** *Let* Φ *be a finite nonempty indexed family of real similarities with* 0 *<* |*r<sup>i</sup>* | *<* 1 *and no exact overlaps. For every strictly positive probability vector p,*

$$\dim_H \mu_{\Phi,p} = \min\{1, H(p)/\chi(\Phi,p)\}.$$

*Proof.* At every length *n*, distinct words give distinct complete maps. Hence *G<sup>n</sup>* is an injective function of its symbol word, so *H*(*Gn*) = *nH*(*p*) and *h*RW = *H*(*p*). Apply Theorem [1.1.](#page-1-0)

Let *K*<sup>Φ</sup> be the compact attractor, equivalently the set of all coding limits. Its similarity dimension *s*<sup>∗</sup> is the unique number *s*<sup>∗</sup> ≥ 0 satisfying

$$\sum_{i \in \Lambda} |r_i|^{s_*} = 1.$$

For at least two symbols, existence and uniqueness follow because this sum is continuous and strictly decreasing from |Λ| *>* 1 to zero. For one symbol its unique solution is zero.

**Corollary 6.3.** *For a finite nonempty family of similarities of* R *with arbitrary real translations and* 0 *<* |*r<sup>i</sup>* | *<* 1*, absence of exact overlaps implies*

$$\dim_H K_{\Phi} = \min\{1, s_*\}.$$

*Proof.* For one map the attractor is its fixed point and *s*<sup>∗</sup> = 0. For at least two maps choose the strictly positive weights *p<sup>i</sup>* = |*r<sup>i</sup> s*∗ . Then *H*(*p*) = *s*∗*χ*(Φ*, p*). Corollary [6.2](#page-18-2) gives a measure supported on *K*<sup>Φ</sup> of dimension min{1*, s*∗}, which is a lower bound for its set dimension. For the upper bound, if *a > s*∗, the level-*n* cylinder sets cover *K*Φ, their diameters tend uniformly to zero, and

$$\sum_{u \in \Lambda^n} (\operatorname{diam} \varphi_u(K_{\Phi}))^a = (\operatorname{diam} K_{\Phi})^a \left(\sum_i |r_i|^a\right)^n \longrightarrow 0.$$

The zero-diameter case is immediate. Thus dim*<sup>H</sup> K*<sup>Φ</sup> ≤ *s*∗, and the ambient upper bound is one.

<span id="page-19-0"></span>**Corollary 6.4.** *Let m* ≥ 2*,* 0 *< λ <* 1*, and t*1*, . . . , t<sup>m</sup>* ∈ R*. If the maps x* ↦→ *λx* + *t<sup>i</sup> have no exact overlaps, then for every strictly positive probability vector p their self-similar measure has*

$$\dim_H \mu = \min \left\{ 1, \frac{H(p)}{\log(1/\lambda)} \right\}.$$

*Proof.* Apply Corollary [6.2](#page-18-2) with *r<sup>i</sup>* = *λ* for every *i*. Since the weights sum to one, *χ* = log(1*/λ*).

**Corollary 6.5** (Three maps)**.** *Let* 0 *< λ <* 1 *and t* ∈ R*. If the indexed maps*

$$x \longmapsto \lambda x, \qquad x \longmapsto \lambda x + 1, \qquad x \longmapsto \lambda x + t$$

*have no exact overlaps, then for every p*0*, p*1*, p*<sup>2</sup> *>* 0 *with p*<sup>0</sup> + *p*<sup>1</sup> + *p*<sup>2</sup> = 1*, their self-similar measure satisfies*

$$\dim_{H} \mu = \min \left\{ 1, \frac{-\sum_{i=0}^{2} p_{i} \log p_{i}}{\log(1/\lambda)} \right\}.$$

*Proof.* Apply Corollary [6.4](#page-19-0) with translations 0*,* 1*, t*.

No claim of absolute continuity, effective separation, or a quantitative rate of convergence follows from these dimension statements. In particular, the finite upper endpoints of the scale ranges used in the proof have no asserted effective bound.

### **References**

- <span id="page-20-12"></span>[1] Simon Baker. Iterated function systems with super-exponentially close cylinders. *Advances in Mathematics*, 379:107548, 2021. [doi:10.1016/j.aim.2020.107548.](https://doi.org/10.1016/j.aim.2020.107548)
- <span id="page-20-13"></span>[2] Balázs Bárány and Antti Käenmäki. Super-exponential condensation without exact overlaps. *Advances in Mathematics*, 379:107549, 2021. [doi:10.1016/j.aim.2020.107549.](https://doi.org/10.1016/j.aim.2020.107549)
- <span id="page-20-7"></span>[3] Balázs Bárány and Manuj Verma. Hausdorff dimension of self-similar measures and sets with common fixed point structure, 2026. [arXiv:2507.05835v2.](https://arxiv.org/abs/2507.05835v2)
- <span id="page-20-8"></span>[4] Emmanuel Breuillard and Péter P. Varjú. On the dimension of Bernoulli convolutions. *Annals of Probability*, 47(4):2582–2617, 2019. [doi:10.1214/18-AOP1324.](https://doi.org/10.1214/18-AOP1324)
- <span id="page-20-3"></span>[5] Paul Erdős. On a family of symmetric Bernoulli convolutions. *American Journal of Mathematics*, 61:974–976, 1939. [doi:10.2307/2371641.](https://doi.org/10.2307/2371641)
- <span id="page-20-11"></span>[6] De-Jun Feng and Zhou Feng. Dimension of homogeneous iterated function systems with algebraic translations. *Journal of the London Mathematical Society*, 112(1):e70222, 2025. [doi:10.1112/jlms.70222.](https://doi.org/10.1112/jlms.70222)
- <span id="page-20-0"></span>[7] De-Jun Feng and Huyi Hu. Dimension theory of iterated function systems. *Communications on Pure and Applied Mathematics*, 62(11):1435–1500, 2009. [doi:10.1002/cpa.20276.](https://doi.org/10.1002/cpa.20276)
- <span id="page-20-14"></span>[8] Daniel Galicer, Santiago Saglietti, Pablo Shmerkin, and Alexia Yavicoli. *L <sup>q</sup>* dimensions and projections of random measures. *Nonlinearity*, 29(9):2609–2640, 2016. [doi:10.1088/0951-](https://doi.org/10.1088/0951-7715/29/9/2609) [7715/29/9/2609.](https://doi.org/10.1088/0951-7715/29/9/2609)
- <span id="page-20-5"></span>[9] Adriano M. Garsia. Entropy and singularity of infinite convolutions. *Pacific Journal of Mathematics*, 13(4):1159–1169, 1963. [Online text.](https://msp.org/pjm/1963/13-4/pjm-v13-n4-p09-p.pdf)
- <span id="page-20-6"></span>[10] Michael Hochman. On self-similar sets with overlaps and inverse theorems for entropy. *Annals of Mathematics*, 180(2):773–822, 2014. [doi:10.4007/annals.2014.180.2.7.](https://doi.org/10.4007/annals.2014.180.2.7)
- <span id="page-20-2"></span>[11] John E. Hutchinson. Fractals and self-similarity. *Indiana University Mathematics Journal*, 30(5):713–747, 1981. [doi:10.1512/iumj.1981.30.30055.](https://doi.org/10.1512/iumj.1981.30.30055)
- <span id="page-20-15"></span>[12] Antti Käenmäki and Tuomas Orponen. Absolute continuity in families of parametrised nonhomogeneous self-similar measures. *Journal of Fractal Geometry*, 10(1/2):169–207, 2023. [doi:10.4171/JFG/127.](https://doi.org/10.4171/JFG/127)
- <span id="page-20-1"></span>[13] P. A. P. Moran. Additive functions of intervals and Hausdorff measure. *Proceedings of the Cambridge Philosophical Society*, 42(1):15–23, 1946. [doi:10.1017/S0305004100022684.](https://doi.org/10.1017/S0305004100022684)
- <span id="page-20-4"></span>[14] Yuval Peres and Boris Solomyak. Absolute continuity of Bernoulli convolutions, a simple proof. *Mathematical Research Letters*, 3(2):231–239, 1996. [Online text.](https://archive.intlpress.com/site/pub/files/_fulltext/journals/mrl/1996/0003/0002/MRL-1996-0003-0002-a008.pdf)
- <span id="page-20-9"></span>[15] Ariel Rapaport. Proof of the exact overlaps conjecture for systems with algebraic contractions. *Annales Scientifiques de l'École Normale Supérieure*, 55(5):1357–1377, 2022. [doi:10.24033/asens.2518.](https://doi.org/10.24033/asens.2518)
- <span id="page-20-10"></span>[16] Ariel Rapaport and Péter P. Varjú. Self-similar measures associated to a homogeneous system of three maps. *Duke Mathematical Journal*, 173(3):513–602, 2024. [doi:10.1215/00127094-2023-](https://doi.org/10.1215/00127094-2023-0019) [0019.](https://doi.org/10.1215/00127094-2023-0019)

- <span id="page-21-6"></span>[17] Santiago Saglietti, Pablo Shmerkin, and Boris Solomyak. Absolute continuity of non-homogeneous self-similar measures. *Advances in Mathematics*, 335:60–110, 2018. [doi:10.1016/j.aim.2018.06.015.](https://doi.org/10.1016/j.aim.2018.06.015)
- <span id="page-21-1"></span>[18] Károly Simon. Overlapping cylinders: the size of a dynamically defined Cantor-set. In *Ergodic Theory and* Z *<sup>d</sup> Actions*, volume 228 of *London Mathematical Society Lecture Note Series*, pages 259–272. Cambridge University Press, 1996. [doi:10.1017/CBO9780511662812.009.](https://doi.org/10.1017/CBO9780511662812.009)
- <span id="page-21-2"></span>[19] Boris Solomyak. On the random series ∑︁ ±*λ n* (an Erdős problem). *Annals of Mathematics*, 142(3):611–625, 1995. [doi:10.2307/2118556.](https://doi.org/10.2307/2118556)
- <span id="page-21-5"></span>[20] Péter P. Varjú. Absolute continuity of Bernoulli convolutions for algebraic parameters. *Journal of the American Mathematical Society*, 32(2):351–397, 2019. [doi:10.1090/jams/916.](https://doi.org/10.1090/jams/916)
- <span id="page-21-3"></span>[21] Péter P. Varjú. On the dimension of Bernoulli convolutions for all transcendental parameters. *Annals of Mathematics*, 189(3):1001–1011, 2019. [doi:10.4007/annals.2019.189.3.9.](https://doi.org/10.4007/annals.2019.189.3.9)
- <span id="page-21-0"></span>[22] Péter P. Varjú. Entropy rates in the dimension theory of self-similar measures, 2026. [arXiv:2509.22042v2.](https://arxiv.org/abs/2509.22042v2)
- <span id="page-21-4"></span>[23] Zhiren Wang. Quantitative density under higher rank abelian algebraic toral actions. *International Mathematics Research Notices*, 2011(16):3744–3821, 2011. [doi:10.1093/imrn/rnq222.](https://doi.org/10.1093/imrn/rnq222)