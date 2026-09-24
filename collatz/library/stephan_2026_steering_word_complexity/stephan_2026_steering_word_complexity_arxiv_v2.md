# Superlinear complexity of the $(3/2)^{n}$ steering word

Ralf Stephan

## Abstract.

Write $(3/2)^{n}=m_{n}+\varepsilon_{n}$ with $m_{n}$ the nearest integer and $\varepsilon_{n}\in[-\tfrac{1}{2},\tfrac{1}{2})$, and let $T=(t_{n})$, $t_{n}=2m_{n+1}-3m_{n}$, be the resulting *steering word*: the step-by-step record of the map $x\mapsto\tfrac{3}{2}x$ on the orbit of $1$, coded by nearest-integer rounding. Using results by Corvaja–Zannier and Nair–Kumar–Rout we prove that the subword complexity $p_{T}(k)$ of $T$ is superlinear, $p_{T}(k)/k\to\infty$. The argument is completely formalized in Lean 4 and rests on a single external input, the Evertse–Schlickewei $S$-arithmetic subspace theorem, from which both cited results are themselves derived within the formalization. The formalization moreover uncovered that Theorem 1.3(i) of Nair–Kumar–Rout is false as printed — a strict-positivity hypothesis is missing — and we prove and use a corrected form.

## 1. Introduction

For a real number $x$ we write $\lVert x\rVert=\min_{n\in\mathbb{Z}}|x-n|$ for its distance to the nearest integer. The distribution of the sequence $\big(\lVert\alpha^{n}\rVert\big)$ for a fixed real $\alpha>1$ is poorly understood; already for $\alpha=3/2$ it is open whether $\lVert(3/2)^{n}\rVert\to 0$ can fail to hold densely. Mahler [Mah57] proved that for rational $\alpha>1$ that is not an integer, and any $0<\ell<1$, the fractional part of $\alpha^{n}$ exceeds $\ell^{n}$ for all but finitely many $n$; Corvaja and Zannier [CZ04] recast and extended this through the Schmidt subspace theorem, and it is their Main Theorem that we shall use below.

This paper concerns not the sizes $\lVert(3/2)^{n}\rVert$ themselves but the *symbolic dynamics* they generate. Writing $(3/2)^{n}=m_{n}+\varepsilon_{n}$ with $m_{n}\in\mathbb{Z}$ and $\varepsilon_{n}\in[-\tfrac{1}{2},\tfrac{1}{2})$, the increments

$$t_{n}\;:=\;2m_{n+1}-3m_{n}\;\in\;\{-2,-1,0,1,2\}$$

record, at each step, which integer translate the multiplication-by-$3/2$ map selects. The word $T=(t_{n})_{n\geq 0}$ is the full itinerary of that autonomous dynamics; we call it the *steering word*. It is the round-to-nearest analogue of the itineraries of the $\tfrac{3}{2}$-dynamics studied through rational base number systems [AFS08]. Its *subword complexity* $p_{T}(k)$ is the number of distinct length-$k$ factors it contains. Our main result is the following.

**Theorem 1.1 (Main theorem).** The subword complexity of the steering word $T$ is superlinear: for every $C$ there is a $K$ with $p_{T}(k)>C\,k$ for all $k\geq K$; equivalently $p_{T}(k)/k\to\infty$.

The proof has the shape of a transfer of the Adamczewski–Bugeaud method [AB07] for complexity lower bounds of algebraic numbers to the present dynamical word, and it simplifies in one this respect: because the $\tfrac{3}{2}$-dynamics is autonomous, the bookkeeping is position-uniform, and every repeated factor of $T$ compresses into a single clean Diophantine inequality, with no prefix-anchoring. Concretely the argument runs in three stages.

*Stage 0* (Section 2) is an exact identity: a length-$k$ factor of $T$ occurring at two positions $a<c$ forces $3^{k}(\varepsilon_{c}-\varepsilon_{a})=2^{k}(\varepsilon_{c+k}-\varepsilon_{a+k})$ and the divisibility $2^{k}\mid m_{c}-m_{a}$. This already gives two unconditional theorems — $T$ is not eventually periodic (Theorem 2.9), and $p_{T}(k)\geq(41/24)\,k-3$ (Theorem 2.10), strictly above the universal Morse–Hedlund floor $k+1$.

*Stage 1* (Section 3) reduces Theorem 1.1 by pigeonhole to a single statement:

> (K) for every $\theta<1$, the inequality $\lVert(3/2)^{c}-(3/2)^{a}\rVert\leq\theta^{\,c}$ has only finitely many solutions $2\leq a<c$.

This is *exponential pair repulsion* for the orbit — an improvement of the trivial repulsion floor $\lVert(3/2)^{c}-(3/2)^{a}\rVert\geq 2^{-c}$ from an exponential base $2^{-1}$ to an arbitrary base $\theta<1$.

*Stage 2* (Sections 4 and 5) establishes (K). Two one-parameter slices — bounded gap $c-a$, and the huge-gap band $a\leq\varepsilon^{\prime}c$ — fall to the Main Theorem of Corvaja–Zannier. What remains, the middle band, is closed by a gap dichotomy: either a slice has bounded gaps (handled by Corvaja–Zannier), or one may extract one violator per gap and apply a corrected form of the $S$-unit pair theorem of Nair–Kumar–Rout, whose integrality conclusion is absurd for $(3/2)^{c}$.

