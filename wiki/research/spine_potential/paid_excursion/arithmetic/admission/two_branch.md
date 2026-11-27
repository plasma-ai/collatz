---
name: research/spine_potential/paid_excursion/arithmetic/admission/two_branch
desc: "Exact handoffs and floor identities, with failed language, rearrangement, run and compact-product charges."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/paid_excursion/arithmetic/admission/two_branch

***

Use the literal positive A/B map and x=4t-1 of the [target sketch](_index.md).

### Handoff form

At the start of an A-run, t=2^k a, k>=1 and a odd.
After k A-steps the value is u=3^k a. Put e=v2(u+1). There are floor(e/3)
successive B-steps. Another A-run is possible precisely when e=3j>=3;
then

    3^k a+1=8^j b,       t'=9^j b-1=2^(k') a'.

Here b is coprime to six, and a' is coprime to six. The initial a may
be divisible by three; every subsequent A-run kernel is not. The
valuation equality v3(3^k a)=k is used only after this exception has
been removed. If e mod 3 is 1 or 2, the partial B-run must still be
counted before exit. No kernel-size bound follows from these equations.

The eventual mod-8 formulation is exact: an infinite ordinary
positive orbit cannot eventually be all odd, since k successive odd
steps require 2^k to divide its fixed x+1. An even state is followed by
two odd states exactly when it is 6 mod 8. After discarding a finite
initial segment this is the {1,110} language. This proves the stated
equivalence, not positive-integer avoidance itself.

### Real tail and floors

For a finite word W write its admitted affine map as

    F_W(t)=(P_W t+C_W)/Q_W,
    P_W=3^(a+2b), Q_W=2^(a+3b),

where a=#A and b=#B. Appending A sends (P,Q,C) to (3P,2Q,3C),
and appending B sends it to (9P,8Q,9C+Q). In particular C/P is exactly
the normalized affine displacement. It is in [0,1).

Write Lambda_n for the product of the first n admitted block multipliers.
On an infinite positive admitted path the normalized tail exists:

    delta_n=(1/8) sum_(i>=n,w_i=B) Lambda_n/Lambda_(i+1),
    tau=t_0+delta_0,    t_n=floor(tau Lambda_n).

Both letters occur in every tail: any constant A-tail exhausts v2(t),
and any constant B-tail exhausts v2(t+1). Thus 0<delta_n<1. The exact
recurrences and branch intervals are

    A: delta_(n+1)=3 delta_n/2,       delta_n<2/3;
    B: delta_(n+1)=(9 delta_n-1)/8,   delta_n>=1/9.

Together with the integer congruence at each step these are necessary
and sufficient. The converse with tau>0 cannot start at t_0=0: it
would force all A-steps and eventually violate delta_n<2/3.

The finite exact replay covers every nonempty A/B word through ten
blocks: 2046 native least-source realizations and 18434 floor identities.
It checks branch admission separately from the floor equality.

The fixed integer controls are t=0 and t=-1. The latter is a boundary
tail with delta=1 and tau=0, not a representation using an ordinary
fractional part in [0,1). They are all integer survivors with eventually periodic **itineraries**,
as the repeated-word argument below proves.
An aperiodic negative integer survivor is not excluded here.

No reduction equating the difficulty of positive two-branch avoidance to Mahler's problem or
to the ternary-digit problem for powers of two has been proved. The
analogy is a source of possible tools, not a hardness theorem.

## Rational-base language and integer-part automata

The target of this attempt was to turn finite numeral structure into
termination of the A/B path, thereby settling positive two-branch avoidance. Finite numeral structure alone is insufficient.

### Exact arithmetic decoder -- proved

Writing s for a nonnegative integer gives

    A: 2s -> 3s,
    B: 8s+7 -> 9s+8.

An inverse A-step deletes a terminal ternary 0 and appends a binary 0 to
the same ordinary prefix value s. An inverse B-step deletes terminal
ternary 22 and appends binary 111. The actual incoming classes, 0 mod 3
and 8 mod 9, are disjoint. Every positive state therefore has at most
one predecessor, and that predecessor is smaller. All backward paths
terminate. This establishes a precise mixed-base interface.

It does not give a finite-state conversion for arbitrary iterates.
In particular B cannot be a fixed-length append operation in the
ordinary 3/2 tree: its multiplier 9/8 is not (3/2)^k for any integer k.
More generally the two multipliers cannot both be positive integral
powers of one rational base, since they are multiplicatively independent.
A hybrid conversion with division/carries remains possible, but the
growing numeral and its original boundary have to be controlled.

### Generic language inference -- false; native countercontrol

