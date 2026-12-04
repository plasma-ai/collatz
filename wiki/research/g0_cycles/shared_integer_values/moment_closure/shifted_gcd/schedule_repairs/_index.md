---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/schedule_repairs
title: "Cyclic schedule bounds and their uncovered words"
desc: "Exact denominator bounds from defects, lattices and boundary valuations, with explicit failed coverage suppliers."
tags: []
sources: []
created: 2026-10-28T20:59:09Z
updated: 2026-10-28T22:41:39Z
---

# Cyclic schedule bounds and their uncovered words

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|..]]

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/schedule_repairs/evidence/_index|evidence/]]: Rerunnable complete-word tests for cyclic schedule and valuation bounds.

***

These are complete author derivations and explicitly marked open or false suppliers. No independent review or tier promotion is claimed. The global shifted-gcd target remains open.

## 1. Whole argument and the exact hardest gap

The held normalization is L2731, at author standing. For one literal
positive cyclic exponent word, put

    K=length, E=sum e_i, H=gcd(e_i-1), M=2^H-1,
    D=2^E-3^K,
    V_i=(x_i+1)/(2M)=N_i/D,
    d=D/gcd(D,N_i), U_i=d*V_i.

The denominator d is the same at every phase, is prime to six, and
all U_i are ordinary positive integers. The complete closing row is
essential. L2731 proves G/(2q)=M/d, including when M and d are not
coprime. Thus failure is exactly d<M. Such failure automatically has
minimum greater than one, H>=2 and log_2(3)<E/K<2.

The big-letter expansion in the schedule construction is valid: when e_j=1+H*k_j,
the normalized intercept t_j is sum_(0<=i<k_j) 2^(Hi), giving

    N_0=sum_(j:k_j>0) sum_(0<=i<k_j)
           3^(K-1-j)*2^(E_j+Hi).

This is the numerator of one whole word, not freely chosen summands.

**[GAP U: open, unknown]** Prove d>=M for every primitive word in
the target domain, or exhibit a word with d<M. The compressed formula
is equivalent to this question and does not itself advance it.
Unbounded support size and its exact order remain essential.

The H=2, d=1 slice is the all-odd-exponent nontrivial integer-cycle
problem. Collatz implies its exclusion; the WIN also implies that
exclusion. No implication between Collatz and the full rational WIN
is established. No other recognized open-problem implication for the
full hardest gap is known. The published source for the cycle
formulation is Lagarias, *The set of rational cycles for the 3x+1
problem*, Acta Arith. 56 (1990), 33-53, introduction and section 3.1,
DOI 10.4064/aa-56-1-33-53. Its finite-primitive-cycles conjecture is
not an exclusion theorem for a particular exceptional cycle.

The exact consumer scope is: G<=2q excludes
exactly the L2180 all-phase residue class with q<M and minimum greater
than one, since that class has G>=2M. The further step forcing a
hypothetical ordinary cycle into this class or supplying a valid
residual certificate remains open. No K or whole-L526 conclusion follows.

## 2. Periodic schedules and their exact scope

### 2.1 Computed domain correction: false as stated

`controls.py` independently replays the literal rows of all
532 saved words using the separate closing calculation in
`defects.py`. It checks odd numerators, the same denominator
through every phase, exact valuations, closure and primitivity.

| H | positive primitive words | minimum >1 |
|---|---:|---:|
| 2 | 28 | 28 |
| 3 | 98 | 56 |
| 4 | 70 | 23 |
| 5 | 98 | 54 |
| 6 | 238 | 116 |
| total | 532 | 277 |

An exact counterexample to the all-532-minima assertion uses
P=(4,1,1,1), Q=(1,1,1,4), periods 3 and 5, pair layout. Its minimum is

    1377312546916301348857048285 /
    3680809439857794369078194131 < 1.

