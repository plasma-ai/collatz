Decision Algorithms

for Ostrowski-Automatic Sequences

Aseem Baranwal

Supervised by Jeffrey Shallit

School of Computer Science
University of Waterloo

Acknowledgements

This work would not have been possible without

• Jeffrey Shallit,

• Luke Schaeffer,

• Hamoon Mousavi,

• Narad Rampersad, and

• many others for discussions, feedback and reviews.

1/47

What is this about?

• We extend the notion of k-automatic sequences (Schaeffer,

Shallit, Mousavi, Du, Allouche, Rowland) to Ostrowski-automatic
sequences

• We develop a procedure to computationally decide certain
combinatorial and enumeration questions about these
sequences that can be expressed as predicates in first-order
logic.

2/47

• a language L ⊆ Σ∗

• an onto function fN : Σ∗ → N

w ∈ L is a representation for N ≥ 0 if fN (w) = N.

Notation: [w]N = fN (w).

Example

Standard base-b number system: (Σb, Σ∗

fb = [an−1an−2 · · · a0]b =

aibi.

b, fb).

(cid:88)

0≤i<n

e.g.: [31]8 = [25]10.

Preliminaries

Numeration system

A numeration system is a triple N = (Σ, L, fN )

• a finite alphabet Σ

3/47

• an onto function fN : Σ∗ → N

w ∈ L is a representation for N ≥ 0 if fN (w) = N.

Notation: [w]N = fN (w).

Example

Standard base-b number system: (Σb, Σ∗

fb = [an−1an−2 · · · a0]b =

aibi.

b, fb).

(cid:88)

0≤i<n

e.g.: [31]8 = [25]10.

Preliminaries

Numeration system

A numeration system is a triple N = (Σ, L, fN )

• a finite alphabet Σ
• a language L ⊆ Σ∗

3/47

w ∈ L is a representation for N ≥ 0 if fN (w) = N.

Notation: [w]N = fN (w).

Example

Standard base-b number system: (Σb, Σ∗

fb = [an−1an−2 · · · a0]b =

aibi.

b, fb).

(cid:88)

0≤i<n

e.g.: [31]8 = [25]10.

Preliminaries

Numeration system

A numeration system is a triple N = (Σ, L, fN )

• a finite alphabet Σ
• a language L ⊆ Σ∗
• an onto function fN : Σ∗ → N

3/47

w ∈ L is a representation for N ≥ 0 if fN (w) = N.

Notation: [w]N = fN (w).

Example

Standard base-b number system: (Σb, Σ∗

fb = [an−1an−2 · · · a0]b =

aibi.

b, fb).

(cid:88)

0≤i<n

e.g.: [31]8 = [25]10.

Preliminaries

Numeration system

A numeration system is a triple N = (Σ, L, fN )

• a finite alphabet Σ
• a language L ⊆ Σ∗
• an onto function fN : Σ∗ → N

3/47

Example

Standard base-b number system: (Σb, Σ∗

fb = [an−1an−2 · · · a0]b =

aibi.

b, fb).

(cid:88)

0≤i<n

e.g.: [31]8 = [25]10.

Preliminaries

Numeration system

A numeration system is a triple N = (Σ, L, fN )

• a finite alphabet Σ
• a language L ⊆ Σ∗
• an onto function fN : Σ∗ → N

w ∈ L is a representation for N ≥ 0 if fN (w) = N.

Notation: [w]N = fN (w).

3/47

Preliminaries

Numeration system

A numeration system is a triple N = (Σ, L, fN )

• a finite alphabet Σ
• a language L ⊆ Σ∗
• an onto function fN : Σ∗ → N

w ∈ L is a representation for N ≥ 0 if fN (w) = N.

Notation: [w]N = fN (w).

Example
Standard base-b number system: (Σb, Σ∗

fb = [an−1an−2 · · · a0]b =

aibi.

b, fb).
(cid:88)

e.g.: [31]8 = [25]10.

3/47

0≤i<n

• The golden ratio ϕ = [1] = [1; 1, 1, . . .].

• e = [2; 1, 2, 1, 1, 4, 1, 1, 6, . . . ].

• The real number 63−

107 = 0.55923 · · · = [0; 1, 1, 3, 1, 2, 1].

√

10

Preperiod: 0, 1, 1, 3.

Period: 1, 2, 1.

Examples

Preliminaries

Continued fraction

Notation: α = [d0; d1, d2, . . . ], if α = d0 +

1

d1 +

1
d2 + · · ·

.

4/47

• e = [2; 1, 2, 1, 1, 4, 1, 1, 6, . . . ].

• The real number 63−

107 = 0.55923 · · · = [0; 1, 1, 3, 1, 2, 1].

√

10

Preperiod: 0, 1, 1, 3.

Period: 1, 2, 1.

Preliminaries

Continued fraction

Notation: α = [d0; d1, d2, . . . ], if α = d0 +

1

d1 +

1
d2 + · · ·

.

Examples

• The golden ratio ϕ = [1] = [1; 1, 1, . . .].

4/47

• The real number 63−

107 = 0.55923 · · · = [0; 1, 1, 3, 1, 2, 1].

√

10

Preperiod: 0, 1, 1, 3.

Period: 1, 2, 1.

Preliminaries

Continued fraction

Notation: α = [d0; d1, d2, . . . ], if α = d0 +

1

d1 +

1
d2 + · · ·

.

Examples

• The golden ratio ϕ = [1] = [1; 1, 1, . . .].

• e = [2; 1, 2, 1, 1, 4, 1, 1, 6, . . . ].

4/47

Preliminaries

Continued fraction

Notation: α = [d0; d1, d2, . . . ], if α = d0 +

1

d1 +

1
d2 + · · ·

.

Examples

• The golden ratio ϕ = [1] = [1; 1, 1, . . .].

• e = [2; 1, 2, 1, 1, 4, 1, 1, 6, . . . ].
• The real number 63−
Preperiod: 0, 1, 1, 3.
Period: 1, 2, 1.

10

√
107 = 0.55923 · · · = [0; 1, 1, 3, 1, 2, 1].

4/47

pn

qn

= [d0; d1, d2, . . . , dn]

is a convergent of α, where:

p0 = d0,

q0 = 1,

p1 = d1d0 + 1,

pn = dnpn−1 + pn−2,

q1 = d1,

qn = dnqn−1 + qn−2.

Ostrowski numeration system

Named after Alexander Markowich Ostrowski (1922).

Use continued fraction of an irrational α to represent integers.

Preliminaries

Convergents
For a real α = [d0; d1, d2, . . . ],

5/47

p0 = d0,

q0 = 1,

p1 = d1d0 + 1,

pn = dnpn−1 + pn−2,

q1 = d1,

qn = dnqn−1 + qn−2.

Ostrowski numeration system

Named after Alexander Markowich Ostrowski (1922).

Use continued fraction of an irrational α to represent integers.

Preliminaries

Convergents
For a real α = [d0; d1, d2, . . . ],

pn
qn

= [d0; d1, d2, . . . , dn]

is a convergent of α, where:

5/47

Ostrowski numeration system

Named after Alexander Markowich Ostrowski (1922).

Use continued fraction of an irrational α to represent integers.

Preliminaries

Convergents
For a real α = [d0; d1, d2, . . . ],

pn
qn

= [d0; d1, d2, . . . , dn]

is a convergent of α, where:

p0 = d0,
q0 = 1,

