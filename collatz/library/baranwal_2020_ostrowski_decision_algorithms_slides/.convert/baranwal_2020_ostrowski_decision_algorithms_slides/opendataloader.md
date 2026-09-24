# Decision Algorithms

for Ostrowski-Automatic Sequences

Aseem Baranwal

Supervised by Jeffrey Shallit

School of Computer Science University of Waterloo

## Acknowledgements

This work would not have been possible without

- Jeffrey Shallit,
- Luke Schaeffer,
- Hamoon Mousavi,
- Narad Rampersad, and
- many others for discussions, feedback and reviews.


## What is this about?

- We extend the notion of k-automatic sequences (Schaeffer, Shallit, Mousavi, Du, Allouche, Rowland) to Ostrowski-automatic sequences
- We develop a procedure to computationally decide certain combinatorial and enumeration questions about these sequences that can be expressed as predicates in first-order logic.


##### • a language L ⊆ Σ∗

- a language L ⊆ Σ∗
- an onto function fN : Σ∗ → N


- a language L ⊆ Σ∗
- an onto function fN : Σ∗ → N


- a language L ⊆ Σ∗
- an onto function fN : Σ∗ → N


w ∈ L is a representation for N ≥ 0 if fN(w) = N. Notation: [w]N = fN(w).

- a language L ⊆ Σ∗
- an onto function fN : Σ∗ → N


w ∈ L is a representation for N ≥ 0 if fN(w) = N. Notation: [w]N = fN(w).

Example Standard base-b number system: (Σb,Σ∗b,fb).

aibi.

fb = [an−1an−2 ···a0]b =

0≤i&lt;n

e.g.: [31]8 = [25]10.

Notation: α = [d0;d1,d2,...], if α = d0 +

.

1 d2 + ···

d1 +

Notation: α = [d0;d1,d2,...], if α = d0 +

.

1 d2 + ···

d1 +

Examples

• The golden ratio ϕ = [1] = [1;1,1,...].

Notation: α = [d0;d1,d2,...], if α = d0 +

.

1 d2 + ···

d1 +

Examples

- The golden ratio ϕ = [1] = [1;1,1,...].

- e = [2;1,2,1,1,4,1,1,6,...].


Notation: α = [d0;d1,d2,...], if α = d0 +

.

1 d2 + ···

d1 +

Examples

- The golden ratio ϕ = [1] = [1;1,1,...].

- e = [2;1,2,1,1,4,1,1,6,...].
- The real number 63−


√10

107 = 0.55923··· = [0;1,1,3,1,2,1].

Preperiod: 0,1,1,3. Period: 1,2,1.

### = [d0;d1,d2,...,dn]

qn

is a convergent of α, where:

### = [d0;d1,d2,...,dn]

qn

is a convergent of α, where:

- p0 = d0, p1 = d1d0 + 1, pn = dnpn−1 + pn−2,
- q0 = 1, q1 = d1, qn = dnqn−1 + qn−2.


### = [d0;d1,d2,...,dn]

qn

is a convergent of α, where:

p0 = d0, p1 = d1d0 + 1, pn = dnpn−1 + pn−2, q0 = 1, q1 = d1, qn = dnqn−1 + qn−2.

Ostrowski numeration system Named after Alexander Markowich Ostrowski (1922). Use continued fraction of an irrational α to represent integers.

|α = 1/φ2 = [0;2,1] (qi)i≥0 = 1,2,3,5,8,...<br><br>|α = 2 −<br><br>√3 = [0;3,1,2] (qi)i≥0 = 1,3,4,11,15,41,...<br><br>|
|---|---|
|• [1010]α = 7<br><br>• [100]α = 3<br><br><br>|• [1000]α = 11<br>• [110]α = 7<br>|


