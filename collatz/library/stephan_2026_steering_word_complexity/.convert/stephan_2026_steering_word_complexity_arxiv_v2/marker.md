# SUPERLINEAR COMPLEXITY OF THE $(3/2)^n$ STEERING WORD

#### RALF STEPHAN

ABSTRACT. Write  $(3/2)^n = m_n + \varepsilon_n$  with  $m_n$  the nearest integer and  $\varepsilon_n \in [-\frac{1}{2}, \frac{1}{2})$ , and let  $T = (t_n)$ ,  $t_n = 2m_{n+1} - 3m_n$ , be the resulting steering word: the step-by-step record of the map  $x \mapsto \frac{3}{2}x$  on the orbit of 1, coded by nearest-integer rounding. Using results by Corvaja–Zannier and Nair–Kumar–Rout we prove that the subword complexity  $p_T(k)$  of T is superlinear,  $p_T(k)/k \to \infty$ . The argument is completely formalized in Lean 4 and rests on a single external input, the Evertse–Schlickewei S-arithmetic subspace theorem, from which both cited results are themselves derived within the formalization. The formalization moreover uncovered that Theorem 1.3(i) of Nair–Kumar–Rout is false as printed — a strict-positivity hypothesis is missing — and we prove and use a corrected form.

#### 1. Introduction

For a real number x we write  $||x|| = \min_{n \in \mathbb{Z}} |x - n|$  for its distance to the nearest integer. The distribution of the sequence  $(||\alpha^n||)$  for a fixed real  $\alpha > 1$  is poorly understood; already for  $\alpha = 3/2$  it is open whether  $||(3/2)^n|| \to 0$  can fail to hold densely. Mahler [Mah57] proved that for rational  $\alpha > 1$  that is not an integer, and any  $0 < \ell < 1$ , the fractional part of  $\alpha^n$  exceeds  $\ell^n$  for all but finitely many n; Corvaja and Zannier [CZ04] recast and extended this through the Schmidt subspace theorem, and it is their Main Theorem that we shall use below.

This paper concerns not the sizes  $\|(3/2)^n\|$  themselves but the *symbolic dynamics* they generate. Writing  $(3/2)^n = m_n + \varepsilon_n$  with  $m_n \in \mathbb{Z}$  and  $\varepsilon_n \in [-\frac{1}{2}, \frac{1}{2})$ , the increments

$$t_n := 2m_{n+1} - 3m_n \in \{-2, -1, 0, 1, 2\}$$

record, at each step, which integer translate the multiplication-by-3/2 map selects. The word  $T = (t_n)_{n\geq 0}$  is the full itinerary of that autonomous dynamics; we call it the *steering word*. It is the round-to-nearest analogue of the itineraries of the  $\frac{3}{2}$ -dynamics studied through rational base number systems [AFS08]. Its *subword complexity*  $p_T(k)$  is the number of distinct length-k factors it contains. Our main result is the following.

<span id="page-1-0"></span>Theorem 1.1 (Main theorem). The subword complexity of the steering word T is superlinear: for every C there is a K with p<sup>T</sup> (k) > C k for all k ≥ K; equivalently p<sup>T</sup> (k)/k → ∞.