p1 = d1d0 + 1,
q1 = d1,

pn = dnpn−1 + pn−2,
qn = dnqn−1 + qn−2.

5/47

Preliminaries

Convergents
For a real α = [d0; d1, d2, . . . ],

pn
qn

= [d0; d1, d2, . . . , dn]

is a convergent of α, where:

p0 = d0,
q0 = 1,

p1 = d1d0 + 1,
q1 = d1,

pn = dnpn−1 + pn−2,
qn = dnqn−1 + qn−2.

Ostrowski numeration system

Named after Alexander Markowich Ostrowski (1922).

Use continued fraction of an irrational α to represent integers.

5/47

Unique representation

A representation [ak−1ak−2 · · · a0]α = (cid:80)

i aiqi is canonical if

• 0 ≤ a0 < d1,

• 0 ≤ ai ≤ di+1, for i ≥ 1, and

• for all i ≥ 1, if ai = di+1 then ai−1 = 0.

Preliminaries

Examples

α = 1/φ2 = [0; 2, 1]
(qi)i≥0 = 1, 2, 3, 5, 8, . . .

√

α = 2 −
(qi)i≥0 = 1, 3, 4, 11, 15, 41, . . .

3 = [0; 3, 1, 2]

• [1010]α = 7
• [100]α = 3

• [1000]α = 11
• [110]α = 7

6/47

Unique representation

A representation [ak−1ak−2 · · · a0]α = (cid:80)

i aiqi is canonical if

• 0 ≤ a0 < d1,

• 0 ≤ ai ≤ di+1, for i ≥ 1, and

• for all i ≥ 1, if ai = di+1 then ai−1 = 0.

Preliminaries

Examples

α = 1/φ2 = [0; 2, 1]
(qi)i≥0 = 1, 2, 3, 5, 8, . . .

√

α = 2 −
(qi)i≥0 = 1, 3, 4, 11, 15, 41, . . .

3 = [0; 3, 1, 2]

• [1010]α = 7
• [100]α = 3

• [1000]α = 11 = [210]α?
• [110]α = 7 = [103]α?

6/47

Preliminaries

Examples

α = 1/φ2 = [0; 2, 1]
(qi)i≥0 = 1, 2, 3, 5, 8, . . .

√

α = 2 −
(qi)i≥0 = 1, 3, 4, 11, 15, 41, . . .

3 = [0; 3, 1, 2]

• [1010]α = 7
• [100]α = 3

• [1000]α = 11 = [210]α?
• [110]α = 7 = [103]α?

Unique representation
A representation [ak−1ak−2 · · · a0]α = (cid:80)

i aiqi is canonical if

• 0 ≤ a0 < d1,
• 0 ≤ ai ≤ di+1, for i ≥ 1, and
• for all i ≥ 1, if ai = di+1 then ai−1 = 0.

6/47

The Thue-Morse sequence t = t0t1t2 · · · = 01101001 · · · is given by

the DFAO below, where tn is the output associated with the state

reached on completely reading n in base 2.

Figure 1: DFAO computing the Thue-Morse sequence t.

Automatic sequences

Automatic sequence
A sequence a = (an)n≥0 is automatic if there exists a DFAO M and a
number system N , such that M([n]N ) = a[n].

7/47

Automatic sequences

Automatic sequence
A sequence a = (an)n≥0 is automatic if there exists a DFAO M and a
number system N , such that M([n]N ) = a[n].

The Thue-Morse sequence t = t0t1t2 · · · = 01101001 · · · is given by
the DFAO below, where tn is the output associated with the state
reached on completely reading n in base 2.

Figure 1: DFAO computing the Thue-Morse sequence t.

7/47

• Schaeffer and Shallit (2012) showed that this is possible for

k-automatic sequences.

Walnut (2016).

• Hamoon Mousavi implemented the decision procedures in

Decidability

• The logical theory Th(N, +) is decidable.
• Büchi showed that adding Vk(n) = ke, where e = max{i : ki|n}

maintains decidability.

Theorem 1
There exists an algorithm that, given a proposition P phrased using
only ∀, ∃, +, −, comparisons, logical operations, and indexing into
one or more automatic sequences, will decide the truth of P.

8/47

Decidability

• The logical theory Th(N, +) is decidable.
• Büchi showed that adding Vk(n) = ke, where e = max{i : ki|n}

maintains decidability.

Theorem 1
There exists an algorithm that, given a proposition P phrased using
only ∀, ∃, +, −, comparisons, logical operations, and indexing into
one or more automatic sequences, will decide the truth of P.

• Schaeffer and Shallit (2012) showed that this is possible for

k-automatic sequences.

• Hamoon Mousavi implemented the decision procedures in

Walnut (2016).

8/47

Define:

x = xb−1 · · · x0,

y = yb−1 · · · y0,

z = zb−1 · · · z0,

wi = zi − (xi + yi) for 0 ≤ i < b.

• Transition r → s

is of the form −rk + s.

• Example:

[0100]2 + [0110]2 = [1010]2.

Figure 2: Base-k adder automaton.

Example for the standard case

Goal
We need an automaton that reads in 3 inputs x, y, z in parallel, and
accepts if and only if x + y = z.

9/47

• Transition r → s

is of the form −rk + s.

• Example:

[0100]2 + [0110]2 = [1010]2.

Example for the standard case

Goal
We need an automaton that reads in 3 inputs x, y, z in parallel, and
accepts if and only if x + y = z.

Define:

x = xb−1 · · · x0,
y = yb−1 · · · y0,
z = zb−1 · · · z0,
wi = zi − (xi + yi) for 0 ≤ i < b.

Figure 2: Base-k adder automaton.

9/47

• Example:

[0100]2 + [0110]2 = [1010]2.

Example for the standard case

Goal
We need an automaton that reads in 3 inputs x, y, z in parallel, and
accepts if and only if x + y = z.

Define:

x = xb−1 · · · x0,
y = yb−1 · · · y0,
z = zb−1 · · · z0,
wi = zi − (xi + yi) for 0 ≤ i < b.

• Transition r → s

is of the form −rk + s.

Figure 2: Base-k adder automaton.

9/47

Example for the standard case

Goal
We need an automaton that reads in 3 inputs x, y, z in parallel, and
accepts if and only if x + y = z.

Define:

x = xb−1 · · · x0,
y = yb−1 · · · y0,
z = zb−1 · · · z0,
wi = zi − (xi + yi) for 0 ≤ i < b.

• Transition r → s

is of the form −rk + s.

• Example:

[0100]2 + [0110]2 = [1010]2.

Figure 2: Base-k adder automaton.

9/47

• Separate out the first transition:

wi−1ki−1 +

(cid:88)

wjkj = −rki

=⇒

wjkj = (rk − s)ki−1 − rki

0≤j<i−1

(cid:88)

0≤j<i−1

= −ski−1.

10/47

Example for the standard case

• Define state r such that reading wi−1 · · · w0 while in state r leads

to an accepting state iff (cid:80)

0≤j<i wjkj = −rki.

Example for the standard case

• Define state r such that reading wi−1 · · · w0 while in state r leads

to an accepting state iff (cid:80)

0≤j<i wjkj = −rki.

• Separate out the first transition:

wi−1ki−1 +

(cid:88)

wjkj = −rki

=⇒

0≤j<i−1
(cid:88)

0≤j<i−1