|α = 1/φ2 = [0;2,1] (qi)i≥0 = 1,2,3,5,8,...<br><br>|α = 2 −<br><br>√3 = [0;3,1,2] (qi)i≥0 = 1,3,4,11,15,41,...<br><br>|
|---|---|
|• [1010]α = 7<br><br>• [100]α = 3<br><br><br>|• [1000]α = 11 = [210]α?<br>• [110]α = 7 = [103]α?<br>|


|α = 1/φ2 = [0;2,1] (qi)i≥0 = 1,2,3,5,8,...<br><br>|α = 2 −<br><br>√3 = [0;3,1,2] (qi)i≥0 = 1,3,4,11,15,41,...<br><br>|
|---|---|
|• [1010]α = 7<br><br>• [100]α = 3<br><br><br>|• [1000]α = 11 = [210]α?<br>• [110]α = 7 = [103]α?<br>|


Unique representation A representation [ak−1ak−2 ···a0]α = i aiqi is canonical if

- 0 ≤ a0 &lt; d1,
- 0 ≤ ai ≤ di+1, for i ≥ 1, and
- for all i ≥ 1, if ai = di+1 then ai−1 = 0.


The Thue-Morse sequence t = t0t1t2 ··· = 01101001··· is given by the DFAO below, where tn is the output associated with the state reached on completely reading n in base 2.

Figure 1: DFAO computing the Thue-Morse sequence t.

maintains decidability.

Theorem 1 There exists an algorithm that, given a proposition P phrased using only ∀,∃,+,−, comparisons, logical operations, and indexing into one or more automatic sequences, will decide the truth of P.

maintains decidability.

Theorem 1 There exists an algorithm that, given a proposition P phrased using only ∀,∃,+,−, comparisons, logical operations, and indexing into one or more automatic sequences, will decide the truth of P.

- Schaeffer and Shallit (2012) showed that this is possible for k-automatic sequences.
- Hamoon Mousavi implemented the decision procedures in Walnut (2016).


Define:

- x = xb−1 ···x0,
- y = yb−1 ···y0,
- z = zb−1 ···z0,


wi = zi − (xi + yi) for 0 ≤ i &lt; b.

Figure 2: Base-k adder automaton.

Define:

x = xb−1 ···x0, y = yb−1 ···y0, z = zb−1 ···z0,

wi = zi − (xi + yi) for 0 ≤ i &lt; b.

• Transition r → s is of the form −rk + s.

Figure 2: Base-k adder automaton.

Define:

x = xb−1 ···x0, y = yb−1 ···y0, z = zb−1 ···z0,

wi = zi − (xi + yi) for 0 ≤ i &lt; b.

- Transition r → s is of the form −rk + s.
- Example: [0100]2 + [0110]2 = [1010]2.


Figure 2: Base-k adder automaton.

##### • Define state r such that reading wi−1 ···w0 while in state r leads to an accepting state iff 0≤j&lt;i wjkj = −rki.

- Define state r such that reading wi−1 ···w0 while in state r leads to an accepting state iff 0≤j&lt;i wjkj = −rki.
- Separate out the first transition:


wi−1ki−1 +

wjkj = −rki

0≤j&lt;i−1

wjkj = (rk − s)ki−1 − rki

### =⇒

0≤j&lt;i−1

### = −ski−1.

|Given:|Goal: recognize (x,y,z) s.t. x + y = z.|
|---|---|
|α = [0;d1,d2,...],<br><br>x = xk−1 ···x0,<br><br>y = yk−1 ···y0, and<br><br>z = zk−1 ···z0.<br><br><br>|• w = wk−1 ···w0, wi = zi − (xi + yi) for 0 ≤ i &lt; k.<br>• Automaton reads the pair (d,w).<br>• States are labelled (r,s).<br>|


|Given:|Goal: recognize (x,y,z) s.t. x + y = z.|
|---|---|
|α = [0;d1,d2,...],<br><br>x = xk−1 ···x0,<br><br>y = yk−1 ···y0, and<br><br>z = zk−1 ···z0.<br><br><br>|• w = wk−1 ···w0, wi = zi − (xi + yi) for 0 ≤ i &lt; k.<br>• Automaton reads the pair (d,w).<br>• States are labelled (r,s).<br>|


