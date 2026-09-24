# Decision Algorithms

## for Ostrowski-Automatic Sequences

Aseem Baranwal <u>Supervised by Jeffrey Shallit</u> School of Computer Science University of Waterloo

## Acknowledgements

This work would not have been possible without

- Jeffrey Shallit,
- Luke Schaeffer,
- Hamoon Mousavi,
- Narad Rampersad, and
- many others for discussions, feedback and reviews.
1/47

## What is this about?

- We extend the notion of *k*-automatic sequences (Schaeffer, Shallit, Mousavi, Du, Allouche, Rowland) to Ostrowski-automatic sequences
- We develop a procedure to computationally decide certain combinatorial and enumeration questions about these sequences that can be expressed as predicates in first-order logic.
2/47

## Preliminaries

Numeration system A numeration system is a triple *N* = (*; L; fN*)

- a finite alphabet
3/47

## Preliminaries

Numeration system A numeration system is a triple *N* = (*; L; fN*)

- a finite alphabet
- a language *L*
3/47

## Preliminaries

Numeration system A numeration system is a triple *N* = (*; L; fN*)

- a finite alphabet
- a language *L*
- an onto function *fN*: *!* N
3/47

## Preliminaries

Numeration system A numeration system is a triple *N* = (*; L; fN*)

- a finite alphabet
- a language *L*
- an onto function *fN*: *!* N
3/47

## Preliminaries

Numeration system A numeration system is a triple *N* = (*; L; fN*)

- a finite alphabet
- a language *L*
- an onto function *fN*: *!* N
*w 2 L* is a representation for *N* 0 if *fN*(*w*) = *N*. Notation: [*w*]*N*= *fN*(*w*).

3/47

## Preliminaries

Numeration system A numeration system is a triple *N* = (*; L; fN*)

- a finite alphabet
- a language *L*
- an onto function *fN*: *!* N
*w 2 L* is a representation for *N* 0 if *fN*(*w*) = *N*. Notation: [*w*]*N*= *fN*(*w*). Example Standard base-*b* number system: (*b;* *b* *; fb*). X *f* *b*= [*an* 1*an* 2*a₀*]*b*= *aib* *i* *:* 0 *i<n*

e.g.: [31]8= [25]10.
3/47

## Preliminaries

Continued fraction <u>1</u> Notation: = [*d₀*;*d₁; d₂; : : :*], if = *d₀* +. <u>1</u> *d₁* + *d₂* +

4/47

||Preliminaries||
|---|---|---|
||Continued fraction 1 Notation: = [d₀; d₁; d₂; : : :], if = d₀ +. 1 d₁ + d₂ + Examples • The golden ratio ’ = [1] = [1; 1; 1; : : :].||
|||4/47|
||Continued fraction 1 Notation: = [d₀; d₁; d₂; : : :], if = d₀ +. 1 d₁ + d₂ + Examples • The golden ratio ’ = [1] = [1; 1; 1; : : :]. • e = [2; 1; 2; 1; 1; 4; 1; 1; 6; : : :].||
|||4/47|

||Preliminaries||
|---|---|---|
||Continued fraction 1 Notation: = [d₀; d₁; d₂; : : :], if = d₀ +. 1 d₁ + d₂ + Examples • The golden ratio ’ = [1] = [1; 1; 1; : : :]. • e = [2; 1; 2; 1; 1; 4; 1; 1; 6; : : :]. p 63 10 • The real number = 0 : 55923 = [0; 1; 1; 3; 1; 2; 1]. 107 Preperiod: 0; 1; 1; 3. Period: 1; 2; 1.||
|||4/47|

## Preliminaries

Convergents For a real = [*d₀*;*d₁; d₂; : : :*],

5/47

## Preliminaries

Convergents For a real = [*d₀*;*d₁; d₂; : : :*], <u>pn</u> = [*d₀*;*d₁; d₂; : : :; dn*] *qn* is a convergent of, where:

5/47

Ostrowski numeration system Named after Alexander Markowich Ostrowski (1922). Use continued fraction of an irrational to represent integers.

## Preliminaries

Convergents For a real = [*d₀*;*d₁; d₂; : : :*], <u>pn</u> = [*d₀*;*d₁; d₂; : : :; dn*] *qn* is a convergent of, where:

*p₀* = *d₀; p₁* = *d₁d₀* + 1*; pn*= *dnpn* 1+ *pn* 2*;* *q₀* = 1*; q₁* = *d₁; qn*= *dnqn* 1+ *qn* 2*:*

5/47

## Preliminaries

Convergents For a real = [*d₀*;*d₁; d₂; : : :*], <u>pn</u> = [*d₀*;*d₁; d₂; : : :; dn*] *qn* is a convergent of, where:

*p₀* = *d₀; p₁* = *d₁d₀* + 1*; pn*= *dnpn* 1+ *pn* 2*;* *q₀* = 1*; q₁* = *d₁; qn*= *dnqn* 1+ *qn* 2*:*

Ostrowski numeration system Named after Alexander Markowich Ostrowski (1922). Use continued fraction of an irrational to represent integers.

5/47

## Preliminaries

Examples 2 *p* 3 = [0; 3*;* 1*;*2]

|= 1=|= [0; 2; 1]|= 2||
|---|---|---|---|
|(q)|= 1; 2; 3; 5; 8; : : :|(q)|= 1; 3; 4; 11; 15; 41; : : :|
|• [1010]|= 7|• [1000]|= 11|
|• [100]|= 3|• [110]|= 7|

<u>i i 0 i i 0</u>

6/47

## Preliminaries

Examples 2 *p* 3 = [0; 3*;* 1*;*2]

|= 1=|= [0; 2; 1]|= 2|||
|---|---|---|---|---|
|(q)|= 1; 2; 3; 5; 8; : : :|(q)|= 1; 3; 4; 11; 15; 41; : : :||
|• [1010]|= 7|• [1000]|= 11 = [210]|?|
|• [100]|= 3|• [110]|= 7 = [103]|?|