wjkj = (rk − s)ki−1 − rki

= −ski−1.

10/47

The adder automaton accepts the input wi−1wi−2 · · · w0, starting from

state (r, s), if and only if

(cid:88)

0≤j<i

qjwj = rqi−1 + sqi.

Naturally, the initial state must be (0, 0) to accept a valid addition.

Core Framework

Given:

α = [0; d1, d2, . . . ],
x = xk−1 · · · x0,
y = yk−1 · · · y0, and
z = zk−1 · · · z0.

Goal: recognize (x, y, z) s.t. x + y = z.
• w = wk−1 · · · w0,

wi = zi − (xi + yi) for 0 ≤ i < k.
• Automaton reads the pair (d, w).
• States are labelled (r, s).

11/47

Naturally, the initial state must be (0, 0) to accept a valid addition.

Core Framework

Given:

α = [0; d1, d2, . . . ],
x = xk−1 · · · x0,
y = yk−1 · · · y0, and
z = zk−1 · · · z0.

Goal: recognize (x, y, z) s.t. x + y = z.
• w = wk−1 · · · w0,

wi = zi − (xi + yi) for 0 ≤ i < k.
• Automaton reads the pair (d, w).
• States are labelled (r, s).

The adder automaton accepts the input wi−1wi−2 · · · w0, starting from
state (r, s), if and only if

(cid:88)

0≤j<i

qjwj = rqi−1 + sqi.

11/47

Core Framework

Given:

α = [0; d1, d2, . . . ],
x = xk−1 · · · x0,
y = yk−1 · · · y0, and
z = zk−1 · · · z0.

Goal: recognize (x, y, z) s.t. x + y = z.
• w = wk−1 · · · w0,

wi = zi − (xi + yi) for 0 ≤ i < k.
• Automaton reads the pair (d, w).
• States are labelled (r, s).

The adder automaton accepts the input wi−1wi−2 · · · w0, starting from
state (r, s), if and only if

(cid:88)

0≤j<i

qjwj = rqi−1 + sqi.

Naturally, the initial state must be (0, 0) to accept a valid addition.

11/47

The Adder

Figure 3: Ostrowski adder automaton.

12/47

Proof sketch:

• Similar construction to the standard base-k number system.

• Look at how transitions change the required sum from the

remaining input.

• Create corresponding destination states.

Main Result

Main Theorem
If the automaton is to process an input of length i: wi−1 · · · w0,
starting in the state (r, s), then meaningful transitions from (r, s)
are of the form wi−1 = r + sdi − t, and the destination state is (s, t).
Here, r, s, t ∈ {−1, 0, 1}.

13/47

Main Result

Main Theorem
If the automaton is to process an input of length i: wi−1 · · · w0,
starting in the state (r, s), then meaningful transitions from (r, s)
are of the form wi−1 = r + sdi − t, and the destination state is (s, t).
Here, r, s, t ∈ {−1, 0, 1}.

Proof sketch:

• Similar construction to the standard base-k number system.

• Look at how transitions change the required sum from the

remaining input.

• Create corresponding destination states.

13/47

• Upper bound:

• xj, yj = 0 for j < i − 1,

• [zi−2 · · · z0]α = qi−1 − 1.

• Lower bound:

• zj = 0 for j < i − 1,

• [xi−2 · · · x0]α = [yi−2 · · · y0]α = qi−1 − 1.

Proof: main result

After reading wi−1, the sum of the remaining input is bounded:

−2qi−1 + 2 ≤

(cid:88)

0≤j<i−1

qjwj ≤ qi−1 − 1.

14/47

Proof: main result

After reading wi−1, the sum of the remaining input is bounded:

−2qi−1 + 2 ≤

(cid:88)

0≤j<i−1

qjwj ≤ qi−1 − 1.

• Upper bound:

• xj, yj = 0 for j < i − 1,
• [zi−2 · · · z0]α = qi−1 − 1.

• Lower bound:

• zj = 0 for j < i − 1,
• [xi−2 · · · x0]α = [yi−2 · · · y0]α = qi−1 − 1.

14/47

For the upper bound on wi−1 we have

wi−1qi−1 ≤ rqi−1 + sqi + 2qi−1 − 2

≤ rqi−1 + s(diqi−1 + qi−2) + 2qi−1 − 2

≤ (r + sdi + 2)qi−1 + sqi−2 − 2.

We analyze this in two cases:

• s = 1, and

• s ∈ {−1, 0}.

Proof: main result

Separate out the immediate next transition:

−2qi−1 + 2 ≤ (rqi−1 + sqi) − wi−1qi−1 ≤ qi−1 − 1.

15/47

We analyze this in two cases:

• s = 1, and

• s ∈ {−1, 0}.

Proof: main result

Separate out the immediate next transition:

−2qi−1 + 2 ≤ (rqi−1 + sqi) − wi−1qi−1 ≤ qi−1 − 1.

For the upper bound on wi−1 we have

wi−1qi−1 ≤ rqi−1 + sqi + 2qi−1 − 2

≤ rqi−1 + s(diqi−1 + qi−2) + 2qi−1 − 2
≤ (r + sdi + 2)qi−1 + sqi−2 − 2.

15/47

Proof: main result

Separate out the immediate next transition:

−2qi−1 + 2 ≤ (rqi−1 + sqi) − wi−1qi−1 ≤ qi−1 − 1.

For the upper bound on wi−1 we have

wi−1qi−1 ≤ rqi−1 + sqi + 2qi−1 − 2

≤ rqi−1 + s(diqi−1 + qi−2) + 2qi−1 − 2
≤ (r + sdi + 2)qi−1 + sqi−2 − 2.

We analyze this in two cases:

• s = 1, and

• s ∈ {−1, 0}.

15/47

Since wi−1 = zi−1 − (xi−1 + yi−1), we have that wi−1 ≤ di.

Hence, for r ∈ {−1, 0, 1}, we have

wi−1 ≤ r + di + 1.

• For s ∈ {−1, 0}, we have

wi−1qi−1 ≤ (r + sdi + 2)qi−1 + sqi−2 − 2

< (r + sdi + 2)qi−1

=⇒ wi−1 ≤ r + sdi + 1.

Proof: main result

• For s = 1, we have

wi−1qi−1 ≤ (r + di + 2)qi−1 + qi−2 − 2.

16/47

Hence, for r ∈ {−1, 0, 1}, we have

wi−1 ≤ r + di + 1.

• For s ∈ {−1, 0}, we have

wi−1qi−1 ≤ (r + sdi + 2)qi−1 + sqi−2 − 2

< (r + sdi + 2)qi−1

=⇒ wi−1 ≤ r + sdi + 1.

Proof: main result

• For s = 1, we have

wi−1qi−1 ≤ (r + di + 2)qi−1 + qi−2 − 2.

Since wi−1 = zi−1 − (xi−1 + yi−1), we have that wi−1 ≤ di.

16/47

• For s ∈ {−1, 0}, we have

wi−1qi−1 ≤ (r + sdi + 2)qi−1 + sqi−2 − 2

< (r + sdi + 2)qi−1

=⇒ wi−1 ≤ r + sdi + 1.

Proof: main result

• For s = 1, we have

wi−1qi−1 ≤ (r + di + 2)qi−1 + qi−2 − 2.

Since wi−1 = zi−1 − (xi−1 + yi−1), we have that wi−1 ≤ di.
Hence, for r ∈ {−1, 0, 1}, we have