The elementary consequences of Stage 0 and the Stage 1 reduction are unconditional. The two kernel slices and the middle-band-conditional form of the main theorem (Theorem 5.2) rest on the theorem of Corvaja–Zannier [CZ04]. The unconditional main theorem (Theorem 1.1, proved as Theorem 5.7) additionally uses an $S$-unit pair theorem in the spirit of Nair–Kumar–Rout [NKR25] (Theorem 5.3). Neither input is an axiom of the formalization: both are derived, in the $\mathbb{Q}$-specialized forms used here, from the Evertse–Schlickewei $S$-arithmetic subspace theorem [Sch91, BG06] in two and three variables respectively, which is the single external input of the whole development. The derivation of the second input uncovered that Theorem 1.3(i) of [NKR25] is *false as printed* — inequality (1) there omits a necessary strict-positivity hypothesis — and we prove and use the corrected statement; see Remark 5.4 for the counterexample. An appendix lists each result together with its formal name and its precise dependency.

### Setup and notation

Throughout, $\lVert\cdot\rVert$ is the distance to the nearest integer, computed exactly in $\mathbb{Q}$ for all the rationals that occur. For $u\in\mathbb{Q}^{\times}$ written in lowest terms $u=p/q$ we write $\mathrm{H}(u)=\max(|p|,|q|)$ for its absolute Weil height; in particular $\mathrm{H}\big((3/2)^{a}\big)=3^{a}$. We abbreviate $\Gamma=\langle 2,3\rangle\leq\mathbb{Q}^{\times}$, the multiplicative group generated by $2$ and $3$.

**Definition 1.2 (The orbit decomposition and the steering word).** For $n\in\mathbb{N}$ put

$$m_{n}:=\round\big((3/2)^{n}\big),\qquad\varepsilon_{n}:=(3/2)^{n}-m_{n}\in[-\tfrac{1}{2},\tfrac{1}{2}),\qquad R_{n}:=3^{n}-2^{n}m_{n},$$

so that $\varepsilon_{n}=R_{n}/2^{n}$; here $\round$ rounds half-integers up, placing $\varepsilon_{n}$ in the half-open window $[-\tfrac{1}{2},\tfrac{1}{2})$. The *steering letter* is $t_{n}:=2m_{n+1}-3m_{n}$, the *steering word* is $T=(t_{n})_{n\geq 0}$, and the *parity word* is $b=(b_{n})$, $b_{n}:=m_{n}\bmod 2$.

Elementary manipulations show $t_{n}=3\varepsilon_{n}-2\varepsilon_{n+1}$, whence $|t_{n}|\leq 2$ (a five-letter alphabet) and $t_{n}\equiv m_{n}\pmod{2}$, so that $b$ is the letter-to-letter reduction of $T$ modulo $2$. Moreover $R_{n}$ is odd for $n\geq 1$; this parity is the source of the trivial repulsion floor. The sequence begins $m=1,2,2,3,5,8,\dots$ and $t=1,-2,0,1,1,\dots$. All objects live in $\mathbb{Z}$ or $\mathbb{Q}$; no real analysis enters before Section 4.

**Definition 1.3 (Circuit sum).** For $a,k\in\mathbb{N}$ put

$$W(a,k)\;:=\;\sum_{i<k}3^{\,k-1-i}\,2^{\,i}\,t_{a+i}\ \in\ \mathbb{Z}.$$

## 2. The repetition identity

The whole analysis rests on one exact cancellation. Iterating the step relation $2m_{n+1}=3m_{n}+t_{n}$ over a window telescopes the circuit sum into a closed form.

**Lemma 2.1 (Closed form of the circuit sum).** For all $a,k\in\mathbb{N}$,

$$W(a,k)\;=\;3^{k}\varepsilon_{a}-2^{k}\varepsilon_{a+k},\qquad\text{equivalently}\qquad 2^{k}m_{a+k}=3^{k}m_{a}+W(a,k).$$

*Proof.* Induction on $k$, using the recurrence $W(a,k+1)=3\,W(a,k)+2^{k}t_{a+k}$ and $t_{n}=3\varepsilon_{n}-2\varepsilon_{n+1}$; the main terms of the orbit cancel exactly. ∎

**Definition 2.2 (Repetition).** A *repetition* of length $k$ at positions $a<c$ is an equality of factors, $t_{a+i}=t_{c+i}$ for all $i<k$. (Occurrences may overlap; nothing anchors them to a prefix.)

Equal factors accumulate equal circuit sums, so subtracting two instances of the closed form gives the central identity.

**Theorem 2.3 (The repetition identity).** If there is a repetition of length $k$ at $a<c$, then

$$3^{k}(\varepsilon_{c}-\varepsilon_{a})=2^{k}(\varepsilon_{c+k}-\varepsilon_{a+k}),\qquad 3^{k}(m_{c}-m_{a})=2^{k}(m_{c+k}-m_{a+k}).$$