<u>i i 0 i i 0</u>

6/47

## Preliminaries

Examples 2 *p* = 1*=* = [0; 2*;*1] = 2 3 = [0; 3*;* 1*;*2] <u>(qi)i 0= 1; 2; 3; 5; 8; : : : (qi)i 0= 1; 3; 4;11;15;41; : : :</u>

- [1010] = 7 • [1000] = 11 = [210]?
- [100] = 3 • [110] = 7 = [103]?
Unique representation P A representation [*ak* 1*ak* 2*a₀*] =*iaiqi*is canonical if

- 0 *a₀ < d₁*,
- 0 *aidi*+1, for *i* 1, and
- for all *i* 1, if *ai*= *di*+1then *ai* 1= 0.
6/47

## Automatic sequences

Automatic sequence A sequence a = (*an*)*n* 0is automatic if there exists a DFAO *M* and a number system *N*, such that *M*([*n*]*N*) = a[*n*].

7/47

## Automatic sequences

Automatic sequence A sequence a = (*an*)*n* 0is automatic if there exists a DFAO *M* and a number system *N*, such that *M*([*n*]*N*) = a[*n*].

The Thue-Morse sequence t = *t₀t₁t₂* = 01101001 is given by the DFAO below, where *tn*is the output associated with the state reached on completely reading *n* in base 2.

Figure 1: DFAO computing the Thue-Morse sequence t.

7/47

- Schaeffer and Shallit (2012) showed that this is possible for *k*-automatic sequences.
- Hamoon Mousavi implemented the decision procedures in Walnut (2016).
## Decidability

- The logical theory Th(N*;*+) is decidable.
- Büchi showed that adding *Vk*(*n*) = *k*
*e*, where *e* = max*fi* : *k* *i* *jng* maintains decidability.

Theorem 1 There exists an algorithm that, given a proposition *P* phrased using only *8; 9;*+*;*, comparisons, logical operations, and indexing into one or more automatic sequences, will decide the truth of *P*.

8/47

## Decidability

- The logical theory Th(N*;*+) is decidable.
*e i*

- Büchi showed that adding *Vk*(*n*) = *k*, where *e* = max*fi* : *k jng* maintains decidability.
Theorem 1 There exists an algorithm that, given a proposition *P* phrased using only *8; 9;*+*;*, comparisons, logical operations, and indexing into one or more automatic sequences, will decide the truth of *P*.

- Schaeffer and Shallit (2012) showed that this is possible for *k*-automatic sequences.
- Hamoon Mousavi implemented the decision procedures in Walnut (2016).
8/47

## Example for the standard case

Goal We need an automaton that reads in 3 inputs *x; y; z* in parallel, and accepts if and only if *x* + *y* = *z*.

9/47

## Example for the standard case

Goal We need an automaton that reads in 3 inputs *x; y; z* in parallel, and accepts if and only if *x* + *y* = *z*.

Define:

|x = x|x₀;|
|---|---|
|y = y|y₀;|
|z = z|z₀;|
|w = z|(x + y) for 0|

*b* 1 *b* 1 *b* 1 *i i i ii < b:*

Figure 2: Base-*k* adder automaton.

9/47

- Example: [0100]2+ [0110]2= [1010]2.
## Example for the standard case

Goal We need an automaton that reads in 3 inputs *x; y; z* in parallel, and accepts if and only if *x* + *y* = *z*.

Define: *x* = *xb* 1*x₀;* *y* = *yb* 1*y₀;* *z* = *zb* 1*z₀;* *wi*= *zi*(*xi*+ *yi*) for 0 *i < b:*

- Transition *r ! s*
Figure 2: Base-*k* adder automaton.
 is of the form *rk* + *s*.
9/47

## Example for the standard case

Goal We need an automaton that reads in 3 inputs *x; y; z* in parallel, and accepts if and only if *x* + *y* = *z*.

Define: *x* = *xb* 1*x₀;* *y* = *yb* 1*y₀;* *z* = *zb* 1*z₀;* *wi*= *zi*(*xi*+ *yi*) for 0 *i < b:*

Figure 2: Base-*k* adder automaton.

- Transition *r ! s* is of the form *rk* + *s*.
- Example: [0100]2+ [0110]2= [1010]2.
9/47

- Separate out the first transition:
X *wi* 1*k* *i* 1 + *wjk* *j* = *rk* *i* 0 *j<i* 1 X =*) wjk* *j* = (*rk s*)*k* *i* 1 *rk* *i* 0 *j<i* 1 = *sk* *i* 1 *:*

## Example for the standard case

- Define state *r* such that reading *wi* 1*w₀* while in state *r* leads
P *j i* to an accepting state iff0 *j<iwjk* = *rk*.

10/47

## Example for the standard case

- Define state *r* such that reading *wi* 1*w₀* while in state *r* leads
P *j i* to an accepting state iff0 *j<iwjk* = *rk*.

- Separate out the first transition:
X *i* 1 *j i* *wi* 1*k* + *wjk* = *rk* 0 *j<i* 1 X *j i* 1 *i* =*) wjk* = (*rk s*)*k rk* 0 *j<i* 1 *i* 1 = *sk :*

10/47

## Core Framework

|Given:|Goal: recognize (|x; y; z|) s.t.|x|+|y|=|z.|
|---|---|---|---|---|---|---|---|---|
|= [0;|d₁; d₂; : : :], • w = w|k 1 w₀,|||||||
|x = x k y = y k z = z k|1 x₀, w i = 1 y₀, and • Automaton reads the pair ( 1 z₀. • States are labelled (|z i ( x i + y|i ) for 0 r; s|).|i < k d; w||).|.|

11/47

Naturally, the initial state must be (0*;*0) to accept a valid addition.

## Core Framework