The adder automaton accepts the input wi−1wi−2 ···w0, starting from state (r,s), if and only if

qjwj = rqi−1 + sqi.

0≤j&lt;i

|Given:|Goal: recognize (x,y,z) s.t. x + y = z.|
|---|---|
|α = [0;d1,d2,...],<br><br>x = xk−1 ···x0,<br><br>y = yk−1 ···y0, and<br><br>z = zk−1 ···z0.<br><br><br>|• w = wk−1 ···w0, wi = zi − (xi + yi) for 0 ≤ i &lt; k.<br>• Automaton reads the pair (d,w).<br>• States are labelled (r,s).<br>|


The adder automaton accepts the input wi−1wi−2 ···w0, starting from state (r,s), if and only if

qjwj = rqi−1 + sqi.

0≤j&lt;i

Naturally, the initial state must be (0,0) to accept a valid addition.

## The Adder

Figure 3: Ostrowski adder automaton. 12/47

Main Theorem

If the automaton is to process an input of length i: wi−1 ···w0, starting in the state (r,s), then meaningful transitions from (r,s)

are of the form wi−1 = r + sdi − t, and the destination state is (s,t). Here, r,s,t ∈ {−1,0,1}.

Main Theorem

If the automaton is to process an input of length i: wi−1 ···w0, starting in the state (r,s), then meaningful transitions from (r,s)

are of the form wi−1 = r + sdi − t, and the destination state is (s,t). Here, r,s,t ∈ {−1,0,1}.

Proof sketch:

- Similar construction to the standard base-k number system.
- Look at how transitions change the required sum from the remaining input.
- Create corresponding destination states.


After reading wi−1, the sum of the remaining input is bounded:

−2qi−1 + 2 ≤

qjwj ≤ qi−1 − 1.

0≤j&lt;i−1

After reading wi−1, the sum of the remaining input is bounded:

−2qi−1 + 2 ≤

qjwj ≤ qi−1 − 1.

0≤j&lt;i−1

- Upper bound:

- xj, yj = 0 for j &lt; i − 1,
- [zi−2 · · · z0]α = qi−1 − 1.


- Lower bound:
- zj = 0 for j &lt; i − 1,
- [xi−2 · · · x0]α = [yi−2 · · · y0]α = qi−1 − 1.


For the upper bound on wi−1 we have

wi−1qi−1 ≤ rqi−1 + sqi + 2qi−1 − 2 ≤ rqi−1 + s(diqi−1 + qi−2) + 2qi−1 − 2 ≤ (r + sdi + 2)qi−1 + sqi−2 − 2.

For the upper bound on wi−1 we have

wi−1qi−1 ≤ rqi−1 + sqi + 2qi−1 − 2 ≤ rqi−1 + s(diqi−1 + qi−2) + 2qi−1 − 2 ≤ (r + sdi + 2)qi−1 + sqi−2 − 2.

We analyze this in two cases:

- s = 1, and
- s ∈ {−1,0}.


### wi−1qi−1 ≤ (r + di + 2)qi−1 + qi−2 − 2.

##### wi−1qi−1 ≤ (r + di + 2)qi−1 + qi−2 − 2. Since wi−1 = zi−1 − (xi−1 + yi−1), we have that wi−1 ≤ di.

### wi−1qi−1 ≤ (r + di + 2)qi−1 + qi−2 − 2.

Since wi−1 = zi−1 − (xi−1 + yi−1), we have that wi−1 ≤ di. Hence, for r ∈ {−1,0,1}, we have

### wi−1 ≤ r + di + 1.

### wi−1qi−1 ≤ (r + di + 2)qi−1 + qi−2 − 2.

Since wi−1 = zi−1 − (xi−1 + yi−1), we have that wi−1 ≤ di. Hence, for r ∈ {−1,0,1}, we have

### wi−1 ≤ r + di + 1.