All 532 still satisfy d>=M; no target counterexample was found.
The disposable output `evidence/output/controls.json` contains the corrected per-H maxima restricted
to minimum >1. Do not copy the unrestricted maxima into the report
without that qualification.

### 2.2 Coset identity: proved

For integer block maps V -> (A V+c_j)/B with A=3^k<B=2^e,
let m be their cyclic length. For p|m and 0<=r<p,

    sum_(0<=l<m/p) A^(m-1-r-pl) B^(r+pl)
      = A^(p-1-r) B^r (B^m-A^m)/(B^p-A^p).

This is a geometric sum, valid with the full closure. Hence a
decomposition c_j=sum gamma_(p,r) 1_(j=r mod p) gives the exact
rational expression in the schedule construction. Rational gamma values require keeping their
denominators; they cannot silently be treated as integer coefficients
in a divisibility argument.

### 2.3 The distinct-prime two-schedule bound: proved with repair

Suppose the actual integer block intercepts are

    c_j=c+alpha*1_(p|j)+beta*1_(q|j),

where p,q are distinct primes >=3 and alpha,beta are nonzero.
The exact expression is

    V_0=c/(B-A)+alpha*A^(p-1)/(B^p-A^p)
                   +beta*A^(q-1)/(B^q-A^q).

Let l=max(p,q)>=5. Put Phi_l=(B^l-A^l)/(B-A).
The identity gcd(B^p-A^p,B^q-A^q)=B-A shows that, after discarding
gcd(Phi_l,B-A), the l-cyclotomic factor is coprime to all the other
denominators. Moreover gcd(Phi_l,B-A) divides l, with valuation at
most one. Therefore the reduced denominator satisfies

    d >= Phi_l/(l*gcd(Phi_l,gamma_l)),

where gamma_l is alpha or beta. This retains prime powers.

The coefficient estimate must retain the t_i factor when bounding a
normalized block intercept. A correct proof uses the literal block
numerator W:

    c=(W+B-A)/(2M),
    W=sum_i 3^(k-1-i)2^(E_i) < A*B/2^k.

The last inequality follows from E_i<=e-(k-i) and summing the
geometric ratio 2/3. For two blocks with the same A,B,

    |c_1-c_2|=|W_1-W_2|/(2M)<A*B.

The four schedules occur by CRT, so alpha and beta are differences
of actual block intercepts. Thus |gamma_l|<AB. Since
Phi_l>B^(l-1), A<B and B>=2^(H+1),

    d > B^(l-2)/(l*A) > B^(l-3)/l >= B^2/5 > 2^H.

The monotonicity in the penultimate comparison holds for every
integer l>=5 and B>=2. This proves the schedule construction C2 in its specified class.
It does not prove its C3 generalization.

### 2.4 Coarse structural classification: false as a supplier

The named coefficient test runs over the physical alphabet
{354,435,450,531}, A=729=27^2, B=1024=32^2, and all nonconstant
coefficient words at prime lengths 3,5,7. There are 60,1020,16380 such
words. The respective maximum gcds with Phi_p(B,A) are

    2617, 3841105, 4779877033.

Their witnesses are

    (354,450,531),
    (354,354,450,531,531),
    (354,354,354,450,531,531,531).

These are not evidence for uniformly small accidental cancellation.
For p=2r+1 the displayed coefficient word is r copies of QQ, then
QP, then r copies of PP. At the finer three-letter scale it is
exactly Q^p P^p. L10134's two-run identity therefore gives

    gcd(D,N)=32^p-27^p,       d=32^p+27^p.

In particular the measured cyclotomic gcd is Phi_p(32,27). At the
paired-block scale the degree p-1 coefficient polynomial is
nonconstant, so it is not a multiple of Phi_p(X); its large evaluated
factor is nevertheless explained by the finer structure. A canonical
classification has to retain the common-power relations and the
physical coefficient construction. Coset decomposition at one chosen
scale is not that classification.