|Given:|Goal: recognize (|x; y; z|) s.t.|x|+|y|=|z.|
|---|---|---|---|---|---|---|---|---|
|= [0;|d₁; d₂; : : :], • w = w|k 1 w₀,|||||||
|x = x k y = y k z = z k|1 x₀, w i = 1 y₀, and • Automaton reads the pair ( 1 z₀. • States are labelled (|z i ( x i + y|i ) for 0 r; s|).|i < k d; w||).|.|

The adder automaton accepts the input *wi* 1*wi* 2*w₀*, starting from state (*r; s*), if and only if X *qjwj*= *rqi* 1+ *sqi:* 0 *j<i*

11/47

## Core Framework

|Given:|Goal: recognize (|x; y; z|) s.t.|x|+|y|=|z.|
|---|---|---|---|---|---|---|---|---|
|= [0;|d₁; d₂; : : :], • w = w|k 1 w₀,|||||||
|x = x k y = y k z = z k|1 x₀, w i = 1 y₀, and • Automaton reads the pair ( 1 z₀. • States are labelled (|z i ( x i + y|i ) for 0 r; s|).|i < k d; w||).|.|

The adder automaton accepts the input *wi* 1*wi* 2*w₀*, starting from state (*r; s*), if and only if X *qjwj*= *rqi* 1+ *sqi:* 0 *j<i* Naturally, the initial state must be (0*;*0) to accept a valid addition.

11/47

## The Adder

Figure 3: Ostrowski adder automaton.

12/47

## Main Result

Main Theorem If the automaton is to process an input of length *i*: *wi* 1*w₀*, starting in the state (*r; s*), then meaningful transitions from (*r; s*) are of the form *wi* 1= *r* + *sdit*, and the destination state is (*s; t*). Here, *r; s; t 2 f*1*;* 0*;* 1*g*.

13/47

## Main Result

Main Theorem If the automaton is to process an input of length *i*: *wi* 1*w₀*, starting in the state (*r; s*), then meaningful transitions from (*r; s*) are of the form *wi* 1= *r* + *sdit*, and the destination state is (*s; t*). Here, *r; s; t 2 f*1*;* 0*;* 1*g*.

Proof sketch:

- Similar construction to the standard base-*k* number system.
- Look at how transitions change the required sum from the remaining input.
- Create corresponding destination states.
13/47

- Upper bound:
- *xj; yj*= 0 for *j < i* 1,
- [*zi* 2*z₀*] = *qi* 11.
- Lower bound:
- *zj*= 0 for *j < i* 1,
- [*xi* 2*x₀*] = [*yi* 2*y₀*] = *qi* 11.
## Proof: main result

After reading *wi* 1, the sum of the remaining input is bounded: X 2*qi* 1+ 2 *qjwjqi* 11*:* 0 *j<i* 1

14/47

## Proof: main result

After reading *wi* 1, the sum of the remaining input is bounded: X 2*qi* 1+ 2 *qjwjqi* 11*:* 0 *j<i* 1

- Upper bound:
- *xj; yj*= 0 for *j < i* 1,
- [*zi* 2*z₀*] = *qi* 11.
- Lower bound:
- *zj*= 0 for *j < i* 1,
- [*xi* 2*x₀*] = [*yi* 2*y₀*] = *qi* 11.
14/47

## Proof: main result

### Separate out the immediate next transition:

2*qi* 1+ 2 (*rqi* 1+ *sqi*) *wi* 1*qi* 1*qi* 11*:*

15/47

## Proof: main result

### Separate out the immediate next transition:

2*qi* 1+ 2 (*rqi* 1+ *sqi*) *wi* 1*qi* 1*qi* 11*:*

For the upper bound on *wi* 1we have

*wi* 1*qi* 1*rqi* 1+ *sqi*+ 2*qi* 12 *rqi* 1+ *s*(*diqi* 1+ *qi* 2) + 2*qi* 12 (*r* + *sdi*+ 2)*qi* 1+ *sqi* 22*:*

15/47

## Proof: main result

### Separate out the immediate next transition:

2*qi* 1+ 2 (*rqi* 1+ *sqi*) *wi* 1*qi* 1*qi* 11*:*

For the upper bound on *wi* 1we have

*wi* 1*qi* 1*rqi* 1+ *sqi*+ 2*qi* 12 *rqi* 1+ *s*(*diqi* 1+ *qi* 2) + 2*qi* 12 (*r* + *sdi*+ 2)*qi* 1+ *sqi* 22*:*

We analyze this in two cases:

- *s* = 1, and
- *s 2 f*1*;* 0*g*.
15/47

Since *wi* 1= *zi* 1(*xi* 1+ *yi* 1), we have that *wi* 1*di*. Hence, for *r 2 f*1*;* 0*;* 1*g*, we have

### wi 1r + di+ 1:

- For *s 2 f*1*;* 0*g*, we have
*wi* 1*qi* 1(*r* + *sdi*+ 2)*qi* 1+ *sqi* 2 *<* (*r* + *sdi*+ 2)*qi* 1 =*) wi* 1*r* + *sdi*+ 1*:*

## Proof: main result

- For *s* = 1, we have
*wi* 1*qi* 1(*r* + *di*+ 2)*qi* 1+ *qi* 22*:*

16/47

Hence, for *r 2 f*1*;* 0*;* 1*g*, we have

### wi 1r + di+ 1:

- For *s 2 f*1*;* 0*g*, we have
*wi* 1*qi* 1(*r* + *sdi*+ 2)*qi* 1+ *sqi* 2 *<* (*r* + *sdi*+ 2)*qi* 1 =*) wi* 1*r* + *sdi*+ 1*:*

## Proof: main result

- For *s* = 1, we have
*wi* 1*qi* 1(*r* + *di*+ 2)*qi* 1+ *qi* 22*:*

Since *wi* 1= *zi* 1(*xi* 1+ *yi* 1), we have that *wi* 1*di*.

16/47