wi−1 ≤ r + di + 1.

16/47

Proof: main result

• For s = 1, we have

wi−1qi−1 ≤ (r + di + 2)qi−1 + qi−2 − 2.

Since wi−1 = zi−1 − (xi−1 + yi−1), we have that wi−1 ≤ di.
Hence, for r ∈ {−1, 0, 1}, we have

wi−1 ≤ r + di + 1.

• For s ∈ {−1, 0}, we have

wi−1qi−1 ≤ (r + sdi + 2)qi−1 + sqi−2 − 2

< (r + sdi + 2)qi−1

=⇒ wi−1 ≤ r + sdi + 1.

16/47

Therefore, we have the following bounds on wi−1.

r + sdi − 1 ≤ wi−1 ≤ r + sdi + 1.

Hence, all transitions are of the form r + sdi − t for t ∈ {−1, 0, 1}.

Proof: main result

For the lower bound:

wi−1qi−1 ≥ rqi−1 + sqi − qi−1 + 1

≥ rqi−1 + sdiqi−1 + sqi−2 − qi−1 + 1
≥ (r + sdi − 1)qi−1 + sqi−2 + 1

=⇒ wi−1 ≥ r + sdi − 1.

17/47

Hence, all transitions are of the form r + sdi − t for t ∈ {−1, 0, 1}.

Proof: main result

For the lower bound:

wi−1qi−1 ≥ rqi−1 + sqi − qi−1 + 1

≥ rqi−1 + sdiqi−1 + sqi−2 − qi−1 + 1
≥ (r + sdi − 1)qi−1 + sqi−2 + 1

=⇒ wi−1 ≥ r + sdi − 1.

Therefore, we have the following bounds on wi−1.

r + sdi − 1 ≤ wi−1 ≤ r + sdi + 1.

17/47

Proof: main result

For the lower bound:

wi−1qi−1 ≥ rqi−1 + sqi − qi−1 + 1

≥ rqi−1 + sdiqi−1 + sqi−2 − qi−1 + 1
≥ (r + sdi − 1)qi−1 + sqi−2 + 1

=⇒ wi−1 ≥ r + sdi − 1.

Therefore, we have the following bounds on wi−1.

r + sdi − 1 ≤ wi−1 ≤ r + sdi + 1.

Hence, all transitions are of the form r + sdi − t for t ∈ {−1, 0, 1}.

17/47

This gives us the transition function,

δ((r, s), r + sdi − t) = (s, t), for all r, s, t ∈ {−1, 0, 1}.

Proof: main result

Consider transition r + sdi − t from state (r, s). Separate out the
immediate next transition, we have that

(cid:88)

0≤j<i−1
(cid:88)

0≤j<i−1

qjwj + wi−1qi−1 = rqi−1 + sqi

qjwj = rqi−1 + sqi − (r + sdi − t)qi−1

= s(diqi−1 + qi−2) − (sdi − t)qi−1
= sqi−2 + tqi−1.

18/47

Proof: main result

Consider transition r + sdi − t from state (r, s). Separate out the
immediate next transition, we have that

(cid:88)

0≤j<i−1
(cid:88)

0≤j<i−1

qjwj + wi−1qi−1 = rqi−1 + sqi

qjwj = rqi−1 + sqi − (r + sdi − t)qi−1

= s(diqi−1 + qi−2) − (sdi − t)qi−1
= sqi−2 + tqi−1.

This gives us the transition function,

δ((r, s), r + sdi − t) = (s, t), for all r, s, t ∈ {−1, 0, 1}.

18/47

Why not for all α?

• An adder in Walnut reads 3 inputs.

• For quadratic irrational α, the c.f. is ultimately periodic.

Example

The Fibonacci numeration system has α = 1/φ2 = [0; 2, 1], the

preperiod 0, 2, and the period 1. The following command generates

the required automata.

ost fib [0 2] [1];

Now we can use the new system in predicates like usual:

eval test "?msd_fib <predicate>";

Walnut implementation

We implement the adder for the case where α is a quadratic
irrational.

19/47

• An adder in Walnut reads 3 inputs.

• For quadratic irrational α, the c.f. is ultimately periodic.

Example

The Fibonacci numeration system has α = 1/φ2 = [0; 2, 1], the

preperiod 0, 2, and the period 1. The following command generates

the required automata.

ost fib [0 2] [1];

Now we can use the new system in predicates like usual:

eval test "?msd_fib <predicate>";

Walnut implementation

We implement the adder for the case where α is a quadratic
irrational.

Why not for all α?

19/47

• For quadratic irrational α, the c.f. is ultimately periodic.

Example

The Fibonacci numeration system has α = 1/φ2 = [0; 2, 1], the

preperiod 0, 2, and the period 1. The following command generates

the required automata.

ost fib [0 2] [1];

Now we can use the new system in predicates like usual:

eval test "?msd_fib <predicate>";

Walnut implementation

We implement the adder for the case where α is a quadratic
irrational.

Why not for all α?

• An adder in Walnut reads 3 inputs.

19/47

Example

The Fibonacci numeration system has α = 1/φ2 = [0; 2, 1], the

preperiod 0, 2, and the period 1. The following command generates

the required automata.

ost fib [0 2] [1];

Now we can use the new system in predicates like usual:

eval test "?msd_fib <predicate>";

Walnut implementation

We implement the adder for the case where α is a quadratic
irrational.

Why not for all α?

• An adder in Walnut reads 3 inputs.

• For quadratic irrational α, the c.f. is ultimately periodic.

19/47

Walnut implementation

We implement the adder for the case where α is a quadratic
irrational.

Why not for all α?

• An adder in Walnut reads 3 inputs.

• For quadratic irrational α, the c.f. is ultimately periodic.

Example
The Fibonacci numeration system has α = 1/φ2 = [0; 2, 1], the
preperiod 0, 2, and the period 1. The following command generates
the required automata.

ost fib [0 2] [1];

Now we can use the new system in predicates like usual:

eval test "?msd_fib <predicate>";

19/47

Applications

We apply the developed procedures to several problems in
combinatorics on words.

1. Repetition threshold for balanced words.

2. Critical exponent of rich words.

3. Avoiding antisquares in binary words.

4. Deciding properties of Lucas words.

20/47

Period

The word w = alfalfa has three periods: 3, 6, and 7. The

corresponding exponents are 7/3, 7/6, and 1.

Critical exponent

The critical exponent of an infinite word w, denoted E(w), is the

supremum of the set of all e such that there exists a nonempty

factor of w with exponent e.

Balanced words

Balanced word
A word w over Σ is balanced if, for all equal-length pair of factors
u, v of w, we have ||u|a − |v|a| ≤ 1 for all letters a.

21/47

Critical exponent

The critical exponent of an infinite word w, denoted E(w), is the

supremum of the set of all e such that there exists a nonempty

factor of w with exponent e.

Balanced words

Balanced word
A word w over Σ is balanced if, for all equal-length pair of factors
u, v of w, we have ||u|a − |v|a| ≤ 1 for all letters a.

Period
The word w = alfalfa has three periods: 3, 6, and 7. The
corresponding exponents are 7/3, 7/6, and 1.

21/47

Balanced words

Balanced word
A word w over Σ is balanced if, for all equal-length pair of factors
u, v of w, we have ||u|a − |v|a| ≤ 1 for all letters a.