Let J(n)=ceil(3n/2)=(3n+(n mod 2))/2. For every positive integer n this
is another positive integer strictly larger than n, so every such n
has an infinite growing orbit. J is injective: its two images are
0 and 2 mod 3, with smaller integer predecessors.

Under the AFS modified division algorithm, q n=p n'+digit with p=3,q=2,
every n has a finite numeral. If d=n mod 2, then

    2 J(n)=3n+d,

so the numeral of J(n) is the numeral of n with d appended. The check
replays this identity exactly for 128 steps from n=1. The first values
are 1,2,3,5,8,12,18,27,41,62,93,140.

Its digit path is not eventually periodic. For a fixed digit block
of length h the map is (3^h n+C)/2^h with C>=0. Infinite exact
repetition would force n=-C/(3^h-2^h)<=0 by the divisibility argument
in the repeated-word argument below. Thus a positive J-orbit is an explicit infinite,
aperiodic, native integer path inside the same rational-base
representation framework. Non-context-freeness of the full finite
representation language supplies no termination implication.

This is a counterexample to the **generic inference**, not to positive two-branch avoidance:
J is a different map and does not satisfy the A/B hole condition.
The missing input must use those holes together with one fixed ordinary
source, not merely finite representation, injectivity, or nonperiodicity.

### Finite-state repair -- false in the residue-only form

For a word of N blocks the admitted source is one class modulo Q_W.
Classes for different N-block words are disjoint, and

    sum_(|W|=N) 1/Q_W=(1/2+1/8)^N=(5/8)^N.

On the common modulus 8^N exactly 5^N classes survive. The exact check
enumerates all classes for N=1,...,5, and replays each also at the
positive representative obtained by adding 8^N. This is a finite
regular-language predicate, not an infinite-source exclusion.

For every fixed modulus M, the exact positive edges

    2M -> 3M                 (A),
    8M-1 -> 9M-1             (B)

are self-loops on residues 0 and -1 respectively. More strongly,
2^N M has N A-steps all in class 0 mod M, and 8^N M-1 has N B-steps
all in class -1 mod M. Thus no fixed residue quotient retaining all
actual positive edges is an acyclic termination certificate. The
source of these lifts grows with N. They do not refute a bound for
one fixed positive original.

**Post-mortem.** Ordinary integer admission is not supplied by formal
language complexity. A successful repair must control unbounded mixed
binary/ternary carry at the finite numeral boundary. Increasing the
conductor while reconstructing exact finite survivors only restates
the original admission problem. No such unbounded carry estimate is
proved here. The AFS mechanism is closed as the proposed generic
language-to-termination inference, not as a ban on all digit methods.

## Arithmetic repair: pumping, ordered exchanges, and run charges

### Pumping -- proved for repeated words, insufficient for arbitrary words

For every nonempty A/B word P>Q. Also 0<=C<=P-Q: the map sends 0 to a
nonnegative number and sends -1 to a number <=-1. The latter inequality
is strict if A occurs, and C>0 if B occurs.

If a positive ordinary t admits W repeated s times, direct composition
and the fact that P-Q is odd give

    Q^s | (P-Q)t+C,
    t+1 >= Q^s/(P-Q).

The proof is to multiply the numerator of F_W^s(t) by P-Q and reduce
modulo Q^s: the remaining term is P^s[(P-Q)t+C], and P is odd.
Infinite repetition would force t=-C/(P-Q), in [-1,0]. Mixed words
have their fixed point strictly between -1 and 0, hence not an integer.
Pure A and pure B give 0 and -1. Neither has any other integer
predecessor, so these are the only integer sources with an eventually
periodic admitted itinerary.

This is the repeated-word toll already compatible with L8997/L9010.
The finite check tests 1022 periodic centers, but the divisibility proof
is unbounded. It leaves aperiodic words untouched; the retained native
repetition-avoiding control is not defeated by calling its code finite-state.

### Ordered adjacent exchanges -- the monotone admission proposal is false

The next attempt was to reduce arbitrary word order to paid long runs.
The affine parts have an exact positive commutator:

    F_AB(t)=(27t+2)/16,
    F_BA(t)=(27t+3)/16.

In a context U[AB]V, swapping AB to BA raises the integer carry by
Q_U P_V, with the same total P,Q. This part is proved. It might have
allowed a monotone rearrangement to the one-switch case if source
admission followed carry order.

That admission claim is false. Let
r_W=(-C_W P_W^(-1)) mod Q_W, represented in {1,...,Q_W}. Exact examples:

| Swap | P,Q | Carries | Least positive sources |
| --- | --- | --- | --- |
| AB to BA | 27,16 | 2 to 3 | 10 to 7 |
| BAB to BBA | 243,128 | 43 to 51 | 23 to 63 |