- For *s 2 f*1*;* 0*g*, we have
*wi* 1*qi* 1(*r* + *sdi*+ 2)*qi* 1+ *sqi* 2 *<* (*r* + *sdi*+ 2)*qi* 1 =*) wi* 1*r* + *sdi*+ 1*:*

## Proof: main result

- For *s* = 1, we have
*wi* 1*qi* 1(*r* + *di*+ 2)*qi* 1+ *qi* 22*:*

Since *wi* 1= *zi* 1(*xi* 1+ *yi* 1), we have that *wi* 1*di*. Hence, for *r 2 f*1*;* 0*;* 1*g*, we have

### wi 1r + di+ 1:

16/47

## Proof: main result

- For *s* = 1, we have
*wi* 1*qi* 1(*r* + *di*+ 2)*qi* 1+ *qi* 22*:*

Since *wi* 1= *zi* 1(*xi* 1+ *yi* 1), we have that *wi* 1*di*. Hence, for *r 2 f*1*;* 0*;* 1*g*, we have

### wi 1r + di+ 1:

- For *s 2 f*1*;* 0*g*, we have
*wi* 1*qi* 1(*r* + *sdi*+ 2)*qi* 1+ *sqi* 2 *<* (*r* + *sdi*+ 2)*qi* 1 =*) wi* 1*r* + *sdi*+ 1*:*

16/47

## Proof: main result

### For the lower bound:

|w q|rq + sq|q +1||
|---|---|---|---|
||rq + sd (r + sd|q + sq 1)q + sq|q +1 +1|
|=) w|r + sd|1:||

*i* 1 *i* 1 *i* 1 *i i* 1 *i* 1 *i i* 1 *i* 2 *i* 1 *i i* 1 *i* 2 *i* 1 *i*

17/47

## Proof: main result

### For the lower bound:

*wi* 1*qi* 1*rqi* 1+ *sqiqi* 1+1 *rqi* 1+ *sdiqi* 1+ *sqi* 2*qi* 1+1 (*r* + *sdi*1)*qi* 1+ *sqi* 2+1 =*) wi* 1*r* + *sdi*1*:*

Therefore, we have the following bounds on *wi* 1.

*r* + *sdi*1 *wi* 1*r* + *sdi*+1*:*

17/47

## Proof: main result

### For the lower bound:

*wi* 1*qi* 1*rqi* 1+ *sqiqi* 1+ 1 *rqi* 1+ *sdiqi* 1+ *sqi* 2*qi* 1+ 1 (*r* + *sdi*1)*qi* 1+ *sqi* 2+ 1 =*) wi* 1*r* + *sdi*1*:*

Therefore, we have the following bounds on *wi* 1.

*r* + *sdi*1 *wi* 1*r* + *sdi*+ 1*:*

Hence, all transitions are of the form *r* + *sdit* for *t 2 f*1*;* 0*;* 1*g*.

17/47

## Proof: main result

Consider transition *r* + *sdit* from state (*r; s*). Separate out the immediate next transition, we have that X *qjwj*+ *wi* 1*qi* 1= *rqi* 1+ *sqi* 0 *j<i* 1 X *qjwj*= *rqi* 1+ *sqi*(*r* + *sdit*)*qi* 1 0 *j<i* 1 = *s*(*diqi* 1+ *qi* 2) (*sdit*)*qi* 1 = *sqi* 2+ *tqi* 1*:*

18/47

## Proof: main result

Consider transition *r* + *sdit* from state (*r; s*). Separate out the immediate next transition, we have that X *qjwj*+ *wi* 1*qi* 1= *rqi* 1+ *sqi* 0 *j<i* 1 X *qjwj*= *rqi* 1+ *sqi*(*r* + *sdit*)*qi* 1 0 *j<i* 1 = *s*(*diqi* 1+ *qi* 2) (*sdit*)*qi* 1 = *sqi* 2+ *tqi* 1*:*

This gives us the transition function,

((*r; s*)*; r* + *sdit*) = (*s; t*), for all *r; s; t 2 f*1*;* 0*;* 1*g:*

18/47

## Walnut implementation

We implement the adder for the case where is a quadratic irrational.

19/47

## Walnut implementation

We implement the adder for the case where is a quadratic irrational. Why not for all?

19/47

## Walnut implementation

We implement the adder for the case where is a quadratic irrational. Why not for all?

- An adder in Walnut reads 3 inputs.
19/47

## Walnut implementation

We implement the adder for the case where is a quadratic irrational. Why not for all?

- An adder in Walnut reads 3 inputs.
- For quadratic irrational, the c.f. is ultimately periodic.
19/47

## Walnut implementation

We implement the adder for the case where is a quadratic irrational. Why not for all?

- An adder in Walnut reads 3 inputs.
- For quadratic irrational, the c.f. is ultimately periodic.
Example The Fibonacci numeration system has = 1*=* 2 = [0; 2*;*1], the preperiod 0*;*2, and the period 1. The following command generates the required automata. ost fib [0 2] [1]; Now we can use the new system in predicates like usual: eval test "?msd_fib <predicate>";

19/47

## Applications

We apply the developed procedures to several problems in combinatorics on words.

1. Repetition threshold for balanced words.
2. Critical exponent of rich words.
3. Avoiding antisquares in binary words.
4. Deciding properties of Lucas words.
20/47

## Balanced words

Balanced word A word *w* over is balanced if, for all equal-length pair of factors *u; v* of *w*, we have *jjujajvjaj* 1 for all letters *a*.

21/47

## Balanced words

Balanced word A word *w* over is balanced if, for all equal-length pair of factors *u; v* of *w*, we have *jjujajvjaj* 1 for all letters *a*.

Period The word *w* = alfalfa has three periods: 3*;*6, and 7. The corresponding exponents are 7*=*3*;* 7*=*6, and 1.

21/47

## Balanced words

Balanced word A word *w* over is balanced if, for all equal-length pair of factors *u; v* of *w*, we have *jjujajvjaj* 1 for all letters *a*.