Period
The word w = alfalfa has three periods: 3, 6, and 7. The
corresponding exponents are 7/3, 7/6, and 1.

Critical exponent
The critical exponent of an infinite word w, denoted E(w), is the
supremum of the set of all e such that there exists a nonempty
factor of w with exponent e.

21/47

Previous work

Rampersad et al. (2018).

• Constructed infinite balanced words xk over Σk for 3 ≤ k ≤ 10

using cα and a characterization by Hubert.

• Computed E(x3) and E(x4).

• Proved that x3, x4 achieve the minimum possible repetition.

Balanced words

Sturmian words

A Sturmian word, denoted by cα is produced as the limit of the
sequence of standard words sn defined as follows:

s0 = 0,

s1 = 0d1−11,

sn = sdn

n−1sn−2 for n ≥ 2,

where [d0, d1, d2, . . .] is the continued fraction expansion of α.

22/47

Balanced words

Sturmian words

A Sturmian word, denoted by cα is produced as the limit of the
sequence of standard words sn defined as follows:

s0 = 0,

s1 = 0d1−11,

sn = sdn

n−1sn−2 for n ≥ 2,

where [d0, d1, d2, . . .] is the continued fraction expansion of α.

Previous work

Rampersad et al. (2018).

• Constructed infinite balanced words xk over Σk for 3 ≤ k ≤ 10

using cα and a characterization by Hubert.

• Computed E(x3) and E(x4).
• Proved that x3, x4 achieve the minimum possible repetition.

22/47

Conjecture (Rampersad et al.)

E(xk) =

, for k ≥ 5.

k − 2

k − 3

We resolve the conjecture for k ≤ 8.

c.f.
[0; 2]
[0; 2, 1]
[0; 2]
[0; 1, 2, 1, 1, 1, 1, 1, 2]
[0; 1, 1, 3, 1, 2, 1]
[0; 1, 3, 1, 2]
[0; 1, 2, 3, 2]
[0; 1, 4, 2, 3]

23/47

Balanced words

k
3
4
5
6
7
8
9
10

α
√

2 − 1

1/ϕ2
√

2 − 1
√
(78 − 2
√
(63 −
√
(23 +
√
(23 −
(109 +

6)/101
10)/107
2)/31
2)/31
√
13)/138

Balanced words

k
3
4
5
6
7
8
9
10

α
√

2 − 1

1/ϕ2
√

2 − 1
√
(78 − 2
√
(63 −
√
(23 +
√
(23 −
(109 +

6)/101
10)/107
2)/31
2)/31
√
13)/138

c.f.
[0; 2]
[0; 2, 1]
[0; 2]
[0; 1, 2, 1, 1, 1, 1, 1, 2]
[0; 1, 1, 3, 1, 2, 1]
[0; 1, 3, 1, 2]
[0; 1, 2, 3, 2]
[0; 1, 4, 2, 3]

Conjecture (Rampersad et al.)

k − 2
k − 3
We resolve the conjecture for k ≤ 8.

E(xk) =

, for k ≥ 5.

23/47

Observation

The DFAO are small in size if we do everything in LSD-first notation.

Balanced words

The words xk are Ostrowski-automatic. To determine the critical
exponent:

• Construct a DFAO producing xk.

• Assert with first-order predicates that the maximum possible

exponent of a factor in xk is (k − 2)/(k − 3).

24/47

Balanced words

The words xk are Ostrowski-automatic. To determine the critical
exponent:

• Construct a DFAO producing xk.

• Assert with first-order predicates that the maximum possible

exponent of a factor in xk is (k − 2)/(k − 3).

Observation

The DFAO are small in size if we do everything in LSD-first notation.

24/47

1. ost ns6 [0 1 2 1 1] [1 1 1 2];

2. There exists a factor that has exponent 4/3.

eval CritExp "?lsd_ns6 Ei,p

(i>=1) & (p>=1) & (Aj (3*j<p) =>

X6[i+j] = X6[i+j+p])";

3. There does not exist a factor that has exponent greater than 4/3.

eval CritExp "?lsd_ns6 Ẽi,p

(i>=1) & (p>=1) &

(Aj (3*j<=p) => X6[i+j] = X6[i+j+p])";

Commands

We create the numeration system and assert two first-order
statements. Example for x6:

25/47

2. There exists a factor that has exponent 4/3.

eval CritExp "?lsd_ns6 Ei,p

(i>=1) & (p>=1) & (Aj (3*j<p) =>

X6[i+j] = X6[i+j+p])";

3. There does not exist a factor that has exponent greater than 4/3.

eval CritExp "?lsd_ns6 Ẽi,p

(i>=1) & (p>=1) &

(Aj (3*j<=p) => X6[i+j] = X6[i+j+p])";

Commands

We create the numeration system and assert two first-order
statements. Example for x6:

1. ost ns6 [0 1 2 1 1] [1 1 1 2];

25/47

3. There does not exist a factor that has exponent greater than 4/3.

eval CritExp "?lsd_ns6 Ẽi,p

(i>=1) & (p>=1) &

(Aj (3*j<=p) => X6[i+j] = X6[i+j+p])";

Commands

We create the numeration system and assert two first-order
statements. Example for x6:

1. ost ns6 [0 1 2 1 1] [1 1 1 2];

2. There exists a factor that has exponent 4/3.
eval CritExp "?lsd_ns6 Ei,p

(i>=1) & (p>=1) & (Aj (3*j<p) =>
X6[i+j] = X6[i+j+p])";

25/47

Commands

We create the numeration system and assert two first-order
statements. Example for x6:

1. ost ns6 [0 1 2 1 1] [1 1 1 2];

2. There exists a factor that has exponent 4/3.
eval CritExp "?lsd_ns6 Ei,p

(i>=1) & (p>=1) & (Aj (3*j<p) =>
X6[i+j] = X6[i+j+p])";

3. There does not exist a factor that has exponent greater than 4/3.

eval CritExp "?lsd_ns6 Ẽi,p

(i>=1) & (p>=1) &
(Aj (3*j<=p) => X6[i+j] = X6[i+j+p])";

25/47

Commands

Both predicates produce the true automaton for all 5 ≤ k ≤ 8,
proving the result.

k
5
6
7
8
9
10

States Memory
24
210
591
781
780
1458

2 GB
40 GB
150 GB
360 GB
—
—

Time
30 seconds
5 minutes
45 minutes
2 hours
—
—

Table 1: Computational statistics.

26/47

Factors: balanced words

Factors achieving the critical exponent.

• The factor of x6 = 1203410530214 · · · , x6[7..10] = 0530, has

exponent 4/3.

• The factor of x7 = 2031405216041 · · · , x7[2..6] = 03140, has

exponent 5/4.

• The factor of x8 = 2340526713254 · · · , x8[1..6] = 234052, has

exponent 6/5.

27/47

Examples

• The word 00010110 is rich – contains 8 distinct nonempty

palindromes: 0, 00, 000, 1, 010, 101, 11, 0110.

• The word 00101100 is not rich – only 7 distinct palindromes.

Problem

k-letter alphabet?

What is the repetition threshold for infinite rich words over a

Repetitions in infinite rich words

Rich words

• A finite word w is palindrome-rich, or simply rich if it contains

|w| nonempty distinct palindromic factors.

• An infinite word is rich if all of its factors are rich.

28/47

Problem

k-letter alphabet?

What is the repetition threshold for infinite rich words over a