*Proof.* By Definition 2.2 the circuit sums agree, $W(a,k)=W(c,k)$. Substituting the two forms of Lemma 2.1 and cancelling yields both identities (the fractional form from the $\varepsilon$-closed form, the integer form from its integer companion). ∎

**Corollary 2.4 (Divisibilities).** Under the hypothesis of Theorem 2.3,

$$2^{k}\mid m_{c}-m_{a}\qquad\text{and}\qquad 3^{k}\mid m_{c+k}-m_{a+k}.$$

*Proof.* $2^{k}$ divides $3^{k}(m_{c}-m_{a})$ by the integer identity, and $\gcd(2^{k},3^{k})=1$; symmetrically for $3^{k}$. ∎

The divisibility upgrades to size once $m$ is strictly increasing, which it is from index $2$ on. This is the mechanism that forbids long repetitions late in the word.

**Proposition 2.5 (Growth ceiling).** If there is a repetition of length $k$ at $2\leq a<c$, then

$$2^{\,k+c+1}\leq 3^{\,c+1},$$

that is, $k\leq(c+1)\log_{2}(3/2)\approx 0.585\,(c+1)$.

*Proof.* Corollary 2.4 gives $2^{k}\mid m_{c}-m_{a}$, and $m_{a}<m_{c}$ (strict monotonicity of $m$ for indices $\geq 2$), so $2^{k}\leq m_{c}-m_{a}\leq m_{c}$. Combined with the a priori bound $2\,(2^{c}m_{c})\leq 2\cdot 3^{c}+2^{c}$ — itself a restatement of $\varepsilon_{c}\geq-\tfrac{1}{2}$ — this yields $2^{k+c+1}\leq 3^{c+1}$ as an inequality of integers. ∎

**Remark 2.6.** The same computation bounds a $(j{+}1)$-fold repetition of a length-$p$ block starting at $a\geq 2$ by $2^{\,jp+(a+p)+1}\leq 3^{\,a+p+1}$: long periodic windows cannot occur late in the word.

The identity has two further quantitative shadows, the interface to the Diophantine kernel of Section 3.

**Lemma 2.7 (Contraction).** A repetition of length $k$ at $a<c$ forces $|\varepsilon_{c}-\varepsilon_{a}|\leq(2/3)^{k}$.

*Proof.* Rewrite the fractional identity of Theorem 2.3 as

$$\varepsilon_{c}-\varepsilon_{a}=(2/3)^{k}(\varepsilon_{c+k}-\varepsilon_{a+k})$$

and bound the difference of two centered fractional parts by $1$. ∎

**Lemma 2.8 (Trivial repulsion floor).** For $1\leq a<c$,

$$2^{c}\,\lVert(3/2)^{c}-(3/2)^{a}\rVert\geq 1.$$

*Proof.* The orbit difference is

$$3^{a}(3^{\,c-a}-2^{\,c-a})/2^{c},$$

a fraction with odd numerator over $2^{c}$; hence its distance to the nearest integer is at least $2^{-c}$. (Equivalently $2^{c}(\varepsilon_{c}-\varepsilon_{a})$ is an odd integer.) ∎

Lemma 2.8 is the estimate the kernel (K) will improve: from the exponential base $2^{-1}$ to an arbitrary base $\theta<1$. Two unconditional theorems already drop out of Stage 0.

**Theorem 2.9 (Aperiodicity).** The steering word $T$ is not eventually periodic.

*Proof.* If $t_{n+p}=t_{n}$ for all $n\geq N$ with $p\geq 1$, then at $a=\max(N,2)$ and $c=a+p$ there is a repetition of *every* length $k$. Taking $k=3^{\,c+1}$ contradicts the growth ceiling $2^{\,k+c+1}\leq 3^{\,c+1}$ of Proposition 2.5, since $3^{\,c+1}<2^{\,3^{c+1}}$. (Aperiodicity of this family is also a special case of [DN05, Lemma 1].) ∎

**Theorem 2.10 (Complexity floor).** For all $k$,

$$41\,k\;\leq\;24\,p_{T}(k)+72,\qquad\text{i.e.}\qquad p_{T}(k)\ \geq\ \tfrac{41}{24}\,k-3\ \approx\ 1.708\,k.$$

*Proof.* By Proposition 2.5 and the certified estimate $3^{41}\leq 2^{65}$ (which encodes $\log_{2}3\leq 65/41$), a repetition of length $k$ at $2\leq a<c$ forces $41k\leq 24c+24$. Hence the windows starting at $2,3,\dots,C$ with $C=\lfloor(41k-25)/24\rfloor$ are pairwise distinct as factors, giving at least $C-1$ distinct length-$k$ factors; comparing with the total count $p_{T}(k)$ and simplifying yields the stated inequality. ∎

**Remark 2.11.** The constant intrinsic to the method is $1/\log_{2}(3/2)\approx 1.7095$; the rational slope $41/24\approx 1.7083$ formalized here is the certified rounding of it obtained from the integer certificate $3^{41}\leq 2^{65}$. In either form the bound lies strictly above the Morse–Hedlund floor $k+1$ valid for every aperiodic word [MH38]. A lower bound of exactly this shape, with the constant $1/\log_{2}(3/2)$, is due to Dubickas [Dub09] for the digit words of $\lceil(p/q)^{n}\rceil$; the present statement is its transfer to the nearest-integer steering word of the orbit of $1$.