Period The word *w* = alfalfa has three periods: 3*;*6, and 7. The corresponding exponents are 7*=*3*;* 7*=*6, and 1.

Critical exponent The critical exponent of an infinite word *w*, denoted *E*(*w*), is the supremum of the set of all *e* such that there exists a nonempty factor of *w* with exponent *e*.

21/47

## Balanced words

Sturmian words A Sturmian word, denoted by c is produced as the limit of the sequence of *standard words sn*defined as follows:

*s₀* = 0*; s₁* = 0 *d* 1 1 1*; sn*= *s* *d* *n* *n* 1 *s* *n* 2for *n* 2*;*

where [*d₀; d₁; d₂; : : :*] is the continued fraction expansion of.

22/47

## Balanced words

Sturmian words A Sturmian word, denoted by c is produced as the limit of the sequence of *standard words sn*defined as follows:

*s₀* = 0*; s₁* = 0 *d* 1 1 1*; sn*= *s* *d* *n* *n* 1 *s* *n* 2for *n* 2*;*

where [*d₀; d₁; d₂; : : :*] is the continued fraction expansion of.

Previous work Rampersad et al. (2018).

- Constructed infinite balanced words x*k*over*k*for 3 *k* 10 using c and a characterization by Hubert.
- Computed *E*(x₃) and *E*(x₄).
- Proved that x₃*;*x₄ achieve the minimum possible repetition.
22/47

## Balanced words

|k p||c.f.|
|---|---|---|
|3 2|1|[0; 2]|
|4 1=’ p||[0; 2; 1]|
|5 2|1 p|[0; 2]|
|6 (78|2 p 6)=101|[0; 1; 2; 1; 1; 1; 1; 1; 2]|
|7 (63|p 10)=107|[0; 1; 1; 3; 1; 2; 1]|
|8 (23 +|p 2)=31|[0; 1; 3; 1; 2]|
|9 (23|p 2)=31|[0; 1; 2; 3; 2]|
|10 (109 +|13)=138|[0; 1; 4; 2; 3]|

23/47

## Balanced words

|k p||c.f.|
|---|---|---|
|3 2|1|[0; 2]|
|4 1=’ p||[0; 2; 1]|
|5 2|1 p|[0; 2]|
|6 (78|2 p 6)=101|[0; 1; 2; 1; 1; 1; 1; 1; 2]|
|7 (63|p 10)=107|[0; 1; 1; 3; 1; 2; 1]|
|8 (23 +|p 2)=31|[0; 1; 3; 1; 2]|
|9 (23|p 2)=31|[0; 1; 2; 3; 2]|
|10 (109 +|13)=138|[0; 1; 4; 2; 3]|

Conjecture (Rampersad et al.) <u>k 2</u> *E*(x*k*) =, for *k* 5*:* *k* 3 We resolve the conjecture for *k* 8.

23/47

Observation The DFAO are small in size if we do everything in LSD-first notation.

## Balanced words

The words x*k*are Ostrowski-automatic. To determine the critical exponent:

- Construct a DFAO producing x*k*.
- Assert with first-order predicates that the maximum possible exponent of a factor in x*k*is (*k* 2)*=*(*k* 3).
24/47

## Balanced words

The words x*k*are Ostrowski-automatic. To determine the critical exponent:

- Construct a DFAO producing x*k*.
- Assert with first-order predicates that the maximum possible exponent of a factor in x*k*is (*k* 2)*=*(*k* 3).
Observation The DFAO are small in size if we do everything in LSD-first notation.

24/47

## Commands

We create the numeration system and assert two first-order statements. Example for x₆:

25/47

## Commands

We create the numeration system and assert two first-order statements. Example for x₆:

1. ost ns6 [0 1 2 1 1] [1 1 1 2];
25/47

3. There does not exist a factor that has exponent greater than 4*=*3. eval CritExp "?lsd_ns6 Ẽi,p (i>=1) & (p>=1) & (Aj (3*j<=p) => X6[i+j] = X6[i+j+p])";
## Commands

We create the numeration system and assert two first-order statements. Example for x₆:

1. ost ns6 [0 1 2 1 1] [1 1 1 2];
2. There exists a factor that has exponent 4*=*3. eval CritExp "?lsd_ns6 Ei,p (i>=1) & (p>=1) & (Aj (3*j<p) => X6[i+j] = X6[i+j+p])";
25/47

## Commands

We create the numeration system and assert two first-order statements. Example for x₆:

1. ost ns6 [0 1 2 1 1] [1 1 1 2];
2. There exists a factor that has exponent 4*=*3. eval CritExp "?lsd_ns6 Ei,p (i>=1) & (p>=1) & (Aj (3*j<p) => X6[i+j] = X6[i+j+p])";
3. There does not exist a factor that has exponent greater than 4*=*3. eval CritExp "?lsd_ns6 Ẽi,p (i>=1) & (p>=1) & (Aj (3*j<=p) => X6[i+j] = X6[i+j+p])";
25/47

## Commands

Both predicates produce the true automaton for all 5 *k* 8, proving the result.

|k|States|Memory|Time|
|---|---|---|---|
|5|24|2 GB|30 seconds|
|6|210|40 GB|5 minutes|
|7|591|150 GB|45 minutes|
|8|781|360 GB|2 hours|
|9|780|—|—|
|10|1458|—|—|

Table 1: Computational statistics.

26/47

## Factors: balanced words

Factors achieving the critical exponent.

- The factor of x₆ = 1203410530214, x₆[7*::* 10] = 0530, has exponent 4/3.
- The factor of x₇ = 2031405216041, x₇[2*::* 6] = 03140, has exponent 5/4.
- The factor of x₈ = 2340526713254, x₈[1*::* 6] = 234052, has exponent 6/5.
27/47

## Repetitions in infinite rich words

Rich words