Repetitions in infinite rich words

Rich words

• A finite word w is palindrome-rich, or simply rich if it contains

|w| nonempty distinct palindromic factors.

• An infinite word is rich if all of its factors are rich.

Examples

• The word 00010110 is rich – contains 8 distinct nonempty

palindromes: 0, 00, 000, 1, 010, 101, 11, 0110.

• The word 00101100 is not rich – only 7 distinct palindromes.

28/47

Repetitions in infinite rich words

Rich words

• A finite word w is palindrome-rich, or simply rich if it contains

|w| nonempty distinct palindromic factors.

• An infinite word is rich if all of its factors are rich.

Examples

• The word 00010110 is rich – contains 8 distinct nonempty

palindromes: 0, 00, 000, 1, 010, 101, 11, 0110.

• The word 00101100 is not rich – only 7 distinct palindromes.

Problem

What is the repetition threshold for infinite rich words over a
k-letter alphabet?

28/47

• Pelantová and Starosta (2013) showed that every infinite rich

word contains a square, implying that the repetition threshold is

greater than 2.

• Vesti gave upper and lower bounds on the length of the longest

square-free rich words (2017). He also proposed the open

problem of determining the repetition threshold.

Our contributions

• We make the first progress on Vesti’s problem by constructing a

binary word that achieves the repetition threshold.

• Our approach is computation-based and utilizes the decision

procedures we implemented in Walnut.

Rich words

Known results

29/47

• Vesti gave upper and lower bounds on the length of the longest

square-free rich words (2017). He also proposed the open

problem of determining the repetition threshold.

Our contributions

• We make the first progress on Vesti’s problem by constructing a

binary word that achieves the repetition threshold.

• Our approach is computation-based and utilizes the decision

procedures we implemented in Walnut.

Rich words

Known results

• Pelantová and Starosta (2013) showed that every infinite rich

word contains a square, implying that the repetition threshold is
greater than 2.

29/47

Our contributions

• We make the first progress on Vesti’s problem by constructing a

binary word that achieves the repetition threshold.

• Our approach is computation-based and utilizes the decision

procedures we implemented in Walnut.

Rich words

Known results

• Pelantová and Starosta (2013) showed that every infinite rich

word contains a square, implying that the repetition threshold is
greater than 2.

• Vesti gave upper and lower bounds on the length of the longest

square-free rich words (2017). He also proposed the open
problem of determining the repetition threshold.

29/47

Rich words

Known results

• Pelantová and Starosta (2013) showed that every infinite rich

word contains a square, implying that the repetition threshold is
greater than 2.

• Vesti gave upper and lower bounds on the length of the longest

square-free rich words (2017). He also proposed the open
problem of determining the repetition threshold.

Our contributions

• We make the first progress on Vesti’s problem by constructing a

binary word that achieves the repetition threshold.

• Our approach is computation-based and utilizes the decision

procedures we implemented in Walnut.

29/47

Theorem

The infinite word r = τ (φω(0)) = 00100110010 · · · is rich, and has

the critical exponent 2 +

√

2

2 .

Remark: Currie et al. have proved that our word achieves the

repetition threshold.

Constructing the word

Morphisms

φ:

0 (cid:55)→ 01
1 (cid:55)→ 02
2 (cid:55)→ 022

τ :

0 (cid:55)→ 0
1 (cid:55)→ 01
2 (cid:55)→ 011

30/47

Remark: Currie et al. have proved that our word achieves the

repetition threshold.

Constructing the word

Morphisms

φ:

0 (cid:55)→ 01
1 (cid:55)→ 02
2 (cid:55)→ 022

τ :

0 (cid:55)→ 0
1 (cid:55)→ 01
2 (cid:55)→ 011

Theorem
The infinite word r = τ (φω(0)) = 00100110010 · · · is rich, and has
the critical exponent 2 +

√
2
2 .

30/47

Constructing the word

Morphisms

φ:

0 (cid:55)→ 01
1 (cid:55)→ 02
2 (cid:55)→ 022

τ :

0 (cid:55)→ 0
1 (cid:55)→ 01
2 (cid:55)→ 011

Theorem
The infinite word r = τ (φω(0)) = 00100110010 · · · is rich, and has
the critical exponent 2 +

√
2
2 .

Remark: Currie et al. have proved that our word achieves the
repetition threshold.

30/47

The word r might be Pell-automatic.

• We require an automaton producing the word r for Walnut to

understand predicates involving r.

• We create the adder automaton using the following command:

ost pell [0] [2];

Constructing The Automaton

Observation
The lengths Li = |τ (φi(0))| follow the recurrence relation:
L0 = 1, L1 = 3, and Li = 2Li−1 + Li−2 for all i ≥ 2.

31/47

• We require an automaton producing the word r for Walnut to

understand predicates involving r.

• We create the adder automaton using the following command:

ost pell [0] [2];

Constructing The Automaton

Observation
The lengths Li = |τ (φi(0))| follow the recurrence relation:
L0 = 1, L1 = 3, and Li = 2Li−1 + Li−2 for all i ≥ 2.

The word r might be Pell-automatic.

31/47

Constructing The Automaton

Observation
The lengths Li = |τ (φi(0))| follow the recurrence relation:
L0 = 1, L1 = 3, and Li = 2Li−1 + Li−2 for all i ≥ 2.

The word r might be Pell-automatic.

• We require an automaton producing the word r for Walnut to

understand predicates involving r.

• We create the adder automaton using the following command:

ost pell [0] [2];

31/47

• An induction based proof verifies that this DFAO produces the

same word as τ (φω(0)).

Figure 4: Automaton for the infinite word r.

Constructing the DFAO

• We construct the DFAO producing the word r using the L*

algorithm by Dana Angluin (1987).

32/47

Figure 4: Automaton for the infinite word r.

Constructing the DFAO

• We construct the DFAO producing the word r using the L*

algorithm by Dana Angluin (1987).

• An induction based proof verifies that this DFAO produces the

same word as τ (φω(0)).

32/47

Constructing the DFAO

• We construct the DFAO producing the word r using the L*

algorithm by Dana Angluin (1987).

• An induction based proof verifies that this DFAO produces the

same word as τ (φω(0)).

Figure 4: Automaton for the infinite word r.

32/47

Fundamental predicates

Length-n factors of R starting at indices i and j are equal.

FactorEq(i, j, n)
∀k (k < n) =⇒ R[i + k] = R[j + k]

Length-n factor of R starting at index i is a palindrome.

Palindrome(i, n)
∀j ∀k (k < n) =⇒ R[i + k] = R[n − 1 − k]

The word R[i..i + m − 1] occurs in the word R[j..j + n − 1].

Occurs(i, j, m, n)
(m ≤ n) ∧ (∃k (k + m ≤ n) ∧ FactorEq(i, j + k, m))

33/47

Fundamental predicates

Length-n factors of R starting at indices i and j are equal.

FactorEq(i, j, n)
∀k (k < n) =⇒ R[i + k] = R[j + k]

Length-n factor of R starting at index i is a palindrome.

Palindrome(i, n)
∀j ∀k (k < n) =⇒ R[i + k] = R[n − 1 − k]

67 states

27 states

The word R[i..i + m − 1] occurs in the word R[j..j + n − 1].

Occurs(i, j, m, n)
(m ≤ n) ∧ (∃k (k + m ≤ n) ∧ FactorEq(i, j + k, m))