### The parity word

The primary target is the five-letter word $T$, not its binary reduction $b$. Since $b$ is a letter-to-letter image of $T$ we have $p_{T}(k)\geq p_{b}(k)$, so Theorem 2.10 says nothing about $p_{b}$. What survives is a dichotomy.

**Proposition 2.12 (Parity dichotomy).** A length-$k$ repetition of the parity word $b$ at positions $a,c$ either lifts to a repetition of $T$ (so Theorem 2.10 applies), or the two windows first disagree at some step $j<k$ at which the steering letters differ by a nonzero even amount.

*Proof.* If the $T$-windows agree, we are in the first case. Otherwise let $j$ be the least index of disagreement; there $b_{a+j}=b_{c+j}$ forces $t_{c+j}-t_{a+j}$ even, and it is nonzero by choice of $j$. ∎

**Remark 2.13.** While the two orbit windows remain $T$-synchronized their $\varepsilon$-difference expands by exactly $3/2$ per step,

$$\varepsilon_{c+j}-\varepsilon_{a+j}=(3/2)^{j}(\varepsilon_{c}-\varepsilon_{a}).$$

Consequently a *maximal* desynchronization $|t_{c+j}-t_{a+j}|=4$ after $j$ synchronized steps certifies $|\varepsilon_{c}-\varepsilon_{a}|\geq(2/3)^{j+1}$, whereas a minimal one $|t_{c+j}-t_{a+j}|=2$ carries no such constraint. This is the precise sense in which superlinearity for $b$ is harder; we claim no unconditional linear bound for $p_{b}$.

## 3. Reduction to a Diophantine kernel

**Definition 3.1 (The kernel).** For a rational scale $\theta\in(0,1)$ let

$$V(\theta)\;:=\;\big\{(a,c):\,2\leq a<c,\ \lVert(3/2)^{c}-(3/2)^{a}\rVert\leq\theta^{\,c}\big\}.$$

We say *pair repulsion* holds at $\theta$ if $V(\theta)$ is finite, and we call the assertion

$$\text{(K)}\qquad V(\theta)\ \text{is finite for every rational}\ \theta\in(0,1)$$

the *Diophantine kernel*. The target property is that $p_{T}$ be *superlinear*: for every $C$ there is a $K$ with $p_{T}(k)>C\,k$ for all $k\geq K$.

Restricting $\theta$ to the rationals loses nothing: $V(\theta)$ is monotone in $\theta$ and $\mathbb{Q}$ is dense, so the rational and real formulations of (K) are equivalent. This keeps the reduction inside $\mathbb{Q}$.

**Theorem 3.2 (Reduction).** The kernel (K) implies that $p_{T}$ is superlinear.

*Proof.* Fix $C$ and suppose $p_{T}(k)\leq C\,k$ for some large $k$. Among the $Ck+1$ windows starting at positions $2,\dots,Ck+2$, pigeonhole produces two equal factors, i.e. a repetition of length $k$ at some $2\leq a<c\leq(C+2)k$. Choose once and for all a rational scale $\theta<1$ with $\theta^{\,C+2}\geq 2/3$ (a Bernoulli estimate provides one). By Lemma 2.7,

$$\lVert(3/2)^{c}-(3/2)^{a}\rVert\leq|\varepsilon_{c}-\varepsilon_{a}|\leq(2/3)^{k}\leq\theta^{\,(C+2)k}\leq\theta^{\,c},$$

so $(a,c)\in V(\theta)$. As $k$ grows, the growth ceiling (Proposition 2.5, in the form $41k\leq 24c+24$) forces $c\to\infty$, contradicting the finiteness of $V(\theta)$ granted by (K). Hence no such $C$ bounds $p_{T}(k)/k$. ∎

The kernel is thus the sole remaining obstacle, and it is unconditional as a *reduction*: (K) enters Theorem 3.2 only as a hypothesis. The rest of the paper establishes it.

## 4. Two unconditional slices via Corvaja–Zannier

The kernel (K) is a two-parameter statement (in $a$ and the gap $s=c-a$); its one-parameter slices are governed by the following theorem. Recall [CZ04, §2] that a real algebraic number $\alpha$ is *pseudo-Pisot* if $|\alpha|>1$, all its conjugates have absolute value strictly below $1$, and its trace $\Tr_{\mathbb{Q}(\alpha)/\mathbb{Q}}(\alpha)$ is a rational integer.

**Theorem 4.1 (Corvaja–Zannier Main Theorem [CZ04]).** Let $\Gamma\subset\overline{\mathbb{Q}}^{\times}$ be a finitely generated multiplicative group of algebraic numbers, let $\delta\in\overline{\mathbb{Q}}^{\times}$ be fixed, and let $\epsilon>0$. Then there are only finitely many pairs $(q,u)\in\mathbb{Z}\times\Gamma$, with $d=[\mathbb{Q}(u):\mathbb{Q}]$, such that $|\delta qu|>1$, $\delta qu$ is not pseudo-Pisot, and

$$0\;<\;\lVert\delta qu\rVert\;<\;\mathrm{H}(u)^{-\epsilon}\,|q|^{-d-\epsilon}.$$

