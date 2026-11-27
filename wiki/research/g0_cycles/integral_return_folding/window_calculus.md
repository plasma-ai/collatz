---
name: research/g0_cycles/integral_return_folding/window_calculus
desc: "Exact window recognition, qualified left extension, and a complete fixed-H recovery witness within an unbounded shortcut-state formulation."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-28T01:24:51Z
---

# research/g0_cycles/integral_return_folding/window_calculus

Use O=(1), P=(1,2), Q=(1,2,2), with chronological composition.
Here Q is physical D in the old-hole short-return alphabet. Write
N(w), K, A and Delta=2^A-3^K as in [whole-word recognition](global_folds.md).
These arguments are author-recorded. They state the scope of possible
window obstructions. The [finite-memory dictionaries](finite_memory_folds.md)
supply strict-exit descent for the complete Q O P Q source grammar;
the fixed-H state construction here remains a separate, narrower test.

## Closed states and left extension

If affine states satisfy sigma_(i+1) f_(s_i)=f_(t_i) sigma_i and
the final state is the initial state sigma, composition gives
sigma f_s=f_t sigma. Equality of slopes forces equal total K,A,
even when intermediate source and target totals differ. For
sigma(x)=alpha x+beta, the target numerator is consequently

    c_sigma(s)=alpha N(s)+beta Delta(s).                 (1)

Decoding (1) is an exact formal-word recognition criterion. On a
closed ordinary source, coefficients in Z[1/6] then give every
ordinary target phase by the full-conductor argument. For an open
source it is only a formal identity: the P window at 11 has
((37x+65)/24)(11)=59/3 despite having a positive target word.

Suppose sigma conjugates P,Q separately to positive words P',Q'.
For X in {P,Q}*, put X' for the corresponding target, and let
c=c_sigma(s). Then

    c_sigma(Xs)=3^K_s N(X')+2^A_X c.                    (2)

If c is an odd integer, decoding (2) forces the entire prefix X'
and then the residual c. Indeed the successive lowbits force each
prefix exponent, including its last one because c is odd. A
negative residual makes recognition fail. Thus Xs closes exactly
when s closes under this hypothesis.

Integrality alone is insufficient. For sigma(x)=(7x+5)/6,
s=(2) has c=2 and does not decode as a one-letter word. Yet
X=P gives Xs=Q and the target (1,3,1). A fractional counterexample
uses H(x)=(9x-11)/8: c_H((2))=-1/4, whereas P(2)=Q has target
(1,1,3). Clearing a power-of-two denominator by extending left
can therefore change the answer.

For the actual suffixes s=L O Y, L in {P,Q}, Y in {P,Q}*, the
needed qualification holds for all twelve simultaneous P/Q maps.
The maps are obtained by choosing p' in {12,21} and q' in
{113,131,311,122,212,221} and mapping the two distinct source
fixed points -5 and 23/5 to the corresponding target fixed points.
Every map has coefficients in Z[1/6], with denominator dividing 24.
Their c(PO),c(QO) are odd rationals with odd denominator:

| p',q' | c(PO),c(QO) |
| --- | --- |
| 12,113 | 77/3,299/3 |
| 12,131 | 53/3,311/3 |
| 12,311 | 17/3,329/3 |
| 12,122 | 23,101 |
| 12,212 | 19,103 |
| 12,221 | 41/3,317/3 |
| 21,113 | 41,137 |
| 21,131 | 33,141 |
| 21,311 | 21,147 |
| 21,122 | 115/3,415/3 |
| 21,212 | 103/3,421/3 |
| 21,221 | 29,143 |

Appending Y multiplies c(LO) by an odd power of three and adds
2^A_LO c(Y). Since A_LO>=4, the second term is even in the rationals
with odd denominator. Thus c(LOY) stays odd in that ring. If it is
not integral, its nontrivial denominator divides three, so multiplying
by 2^A_X cannot clear it in (2). If it is integral, it is odd and
the preceding extraction proof applies. This proves the left-extension
equivalence on the specified domain, including all fractional cases.

The twelve maps are a complete list only when both separate P and Q
loops, with unchanged separate totals, are required. Maps chosen for
larger blocks or for the whole source are not in that classification.
Two maps with binary targets, (31x+35)/24 and (29x-23)/24, also
need separate treatment: their slopes show that they are not mere
source rotations. A background row with no saving need not be discarded
before the complete defect window is examined.

Nor can a failure of this pool be promoted to failure of every affine
window. The source Q O P Q Q Q has K=15,A=24,
N=55008199 and Delta=2428309. The integer map
sigma(x)=535776x-12136865 gives

    535776 N-12136865 Delta=14316139=N((1^14,10)).

This is an exit-saving formal window in the very same Q O P Q class,
outside the twelve maps. The source is rational, not ordinary. The
example refutes the unrestricted word-level obstruction, not an
ordinary-only theorem or the proposed fixed-H obstruction.

## A complete additional source species

[[theory/g0_cycles/L2450_poq_window_literal_descent/_index|The P O Q
dictionary]] uses sigma=(37x+65)/24 on P, Q and P O Q. It descends
every whole cyclic coding containing Q in which each O is preceded by P
and followed by Q. Its saving is exactly #Q, and its partition permits
arbitrarily many such windows.

Together with [[theory/g0_cycles/L2446_cluster_window_literal_descent/_index|the
JQ cluster dictionary]], it descends every single-O cyclic O/P/Q
word whose O is followed by Q. When the preceding block is Q,
rewrite Q O Q=P J Q with J=(2,1) and use that cluster theorem;
when it is P, use L2450. Mixed preceding species in a multiple-O
source are not covered by this argument.

## An exact unbounded state test for the remaining branch

For H=(9x-11)/8 and s=Q O P Q Y, Y in {P,Q}*, there is an exact
alternative to numerator decoding. It has no bounded state assumption.
Use shortcut bits: P=110, Q=11010, O=1. After the first P prefix
of the source, its current value z and the initial target y satisfy
y=z-2, because H(x)=f_P(x)-2. At matched subsequent shortcut
times write

    y=(z+c)/3^d,  d in Z, c in Z[1/3].

For the next source bit e, the forced target bit and state update are

    f=(e+c) mod 2,
    d'=d+e-f,
    c'=(3^e c+3^d' f-e)/2.                            (3)