- For s ∈ {−1,0}, we have


wi−1qi−1 ≤ (r + sdi + 2)qi−1 + sqi−2 − 2

&lt; (r + sdi + 2)qi−1

=⇒ wi−1 ≤ r + sdi + 1.

wi−1qi−1 ≥ rqi−1 + sqi − qi−1 + 1 ≥ rqi−1 + sdiqi−1 + sqi−2 − qi−1 + 1 ≥ (r + sdi − 1)qi−1 + sqi−2 + 1

### =⇒ wi−1 ≥ r + sdi − 1.

wi−1qi−1 ≥ rqi−1 + sqi − qi−1 + 1 ≥ rqi−1 + sdiqi−1 + sqi−2 − qi−1 + 1 ≥ (r + sdi − 1)qi−1 + sqi−2 + 1

### =⇒ wi−1 ≥ r + sdi − 1.

Therefore, we have the following bounds on wi−1. r + sdi − 1 ≤ wi−1 ≤ r + sdi + 1.

wi−1qi−1 ≥ rqi−1 + sqi − qi−1 + 1 ≥ rqi−1 + sdiqi−1 + sqi−2 − qi−1 + 1 ≥ (r + sdi − 1)qi−1 + sqi−2 + 1

### =⇒ wi−1 ≥ r + sdi − 1.

Therefore, we have the following bounds on wi−1. r + sdi − 1 ≤ wi−1 ≤ r + sdi + 1.

Hence, all transitions are of the form r + sdi − t for t ∈ {−1,0,1}.

qjwj + wi−1qi−1 = rqi−1 + sqi

0≤j&lt;i−1

qjwj = rqi−1 + sqi − (r + sdi − t)qi−1

0≤j&lt;i−1

= s(diqi−1 + qi−2) − (sdi − t)qi−1

= sqi−2 + tqi−1.

qjwj + wi−1qi−1 = rqi−1 + sqi

0≤j&lt;i−1

qjwj = rqi−1 + sqi − (r + sdi − t)qi−1

0≤j&lt;i−1

= s(diqi−1 + qi−2) − (sdi − t)qi−1

= sqi−2 + tqi−1.

This gives us the transition function,

### δ((r,s),r + sdi − t) = (s,t), for all r,s,t ∈ {−1,0,1}.

##### • An adder in Walnut reads 3 inputs.

- An adder in Walnut reads 3 inputs.
- For quadratic irrational α, the c.f. is ultimately periodic.


- An adder in Walnut reads 3 inputs.
- For quadratic irrational α, the c.f. is ultimately periodic.


Example The Fibonacci numeration system has α = 1/φ2 = [0;2,1], the preperiod 0,2, and the period 1. The following command generates the required automata.

ost fib [0 2] [1];

Now we can use the new system in predicates like usual:

eval test "?msd_fib &lt;predicate&gt;";

## Applications

We apply the developed procedures to several problems in combinatorics on words.

- 1. Repetition threshold for balanced words.
- 2. Critical exponent of rich words.
- 3. Avoiding antisquares in binary words.
- 4. Deciding properties of Lucas words.


##### Balanced word A word w over Σ is balanced if, for all equal-length pair of factors u,v of w, we have ||u|a − |v|a| ≤ 1 for all letters a.

Balanced word A word w over Σ is balanced if, for all equal-length pair of factors u,v of w, we have ||u|a − |v|a| ≤ 1 for all letters a.

Period The word w = alfalfa has three periods: 3,6, and 7. The corresponding exponents are 7/3,7/6, and 1.

Balanced word A word w over Σ is balanced if, for all equal-length pair of factors u,v of w, we have ||u|a − |v|a| ≤ 1 for all letters a.

Period The word w = alfalfa has three periods: 3,6, and 7. The corresponding exponents are 7/3,7/6, and 1.

Critical exponent The critical exponent of an infinite word w, denoted E(w), is the supremum of the set of all e such that there exists a nonempty factor of w with exponent e.

1−11, sn = sd