A second exact control isolates the coefficient issue. Keep the actual
coarse A=729,B=1024 but change the coefficients to

    (1909,156,885,885,885).

They are positive and less than AB; their coefficient sequence has
least period five. Yet V goes 3 -> 4 -> 3 -> 3 -> 3 -> 3 and d=1.
Indeed this is 3(B-A) at every position plus (B,-A,0,0,0), whose
weighted sum is zero. This is not a literal-block counterexample:
these coefficients are outside the physical four-value alphabet.
It refutes a supplier using only common A,B, positivity, primitive
coefficient spelling and the size bound |gamma|<AB.

The claim that every structured refutation mechanism is closed is
therefore **unproved**, not a theorem. The target itself is not refuted
by either control.

## 3. Exact defect repair, then its stronger ordinary-lattice repair

### 3.1 Two changes in one schedule: proved uniformly

Use P=(H+1,1^(k-1)), Q=(1,H+1,1^(k-2)), k>=2,
a=3^k<b=2^(k+H). Their intercept difference is 3^(k-2), a unit
away from two and three. Form pairs with A=a^2,B=b^2 and the
two periodic schedules at coprime odd periods p,q>=3, p!=q.
Set m=pq, D=B^m-A^m, L=lcm(B^p-A^p,B^q-A^q), F=D/L.
The baseline numerator N is divisible by F.

Toggle two distinct positions i<j in the same schedule channel.
Their changes are unit multiples of A^(m-1-i)B^i and
A^(m-1-j)B^j. Write h=j-i. Equal signs leave gcd(F,N')=1:
an odd-order unit cannot have h-th power -1 modulo any odd common
divisor of B^m-A^m. Opposite signs give exactly

    gcd(F,N')=gcd(F,B^h-A^h)
             <=B^gcd(m,h)-A^gcd(m,h)<B^(m/3).

Every proper divisor of odd m is <=m/3. Also

    F>(B-A)^2 B^(m-p-q-1),
    2m/3-p-q-1>=1.

Consequently in both cases

    d' >= F/gcd(F,N') > B(B-A)^2 > 2^H-1.

This is an unbounded two-defect exclusion, retaining the actual
whole-word divisor. It does not assume a merely local contraction.

### 3.2 Two changes in different channels: proved with an explicit bound

Work at the finer a,b scale, of length 2m. The separation h of these
two positions is odd. The gcd of b^(2m)-a^(2m) with b^h +/- a^h
is b^g +/- a^g, where g=gcd(2m,h)<=m. Thus it is at most
b^m+a^m. Cancelling this upper bound against F gives

    d' >= F/gcd(F,N')
       > (b^2-a^2)*b^(m-2p-2q)*(1-(a/b)^m)
       >= ((b^2-a^2)/b)*(1-(a/b)^15).

Here pq-2p-2q>=-1 and pq>=15. The last explicit constant exceeds M
for each of the seven base blocks in the schedule construction. Hence every two-toggle
perturbation of those adjacent-rotation schedule families satisfies
the WIN. For a general base the displayed numeric condition, rather
than an unproved universal lower bound for b-a, is the hypothesis.

The exact tests check 37142 same-channel pairs and 37933
different-channel pairs over the seven bases and periods (3,5),
(5,7),(7,9). The script retains complete input generation and exact
gcd assertions. This finite replay is additional evidence; the
identities above supply the unbounded statements.

### 3.3 Three-defect repair of a failed extrapolation: tested

Two-defect factor removal does not iterate blindly. At H=2, p=3,q=5,
toggle the second schedule at positions 1,6,11, adding one entire
period-five coset. The new coefficients are

    c_j=354+81*1_(j=0 mod3)+96*1_(j=0 or 1 mod5).

The full factor F still divides N'. The coefficient sequence has
least period 15 and the literal word least period 90; this is not
the degenerate operation that deletes a schedule and reduces the
period. Its exact denominator is 2140412374565235561175 and its
minimum exceeds one. Thus the supplier "three sparse defects also
remove F" is false even on primitive literal words. Its best repair
keeps the newly created periodic component and uses the ordinary
lattice, as follows.