Parity of a rational with odd denominator means its numerator parity.
Equation (3) follows by substituting both shortcut branch maps. Its
numerator is even in the odd-denominator rationals, so the state
remains in Z[1/3]. Reading the remaining E O P Q part of the initial
window, E=(2), sends (0,-2) to (2,-1).

Read Y from (2,-1) using (3). The source has then taken A shortcut
steps and the target A-3. The last three target bits v must obey

    d=|v|_1-2,  c=(-11-N(v))/9,                       (4)

where N(v) is the shortcut numerator. These are exactly the two
coefficients needed for the final target value to be H(x) again.
The initial target bit is one; hence a successful complete shortcut
word converts to a positive exponent word with the same K,A.

There are eight formal states in (4). The invariant
c/3^min(d,0) in Z, obtained directly from (3), leaves four possible
terminal states:

    (-2,-11/9), (-1,-4/3), (-1,-5/3), (0,-2).          (5)

Thus an H-window closes if and only if the complete Y transition
reaches one of (5). This is a reachability reformulation, not a
proof that none is reachable. It preserves arbitrarily large positive
or negative d and all translations.

Two tempting invariant proofs are false. The tail

    PPQQQPQPPQQPQPQPQQ

reaches (1,7898), so d>=2 is not invariant. The following tail has
113 blocks:

```text
PPQQQPQPPQQPQPQPQQQQPPPQQQQPQQPQQQPQQQQQQPPQQQPPPQPPPPQQQQPQQPPQPQQPQQQQQPQPQQPQQPPQQQPPQPQQQPQQQQQQQQQQQQPPQQQPQ
```

It reaches d=-55 and
c=-18025652720676239551829300/174449211009120179071170507.
Thus positivity of the post-defect carry is not invariant either.
Both are formal path witnesses, not integer countercycles.

Appending ten Q blocks to that tail gives K=338,A=549. The H-numerator
decoder makes 337 positive lowbit steps, then leaves numerator
1779486377695276933425096979 and unused exponent sum 89. The required
last numerator is one. Therefore not every failure on this branch
is a nonpositive intermediate residual: terminal exactness is an
additional obstruction. Universal H-window failure is false: the
65-block tail

    QQPPQPPQQPPPQPQPQPQQQQPQ Q^36 PQQQP

reaches (-1,-4/3). Its complete source has K=191,A=313 and a
positive-conductor H-target saving 47 exits. The
[exact recovery replay](evidence/lookback_folds.py) checks every bit
by direct rational iteration. Replacing Q^36 by Q^37 does not close.

### Backward boundary first test

