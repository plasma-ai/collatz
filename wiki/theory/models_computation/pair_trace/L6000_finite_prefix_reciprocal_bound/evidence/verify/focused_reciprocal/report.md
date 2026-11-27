---
name: theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/evidence/verify/focused_reciprocal/report
title: Focused assessment of the finite-prefix reciprocal bound
desc: "Focused adversarial assessment of the frozen dyadic census, reciprocal bound, terminal correction, and natural-logarithm carry consequence."
tags: []
sources: []
created: 2026-10-27T00:46:16Z
updated: 2026-10-27T00:58:56Z
---

# Focused assessment of the finite-prefix reciprocal bound

***

**Verdict: refutation-failed, within the commissioned finite-prefix scope.**
The supplied argument establishes the three stated bounds for one pairwise
distinct positive integer prefix of the literal shortcut map. The deciding
attack was to allow collisions immediately after its terminal state: the
endpoint injection remains valid because it uses only indices whose entire
block stays inside the prefix. No future nonrepetition or divergence is used.
This focused assessment asserts no tier and assesses no downstream theorem.

## Subject, question, and independence

The question is whether the frozen parity census, compression, finite terminal
correction, and dyadic summation justify every stated bound, uniformly in the
finite prefix length, scale, and lower bound on its states.

The subject was frozen on 2026-10-27 at 00:22:27.170653 UTC and examined on
2026-10-27; this assessment was recorded at 00:58:56 UTC. The reviewer is an
independent focused refuter in a fresh, isolated context, using the disclosed
model gpt-6-astra. The reviewer did not author or collaborate on the subject.
The mathematical reading was limited to the following three supplied
extractions and their supplied manifest. The manifest identifies these source
paths; the source claim card and its surrounding corpus were not opened.

| Preserved extraction, repository-relative path | Source path identified by the supplied manifest | Reading depth |
| --- | --- | --- |
| `wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/evidence/assets/focused_reciprocal_subject/statement.md` | `wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index.md` | Complete extracted statement, clause by clause. |
| `wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/evidence/assets/focused_reciprocal_subject/_proof.md` | `wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_proof.md` | All supplied proof text, with every mathematical inference reconstructed below. |
| `wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/evidence/assets/focused_reciprocal_subject/author_main.py` | `wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/evidence/main.py` | Whole file read as mathematical input; neither imported nor executed. |

The three snapshots preserve the supplied extraction bytes, including `[cut]`
markers. The extraction selections and freeze time are retained in
`wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/evidence/assets/focused_reciprocal_subject/provenance.json`.
It transcribes the supplied manifest's subject information without its revision
identifier. The manifest excludes standing and a contextual sentence; no
external or corpus theorem is consumed by the supplied proof.

Operating instructions and the required repository review and authoring rules
were also read. No source-card standing, other mathematical corpus file, prior
review, sibling work, private approach narrative, inbox, board, web source, or
Git extraction was read into the mathematical assessment. The configured
review was blind and sealed, with synchronization disabled. No excluded
communication or search exposure occurred.
The authored code remained a read-only input. The independent computation used
only a standalone standard-library program, with isolated Python startup,
disabled site loading, and a runtime import-path guard. These are the isolation
facts supporting this focused assessment; they are not a tier assertion.

## Exact statement and assumptions

Let the nonnegative integer L index a sequence of L+1 pairwise distinct
positive integers, with

```text
T(n) = n/2                 when n is even,
T(n) = (3n+1)/2            when n is odd,
x_(i+1) = T(x_i)           for 0 <= i < L.
```

For every integer k >= 0, put N_k = #{i : 0 <= i <= L, x_i <= 2^k}.
The statement asserts

```text
N_k <= 4 * 2^(39k/40).
```

For every real M >= 1 such that x_i >= M at every stored state, it also asserts

```text
sum_(i=0)^L 1/x_i <= K * M^(-1/40),
K = 8 / (1 - 2^(-1/40)).
```

For the carry, the convention supplied by the proof's logarithm inequality is
the natural logarithm. Explicitly, with A counting odd inputs among indices
0,...,L-1,

```text
C_L = sum_(0 <= i < L, x_i odd) ln(1 + 1/(3x_i)),
ln(x_L/x_0) = A*ln(3) - L*ln(2) + C_L,
C_L <= (K/3) * M^(-1/40).
```