### 3.4 Arbitrary block schedules: proved at a precise width threshold

This is the strongest repair obtained here. It is a direct application
of the held author-recorded L10103, not an independent new warrant.

Fix H, and let every exponent in the literal blocks be 1 modulo H.
Let the blocks have common A=3^k<B=2^e and integer shifted
intercepts c_j. Define

    c_min=min c_j,
    g0=gcd_j(c_j-c_min)>0,
    S=2^v2(g0)*3^v3(g0),
    C0=(max c_j-c_min)/S.

For any closed schedule whose selected intercepts are not constant,
its exact normalized denominator satisfies

    d*C0 >= A+B.                                      (L)

Proof: L2731 makes U_i=d V_i ordinary integers around the whole
cycle, so the block rows are B U_next=A U+d c_j. Since d is prime
to six, the smooth part of the intercept-difference gcd is exactly
S, and L10103's normalized width is d*C0. A strict inequality
d*C0<A+B would force every chosen intercept and every boundary
U_i to be constant, a contradiction. This proves (L).

For the adjacent rotations P,Q above, C0=1. Hence every nonconstant
schedule, with any length and any number or pattern of defects, has
d>=a+b. A constant schedule has d=b-a because its intercept is a
{2,3}-unit. The seven concrete bases have:

| H | k | b-a | a+b |
|---|---:|---:|---:|
| 2 | 3 | 5 | 59 |
| 3 | 5 | 13 | 499 |
| 3 | 4 | 47 | 209 |
| 4 | 6 | 295 | 1753 |
| 5 | 8 | 1631 | 14753 |
| 6 | 10 | 6487 | 124585 |
| 6 | 9 | 13085 | 52451 |

Both columns exceed the corresponding M. Thus every schedule over
each of these adjacent pairs satisfies the WIN, not merely the
two-period samples. The H=2 word PQ has d=59, attaining the first
nonconstant floor. This is a different numerator cycle from the
other offset-59 control; both are retained.

All rotations of a one-big-letter block have intercepts
3^(k-1-r)2^r, r=0,...,k-1. Their difference gcd is one, so
C0=3^(k-1)-2^(k-1). In H=3, both k=4 and k=5 therefore exclude
all nonconstant rotation schedules in the candidate d=1,5 cells:
5*19<209 and 5*65<499. Their constant denominators are 47 and 13.
This covers the transported denominator-47 and denominator-13
block grammars without any restriction on schedule complexity.

The changed-coefficient control in 2.4 has C0=A+B=1753 and d=1,
exactly at the sharp threshold; it does not contradict (L).

**Remaining input: open.** To apply (L) to every candidate cycle,
one needs a covering by common-multiplier blocks whose normalized
width obeys the necessary threshold, including the constant cases.
An arbitrary primitive word, notably with coprime total counts, has
no supplied nonconstant common-block representation. Larger block
alphabets can fail the width bound. Neither regrouping nor the
two-schedule construction gives this missing coverage.

Post-mortem: retain (L), which uses the required ordinary cyclic
integrality and handles all defects in its domain. Do not replace the
global target by this declared class. General factor classification
and the uncovered ordinary words remain unresolved.

## 4. Focused full-divisor repairs

### 4.1 Selected-root pair correlation: the proposed nonvanishing is false

Use L10123's actual constants a=3^266,b=2^422, alpha=a/b,
beta=3a/(2b). Its words are

    A^(j+o) B A^j B,  o=3*7^(k-1),
    alpha^j=-beta^(-1) mod 7^k,  0<=j<o, 3|j.