The proof has the shape of a transfer of the Adamczewski–Bugeaud method [\[AB07\]](#page-10-1) for complexity lower bounds of algebraic numbers to the present dynamical word, and it simplifies in one this respect: because the 3 2 -dynamics is autonomous, the bookkeeping is position-uniform, and every repeated factor of T compresses into a single clean Diophantine inequality, with no prefix-anchoring. Concretely the argument runs in three stages.

Stage 0 (Section [2\)](#page-2-0) is an exact identity: a length-k factor of T occurring at two positions a < c forces 3<sup>k</sup> (ε<sup>c</sup> − εa) = 2<sup>k</sup> (εc+<sup>k</sup> − εa+k) and the divisibility 2<sup>k</sup> | m<sup>c</sup> − ma. This already gives two unconditional theorems — T is not eventually periodic (Theorem [2.9\)](#page-4-0), and p<sup>T</sup> (k) ≥ (41/24) k − 3 (Theorem [2.10\)](#page-4-1), strictly above the universal Morse–Hedlund floor k + 1.

Stage 1 (Section [3\)](#page-5-0) reduces Theorem [1.1](#page-1-0) by pigeonhole to a single statement:

> (K) for every θ < 1, the inequality ∥(3/2)<sup>c</sup> − (3/2)a∥ ≤ θ c has only finitely many solutions 2 ≤ a < c.

This is exponential pair repulsion for the orbit — an improvement of the trivial repulsion floor ∥(3/2)<sup>c</sup> − (3/2)a∥ ≥ 2 −c from an exponential base 2−<sup>1</sup> to an arbitrary base θ < 1.

Stage 2 (Sections [4](#page-5-1) and [5\)](#page-7-0) establishes (K). Two one-parameter slices bounded gap c − a, and the huge-gap band a ≤ ε ′ c — fall to the Main Theorem of Corvaja–Zannier. What remains, the middle band, is closed by a gap dichotomy: either a slice has bounded gaps (handled by Corvaja– Zannier), or one may extract one violator per gap and apply a corrected form of the S-unit pair theorem of Nair–Kumar–Rout, whose integrality conclusion is absurd for (3/2)<sup>c</sup> .

The elementary consequences of Stage 0 and the Stage 1 reduction are unconditional. The two kernel slices and the middle-band-conditional form of the main theorem (Theorem [5.2\)](#page-7-1) rest on the theorem of Corvaja–Zannier [\[CZ04\]](#page-10-0). The unconditional main theorem (Theorem [1.1,](#page-1-0) proved as Theorem [5.7\)](#page-9-0) additionally uses an S-unit pair theorem in the spirit of Nair– Kumar–Rout [\[NKR25\]](#page-11-2) (Theorem [5.3\)](#page-7-2). Neither input is an axiom of the formalization: both are derived, in the Q-specialized forms used here, from the Evertse–Schlickewei S-arithmetic subspace theorem [\[Sch91,](#page-11-3) [BG06\]](#page-10-2) in two and three variables respectively, which is the single external input of the whole development. The derivation of the second input uncovered that Theorem 1.3(i) of [\[NKR25\]](#page-11-2) is false as printed — inequality (1) there omits a necessary strict-positivity hypothesis — and we prove and use the corrected statement; see Remark [5.4](#page-8-0) for the counterexample. An appendix lists each result together with its formal name and its precise dependency.

**Setup and notation.** Throughout,  $\|\cdot\|$  is the distance to the nearest integer, computed exactly in  $\mathbb{Q}$  for all the rationals that occur. For  $u \in \mathbb{Q}^{\times}$  written in lowest terms u = p/q we write  $\mathrm{H}(u) = \mathrm{max}(|p|, |q|)$  for its absolute Weil height; in particular  $\mathrm{H}((3/2)^a) = 3^a$ . We abbreviate  $\Gamma = \langle 2, 3 \rangle \leq \mathbb{Q}^{\times}$ , the multiplicative group generated by 2 and 3.

<span id="page-2-4"></span>**Definition 1.2** (The orbit decomposition and the steering word). For  $n \in \mathbb{N}$  put

$$m_n := \text{round}\left((3/2)^n\right), \qquad \varepsilon_n := (3/2)^n - m_n \in \left[-\frac{1}{2}, \frac{1}{2}\right), \qquad R_n := 3^n - 2^n m_n,$$
 so that  $\varepsilon_n = R_n/2^n$ ; here round rounds half-integers up, placing  $\varepsilon_n$  in the

half-open window  $[-\frac{1}{2},\frac{1}{2})$ . The steering letter is  $t_n := 2m_{n+1} - 3m_n$ , the steering word is  $T = (t_n)_{n \ge 0}$ , and the parity word is  $b = (b_n)$ ,  $b_n := m_n \mod 2$ .

Elementary manipulations show  $t_n = 3\varepsilon_n - 2\varepsilon_{n+1}$ , whence  $|t_n| \leq 2$  (a five-letter alphabet) and  $t_n \equiv m_n \pmod{2}$ , so that b is the letter-to-letter reduction of T modulo 2. Moreover  $R_n$  is odd for  $n \geq 1$ ; this parity is the source of the trivial repulsion floor. The sequence begins  $m = 1, 2, 2, 3, 5, 8, \ldots$  and  $t = 1, -2, 0, 1, 1, \ldots$  All objects live in  $\mathbb{Z}$  or  $\mathbb{Q}$ ; no real analysis enters before Section 4.

<span id="page-2-5"></span>**Definition 1.3** (Circuit sum). For  $a, k \in \mathbb{N}$  put

$$W(a,k) := \sum_{i < k} 3^{k-1-i} 2^{i} t_{a+i} \in \mathbb{Z}.$$

### 2. The repetition identity

<span id="page-2-0"></span>The whole analysis rests on one exact cancellation. Iterating the step relation  $2m_{n+1} = 3m_n + t_n$  over a window telescopes the circuit sum into a closed form.

<span id="page-2-2"></span>**Lemma 2.1** (Closed form of the circuit sum). For all  $a, k \in \mathbb{N}$ ,

$$W(a,k) = 3^k \varepsilon_a - 2^k \varepsilon_{a+k},$$
 equivalently  $2^k m_{a+k} = 3^k m_a + W(a,k).$ 

*Proof.* Induction on k, using the recurrence  $W(a, k+1) = 3W(a, k) + 2^k t_{a+k}$  and  $t_n = 3\varepsilon_n - 2\varepsilon_{n+1}$ ; the main terms of the orbit cancel exactly.

<span id="page-2-1"></span>**Definition 2.2** (Repetition). A repetition of length k at positions a < c is an equality of factors,  $t_{a+i} = t_{c+i}$  for all i < k. (Occurrences may overlap; nothing anchors them to a prefix.)

Equal factors accumulate equal circuit sums, so subtracting two instances of the closed form gives the central identity.

<span id="page-2-3"></span>**Theorem 2.3** (The repetition identity). If there is a repetition of length k at a < c, then

$$3^k(\varepsilon_c - \varepsilon_a) = 2^k(\varepsilon_{c+k} - \varepsilon_{a+k}), \qquad 3^k(m_c - m_a) = 2^k(m_{c+k} - m_{a+k}).$$

*Proof.* By Definition 2.2 the circuit sums agree, W(a, k) = W(c, k). Substituting the two forms of Lemma 2.1 and cancelling yields both identities (the fractional form from the  $\varepsilon$ -closed form, the integer form from its integer companion).

<span id="page-3-0"></span>Corollary 2.4 (Divisibilities). Under the hypothesis of Theorem 2.3,

$$2^k \mid m_c - m_a$$
 and  $3^k \mid m_{c+k} - m_{a+k}$ .

*Proof.*  $2^k$  divides  $3^k(m_c-m_a)$  by the integer identity, and  $\gcd(2^k,3^k)=1$ ; symmetrically for  $3^k$ .

The divisibility upgrades to size once m is strictly increasing, which it is from index 2 on. This is the mechanism that forbids long repetitions late in the word.

<span id="page-3-2"></span>**Proposition 2.5** (Growth ceiling). If there is a repetition of length k at  $2 \le a < c$ , then

$$2^{k+c+1} < 3^{c+1}$$
.

that is,  $k \le (c+1)\log_2(3/2) \approx 0.585(c+1)$ .

*Proof.* Corollary 2.4 gives  $2^k \mid m_c - m_a$ , and  $m_a < m_c$  (strict monotonicity of m for indices  $\geq 2$ ), so  $2^k \leq m_c - m_a \leq m_c$ . Combined with the a priori bound  $2 (2^c m_c) \leq 2 \cdot 3^c + 2^c$  — itself a restatement of  $\varepsilon_c \geq -\frac{1}{2}$  — this yields  $2^{k+c+1} \leq 3^{c+1}$  as an inequality of integers.

Remark 2.6. The same computation bounds a (j+1)-fold repetition of a length-p block starting at  $a \geq 2$  by  $2^{jp+(a+p)+1} \leq 3^{a+p+1}$ : long periodic windows cannot occur late in the word.

The identity has two further quantitative shadows, the interface to the Diophantine kernel of Section 3.

<span id="page-3-3"></span>**Lemma 2.7** (Contraction). A repetition of length k at a < c forces  $|\varepsilon_c - \varepsilon_a| \le (2/3)^k$ .

*Proof.* Rewrite the fractional identity of Theorem 2.3 as

$$\varepsilon_c - \varepsilon_a = (2/3)^k (\varepsilon_{c+k} - \varepsilon_{a+k})$$

and bound the difference of two centered fractional parts by 1.  $\Box$ 

<span id="page-3-1"></span>**Lemma 2.8** (Trivial repulsion floor). For  $1 \le a < c$ ,

$$2^{c} \| (3/2)^{c} - (3/2)^{a} \| \ge 1.$$

*Proof.* The orbit difference is

$$3^a(3^{c-a}-2^{c-a})/2^c$$

a fraction with odd numerator over  $2^c$ ; hence its distance to the nearest integer is at least  $2^{-c}$ . (Equivalently  $2^c(\varepsilon_c - \varepsilon_a)$  is an odd integer.)

Lemma 2.8 is the estimate the kernel (K) will improve: from the exponential base  $2^{-1}$  to an arbitrary base  $\theta < 1$ . Two unconditional theorems already drop out of Stage 0.

<span id="page-4-0"></span>**Theorem 2.9** (Aperiodicity). The steering word T is not eventually periodic.

*Proof.* If  $t_{n+p} = t_n$  for all  $n \ge N$  with  $p \ge 1$ , then at  $a = \max(N, 2)$  and c = a+p there is a repetition of *every* length k. Taking  $k = 3^{c+1}$  contradicts the growth ceiling  $2^{k+c+1} \le 3^{c+1}$  of Proposition 2.5, since  $3^{c+1} < 2^{3^{c+1}}$ . (Aperiodicity of this family is also a special case of [DN05, Lemma 1].)

<span id="page-4-1"></span>**Theorem 2.10** (Complexity floor). For all k,

$$41 k \le 24 p_T(k) + 72,$$
 i.e.  $p_T(k) \ge \frac{41}{24} k - 3 \approx 1.708 k.$ 

*Proof.* By Proposition 2.5 and the certified estimate  $3^{41} \leq 2^{65}$  (which encodes  $\log_2 3 \leq 65/41$ ), a repetition of length k at  $2 \leq a < c$  forces  $41k \leq 24c+24$ . Hence the windows starting at  $2,3,\ldots,C$  with  $C = \lfloor (41k-25)/24 \rfloor$  are pairwise distinct as factors, giving at least C-1 distinct length-k factors; comparing with the total count  $p_T(k)$  and simplifying yields the stated inequality.

Remark 2.11. The constant intrinsic to the method is  $1/\log_2(3/2) \approx 1.7095$ ; the rational slope  $41/24 \approx 1.7083$  formalized here is the certified rounding of it obtained from the integer certificate  $3^{41} \leq 2^{65}$ . In either form the bound lies strictly above the Morse–Hedlund floor k+1 valid for every aperiodic word [MH38]. A lower bound of exactly this shape, with the constant  $1/\log_2(3/2)$ , is due to Dubickas [Dub09] for the digit words of  $\lceil (p/q)^n \rceil$ ; the present statement is its transfer to the nearest-integer steering word of the orbit of 1.

The parity word. The primary target is the five-letter word T, not its binary reduction b. Since b is a letter-to-letter image of T we have  $p_T(k) \ge p_b(k)$ , so Theorem 2.10 says nothing about  $p_b$ . What survives is a dichotomy.

<span id="page-4-2"></span>**Proposition 2.12** (Parity dichotomy). A length-k repetition of the parity word b at positions a, c either lifts to a repetition of T (so Theorem 2.10 applies), or the two windows first disagree at some step j < k at which the steering letters differ by a nonzero even amount.

*Proof.* If the T-windows agree, we are in the first case. Otherwise let j be the least index of disagreement; there  $b_{a+j} = b_{c+j}$  forces  $t_{c+j} - t_{a+j}$  even, and it is nonzero by choice of j.

Remark 2.13. While the two orbit windows remain T-synchronized their  $\varepsilon$ -difference expands by exactly 3/2 per step,

$$\varepsilon_{c+j} - \varepsilon_{a+j} = (3/2)^j (\varepsilon_c - \varepsilon_a).$$

Consequently a maximal desynchronization  $|t_{c+j} - t_{a+j}| = 4$  after j synchronized steps certifies  $|\varepsilon_c - \varepsilon_a| \ge (2/3)^{j+1}$ , whereas a minimal one  $|t_{c+j} - t_{a+j}| = 1$ 

2 carries no such constraint. This is the precise sense in which superlinearity for b is harder; we claim no unconditional linear bound for  $p_b$ .

#### 3. Reduction to a Diophantine Kernel

<span id="page-5-4"></span><span id="page-5-0"></span>**Definition 3.1** (The kernel). For a rational scale  $\theta \in (0,1)$  let

$$V(\theta) := \{(a,c) : 2 \le a < c, \|(3/2)^c - (3/2)^a\| \le \theta^c \}.$$

We say pair repulsion holds at  $\theta$  if  $V(\theta)$  is finite, and we call the assertion

(K) 
$$V(\theta)$$
 is finite for every rational  $\theta \in (0,1)$ 

the *Diophantine kernel*. The target property is that  $p_T$  be *superlinear*: for every C there is a K with  $p_T(k) > C k$  for all  $k \ge K$ .

Restricting  $\theta$  to the rationals loses nothing:  $V(\theta)$  is monotone in  $\theta$  and  $\mathbb{Q}$  is dense, so the rational and real formulations of (K) are equivalent. This keeps the reduction inside  $\mathbb{Q}$ .

<span id="page-5-2"></span>**Theorem 3.2** (Reduction). The kernel (K) implies that  $p_T$  is superlinear.

*Proof.* Fix C and suppose  $p_T(k) \leq C k$  for some large k. Among the Ck+1 windows starting at positions  $2, \ldots, Ck+2$ , pigeonhole produces two equal factors, i.e. a repetition of length k at some  $2 \leq a < c \leq (C+2)k$ . Choose once and for all a rational scale  $\theta < 1$  with  $\theta^{C+2} \geq 2/3$  (a Bernoulli estimate provides one). By Lemma 2.7,

$$\|(3/2)^c - (3/2)^a\| \le |\varepsilon_c - \varepsilon_a| \le (2/3)^k \le \theta^{(C+2)k} \le \theta^c$$

so  $(a,c) \in V(\theta)$ . As k grows, the growth ceiling (Proposition 2.5, in the form  $41k \leq 24c + 24$ ) forces  $c \to \infty$ , contradicting the finiteness of  $V(\theta)$  granted by (K). Hence no such C bounds  $p_T(k)/k$ .

The kernel is thus the sole remaining obstacle, and it is unconditional as a *reduction*: (K) enters Theorem 3.2 only as a hypothesis. The rest of the paper establishes it.

#### 4. Two unconditional slices via Corvaja–Zannier

<span id="page-5-1"></span>The kernel (K) is a two-parameter statement (in a and the gap s=c-a); its one-parameter slices are governed by the following theorem. Recall [CZ04, §2] that a real algebraic number  $\alpha$  is pseudo-Pisot if  $|\alpha|>1$ , all its conjugates have absolute value strictly below 1, and its trace  $\mathrm{Tr}_{\mathbb{Q}(\alpha)/\mathbb{Q}}(\alpha)$  is a rational integer.

<span id="page-5-3"></span>**Theorem 4.1** (Corvaja–Zannier Main Theorem [CZ04]). Let  $\Gamma \subset \overline{\mathbb{Q}}^{\times}$  be a finitely generated multiplicative group of algebraic numbers, let  $\delta \in \overline{\mathbb{Q}}^{\times}$  be fixed, and let  $\epsilon > 0$ . Then there are only finitely many pairs  $(q, u) \in \mathbb{Z} \times \Gamma$ , with  $d = [\mathbb{Q}(u) : \mathbb{Q}]$ , such that  $|\delta qu| > 1$ ,  $\delta qu$  is not pseudo-Pisot, and

$$0 < \|\delta qu\| < H(u)^{-\epsilon} |q|^{-d-\epsilon}.$$

This is the Main Theorem of [CZ04, p. 2], a consequence of the Schmidt subspace theorem (their Lemma 3, over  $\mathbb{Q}$  a single two-variable application). It does not enter the formal development as an axiom: the specialization of Remark 4.2 is proved there from the Evertse–Schlickewei subspace theorem (see Remark 5.9).

<span id="page-6-0"></span>Remark 4.2 (The specialization used). We invoke Theorem 4.1 only for  $\Gamma = \langle 2, 3 \rangle$  (so  $u = 2^x 3^y$ , encoded by the exponent pair, and d = 1), with positive integer multipliers  $q \geq 1$ . Over  $\mathbb{Q}$  the pseudo-Pisot exclusion, given  $|\delta qu| > 1$ , is exactly " $\delta qu \notin \mathbb{Z}$ ", which is automatic once  $||\delta qu|| > 0$ . Each of these is a restriction of the source statement, hence harmless.

<span id="page-6-1"></span>**Theorem 4.3** (Bounded-gap slice). For every fixed gap  $s_0 \ge 1$  and every rational  $\theta \in (0,1)$ , only finitely many  $a \ge 2$  satisfy

$$||(3/2)^{a+s_0} - (3/2)^a|| \le \theta^{a+s_0}.$$

*Proof.* Apply Theorem 4.1 with  $\delta = (3/2)^{s_0} - 1$  (a fixed nonzero rational), q = 1, and  $u = (3/2)^a \in \Gamma$ , so that  $\delta qu = (3/2)^{a+s_0} - (3/2)^a$  and  $\mathrm{H}(u) = 3^a$ . The hypotheses  $|\delta qu| > 1$  and  $||\delta qu|| > 0$  hold for  $a \geq 2$  (Lemma 2.8), and the threshold is met with  $\epsilon = \log \theta^{-1}/(2\log 3)$ , since  $\theta^{a+s_0} \leq \theta^a < (3^a)^{-\epsilon}$ . Finiteness follows.

<span id="page-6-2"></span>**Corollary 4.4** (Gap-bounded slice). For every S and every rational  $\theta \in (0,1)$ , the set of  $(a,c) \in V(\theta)$  with  $c \leq a + S$  is finite.

*Proof.* It is the union over  $1 \le s_0 \le S$  of the finite slices of Theorem 4.3, under  $(a,c) \mapsto (a,a+s_0)$ .

The second slice uses the theorem's uniformity in the *integer* multiplier slot q, and is the observation that makes the huge-gap band fall.

<span id="page-6-3"></span>**Theorem 4.5** (Huge-gap band). For every rational  $\theta \in (0,1)$  there is a rational  $\varepsilon' > 0$  such that only finitely many pairs  $(a,c) \in V(\theta)$  lie in the band  $a \leq \varepsilon' c$ .

*Proof.* Write s = c - a. Multiplying the orbit difference by  $2^a$  gives

$$||3^a(3/2)^s|| < 2^a ||(3/2)^c - (3/2)^a|| < 2^a \theta^c.$$

Apply Theorem 4.1 with  $\delta=1$ ,  $q=3^a$  (a positive integer), and  $u=(3/2)^s$ , so  $\mathrm{H}(u)=3^s$ . A short real-analytic computation shows the threshold  $\|qu\|<(3^s)^{-\epsilon}(3^a)^{-1-\epsilon}$  is met whenever  $a\log 2+(1+\epsilon)a\log 3+\epsilon s\log 3< c\log \theta^{-1}$ ; this holds in the band  $a\leq \varepsilon'c$  for  $\epsilon=\min\{1,\log \theta^{-1}/(4\log 3)\}$  and any rational  $\varepsilon'$  below  $\frac{3}{4}\log \theta^{-1}/(\log 2+2\log 3)$ . Finiteness follows.

Remark 4.6. The same input yields, as a corollary of Theorem 4.3, that fixed-gap repetitions are short in a strong sense: for each  $s_0 \ge 1$  and each certified rational slope  $\mu > 0$ , only finitely many pairs (a, k) satisfy  $k \ge \mu a$  together with a repetition of length k at  $(a, a + s_0)$ .

After these two slices, what remains open of (K) is exactly the middle band  $\varepsilon'c \leq a$  with gap  $s = c - a \to \infty$ .

#### 5. The gap dichotomy and superlinear complexity

<span id="page-7-3"></span><span id="page-7-0"></span>**Definition 5.1** (Middle band). For a rational scale  $\theta$ , a parameter  $\varepsilon' > 0$  and a threshold S, the *middle band* is

$$M(\theta, \varepsilon', S) := \{(a, c) \in V(\theta) : \varepsilon' c \le a \text{ and } a + S \le c\}.$$

Corollary 4.4 and Theorem 4.5 reduce (K) to the finiteness of the middle band, and this reduction is already enough for a conditional form of the main theorem — the statement of record that depends only on the refereed theorem of Corvaja—Zannier.

<span id="page-7-1"></span>**Theorem 5.2** (Conditional main theorem). Suppose that for every rational  $\theta \in (0,1)$  and every rational  $\varepsilon' > 0$  there is a threshold S making the middle band  $M(\theta, \varepsilon', S)$  finite. Then  $p_T$  is superlinear.

*Proof.* Fix  $\theta$ . By Theorem 4.5 choose  $\varepsilon' > 0$  with the huge-gap band  $a \le \varepsilon' c$  finite, and by hypothesis choose S with  $M(\theta, \varepsilon', S)$  finite. Every violator  $(a, c) \in V(\theta)$  falls into one of three finite sets  $-a \le \varepsilon' c$ , or  $c \le a + S$  (Corollary 4.4), or the middle band - so  $V(\theta)$  is finite. Thus (K) holds, and Theorem 3.2 applies.

The middle band is closed by a dichotomy on the gap. Its infinite branch uses the following theorem, a corrected form of a recent result of Nair–Kumar–Rout (see Remark 5.4).

<span id="page-7-2"></span>**Theorem 5.3** (S-unit pairs near integers; corrected from [NKR25, Thm. 1.3(i)]). Let  $\alpha_1, \alpha_2 \in \mathbb{Q}^{\times}$  and  $\epsilon_1 > 0$ . Let  $\mathcal{N}$  be an infinite family of pairs  $(u_1, u_2) \in \Gamma^2$  with  $|u_i| \geq 1$  and  $u_1 \neq -u_2$ , whose ratios are pairwise distinct across the family (in both orders: distinct members have  $u_1/u_2 \neq u_1'/u_2'$  and  $u_2/u_1 \neq u_2'/u_1'$ ), and suppose every member satisfies

$$0 < \|\alpha_1 u_1 + \alpha_2 u_2\| < (H(u_1) H(u_2))^{-\epsilon_1}.$$

Then some pair in  $\mathcal{N}$  has both entries in  $\mathbb{Z}$ .

Proof sketch. One shows that the hypotheses are in fact contradictory—such a family is necessarily finite (compare Proposition 3.1 and Remark 3.2 of [NKR25]) — and the stated form follows. To each pair attach the point  $x = (p_0, u_1, u_2)$  with  $p_0$  the integer nearest to  $\alpha_1 u_1 + \alpha_2 u_2$ , and apply the Evertse–Schlickewei subspace theorem in three variables with  $S = \{\infty, 2, 3\}$ , the forms  $\alpha_1 X_1 + \alpha_2 X_2 - X_0$ ,  $X_1$ ,  $X_2$  at the infinite place and the coordinate forms at 2 and 3. Evaluated on the coprime integer representative of x, the double product collapses by exact p-adic cancellation to a multiple of  $\|\alpha_1 u_1 + \alpha_2 u_2\|$ , and the height of the representative lies between  $H(u_1/u_2)$  and  $(H(u_1)H(u_2))^2$ ; hence every member with  $H(u_1/u_2)$  above a fixed threshold satisfies the subspace inequality with exponent  $-3 - \epsilon_1/4$ . By pigeonhole, infinitely many members then lie in a single proper rational subspace, i.e. satisfy one fixed relation  $a_0p_0 + a_1u_1 + a_2u_2 = 0$ . If  $a_0 = 0$ , the ratio  $u_1/u_2$  is constant along that subfamily, contradicting distinctness.

Otherwise the relation determines  $p_0$ , so that  $\|\alpha_1 u_1 + \alpha_2 u_2\| = |\beta_1 u_1 + \beta_2 u_2|$  for fixed rationals  $\beta_i$ , and every sign pattern of  $(\beta_1, \beta_2)$  is impossible:  $\beta_1 = \beta_2 = 0$  contradicts strict positivity; equal signs, or a single nonzero  $\beta_i$ , give the distance a positive floor, which bounds the heights; and opposite signs force  $u_1/u_2$  to accumulate at  $-\beta_2/\beta_1$ , which the theorem of Corvaja–Zannier (Theorem 4.1) forbids along a ratio-injective family.

<span id="page-8-0"></span>Remark 5.4 (Relation to [NKR25]: a necessary correction). Theorem 1.3(i) of [NKR25] asserts the conclusion above for general number fields, m-tuples and finitely generated  $\Gamma$ , but without the strict-positivity hypothesis  $\|\sum_i \alpha_i u_i\|$ 0 (the positivity does appear in their Theorem 1.1(iv)). In that form the statement is false: for  $(\alpha_1, \alpha_2) = (1, 1)$  and the family  $(u_1, u_2) =$  $(3^{m}/2, 3^{2m}/2), m \ge 1$ , the sum  $(3^{m} + 3^{2m})/2$  is an integer by parity, so its distance to  $\mathbb{Z}$  is 0 and every hypothesis of the printed statement holds (the ratios  $3^{-m}$  are pairwise distinct), yet no entry  $3^m/2$ ,  $3^{2m}/2$  is ever an integer. The refutation of the printed statement is machine-checked in the formal development. The gap in the proof of [NKR25, §4.1] is that the exponent produced there depends on the tuple, while their Lemma 2.2 requires a fixed one. Theorem 5.3 as stated — with the positivity hypothesis, over Q, for pairs in  $\Gamma = \langle 2, 3 \rangle$  — is the only form used here, and it is proved in the formalization as sketched above. In this setting property (P1) of [NKR25] is vacuous, property (P2) is the hypothesis  $u_1 \neq -u_2$ , and "algebraic integer" means "integer".

<span id="page-8-1"></span>**Lemma 5.5** (The Nair–Kumar–Rout branch). Fix a rational  $\theta \in (0,1)$ . Let  $\Gamma_0 \subseteq V(\theta)$  be a family of violators on which the gap map  $(a,c) \mapsto c-a$  is injective. Then  $\Gamma_0$  is finite.

Proof. Suppose  $\Gamma_0$  is infinite, and to each  $(a,c) \in \Gamma_0$  associate the tuple  $(u_1, u_2) = ((3/2)^c, (3/2)^a) \in \Gamma^2$ . Distinct gaps give distinct ratios  $u_1/u_2 = (3/2)^{c-a}$ , so the ratio hypothesis of Theorem 5.3 holds;  $|u_i| \ge 1$  and  $u_1 \ne -u_2$  are clear. With  $\alpha = (1, -1)$  and  $\epsilon_1 = \log \theta^{-1}/(2\log 3)$ , the height product is  $H(u_1)H(u_2) = 3^{c+a}$ , and a < c gives

$$||u_1 - u_2|| \le \theta^c < (3^{c+a})^{-\epsilon_1},$$

the threshold. The distance is also strictly positive:  $(3/2)^c - (3/2)^a$  is never an integer for  $1 \le a < c$ , since clearing  $2^c$  in  $(3/2)^c - (3/2)^a = n$  leaves  $3^c - 2^{c-a}3^a = 2^c n$ , an odd integer equal to an even one. Theorem 5.3 then makes some  $(3/2)^c$  an integer — impossible, since  $2^c(3/2)^c = 3^c$  is odd. Hence  $\Gamma_0$  is finite.

<span id="page-8-2"></span>**Theorem 5.6** (The gap dichotomy: (K) holds). For every rational  $\theta \in (0,1)$  the set  $V(\theta)$  is finite; that is, the kernel (K) holds.

Proof. Suppose  $V(\theta)$  were infinite and consider the image of  $V(\theta)$  under the gap map  $(a, c) \mapsto c - a$ . If that image is finite, then all violators have gap  $\leq S$  for some S, and  $V(\theta)$  is a gap-bounded slice, finite by Corollary 4.4 — contradiction. If the image is infinite, choose one violator per attained gap:

this is an infinite subfamily of V (θ) on which the gap map is injective, finite by Lemma [5.5](#page-8-1) — contradiction. Hence V (θ) is finite. □

<span id="page-9-0"></span>Theorem 5.7 (Main theorem). The subword complexity of the steering word is superlinear, p<sup>T</sup> (k)/k → ∞.

Proof. Immediate from the gap dichotomy (Theorem [5.6\)](#page-8-2), which supplies the kernel (K), and the Stage-1 reduction (Theorem [3.2\)](#page-5-2). □

<span id="page-9-2"></span>Corollary 5.8. For every rational θ ∈ (0, 1), every ε ′ > 0 and every S, the middle band M(θ, ε′ , S) is finite.

Proof. It is a subset of V (θ), finite by Theorem [5.6.](#page-8-2) In particular the hypothesis of Theorem [5.2](#page-7-1) is discharged. □

<span id="page-9-1"></span>Remark 5.9 (Dependencies). The results of Sections [2](#page-2-0) and [3](#page-5-0) are unconditional. Every remaining result — the two slices, the gap dichotomy, and the conditional and unconditional main theorems — depends, beyond the ambient logical framework, on exactly one external input: the Evertse– Schlickewei S-arithmetic subspace theorem ([\[Sch91\]](#page-11-3); see [\[BG06,](#page-10-2) Ch. 7] for the form used), recorded once in the formal development. The theorems of Corvaja–Zannier (Theorem [4.1\)](#page-5-3) and of Nair–Kumar–Rout in corrected form (Theorem [5.3\)](#page-7-2) are derived from it inside the formalization, in two and three variables respectively, and contribute no independent assumptions. Every dependency is ineffective; no bound on the exceptional sets is obtained.

# 6. Acknowledgements

The author utilized Claude Code as an AI coding assistant to aid in the Lean 4 formalization of the proofs presented in this paper. The author directed and reviewed all generated code and takes full responsibility for the mathematical integrity and final content of the work.

# Appendix A. Formal provenance

Each numbered environment corresponds to a Lean 4 declaration in the accompanying repository (see https://github.com/rwst/Superlinear-Complexity). The table lists the formal name and the dependency beyond the ambient framework (std3 denotes the standard logical axioms propext, Classical.choice, Quot.sound). "S" denotes the single cited axiom of the development, Subspace.evertseSchlickewei: the Evertse–Schlickewei S-arithmetic subspace theorem [\[Sch91,](#page-11-3) [BG06\]](#page-10-2). Theorems [4.1](#page-5-3) and [5.3](#page-7-2) are derived inside the development, in the Q-specialized forms used here: CZ.pseudoPisot approx of subspace from S in two variables, and NKR.sUnit pair integrality of subspace (via the finiteness statement NKR.pair finite) from S in three variables. The machine-checked refutation of the uncorrected Theorem 1.3(i) of [\[NKR25\]](#page-11-2) (Remark [5.4\)](#page-8-0) is NKR.thm13i unrepaired false, pure std3.

Env. Lean name Status Def. [1.2](#page-2-4) TH.m, TH.eps, TH.R, TH.t, TH.b definition Def. [1.3](#page-2-5) TH.W definition Lem. [2.1](#page-2-2) TH.W closed, TH.circuit sum proved (std3) Def. [2.2](#page-2-1) TH.IsRepetition definition Thm. [2.3](#page-2-3) TH.lemmaR eps, TH.lemmaR int proved (std3) Cor. [2.4](#page-3-0) TH.two pow dvd of repetition, TH.three pow dvd of repetition proved (std3) Prop. [2.5](#page-3-2) TH.repetition pow le proved (std3) Lem. [2.7](#page-3-3) TH.abs eps sub le of repetition proved (std3) Lem. [2.8](#page-3-1) TH.one le two pow mul distToNearestInt orbit proved (std3) Thm. [2.9](#page-4-0) TH.not eventually periodic proved (std3) Thm. [2.10](#page-4-1) TH.factor complexity lower proved (std3) Prop. [2.12](#page-4-2) TH.b repetition dichotomy proved (std3) Def. [3.1](#page-5-4) TH.kernelViolators, TH.Kernel, TH.Superlinear definition Thm. [3.2](#page-5-2) TH.superlinear of kernel proved (std3) — Subspace.evertseSchlickewei cited axiom (S) [\[Sch91,](#page-11-3) [BG06\]](#page-10-2) Thm. [4.1](#page-5-3) CZ.pseudoPisot approx of subspace proved, std3 + S (Q-form) Rem. [4.2](#page-6-0) (CZ.height23, CZ.sval) definition Thm. [4.3](#page-6-1) TH.boundedGap slice finite proved, std3 + S Cor. [4.4](#page-6-2) TH.gapBounded slice finite proved, std3 + S Thm. [4.5](#page-6-3) TH.hugeGap slice finite proved, std3 + S Def. [5.1](#page-7-3) TH.middleBandViolators definition Thm. [5.2](#page-7-1) TH.superlinear of middleBand proved, std3 + S Thm. [5.3](#page-7-2) NKR.sUnit pair integrality of subspace proved, std3 + S Lem. [5.5](#page-8-1) TH.finite of gap injOn proved, std3 + S Thm. [5.6](#page-8-2) TH.pairRepulsion all, TH.kernel holds proved, std3 + S Thm. [5.7](#page-9-0) TH.complexity superlinear proved, std3 + S Cor. [5.8](#page-9-2) TH.middleBandViolators finite proved, std3 + S

The remark after Theorem [4.5](#page-6-3) corresponds to TH.boundedGap repetition short (proved, std3 + S); the remarks around Theorem [2.10](#page-4-1) and Proposition [2.12](#page-4-2) to TH.power repetition bound, TH.eps sub of sync and TH.desync eps lower (all proved, std3). The derivations of Theorems [4.1](#page-5-3) and [5.3](#page-7-2) from S live in CITED/CorvajaZannierProof.lean, CITED/NairKumarRoutLemmas.lean and CITED/NairKumarRoutProof.lean; their supporting lemmas are documented there and not itemized here.

## References

- <span id="page-10-1"></span>[AB07] B. Adamczewski and Y. Bugeaud, On the complexity of algebraic numbers I. Expansions in integer bases, Ann. of Math. (2) 165 (2007), no. 2, 547–565.
- <span id="page-10-2"></span>[BG06] E. Bombieri and W. Gubler, Heights in Diophantine geometry, New Mathematical Monographs 4, Cambridge University Press, Cambridge, 2006.
- <span id="page-10-0"></span>[CZ04] P. Corvaja and U. Zannier, On the rational approximations to the powers of an algebraic number: solution of two problems of Mahler and Mend`es France, Acta Math. 193 (2004), no. 2, 175–191. arXiv:math/0403522.
- <span id="page-10-3"></span>[Dub09] A. Dubickas, On integer sequences generated by linear maps, Glasg. Math. J. 51 (2009), no. 2, 243–252.

- <span id="page-11-4"></span>[DN05] A. Dubickas and A. Novikas, Integer parts of powers of rational numbers, Math. Z. 251 (2005), no. 3, 635–648.
- <span id="page-11-1"></span>[AFS08] S. Akiyama, C. Frougny, and J. Sakarovitch, Powers of rationals modulo 1 and rational base number systems, Israel J. Math. 168 (2008), 53–91.
- <span id="page-11-0"></span>[Mah57] K. Mahler, On the fractional parts of the powers of a rational number II, Mathematika 4 (1957), 122–124.
- <span id="page-11-5"></span>[MH38] M. Morse and G. A. Hedlund, Symbolic dynamics, Amer. J. Math. 60 (1938), no. 4, 815–866.
- <span id="page-11-2"></span>[NKR25] P. S. Nair, V. Kumar, and S. S. Rout, Algebraic approximations to linear combinations of S-units, arXiv:2506.02898 (v3, 18 Nov 2025).
- <span id="page-11-3"></span>[Sch91] Schmidt, Wolfgang M., Diophantine approximations and Diophantine equations. Springer, 2006.