This is the Main Theorem of [CZ04, p. 2], a consequence of the Schmidt subspace theorem (their Lemma 3, over $\mathbb{Q}$ a single two-variable application). It does not enter the formal development as an axiom: the specialization of Remark 4.2 is proved there from the Evertse–Schlickewei subspace theorem (see Remark 5.9).

**Remark 4.2 (The specialization used).** We invoke Theorem 4.1 only for $\Gamma=\langle 2,3\rangle$ (so $u=2^{x}3^{y}$, encoded by the exponent pair, and $d=1$), with positive integer multipliers $q\geq 1$. Over $\mathbb{Q}$ the pseudo-Pisot exclusion, given $|\delta qu|>1$, is exactly “$\delta qu\notin\mathbb{Z}$”, which is automatic once $\lVert\delta qu\rVert>0$. Each of these is a restriction of the source statement, hence harmless.

**Theorem 4.3 (Bounded-gap slice).** For every fixed gap $s_{0}\geq 1$ and every rational $\theta\in(0,1)$, only finitely many $a\geq 2$ satisfy

$$\lVert(3/2)^{a+s_{0}}-(3/2)^{a}\rVert\leq\theta^{\,a+s_{0}}.$$

*Proof.* Apply Theorem 4.1 with $\delta=(3/2)^{s_{0}}-1$ (a fixed nonzero rational), $q=1$, and $u=(3/2)^{a}\in\Gamma$, so that $\delta qu=(3/2)^{a+s_{0}}-(3/2)^{a}$ and $\mathrm{H}(u)=3^{a}$. The hypotheses $|\delta qu|>1$ and $\lVert\delta qu\rVert>0$ hold for $a\geq 2$ (Lemma 2.8), and the threshold is met with $\epsilon=\log\theta^{-1}/(2\log 3)$, since $\theta^{\,a+s_{0}}\leq\theta^{a}<(3^{a})^{-\epsilon}$. Finiteness follows. ∎

**Corollary 4.4 (Gap-bounded slice).** For every $S$ and every rational $\theta\in(0,1)$, the set of $(a,c)\in V(\theta)$ with $c\leq a+S$ is finite.

*Proof.* It is the union over $1\leq s_{0}\leq S$ of the finite slices of Theorem 4.3, under $(a,c)\mapsto(a,a+s_{0})$. ∎

The second slice uses the theorem’s uniformity in the *integer* multiplier slot $q$, and is the observation that makes the huge-gap band fall.

**Theorem 4.5 (Huge-gap band).** For every rational $\theta\in(0,1)$ there is a rational $\varepsilon^{\prime}>0$ such that only finitely many pairs $(a,c)\in V(\theta)$ lie in the band $a\leq\varepsilon^{\prime}\,c$.

*Proof.* Write $s=c-a$. Multiplying the orbit difference by $2^{a}$ gives

$$\lVert 3^{a}(3/2)^{s}\rVert\leq 2^{a}\,\lVert(3/2)^{c}-(3/2)^{a}\rVert\leq 2^{a}\theta^{c}.$$

Apply Theorem 4.1 with $\delta=1$, $q=3^{a}$ (a positive integer), and $u=(3/2)^{s}$, so $\mathrm{H}(u)=3^{s}$. A short real-analytic computation shows the threshold $\lVert qu\rVert<(3^{s})^{-\epsilon}(3^{a})^{-1-\epsilon}$ is met whenever $a\log 2+(1+\epsilon)a\log 3+\epsilon s\log 3<c\log\theta^{-1}$; this holds in the band $a\leq\varepsilon^{\prime}c$ for $\epsilon=\min\{1,\log\theta^{-1}/(4\log 3)\}$ and any rational $\varepsilon^{\prime}$ below $\tfrac{3}{4}\log\theta^{-1}/(\log 2+2\log 3)$. Finiteness follows. ∎

**Remark 4.6.** The same input yields, as a corollary of Theorem 4.3, that fixed-gap repetitions are short in a strong sense: for each $s_{0}\geq 1$ and each certified rational slope $\mu>0$, only finitely many pairs $(a,k)$ satisfy $k\geq\mu\,a$ together with a repetition of length $k$ at $(a,a+s_{0})$.

After these two slices, what remains open of (K) is exactly the middle band $\varepsilon^{\prime}c\leq a$ with gap $s=c-a\to\infty$.

## 5. The gap dichotomy and superlinear complexity

**Definition 5.1 (Middle band).** For a rational scale $\theta$, a parameter $\varepsilon^{\prime}>0$ and a threshold $S$, the *middle band* is

$$M(\theta,\varepsilon^{\prime},S)\;:=\;\big\{(a,c)\in V(\theta):\ \varepsilon^{\prime}\,c\leq a\ \text{and}\ a+S\leq c\big\}.$$

Corollary 4.4 and Theorem 4.5 reduce (K) to the finiteness of the middle band, and this reduction is already enough for a conditional form of the main theorem — the statement of record that depends only on the refereed theorem of Corvaja–Zannier.

**Theorem 5.2 (Conditional main theorem).** Suppose that for every rational $\theta\in(0,1)$ and every rational $\varepsilon^{\prime}>0$ there is a threshold $S$ making the middle band $M(\theta,\varepsilon^{\prime},S)$ finite. Then $p_{T}$ is superlinear.