The endpoint also changes in opposite directions in these two examples,
since the source change dominates the displayed carry change. Both
examples use native positive realizers. The check verifies all 769
such exchanges on words through eight blocks.

**Repair with wrap payment.** Put e_W=(P r_W+C_W)/Q. Each exchange obeys

    P(r_new-r_old)+(C_new-C_old)=Q(e_new-e_old).

Keeping the modular wrap gives an exact signed telescope. It does not
bound r_new or e_new: the wrap term is precisely their unpaid arithmetic
change. Dropping its sign is contradicted above, and evaluating it on
every word just computes the unknown least representatives. The proposed
rearrangement argument therefore stops at a source-paid bound for these
wraps, which is open here. No full all-chain inequality is inferred.

### Run-price repair -- proved for one switch; general pooling is false

For W=A^a B^b or B^b A^a, a+b=N, every positive admitted endpoint e obeys

    e+1 >= max(3^a,9^b) >= 3^(2N/3).

An A-run of length a ends at a positive multiple of 3^a. A B-run of
length b ends at 9^b s-1 with positive integer s. All subsequent
steps increase positive height. The second inequality follows from
max(a,2b)>=2(a+b)/3. This is stronger than the required 8/5 price
on this subset, since 3^(2/3)>8/5. In x-coordinates z+1=4e; for e>=1
the conclusion certainly gives (8/5)^N<=z+1. All a,b<=32, 2176
ordered test cases, are exactly replayed; the proof covers all a,b.

Pooling separated runs as though their valuations were contiguous is
false. The ordinary source t_0=1148 admits the 17-block word

    AABABAAABAABAABBA

with 11 A's, 6 B's and endpoint e=201324. In particular e+1<9^6,
and

    (e+1)^3=8160055701203125 < 16677181699666569=3^34.

This refutes the extension of the **normalized one-switch estimate**
e+1>=3^(2N/3) to arbitrary switched words. It does not refute the
rank price: (8/5)^17<=4e is checked exactly. The corresponding original
Collatz source is m=4591; all 29 native steps are live, and the endpoint
is z=805295. No translated source is used to establish the failure.

**Post-mortem.** Long runs and repeated blocks have exact admission prices. The
unpaid part is their arbitrary interleaving: a B-to-A handoff changes
which shifted integer carries the large three-power, and an A-to-B
handoff changes the binary valuation. These are the actual odd-core
changes, not independent fuel reserves. The handoff kernel equations retain
them but do not bound the number or total cost of switches. A bound
depending on the original source for the ordered handoff charges could repair this
route; the equations alone do not supply it. No untested automatic
extension of the one-switch result is left in the sketch.

## Solenoid repair and the proposed quantitative surrogate

There are two distinct gaps in the rank-two idea. An adaptive path need
not make its limiting measure invariant under the two generators
separately. Also the diagonal ordinary-integer condition is not closed
in the product of the two integral local coordinates. Neither gap is
repaired by multiplicative independence alone. The assertion that
*every possible compact-model method* must lose all useful integrality
information is stronger than these facts and is not claimed.

The proposed product surrogate has a concrete first test. In an
unbounded real lift, the product formula gives

    t |t|_2 |t|_3 >= 1

for every nonzero integer t. This is true but not a bounded continuous
observable on the compact model. In the fundamental-domain coordinates
(delta,-t,-t), the analogous product is delta |t|_2 |t|_3.

Take W=A^k B. Its least source is r=2^k s with s=5 for k odd and s=7
for k even. With the exact finite endpoint normalization tau_N=e/Lambda,

    delta_0=2^k/3^(k+2),
    delta_0 |r|_2 |r|_3=1/3^(k+2).

These are literal positive finite paths and the product tends to zero.
The check retains k=1,2,4,8,16,32,64. Thus a uniform positive compact
product floor on admitted finite paths is false. A bound depending on
one unchanged original and valid along its entire hypothetical infinite
path is not refuted by this moving family, but is not supplied either.

**Post-mortem.** Keeping the real integer height preserves the product
formula and loses compactness. Keeping the compact real coordinate
loses a uniform product floor. A different quantitative arithmetic
restriction could remain possible; no named rigidity theorem is shown
to provide one for this adaptive ordinary-integer leaf. No claim of
equivalence with another open Diophantine problem is needed for this
failure verdict.

The Akiyama--Frougny--Sakarovitch finite-numeral interface is used only for
the countercontrol, whose division identity is derived explicitly above.
No external termination theorem is a premise. Exact checks are in
[the evidence owner](evidence/_index.md). All limitations keep the native
sign and multiplier; no reflected or native-five price is asserted.