s0 = 0, s1 = 0d

n−1sn−2 for n ≥ 2, where [d0,d1,d2,...] is the continued fraction expansion of α.

n

1−11, sn = sd

s0 = 0, s1 = 0d

n−1sn−2 for n ≥ 2, where [d0,d1,d2,...] is the continued fraction expansion of α. Previous work Rampersad et al. (2018).

n

- Constructed infinite balanced words xk over Σk for 3 ≤ k ≤ 10 using cα and a characterization by Hubert.
- Computed E(x3) and E(x4).
- Proved that x3,x4 achieve the minimum possible repetition.


|k<br><br>|α|c.f.|
|---|---|---|
|3<br><br>4<br><br>5<br><br>6<br><br>7<br><br>8<br><br>9<br><br>10<br><br><br>|√2 − 1 1/ϕ2 √2 − 1 (78 − 2√6)/101 (63 −<br><br>√10)/107 (23 + √2)/31 (23 −<br><br>√2)/31 (109 + √13)/138<br><br>|[0;2]<br><br>[0;2,1]<br><br>[0;2]<br><br>[0;1,2,1,1,1,1,1,2]<br><br>[0;1,1,3,1,2,1]<br><br>[0;1,3,1,2]<br><br>[0;1,2,3,2]<br><br><br>[0;1,4,2,3]<br><br><br>|


|k<br><br>|α|c.f.|
|---|---|---|
|3<br><br>4<br><br>5<br><br>6<br><br>7<br><br>8<br><br>9<br><br>10<br><br><br>|√2 − 1 1/ϕ2 √2 − 1 (78 − 2√6)/101 (63 −<br><br>√10)/107 (23 + √2)/31 (23 −<br><br>√2)/31 (109 + √13)/138<br><br>|[0;2]<br><br>[0;2,1]<br><br>[0;2]<br><br>[0;1,2,1,1,1,1,1,2]<br><br>[0;1,1,3,1,2,1]<br><br>[0;1,3,1,2]<br><br>[0;1,2,3,2]<br><br><br>[0;1,4,2,3]<br><br><br>|


Conjecture (Rampersad et al.)

- k − 2

- k − 3


E(xk) =

, for k ≥ 5. We resolve the conjecture for k ≤ 8.

The words xk are Ostrowski-automatic. To determine the critical exponent:

- Construct a DFAO producing xk.
- Assert with first-order predicates that the maximum possible exponent of a factor in xk is (k − 2)/(k − 3).


The words xk are Ostrowski-automatic. To determine the critical exponent:

- Construct a DFAO producing xk.
- Assert with first-order predicates that the maximum possible exponent of a factor in xk is (k − 2)/(k − 3).


Observation The DFAO are small in size if we do everything in LSD-first notation.

##### We create the numeration system and assert two first-order statements. Example for x6:

We create the numeration system and assert two first-order statements. Example for x6:

1. ost ns6 [0 1 2 1 1] [1 1 1 2];

We create the numeration system and assert two first-order statements. Example for x6:

- 1. ost ns6 [0 1 2 1 1] [1 1 1 2];
- 2. There exists a factor that has exponent 4/3. eval CritExp "?lsd_ns6 Ei,p (i&gt;=1) &amp; (p&gt;=1) &amp; (Aj (3*j&lt;p) =&gt; X6[i+j] = X6[i+j+p])";


We create the numeration system and assert two first-order statements. Example for x6:

- 1. ost ns6 [0 1 2 1 1] [1 1 1 2];
- 2. There exists a factor that has exponent 4/3. eval CritExp "?lsd_ns6 Ei,p

(i&gt;=1) &amp; (p&gt;=1) &amp; (Aj (3*j&lt;p) =&gt; X6[i+j] = X6[i+j+p])";

- 3. There does not exist a factor that has exponent greater than 4/3. eval CritExp "?lsd_ns6 Ẽi,p