*Proof.* Fix $\theta$. By Theorem 4.5 choose $\varepsilon^{\prime}>0$ with the huge-gap band $a\leq\varepsilon^{\prime}c$ finite, and by hypothesis choose $S$ with $M(\theta,\varepsilon^{\prime},S)$ finite. Every violator $(a,c)\in V(\theta)$ falls into one of three finite sets — $a\leq\varepsilon^{\prime}c$, or $c\leq a+S$ (Corollary 4.4), or the middle band — so $V(\theta)$ is finite. Thus (K) holds, and Theorem 3.2 applies. ∎

The middle band is closed by a dichotomy on the gap. Its infinite branch uses the following theorem, a corrected form of a recent result of Nair–Kumar–Rout (see Remark 5.4).

**Theorem 5.3 ($S$-unit pairs near integers; corrected from [NKR25, Thm. 1.3(i)]).** Let $\alpha_{1},\alpha_{2}\in\mathbb{Q}^{\times}$ and $\epsilon_{1}>0$. Let $\mathcal{N}$ be an infinite family of pairs $(u_{1},u_{2})\in\Gamma^{2}$ with $|u_{i}|\geq 1$ and $u_{1}\neq-u_{2}$, whose ratios are pairwise distinct across the family (in both orders: distinct members have $u_{1}/u_{2}\neq u_{1}^{\prime}/u_{2}^{\prime}$ and $u_{2}/u_{1}\neq u_{2}^{\prime}/u_{1}^{\prime}$), and suppose every member satisfies

$$0\;<\;\big\lVert\alpha_{1}u_{1}+\alpha_{2}u_{2}\big\rVert\;<\;\big(\mathrm{H}(u_{1})\,\mathrm{H}(u_{2})\big)^{-\epsilon_{1}}.$$

Then some pair in $\mathcal{N}$ has both entries in $\mathbb{Z}$.

*Proof sketch.* One shows that the hypotheses are in fact contradictory — such a family is necessarily finite (compare Proposition 3.1 and Remark 3.2 of [NKR25]) — and the stated form follows. To each pair attach the point $x=(p_{0},u_{1},u_{2})$ with $p_{0}$ the integer nearest to $\alpha_{1}u_{1}+\alpha_{2}u_{2}$, and apply the Evertse–Schlickewei subspace theorem in three variables with $S=\{\infty,2,3\}$, the forms $\alpha_{1}X_{1}+\alpha_{2}X_{2}-X_{0}$, $X_{1}$, $X_{2}$ at the infinite place and the coordinate forms at $2$ and $3$. Evaluated on the coprime integer representative of $x$, the double product collapses by exact $p$-adic cancellation to a multiple of $\lVert\alpha_{1}u_{1}+\alpha_{2}u_{2}\rVert$, and the height of the representative lies between $\mathrm{H}(u_{1}/u_{2})$ and $\big(\mathrm{H}(u_{1})\mathrm{H}(u_{2})\big)^{2}$; hence every member with $\mathrm{H}(u_{1}/u_{2})$ above a fixed threshold satisfies the subspace inequality with exponent $-3-\epsilon_{1}/4$. By pigeonhole, infinitely many members then lie in a single proper rational subspace, i.e. satisfy one fixed relation $a_{0}p_{0}+a_{1}u_{1}+a_{2}u_{2}=0$. If $a_{0}=0$, the ratio $u_{1}/u_{2}$ is constant along that subfamily, contradicting distinctness. Otherwise the relation determines $p_{0}$, so that $\lVert\alpha_{1}u_{1}+\alpha_{2}u_{2}\rVert=|\beta_{1}u_{1}+\beta_{2}u_{2}|$ for fixed rationals $\beta_{i}$, and every sign pattern of $(\beta_{1},\beta_{2})$ is impossible: $\beta_{1}=\beta_{2}=0$ contradicts strict positivity; equal signs, or a single nonzero $\beta_{i}$, give the distance a positive floor, which bounds the heights; and opposite signs force $u_{1}/u_{2}$ to accumulate at $-\beta_{2}/\beta_{1}$, which the theorem of Corvaja–Zannier (Theorem 4.1) forbids along a ratio-injective family. ∎

**Remark 5.4 (Relation to [NKR25]: a necessary correction).** Theorem 1.3(i) of [NKR25] asserts the conclusion above for general number fields, $m$-tuples and finitely generated $\Gamma$, but *without* the strict-positivity hypothesis $\lVert\sum_{i}\alpha_{i}u_{i}\rVert>0$ (the positivity does appear in their Theorem 1.1(iv)). In that form the statement is false: for $(\alpha_{1},\alpha_{2})=(1,1)$ and the family $(u_{1},u_{2})=\big(3^{m}/2,\,3^{2m}/2\big)$, $m\geq 1$, the sum $(3^{m}+3^{2m})/2$ is an integer by parity, so its distance to $\mathbb{Z}$ is $0$ and every hypothesis of the printed statement holds (the ratios $3^{-m}$ are pairwise distinct), yet no entry $3^{m}/2$, $3^{2m}/2$ is ever an integer. The refutation of the printed statement is machine-checked in the formal development. The gap in the proof of [NKR25, §4.1] is that the exponent produced there depends on the tuple, while their Lemma 2.2 requires a fixed one. Theorem 5.3 as stated — with the positivity hypothesis, over $\mathbb{Q}$, for pairs in $\Gamma=\langle 2,3\rangle$ — is the only form used here, and it is proved in the formalization as sketched above. In this setting property (P1) of [NKR25] is vacuous, property (P2) is the hypothesis $u_{1}\neq-u_{2}$, and “algebraic integer” means “integer”.

