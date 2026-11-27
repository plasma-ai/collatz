---
name: theory/spine_potential/L1555_adaptive_inverse_mean_bound/_refutation
desc: Two explicit residue selectors refute the adaptive mean bound, while global Kraft and the first-crossing tail argument retain their hypotheses.
tags: []
sources: []
created: 2026-10-27T04:03:00Z
updated: 2026-10-27T04:13:59Z
---

# theory/spine_potential/L1555_adaptive_inverse_mean_bound/_refutation

***

Use the shortcut map T. A binary word w is written in inverse order, from an
endpoint y toward a predecessor. Its letters act by

    I_0(y)=2y,       I_1(y)=(2y-1)/3.

Thus a prefix means an initial segment in this root-to-leaf order. If w has
length s and p ones, then

    I_w(y)=(2^s y-D_w)/3^p,       k(w)=3^p/2^s.

Starting at D=0 and p=0, append 0 by D<-2D, and append 1 by
D<-2D+3^p followed by p<-p+1. Full inverse integrality is equivalent to

    y = 2^(-s) D_w mod 3^p.                            (1)

It implies all intermediate inverse integrality conditions: at the last
letter the numerator congruence reduces to the preceding one, and induction
peels the word. For every positive integer y satisfying (1), every inverse
state is positive. An eligible positive odd inverse starts from y>=2 and
gives (2y-1)/3>=1. Its source has the required odd parity. No assertion about
positive ordinary sources is obtained by applying this observation to a
general ternary integer.

Let mu be probability Haar measure on Z_3. Write E_w for (1). Then

    mu(E_w)=3^(-p),       integral 1_(E_w) k(w) dmu=2^(-s).   (2)

For the pruned version, root, intermediate vertices, and
source are units modulo 3. Put U=Z_3^* and nu=(3/2) mu restricted to U.
Let E_w^* be the pruned guard. For p>0, an integral path has a nonunit
intermediate vertex exactly when its source is a nonunit: once an inverse
path reaches a multiple of 3, only even inverse steps remain possible.
The map I_w maps E_w bijectively onto Z_3 and rescales Haar mass by 3^p.
Consequently

    mu(E_w^*)=(2/3)3^(-p),
    nu(E_w^*)=3^(-p),
    integral_U 1_(E_w^*) k(w) dnu=2^(-s).                (3)

For p=0 the pruned guard is U, so (3) holds in that case too.

Do not mix unpruned admissibility with unit normalization. For an unpruned
word with p>0, its conditional admissibility probability on U is
(3/2)3^(-p), not 3^(-p). For example the globally prefix-free set {01,1}
has unpruned unit-Haar mean 9/8, although its full-Haar mean is 3/4.
The pruned unit-Haar mean for that same fixed word set is 3/4.

## The valid global Kraft proposition

Let W be a fixed finite or countable set of inverse binary words, with no
distinct member an initial segment of another. Then

    integral sum_(w in W) 1_(E_w) k(w) dmu
       = sum_(w in W) 2^(-|w|) <= 1.                   (4)

The same assertion holds for pruned guards and nu. The equality is Tonelli
and (2) or (3); the inequality is ordinary binary Kraft, since the binary
cylinders [w] in {0,1}^N are disjoint. Completeness of W is not required.
Reversing all words changes a chronological suffix condition into this
inverse-prefix condition; a chronological prefix condition alone is not the
condition used in (4).

Endpoint-dependent selection from this fixed global W can only decrease its
clock sum, so (4) still bounds such a selection. The failure below concerns
selection whose union of available words is not globally prefix-free.

There is an exact expression for the adaptive quantity. Assign measurable
sets B_w subset E_w on which w is selected. Then

    integral sum_w 1_(B_w) k(w) dmu
       = sum_w 2^(-|w|) mu(I_w(B_w)).                  (5)

For B_w subset E_w^*, replace both measures by nu. A ternary partition
requires the root sets B_w to be disjoint for a singleton selector. It does
not make the transformed source sets I_w(B_w) disjoint. Thus it does not
supply the binary Kraft condition or an alternative proof of a bound one.

## Adaptive singleton counterexamples

First use all of Z_3, without pruning. Select this nonempty word by y mod 9:

| Residues | Word | Clock |
|---|---|---:|
| 0,3,6 | 0 | 1/2 |
| 1,7 | 01 | 3/4 |
| 4 | 011 | 9/8 |
| 2,5 | 1 | 3/2 |
| 8 | 11 | 9/4 |

Every selected word is integral on its cell and positive at every positive
integer endpoint in that cell. In particular, I_011(y)=(8y-5)/9 and
I_11(y)=(4y-5)/9. The mean clock is

    [3(1/2)+2(3/4)+(9/8)+2(3/2)+(9/4)]/9 = 25/24 > 1.

Each endpoint has a singleton selected set, hence a prefix-free selected
set. Its global binary union is not prefix-free: 0 is a prefix of 01 and
011, and 1 is a prefix of 11. This directly refutes the extension of (4)
to arbitrary pointwise prefix-free adaptive selections, even with no empty
word and no signed or nonintegral ordinary witness.

There is also a pruned-unit version, with the same mean. On unit residues
modulo 27 select as follows:

| Residues | Word | Clock |
|---|---|---:|
| 17,26 | 11 | 9/4 |
| 13,22 | 011 | 9/8 |
| 2,8,11,20 | 1 | 3/2 |
| 1,4,10,19 | 01 | 3/4 |
| 5,7,14,16,23,25 | 0 | 1/2 |

Every intermediate state is a unit, and the nu-mean is again 25/24.

A stronger finite ternary certificate also imposes a positive ones-ratio. Let

    W0 = {01,000101,000001101,000100000111,00010001011,1,001},
    W  = W0 union {11,011,111,0111,1011,1111}.

For each of the 162 unit classes a modulo 243, choose a pruned-admissible
word in W with largest clock, breaking a tie by shortest length and then
lexicographically greatest word. There is at least one admissible word on
every class, as the exact residue census certifies. Each word has at most
four ones, length at most
12, actual ones-ratio at least 1/3, and ends in 1 if it has four ones.
Hence its pruned guard is constant on each residue modulo 3^5. The 162
length-five ternary words, together with the length-one word 0, are an
exhaustive ternary prefix code in least-significant-digit order. Assigning
the chosen binary path to each unit codeword satisfies the full path and
conductor conditions with ell=4.

The exact numbers of unit residues selecting each binary word are:

| Word | Number |
|---|---:|
| 000001101 | 6 |
| 000100000111 | 1 |
| 00010001011 | 2 |
| 000101 | 18 |
| 001 | 27 |
| 01 | 36 |
| 011 | 12 |
| 0111 | 6 |
| 1 | 30 |
| 1011 | 6 |
| 11 | 12 |
| 111 | 4 |
| 1111 | 2 |

They sum to 162. Weighting by 3^p/2^s gives

    mean selected clock = 77117/73728 > 1.             (6)

Thus even the singleton, positive-ones-ratio, finite ternary-certificate
version does not imply mean clock at most one. This is a finite arithmetic counterexample to the adaptive mean bound.


## Surviving tail estimate and the source-selection gap

For a fixed threshold c>1, stop a formal inverse word when its clock
first reaches c. The stopped words form one global binary prefix-free
set. Their odd and even probabilities under a Bernoulli law are 3/4 and
1/4, so a word with p ones and s symbols has probability 3^p/4^s.
On a crossing word, 3^p/2^s>=c, whence

```text
3^(-p) <= c^(-2) * 3^p/4^s.
```

The union bound, the exact guard masses and the prefix-free probability
sum prove, for either full Haar or pruned-unit Haar,

```text
measure{some legal inverse word has clock >=c} <= c^(-2).
```

The full-Haar result is also
[[theory/models_computation/pair_trace/L6010_haar_inverse_clock_tail/_index|L6010]].
It is a different argument from the false adaptive mean bound. Conditioning
on an incoming word with O ones and clock A=3^O/2^t gives only the upper
bound min(1,3^O/A^2)=min(1,4^t/3^O)=1, since O<=t. It therefore provides
no exclusion on that entire incoming cylinder. Still less does Haar measure
alone give a probability law on the endpoints of one fixed ordinary source.
A stronger source-conditioned estimate remains open; no general impossibility
of adaptive selection follows from these counterexamples.
