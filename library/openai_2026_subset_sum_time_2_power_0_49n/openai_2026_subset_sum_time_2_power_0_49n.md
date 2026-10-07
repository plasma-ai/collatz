#### Subset Sum in Time *O*(2<sup>0</sup>*.*49*<sup>n</sup>* )

## OpenAI

October 4, 2026

#### **Abstract**

We give a uniform randomized classical algorithm for Subset Sum with bounded error and worst-case running time *O*(2<sup>0</sup>*.*49*<sup>n</sup>*) on polynomial-bit inputs in a word-RAM model, where *n* is the number of input integers. The time bound holds on every random execution.

## **1 Introduction**

An instance of *Subset Sum*, with *n* ≥ 2, consists of positive integers *a*1*, . . . , a<sup>n</sup>* and a nonnegative integer *t*. The question is whether there is a set *I* ⊆ [*n*] = {1*, . . . , n*} with ∑︁ *<sup>i</sup>*∈*<sup>I</sup> a<sup>i</sup>* = *t*. Equal input integers are allowed, and the empty subset is allowed. We measure the exponential part of the running time in the number *n* of input integers, rather than in their total encoding length.

Subset Sum is one of the foundational NP-complete problems, appearing as Knapsack in Karp's list [\[10\]](#page-32-0). Its simple formulation has made it a basic problem in exact exponential-time algorithms and cryptanalysis. The meet-in-the-middle algorithm of Horowitz and Sahni [\[8\]](#page-31-0) divides the input into two parts, lists their subset sums, and searches for complementary sums. This gives the familiar 2 *n/*2 time scale. Schroeppel and Shamir [\[17\]](#page-32-1) preserved that time scale while reducing the space exponent to 1*/*4. More recently, Chen, Jin, Randolph, and Servedio [\[6\]](#page-31-1) obtained a randomized worst-case running time *O*(2*n/*2*n* −*γ* ) for a constant *γ >* 0*.*5023 in word-RAM and circuit-RAM models with polynomial word length. A fixed reduction of the exponential rate below 1*/*2 is a different objective from such polynomial-factor savings. We establish that improvement, with ordinary *O*(20*.*49*<sup>n</sup>* ) running time, in the precise model below.

## **1.1 Model and main result**

Let

$$b = \max \{1, \lceil \log_2(1 + \max\{t, a_1, \dots, a_n\}) \rceil \}$$

be the maximum bit length of the input integers and target. The machine is a word RAM with word length

<span id="page-0-0"></span>
$$w = \left\lceil 4(n+b+\log_2(n+2)) \right\rceil. \tag{1.1}$$

Each input integer occupies one word in read-only random-access memory. Unit-cost operations are word reads and writes, indirect addressing, comparisons, addition, subtraction, multiplication, integer quotient and remainder with a nonzero divisor, bitwise Boolean operations, and shifts. Each operation has a constant number of *w*-bit inputs and outputs. Arithmetic exceeding these limits is implemented by multiple word operations and charged accordingly. A fresh independent uniform *w*-bit random word costs one operation. Randomness is one-way: an earlier random word can be reused only if it has been retained in writable memory. There is no random oracle, uncharged external storage, or separate workspace bound.

The algorithm must be a single finite program for all *n* and *b*, without advice or externally supplied tables depending on *n* or the input. All preprocessing, table construction, input accesses, and random sampling are included in its running time.