**Lemma 5.5 (The Nair–Kumar–Rout branch).** Fix a rational $\theta\in(0,1)$. Let $\Gamma_{0}\subseteq V(\theta)$ be a family of violators on which the gap map $(a,c)\mapsto c-a$ is injective. Then $\Gamma_{0}$ is finite.

*Proof.* Suppose $\Gamma_{0}$ is infinite, and to each $(a,c)\in\Gamma_{0}$ associate the tuple $\big(u_{1},u_{2}\big)=\big((3/2)^{c},(3/2)^{a}\big)\in\Gamma^{2}$. Distinct gaps give distinct ratios $u_{1}/u_{2}=(3/2)^{c-a}$, so the ratio hypothesis of Theorem 5.3 holds; $|u_{i}|\geq 1$ and $u_{1}\neq-u_{2}$ are clear. With $\alpha=(1,-1)$ and $\epsilon_{1}=\log\theta^{-1}/(2\log 3)$, the height product is $\mathrm{H}(u_{1})\mathrm{H}(u_{2})=3^{c+a}$, and $a<c$ gives

$$\lVert u_{1}-u_{2}\rVert\leq\theta^{c}<(3^{c+a})^{-\epsilon_{1}},$$

the threshold. The distance is also strictly positive: $(3/2)^{c}-(3/2)^{a}$ is never an integer for $1\leq a<c$, since clearing $2^{c}$ in $(3/2)^{c}-(3/2)^{a}=n$ leaves $3^{c}-2^{\,c-a}3^{a}=2^{c}n$, an odd integer equal to an even one. Theorem 5.3 then makes some $(3/2)^{c}$ an integer — impossible, since $2^{c}(3/2)^{c}=3^{c}$ is odd. Hence $\Gamma_{0}$ is finite. ∎

**Theorem 5.6 (The gap dichotomy: (K) holds).** For every rational $\theta\in(0,1)$ the set $V(\theta)$ is finite; that is, the kernel (K) holds.

*Proof.* Suppose $V(\theta)$ were infinite and consider the image of $V(\theta)$ under the gap map $(a,c)\mapsto c-a$. If that image is finite, then all violators have gap $\leq S$ for some $S$, and $V(\theta)$ is a gap-bounded slice, finite by Corollary 4.4 — contradiction. If the image is infinite, choose one violator per attained gap; this is an infinite subfamily of $V(\theta)$ on which the gap map is injective, finite by Lemma 5.5 — contradiction. Hence $V(\theta)$ is finite. ∎

**Theorem 5.7 (Main theorem).** The subword complexity of the steering word is superlinear, $p_{T}(k)/k\to\infty$.

*Proof.* Immediate from the gap dichotomy (Theorem 5.6), which supplies the kernel (K), and the Stage-1 reduction (Theorem 3.2). ∎

**Corollary 5.8.** For every rational $\theta\in(0,1)$, every $\varepsilon^{\prime}>0$ and every $S$, the middle band $M(\theta,\varepsilon^{\prime},S)$ is finite.

*Proof.* It is a subset of $V(\theta)$, finite by Theorem 5.6. In particular the hypothesis of Theorem 5.2 is discharged. ∎

**Remark 5.9 (Dependencies).** The results of Sections 2 and 3 are unconditional. Every remaining result — the two slices, the gap dichotomy, and the conditional and unconditional main theorems — depends, beyond the ambient logical framework, on exactly one external input: the Evertse–Schlickewei $S$-arithmetic subspace theorem ([Sch91]; see [BG06, Ch. 7] for the form used), recorded once in the formal development. The theorems of Corvaja–Zannier (Theorem 4.1) and of Nair–Kumar–Rout in corrected form (Theorem 5.3) are derived from it inside the formalization, in two and three variables respectively, and contribute no independent assumptions. Every dependency is ineffective; no bound on the exceptional sets is obtained.

## 6. Acknowledgements

The author utilized Claude Code as an AI coding assistant to aid in the Lean 4 formalization of the proofs presented in this paper. The author directed and reviewed all generated code and takes full responsibility for the mathematical integrity and final content of the work.

## Appendix A Formal provenance