The tested j values at k=1,...,8 are
0,0,126,420,1449,23058,275163,1686951. The whole affine word is
the identity modulo 7^k at every tested precision. At k=1,2 the
pair sums are the already known nonzero vectors (5,2,6,1) modulo
7 and (26,23,48,1) modulo 49. At k=3,4 every pair sum is zero
modulo 343 and 2401. Those are also the full raw gcds of these
two materialized words, as established in L10123.

The reason is exact. Once j>0 the two B letters are isolated, so
the 11 correlation is absent, and the one-letter marginal equations
force the other three pair sums to vanish. Thus nonzero correlation
is not a uniform witness to a large selected-root gcd.

The fixed-higher-context repair fails as well. Use the L10127
selected root t, with weights z_h=t^(m*c_h-n*h-min height), and
write the reversed word as beta_h. Modulo 7^k the weights obey

    z_(h+1)=alpha*(3/2)^beta_h*z_h.

If L<=j+1, every length-L context contains at most one B. For a
context with its B at position r, its starting weight is alpha^(-r)
times the weight at that B. Both B occurrences have the same
surrounding zeros, so this context sum is a unit times the vanishing
one-letter B sum. The all-zero context sum then vanishes by the
total-sum identity. Hence every occurring length-L context sum is
zero modulo 7^k. Tests at k=3,4 and L=2,3,4,8,16,64,127 verify
this; exactly L+1 contexts occur in each test.

Moreover j_k tends to infinity: the chosen lifting representatives
are nondecreasing, and boundedness would give a fixed j with
alpha^j*beta=-1 in every 7-adic precision, hence as rational numbers,
contradicting positivity. Thus every fixed context depth eventually
has this failure. A depth depending on the actual word or a factor
outside seven is not ruled out.

These controls fail the ordinary real floor, as L10123 proves.
They do not refute a supplier using the full D, all primes and the
ordinary phase domain jointly. That supplier remains **open**, with
the missing input precisely a word-dependent factor or multiplicity
of D not cancelled by K*P. Merely increasing a fixed correlation
depth does not supply it.

### 4.2 Full-radius first-input graph: finite result only

The named first test D1 has been run, retaining both the source and
the extra future input. `zero_sources.py` reconstructs every
full-radius CRT least source at radii 6 and 7, checks positivity,
the physical u=2 modulo 243 condition, and every prescribed row.
It then determines the first unspecified valuation. Results:

| radius | full sources | largest unspecified valuation | outgoing full-context edges |
|---|---:|---:|---:|
| 6 | 8192 | 13 | 0 |
| 7 | 32768 | 21 | 0 |

The required next valuation is 422 or 423, so every tested source
leaves the slice at exactly its first unspecified input. The cached
inverses depend only on the moduli, not on a heuristic projection;
this avoids the unnecessarily expensive per-context inversions.

**Open failure point.** No uniform exclusion at arbitrary radius
follows. The fine-zero-to-coarse-positive-carry controls still block
an induction that projects zero sources to smaller radii. Periodic
matching alone does not cover allowed same-radius switching. For a
complete closed word q=1 is precisely the case k_r=0, equivalent
to the original D|K*P. Neither the new finite table nor the exact
periodic formulas establish a strict nonzero residue there.

### 4.3 Function-field repair: open at two separate inputs

The proposed nonzero-derivative analogue remains unproved. Its first
test is already retained in L10133: 128 and 144 separable coprime
pairs in the stated small polynomial classes, only two of them
positive at infinity, with no qualifying violation. Frobenius
countercycles refute the unrestricted version. No general theorem
with a nonzero derivative is supplied, and no implication from such
a theorem back to the integer pair (2,3) is supplied. The two gaps
must not be merged into a claimed integer method. This argument does not
enlarge that uninformative finite sample.

## 5. Complete standing table for the inherited gaps