(i&gt;=1) &amp; (p&gt;=1) &amp; (Aj (3*j&lt;=p) =&gt; X6[i+j] = X6[i+j+p])";

Both predicates produce the true automaton for all 5 ≤ k ≤ 8, proving the result.

|k|States<br><br>|Memory|Time|
|---|---|---|---|
|5<br>6<br>7<br>8<br>9<br>10<br>|24<br><br>210 591 781 780 1458<br><br>|2 GB 40 GB 150 GB 360 GB<br><br>—<br><br>|30 seconds 5 minutes 45 minutes 2 hours<br><br>—|


Table 1: Computational statistics.

## Factors: balanced words

Factors achieving the critical exponent.

- The factor of x6 = 1203410530214···, x6[7..10] = 0530, has

- exponent 4/3.

• The factor of x7 = 2031405216041···, x7[2..6] = 03140, has

- exponent 5/4.

• The factor of x8 = 2340526713254···, x8[1..6] = 234052, has

- exponent 6/5.




- |w| nonempty distinct palindromic factors.
- An infinite word is rich if all of its factors are rich.


- |w| nonempty distinct palindromic factors.
- An infinite word is rich if all of its factors are rich.


Examples

- The word 00010110 is rich – contains 8 distinct nonempty palindromes: 0, 00, 000, 1, 010, 101, 11, 0110.
- The word 00101100 is not rich – only 7 distinct palindromes.


- |w| nonempty distinct palindromic factors.
- An infinite word is rich if all of its factors are rich.


Examples

- The word 00010110 is rich – contains 8 distinct nonempty palindromes: 0, 00, 000, 1, 010, 101, 11, 0110.
- The word 00101100 is not rich – only 7 distinct palindromes.


Problem What is the repetition threshold for infinite rich words over a k-letter alphabet?

##### greater than 2.

greater than 2.

- Vesti gave upper and lower bounds on the length of the longest square-free rich words (2017). He also proposed the open problem of determining the repetition threshold.


- greater than 2.
- Vesti gave upper and lower bounds on the length of the longest square-free rich words (2017). He also proposed the open problem of determining the repetition threshold.


Our contributions

- We make the first progress on Vesti’s problem by constructing a binary word that achieves the repetition threshold.
- Our approach is computation-based and utilizes the decision procedures we implemented in Walnut.


Morphisms

### φ: 0  → 01 τ: 0  → 0

- 1  → 02 1  → 01
- 2  → 022 2  → 011


Morphisms

φ: 0  → 01 τ: 0  → 0 1  → 02 1  → 01 2  → 022 2  → 011

Theorem The infinite word r = τ(φω(0)) = 00100110010··· is rich, and has the critical exponent 2 +

√2

2 .

Morphisms

φ: 0  → 01 τ: 0  → 0 1  → 02 1  → 01 2  → 022 2  → 011

Theorem The infinite word r = τ(φω(0)) = 00100110010··· is rich, and has the critical exponent 2 +

√2

2 .

Remark: Currie et al. have proved that our word achieves the repetition threshold.

##### Observation The lengths Li = |τ(φi(0))| follow the recurrence relation: L0 = 1, L1 = 3, and Li = 2Li−1 + Li−2 for all i ≥ 2.

Observation The lengths Li = |τ(φi(0))| follow the recurrence relation: L0 = 1, L1 = 3, and Li = 2Li−1 + Li−2 for all i ≥ 2.

The word r might be Pell-automatic.

Observation The lengths Li = |τ(φi(0))| follow the recurrence relation: L0 = 1, L1 = 3, and Li = 2Li−1 + Li−2 for all i ≥ 2.

The word r might be Pell-automatic.

- We require an automaton producing the word r for Walnut to understand predicates involving r.
- We create the adder automaton using the following command:


ost pell [0] [2];

##### same word as τ(φω(0)).

same word as τ(φω(0)).

Figure 4: Automaton for the infinite word r.

FactorEq(i,j,n) ∀k (k &lt; n) =⇒ R[i + k] = R[j + k]