Each numbered environment corresponds to a Lean 4 declaration in the accompanying repository (see https://github.com/rwst/Superlinear-Complexity). The table lists the formal name and the dependency beyond the ambient framework (std3 denotes the standard logical axioms propext, Classical.choice, Quot.sound). “S” denotes the single cited axiom of the development, Subspace.evertseSchlickewei: the Evertse–Schlickewei $S$-arithmetic subspace theorem [Sch91, BG06]. Theorems 4.1 and 5.3 are *derived* inside the development, in the $\mathbb{Q}$-specialized forms used here: CZ.pseudoPisot_approx_of_subspace from S in two variables, and NKR.sUnit_pair_integrality_of_subspace (via the finiteness statement NKR.pair_finite) from S in three variables. The machine-checked refutation of the uncorrected Theorem 1.3(i) of [NKR25] (Remark 5.4) is NKR.thm13i_unrepaired_false, pure std3.

| Env. | Lean name | Status |
|----|----|----|
| Def. 1.2 | TH.m, TH.eps, TH.R, TH.t, TH.b | definition |
| Def. 1.3 | TH.W | definition |
| Lem. 2.1 | TH.W_closed, TH.circuit_sum | proved (std3) |
| Def. 2.2 | TH.IsRepetition | definition |
| Thm. 2.3 | TH.lemmaR_eps, TH.lemmaR_int | proved (std3) |
| Cor. 2.4 | TH.two_pow_dvd_of_repetition, TH.three_pow_dvd_of_repetition | proved (std3) |
| Prop. 2.5 | TH.repetition_pow_le | proved (std3) |
| Lem. 2.7 | TH.abs_eps_sub_le_of_repetition | proved (std3) |
| Lem. 2.8 | TH.one_le_two_pow_mul_distToNearestInt_orbit | proved (std3) |
| Thm. 2.9 | TH.not_eventually_periodic | proved (std3) |
| Thm. 2.10 | TH.factor_complexity_lower | proved (std3) |
| Prop. 2.12 | TH.b_repetition_dichotomy | proved (std3) |
| Def. 3.1 | TH.kernelViolators, TH.Kernel, TH.Superlinear | definition |
| Thm. 3.2 | TH.superlinear_of_kernel | proved (std3) |
| — | Subspace.evertseSchlickewei | cited axiom (S) [Sch91, BG06] |
| Thm. 4.1 | CZ.pseudoPisot_approx_of_subspace | proved, std3 + S ($\mathbb{Q}$-form) |
| Rem. 4.2 | (CZ.height23, CZ.sval) | definition |
| Thm. 4.3 | TH.boundedGap_slice_finite | proved, std3 + S |
| Cor. 4.4 | TH.gapBounded_slice_finite | proved, std3 + S |
| Thm. 4.5 | TH.hugeGap_slice_finite | proved, std3 + S |
| Def. 5.1 | TH.middleBandViolators | definition |
| Thm. 5.2 | TH.superlinear_of_middleBand | proved, std3 + S |
| Thm. 5.3 | NKR.sUnit_pair_integrality_of_subspace | proved, std3 + S |
| Lem. 5.5 | TH.finite_of_gap_injOn | proved, std3 + S |
| Thm. 5.6 | TH.pairRepulsion_all, TH.kernel_holds | proved, std3 + S |
| Thm. 5.7 | TH.complexity_superlinear | proved, std3 + S |
| Cor. 5.8 | TH.middleBandViolators_finite | proved, std3 + S |

The remark after Theorem 4.5 corresponds to TH.boundedGap_repetition_short (proved, std3 + S); the remarks around Theorem 2.10 and Proposition 2.12 to TH.power_repetition_bound, TH.eps_sub_of_sync and TH.desync_eps_lower (all proved, std3). The derivations of Theorems 4.1 and 5.3 from S live in CITED/CorvajaZannierProof.lean, CITED/NairKumarRoutLemmas.lean and CITED/NairKumarRoutProof.lean; their supporting lemmas are documented there and not itemized here.

## References

- [AB07] B. Adamczewski and Y. Bugeaud, *On the complexity of algebraic numbers I. Expansions in integer bases*, Ann. of Math. (2) 165 (2007), no. 2, 547–565.
- [BG06] E. Bombieri and W. Gubler, *Heights in Diophantine geometry*, New Mathematical Monographs 4, Cambridge University Press, Cambridge, 2006.
- [CZ04] P. Corvaja and U. Zannier, *On the rational approximations to the powers of an algebraic number: solution of two problems of Mahler and Mendès France*, Acta Math. 193 (2004), no. 2, 175–191. arXiv:math/0403522.
- [Dub09] A. Dubickas, *On integer sequences generated by linear maps*, Glasg. Math. J. 51 (2009), no. 2, 243–252.
- [DN05] A. Dubickas and A. Novikas, *Integer parts of powers of rational numbers*, Math. Z. 251 (2005), no. 3, 635–648.
- [AFS08] S. Akiyama, C. Frougny, and J. Sakarovitch, *Powers of rationals modulo $1$ and rational base number systems*, Israel J. Math. 168 (2008), 53–91.
- [Mah57] K. Mahler, *On the fractional parts of the powers of a rational number II*, Mathematika 4 (1957), 122–124.
- [MH38] M. Morse and G. A. Hedlund, *Symbolic dynamics*, Amer. J. Math. 60 (1938), no. 4, 815–866.
- [NKR25] P. S. Nair, V. Kumar, and S. S. Rout, *Algebraic approximations to linear combinations of $S$-units*, arXiv:2506.02898 (v3, 18 Nov 2025).
- [Sch91] Schmidt, Wolfgang M., *Diophantine approximations and Diophantine equations.* Springer, 2006.