| Link | Standing | Exact remaining input |
|---|---|---|
| L2731 normalization, all-phase consumer | held at author standing | bridge from the consumer branch to all L526 cycles remains separate |
| At most four blocks | held with the existing L328/Rhin qualification | no uniform block-count coverage |
| GAP U, all cells | open, unknown | D/gcd(D,N)>=2^H-1 for arbitrary allowed closed words |
| GAP M, (2,1) | open | unbounded mixed-return nondivisibility beyond the held classes |
| GAP R1, focused (3,5) family | open | full ordinary D does not divide K*P; no fixed-prime/context replacement |
| GAP C35 | open | complete treatment of the 95 not-wholly-excluded parent cylinders |
| GAP R2 | open | all k=1 continuations at S(6,0),S(8,0), with actual future input |
| GAP R3 | open | the two E states, three 5-nondivisible roots and external escapes |
| GAP R4 | open | mixed returns meeting the boundary H |
| Other cells | open | no all-cell consequence from the selected block families |
| GAP B | open | actual crossing-free ordinary heights, retaining the failed replacements |
| Arbitrary structural cancellation exhausted | unproved | canonical factor handling across physical block scales and residual arithmetic |
| Ordinary common-block width criterion (L) | proved at author standing | no covering of every primitive candidate word |

These inherited open links have not been reclassified as false merely
because their currently tested suppliers fail. The focused first-return
family remains a proper scoped obligation, not an independently confirmed K.

## 6. Controls, evidence, and continuation

The control replay checks the unit word (2), q5 word (1,1,3), q13
word (4,1,1,1,1), q47 word (1,1,1,4), both sign-changed cycles
through 5 and 17, multiplier-five cycles through 13 and 17, the
offset-five clearing (19,31,49), and the offset-59 clearing
(217,355,281,451,353,559). The q5, q13 and q47 ratios remain
3/5,7/13,7/47. The prefix
169->32->48->72->108->162->243 satisfies every listed row and
its next exponent is two; it is not a closed word.

The lattice theorem allows constant integer fixed points and the
sharp changed-coefficient cycles. Its present use consumes literal
positive 3x+1 blocks and the ordinary integers U=dV from full
closure. No claim transports unconditionally to the changed sign
or multiplier. Independent rational paths or finite local matches
cannot replace these U_i.


### P1. The first local-peak supplier fails; its ordinary repair was tested

For a common one-big-letter block put

    A=3^k, B=2^(k+H), D0=B-A>0,
    c_r=3^(k-1-r)*2^r, 0<=r<k.

A strict cyclic block maximum with rise a and fall b must obey

    A*a+B*b=d*(c_r-c_s),
    U=(d*c_s+B*b)/D0,

where r<s, a,b>0, and U and its two neighbors are positive ordinary
integers in the cyclic center interval. The proposed algebra-only
ban on the first equation at d<M is **false**. An exact
failure is

    H=11, k=12, d=1705, r=0, s=10,
    A=531441, B=8388608, c_r=177147, c_s=3072,
    a=227, b=21.

Here U=181398528/7857167 and U-a=-1602178381/7857167. Thus it
does not give an ordinary positive path, let alone a cycle. The
ordinary repair keeps the second equation and positivity. All
14,676,306 candidate equations with 2<=H<=14, H<k,
3^k<2^(k+H), odd d<M prime to three and r<s were tested. There
were ten algebraic peaks and no ordinary positive peaks. This is a
finite first test, not an unbounded peak theorem. The sharp
changed-coefficient control A=729, B=1024, c_in=1909, c_out=156,
a=b=1, U=4 passes both equations and remains allowed.

The useful repair is to use exact valuations at every closed block
boundary. It gives the following unbounded theorem without a peak
census.

### P2. All schedules of rotations of one big-letter block: proved

Fix H>=2 and k>=2 with A=3^k<B=2^(k+H). Form any nonempty cyclic
concatenation of rotations of (H+1,1,...,1), each of length k. Let
r_i be the number of ones before the big letter in block i. For its
complete normalized denominator d, the shared ordinary boundary
values satisfy

    B*U_(i+1)=A*U_i+d*c_(r_i),
    c_r=3^(k-1-r)*2^r.