For L=0 the carry is the empty sum. No condition on x_(L+1) is assumed. In
particular, a prefix is allowed to end immediately before a repeated state.
No unproved surrounding premise, density assertion, infinite realization, or
assertion about cycle exclusion is assumed.

## Reconstruction of the vulnerable steps

### Residues, parity, and affine compression

For a prescribed word e_0,...,e_(k-1), write the affine numerator after j
steps as P_j*n+B_j over 2^j. Initially P_0=1 and B_0=0. An even step leaves
P_j,B_j unchanged; an odd step replaces them by 3P_j,3B_j+2^j. Thus P_j is
odd. Two lifts of a residue modulo 2^j differ by 2^j and, after its first j
steps, by P_j. Their next parities are opposite. Starting at j=0, this proves
that every prescribed parity word has exactly one residue modulo 2^k, and
that the word is constant on that residue class. Using 2^k for residue zero
gives exactly one representative in the positive interval 1,...,2^k.

For a start n <= 2^k with a odd inputs, the homogeneous contribution is
3^a*n/2^k <= 3^a. An injection at an odd position with r later odd positions
has a final coefficient at most (1/2)*(3/2)^r: every intervening even step
only halves it. The values of r are exactly 0,...,a-1, so the injection sum
is at most (3/2)^a-1. Consequently

```text
T^k(n) <= 3^a + (3/2)^a - 1 < 2*3^a.
```

The case a=0 uses an empty injection sum and has endpoint at most 1; it
does not require a nonempty geometric sum. The representative n=2^k has k
even inputs and endpoint 1, so the upper end of the residue interval causes
no exception.

Let E_k count words with 5a>3k. Give a word weight (3/2)^a. Summing weights
over all words gives (1+3/2)^k. Each exceptional word has weight exceeding
(3/2)^(3k/5), hence

```text
E_k <= ((5/2)*(3/2)^(-3/5))^k.
```

The fortieth power of the base is 5^40/(2^16*3^24). The exact certificate
5^40<2^55*3^24 therefore puts this base below 2^(39/40).
The other compression base satisfies (3^(3/5))^40=3^24<2^39.
Both strict exponential comparisons hold for k>=1. At k=0 their displayed
strict comparisons would read 1<1; they are used only in the proof's k>=1
census calculation. Its separate k=0 case is essential and valid.

### Injection inside one prefix and the terminal correction

Suppose 1<=k<=L. The indices split into the full-block indices
0,...,L-k and exactly k terminal indices L-k+1,...,L. Among full-block
starts below the cutoff, ordinary starts have a<=floor(3k/5). Their endpoints
are positive integers satisfying

```text
x_(i+k) < 2 * 3^floor(3k/5).
```

They are distinct because their indices i+k are different indices of this
same pairwise distinct prefix. The number of ordinary starts is therefore at
most 2*3^floor(3k/5)-1, in particular at most 2*3^(3k/5). This does not assert
that T^k is injective on all positive integers. Exceptional starts are
distinct representatives in 1,...,2^k, so the residue bijection bounds their
number by E_k. Their endpoints need no compression estimate.

The terminal set contributes at most k, giving exactly the claimed estimate

```text
N_k <= k + 2*3^(3k/5) + E_k
    <= k + 3*2^(39k/40)
    <= 4*2^(39k/40).
```

For the last inequality, k<=2^(39k/40) holds at k=1,2. For k>=2, the next
integer grows by a factor (k+1)/k<=3/2, whereas the exponential grows by
2^(39/40)>3/2; the latter follows from 3^40<2^79. This induction has no
orbit-termination premise.

If k>L, the whole prefix has L+1<=k states; no endpoint after L is used.
If k=L>=1, precisely one start has a full block and there are L terminal
indices. If k=0, positivity and distinctness give N_0<=1<=4. These cases also
cover every possibility when L=0.

### Shell summation and the carry

Write J=floor(log_2 M). It is nonnegative. Every state lies in a unique shell
[2^j,2^(j+1)) with j>=J, including states equal to a power of two. The number
in this half-open shell is at most N_(j+1); using the inclusive census at
its upper endpoint is an overestimate in the correct direction. The shell's
reciprocal sum is at most