Length-n factor of R starting at index i is a palindrome.

Palindrome(i,n)

- ∀j ∀k (k &lt; n) =⇒ R[i + k] = R[n − 1 − k]


The word R[i..i + m − 1] occurs in the word R[j..j + n − 1].

### Occurs(i,j,m,n)

FactorEq(i,j,n) 67 states

- ∀k (k &lt; n) =⇒ R[i + k] = R[j + k]


Length-n factor of R starting at index i is a palindrome. Palindrome(i,n) 27 states ∀j ∀k (k &lt; n) =⇒ R[i + k] = R[n − 1 − k]

The word R[i..i + m − 1] occurs in the word R[j..j + n − 1].

### Occurs(i,j,m,n) 1715 states

##### Fact An infinite word is rich if and only if all its factors are rich. We could also look at only the prefixes instead of all factors.

Fact An infinite word is rich if and only if all its factors are rich. We could also look at only the prefixes instead of all factors.

Theorem (Glen et al.) A finite word w is rich if and only if every prefix of w has a unioccurrent palindromic suffix.

Figure 5: Constructing the predicate RichFactor(i, n).

#### RichFactor(i,n):

Figure 5: Constructing the predicate RichFactor(i, n).

### RichFactor(i,n): ∀m,(1 ≤ m &lt; n) =⇒ (∃j,(i ≤ j &lt; i + m)∧

Figure 5: Constructing the predicate RichFactor(i, n).

### RichFactor(i,n): ∀m,(1 ≤ m &lt; n) =⇒ (∃j,(i ≤ j &lt; i + m)∧ Palindrome(j,i + m − j)

Figure 5: Constructing the predicate RichFactor(i, n).

### RichFactor(i,n): ∀m,(1 ≤ m &lt; n) =⇒ (∃j,(i ≤ j &lt; i + m)∧ Palindrome(j,i + m − j) ∧ ¬Occurs(j,i,i + m − j,m − 1))

To determine if r is rich, we check if all its prefixes are rich. R_is_Rich ∀n RichFactor(0,n).

- In Walnut, this predicate evaluates to true.
- Conclusion – The infinite word r is rich.


##### exponent because it is an irrational number.

exponent because it is an irrational number. Solution

Compute the critical exponent as the limit of a monotonic expression for exponents.

exponent because it is an irrational number. Solution

Compute the critical exponent as the limit of a monotonic expression for exponents.

Overview

- Compute periods of high powers (≥ 5/2).
- Compute the maximal lengths associated with the high-power periods above.


Computing the critical exponent First, compute periods p such that the word r has factors with period p and exponent &gt; 5/2.

HighPowerPeriods(p) (p ≥ 1) ∧ (∃i∀j (2j ≤ 3p) =⇒ R[i + j] = R[i + j + p]).

Figure 6: Automaton for the predicate HighPowerPeriods.

Compute pairs (n,p) such that r has a factor of length n + p with period p, which cannot be extended with the same period.

MaximalReps(n,p) 17 states ∃i(∀j (j &lt; n) =⇒ R[i + j] = R[i + j + p]) ∧ (R[i + n] = R[i + n + p]).

Compute pairs (n,p) such that r has a factor of length n + p with period p, which cannot be extended with the same period.

MaximalReps(n,p) 17 states ∃i(∀j (j &lt; n) =⇒ R[i + j] = R[i + j + p]) ∧ (R[i + n] = R[i + n + p]).

Compute pairs (n,p) where p satisfies HighPowerPeriods and n + p is the longest length of any factor with period p.

HighestPowers(n,p) HighPowerPeriods(p)∧ MaximalReps(n,p)∧ (∀m MaximalReps(m,p) =⇒ m ≤ n).

###### Figure 7: Automaton for the predicate HighestPowers.

Figure 7: Automaton for the predicate HighestPowers.

This automaton accepts pairs (n,p) of the following formats:

- 1. 00 ∗ 21 01 0 2 00 02 00 ∗,
- 2. 00 ∗ 21 01 0 2 00 0 2 00 ∗ 0 1 .


- Case 1: 00 ∗ 21 01 0 2 00 0 2 00 ∗, corresponds to:

n = 2

1≤i≤k

P2i = P2k+1 − 1, p = P2k + P2k−1

- Case 2: 00 ∗ 21 01 0 2 00 0 2 00 ∗ 0 1 , corresponds to:


n = 1 + 2

P2i+1 = P2k+2 − 1, p = P2k+1 + P2k

1≤i≤k

Pm+2 + Pm+1 + Pm − 1 Pm+1 + Pm

e =

Pm+1 − 1 Pm+1 + Pm

= 2 +

### .

Pm+2 + Pm+1 + Pm − 1 Pm+1 + Pm

e =

Pm+1 − 1 Pm+1 + Pm

= 2 +

### .

This expression is increasing with m, and tends to 2 + √2/2 as m → ∞. Thus, the critical exponent,

√2 2

E(r) = 2 +

### .

##### Definition Antisquare: a finite word xx where x is the binary complement of x.

Definition Antisquare: a finite word xx where x is the binary complement of x.

• Example: 00101101.

Definition Antisquare: a finite word xx where x is the binary complement of x.

- Example: 00101101.
- Meaningful only for the binary alphabet.


Contribution We construct an infinite binary word that avoids as many antisquares as possible and has a small critical exponent.

Morphisms

ϕ: 0  → 001 τ: 0  → 0001

1  → 01, 1  → 01.

Morphisms

ϕ: 0  → 001 τ: 0  → 0001

1  → 01, 1  → 01.

Claim The infinite word w = τ(ϕω(0)) does not have antisquares other than 01 and 10, and has a small critical exponent.

Fibonacci automaton producing the word.

Figure 8: DFAO computing the infinite word w avoiding antisquares.

##### The word w does not contain antisquares other than 01 and 10. AntisqLengths(p) (p &gt;= 1) ∧ (∀ (j &lt; p) W[i + j] = W[i + j + p]).

The word w does not contain antisquares other than 01 and 10. AntisqLengths(p) (p &gt;= 1) ∧ (∀ (j &lt; p) W[i + j] = W[i + j + p]).

• AntisqLengths accepts only 1 as the input

The word w does not contain antisquares other than 01 and 10. AntisqLengths(p) (p &gt;= 1) ∧ (∀ (j &lt; p) W[i + j] = W[i + j + p]).

• AntisqLengths accepts only 1 as the input

⇒ only antisquares: 01 and 10.

The word w does not contain antisquares other than 01 and 10. AntisqLengths(p) (p &gt;= 1) ∧ (∀ (j &lt; p) W[i + j] = W[i + j + p]).

• AntisqLengths accepts only 1 as the input

⇒ only antisquares: 01 and 10.

• E(w) = 2 + φ. Computed using Walnut. We claim that this is the repetition threshold for infinite binary words avoiding antisquares of length &gt; 2.

systems.

qi = qi−1 + qi−2 (Fibonacci) qi = aqi−1 + qi−2 (Ostrowski) qi =

ajqj (Higher-order generalized)

i−n≤j&lt;i

systems.

qi = qi−1 + qi−2 (Fibonacci) qi = aqi−1 + qi−2 (Ostrowski) qi =

ajqj (Higher-order generalized)

i−n≤j&lt;i

3. An easier way to resolve the repetition threshold conjecture for balanced words. New ideas by Pelantová et al. regarding complementary symmetric Rote words.

systems.

qi = qi−1 + qi−2 (Fibonacci) qi = aqi−1 + qi−2 (Ostrowski) qi =

ajqj (Higher-order generalized)

i−n≤j&lt;i

- 3. An easier way to resolve the repetition threshold conjecture for balanced words. New ideas by Pelantová et al. regarding complementary symmetric Rote words.
- 4. Construct infinite rich words over larger alphabets that achieve the repetition threshold.