Then

    d>=D0=2^(k+H)-3^k,

with strict inequality if the selected rotations are nonconstant.
Constant rotations have d=D0 exactly.

Proof. The complete closing divisor is prime to six. In the displayed
row, c_r has dyadic valuation r<k+H, so cancellation modulo B forces
v2(U_i)=r_i. Its triadic valuation is k-1-r_i<k, so
v3(U_(i+1))=k-1-r_i. These are valuations of shared ordinary
integers, not separately selected rational representatives.

Since A/B<1, cyclic closure expresses every boundary value as a
positive weighted average of the fixed centers d*c_(r_i)/D0. If
r_star is the least selected r and c_max=c_(r_star), then

    U_i<=d*c_max/D0.

All these inequalities are strict when the coefficients are
nonconstant: the full cyclic inverse has positive weight at every
selected coefficient. Choose a row with r_i=r_star. Its output
has exact triadic valuation k-1-r_star and exact dyadic valuation
r_(i+1)>=r_star. Hence U_(i+1)>=c_max. The two bounds give
d>=D0, strictly in the nonconstant case. For a constant rotation,
the only boundary value is d*c_r/D0, and c_r is a 2,3-unit while
D0 is prime to six; its reduced denominator is exactly D0. QED.

The bound itself is unconditional. The all-H corollary d>=M uses
the held one-block result L2733, with its explicit published Rhin
input L328, to supply D0>=2^H-1. Do not remove that qualification.
For the seven bases already used here, the inequality is elementary:

    (H,k,D0)=(2,3,5),(3,5,13),(3,4,47),(4,6,295),
             (5,8,1631),(6,10,6487),(6,9,13085).

Thus every rotation schedule in each of those seven bases is
excluded from d<M, at every schedule length and with any number
of defects. This closes the full-rotation gap left by the width
criterion for these bases. It does not cover every word.

First test: `rotations.py` closes every rotation
label word of lengths one through four for these bases, calculates
the full gcd denominator, and verifies every boundary valuation,
the center enclosure, constant equality and strict nonconstant
bound. All 180 constant and 25,784 mixed schedules passed. The
least mixed d in the seven bases, in the displayed order, was
59,499,517,103427,3437449,12433583,98045905. These finite
minima are not asserted to be global minima.

### P3. Unequal individually contracting coasts: proved

The rotation-cover restriction can be partly removed. Consider a
cyclic word of blocks

    1^(g_i-1),(H+1),  g_i>=1,

with one common H>=2, but arbitrary positive lengths g_i. Suppose
every block contracts: 3^g_i<2^(H+g_i). Put g_max=max g_i and
D_max=2^(H+g_max)-3^g_max>0. Then the full denominator obeys

    d>=D_max,

strictly if the g_i are nonconstant. This again gives d>=M using
L2733 with its stated published-source qualification.

Proof. At the beginning of block i the normalized integer U_i
has exact dyadic valuation g_i-1: the subsequent ones remove
one factor of two each, and the big-letter input is odd because
its affine intercept d is odd. Write U_i=2^(g_i-1)*w_i, with
w_i a positive odd ordinary integer, and z_i=3^g_i*w_i.
The full adjacent-block recurrence becomes

    2^(H+g_(i+1))*w_(i+1)=3^g_i*w_i+d,
    z_(i+1)=rho_(g_(i+1))*(z_i+d),
    rho_g=3^g/2^(H+g).

The rho_g increase with g. Let Z=max z_i and
rho_max=3^g_max/2^(H+g_max)<1. At a maximum,

    Z<=rho_max*(Z+d),
    Z<=d*3^g_max/D_max.