```text
2^(-j) * 4*2^(39(j+1)/40)
  = 4*2^(39/40)*2^(-j/40).
```

The finite collection of nonempty shells is bounded by the entire geometric
series starting at J. Since 2^J<=M<2^(J+1),

```text
2^(-J/40) <= 2^(1/40)*M^(-1/40),
4*2^(39/40)*2^(1/40) = 8.
```

This produces exactly the stated K, independently of L and M. No integer
assumption on M is required. When M is itself a power of two the rounding
factor is unnecessary but harmless.

For an odd transition, T(x)/x=(3/2)*(1+1/(3x)); an even transition contributes
1/2. Multiplying only the L transitions gives the exact carry identity above.
The elementary integral inequality ln(1+u)<=u for u>=0 bounds each odd
summand by 1/(3x_i). The sum uses a subset of the L+1 reciprocals already
bounded. Thus the same uniform K gives K/3 for the carry. Other logarithm
bases would require their conversion factor; they are not the convention of
the proof's displayed inequality.

## Refutation attempts and controls

The strongest attack was loss of endpoint injectivity at the cutoff. In the
valid distinct prefix (4,2,1), the two-step endpoints of all three starts are
(1,2,1), so extending every block past L would break the injection. The
proof uses only the first start when k=L=2 and charges the other two to the
terminal set. Likewise T(1)=T(4)=2 refutes global injectivity of T, but that
property is never invoked. Distinct indexed endpoints inside one actual
prefix are the property the argument uses.

The other attacks were:

- Count L+1 states, including x_L, against an apparent budget of k terminal
  states. The split has exactly k terminal states when k<=L; when k>L the
  integer inequality L+1<=k covers the whole prefix. No off-by-one defect
  survives.
- Put the start at residue zero, remove every odd injection, use an all-odd
  word, and test the strict threshold when k is a multiple of five. The
  positive representative 2^k, the empty sum, and the ordinary condition
  5a<=3k account for each case.
- Attempt to drop an exceptional set or replace a census by a probability.
  There is exactly one representative of each word in the finite interval;
  exceptional starts are counted absolutely, and the remaining starts inject
  into a finite set of positive integers. No typical-orbit assertion enters.
- Place M at, between, and immediately below dyadic endpoints. The half-open
  shells include every state once; their count uses an inclusive upper bound,
  and the two powers of two in the constant multiply to 2 exactly.
- Include the stored terminal state as an extra transition in the carry.
  The product identity uses only x_0,...,x_(L-1); L=0 has product 1 and
  carry zero. Even including its nonnegative summand in a majorant would
  remain bounded by the full reciprocal sum, but is not needed.

Repeating the native cycle (1,2) is outside the distinctness hypothesis and
violates both unrestricted bounds: 1000 repetitions have 1000 visits below
1 and reciprocal sum 1500, larger than K. The checker certifies the last
comparison with an exact algebraic upper enclosure for K. The distinct
two-state prefix (1,2) remains admissible despite its next transition
repeating 1.

For the comparison map with odd branch (3n-1)/2, the parity lift remains odd
and the affine injections are nonpositive. On positive distinct prefixes its
endpoint bound is at least as favorable. The cycles (1) and (5,7,10) are
verified controls: a repeatedly traversed cycle loses distinctness, so this
finite mechanism does not exclude those cycles. This is compatible with the
supplied scope, rather than a contradiction.

For the comparison map with odd branch (5n+1)/2, the parity-residue bijection
still holds, but the ordinary/exceptional threshold mechanism fails. A
threshold p needs p>1/2 to give a binomial saving and 5^p<2 to compress
ordinary endpoints below the original exponential scale. These cannot both
hold because 5^(1/2)>2. The control cycle (1,3,8,4,2) is verified. No bound
for distinct quinary prefixes is claimed by this report.

Integrality is used twice: the exact residue census applies to ordinary
integer representatives, and the compressed endpoints are distinct positive
integers in a bounded real interval. Rational endpoints, separate finite
realizers for different words, a family of starting points, or a 2-adic orbit
cannot replace the single prefix at these steps.

## Independent executable checks

