---
name: theory/g0_cycles/L2801_four_state_closure_component/_proof
desc: "Four affine states, complete ordinary closure and contextual peak comparisons supply a strict literal target."
tags: []
sources: []
created: 2026-10-27T19:33:11Z
updated: 2026-10-27T19:33:11Z
---

# theory/g0_cycles/L2801_four_state_closure_component/_proof

***

Let

    U_r=(1^r,2,3,7),                 r>=3,
    V_r=(3,1^(r-1),3,4,3).

Suppose one primitive traversal of a nontrivial positive ordinary odd
cycle is a cyclic concatenation of the U_r. Replace each U_r by V_r.
The result is a positive ordinary literal cycle with the same presented
counts (K,A). Its actual primitive period K' is at most K, and its maximum
M' satisfies M'<=M-2. It is nontrivial. It is an explicitly certified
component of the centered-residue quotient-image interval graph, with
the original decorated inverse.

Consequently a globally least nontrivial ordinary source in the original
(K,M) rank cannot belong to this language. This does not exclude every
cycle in the language without the global least-source choice: the target
need not remain in it. No uniform source coverage is assumed.

### Five exact affine edges construct the entire target

For the unit map write F_e(x)=(3x+1)/2^e and define four states

    A(x)=(28x+1)/9,
    B(x)=(7x-2)/9,
    C(x)=(7x-1)/18,
    E(x)=(7x+1)/36.

The letter E here names a state, not an exponent block. Direct comparison
of coefficients proves the following identities for every rational x:

| Source state | Source exponent | Target exponent | Next state |
| --- | ---: | ---: | --- |
| A | 1 | 3 | B |
| B | 1 | 1 | B |
| B | 2 | 3 | C |
| C | 3 | 4 | E |
| E | 7 | 3 | A |

An edge u,e,f,v means F_f composed with u equals v composed with F_e.
Thus a U_r block follows A, r copies of B at its subsequent source
indices, then C and E, and emits exactly V_r. The initial A state
returns after every block. Concatenation around the actual source closes
the entire target. Both words have length r+3 and total r+12, so no
presented count has changed and no repetition has been counted as descent.

### Full ordinary closure forces integrality

Every state coefficient belongs to Z[1/6]. Applied to the actual ordinary
integer source, each constructed Y_i therefore lies in Z[1/6]. But it is
also a phase of the full closed target with positive exponent word and
counts (K,A). Solving that complete fixed-point equation at each rotation
puts Y_i in (1/D) Z, where D=2^A-3^K is coprime to six. Hence

    Y_i in Z[1/6] intersect (1/D) Z = Z.

The rotated target carry and D are odd, so each Y_i is odd. The identity
3Y_i+1=2^f_i Y_(i+1) therefore has exactly valuation f_i, and these are
actual ordinary edges, not just formal branch equations. All target
phases are positive because every source X_i>=3 and all four displayed
states are positive on [3,infinity).

This is the use of one complete integer unit-forcing orbit. A finite path
does not give the second denominator condition; a rational source does
not give the first one. Neither word counts nor a reduced denominator
coprime to one chosen normalizer replaces this argument.

### Context gives a strict global maximum, allowing some phases to increase

At an A state, the source has at least three following exponents one.
That source phase three steps later is

    F_1^3(x)=(27x+19)/8.

Its difference from A(x) is (19x+163)/72, which is at least 55/18
for x>=3. Thus an A target phase is below an actual source phase by a
uniform positive amount, even though A(x)>x. At the other states,

    x-B(x)=(2x+2)/9 >= 8/9,
    x-C(x)=(11x+1)/18 >= 17/9,
    x-E(x)=(29x-1)/36 >= 43/18.

Every target phase is therefore at most M-8/9. The actual maxima M and
M' are odd integers, so M'<=M-2. The comparison may reuse the same
source peak for several target phases; no bijection of smaller values
is asserted. Primitive target period can only divide its presentation
K, so this lowers the original rank in either case.

Each V_r contains an exponent one. An ordinary positive cycle containing
1 is the fixed odd cycle with every exponent two. Literal valuation
reconstruction therefore proves nontriviality without a separate search
filter or an imported lower target. The alternative A<2K argument also
applies to every hypothetical nontrivial ordinary source.

### Explicit quotient-image rows and inverse

Write a state as Y=alpha_i X+beta_i, with
alpha_i=(7/9)2^a_i and a_i in {2,0,-1,-2}. Use the canonical source
coordinates Q_i=P_i X_i, P_i=2^h_i. Choose

    s=max(0,max_i(a_i-h_i)),
    L_i=2^(s+h_i-a_i),
    p0=7*2^s, q=9.

Every L_i is a positive integral binary power and

    p0 Q_i-q L_i Y_i = -q L_i beta_i

is an integer. For the four states it is respectively
-2^(s+h_i-2), 2^(s+h_i+1), 2^(s+h_i), -2^(s+h_i), with the A exponent
nonnegative by choice of s. These are explicit source-derived residues.

The quotient-image constructor uses odd p. If s=0, set p=7. Otherwise set p=p0+9 on an ordinary
source and replace each residue by the old residue plus 9Q_i. This
preserves the same V_i=L_iY_i and makes p odd. For the rational tests,
replace 9 by 9b, where b is the full source denominator, so 9bQ_i is
integral and the same argument applies. It also preserves gcd(p,b).

Let r_i=pQ_i-9L_iY_i and let r_i^0 be the centered residue of pQ_i
modulo 9. Set

    R=max_i |(r_i-r_i^0)/9|.

Every quotient row is admitted in that one finite window and gives
oddpart((pQ_i-r_i)/9)=Y_i. The inverse is exactly

    X_i=(9 L_i Y_i+r_i)/(p P_i).

The full target word is embedded at the original indices in their cyclic
order. If its primitive word is shorter, the indices of its first
primitive traversal give a valid cyclic subsequence. This supplies an
actual graph component; it is unnecessary to enumerate unrelated graph
vertices to certify these rows. Whole ordinary integrality has already
been proved, and the full denominator of every admitted rational row is
b/gcd(b,p), exactly as in L2798.


**Dependency and standing.** The identities, integer intersection and maximum
comparison above are proved here. The final graph interpretation consumes
[[theory/g0_cycles/L2798_changed_count_quotient_images/_index|L2798's admitted quotient rows, whole denominator law and decorated inverse]].
The proof is author-recorded at tier 0; no independent or formal verification
is claimed. Its scope is the displayed language, including mixed values of r
and the final cyclic seam. Recognition of every least ordinary source is open.
The [[research/g0_cycles/nonaffine_words/quotient_images/closure_components|research account]]
gives the exact controls and the failed recognition tests.