But a phase with g_i=g_max has z_i>=3^g_max. Therefore d>=D_max.
If equality held with a shorter coast present, the positive cyclic
affine inverse would give a strict upper bound at every phase:
a maximum equal to the largest fixed center forces both its
predecessor to have the same value and its coefficient to be
rho_max, and this propagates around the circle. Thus equality
forces every coast length to be g_max. QED.

First test: `coasts.py` closes all words of one
through four coasts for H=2,...,6 and
1<=g_i<=3,5,6,8,10 respectively. All 18,244 words passed every
physical row, exact valuation, transformed recurrence and bound.
Only 218 have minimum greater than one; the theorem also permits
the other 18,026. No primitive or target-domain claim is made for
the whole test family.

### P4. The two coverage classes leave an exact control

The extra class in P3 matters: H=3, coasts (4,4,4,4,5) has
d=58259123533 and minimum 88880061331/58259123533>1. It has
no one-big rotation cover, since the total length 21 divided by
the five big letters is not an integer. Repeating the word cannot
change this ratio. P3 nevertheless applies to it.

For integer mean length k, there is an exact cover test. Let
p_j be the cyclically ordered positions of the m big letters,
with total length mk. An equal-length, one-big block cover exists
exactly when

    max_j(p_j-j*k)-min_j(p_j-j*k)<k.

Indeed, the desired boundary a must satisfy
a+j*k<=p_j<a+(j+1)*k for every j. The corresponding integer
intervals for a intersect exactly under the displayed condition.
Cyclic reindexing only translates the offsets, so this tests all
possible cyclic covers. The criterion was checked against direct
boundary enumeration for 2800 gap words of lengths one through
four with entries one through seven.

The positive primitive H=3 word with coasts (3,3,3,7,7,7) has
total length 30, mean length k=5, d=5814141893539 and minimum
5063577195259/830591699077>1. Its offsets are
(2,0,-2,0,2,4), whose width six is at least five; it admits no
rotation cover, even after repetition. Its seven-letter coasts
expand, so P3 does not apply either. This is a control for the
missing coverage implication, not a counterexample to the WIN:
its actual denominator is far above M=7. The shorter proposed
control (3,3,7,7) failed the cover test as a counterexample: its
offset width is four, so it does admit a five-letter cover. The
six-coast word above is the tested repair.

Thus the implication "every positive primitive binary word is
covered by P2 or P3" is **false**. The live remaining supplier
must also handle expanding coasts with unbounded discrepancy,
and the more general alphabet e=1+H*t with t>1. The full closing
divisor, or an additional nonuniform cyclic invariant that controls
it, remains **open / unproved here**. No claim that these classes
exhaust rational cycles or that structured cancellation is fully
classified survives this test.


The exact finite checks and their inputs are retained in [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/schedule_repairs/evidence/_index|the schedule evidence]]. The arbitrary rotation and unequal contracting-coast bounds are unconditional; their all-H comparison with 2^H-1 inherits the explicitly qualified published input in L2733.


### P5. General phase floors and the remaining high words

[[theory/g0_cycles/shifted_gcd/L10136_phase_floor_content/_index|The phase-floor content identity]]
gives Y_i=(M/d0)*w_i with positive integral w_i of common gcd one
for every alphabet. A failure must satisfy min Y_i>=M/(M-2).
For the six-coast control in P4,

    M/min Y_i=5814141893539/46048194487>5.

Thus it satisfies the target bound by this stronger test, while
remaining an admissible rational cycle outside P2 and P3. The real
rows and these particular size floors admit every high word at trial
d=M-2; this does not rule out stronger adaptive residue arguments.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/adaptive_residue_closure|The complete adaptive-residue sketch]]
retains the exact failures of one-coast CRT floors and minimum-only
height-scale selection, the all-phase reconstruction theorem, and
fixed-defect full closing arithmetic. Its remaining supplier is a
phase-selection or whole-commutator theorem for arbitrary high words.
That supplier is open; the five fixed-word commutator successes are
first tests, not a uniform coverage theorem.