The predecessor relation can be enumerated without bounding the state
coordinates. For a source block with shortcut length a, odd count k
and numerator N_s, enumerate all target bit words of length a. If
one has odd count h and numerator N_t, a predecessor of (d,c) must be

    d_old=d-k+h,
    c_old=(2^a c+N_s-3^d N_t)/3^k.                    (6)

Keep those satisfying the normalized-integrality condition and check
their forced forward transition. For P the data (a,k,N_s) are
(3,2,5); for Q they are (5,3,23). Thus each step examines all eight
or thirty-two target words. Deduplicating a state already reached
does not discard a predecessor, since its future reverse transitions
depend only on that state.

The [six-layer replay](evidence/reverse_windows.py) gives these
cumulative numbers of states reachable backward from (5):

| Maximum number of blocks | Cumulative states |
| --- | --- |
| 0 | 4 |
| 1 | 27 |
| 2 | 167 |
| 3 | 983 |
| 4 | 6029 |
| 5 | 37205 |
| 6 | 232117 |

Every state in this finite set has d<=0, and its only d=0 state is
(0,-2). This finite boundary does not extend to the full reverse
closure. The recovery tail above starts at (2,-1), and
(1,2) maps under P to (0,4), outside the proposed boundary as well.
Deeper negative-d excursions are essential. The finite census remains
exact at its six-layer scope; the complete ordinary-source supplier
still needs coverage beyond the [finite-memory grammars](finite_memory_folds.md).

Run the replay from the repository root with
`uv run --no-sync python -O wiki/research/g0_cycles/integral_return_folding/evidence/reverse_windows.py`.
It uses exact arithmetic, has no state cutoff inside the six layers,
and requires no retained search output. Default and quick modes have
the same finite scope. Allow a few minutes and 1 GiB.

## Two attempted repairs and their limits

For an ordinary source with full conductor Delta, a proposed same-total
correction

    N(t)=alpha N(w)+beta Delta+C 2^s 3^m,

with alpha,beta in Z[1/6], integer C and integer s,m, gives an ordinary
target only if Delta divides C. This follows by reducing modulo Delta
in Z[1/6]; powers of two and three are units. A nonzero fixed small
correction cannot transfer arbitrary ordinary closure. Paired corrections
must have their entire sum divisible by the full conductor.

The identity that y and 4y+1 have the same odd successor does not
by itself repair the incoming edge. Keeping an incoming predecessor
would require (4y+1)/y=4+1/y to be a power of two. For positive
integer y this would first require y=1, whose ratio is five. Thus
the incoming edge must change as well; cyclic compatibility remains
an obligation.

A failed numerator suffix gives only

    H(x)<= [3^(K-j)N(u)+2^B 3^(K-j-1)]/Delta,

where u is its decoded prefix, of length j and exponent sum B,
and x=N(w)/Delta. The right side still depends on the entire word
and conductor. This is not a uniform upper bound on source spread.
The primitive rational word Q O P Q P^7 Q^6 has K=41,A=65,
minimum between 556 and 557 and maximum/minimum between four and five;
its H decoder fails at a nonpositive residual after five exponents.
It satisfies the numeric directions of both the all-cycle minimum
upper bound and 5X>12m. This does not refute an ordinary-only
inequality; it shows that those comparisons plus the formal deficit
alone have supplied no contradiction.

The sign twin transports this affine and word algebra by negation.
Ordinary integrality and the positive 3x+1 base remain separate inputs.
The [whole-source sketch](_index.md) still needs an operation covering
every surviving primitive source; a fixed-map obstruction would not
settle that requirement.

The [exact replay](evidence/window_calculus.py) checks the counterexamples,
the twelve-map qualification, and the state test against direct decoding.
It runs from the repository root with
`uv run --no-sync python wiki/research/g0_cycles/integral_return_folding/evidence/window_calculus.py`.
It uses exact arithmetic, needs no external data and takes a few seconds.
The unbounded implications above are proved in prose; the replay is finite.


## Two complete compatible return identities

In exponent notation P=(1,2),Q=(1,2,2), the boundary map
H(x)=(x+2)/3 satisfies the two whole-return identities

    H F_(P Q Q P) = F_(1^6,2,1,2,5) H,
    H F_(P P Q Q P) = F_(1^9,3,2,5) H.

Their respective totals are K10,A16 and K12,A19. Each equation
retains both incident maps and the complete target word. The exact
affine replay is in
[return_certificates.py](evidence/util/return_certificates.py).
These are compatible windows, not a parsing theorem for arbitrary
sources or a licence to repeat a source turn to improve its rank.