- A finite word *w* is palindrome-rich, or simply *rich* if it contains *jwj* nonempty distinct palindromic factors.
- An infinite word is *rich* if all of its factors are rich.
28/47

Problem What is the repetition threshold for infinite rich words over a *k*-letter alphabet?

## Repetitions in infinite rich words

Rich words

- A finite word *w* is palindrome-rich, or simply *rich* if it contains *jwj* nonempty distinct palindromic factors.
- An infinite word is *rich* if all of its factors are rich.
Examples

- The word 00010110 is rich – contains 8 distinct nonempty palindromes: 0, 00, 000, 1, 010, 101, 11, 0110.
- The word 00101100 is not rich – only 7 distinct palindromes.
28/47

## Repetitions in infinite rich words

Rich words

- A finite word *w* is palindrome-rich, or simply *rich* if it contains *jwj* nonempty distinct palindromic factors.
- An infinite word is *rich* if all of its factors are rich.
Examples

- The word 00010110 is rich – contains 8 distinct nonempty palindromes: 0, 00, 000, 1, 010, 101, 11, 0110.
- The word 00101100 is not rich – only 7 distinct palindromes.
Problem What is the repetition threshold for infinite rich words over a *k*-letter alphabet?

28/47

## Rich words

### Known results

29/47

## Rich words

Known results

- Pelantová and Starosta (2013) showed that every infinite rich word contains a square, implying that the repetition threshold is greater than 2.
29/47

Our contributions

- We make the first progress on Vesti’s problem by constructing a binary word that achieves the repetition threshold.
- Our approach is computation-based and utilizes the decision procedures we implemented in Walnut.
## Rich words

Known results

- Pelantová and Starosta (2013) showed that every infinite rich word contains a square, implying that the repetition threshold is greater than 2.
- Vesti gave upper and lower bounds on the length of the longest square-free rich words (2017). He also proposed the open problem of determining the repetition threshold.
29/47

## Rich words

Known results

- Pelantová and Starosta (2013) showed that every infinite rich word contains a square, implying that the repetition threshold is greater than 2.
- Vesti gave upper and lower bounds on the length of the longest square-free rich words (2017). He also proposed the open problem of determining the repetition threshold.
Our contributions

- We make the first progress on Vesti’s problem by constructing a binary word that achieves the repetition threshold.
- Our approach is computation-based and utilizes the decision procedures we implemented in Walnut.
29/47

## Constructing the word

Morphisms : 0*7!* 01 : 0*7!* 0 1*7!* 02 1*7!* 01 2*7!* 022 2*7!* 011

30/47

Remark: Currie et al. have proved that our word achieves the repetition threshold.

## Constructing the word

Morphisms : 0*7!* 01 : 0*7!* 0 1*7!* 02 1*7!* 01 2*7!* 022 2*7!* 011

Theorem The infinite word r = ( *!p*

(0)) = 00100110010 is rich, and has
the critical exponent 2 + <u>2</u>.

30/47

## Constructing the word

Morphisms : 0*7!* 01 : 0*7!* 0 1*7!* 02 1*7!* 01 2*7!* 022 2*7!* 011

Theorem The infinite word r = ( *!p*

(0)) = 00100110010 is rich, and has
the critical exponent 2 + <u>2</u>.

Remark: Currie et al. have proved that our word achieves the repetition threshold.

30/47

The word r might be Pell-automatic.

- We require an automaton producing the word r for Walnut to understand predicates involving r.
- We create the adder automaton using the following command: ost pell [0] [2];
## Constructing The Automaton

Observation The lengths *Li*= *j* ( *i*

(0))*j* follow the recurrence relation:
*L₀* = 1*; L₁* = 3*;* and *Li*= 2*Li* 1+ *Li* 2for all *i* 2.

31/47

- We require an automaton producing the word r for Walnut to understand predicates involving r.
- We create the adder automaton using the following command: ost pell [0] [2];
## Constructing The Automaton

Observation The lengths *Li*= *j* ( *i*

(0))*j* follow the recurrence relation:
*L₀* = 1*; L₁* = 3*;* and *Li*= 2*Li* 1+ *Li* 2for all *i* 2.

### The word r might be Pell-automatic.

31/47

## Constructing The Automaton

Observation The lengths *Li*= *j* ( *i*

(0))*j* follow the recurrence relation:
*L₀* = 1*; L₁* = 3*;* and *Li*= 2*Li* 1+ *Li* 2for all *i* 2.

The word r might be Pell-automatic.

- We require an automaton producing the word r for Walnut to understand predicates involving r.
- We create the adder automaton using the following command: ost pell [0] [2];
31/47

- An induction based proof verifies that this DFAO produces the same word as (
*!*

(0)).
Figure 4: Automaton for the infinite word r.

## Constructing the DFAO

- We construct the DFAO producing the word r using the L* algorithm by Dana Angluin (1987).
32/47

Figure 4: Automaton for the infinite word r.

## Constructing the DFAO

- We construct the DFAO producing the word r using the L* algorithm by Dana Angluin (1987).
- An induction based proof verifies that this DFAO produces the same word as (
*!*

(0)).
32/47

## Constructing the DFAO

- We construct the DFAO producing the word r using the L* algorithm by Dana Angluin (1987).
- An induction based proof verifies that this DFAO produces the same word as (
*!*

(0)).
Figure 4: Automaton for the infinite word r.

32/47

## Fundamental predicates

Length-*n* factors of R starting at indices *i* and *j* are equal. **FactorEq**(*i; j; n*) *8k* (*k < n*) =*)* R[*i* + *k*] = R[*j* + *k*]

Length-*n* factor of R starting at index *i* is a palindrome. **Palindrome**(*i; n*) *8j 8k* (*k < n*) =*)* R[*i* + *k*] = R[*n* 1 *k*]

The word R[*i::i* + *m* 1] occurs in the word R[*j::j* + *n* 1]. **Occurs**(*i; j; m; n*) (*m n*) *^* (*9k* (*k* + *m n*) *^* FactorEq(*i; j* + *k; m*))