1715 states

33/47

Theorem

(Glen et al.) A finite word w is rich if and only if every prefix of w

has a unioccurrent palindromic suffix.

Verifying richness

Fact

An infinite word is rich if and only if all its factors are rich.
We could also look at only the prefixes instead of all factors.

34/47

Verifying richness

Fact

An infinite word is rich if and only if all its factors are rich.
We could also look at only the prefixes instead of all factors.

Theorem

(Glen et al.) A finite word w is rich if and only if every prefix of w
has a unioccurrent palindromic suffix.

34/47

Verifying richness

Figure 5: Constructing the predicate RichFactor(i, n).

RichFactor(i, n):

35/47

Verifying richness

Figure 5: Constructing the predicate RichFactor(i, n).

RichFactor(i, n): ∀m, (1 ≤ m < n) =⇒ (∃j, (i ≤ j < i + m)∧

35/47

Verifying richness

Figure 5: Constructing the predicate RichFactor(i, n).

RichFactor(i, n): ∀m, (1 ≤ m < n) =⇒ (∃j, (i ≤ j < i + m)∧

Palindrome(j, i + m − j)

35/47

Verifying richness

Figure 5: Constructing the predicate RichFactor(i, n).

RichFactor(i, n): ∀m, (1 ≤ m < n) =⇒ (∃j, (i ≤ j < i + m)∧
Palindrome(j, i + m − j) ∧ ¬Occurs(j, i, i + m − j, m − 1))

35/47

Verifying richness

To determine if r is rich, we check if all its prefixes are rich.

R_is_Rich
∀n RichFactor(0, n).

• In Walnut, this predicate evaluates to true.

• Conclusion – The infinite word r is rich.

36/47

Compute the critical exponent as the limit of a monotonic

expression for exponents.

Solution

Overview

• Compute periods of high powers (≥ 5/2).

• Compute the maximal lengths associated with the high-power

periods above.

Critical exponent

Problem

It is difficult to write a first-order predicate to determine the critical
exponent because it is an irrational number.

37/47

Overview

• Compute periods of high powers (≥ 5/2).

• Compute the maximal lengths associated with the high-power

periods above.

Critical exponent

Problem

It is difficult to write a first-order predicate to determine the critical
exponent because it is an irrational number.

Solution

Compute the critical exponent as the limit of a monotonic
expression for exponents.

37/47

Critical exponent

Problem

It is difficult to write a first-order predicate to determine the critical
exponent because it is an irrational number.

Solution

Compute the critical exponent as the limit of a monotonic
expression for exponents.

Overview

• Compute periods of high powers (≥ 5/2).

• Compute the maximal lengths associated with the high-power

periods above.

37/47

Critical exponent

Computing the critical exponent

First, compute periods p such that the word r has factors with period
p and exponent > 5/2.

HighPowerPeriods(p)
(p ≥ 1) ∧ (∃i∀j (2j ≤ 3p) =⇒ R[i + j] = R[i + j + p]).

Figure 6: Automaton for the predicate HighPowerPeriods.

38/47

Compute pairs (n, p) where p satisfies HighPowerPeriods and

n + p is the longest length of any factor with period p.

HighestPowers(n, p)

HighPowerPeriods(p)∧

MaximalReps(n, p)∧

(∀m MaximalReps(m, p) =⇒ m ≤ n).

Critical exponent

Compute pairs (n, p) such that r has a factor of length n + p with
period p, which cannot be extended with the same period.

MaximalReps(n, p)
∃i(∀j (j < n) =⇒ R[i + j] = R[i + j + p]) ∧ (R[i + n] (cid:54)= R[i + n + p]).

17 states

39/47

Critical exponent

Compute pairs (n, p) such that r has a factor of length n + p with
period p, which cannot be extended with the same period.

MaximalReps(n, p)
∃i(∀j (j < n) =⇒ R[i + j] = R[i + j + p]) ∧ (R[i + n] (cid:54)= R[i + n + p]).

17 states

Compute pairs (n, p) where p satisfies HighPowerPeriods and
n + p is the longest length of any factor with period p.

HighestPowers(n, p)

HighPowerPeriods(p)∧
MaximalReps(n, p)∧
(∀m MaximalReps(m, p) =⇒ m ≤ n).

39/47

This automaton accepts pairs (n, p) of the following formats:

1. (cid:0)0

0

2. (cid:0)0

0

(cid:1)∗(cid:0)2

(cid:1)(cid:0)0

(cid:1)(cid:0)2

(cid:1)(cid:0)0

(cid:1)(cid:8)(cid:0)2

(cid:1)(cid:0)0

(cid:1)(cid:9)∗

(cid:1)∗(cid:0)2

(cid:1)(cid:0)0

(cid:1)(cid:0)2

(cid:1)(cid:0)0

(cid:1)(cid:8)(cid:0)2

(cid:1)(cid:0)0

(cid:1)(cid:9)∗(cid:0)1

1

1

1

1

0

0

0

0

0

0

0

0

,

(cid:1).

0

Critical exponent

Figure 7: Automaton for the predicate HighestPowers.

40/47

Critical exponent

Figure 7: Automaton for the predicate HighestPowers.

This automaton accepts pairs (n, p) of the following formats:

1. (cid:0)0
2. (cid:0)0

0

0

(cid:1)∗(cid:0)2
1
(cid:1)∗(cid:0)2
1

(cid:1)(cid:0)0
1
(cid:1)(cid:0)0
1

(cid:1)(cid:0)2
0
(cid:1)(cid:0)2
0

(cid:1)(cid:0)0
0
(cid:1)(cid:0)0
0

(cid:1)(cid:8)(cid:0)2
0
(cid:1)(cid:8)(cid:0)2
0

(cid:1)(cid:0)0
0
(cid:1)(cid:0)0
0

(cid:1)(cid:9)∗

,
(cid:1)(cid:9)∗(cid:0)1
0

(cid:1).

40/47

Critical exponent

• Case 1: (cid:0)0

(cid:1)∗(cid:0)2
1
0

(cid:1)(cid:0)0
1

(cid:1)(cid:0)2
0

(cid:1)(cid:0)0
0

(cid:1)(cid:9)∗
(cid:1)(cid:0)0
(cid:1)(cid:8)(cid:0)2
0
0

, corresponds to:

n = 2

(cid:88)

1≤i≤k

P2i = P2k+1 − 1, p = P2k + P2k−1

• Case 2: (cid:0)0

0

(cid:1)∗(cid:0)2
1

(cid:1)(cid:0)0
1

(cid:1)(cid:8)(cid:0)2
(cid:1)(cid:0)0
(cid:1)(cid:0)2
0
0
0

(cid:1)(cid:0)0
0

(cid:1)(cid:9)∗(cid:0)1
0

(cid:1), corresponds to:

n = 1 + 2

(cid:88)

1≤i≤k

P2i+1 = P2k+2 − 1, p = P2k+1 + P2k

41/47

This expression is increasing with m, and tends to 2 +

2/2 as

m → ∞. Thus, the critical exponent,

√

Pm+2 + Pm+1 + Pm − 1

e =

Pm+1 + Pm

Pm+1 − 1

Pm+1 + Pm

.

= 2 +

E(r) = 2 +

√

2

.

2

Critical exponent

Substituting m = 2k − 1 in case 1, and m = 2k in case 2, we notice
that the expressions for the exponent coincide:

42/47

This expression is increasing with m, and tends to 2 +

2/2 as

m → ∞. Thus, the critical exponent,

√

E(r) = 2 +

√

2

.

2

42/47

Critical exponent

Substituting m = 2k − 1 in case 1, and m = 2k in case 2, we notice
that the expressions for the exponent coincide:

e =

Pm+2 + Pm+1 + Pm − 1
Pm+1 + Pm
Pm+1 − 1
Pm+1 + Pm

.

= 2 +

Critical exponent

Substituting m = 2k − 1 in case 1, and m = 2k in case 2, we notice
that the expressions for the exponent coincide:

e =

Pm+2 + Pm+1 + Pm − 1
Pm+1 + Pm
Pm+1 − 1
Pm+1 + Pm

.

= 2 +

This expression is increasing with m, and tends to 2 +
m → ∞. Thus, the critical exponent,

√

2/2 as

E(r) = 2 +

√

2
2

.

42/47

• Example: 00101101.

• Meaningful only for the binary alphabet.

Contribution

We construct an infinite binary word that avoids as many

antisquares as possible and has a small critical exponent.

Antisquare avoidance

Definition
Antisquare: a finite word xx(cid:48) where x(cid:48) is the binary complement of x.

43/47

• Meaningful only for the binary alphabet.

Contribution

We construct an infinite binary word that avoids as many

antisquares as possible and has a small critical exponent.

Antisquare avoidance

Definition
Antisquare: a finite word xx(cid:48) where x(cid:48) is the binary complement of x.

• Example: 00101101.

43/47

Antisquare avoidance

Definition
Antisquare: a finite word xx(cid:48) where x(cid:48) is the binary complement of x.

• Example: 00101101.

• Meaningful only for the binary alphabet.

Contribution

We construct an infinite binary word that avoids as many
antisquares as possible and has a small critical exponent.

43/47

Claim

The infinite word w = τ (ϕω(0)) does not have antisquares other

than 01 and 10, and has a small critical exponent.

Construction

Morphisms

ϕ:

0 (cid:55)→ 001
1 (cid:55)→ 01,

τ :

0 (cid:55)→ 0001
1 (cid:55)→ 01.

44/47

Construction

Morphisms

ϕ:

0 (cid:55)→ 001
1 (cid:55)→ 01,

τ :

0 (cid:55)→ 0001
1 (cid:55)→ 01.

Claim
The infinite word w = τ (ϕω(0)) does not have antisquares other
than 01 and 10, and has a small critical exponent.

44/47

Construction

Fibonacci automaton producing the word.

Figure 8: DFAO computing the infinite word w avoiding antisquares.

45/47

• AntisqLengths accepts only 1 as the input

⇒ only antisquares: 01 and 10.

• E(w) = 2 + φ. Computed using Walnut.

We claim that this is the repetition threshold for infinite binary

words avoiding antisquares of length > 2.

Absence of antisquares

The word w does not contain antisquares other than 01 and 10.

AntisqLengths(p)
(p >= 1) ∧ (∀ (j < p) W[i + j] (cid:54)= W[i + j + p]).

46/47

⇒ only antisquares: 01 and 10.

• E(w) = 2 + φ. Computed using Walnut.

We claim that this is the repetition threshold for infinite binary

words avoiding antisquares of length > 2.

Absence of antisquares

The word w does not contain antisquares other than 01 and 10.

AntisqLengths(p)
(p >= 1) ∧ (∀ (j < p) W[i + j] (cid:54)= W[i + j + p]).

• AntisqLengths accepts only 1 as the input

46/47

• E(w) = 2 + φ. Computed using Walnut.

We claim that this is the repetition threshold for infinite binary

words avoiding antisquares of length > 2.

Absence of antisquares

The word w does not contain antisquares other than 01 and 10.

AntisqLengths(p)
(p >= 1) ∧ (∀ (j < p) W[i + j] (cid:54)= W[i + j + p]).

• AntisqLengths accepts only 1 as the input

⇒ only antisquares: 01 and 10.

46/47

Absence of antisquares

The word w does not contain antisquares other than 01 and 10.

AntisqLengths(p)
(p >= 1) ∧ (∀ (j < p) W[i + j] (cid:54)= W[i + j + p]).

• AntisqLengths accepts only 1 as the input

⇒ only antisquares: 01 and 10.

• E(w) = 2 + φ. Computed using Walnut.

We claim that this is the repetition threshold for infinite binary
words avoiding antisquares of length > 2.

46/47

1. Implementing the 4-input adder that also reads the partial

2. Generalizing the procedures to higher-order numeration

quotients in parallel.

systems.

qi = qi−1 + qi−2

qi = aqi−1 + qi−2

qi =

(cid:88)

ajqj

i−n≤j<i

(Fibonacci)

(Ostrowski)

(Higher-order generalized)

3. An easier way to resolve the repetition threshold conjecture for

balanced words. New ideas by Pelantová et al. regarding

complementary symmetric Rote words.

4. Construct infinite rich words over larger alphabets that achieve

the repetition threshold.

Further directions

47/47

2. Generalizing the procedures to higher-order numeration

systems.

qi = qi−1 + qi−2

qi = aqi−1 + qi−2

qi =

(cid:88)

ajqj

i−n≤j<i

(Fibonacci)

(Ostrowski)

(Higher-order generalized)

3. An easier way to resolve the repetition threshold conjecture for

balanced words. New ideas by Pelantová et al. regarding

complementary symmetric Rote words.

4. Construct infinite rich words over larger alphabets that achieve

the repetition threshold.

Further directions

1. Implementing the 4-input adder that also reads the partial

quotients in parallel.

47/47

3. An easier way to resolve the repetition threshold conjecture for

balanced words. New ideas by Pelantová et al. regarding

complementary symmetric Rote words.

4. Construct infinite rich words over larger alphabets that achieve

the repetition threshold.

Further directions

1. Implementing the 4-input adder that also reads the partial

quotients in parallel.

2. Generalizing the procedures to higher-order numeration

systems.

qi = qi−1 + qi−2
qi = aqi−1 + qi−2
(cid:88)

qi =

ajqj

i−n≤j<i

(Fibonacci)

(Ostrowski)

(Higher-order generalized)

47/47

4. Construct infinite rich words over larger alphabets that achieve

the repetition threshold.

Further directions

1. Implementing the 4-input adder that also reads the partial

quotients in parallel.

2. Generalizing the procedures to higher-order numeration

systems.

qi = qi−1 + qi−2
qi = aqi−1 + qi−2
(cid:88)

qi =

ajqj

(Fibonacci)

(Ostrowski)

(Higher-order generalized)

i−n≤j<i

3. An easier way to resolve the repetition threshold conjecture for

balanced words. New ideas by Pelantová et al. regarding
complementary symmetric Rote words.

47/47

Further directions

1. Implementing the 4-input adder that also reads the partial

quotients in parallel.

2. Generalizing the procedures to higher-order numeration

systems.

qi = qi−1 + qi−2
qi = aqi−1 + qi−2
(cid:88)

qi =

ajqj

(Fibonacci)

(Ostrowski)

(Higher-order generalized)

i−n≤j<i

3. An easier way to resolve the repetition threshold conjecture for

balanced words. New ideas by Pelantová et al. regarding
complementary symmetric Rote words.

4. Construct infinite rich words over larger alphabets that achieve

the repetition threshold.

47/47