The independent leg is retained at
`wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/evidence/verify/focused_reciprocal/independent_check.py`.
All of its inputs are explicit in that file; it reads no mathematical source
file or stored success output. Its route begins with a prescribed parity word,
constructs P,B, solves n=-B/P modulo 2^k, and then checks the resulting
trajectory and its lift. This reverses the authored checker's enumeration
from positive starts and directly attacks duplicate or missing residue words.

The full run passed the following finite checks:

| Check | Actual coverage |
| --- | --- |
| Exact certificates and exceptional bounds | All three displayed integer certificates; generating-function, exceptional-count, and terminal bounds for k=1,...,256. |
| Native word realization and compression | Every word of lengths 0,...,16: 131071 word realizations, including residue zero, its positive representative, and a lifted start. |
| Comparison-map parity census | Every word of lengths 0,...,10 for each of (3n-1)/2 and (5n+1)/2: 2047 realizations per map; signed-map compression also checked. |
| Finite prefix and terminal attacks | 2876 segments, 42928 segment/scale pairs, and 14106 occupied shells. Segments have at most 256 states; sampled states have at most 203 bits. |
| Lower-bound and shell endpoints | 24 real M boundary cases, with shell indices 0,1,2,20,80,160 before possible endpoint increment. |
| Carry and reciprocal | Exact reciprocal comparisons and the exact multiplicative carry identity on every tested segment, plus a rational cubic upper bound for its natural-log carry. |
| Negative controls | Native repeated-cycle failure, the explicit terminal collision, global noninjectivity, three comparison cycles, and the quinary threshold obstruction. |

The small-start family consists of every initial truncation, through at most
48 states and stopping before repetition, from each start 1,...,128. The
stress family has 19 distinct starts: 27, 703, and 2^d-1, 2^d, 2^d+1 for
d in {1,2,8,20,64,128}. It uses the explicit truncations and half-length
suffixes listed in the checker. For each segment the scale set is
0,...,max(x_i).bit_length()+1, supplemented by L-1 when nonnegative, L,
L+1, and L+2. A state cap truncates a prefix and asserts no later behavior.

All mathematical comparisons use integers or rational numbers. A 64-step
dyadic bisection brackets q=2^(-1/40), certifying endpoints by comparison of
fortieth powers with 1/2. It supplies a lower enclosure for K in the sample
reciprocal tests, so their success implies the required upper bounds. The
strongest admissible M is min(x_i); checking this value covers every smaller
admissible M for that segment. The carry check multiplies its exact rational
factors and uses u-u^2/2+u^3/3 as an upper bound for ln(1+u), where
0<=u<=1/3. It does not treat an unbounded floating-point logarithm as exact.

The supplied authored program was inspected, but its execution was expressly
outside this assessment's runtime authorization. Its tests concern exact
constants, affine compression, binomial tails, and sampled finite censuses.
No claim that its harness or invocation was reproduced is made here.

To rerun the independent leg from an ordinary clone, use Python 3.10 or later
and stage just the checker in a scratch directory. From the repository root:

```sh
mkdir -p tmp/focused_reciprocal_check
cp wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/evidence/verify/focused_reciprocal/independent_check.py tmp/focused_reciprocal_check/
cd tmp/focused_reciprocal_check
python3 -I -S independent_check.py
```

It normally takes a few seconds. A failed check raises an exception and exits
nonzero, including under optimization. The startup guard requires both -I
and -S and admits only standard-library paths or the standalone checker's own
directory on sys.path. The assessment ran this standalone checker from
isolated scratch with that guard active. These finite checks support the
boundary attacks; the universal conclusion rests on the reconstructed proof.

## Findings and limits

No counterexample, omitted load-bearing premise, or unsupported inference was
found for the three finite statements. The k=0 boundary and the natural-log
convention are made explicit above. The proof's finite terminal correction
handles every relation between k and L without assumptions past L.

This conclusion is confined to the frozen extraction. It does not assess a
whole-pillar claim, future behavior, cycle exclusion, convergence, optimal
constants, novelty, or any other source. The sampled count bounds have wide
slack and supply no empirical substitute for the all-parameter argument. The
authored runtime was not executed. No Lean construction, grade, claim-card
change, or tier assertion forms part of this focused report.