33/47

## Fundamental predicates

Length-*n* factors of R starting at indices *i* and *j* are equal. **FactorEq**(*i; j; n*) 67 states *8k* (*k < n*) =*)* R[*i* + *k*] = R[*j* + *k*]

Length-*n* factor of R starting at index *i* is a palindrome. **Palindrome**(*i; n*) 27 states *8j 8k* (*k < n*) =*)* R[*i* + *k*] = R[*n* 1 *k*]

The word R[*i::i* + *m* 1] occurs in the word R[*j::j* + *n* 1]. **Occurs**(*i; j; m; n*) 1715 states (*m n*) *^* (*9k* (*k* + *m n*) *^* FactorEq(*i; j* + *k; m*))

33/47

Theorem (Glen et al.) A finite word *w* is rich if and only if every prefix of *w* has a unioccurrent palindromic suffix.

## Verifying richness

Fact An infinite word is rich if and only if all its factors are rich. We could also look at only the prefixes instead of all factors.

34/47

## Verifying richness

Fact An infinite word is rich if and only if all its factors are rich. We could also look at only the prefixes instead of all factors.

Theorem (Glen et al.) A finite word *w* is rich if and only if every prefix of *w* has a unioccurrent palindromic suffix.

34/47

## Verifying richness

Figure 5: Constructing the predicate RichFactor(*i; n*).

### RichFactor(i; n):

35/47

## Verifying richness

Figure 5: Constructing the predicate RichFactor(*i; n*).

RichFactor(*i; n*): *8m;* (1 *m < n*) =*)* (*9j;*(*i j < i* + *m*)*^*

35/47

## Verifying richness

Figure 5: Constructing the predicate RichFactor(*i; n*).

RichFactor(*i; n*): *8m;* (1 *m < n*) =*)* (*9j;*(*i j < i* + *m*)*^* Palindrome(*j; i* + *m j*)

35/47

## Verifying richness

Figure 5: Constructing the predicate RichFactor(*i; n*).

RichFactor(*i; n*): *8m;* (1 *m < n*) =*)* (*9j;*(*i j < i* + *m*)*^* Palindrome(*j; i* + *m j*) *^ :* Occurs(*j; i; i* + *m j; m* 1))

35/47

## Verifying richness

To determine if r is rich, we check if all its prefixes are rich. **R_is_Rich** *8n* RichFactor(0*; n*).

- In Walnut, this predicate evaluates to true.
- Conclusion – The infinite word r is rich.
36/47

## Critical exponent

Problem It is difficult to write a first-order predicate to determine the critical exponent because it is an irrational number.

37/47

Overview

- Compute periods of high powers ( 5*=*2).
- Compute the maximal lengths associated with the high-power periods above.
## Critical exponent

Problem It is difficult to write a first-order predicate to determine the critical exponent because it is an irrational number.

Solution Compute the critical exponent as the limit of a monotonic expression for exponents.

37/47

## Critical exponent

Problem It is difficult to write a first-order predicate to determine the critical exponent because it is an irrational number.

Solution Compute the critical exponent as the limit of a monotonic expression for exponents.

Overview

- Compute periods of high powers ( 5*=*2).
- Compute the maximal lengths associated with the high-power periods above.
37/47

## Critical exponent

Computing the critical exponent First, compute periods *p* such that the word r has factors with period *p* and exponent *>* 5*=*2. **HighPowerPeriods**(*p*) (*p* 1) *^* (*9i8j* (2*j* 3*p*) =*)* R[*i* + *j*] = R[*i* + *j* + *p*]).

Figure 6: Automaton for the predicate HighPowerPeriods.

38/47

## Critical exponent

Compute pairs (*n; p*) such that r has a factor of length *n* + *p* with period *p*, which cannot be extended with the same period. **MaximalReps**(*n; p*) 17 states *9i*(*8j* (*j < n*) =*)* R[*i* + *j*] = R[*i* + *j* + *p*]) *^* (R[*i* + *n*] *6*= R[*i* + *n* + *p*]).

39/47

## Critical exponent

Compute pairs (*n; p*) such that r has a factor of length *n* + *p* with period *p*, which cannot be extended with the same period. **MaximalReps**(*n; p*) 17 states *9i*(*8j* (*j < n*) =*)* R[*i* + *j*] = R[*i* + *j* + *p*]) *^* (R[*i* + *n*] *6*= R[*i* + *n* + *p*]).

Compute pairs (*n; p*) where *p* satisfies HighPowerPeriods and *n* + *p* is the longest length of any factor with period *p*. **HighestPowers**(*n; p*) HighPowerPeriods(*p*)*^* MaximalReps(*n; p*)*^* (*8m* MaximalReps(*m; p*) =*) m n*).

39/47

## Critical exponent

Figure 7: Automaton for the predicate HighestPowers.

40/47

## Critical exponent

Figure 7: Automaton for the predicate HighestPowers.

This automaton accepts pairs (*n; p*) of the following formats:

1.,
2..
40/47

## Critical exponent

- Case 1: 0 0
21 01 0 2 0 0 0 2 0 0, corresponds to:

|0|0 0 0|0|
|---|---|---|
||i|k+1|
||1 i k||
|0 21 01|2 0|2 0|
|0|0 0|0 0 01|

X *n* = 2 *P₂* = *P₂* 1*; p* = *P₂k*+ *P₂k* 1

- Case 2:, corresponds to:
X *n* =1+2 *P₂i*+1= *P₂k*+21*; p* = *P₂k*+1+ *P₂k* 1 *i k*

41/47

## Critical exponent

Substituting *m* = 2*k* 1 in case 1, and *m* = 2*k* in case 2, we notice that the expressions for the exponent coincide:

42/47

## Critical exponent

Substituting *m* = 2*k* 1 in case 1, and *m* = 2*k* in case 2, we notice that the expressions for the exponent coincide:

<u>Pm+2+ Pm+1+ Pm1</u> *e* = *Pm*+1+ *Pm* <u>Pm+11</u> =2+ *:* *Pm*+1+ *Pm*

42/47

## Critical exponent

Substituting *m* = 2*k* 1 in case 1, and *m* = 2*k* in case 2, we notice that the expressions for the exponent coincide:

<u>Pm+2+ Pm+1+ Pm1</u> *e* = *Pm*+1+ *Pm* <u>Pm+11</u> =2+ *:* *Pm*+1+ *Pm* *p* This expression is increasing with *m*, and tends to 2 + 2*=*2 as *m ! 1*. Thus, the critical exponent, *p* *E*(r) = 2 + *:*

42/47

- Example: 00101101.
- Meaningful only for the binary alphabet.
Contribution We construct an infinite binary word that avoids as many antisquares as possible and has a small critical exponent.

## Antisquare avoidance

Definition Antisquare: a finite word *xx⁰* where *x⁰* is the binary complement of *x*.

43/47

- Meaningful only for the binary alphabet.
Contribution We construct an infinite binary word that avoids as many antisquares as possible and has a small critical exponent.

## Antisquare avoidance

Definition Antisquare: a finite word *xx⁰* where *x⁰* is the binary complement of *x*.

- Example: 00101101.
43/47

## Antisquare avoidance

Definition Antisquare: a finite word *xx⁰* where *x⁰* is the binary complement of *x*.

- Example: 00101101.
- Meaningful only for the binary alphabet.
Contribution We construct an infinite binary word that avoids as many antisquares as possible and has a small critical exponent.

43/47

Claim The infinite word w = (*’* *!*

(0)) does not have antisquares other
than 01 and 10, and has a small critical exponent.

## Construction

Morphisms *’*: 0*7!* 001 : 0*7!* 0001 1*7!* 01, 1*7!* 01.

44/47

||Construction||
|---|---|---|
||Morphisms ’ : 0 7! 001 : 0 7! 0001 1 7! 01, 1 7! 01.||
||Claim ! The infinite word w = (’ (0)) does not have antisquares other than 01 and 10, and has a small critical exponent.||
|||44/47|

## Construction

### Fibonacci automaton producing the word.

Figure 8: DFAO computing the infinite word w avoiding antisquares.

45/47

## Absence of antisquares

The word w does not contain antisquares other than 01 and 10. **AntisqLengths**(*p*) (*p >*= 1) *^* (*8* (*j < p*) *W*[*i* + *j*] *6*= *W*[*i* + *j* + *p*]).

46/47

## Absence of antisquares

The word w does not contain antisquares other than 01 and 10. **AntisqLengths**(*p*) (*p >*= 1) *^* (*8* (*j < p*) *W*[*i* + *j*] *6*= *W*[*i* + *j* + *p*]).

- AntisqLengths accepts only 1 as the input
46/47

- *E*(w) = 2 +. Computed using Walnut. We claim that this is the repetition threshold for infinite binary words avoiding antisquares of length *>* 2.
## Absence of antisquares

The word w does not contain antisquares other than 01 and 10. **AntisqLengths**(*p*) (*p >*= 1) *^* (*8* (*j < p*) *W*[*i* + *j*] *6*= *W*[*i* + *j* + *p*]).

- AntisqLengths accepts only 1 as the input *)* only antisquares: 01 and 10.
46/47

## Absence of antisquares

The word w does not contain antisquares other than 01 and 10. **AntisqLengths**(*p*) (*p >*= 1) *^* (*8* (*j < p*) *W*[*i* + *j*] *6*= *W*[*i* + *j* + *p*]).

- AntisqLengths accepts only 1 as the input *)* only antisquares: 01 and 10.
- *E*(w) = 2 +. Computed using Walnut. We claim that this is the repetition threshold for infinite binary words avoiding antisquares of length *>* 2.
46/47

## Further directions

47/47

## Further directions

1. Implementing the 4-input adder that also reads the partial quotients in parallel.
47/47

3. An easier way to resolve the repetition threshold conjecture for balanced words. New ideas by Pelantová et al. regarding complementary symmetric Rote words.
4. Construct infinite rich words over larger alphabets that achieve the repetition threshold.
## Further directions

1. Implementing the 4-input adder that also reads the partial quotients in parallel.
2. Generalizing the procedures to higher-order numeration systems.

|q = q|+ q|(Fibonacci)|
|---|---|---|
|q = aq X|+ q|(Ostrowski)|
|q =|a q||
 *i i* 1 *i* 2 *i i* 1 *i* 2 *i j j*(Higher-order generalized)
*i n j<i*

47/47

4. Construct infinite rich words over larger alphabets that achieve the repetition threshold.
## Further directions

1. Implementing the 4-input adder that also reads the partial quotients in parallel.
2. Generalizing the procedures to higher-order numeration systems.

|q = q|+ q|(Fibonacci)|
|---|---|---|
|q = aq X|+ q|(Ostrowski)|
|q =|a q||
 *i i* 1 *i* 2 *i i* 1 *i* 2 *i j j*(Higher-order generalized)
*i n j<i*

3. An easier way to resolve the repetition threshold conjecture for balanced words. New ideas by Pelantová et al. regarding complementary symmetric Rote words.
47/47

## Further directions

1. Implementing the 4-input adder that also reads the partial quotients in parallel.
2. Generalizing the procedures to higher-order numeration systems.

|q = q|+ q|(Fibonacci)|
|---|---|---|
|q = aq X|+ q|(Ostrowski)|
|q =|a q||
 *i i* 1 *i* 2 *i i* 1 *i* 2 *i j j*(Higher-order generalized)
*i n j<i*

3. An easier way to resolve the repetition threshold conjecture for balanced words. New ideas by Pelantová et al. regarding complementary symmetric Rote words.
4. Construct infinite rich words over larger alphabets that achieve the repetition threshold.
47/47