<span id="page-1-0"></span>**Theorem 1.1.** *There is a uniform randomized classical algorithm* A *for Subset Sum with the following properties in the word-RAM model* [\(1.1\)](#page-0-0)*. For every input with n* ≥ 2*, the algorithm halts on every execution and outputs the correct answer with probability at least* 2*/*3*. For every fixed positive integer c, there are constants C<sup>c</sup> >* 0 *and N<sup>c</sup>* ≥ 2 *such that every input with n* ≥ *N<sup>c</sup> and b* ≤ *n c is processed, on every outcome of the random choices, in at most*

$$C_c \, 2^{0.49n}$$

*word operations. The program is not given c and does not depend on c.*

The probability in the theorem is over the algorithm's internal random words, for each fixed input. In particular, no distributional assumption is made on the input integers. The running-time bound applies even to executions on which the answer is incorrect. Our intermediate bound has the form 2 <sup>0</sup>*.*489995*<sup>n</sup>* poly(*n* + *b* + 2); the strict exponent slack absorbs the polynomial factor separately for every fixed *c*.

## **1.2 Related approaches**

Two other directions explain both the progress on Subset Sum and the difficulty of a worst-case improvement in *n*. Pseudopolynomial algorithms measure their complexity in the numerical target *t*. Bellman's dynamic-programming approach [\[3\]](#page-31-2) yields *O*(*nt*) time. Koiliaris and Xu [\[12\]](#page-32-2) improved this bound deterministically, and Bringmann [\[4\]](#page-31-3) obtained a randomized *O*˜︁(*n*+*t*) algorithm. Chan [\[5\]](#page-31-4) subsequently obtained a deterministic near-linear pseudopolynomial algorithm. These bounds are particularly effective for small targets; polynomial *bit length*, however, permits much larger targets. Here and in historical comparisons, *O*˜︁ suppresses polylogarithmic factors.

Representation methods provide a different kind of saving. The method introduced by Howgrave-Graham and Joux [\[9\]](#page-32-3), and developed by Becker, Coron, and Joux [\[2\]](#page-31-5), represents one solution by many pairs of partial objects and then searches a filtered fraction of those representations. Their improvements concern random instances, not a guarantee for every input. Austrin, Kaski, Koivisto, and Nederlof [\[1\]](#page-31-6) developed algorithms exploiting input blocks with many distinct sums through representations, or blocks with few distinct sums through faster enumeration of those sums. Nederlof and Węgrzycki [\[14\]](#page-32-4) used related ideas to improve the space bound below the Schroeppel–Shamir exponent.

Related work concerns *Subset Balancing*: given integers *v<sup>i</sup>* and a fixed finite coefficient set *C* ⊂ Z, find a nonzero *x* ∈ *C n* satisfying ∑︁ *i vix<sup>i</sup>* = 0. Randolph and Węgrzycki [\[15\]](#page-32-5) give worstcase exponent savings for several coefficient sets, though not for ordinary Subset Sum. Their compatibility certificates recover valid representation pairs without inspecting all invalid pairs. Our alias extraction uses the representation and distinct-sum perspective for a different task: listing modular false positives so that their contributions can be removed from an estimated checksum.

## **1.3 Proof overview**

The proof separates two complementary tasks: estimating a modular target bin and identifying the false positives created by the modulus. First, random tie-breaking weights transform the original problem into polynomially many targets for new positive integer weights  $c_1, \ldots, c_n$ . The isolation lemma of Mulmuley, Vazirani, and Vazirani [13] ensures that, with high constant probability, some transformed target has exactly one solution whenever the original instance is positive. A preliminary meet-in-the-middle test handles inputs whose partial subset sums have sufficiently small support. Both reductions are developed in Section 2.

For a prime P, write  $e_P(x) = \exp(2\pi i x/P)$ . With independent uniform residues  $\phi_1, \ldots, \phi_n$  modulo P, assign a subset I the phase

$$\chi(I) = e_P \left( \sum_{i \in I} \phi_i \right).$$

For each transformed target t', a subset is an alias if its sum is t' modulo P but not over the integers. The identity

<span id="page-2-0"></span>
$$\sum_{I \in I} \chi(I) = \sum_{I \in I} \sum_{c_i \equiv t' \pmod{P}} \chi(I) - \sum_{I \text{ an alias for } t'} \chi(I)$$
(1.2)

is the organizing principle. On a negative instance the left side is zero for every transformed target; an isolated positive target leaves a single phase of modulus one. The two sums on the right can be much larger, so their difference must be recovered to small *absolute* error. A relative approximation to the modular sum would not suffice. We choose a random prime modulus larger than the desired running time, so neither scanning all residues nor evaluating every Fourier frequency is affordable. We estimate the modular sum and subtract the phases of a complete list of aliases.

A checksum without a full Fourier transform. Writing  $V_{t'}$  for the modular sum in (1.2), Fourier inversion gives

$$V_{t'} = \frac{1}{P} \sum_{k=0}^{P-1} J_{t'}(k), \qquad J_{t'}(k) = e_P(-kt') \prod_{i=1}^n (1 + e_P(\phi_i + kc_i)).$$

For each fixed k, independent uniform phases give  $\mathbb{E}_{\phi}|J_{t'}(k)|^2 = 2^n$ . Thus the elementary secondmoment bound for uniform frequency sampling does not give the required running time. For a chosen digit base L, writing k = hL + l expresses the phase vector  $(\phi_i + kc_i)_i$  as the difference between  $(\phi_i + hLc_i)_i$  and  $(-lc_i)_i$ , all modulo P. These high- and low-digit vectors form two lists. The filters must keep the stored lists short, cover every frequency, and control the second moment of the resulting estimate. A table specifies random coordinate shifts, with some coordinates ignored; a sum of logarithmic density scores tests each vector against the table. A *match* consists of a table and a digit pair whose two vectors both pass. This two-sided organization is related to asymmetric locality-sensitive filtering [7].

To analyze coverage of a fixed digit pair, we temporarily change the random-shift law at each coordinate. Three bounded functions record the two resulting mean scores and the likelihood-ratio cost of that change. A pattern consists of coarse averages of these functions on coordinate blocks; the tests are chosen separately for each pattern. Grouping coordinates into blocks makes the number of patterns and the cost of generating block tables subexponential. Comparing this auxiliary law with the actual table law shows that, with high probability, every frequency appears in a match for its own pattern. Two fixed inequalities for circle densities control the second moment. Section 3 states these inequalities, and Appendix A proves them with rational enclosures and analytic quadrature bounds.

Patterns with a sufficiently small high-probability bound on their total match count are summed directly. For the other patterns, the algorithm samples matches and divides by the number of matches representing the sampled frequency. This is the inverse-coverage correction familiar from union-size estimation [\[11\]](#page-32-7), applied here to a complex weighted sum. Theorem [4.1](#page-9-0) proves the resulting absolute-error estimate for arbitrary input residues, independently of the distinct-sum condition used in alias recovery. Random phases make the coordinates independent at each fixed frequency, even though the original input is arbitrary. The second-moment calculation uses the original phase law, not the law conditioned on successful filtering.

**Extracting only aliases.** The second procedure, in Section [5,](#page-16-0) gives each subset many representations by two records. After randomly complementing some subset-indicator variables, choose a shared coordinate block and partition its complement into a left and a right side. Each record consists of a subset of its side together with a *mask*, a subset of the shared block. Disjoint masks give an actual subset; overlapping masks count their common coordinates twice in the sum of the record weights. A small auxiliary modulus reduces the record lists. The analysis proves a dichotomy: either the preliminary distinct-sum test succeeds with high probability, or enough representations survive to recover every alias with high probability. The enumeration omits every pair satisfying the corresponding exact integer equation, including pairs with overlapping masks. This omission is crucial: each remaining pair has a nonzero integer discrepancy, so a random-prime divisor bound controls the number of pairs that pass the main modulus. Disjoint masks are checked only after this bounded enumeration.

Once the reconstructed left side of [\(1.2\)](#page-2-0) has error less than 1*/*4, comparison with the threshold 1*/*2 separates an empty bin from an isolated one. Thus isolation removes any need for a separate anti-concentration theorem for sums of phases. Section [6](#page-22-0) assembles the procedures and proves Theorem [1.1,](#page-1-0) including finite-precision arithmetic, capped random sampling, and a running-time bound on every execution.

# <span id="page-3-0"></span>**2 Isolation, distinct sums, and prime collisions**

We first reduce detection to finding an isolated exact sum. We then give an exact preliminary search that succeeds when a random half of the coordinates has sufficiently few distinct subset sums. The complementary case supplies the combinatorial information needed later to recover modular aliases. Finally, we record a random-prime collision bound for the nonzero integer discrepancies arising in alias extraction.

All logarithms are to base 2, except for ln. Write [*n*] = {1*, . . . , n*}, and for weights *v*1*, . . . , v<sup>n</sup>* write *v*(*I*) = ∑︁ *i*∈*I v<sup>i</sup>* for *I* ⊆ [*n*]. Empty sums are zero. All constants and decimal parameters in the proof are fixed, independently of the input.

## **2.1 Isolating one exact target**

The following application of the Isolation Lemma of Mulmuley, Vazirani, and Vazirani [\[13\]](#page-32-6) allows a complex-valued checksum to detect a solution without an anti-concentration argument. Choose a power of two *N*<sup>0</sup> with 12*n* ≤ *N*<sup>0</sup> *<* 24*n*, and draw independent uniform integers *u<sup>i</sup>* ∈ {1*, . . . , N*0}. Define

<span id="page-3-1"></span>
$$C = 1 + nN_0,$$
  $c_i = Ca_i + u_i,$   $t_s = Ct + s \quad (0 \le s \le nN_0).$  (2.1)

The transformed weights and targets have *O*(*b* + log *n*) bits, and there are *nN*<sup>0</sup> + 1 = *O*(*n* 2 ) targets.

<span id="page-3-2"></span>**Lemma 2.1** (Isolation)**.** *For every choice of the tie weights, there is a subset I* ⊆ [*n*] *with a*(*I*) = *t if and only if there are s* ∈ {0*, . . . , nN*0} *and I* ⊆ [*n*] *with c*(*I*) = *ts. If the original instance has* *a solution, then with probability at least* 11*/*12 *at least one transformed target t<sup>s</sup> has exactly one representing subset.*

*Proof.* The identity *c*(*I*) = *t<sup>s</sup>* gives *C*(*a*(*I*) − *t*) = *s* − *u*(*I*). Since *s, u*(*I*) ∈ [0*, nN*0] and *C > nN*0, this forces *a*(*I*) = *t* and *u*(*I*) = *s*. Conversely, every original solution represents the transformed target indexed by *s* = *u*(*I*).

Let F = {*I* ⊆ [*n*] : *a*(*I*) = *t*}, and suppose F ̸= ∅. Fix an index *i* and all tie weights other than *u<sup>i</sup>* . The minimum tie weight among members of F containing *i* has the form *A<sup>i</sup>* + *u<sup>i</sup>* , while the minimum among members not containing *i* is a constant *B<sup>i</sup>* . A missing family can be assigned minimum +∞. If both families are nonempty, their two minima coincide for at most one value of *ui* . Consequently, the probability that they coincide is at most 1*/N*0.

If *u* has two distinct minimum-weight members of F, they differ at some index *i*, and the two minima just described coincide there. A union bound shows that the minimum is unique with probability at least 1 − *n/N*<sup>0</sup> ≥ 11*/*12. Its tie weight *s* then indexes an exact bin containing just this subset, by the first part of the proof.

## **2.2 Deficiency and the preliminary search**

For the rest of this section, fix the transformed weights *c<sup>i</sup>* . For *V* ⊆ [*n*] define its subset-sum support and its deficiency by

$$\Sigma(V) = \{c(I) : I \subseteq V\}, \qquad d(V) = |V| - \log|\Sigma(V)|. \tag{2.2}$$

Thus *d*(*V* ) is the exponent saved by storing distinct subset sums instead of all 2 |*V* | subsets: |Σ(*V* )| = 2|*<sup>V</sup>* |−*d*(*<sup>V</sup>* ) . Large deficiency means that many subsets have the same sum. These definitions make sense for arbitrary integer weights, not only the positive transformed weights.

<span id="page-4-0"></span>**Lemma 2.2** (Properties of deficiency)**.** *For arbitrary fixed integer weights, d*(∅) = 0 *and d*(*V* ) ≥ 0*. For i /*∈ *V ,*

$$0 \le d(V \cup \{i\}) - d(V) \le 1.$$

*For disjoint U, V* ⊆ [*n*]*,*

$$d(U \cup V) \ge d(U) + d(V).$$

*If V, V* ′ *have equal size and differ by exchanging one index, then* |*d*(*V* ) − *d*(*V* ′ )| ≤ 1*.*

*Proof.* There are at most 2 |*V* | subset sums, and the empty sum always belongs to the support. Adding *i* replaces Σ(*V* ) by Σ(*V* ) ∪ (*c<sup>i</sup>* + Σ(*V* )), whose cardinality lies between |Σ(*V* )| and 2|Σ(*V* )|. This proves the increment bounds. For disjoint *U, V* , Σ(*U* ∪ *V* ) = Σ(*U*) + Σ(*V* ) has cardinality at most |Σ(*U*)| |Σ(*V* )|, giving superadditivity. Finally, in an exchange write *V* = *U* ∪ {*i*} and *V* ′ = *U* ∪ {*j*}. Both deficiencies lie in [*d*(*U*)*, d*(*U*) + 1].

<span id="page-4-1"></span>**Lemma 2.3** (Random restrictions)**.** *Let V<sup>q</sup> be a uniformly random q-element subset of* [*n*]*, for* 0 ≤ *q* ≤ *n. Then*

$$\operatorname{Var} d(V_q) \leq q.$$

*Moreover,* E*d*(*Vq*) *is nondecreasing in q.*

*Proof.* Expose an ordered sample *X*1*, . . . , X<sup>q</sup>* without replacement, and let

$$M_r = \mathbb{E}[d(\{X_1, \dots, X_q\}) \mid X_1, \dots, X_r] \quad (0 \le r \le q).$$

Fix a possible prefix of length *r* − 1 and compare two possible choices *i, j* for *Xr*. Couple the remaining ordered samples by interchanging *i* and *j*. The resulting final sets either coincide, if the remainder contains the other index, or differ by the exchange *i* ↔ *j*. By Lemma [2.2,](#page-4-0) their deficiencies differ by at most 1. Thus the possible conditional values of *Mr*, given the prefix of length *r* − 1, lie in an interval of length at most 1. Since *Mr*−<sup>1</sup> is their mean, |*M<sup>r</sup>* − *Mr*−1| ≤ 1. The martingale differences are orthogonal in *L* 2 , so

$$\operatorname{Var} d(V_q) = \sum_{r=1}^{q} \mathbb{E}(M_r - M_{r-1})^2 \le q.$$

The case *q* = 0 is immediate. To compare expectations for consecutive sizes, use the first *q* and first *q* + 1 entries of one uniform random permutation, and apply the monotonicity in Lemma [2.2.](#page-4-0)

We now use distinct sums in the meet-in-the-middle algorithm of Horowitz and Sahni [\[8\]](#page-31-0). Related distinctions between small subset-sum supports and the complementary regime appear in earlier Subset Sum algorithms [\[1,](#page-31-6) [14\]](#page-32-4). The procedure can stop without deciding the instance; that outcome means only that the later algorithm must be run.

<span id="page-5-0"></span>**Proposition 2.4** (Capped preliminary search)**.** *Given fixed transformed weights and targets from* [\(2.1\)](#page-3-1)*, there is a randomized procedure that either returns the correct decision for the original instance or returns* CONTINUE*. On every execution its running time is at most*

$$2^{0.489985n}$$
 poly $(n+b+2)$ .

*If V is uniform among the* ⌊*n/*2⌋*-element subsets and* E*d*(*V* ) *>* 0*.*01004*n, then the probability of* CONTINUE *is O*(1*/n*)*, uniformly in the fixed weights.*

*Proof.* Choose a uniform ⌊*n/*2⌋-element set *V* , returning CONTINUE if the capped sampler described below fails. Construct the two sorted lists of distinct subset sums on *V,* [*n*] \ *V* , one side at a time. Starting with {0}, insert an index *i* by merging the current list with its translate by *c<sup>i</sup>* and removing duplicate values. Cap every list at

$$B_n = 2^{\lceil 0.489985n \rceil}.$$

If a merge produces more than *B<sup>n</sup>* distinct entries, stop immediately and return CONTINUE. Otherwise, for every *s* check the two final sorted lists for a pair summing to *ts*. A linear scan suffices for each target. Return YES exactly when such a pair exists. Lemma [2.1](#page-3-2) proves correctness whenever this search finishes. Each merge takes *O*(*Bn*) list operations before completion or interruption, and there are only polynomially many merges and target scans. The bit lengths noted after [\(2.1\)](#page-3-1) give the stated running time. Intermediate support sizes never exceed the final support size, so a side completes whenever its final support has at most *B<sup>n</sup>* entries.

To sample *V* , choose its elements successively without replacement. When *k* indices remain, use the low ⌈log *k*⌉ bits of a fresh random word to propose an index, rejecting values at least *k*. Allow at most *n* <sup>2</sup> proposals per choice and return CONTINUE if all are rejected. The sampler uses at most *n* <sup>3</sup> proposals and its total failure probability is at most *n*2 −*n* 2 . Conditional on no failure, *V* is uniform because the success probability of each choice depends only on *k*, not on the selected index.

Suppose now that E*d*(*V* ) *>* 0*.*01004*n*. Both side sizes have expected deficiency greater than 0*.*01004*n*, by Lemma [2.3;](#page-4-1) each side has variance at most *n*. Chebyshev's inequality therefore gives, for either side *U*,

$$\Pr\{d(U) < 0.010025n\} \le \frac{n}{(0.000015n)^2} = O(1/n).$$

When neither exceptional event occurs,

$$\log |\Sigma(U)| = |U| - d(U) \le 0.489975n + \frac{1}{2} \le 0.489985n$$

for all sufficiently large *n*. Both lists then fit under the cap, and the procedure decides the instance. A union bound, including the sampler-failure probability *n*2 −*n* 2 , proves the assertion.

The expectation in Proposition [2.4](#page-5-0) is used only in the analysis; the algorithm does not evaluate it. For each fixed choice of the tie weights, either the preliminary search decides with probability 1 − *O*(1*/n*), or

<span id="page-6-2"></span>
$$\mathbb{E}_{\substack{V \subseteq [n] \text{ uniform} \\ |V| = |n/2|}} d(V) \le 0.01004n. \tag{2.3}$$

The alias-recovery argument will use this latter inequality. A CONTINUE outcome is not a certificate that it holds.

## **2.3 A collision bound for random primes**

Reduction modulo a random prime makes any fixed false integer equality unlikely. The following elementary bound is the only number-theoretic estimate needed for that purpose.

<span id="page-6-3"></span>**Lemma 2.5** (Random-prime collisions)**.** *There are absolute constants K and L*<sup>∗</sup> *such that the following holds. For an integer L* ≥ *L*∗*, let p be uniform among the primes in* [2*L,* 2 *<sup>L</sup>*+1)*. If D is a nonzero integer with* |*D*| *<* 2 *<sup>B</sup>, where B* ≥ 1*, then*

$$\Pr\{D \equiv 0 \pmod{p}\} \le KBL \, 2^{-L}.$$

*The same bound applies to the collision of two fixed unequal integers whose difference has absolute value less than* 2 *B.*

*Proof.* The prime number theorem gives at least *c*02 *<sup>L</sup>/L* primes in the specified interval for an absolute *c*<sup>0</sup> *>* 0 and all sufficiently large *L*. An explicit bound of this form is also given by Rosser and Schoenfeld [\[16,](#page-32-8) Corollary 3]. The nonzero integer *D* has fewer than *B* distinct prime divisors, since their product is at most |*D*| and each is at least 2. Dividing this count by the number of available primes proves the claim. For two unequal integers, apply it to their difference.

# <span id="page-6-0"></span>**3 A fixed filtering construction**

The squared magnitude of the Fourier term in the overview is a product of coordinate factors *M*(*x*) <sup>2</sup> = 2 + 2 cos *x*. We construct scores for two tests on pairs of digit vectors, choosing them to satisfy *M*<sup>2</sup> -weighted moment bounds that control the error of the resulting estimator. Everything constructed in this section is fixed independently of the input.

Write T = R*/*(2*π*Z) with normalized Lebesgue measure; every integral below includes the factor 1*/*(2*π*). Consider one pair of coordinates *y, z* ∈ T with difference *x* = *y* − *z*. A common uniform shift *θ* gives *w* = *z* − *θ* uniform on T and *y* − *θ* = *x* + *w*. The tests will separately score these two shifted coordinates.

Start with any strictly positive continuous probability densities *f, g* on T. For a fixed difference *x*, the formula

<span id="page-6-1"></span>
$$Q(x) = \int_{\mathbb{T}} f(x+w)g(w) \, dw, \qquad K_x(w) = \frac{f(x+w)g(w)}{Q(x)}$$
 (3.1)

defines a strictly positive probability density in *w*. Replacing the uniform law of *w* by *K<sup>x</sup>* weights each shift by the product of its two density values. The actual tests use the normalized powers

$$\kappa = 1.0315, \qquad f_* = \frac{f^{\kappa}}{\int_{\mathbb{T}} f^{\kappa}}, \qquad g_* = \frac{g^{\kappa}}{\int_{\mathbb{T}} g^{\kappa}}.$$

Under the new law, record the expected base-two log likelihood ratio against the uniform law and the expected scores on the two sides:

$$D(x) = \int_{\mathbb{T}} K_x(w) \log K_x(w) dw,$$

$$A(x) = \int_{\mathbb{T}} K_x(w) \log f_*(x+w) dw,$$

$$E(x) = \int_{\mathbb{T}} K_x(w) \log g_*(w) dw,$$

$$u(x) = A(x) + E(x) - D(x), \qquad v(x) = 2D(x) - A(x) - E(x).$$
(3.2)

<span id="page-7-0"></span>Thus *D* measures the cost of this change of law, while *A, E* give the score thresholds it can support. Products of these one-coordinate laws will prove that the block tests cover each frequency. In particular,

<span id="page-7-1"></span>
$$D(x) \ge 0,$$
  $D(x) - A(x) \ge 0,$   $D(x) - E(x) \ge 0.$  (3.3)

Indeed, the three quantities are the relative entropies of *K<sup>x</sup>* with respect to the densities 1, *f*∗(*x* + ·), and *g*∗, respectively. For completeness, if *p, q* are positive probability densities, concavity of ln gives

$$\int p \ln(q/p) \le \ln \int q = 0,$$

which proves the asserted nonnegativity.

We now choose the densities and numerical parameters. The modulus will have about *ηn* bits, and the estimator will use about 2 *τn* operations, before rounding slack and subexponential factors. The differences ∆ and Γ are the exponent budgets that enter its sampling and list-size bounds:

$$\eta = 0.51772,$$
 $\tau = 0.48996,$ 
 $\Delta = \eta - \tau = 0.02776,$ 

$$\Gamma = 2\tau - \eta = 0.46220,$$
 $a = \Delta/\Gamma,$ 
 $\epsilon = 10^{-8}.$ 
(3.4)

The constant *ϵ* allows fixed-accuracy evaluation of the scores. Define the trigonometric polynomials

<span id="page-7-2"></span>
$$r(x) = \sum_{j=1}^{6} r_j \cos(jx), \qquad s(x) = \sum_{j=1}^{6} s_j \cos(jx), \tag{3.5}$$

where

$$(r_1, \dots, r_6) = (0.851, 0.466, 0.325, 0.253, 0.224, -0.314),$$
  
 $(s_1, \dots, s_6) = (1.281, -0.938, 0.731, -0.559, 0.391, 0.110).$ 

Put *F* = 2*<sup>r</sup>* , *G* = 2*<sup>s</sup>* , and use the positive normalized densities

$$Z_f = \int_{\mathbb{T}} F, \qquad Z_g = \int_{\mathbb{T}} G, \qquad f = F/Z_f, \qquad g = G/Z_g$$

in the preceding definitions. These explicit coefficients give the following strict inequalities, where *M*(*x*) = |1 + *e ix*|.

<span id="page-8-3"></span><span id="page-8-1"></span>**Proposition 3.1** (Filtering moments)**.** *The functions in* [\(3.2\)](#page-7-0) *satisfy*

$$\int_{\mathbb{T}} M(x)^2 2^{8.5(\Delta - u(x))} dx < 2^{0.5168},$$

$$\int_{\mathbb{T}} M(x)^2 2^{8.3(av(x) - u(x))} dx < 2^{0.5168}.$$
(3.6)

*Proof.* Appendix [A](#page-26-0) proves both inequalities by a 64-point quadrature with explicit rational enclosures and analytic error bounds.

The algorithm uses a finite circle, not a continuous one. For an integer *P* ≥ 2, identify *j* ∈ Z*/P*Z with the angle 2*πj/P*, and replace *every* integral in the definitions above by the normalized average *P* <sup>−</sup><sup>1</sup> ∑︁*<sup>P</sup>* <sup>−</sup><sup>1</sup> *<sup>j</sup>*=0 . In particular the normalizers of *f, g, f*∗*, g*<sup>∗</sup> and the definition of *K<sup>x</sup>* all use this finite average. We use the same notation for these finite functions when the underlying circle has been specified.

<span id="page-8-2"></span>**Lemma 3.2** (Finite filtering data)**.** *There is an absolute integer P*<sup>0</sup> *such that for every P* ≥ *P*<sup>0</sup> *the finite functions satisfy* [\(3.3\)](#page-7-1) *and*

$$\frac{1}{P} \sum_{x \in \mathbb{Z}/P\mathbb{Z}} M(x)^2 2^{8.5(\Delta - u(x))} < 2^{0.5169},$$

$$\frac{1}{P} \sum_{x \in \mathbb{Z}/P\mathbb{Z}} M(x)^2 2^{8.3(av(x) - u(x))} < 2^{0.5169}.$$
(3.7)

<span id="page-8-0"></span>*There is an absolute bound, independent of P, for the absolute values of D, A, E, u, v,* log *f*∗*,* log *g*∗*, and* log *Kx*(*w*)*. For every fixed positive rational ρ, each of these quantities can be approximated to absolute error at most ρ by one fixed deterministic rational-arithmetic procedure, in time polynomial in* log *P, given the relevant residues and P. This procedure need not enumerate the P points.*

*Proof.* The relative-entropy argument is unchanged for normalized finite averages. For uniform bounds, note that

$$|r| \le 2.433, \qquad |s| \le 4.010.$$

Consequently *F, G*, all their normalizers, and all the densities above are bounded above and bounded away from zero by absolute constants, on either circle. The same holds for *Q* and *Kx*, so their logarithms and the averages defining the scores are uniformly bounded.

If *H*(*x, w*) is a continuously differentiable periodic function, the error in replacing its *w* integral by a *P*-point average is at most 2*π*∥*∂wH*∥∞*/P*, uniformly in *x*. Apply this fact first to the normalizers and then to the numerators in [\(3.1\)](#page-6-1) and [\(3.2\)](#page-7-0). The lower bounds on denominators allow division and taking logarithms without losing uniform convergence. Thus the finite versions of *D, A, E, u, v* converge uniformly, at their grid points, to the continuous versions. Applying the same Riemann-sum estimate once more to the two outer integrands proves [\(3.7\)](#page-8-0) from Proposition [3.1](#page-8-1) and the strict slack between 0*.*5168 and 0*.*5169.

Here is also an effective version of this argument. The displayed coefficient bounds give explicit bounds on every fixed derivative needed above. For a prescribed fixed *ρ*, choose a constant mesh fine enough to approximate the continuous integrals, and choose a constant threshold above which the finite-to-continuous error is less than *ρ/*2. Evaluate the mesh sums and elementary functions by rational Taylor expansions with error less than the remaining *ρ/*2. Arguments are bounded, and all logarithm arguments lie in a fixed compact subinterval of (0*,* ∞). For logarithms, the series ln *y* = 2 ∑︁ *<sup>j</sup>*≥<sup>0</sup> *d* <sup>2</sup>*j*+1*/*(2*j* + 1), where *d* = (*y* − 1)*/*(*y* + 1), therefore converges geometrically at a uniform rate. The input angle  $2\pi j/P$  can be approximated with a fixed number of fractional bits using arithmetic polynomial in  $\log P$ . Below the constant threshold one may instead compute the finite averages directly. The mesh, precision, and threshold depend only on  $\rho$  and the displayed coefficients, not on P or the instance. This gives a single deterministic procedure for each fixed  $\rho$ ; in particular repeated calls on the same inputs return the same rational value.

## <span id="page-9-3"></span>4 Estimating a modular checksum

We now estimate a sum over a modular subset-sum bin without enumerating that bin or all Fourier frequencies. The input residues are arbitrary. Random phases, rather than a distributional assumption on the input, will make the moment bounds of Section 3 applicable.

Write  $e_P(j) = \exp(2\pi i j/P)$ . For residues  $b_1, \ldots, b_n \in \mathbb{Z}/P\mathbb{Z}$ , independent uniform phases  $\phi_1, \ldots, \phi_n \in \mathbb{Z}/P\mathbb{Z}$ , and a target residue  $\rho$ , define

$$V_{\rho} = \sum_{\substack{I \subseteq [n] \\ \sum_{i \in I} b_i = \rho \pmod{P}}} e_P \left( \sum_{i \in I} \phi_i \right). \tag{4.1}$$

The phases will be retained so that individual subset contributions can subsequently be subtracted from this estimate.

<span id="page-9-0"></span>**Theorem 4.1** (Modular checksum estimator). Fix a constant d > 0. There is a uniform randomized procedure with the following guarantee for all sufficiently large n. Its inputs are an integer P with  $|\log P - \eta n| \le 2$ , arbitrary residues  $b_1, \ldots, b_n$  modulo P, and a list T of at most  $n^d$  target residues. It draws and retains independent uniform phases  $\phi_1, \ldots, \phi_n$  and either reports failure or returns estimates  $\widehat{V}_{\rho}$  for all  $\rho \in T$ . With probability 1 - o(1) it does not fail and

$$|\widehat{V}_{\rho} - V_{\rho}| \le \frac{1}{8}$$
 for every  $\rho \in \mathcal{T}$ .

The o(1) is uniform in P, the input residues, and the target list. On every random execution the procedure takes at most

<span id="page-9-2"></span>
$$2^{(\tau+20\epsilon)n+O(\sqrt{n})}\operatorname{poly}(n+|\mathcal{T}|) \tag{4.2}$$

word operations. No primality assumption on P is needed.

The proof has three parts. We cover every frequency using products of small random tables, while keeping the two lists of table entries short. We then count and sample the resulting matches without expanding all table products. Finally, inverse-multiplicity weighting and the filtering inequalities give an exponentially small mean squared error.

#### 4.1 Frequency patterns and block tables

Character orthogonality gives the exact identity

$$V_{\rho} = \frac{1}{P} \sum_{k=0}^{P-1} J_{\rho}(k), \qquad J_{\rho}(k) = e_{P}(-k\rho) \prod_{i=1}^{n} (1 + e_{P}(x_{i}(k))), \qquad x_{i}(k) = \phi_{i} + kb_{i} \pmod{P}. \tag{4.3}$$

Indeed, expanding the product leaves one term for every subset, and its average character is one exactly when its sum is  $\rho$  modulo P. In particular,

<span id="page-9-1"></span>
$$|J_{\rho}(k)|^{2} = \prod_{i=1}^{n} M(x_{i}(k))^{2}, \tag{4.4}$$

where residues are identified with their angles in the finite circle. All functions in this section are the finite-circle functions of Lemma 3.2, with their finite normalizations.

Partition [n] deterministically into  $q = \Theta(\sqrt{n})$  blocks  $B_1, \ldots, B_q$  of sizes  $d_j = \Theta(\sqrt{n})$ . A frequency's pattern records, for each block, rational approximations  $D_j, A_j, E_j$  to the block averages of D, A, E at its coordinates  $x_i(k)$ , each with error at most  $\epsilon$ . We choose these approximations so that

<span id="page-10-0"></span>
$$D_j \ge 0, \qquad A_j \le D_j, \qquad E_j \le D_j.$$
 (4.5)

Here and throughout, the approximation rule is fixed and deterministic. For example, approximate each average to error  $\epsilon/8$ , round its upper endpoint upward for  $D_j$ , and round its lower endpoint downward for  $A_j, E_j$ , on a rational grid of step at most  $\epsilon/4$ . The exact inequalities  $D \geq 0, D \geq A, D \geq E$  then imply (4.5). Uniform boundedness of these functions puts all the rounded values in a fixed finite grid. Lemma 3.2 computes these approximations in polynomial time per frequency, without summing over P points. Fix likewise deterministic approximations to the individual scores  $\log f_*, \log g_*$  with error at most  $\epsilon$ .

Let  $\mathcal{P}$  be the collection of all blockwise grid triples satisfying (4.5), including patterns that no frequency attains. Its size is

$$Q_n := |\mathcal{P}| = 2^{O(\sqrt{n})}.\tag{4.6}$$

We enumerate this collection, not the P frequency assignments. The collection and its grid indices are fixed independently of the phases; only a frequency's membership in a pattern depends on them. Fix  $\pi \in \mathcal{P}$  and put

$$(D_{\pi}, A_{\pi}, E_{\pi}) = \frac{1}{n} \sum_{j=1}^{q} d_j(D_j, A_j, E_j), \qquad U_{\pi} = A_{\pi} + E_{\pi} - D_{\pi}, \qquad W_{\pi} = 2D_{\pi} - A_{\pi} - E_{\pi}.$$

For the moment let  $0 < \alpha \le 1$  and  $0 \le H_{\pi} \le \eta$  be rational parameters. The parameter  $\alpha$  is the probability of testing a coordinate, and  $H_{\pi}$  determines the relative lengths of the two digit lists. After defining the tests and their entries, we choose them to keep both lists short. Choose the integer base  $B_{\pi} = 2^{\lceil (\eta - H_{\pi})n \rceil}$  and use the digit ranges

$$0 \le h < \lceil P/B_{\pi} \rceil, \qquad 0 \le \ell < B_{\pi}.$$

Their vectors have coordinates

$$y_i(h) = \phi_i + hB_{\pi}b_i \pmod{P}, \qquad z_i(\ell) = -\ell b_i \pmod{P}.$$

The pair  $(h, \ell)$  represents  $k = hB_{\pi} + \ell$  uniquely, and  $y_i(h) - z_i(\ell) = x_i(k)$ . Pairs representing  $k \ge P$  will be discarded only when contributions are evaluated. The high and low digit ranges have sizes  $2^{H_{\pi}n + O(1)}$  and  $2^{(\eta - H_{\pi})n + O(1)}$ , respectively; together they represent  $2^{\eta n + O(1)}$  pairs.

We test each digit vector separately against random block tables. This organization is an asymmetric filtering construction; related filter frameworks also distinguish the two marginal acceptance probabilities from their joint acceptance probability [7]. The estimates required here are proved below. For each block  $B_j$ , generate

$$R_j = 2^{\lceil (\alpha D_j + 4\epsilon) d_j \rceil} \tag{4.7}$$

independent tables. At each coordinate of a table independently, its label is \* with probability  $1-\alpha$  and otherwise a uniform  $\theta \in \mathbb{Z}/P\mathbb{Z}$  with probability  $\alpha$ . Tables in distinct blocks and patterns are independent, and all are independent of the phases. Distinct table indices are retained even when their labels coincide.

A label ∗ gives score zero on either side. A non-∗ label *θ* gives the high and low scores

$$\log f_*(y_i(h) - \theta), \qquad \log g_*(z_i(\ell) - \theta),$$

respectively. Use the fixed approximations to these scores when testing a vector. It passes a block table if its average approximate score is at least *αA<sup>j</sup>* − 3*ϵ* on the high side, or at least *αE<sup>j</sup>* − 3*ϵ* on the low side. A *whole table* is a tuple of one table index from each block. A vector passes it when it passes all its block tables. A table *entry* is a digit index and a whole table it passes. A *match* is a high entry and a low entry with the same whole table. Write *L<sup>π</sup>* for the number of matches. These definitions do not restrict the represented frequency to have pattern *π*.

## **4.2 Coverage and list sizes**

The parameters must ensure both that each frequency has a match and that its two lists of entries can be constructed within the time bound. The estimates below give the leading exponents for the expected entry counts as

$$H_{\pi} + \alpha(D_{\pi} - A_{\pi}), \qquad \eta - H_{\pi} + \alpha(D_{\pi} - E_{\pi}),$$

apart from *O*(*ϵ*) rounding slack and subexponential factors. The digit ranges contribute *H<sup>π</sup>* and *η* − *Hπ*; the number of tables and the score thresholds contribute the remaining terms. Their sum is *η* + *αWπ*, so both exponents can be at most *τ* exactly when *αW<sup>π</sup>* ≤ 2*τ* − *η* = Γ. Choose the largest *α* ∈ (0*,* 1] satisfying this inequality, and make the high-side exponent equal to *τ* :

$$\alpha_{\pi} = \begin{cases} 1, & W_{\pi} \leq \Gamma, \\ \Gamma/W_{\pi}, & W_{\pi} > \Gamma, \end{cases} \qquad H_{\pi} = \tau - \alpha_{\pi}(D_{\pi} - A_{\pi}). \tag{4.8}$$

Use these parameters in the construction, abbreviating *α* = *απ*. Since *D<sup>π</sup>* − *Aπ, D<sup>π</sup>* − *E<sup>π</sup>* ≥ 0 and *αW<sup>π</sup>* ≤ Γ,

$$\Delta \le H_{\pi} \le \tau, \qquad \eta - H_{\pi} + \alpha (D_{\pi} - E_{\pi}) = \Delta + \alpha W_{\pi} \le \tau.$$
 (4.9)

In particular both digit ranges have size at most 2 *τn*+*O*(1). We now prove the coverage and size estimates for this choice.

<span id="page-11-1"></span>**Lemma 4.2** (Coverage and sizes)**.** *For the preceding random construction, the following statements hold.*

- (i) *Conditional on arbitrary phases, the probability that some k < P has no match in its own pattern is o*(1)*, uniformly in the phases and residues.*
- (ii) *In each fixed pattern, the expected number of entries on either side is at most* 2 (*τ*+8*ϵ*)*n*+*O*( √ *n*) *, and* √

<span id="page-11-0"></span>
$$\mathbb{E}L_{\pi} \le 2^{(\eta - \alpha U_{\pi} + 12\epsilon)n + O(\sqrt{n})}.$$
(4.10)

*The entry estimates hold conditional on the phases. The match estimate averages over both phases and tables.*

(iii) *With probability* 1−*o*(1)*, all frequencies are covered in their own patterns and, in every pattern, both entry counts are at most* 2 (*τ*+14*ϵ*)*<sup>n</sup> and*

<span id="page-11-2"></span>
$$L_{\pi} \le 2^{(\eta - \alpha U_{\pi} + 18\epsilon)n}.\tag{4.11}$$

*Proof.* First fix the phases, k < P, its pattern, and one block. We lower-bound the chance that one block table accepts both digits representing k. Change the label law as follows: retain the probability of \*, but conditional on a non-\* label give  $w = z_i - \theta$  density  $K_{x_i(k)}$  relative to the uniform finite-circle law. Under this new law the expected high score, low score, and base-two log likelihood ratio against the original law are, respectively,

$$\alpha A(x_i(k)), \qquad \alpha E(x_i(k)), \qquad \alpha D(x_i(k)).$$

Indeed, a non-\* label has likelihood ratio  $K_{x_i(k)}(w)$  and  $y_i - \theta = x_i(k) + w$ . The coordinate variables remain independent. Their absolute values are bounded by a fixed constant, uniformly in  $P, k, \alpha$ . Chebyshev's inequality and a union bound therefore show that, for sufficiently large block size, all three block averages are within  $\epsilon$  of their means with probability at least 1/2 under the new law.

On this event the approximate score averages are at least  $\alpha A_j - 3\epsilon$  and  $\alpha E_j - 3\epsilon$ : the mean approximation, the deviation, and the score approximation cost at most  $\epsilon$  each. The likelihood ratio of the entire block is at most  $2^{(\alpha D_j + 2\epsilon)d_j}$ . Changing back to the original law gives

$$\mathbb{P}(\text{one block table accepts both digits}) \ge \frac{1}{2} 2^{-(\alpha D_j + 2\epsilon)d_j}. \tag{4.12}$$

Thus the chance that none of its  $R_j$  tables accepts both is at most  $\exp(-2^{2\epsilon d_j-1})$ . Union over the q blocks and the P frequencies is still o(1) because  $d_j = \Theta(\sqrt{n})$ . If each block has an accepting table, their tuple is a match. This proves (i).

For the size estimates, the number of whole tables is at most

<span id="page-12-0"></span>
$$\prod_{j} R_j \le 2^{(\alpha D_\pi + 4\epsilon)n + q}. \tag{4.13}$$

For any fixed vector and fixed whole-table index tuple, let S be its total exact score. Normalization of  $f_*$  or  $g_*$  and independence of the labels give  $\mathbb{E}2^S=1$ , including the \* option. Passing the tests requires  $S \geq (\alpha A_{\pi} - 4\epsilon)n$  on the high side, or  $S \geq (\alpha E_{\pi} - 4\epsilon)n$  on the low side. Markov's inequality, the digit counts, and (4.13) bound the expected entry counts by

$$2^{(H_{\pi} + \alpha(D_{\pi} - A_{\pi}) + 8\epsilon)n + O(\sqrt{n})} = 2^{(\tau + 8\epsilon)n + O(\sqrt{n})},$$
  
$$2^{(\eta - H_{\pi} + \alpha(D_{\pi} - E_{\pi}) + 8\epsilon)n + O(\sqrt{n})} \le 2^{(\tau + 8\epsilon)n + O(\sqrt{n})}.$$

No independence between distinct whole tables is used.

For a fixed digit pair and table-index tuple, let  $S_h, S_\ell$  be the two total exact scores. This time

<span id="page-12-1"></span>
$$\mathbb{E}_{\phi, \text{tables}} 2^{S_h + S_\ell} = 1. \tag{4.14}$$

To see this, first condition on all labels. At every non-\* coordinate the independent uniform phase makes  $y_i - \theta$  uniform, so averaging its  $f_*$  factor gives one. Averaging the remaining  $g_*$  factors over the table shifts also gives one. A match requires  $S_h + S_\ell \ge (\alpha(A_\pi + E_\pi) - 8\epsilon)n$ . Markov's inequality, the  $2^{\eta n + O(1)}$  digit pairs, and (4.13) prove (4.10). It is essential here that all digit pairs are counted, before checking their patterns; the phases in (4.14) have their original independent uniform law.

Finally, each bound in (iii) has a factor  $2^{6\epsilon n - O(\sqrt{n})}$  of slack over its expectation. Markov's inequality and a union bound over  $Q_n = 2^{O(\sqrt{n})}$  patterns give simultaneous size bounds with probability 1 - o(1). Combine these with (i).

## **4.3 Constructing and sampling the matches**

The preceding bounds would not be useful if finding the table entries required visiting every whole table. We instead construct the lists block by block. For each digit vector, test it against the *R<sup>j</sup>* tables of every block and record its passing index sets. If any set is empty, the vector produces no entries. Otherwise, emit the Cartesian product of these sets, with the digit index attached to each tuple. Since all *D<sup>j</sup>* are uniformly bounded,

$$\sum_{j} R_j = 2^{O(\sqrt{n})} \operatorname{poly}(n).$$

Consequently the work per digit, apart from emitted entries, is 2 *O*( √ *<sup>n</sup>*) poly(*n*); a nested counter emits each tuple with polynomial overhead. Coincident vectors still retain their different digit indices.

Sort both entry lists lexicographically by table-index tuple. If the high and low group lengths for a tuple are *aν, bν*, then

<span id="page-13-1"></span>
$$L_{\pi} = \sum_{\nu} a_{\nu} b_{\nu}. \tag{4.15}$$

Prefix sums of these products allow a uniformly random match to be chosen without enumerating them: choose a uniform integer below *Lπ*, locate its group by binary search, and use quotient and remainder to select one entry on each side. A zero product contributes no interval. The same groups also allow sequential match enumeration.

For any represented frequency *k* = *hB<sup>π</sup>* + *ℓ*, define *µπ*(*k*) to be its number of matches in this pattern procedure. Its digits are unique, so

<span id="page-13-2"></span>
$$\mu_{\pi}(k) = \prod_{j=1}^{q} |\{r \in [R_j] : \text{block table } r \text{ accepts both } y(h) \text{ and } z(\ell)\}|.$$
 (4.16)

We compute this integer directly by retesting the stored block tables, in 2 *O*( √ *<sup>n</sup>*) poly(*n*) time. Repeated table labels are counted with their distinct indices, exactly as in the lists. The very same deterministic score approximations are used in list construction and multiplicity computation. Thus the identity is exact, not approximate. Whenever a match is sampled or enumerated, its multiplicity is positive, even on outcomes where coverage fails.

These operations never scan the frequency range or the set of whole tables. They also permit an immediate cap: abort before either entry list exceeds

<span id="page-13-0"></span>
$$C_n = 2^{\lceil (\tau + 20\epsilon)n \rceil} \tag{4.17}$$

entries. Once the lists exist, *L<sup>π</sup>* ≤ *C* 2 *<sup>n</sup>* on every execution, so the exact match count and its prefix sums have *O*(*n*) bits. Large match counts therefore do not force large enumerations.

## **4.4 Direct summation and importance sampling**

Let G denote the event in Lemma [4.2\(](#page-11-1)iii). We first analyze exact arithmetic and ideal discrete uniform draws. Entry and enumeration caps will be imposed after this analysis; on G they do not interrupt it.

For each pattern define its exact contribution

$$v_{\pi,\rho} = \frac{1}{P} \sum_{\substack{k < P \text{ pattern}(k) = \pi}} J_{\rho}(k).$$

If *αU<sup>π</sup>* ≥ ∆, enumerate every match and give it contribution zero unless *k < P* and its deterministic pattern is *π*. For a retained match use

<span id="page-14-3"></span>
$$\frac{J_{\rho}(k)}{P\mu_{\pi}(k)}.\tag{4.18}$$

On G, every frequency of this pattern is present, and its *µπ*(*k*) contributions sum to *Jρ*(*k*)*/P*. Also [\(4.11\)](#page-11-2) gives *L<sup>π</sup>* ≤ 2 (*τ*+18*ϵ*)*n* in this case. We cap this enumeration at *Cn*, aborting before visiting a further match.

If *αU<sup>π</sup> <* ∆, take *N* = 2⌈*τn*⌉ independent uniform matches with replacement. When *L<sup>π</sup>* = 0, return zero for this pattern. Otherwise, average the sample values

<span id="page-14-4"></span>
$$X_{\pi,\rho} = \begin{cases} \frac{L_{\pi}}{P\mu_{\pi}(k)} J_{\rho}(k), & k < P \text{ and pattern}(k) = \pi, \\ 0, & \text{otherwise.} \end{cases}$$
(4.19)

The inverse-multiplicity correction is the usual principle of counting each object once across overlapping representations [\[11,](#page-32-7) Section 5]. Here the summands are complex and we need an absolute error bound, so we give the relevant calculation. Conditional on phases and tables in G, a frequency of this pattern is sampled with probability *µπ*(*k*)*/Lπ*. Hence the sample mean is unbiased for *vπ,ρ* and its mean squared error is at most

<span id="page-14-0"></span>
$$\frac{1}{N} \frac{L_{\pi}}{P^2} \sum_{\substack{k < P \\ \text{pattern}(k) = \pi}} |J_{\rho}(k)|^2.$$
 (4.20)

Indeed, its second moment before averaging is the same sum with an additional factor 1*/µπ*(*k*) ≤ 1, and independent complex sample errors have zero cross terms. If *L<sup>π</sup>* = 0, coverage implies that there are no frequencies of this pattern, so the zero estimate is exact.

It remains to show that [\(4.20\)](#page-14-0) is small. The phases have been conditioned on in that formula; they must not now be treated as independent under the conditional law of G. Instead, we bound the formula times **1**<sup>G</sup> pointwise and only then take expectation under the original phase law.

For a frequency of pattern *π*, let *u,* ¯ *v*¯ be the coordinate averages of *u, v* at *xi*(*k*). The pattern errors imply

$$|U_{\pi} - \bar{u}| \le 3\epsilon, \qquad |W_{\pi} - \bar{v}| \le 4\epsilon. \tag{4.21}$$

There are two cases within the sampling branch. When *W<sup>π</sup>* ≤ Γ, *α* = 1 and *U<sup>π</sup> <* ∆. Thus

<span id="page-14-1"></span>
$$-\alpha U_{\pi} \le -\Delta + 8.5(\Delta - \bar{u}) + 30\epsilon. \tag{4.22}$$

For example, writing *δ* = ∆ − *U<sup>π</sup> >* 0, the right side minus the left side is at least 7*.*5*δ* + (30 − 25*.*5)*ϵ*. When *W<sup>π</sup> >* Γ, we have *αaW<sup>π</sup>* = ∆, and the sampling condition implies *aW<sup>π</sup>* − *U<sup>π</sup> >* 0. Since *α* ≤ 1 *<* 8*.*3,

<span id="page-14-2"></span>
$$-\alpha U_{\pi} = -\Delta + \alpha (aW_{\pi} - U_{\pi})$$

$$\leq -\Delta + 8.3(a\bar{v} - \bar{u}) + 30\epsilon. \tag{4.23}$$

Here the rounding loss is at most 8*.*3(4*a* + 3)*ϵ <* 30*ϵ*.

Set

$$R_1(x) = 8.5(\Delta - u(x)), \qquad R_2(x) = 8.3(av(x) - u(x)).$$

For a fixed sampled pattern, let r = 1 or 2 according to the preceding case. Combining (4.11), (4.4), and (4.22) or (4.23) gives, for every k < P,

<span id="page-15-0"></span>
$$\mathbf{1}_{\mathcal{G}} \mathbf{1}_{\{\text{pattern}(k) = \pi\}} L_{\pi} |J_{\rho}(k)|^{2} \le 2^{(\eta - \Delta + 48\epsilon)n} \prod_{i=1}^{n} (M(x_{i}(k))^{2} 2^{R_{r}(x_{i}(k))}). \tag{4.24}$$

The nonnegative right side no longer restricts the pattern or the good event. At each fixed k, under the original law the  $x_i(k)$  are independent uniform residues, regardless of the values of  $b_i$ . Lemma 3.2 therefore bounds the expected product by  $2^{0.5169n}$ .

Let  $E_{\pi,\rho}$  be the error of this pattern's ideal estimate. Taking conditional expectation over its samples first in (4.20), and then using (4.24), yields

$$\mathbb{E}\left[\mathbf{1}_{\mathcal{G}}|E_{\pi,\rho}|^{2}\right] \leq \frac{2^{(\eta-\Delta+48\epsilon+0.5169)n}}{NP}$$

$$= 2^{(-\tau-\Delta+0.5169+48\epsilon)n+O(1)} \leq 2^{-0.0007n}$$
(4.25)

for sufficiently large n. The exponent before the O(1) term is -0.00081952. Directly summed patterns have zero error on  $\mathcal{G}$ . Cauchy–Schwarz gives

$$\mathbb{E}\left[\mathbf{1}_{\mathcal{G}}\left|\sum_{\pi\in\mathcal{P}}E_{\pi,\rho}\right|^{2}\right] \leq Q_{n}^{2} 2^{-0.0007n}.$$

Markov's inequality and a union bound over  $\mathcal{T}$  now show that, with probability 1 - o(1),  $\mathcal{G}$  holds and every total ideal estimate has absolute error at most 1/16. The subexponential number of patterns and the polynomial number of targets are both absorbed by the negative linear exponent. This conclusion uses no independence between pattern errors or between target estimates.

#### 4.5 Resource and precision bounds

We finish the proof of Theorem 4.1 by making the preceding procedure bounded on all histories. Generate block tables and digit entries as described, aborting at the entry cap (4.17). For a direct pattern, abort at the same cap on enumerated matches. Sampled patterns use exactly N match draws, or return zero when there is no match. The event  $\mathcal{G}$  implies that none of these caps is reached. On any other history, the caps still bound the work.

Each grid value has a fixed rational denominator. Thus the weighted averages and  $\alpha$  have numerators and denominators of  $O(\log n)$  bits, even for unattained patterns. The ceilings in the digit and table counts are computed exactly by rational arithmetic. For each pattern, digit processing costs  $2^{\tau n + O(\sqrt{n})}$  poly(n) before the emitted entries. Sorting, prefix sums, and random indexing have polynomial cost per entry or sample. Each valid contribution requires at most  $2^{O(\sqrt{n})}$  poly(n) work for its multiplicity, and a polynomial factor for the target list. All tuple keys, match counts, and multiplicities have O(n) bits: for multiplicities use (4.13), and for match counts on retained lists use  $L_{\pi} \leq C_n^2$ . Multiplication by the  $Q_n$  patterns gives (4.2).

The coarse fixed approximations in pattern and acceptance tests define the lists themselves; they need not be refined later. The complex contributions require greater accuracy. On every nonaborted history there are only  $2^{O(n)} \operatorname{poly}(|\mathcal{T}|)$  of them, each formed from at most n+1 factors of modulus at most two. The rational weights in (4.18) and (4.19) have O(n)-bit numerators and denominators and magnitude at most  $2^{O(n)}$ . Section 6.2, under Complex evaluations and summation, implements precisely such sums by evaluating each phase to error  $2^{-2n^2}$  and rounding each contribution to  $n^2$ fractional bits on a common dyadic grid. Its total error here is  $2^{-n^2+O(n)} \operatorname{poly}(|\mathcal{T}|) = o(1)$ , hence less than 1/16 for sufficiently large n, with polynomial work per contribution.

The rational probabilities in the label choices, finite uniform draws, and phase evaluations admit bounded implementations on the specified word RAM; Section 6 gives these implementations and their coupling to the ideal draws. Their additional abort probability is o(1), and their cost is polynomial per operation just counted. The retained phases and block labels are ordinary writable data; the procedure requires no access to unstored randomness. The ideal error bound 1/16, the arithmetic error 1/16, and the vanishing probabilities of cap or sampling failure prove Theorem 4.1.

## <span id="page-16-0"></span>5 Extracting the modular aliases

The modular checksum includes subsets whose integer sum is not the target. This section lists precisely those unwanted subsets, so that their phase contributions can be subtracted. We use multiple representations of a subset by two masks on a small common block, together with modular filtering. This representation method and the distinction between many and few distinct subset sums have precedents in [9, 1, 14]. The additional feature here is an exclusion rule: pairs with the exact target weight are skipped without being visited, even when their masks overlap. That rule is what makes the number of visited pairs small.

Throughout this section, fix the transformed weights  $c_i$  and targets  $t_s$  from (2.1). Their bit lengths are  $O(b + \log n)$ . The low-deficiency condition (2.3) will be used only to prove coverage; the list and pair bounds hold without it. The algorithm does not test this condition. It is the case in which the preliminary exact procedure need not already decide the instance. For the present construction we impose the input-length guard

<span id="page-16-1"></span>
$$b \le 2^{.00001n}. (5.1)$$

The final algorithm uses an exact fallback when this guard fails.

Choose a prime P uniformly from  $[2^{\lfloor \eta n \rfloor}, 2^{1+\lfloor \eta n \rfloor})$ , where  $\eta = .51772$ , and put  $b_i = c_i \mod P \in \{0, \ldots, P-1\}$ . For a target  $t_s$ , define its set of aliases by

<span id="page-16-2"></span>
$$\mathcal{A}_s(P) = \left\{ I \subseteq [n] : \sum_{i \in I} c_i \equiv t_s \pmod{P}, \quad \sum_{i \in I} c_i \neq t_s \right\}. \tag{5.2}$$

<span id="page-16-3"></span>**Theorem 5.1** (Alias extraction). There is one randomized procedure with the following properties for all sufficiently large n. Its input consists of the transformed integers  $c_i = Ca_i + u_i$  and targets  $t_s = Ct + s$ ,  $0 \le s \le nN_0$ , of (2.1), with the input-length guard (5.1). It chooses P uniformly from  $\lfloor 2^{\lfloor \eta n \rfloor}, 2^{1+\lfloor \eta n \rfloor} \rfloor$  among the primes and returns either failure or P together with a deduplicated list of genuine aliases for each target. If  $\mathbb{E}_{|V|=\lfloor n/2\rfloor}d(V) \le .01004n$ , then, with probability 1-o(1) over P and the remaining random choices, it does not fail and its lists equal  $A_s(P)$  simultaneously for every s. The error bound is uniform over the transformed inputs satisfying these assumptions.

For every outcome of its random choices, the procedure stores and visits at most  $2^{\lceil \tau n \rceil}$  poly(n) records, where  $\tau = .48996$ , and takes  $2^{\tau n}$  poly(n + b + 2) elementary bit operations, apart from the implementation of exact uniform finite draws. Those draws admit the bounded implementations in Section 6.

We first construct the filtered lists and show why the exact-integer exclusion keeps their enumeration small. We then prove coverage: a random prime preserves the distinctions needed for many representations of each alias, and the smaller-modulus filter retains one of them with sufficient probability.

## **5.1 Representations and filtered lists**

Set

$$m = 2\left[\frac{.0567n}{2}\right], \qquad \gamma = .48925.$$
 (5.3)

Thus *m* is even. All arguments below concern sufficiently large *n*, so *m >* 0 and 17*m/*2 ≤ ⌊*n/*2⌋. Write *h*(*x*) = −*x* log *x* − (1 − *x*)log(1 − *x*) for binary entropy, with *h*(0) = *h*(1) = 0. The numerical bounds *h*(*.*0567) + *.*0567 *< .*40 and *h*(1*/*4) *< .*81128 used below follow, for example, from the logarithm series [\(A.5\)](#page-29-0), after scaling its argument into [1*,* 2].

Every alias *I* of *t<sup>s</sup>* has a carry *q* ∈ {0*, . . . , n*} such that

<span id="page-17-1"></span>
$$\sum_{i \in I} b_i = T_{s,q}, \qquad T_{s,q} = (t_s \bmod P) + qP.$$
 (5.4)

For each *s* and every *q* = 0*, . . . , n*, perform *n* <sup>10</sup> independent trials, conditional on *P* and the transformed input. A trial chooses a uniform *m*-element set *M* ⊆ [*n*] and an independent uniform subset *F* ⊆ [*n*]. These two draws have the same law for every *P* and use randomness independent of it. The block *M* supplies multiple representations: selected positions in it will be split between two masks. For any fixed subset *I*, the flipped set *J* = *I* △ *F* selects exactly half of this block with inverse-polynomial probability, independently of the original cardinality of *I*. Introduce signed weights and translated targets

$$b_i^F = (-1)^{\mathbf{1}_{i \in F}} b_i, \quad T^F = T_{s,q} - \sum_{i \in F} b_i,$$

$$c_i^F = (-1)^{\mathbf{1}_{i \in F}} c_i, \quad t_s^F = t_s - \sum_{i \in F} c_i.$$
(5.5)

*.*

For every subset *I*, these definitions give

$$\sum_{i \in J} b_i^F = \sum_{i \in I} b_i - \sum_{i \in F} b_i, \qquad \sum_{i \in J} c_i^F = \sum_{i \in I} c_i - \sum_{i \in F} c_i$$

Thus flipping is a bijection, not a relaxation of the subset problem.

Within the trial, consider every *k* = 0*, . . . , m/*2. Partition the positions outside *M* into ordinary left and right sets *L, R*, of sizes *l, r*, where *l* + *r* = *n* − *m*. Choose *l* so that

<span id="page-17-0"></span>
$$N_L = 2^l \binom{m}{k}, \qquad N_R = 2^r \binom{m}{m/2 - k} \tag{5.6}$$

are within a factor of two. Such a choice follows by rounding

$$l = \frac{n - m + \log \binom{m}{m/2 - k} - \log \binom{m}{k}}{2}$$

to the nearest integer. The unrounded value lies between (*n* − 2*m*)*/*2 and *n/*2, so the required partition exists. The choice can be made by exact comparisons of integers, without logarithmic arithmetic. For definiteness, take the first *l* positions of [*n*] \ *M* as *L*.

A left record is a pair (*A, X*) with *A* ⊆ *L*, *X* ⊆ *M*, |*X*| = *k*; a right record is a pair (*B, Y* ) with *B* ⊆ *R*, *Y* ⊆ *M*, |*Y* | = *m/*2 − *k*. Each record stores both its signed reduced weight, obtained using *b F i* , and its signed unreduced weight, obtained using *c F i* . At this point *X* and *Y* need not be disjoint. If they are disjoint, their union with *A, B* represents a subset with exactly *m/*2 selected positions in *M*.

For this *k*, independently draw a prime

$$P' \in [2^{\lfloor \gamma m \rfloor}, 2^{1 + \lfloor \gamma m \rfloor})$$

uniformly and then draw a uniform residue *j* ′ mod *P* ′ . Keep left records whose signed reduced weight is *j* ′ mod *P* ′ , and right records whose signed reduced weight is *T <sup>F</sup>* − *j* ′ mod *P* ′ . Only these filtered records are formed explicitly.

To generate a filtered list, split its ordinary coordinate set into two parts as evenly as possible. Enumerate subsets of one part together with all its permitted masks in *M*, and enumerate subsets of the other part. Sorting these two lists by their weights modulo *P* ′ permits their matching pairs to be emitted in time polynomial in *n* + *b* + 2 times the sum of their lengths and the number of emitted records. Indeed, for each entry in one list, a binary search finds the interval of complementary residues in the other, after which only output records are visited. The setup work for both sides is at most

<span id="page-18-1"></span>
$$poly(n+b+2)2^{m+\lceil \max(l,r)/2 \rceil} \le poly(n+b+2)2^{3067n+O(1)}.$$
(5.7)

Here max(*l, r*) ≤ *n/*2 + *O*(1) follows from the balancing rule.

**The exact-integer exclusion.** From the filtered lists, enumerate only pairs whose signed reduced weights add to *T <sup>F</sup>* as integers and whose signed unreduced weights do *not* add to *t F <sup>s</sup>* as integers. Both sums count mask positions with their multiplicities, including a position selected by both masks. The excluded pairs need not be generated: group the right records by signed reduced weight, and within each group sort by signed unreduced weight. For a left record, locate the group with the required reduced weight. The forbidden unreduced equality is a single contiguous interval inside that group. Two binary searches locate its endpoints, and the algorithm visits only records outside that interval.

For each visited pair, test whether *X* ∩ *Y* = ∅. If so, undo the flip on *A* ∪ *B* ∪ *X* ∪ *Y* , check [\(5.2\)](#page-16-2) directly, and save the resulting alias for target *s*. Deduplicate the saved subsets separately for each *s*. In particular, every saved record is a genuine alias, whether or not the procedure eventually finds all aliases.

## **5.2 Why the visited lists and pairs are small**

The next estimates concern the uncapped construction. They hold without the low-deficiency assumption and average over the original random choice of *P*. In particular, we do not restrict *P* to primes for which the later coverage argument succeeds.

Conditional on all choices except *j* ′ , any fixed left or right record survives with probability 1*/P*′ . Balancing [\(5.6\)](#page-17-0), the entropy bound for binomial coefficients, and concavity of *h* give

<span id="page-18-0"></span>
$$\log \mathbb{E}[\text{one filtered list length}] \le \frac{n-m}{2} + \frac{m}{2} \left( h(k/m) + h(1/2 - k/m) \right) - \gamma m + O(1)$$

$$\le \frac{n}{2} + \left( h(1/4) - \frac{1}{2} - \gamma \right) m + O(1) < .48992n$$
(5.8)

for sufficiently large *n*. The last inequality uses *h*(1*/*4) *< .*81128; the coefficient obtained from this upper bound is *.*489909101.

To bound visited pairs, fix *s, q, k*, the block *M*, the flip *F*, and two *raw* records. The indices *s, q, k* range over predetermined integers; in particular *q* is fixed while *P* is averaged. These records and their ordinary-coordinate partition can be fixed independently of *P*. Let *µ<sup>i</sup>* ∈ {0*,* 1*,* 2} be their combined multiplicity at position *i*, and define

$$D = \sum_{i} (-1)^{\mathbf{1}_{i \in F}} \mu_{i} c_{i} - t_{s} + \sum_{i \in F} c_{i}.$$
(5.9)

This is a fixed integer independent of *P*; in particular neither the reduced weights nor the carry target occurs in its definition. The exact-integer exclusion requires *D* ̸= 0. The reduced-weight equality implies *P* | *D*, because *Ts,q* ≡ *t<sup>s</sup>* (mod *P*) and *b<sup>i</sup>* ≡ *c<sup>i</sup>* (mod *P*). The integer *D* has *O*(*b* + log *n*) bits, even when masks overlap. Lemma [2.5](#page-6-3) therefore gives

<span id="page-19-0"></span>
$$\Pr_{P}[\text{both integer tests hold}] \le \text{poly}(n)(b + \log n)2^{-\eta n}. \tag{5.10}$$

For *D* = 0 the pair is always excluded, so its contribution is zero.

Conditional on *P, P*′ *, M, F* and the raw records, the smaller-modulus filters can both hold for at most one value of *j* ′ . Their probability is therefore at most 1*/P*′ ≤ 2 <sup>1</sup>−*γm*, regardless of whether the reduced-weight equality holds. Combining this bound with [\(5.10\)](#page-19-0) and summing over the *NLN<sup>R</sup>* raw pairs yields

$$\mathbb{E}[\text{visited pair count}] \leq \text{poly}(n)(b + \log n)2^{n + (2h(1/4) - 1 - \gamma)m - \eta n}$$

$$< 2^{.48988n}$$

$$(5.11)$$

uniformly under [\(5.1\)](#page-16-1), for sufficiently large *n*. Indeed, using *h*(1*/*4) *< .*81128 and the guard, the coefficient of *n* before polynomial factors is at most *.*489848677.

This is the reason to exclude exact equalities before testing mask disjointness. If exact equalities for overlapping pairs were visited, they could have *D* = 0 and would not satisfy the nonzero-divisor estimate. The sorted-interval exclusion avoids their cost entirely.

Cap each filtered list and each visited-pair count at

<span id="page-19-1"></span>
$$C_{\text{alias}} = 2^{\lceil \tau n \rceil}. (5.12)$$

The procedure returns failure before emitting a record that would exceed a cap. There are only polynomially many choices of *s, q*, trial, and *k*. Markov's inequality and [\(5.8\)](#page-18-0)–[\(5.11\)](#page-19-1) show that a cap is exceeded with probability *o*(1), uniformly over guarded inputs. On every execution, including one that fails, list generation, interval searches, mask checks, storage, and deduplication take at most 2 *τn* poly(*n* + *b* + 2) bit operations, by [\(5.7\)](#page-18-1) and the caps.

## **5.3 Why every alias is recovered**

It remains to prove that the constructed representations cover every alias. The low-deficiency condition will provide many distinct mask weights on a randomly selected block. We first show that, with high probability, reduction modulo *P* preserves all distinctions of this kind.

<span id="page-19-2"></span>**Lemma 5.2** (Sparse distinctions)**.** *With probability* 1 − *o*(1) *over P, the following implication holds simultaneously for every v* ∈ {−1*,* 0*,* 1} *<sup>n</sup> with at most m nonzero coordinates:*

$$\sum_{i} v_i c_i \neq 0 \quad \Longrightarrow \quad \sum_{i} v_i c_i \not\equiv 0 \pmod{P}. \tag{5.13}$$

*The error is uniform under* [\(5.1\)](#page-16-1)*.*

*Proof.* There are at most

$$\sum_{j=0}^{m} \binom{n}{j} 2^{j} \le 2^{(h(.0567) + .0567)n + O(\log n)} < 2^{.40n}$$

such vectors for sufficiently large n. Every nonzero integer  $\sum_i v_i c_i$  has  $O(b + \log n)$  bits. Lemma 2.5 therefore bounds the probability that P divides any one of them by  $\operatorname{poly}(n)(b + \log n)2^{-\eta n}$ . A union bound, followed by (5.1), gives a total error at most  $\operatorname{poly}(n)2^{-(\eta - .40 - .00001)n} = o(1)$ .

In particular, fix any block of at most m positions and any assignment of signs on that block. Distinct integer subset sums of the signed  $c_i$  remain distinct modulo P on the event of Lemma 5.2. Differences of two such sums have coefficients in  $\{-1,0,1\}$  on that block. Consequently they also give distinct *integer* subset sums of the corresponding signed  $b_i$ . The event covers all blocks and all sign assignments at once, including those chosen by the random trials.

Assume now the low-deficiency condition (2.3), and fix a prime satisfying Lemma 5.2. We continue in the uncapped experiment. Fix a target s and an alias  $I \in \mathcal{A}_s(P)$ , and use its carry q in (5.4). The constants in the following probability bounds do not depend on I, s, or the chosen prime.

A block with many distinct sums. In one trial,  $J = I \triangle F$  is a uniform subset of [n] independent of M. Hence

<span id="page-20-1"></span>
$$\Pr[|J \cap M| = m/2] = 2^{-m} \binom{m}{m/2} \ge \frac{1}{m+1}.$$
 (5.14)

Conditional on this event,  $S = J \cap M$  is uniform among the m/2-element subsets of [n]. To bound its expected deficiency, take a uniform  $\lfloor n/2 \rfloor$ -element set and partition it uniformly into 17 disjoint sets of size m/2 and a remainder. Each of the 17 sets has the same marginal law as S. Superadditivity and nonnegativity of deficiency, from Lemma 2.2, therefore imply

$$17\mathbb{E}d(S) \le \mathbb{E}_{|V|=|n/2|}d(V) \le .01004n.$$

Markov's inequality now gives, for all sufficiently large n,

<span id="page-20-2"></span>
$$\Pr[d(S) \le .0106m \mid |J \cap M| = m/2] \ge 1 - \frac{.01004n}{17(.0106)m} > .005.$$
 (5.15)

The limiting lower bound is greater than .017.

On this event the  $c_i$  on S have at least  $2^{(.5-.0106)m} = 2^{.4894m}$  distinct subset sums. For every realized S, F, changing signs translates their support:

$$\left\{ \sum_{i \in X} c_i^F : X \subseteq S \right\} = \left\{ \sum_{i \in X} c_i : X \subseteq S \right\} - \sum_{i \in F \cap S} c_i.$$

The same number of distinctions survives for signed reduced integer weights, by the fixed prime's sparse-distinction property. Partitioning these subsets by cardinality, there is a  $k \in \{0, ..., m/2\}$  whose masks give at least

<span id="page-20-0"></span>
$$B \ge \frac{2^{.4894m}}{m+1} \tag{5.16}$$

distinct signed reduced weights.

For this k, fix the corresponding ordinary partition L, R and combine each such mask  $X \subseteq S$  with  $J \cap L$ . The resulting left records still have B distinct weights. Every one has the complementary right record  $(J \cap R, S \setminus X)$ ; their masks have the prescribed sizes and are disjoint. Thus the representations all give the same flipped alias J. It remains to show that the independent smaller modulus preserves enough of these choices to hit a random filter residue.

A random smaller modulus hits a representation. Let  $w_1, \ldots, w_B$  be the distinct signed reduced weights just obtained. They lie in [-nP, nP], so every nonzero difference has O(n) bits. The choice of k and these weights depends only on P, M, F, I, not on the independent P', j' used for that layer. For a fixed P', let

$$z_a = |\{j : w_j \equiv a \pmod{P'}\}|, \qquad a \in \mathbb{Z}/P'\mathbb{Z}.$$

Applying Lemma 2.5 to each nonzero difference gives

$$\mathbb{E}_{P'} \sum_{a} z_a^2 \le B + K_0 n^2 B^2 2^{-\gamma m} \tag{5.17}$$

for an absolute constant  $K_0$  and sufficiently large n. Since .4894 >  $\gamma = .48925$ , (5.16) implies  $B \ge 2^{\gamma m}$  for sufficiently large n. The first term can therefore be absorbed into the second by increasing  $K_0$ . With probability at least 1/2 over P', Markov's inequality gives

$$\sum_{a} z_a^2 \le 2K_0 n^2 B^2 2^{-\gamma m}.$$

On this event, Cauchy-Schwarz shows that the number of occupied residues is at least

$$\frac{(\sum_a z_a)^2}{\sum_a z_a^2} \ge \frac{2^{\gamma m}}{2K_0 n^2}.$$

As  $P' < 2^{1+\gamma m}$ , a uniform j' hits one of these residues with probability at least  $1/(4K_0n^2)$ .

Whenever this happens, the corresponding left record survives, and its complementary right record survives because their integer reduced weights sum to  $T^F$ . Their unreduced weights sum to  $\sum_{i \in I} c_i - \sum_{i \in F} c_i \neq t_s^F$ , since I is an alias. Thus this pair is not excluded, is visited, passes the disjointness test, and saves I.

Combining (5.14), (5.15), and the smaller-modulus probability, a single trial recovers I with probability at least

$$\frac{.005}{m+1} \cdot \frac{1}{2} \cdot \frac{1}{4K_0n^2} \ge n^{-4}$$

for sufficiently large n. The useful layer may depend on the alias and on the trial: every layer is tried, with independent smaller-modulus randomness, so no choice of that layer is required by the algorithm.

Simultaneous coverage and the caps. Conditional on P and the transformed input, the  $n^{10}$  trials for the fixed s,q are independent. The probability of missing I in all of them is at most  $(1-n^{-4})^{n^{10}} \leq e^{-n^6}$ . There are at most  $(nN_0+1)2^n$  target–subset pairs. A union bound therefore shows that all aliases are recovered with conditional probability 1-o(1). This assertion holds for every prime satisfying Lemma 5.2.

Finally couple the capped procedure to this uncapped experiment, using the same random choices until a cap is exceeded. The probability of such an exceedance is o(1) by the unconditional size estimates. We do not condition those estimates on a favorable prime or on successful coverage. Adding the sparse-distinction, coverage, and cap failure probabilities proves the simultaneous conclusion of Theorem 5.1. Its every-execution operation bound was proved above; bounded implementations of the finite draws add only the stated implementation overhead and a further uniformly vanishing failure probability.

## <span id="page-22-0"></span>6 The algorithm and its finite implementation

We now combine the two modular procedures. Their roles are complementary: the checksum counts every subset in a modular bin, whereas the extraction procedure identifies exactly the terms that do not belong to the integer bin. We first describe the resulting decision rule, then supply the finite arithmetic and bounded sampling needed to prove Theorem 1.1 in the stated machine model.

### 6.1 Subtracting aliases

Choose a fixed sufficiently large integer  $n_*$ , whose requirements will be specified below. If  $n < n_*$  or the bit-length guard (5.1) fails, use exact meet-in-the-middle on the original instance. Otherwise choose the tie weights and form  $c_i, t_s$  as in (2.1). Run the preliminary procedure of Proposition 2.4. Return its answer if it decides the instance; its outcome Continue means only that we proceed to the following steps.

Run the alias procedure of Theorem 5.1 to choose the large prime P and obtain its alias lists. Write  $\mathcal{A}_s$  for its deduplicated set of aliases for target  $t_s$ . Every retained subset is checked using the original transformed integers, so even on an unsuccessful extraction run the set  $\mathcal{A}_s$  contains only genuine aliases. On a successful run it contains all of them. Next draw and retain the phases  $\phi_1, \ldots, \phi_n$  used in Theorem 4.1, and compute its estimates  $\hat{V}_{t_s \mod P}$  for all target residues. Repeated residues can share an estimate. For each s, form the finite-precision quantity

<span id="page-22-2"></span>
$$\widehat{B}_s = \widehat{V}_{t_s \bmod P} - \sum_{I \in \mathcal{A}_s} e_P \left( \sum_{i \in I} \phi_i \right). \tag{6.1}$$

Each phase in this subtraction is evaluated from the retained integer residues  $\phi_i$ ; it is not resampled. Deduplication is by the binary subset itself, separately for each s, not by its sum or phase.

Output YES if  $|B_s| \ge 1/2$  for some s, and No otherwise. Since the computed real and imaginary parts are dyadic rationals, this test is implemented exactly by comparing the sum of their squares with 1/4. Any failure declared by a capped main procedure or a main-procedure random sampler results in No. This convention does not apply to the preliminary outcome CONTINUE.

The cancellation behind this decision rule is exact before numerical rounding. When extraction is complete,

<span id="page-22-3"></span>
$$V_{t_s \bmod P} - \sum_{I \in \mathcal{A}_s} e_P \left( \sum_{i \in I} \phi_i \right) = B_s, \qquad B_s := \sum_{\substack{I \subseteq [n] \\ \sum_{i \in I} c_i = t_s}} e_P \left( \sum_{i \in I} \phi_i \right). \tag{6.2}$$

In particular, an empty exact bin has  $B_s = 0$ , and a bin containing one subset has  $|B_s| = 1$ , for every choice of phases. Thus isolation, rather than an anti-concentration estimate for a many-term sum, is what turns checksum estimation into a decision algorithm.

#### <span id="page-22-1"></span>6.2 Finite arithmetic and bounded sampling

The preceding sections describe finite combinatorial constructions, but their analyses use exact uniform draws and exact complex values. We now implement both without unbounded running times or real-arithmetic instructions. All constants below are fixed independently of the input and of the exponent c in the polynomial-bit convention.

**Integer data and implicit indices.** The input integers, transformed sums, targets, and signed record weights have *O*(*b* + log(*n* + 2)) bits. Masks have *n* bits, and the residues, digit indices, block-table indices, and their tuples have polynomially many bits in *n*. Arithmetic on these objects is performed with ordinary multiword integer algorithms. For example, shift-and-add multiplication and binary long division use a polynomial number of bit operations in their operand lengths, and each bit operation is simulated by a constant number of allowed word operations. Signs are stored separately.

There is one useful distinction between a stored list and its implicit Cartesian products. In a sampled checksum pattern let *E*hi *π , E*lo *<sup>π</sup>* be the numbers of emitted high and low entries; retain the notation *L<sup>π</sup>* for the number of matches. The entry caps imply on every execution, not only on the good event, that

<span id="page-23-0"></span>
$$L_{\pi} \le E_{\pi}^{\text{hi}} E_{\pi}^{\text{lo}} \le 2^{2\lceil (\tau + 20\epsilon)n \rceil}. \tag{6.3}$$

Thus the possibly much larger match set is counted and indexed with *O*(*n*)-bit integers. The group counts, prefix sums, and blockwise multiplicities in [\(4.15\)](#page-13-1) and [\(4.16\)](#page-13-2) therefore require only polynomial arithmetic per operation. Those constructions index matches without an array indexed by all matches or by all *P* residues.

The list generators in Sections [4](#page-9-3) and [5](#page-16-0) emit records one at a time and check their caps before the next write. The alias exclusion uses binary searches rather than a scan of the forbidden interval, as proved in Section [5.](#page-16-0) Merge sorting uses at most a constant multiple of the stored records as temporary storage, with polynomial arithmetic per comparison. The distinct-sum preliminary procedure can merge a list with its translate, discarding duplicates while emitting the next list; its temporary length is at most a constant multiple of the cap.

**Uniform draws with a deterministic time limit.** A fair bit is obtained, for example, from the low bit of a fresh random word. To draw uniformly from {0*, . . . , q* − 1}, draw ⌈log *q*⌉ independent bits and reject if their integer value is at least *q*; for *q* = 1 return zero without drawing. Each proposal is accepted with probability greater than 1*/*2. Stop with failure after *n* 3 rejected proposals. Before that failure this is exactly the usual uniform sampler, and the probability of failure at any given call is at most 2 −*n* 3 . This implements random indices, residues, and a rational Bernoulli probability *p/q* by testing a uniform index against *p*. Uniform subsets of prescribed size are obtained by the first positions of a permutation generated by successive uniform choices among the remaining positions. The independent flip bits need no rejection.

For a prime in [2*<sup>h</sup> ,* 2 *<sup>h</sup>*+1), draw uniform integers in this interval and test each for primality, stopping at the first prime. Try at most *n* 3 candidates. Conditional on a prime being found, it is uniform among the primes of the interval. The prime interval estimate used in Lemma [2.5](#page-6-3) gives an acceptance probability at least *c*0*/n* for a fixed *c*<sup>0</sup> *>* 0 at the two prime scales used here. Thus failure has probability at most exp(−*c*0*n* 2 ). An exact test suffices: divide successively by the integers from 2 through the integer square root of the candidate, with no divisor found if and only if it is prime. The integer square root is found by binary search. For the large prime this takes at most 2 *ηn/*2+*O*(1) poly(*n*) operations per candidate; the smaller prime tests are cheaper. The number of prime calls is polynomial in *n*.

Couple these samplers to ideal unlimited rejection samplers by using the same fresh bits until a cap is reached. There are at most 2 *<sup>O</sup>*(*n*) ordinary sampling calls on any capped execution and polynomially many prime calls. These upper bounds depend on *n* and the capped combinatorial loops, not on *b*; larger input integers increase the deterministic arithmetic cost per operation. The probability that the finite and ideal executions ever differ is therefore

<span id="page-23-1"></span>
$$2^{O(n)}2^{-n^3} + \text{poly}(n)\exp(-c_0n^2) = o(1).$$
(6.4)

The bound also holds for calls chosen adaptively, since each new call has the stated failure bound conditional on its preceding history. One-way randomness causes no difficulty: retain phases and block-table labels when the algorithm needs them again, and discard other random words after use. No earlier random bit is subsequently requested from an external source.

**Complex evaluations and summation.** The fixed-accuracy tests of Sections [3](#page-6-0) and [4](#page-9-3) use the same deterministic rational approximations at every occurrence. Their comparison results, including equality at a threshold, are therefore reproducible. They are distinct from the more accurate evaluations of the checksum itself.

For those evaluations, first reduce a phase exponent modulo *P*. Compute each resulting unit complex number to absolute error at most 2 −2*n* 2 , with dyadic real and imaginary parts. All of this is rational arithmetic of polynomial bit complexity. For completeness,

$$\frac{\pi}{4} = \arctan(1/2) + \arctan(1/3)$$

computes *π* by alternating power series whose remainders decrease geometrically. After the angle is reduced to [0*,* 2*π*], the sine and cosine Taylor series approximate it to *q* bits with *O*(*q*+1) terms: their remainders are bounded by 7 *<sup>r</sup>*+1*/*(*r* + 1)!, which is less than 2 −*q* for *r* a sufficiently large constant multiple of *q* + 1. Computing a few additional bits bounds the effect of the angle error and the final dyadic rounding. Exact rational evaluation of these truncated series uses polynomially many bits and operations; even multiplying all the *O*(*n*) dyadic factors without intermediate rounding remains within a polynomial bit bound.

To make the error accounting explicit, put *δ* = 2−2*<sup>n</sup>* 2 . The checksum term has *n* factors of modulus at most 2 and one leading unit phase. Approximating each to error *δ* and telescoping the product gives error at most (*n* + 1)*δ*(2 + *δ*) *<sup>n</sup>* = 2−2*<sup>n</sup>* <sup>2</sup>+*O*(*n*) . The exact rational weights in the estimator, including *Lπ/*(*P µπ*(*k*)), have numerator and denominator of *O*(*n*) bits on every execution that reaches this calculation, by [\(6.3\)](#page-23-0); sampled matches always have positive multiplicity. Their magnitudes are at most 2 *O*(*n*) . The number of evaluated terms and all absolute sum bounds are also 2 *O*(*n*) , uniformly over the capped histories.

Round each weighted contribution to a common dyadic grid with *n* 2 fractional bits before adding it. This avoids multiplying unrelated denominators during summation. Exact addition of the resulting dyadics requires only *n* <sup>2</sup> + *O*(*n*) bits, and the total evaluation and rounding error is at most

<span id="page-24-0"></span>
$$2^{-n^2 + O(n)} = o(1). (6.5)$$

Division by the power-of-two sample count *N* preserves the dyadic representation and adds only *O*(*n*) fractional bits. Choose *n*<sup>∗</sup> so that the error in [\(6.5\)](#page-24-0) is at most the 1*/*16 arithmetic allowance already included in the 1*/*8 error bound of Theorem [4.1.](#page-9-0) The same construction applies to the direct alias sums in [\(6.1\)](#page-22-2). Only polynomially many capped lists can contribute retained aliases, so their total number is 2 *O*(*n*) even on an unsuccessful extraction run. Deduplication can only decrease this number. Increase *n*<sup>∗</sup> so that the extra error in each direct alias sum is at most 1*/*16. Together with the 1*/*8 checksum accuracy of Theorem [4.1,](#page-9-0) this leaves

<span id="page-24-1"></span>
$$\max_{s} |\widehat{B}_s - B_s| < \frac{1}{4} \tag{6.6}$$

whenever extraction and checksum estimation succeed.

#### 6.3 Correctness and the uniform running-time bound

Proof of Theorem 1.1. First consider an input above the fixed cutoff that satisfies (5.1). Fix any outcome of the tie weights, and hence all the integers  $c_i, t_s$ . The proof divides according to the expectation of the deficiency on a uniform half; the algorithm never evaluates this expectation.

If  $\mathbb{E}d(V) > 0.01004n$ , Proposition 2.4 returns an exact decision except with probability o(1). If instead (2.3) holds, Theorem 5.1 gives complete alias extraction with probability 1 - o(1). Conditional on each fixed P and transformed instance, Theorem 4.1 supplies all checksum estimates with probability 1 - o(1), uniformly in those data. The additional sampling loss is o(1) by (6.4). These statements do not condition on the preliminary outcome Continue. Equivalently, draw the independent main-procedure randomness even when the preliminary procedure decides and would not use it. On the event that the main procedure is successful, every preliminary continuation is safe, whereas an earlier exact answer is already correct. This establishes the required composition without changing the probability laws in either component theorem. Thus, for each fixed choice of tie weights, except with probability o(1) the algorithm either returns the preliminary exact answer or uses complete aliases and accurate checksums in its final decision.

For a No instance every transformed exact bin is empty, by Lemma 2.1. On the event just described, if the preliminary procedure has not already answered, then (6.6) forces every test to return No. For a YES instance, isolation fails with probability at most 1/12. When it succeeds, some transformed exact bin contains one subset. Equations (6.2) and (6.6) give  $|\hat{B}_s| > 3/4$  for that bin, and the algorithm returns YES. All the preceding o(1) bounds are uniform over the guarded inputs and over the fixed tie weights. Choose the single constant  $n_*$  sufficiently large that their total contribution is at most 1/12. The success probability is then at least 1 - 1/12 - 1/12 = 5/6, and in particular at least 2/3. This cutoff is effective and independent of b and c. The fixed filtering functions have explicit derivative bounds and positive lower bounds for their denominators, so the finite-circle approximation has an effective Riemann-sum error bound. The remaining requirements use the displayed tail estimates, positive exponent gaps, and the explicit prime density bound of Lemma 2.5. Taking a larger fixed integer meets all of them simultaneously.

We next bound work on every random execution, including executions that abort. The preliminary list cap has exponent 0.489985. The alias lists and enumerated pairs have exponent  $\tau = 0.48996$ , with polynomially many repetitions. The checksum bound is

$$2^{(\tau+20\epsilon)n+O(\sqrt{n})} \operatorname{poly}(n).$$

The term  $O(\sqrt{n})$  includes the number of patterns, block-table work, and direct multiplicity computations. Bounded rejection sampling and finite arithmetic multiply these costs by a fixed polynomial in n+b+2. Trial division has exponent at most  $\eta/2=0.25886$  and polynomially many calls, so it is smaller. Since  $\tau+20\epsilon=0.4899602<0.489995$  and 0.489985<0.489995, increasing the fixed cutoff once more gives fixed constants  $K_0, K$  such that the total work is at most

<span id="page-25-0"></span>
$$K_0 2^{0.489995n} (n+b+2)^K (6.7)$$

on every guarded execution. Input reads, generation of the fixed approximation meshes, sorting, storage writes, and all random draws are included. In particular, no tables depending on n are supplied to the program in advance.

This operation bound also proves addressability without treating a multiword integer as a unit-cost value. Allocate a new word only when it is written; the number of allocated words cannot exceed (6.7). Its logarithm is at most

$$0.489995n + K \log(n + b + 2) + O(1).$$

For sufficiently large *n*, uniformly for every *b* ≥ 1, the last two terms are at most *n* + *b* + 2, because log *x/x* → 0 uniformly for *x* ≥ *n*+ 3. The resulting bound is smaller than *w* = ⌈4(*n*+*b*+log(*n*+ 2))⌉. Every memory address therefore fits in a word. A polynomial-bit arithmetic operand is stored as as many words as necessary, and all operations on those words have already been charged.

It remains to explain the fallback and the quantifiers. The program can find *b* by scanning the input and counting the bits of its largest integer using shifts, at polynomial cost in *n* + *b* + 2. The guard is an integer comparison: *b* <sup>100000</sup> ≤ 2 *n* is equivalent to [\(5.1\)](#page-16-1). The cutoff is tested first, and a comparison with this fixed integer may be implemented in finite control. On a failed guard or below *n*∗, divide the input into two halves, enumerate all their subset sums, sort one list, and search for a complementary sum for each element of the other. This includes the empty subsets, is exact on every input, and uses 2 *n/*<sup>2</sup> poly(*n* + *b* + 2) operations. Each original subset sum has at most *b* + ⌈log(*n* + 1)⌉ bits, so it fits in a word. The two lists, their sorting buffers, and their indices need only *O*(2⌈*n/*2⌉ ) one-word records; a direct mergesort implementation fits the specified address space for every *n* ≥ 2. No high-precision complex arithmetic is used in this fallback. For *n* ≥ *n*∗, the polynomial storage used by the guard itself fits by the same log(*n* + *b* + 2) = *o*(*n* + *b*) bound as above. Thus the program terminates and is correct on inputs outside the asymptotic guarded range as well.

Finally fix any positive integer *c*. For all sufficiently large *n*, every *b* ≤ *n c* satisfies the guard and *n* ≥ *n*∗. Substituting this inequality in [\(6.7\)](#page-25-0) gives

$$K_0 2^{0.489995n} (n + n^c + 2)^K = O_c(2^{0.49n}),$$

because the fixed positive gap 0*.*49 − 0*.*489995 = 0*.*000005 absorbs every fixed polynomial. The constants in this final comparison may depend on *c*, but the program, its cutoffs, its numerical coefficients, and all its sampling rules do not. This is exactly the uniform polynomial-bit quantification of Theorem [1.1.](#page-1-0)

# <span id="page-26-0"></span>**A An elementary certificate for the filtering moments**

This appendix proves Proposition [3.1.](#page-8-1) There are three errors to control. Rational interval arithmetic encloses the values computed on a 64-point grid. The inner quadrature error compares those values with the true score functions at the grid points. The outer quadrature error then compares the average of the true node integrands with their circle integrals. We treat these errors in that order, after reducing the scores to two convolutions. All integrals are normalized circle integrals, and all decimal constants denote the indicated exact rationals.

## **A.1 Reducing the scores to two convolutions**

<span id="page-26-1"></span>Use the continuous functions of Section [3.](#page-6-0) Define

$$\mathcal{P}(x) = \int F(x+w)G(w) dw,$$

$$\mathcal{Y}(x) = \int F(x+w)G(w)(r(x+w)+s(w)) dw,$$

$$L(x) = \log Q(x), \qquad B(x) = \frac{\mathcal{Y}(x)}{\mathcal{P}(x)} - \log(Z_f Z_g),$$

$$Z_{f,\kappa} = \int F^{\kappa}, \qquad Z_{g,\kappa} = \int G^{\kappa},$$

$$H = \log Z_{f,\kappa} + \log Z_{g,\kappa} - \kappa \log(Z_f Z_g).$$
(A.1)

Here  $Q = \mathcal{P}/(Z_f Z_q)$ , and direct substitution in the score definitions gives

<span id="page-27-0"></span>
$$D = B - L,$$
  $u = L + (\kappa - 1)B - H,$   $v = (2 - \kappa)B - 2L + H.$  (A.2)

Indeed, B is the  $K_x$ -mean of  $\log(f(x+\cdot)g)$ , whereas  $A+E=\kappa B-H$ . These identities reduce the computation to the two convolutions in (A.1).

Write  $x_j = 2\pi j/64$  and  $T_{64}(h) = 64^{-1} \sum_{j=0}^{63} h(x_j)$ . A hat means that each integral defining a quantity has been replaced by  $T_{64}$ ; nonlinear operations are performed after these replacements. In particular

$$\widehat{\mathcal{P}}_j = \frac{1}{64} \sum_{i=0}^{63} F(x_{i+j}) G(x_i), \quad \widehat{\mathcal{Y}}_j = \frac{1}{64} \sum_{i=0}^{63} F(x_{i+j}) G(x_i) (r(x_{i+j}) + s(x_i)),$$

where indices are taken modulo 64. Let  $\hat{X}_j$  and  $\hat{X}'_j$  be the values of the first and second integrands in (3.6), respectively, obtained from  $\hat{L}, \hat{B}, \hat{H}$  using (A.2).

#### A.2 Finite arithmetic certificate

Put  $\beta = 0.19$ , and let  $r_{\beta}, s_{\beta}$  be obtained from r, s by multiplying their jth cosine coefficients by  $\cosh(\beta j)$ . The following enclosures will suffice. In the first four rows the error is at most  $5 \cdot 10^{-7}$ , and in the last two it is at most  $5 \cdot 10^{-6}$ .

| Quantity                                                                          | Center of enclosure |  |  |
|-----------------------------------------------------------------------------------|---------------------|--|--|
| $\widehat{Z}_f$ $\widehat{Z}_g$ $\widehat{Z}_{f,\kappa}$ $\widehat{Z}_{g,\kappa}$ | 1.1963625           |  |  |
| $\widehat{Z}_g$                                                                   | 1.2877407           |  |  |
| $\widehat{Z}_{f,\kappa}$                                                          | 1.2110790           |  |  |
| $\widehat{Z}_{g,\kappa}$                                                          | 1.3038111           |  |  |
| $T_{64}(2^{2r_{\beta}})$                                                          | 2.4901514           |  |  |
| $T_{64}(2^{2s_{\beta}})$                                                          | 2.2607200           |  |  |

Table 1 gives the remaining node enclosures. The errors in its four numerical columns are at most  $4 \cdot 10^{-6}$ ,  $2 \cdot 10^{-5}$ , 0.0004, and 0.0004, respectively. All columns are invariant under  $j \mapsto 64 - j$ . Consequently, averaging the last two columns with weight one at j = 0, 32 and weight two otherwise, including their stated errors, gives

$$\frac{1}{64} \sum_{j=0}^{63} \hat{X}_j < 1.4295, \qquad \frac{1}{64} \sum_{j=0}^{63} \hat{X}'_j < 1.4295. \tag{A.3}$$

We specify elementary rational operations that reproduce these enclosures. The numbers  $\cos x_j$ , for  $0 \le j \le 16$ , lie within  $3 \cdot 10^{-10}$  of the following values, in order:

```
\begin{array}{cccccccccccccccccccccccccccccccccccc
```

For example, these intervals follow by using the cosine series through degree 24, with remainder at most  $|t|^{26}/26!$ , and

$$3.1415926535897 < \pi < 3.1415926535899.$$

| j  | Pˆ︁j      | Yˆ︁j      | Xˆ︁j    | Xˆ︁′<br>j |
|----|-----------|-----------|---------|-----------|
| 0  | 1.7255739 | 2.3814527 | 1.71479 | 1.72487   |
| 1  | 1.7267975 | 2.3812891 | 1.70072 | 1.70914   |
| 2  | 1.7298232 | 2.3798409 | 1.66451 | 1.66858   |
| 3  | 1.7329951 | 2.3749116 | 1.62068 | 1.61932   |
| 4  | 1.7343372 | 2.3645517 | 1.58491 | 1.57884   |
| 5  | 1.7323079 | 2.3482031 | 1.56813 | 1.55943   |
| 6  | 1.7263040 | 2.3267607 | 1.57405 | 1.56556   |
| 7  | 1.7167948 | 2.3018438 | 1.59915 | 1.59372   |
| 8  | 1.7051334 | 2.2751159 | 1.63351 | 1.63323   |
| 9  | 1.6931319 | 2.2480097 | 1.66273 | 1.66812   |
| 10 | 1.6824618 | 2.2214392 | 1.67219 | 1.68188   |
| 11 | 1.6740048 | 2.1950779 | 1.65371 | 1.66486   |
| 12 | 1.6673951 | 2.1665832 | 1.61070 | 1.62013   |
| 13 | 1.6610380 | 2.1317550 | 1.55729 | 1.56268   |
| 14 | 1.6527012 | 2.0862092 | 1.51133 | 1.51181   |
| 15 | 1.6404589 | 2.0278888 | 1.48634 | 1.48247   |
| 16 | 1.6235129 | 1.9586974 | 1.48675 | 1.48020   |
| 17 | 1.6024686 | 1.8838599 | 1.50690 | 1.50018   |
| 18 | 1.5789685 | 1.8092831 | 1.53309 | 1.52883   |
| 19 | 1.5549462 | 1.7387429 | 1.54784 | 1.54794   |
| 20 | 1.5318669 | 1.6725904 | 1.53630 | 1.54099   |
| 21 | 1.5101580 | 1.6080342 | 1.49268 | 1.50055   |
| 22 | 1.4888661 | 1.5397614 | 1.42405 | 1.43289   |
| 23 | 1.4655935 | 1.4601151 | 1.34881 | 1.35678   |
| 24 | 1.4368999 | 1.3596108 | 1.29024 | 1.29629   |
| 25 | 1.3993369 | 1.2292982 | 1.26827 | 1.27187   |
| 26 | 1.3509552 | 1.0651814 | 1.29131 | 1.29177   |
| 27 | 1.2926991 | 0.8725981 | 1.34397 | 1.33998   |
| 28 | 1.2289553 | 0.6674810 | 1.36465 | 1.35461   |
| 29 | 1.1668804 | 0.4731120 | 1.23032 | 1.21474   |
| 30 | 1.1147571 | 0.3140122 | 0.82842 | 0.81341   |
| 31 | 1.0800632 | 0.2102374 | 0.27604 | 0.26987   |
| 32 | 1.0678994 | 0.1742636 | 0       | 0         |

<span id="page-28-0"></span>Table 1: Node enclosures for the filtering certificate. The allowed absolute errors are 4 · 10−<sup>6</sup> , 2 · 10−<sup>5</sup> , 0*.*0004, and 0*.*0004, respectively. Symmetry supplies the nodes 33*, . . . ,* 63.

The latter enclosure follows from  $\pi/4 = \arctan(1/2) + \arctan(1/3)$  and the alternating arctangent series through degree 159. Reflection and a half-turn give the remaining cosine intervals. Taking the dot products with the coefficients in (3.5), with indices reduced modulo 64, gives rational intervals for every  $r(x_j)$ ,  $s(x_j)$ .

For all the exponential evaluations one may use

<span id="page-29-3"></span>
$$\exp(t) \in \sum_{i=0}^{45} \frac{t^i}{i!} + \left[ -R_{\exp}(t), R_{\exp}(t) \right], \qquad R_{\exp}(t) = \frac{|t|^{46}}{46! (1 - |t|/47)}. \tag{A.4}$$

All arguments needed for the finite tables have  $|t| \le 8$ . For logarithms put d = (y-1)/(y+1) and use

<span id="page-29-0"></span>
$$\ln y \in 2\sum_{i=0}^{15} \frac{d^{2i+1}}{2i+1} + \left[ -R_{\log}(y), R_{\log}(y) \right], \qquad R_{\log}(y) = \frac{2|d|^{33}}{33(1-d^2)}. \tag{A.5}$$

These follow by bounding the remaining absolutely convergent tails; in particular they give  $0.693147180559 < \ln 2 < 0.693147180561$ . Compute powers of two as  $\exp(t \ln 2)$ , and compute  $\cosh t = (\exp t + \exp(-t))/2$ . Apply interval addition, multiplication, and division to the displayed finite sums and then to

$$\widehat{L}_{j} = \log \widehat{\mathcal{P}}_{j} - \log \widehat{Z}_{f} - \log \widehat{Z}_{g}, 
\widehat{B}_{j} = \widehat{\mathcal{Y}}_{j} / \widehat{\mathcal{P}}_{j} - \log \widehat{Z}_{f} - \log \widehat{Z}_{g}, 
\widehat{H} = \log \widehat{Z}_{f,\kappa} + \log \widehat{Z}_{g,\kappa} - \kappa (\log \widehat{Z}_{f} + \log \widehat{Z}_{g}).$$

These operations give the stated enclosures. The intermediate intervals may be kept at their rational endpoints; the displayed decimal columns are final enclosures, not instructions to round intermediate calculations. Thus the tables and the two explicit series remainder bounds constitute a finite arithmetic certificate.

#### A.3 Controlling the inner quadratures

We use the following form of the analytic trapezoid estimate [18, Theorem 3.2]. If a  $2\pi$ -periodic function h is analytic on a neighborhood of the closed strip  $|\operatorname{Im} z| \leq \sigma$  and  $|h(z)| \leq B_0$  there, then

<span id="page-29-1"></span>
$$\left| T_{64}(h) - \int h \right| \le \frac{2B_0}{e^{64\sigma} - 1}.$$
 (A.6)

Indeed, shifting the contour for its kth Fourier coefficient toward the appropriate boundary gives  $|\hat{h}(k)| \leq B_0 e^{-|k|\sigma}$ . Averaging at the 64 nodes retains precisely the coefficients indexed by multiples of 64; the nonzero multiples have total absolute value at most the right side of (A.6).

For the inner integrals defining the hatted values, take  $\sigma = 0.45$ . The inequality  $|\cos(jz)| \le \cosh(j\sigma)$  and the displayed coefficients give

$$|r(z)| < 6.50,$$
  $|s(z)| < 8.71,$   $|2r_{\beta}(z)| < 18.4,$   $|2s_{\beta}(z)| < 22.4.$ 

For instance these are obtained by summing the absolute coefficients times  $\cosh(0.45j)$ ; the two last bounds also include the factor  $2\cosh(0.19j)$ . Formula (A.6) gives the following errors, distinct from the finite-table rounding errors:

<span id="page-29-2"></span>
$$\begin{array}{c|c} \hline \text{Quantity} & \text{Error caused by quadrature} \\ \hline Z_f, Z_g, Z_{f,\kappa}, Z_{g,\kappa} & 4 \cdot 10^{-10} \\ \hline \mathcal{P}(x_j) & 3 \cdot 10^{-8} \\ \mathcal{Y}(x_j) & 5 \cdot 10^{-7} \\ \hline \int 2^{2r_\beta}, \int 2^{2s_\beta} & 5 \cdot 10^{-6} \\ \hline \end{array} \tag{A.7}$$

In detail the respective strip bounds can be taken as  $2^{\kappa 8.71}$ ,  $2^{6.50+8.71}$ ,  $(6.50+8.71)2^{6.50+8.71}$ , and  $2^{22.4}$ . Substituting them in (A.6) proves every row of (A.7) by elementary rational bounds on the exponential.

Using the ranges in Table 1 to propagate these errors through (A.1) gives, at every node,

<span id="page-30-0"></span>
$$|L - \hat{L}| < 10^{-7}, \qquad |B - \hat{B}| < 2 \cdot 10^{-6}, \qquad |H - \hat{H}| < 5 \cdot 10^{-9}.$$
 (A.8)

For example, division is safe because  $\widehat{\mathcal{P}}_j > 1.06789$ , and  $|\log x - \log y| \le |x - y|/(\min(x, y) \ln 2)$  controls the logarithms. Applying (A.2) to (A.8) shows that either true node integrand is at most 1.00001 times its hatted value. This also holds at  $x_{32} = \pi$ , where both values are zero. We have therefore proved

<span id="page-30-3"></span>
$$T_{64}(M^22^{8.5(\Delta-u)}) < 1.4295(1.00001), \qquad T_{64}(M^22^{8.3(av-u)}) < 1.4295(1.00001). \tag{A.9}$$

It remains to control the outer quadrature, whose integrands involve the logarithm and quotient in (A.1).

### A.4 An analytic strip for the outer integrands

The first table and (A.7) give

$$\int |f(w+i\beta)|^2 dw = Z_f^{-2} \int 2^{2r_\beta(w)} dw < 1.761, \qquad \int |g(w+i\beta)|^2 dw < 1.38.$$
 (A.10)

The same bounds hold for imaginary shifts of absolute value at most  $\beta$ . To see this directly, the functions are real on the real circle, so Parseval's identity pairs their positive and negative Fourier coefficients into nonnegative multiples of  $\cosh(2ky)$ ; their squared norms are thus nondecreasing in |y|. Their shifted means remain one by contour shifting. Hence the corresponding squared norms for f-1 and g-1 are less than 0.761 and 0.38.

For z = x + iy with  $|y| \le 0.38 = 2\beta$ , periodic contour shifting in (3.1) yields

$$Q(z) = \int f(x + w + iy/2)g(w - iy/2) dw.$$

Subtracting the product of the shifted means and applying Cauchy-Schwarz gives

<span id="page-30-1"></span>
$$|Q(z) - 1| \le \sqrt{0.761 \cdot 0.38} < 0.54.$$
 (A.11)

In particular Q has no zeros on this strip, and  $L = \log Q = (\ln Q) / \ln 2$  is analytic there with the branch real on the real axis. Moreover

$$-\operatorname{Re} L \le -\log 0.46 < 1.121.$$

The numerator QB is also analytic. The same split contour gives, for every  $|y| \leq 2\beta$ ,

$$Q(z)B(z) = \int f(x + w + iy/2)g(w - iy/2) \cdot (r(x + w + iy/2) + s(w - iy/2) - \log(Z_f Z_g)) dw.$$

This uses the analytic expression  $r + s - \log(Z_f Z_g)$  for the logarithm of the product, not a new branch choice. Each factor is evaluated within the strip of half-width  $\beta$ , where the coefficient sums give |r| < 2.96 and |s| < 4.67. Consequently, on the full strip of half-width  $2\beta$ ,

<span id="page-30-2"></span>
$$|QB| \le \sqrt{1.761 \cdot 1.38} (2.96 + 4.67 + \log Z_f + \log Z_g) < 13, \qquad |B| < 13/0.46.$$
 (A.12)

The normalizer enclosures also give *H <* 0*.*016.

Now [\(A.2\)](#page-27-0), [\(A.11\)](#page-30-1), and [\(A.12\)](#page-30-2) imply

$$8.5\operatorname{Re}(\Delta - u) \le 8.5\left(0.02776 + 1.121 + 0.0315\frac{13}{0.46} + 0.016\right) < 17.6.$$

For the second exponent use the exact identity

$$av - u = -(1+2a)L + (a(2-\kappa) - (\kappa - 1))B + (1+a)H.$$

The same bounds give

$$8.3\operatorname{Re}(av-u) \le 8.3\left((1+2a)1.121 + |a(2-\kappa)-(\kappa-1)|\frac{13}{0.46} + (1+a)0.016\right) < 17.6.$$

Finally |2 + 2 cos *z*| ≤ 2 + 2 cosh(0*.*38) *<* 4*.*16. Both outer integrands therefore extend analytically to the strip |Im *z*| ≤ 0*.*38 and have absolute value below 2 <sup>20</sup> there. (The strict bounds also give a neighborhood of the closed strip.) Formula [\(A.6\)](#page-29-1) bounds either outer quadrature error by

$$\frac{2^{21}}{e^{64 \cdot 0.38} - 1} < 0.00007.$$

Combining this with [\(A.9\)](#page-30-3), each integral in [\(3.6\)](#page-8-3) is strictly less than

$$1.4295(1.00001) + 0.00007 = 1.429584295 < 2^{0.5168}.$$

The last comparison follows already from 2 <sup>0</sup>*.*<sup>5168</sup> *>* 1*.*4307781, obtained from [\(A.4\)](#page-29-3). This proves both filtering moments.

## **References**

- <span id="page-31-6"></span>[1] Per Austrin, Petteri Kaski, Mikko Koivisto, and Jesper Nederlof, *Dense Subset Sum may be the hardest*, 33rd Symposium on Theoretical Aspects of Computer Science, Leibniz International Proceedings in Informatics, vol. 47, Schloss Dagstuhl–Leibniz-Zentrum für Informatik, 2016, pp. 13:1–13:14.
- <span id="page-31-5"></span>[2] Anja Becker, Jean-Sébastien Coron, and Antoine Joux, *Improved generic algorithms for hard knapsacks*, Advances in Cryptology–EUROCRYPT 2011, Lecture Notes in Computer Science, vol. 6632, Springer, 2011, pp. 364–385.
- <span id="page-31-2"></span>[3] Richard Bellman, *Dynamic programming*, Princeton University Press, 1957.
- <span id="page-31-3"></span>[4] Karl Bringmann, *A near-linear pseudopolynomial time algorithm for Subset Sum*, Proceedings of the 28th Annual ACM-SIAM Symposium on Discrete Algorithms, SIAM, 2017, pp. 1073–1084.
- <span id="page-31-4"></span>[5] Timothy M. Chan, *Derandomizing pseudopolynomial algorithms for Subset Sum*, Proceedings of the 37th Annual ACM-SIAM Symposium on Discrete Algorithms, SIAM, 2026, pp. 3600–3610.
- <span id="page-31-1"></span>[6] Xi Chen, Yaonan Jin, Tim Randolph, and Rocco A. Servedio, *Subset Sum in time* 2 *n/*<sup>2</sup>*/* poly(*n*), Approximation, Randomization, and Combinatorial Optimization. Algorithms and Techniques (APPROX/RANDOM 2023), Leibniz International Proceedings in Informatics, vol. 275, Schloss Dagstuhl–Leibniz-Zentrum für Informatik, 2023, pp. 39:1–39:18.
- <span id="page-31-7"></span>[7] Tobias Christiani, *A framework for similarity search with space-time tradeoffs using locality-sensitive filtering*, Proceedings of the 28th Annual ACM-SIAM Symposium on Discrete Algorithms, SIAM, 2017, pp. 31–46.
- <span id="page-31-0"></span>[8] Ellis Horowitz and Sartaj Sahni, *Computing partitions with applications to the knapsack problem*, Journal of the ACM **21** (1974), no. 2, 277–292.

- <span id="page-32-3"></span>[9] Nick Howgrave-Graham and Antoine Joux, *New generic algorithms for hard knapsacks*, Advances in Cryptology–EUROCRYPT 2010, Lecture Notes in Computer Science, vol. 6110, Springer, 2010, pp. 235–256.
- <span id="page-32-0"></span>[10] Richard M. Karp, *Reducibility among combinatorial problems*, Complexity of Computer Computations (Raymond E. Miller, James W. Thatcher, and Jean D. Bohlinger, eds.), Plenum Press, 1972, pp. 85–103.
- <span id="page-32-7"></span>[11] Richard M. Karp, Michael Luby, and Neal Madras, *Monte-Carlo approximation algorithms for enumeration problems*, Journal of Algorithms **10** (1989), no. 3, 429–448.
- <span id="page-32-2"></span>[12] Konstantinos Koiliaris and Chao Xu, *A faster pseudopolynomial time algorithm for Subset Sum*, Proceedings of the 28th Annual ACM-SIAM Symposium on Discrete Algorithms, SIAM, 2017, pp. 1062–1072.
- <span id="page-32-6"></span>[13] Ketan Mulmuley, Umesh V. Vazirani, and Vijay V. Vazirani, *Matching is as easy as matrix inversion*, Proceedings of the 19th Annual ACM Symposium on Theory of Computing, ACM, 1987, pp. 345–354.
- <span id="page-32-4"></span>[14] Jesper Nederlof and Karol Węgrzycki, *Improving Schroeppel and Shamir's algorithm for Subset Sum via orthogonal vectors*, Proceedings of the 53rd Annual ACM SIGACT Symposium on Theory of Computing, ACM, 2021, pp. 1670–1683.
- <span id="page-32-5"></span>[15] Tim Randolph and Karol Węgrzycki, *Beating meet-in-the-middle for subset balancing problems*, Proceedings of the 58th Annual ACM Symposium on Theory of Computing, ACM, 2026, pp. 1314–1325.
- <span id="page-32-8"></span>[16] J. Barkley Rosser and Lowell Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois Journal of Mathematics **6** (1962), no. 1, 64–94.
- <span id="page-32-1"></span>[17] Richard Schroeppel and Adi Shamir, *A T* = *O*(2*n/*<sup>2</sup> )*, S* = *O*(2*n/*<sup>4</sup> ) *algorithm for certain NP-complete problems*, SIAM Journal on Computing **10** (1981), no. 3, 456–464.
- <span id="page-32-9"></span>[18] Lloyd N. Trefethen and J. A. C. Weideman, *The exponentially convergent trapezoidal rule*, SIAM Review **56** (2014), no. 3, 385–458.