---
name: research/models_computation/guarded_mod8_termination/accepted_support
desc: "Exact finite-group support failures, a parity Fourier test and the remaining joint acceptance problem."
tags: []
sources: []
created: 2026-10-24T19:40:00Z
updated: 2026-10-24T19:40:00Z
---

# research/models_computation/guarded_mod8_termination/accepted_support

The support problem concerns a natural weighted value Y under a weak
upper priority U. A globally reachable heavy loop does not by itself
give an accepted heavy target at the upper minimum. The
[[theory/models_computation/guarded_mod8/L1211_aperiodic_accepted_support_obstruction/_index|aperiodic-support implication]]
solves this when the actual joint marker satisfies its relevance
hypothesis and the lower minimal local group is trivial. Nontrivial
groups can obstruct deterministic window acceptance, as the following
example shows. This is a support obstruction, not a weak Collatz rank.

## A five-state scope diagnostic

Consider states a1,a2,c,h0,h1. Letter 0 swaps a1,a2 and h0,h1,
fixing c; its weights are 2 on the h-pair and 1 elsewhere. Letter 1
has weight-one edges a1->a1, a1->h0, a2->a2, c->c, h0->a1,
h1->a2. The initial states are a1,c and final states a2,c.

The SCCs are {a1,a2,h0,h1} and {c}. The first has no killing word:
a path stays in the a-pair on any word. Its internal products are
unbounded because of the weight-two h-pair. Hence this example does
not satisfy the bounded-survivor hypothesis. A genuine one-way middle
component is required for that test.

## A six-state example with bounded survivors

States are a0,a1,h0,h1,b0,b1. Letter 0 swaps each pair; its weights are 1
in the a- and b-pairs and 2 in the h-pair. Letter 1 has weight-1 edges

    ai -> ai, ai -> hi, hi -> bi, bi -> bi,  i=0,1.

The initial state is a0 and the final states are a0,b1. There are exactly
three SCCs. The a- and b-pairs have bounded internal products (permutations
and identities). The h-pair is killed by 1 and has a weight-4 loop on 00.
There is no return from b to h or a.

The support monoid has six elements. Its minimal ideal is
{e,eB0}, where e=B1^2=B1^3; its local group is C2. For h=h0 and
Omega=B0^2=I, an explicit minimal flagged idempotent has flag

    f = {(a0,b0),(a1,b1)}.

An abstract representative is 0 1 star 0 star 1. Thus replacing stars
by (00)^J gives the neutral window 0 1 0^(4J+1) 1. It has support e and
can traverse a flagged heavy macro in either parity entrance state.

With rho=alpha e and kappa=e beta, both configurations are plainly
accepted, but

    rho f e kappa=0,          rho f (eB0) kappa=1.

Every ordinary path preserves the parity index on 1 and toggles it on 0.
Thus for any word w,

    Y_X6(w) = 1                         if #0(w) is even;
              sum 2^r                   if #0(w) is odd,

where the sum is over zero runs BETWEEN consecutive ones. In particular
the rejecting group configuration can have value 1, not zero. The CP
zero-value branch does not eliminate it.

`evidence/util/support_check.py` computes all principal two-sided ideals exactly
and checks these assertions. It finds |S|=6, |K|=2, |S#|=168,
|K#|=32, |H#|=2 for X6. The five-state diagnostic has |S|=10, |K|=4,
|S#|=196, |K#|=4 and the SCCs just displayed. These computations enumerate every principal
two-sided ideal; no random-product ideal heuristic is used.

**Consequence.** A neutral heavy window cannot guarantee accepted heavy
support in every target configuration, even within the bounded-survivor
class. A nonneutral fixed window only permutes which outer parity rejects.
X6 cannot be a weak lower Collatz value beneath ANY finite-range
upper value, by L1212. That chain theorem and the present deterministic
window obstruction have different hypotheses. It diagnoses the
missing interface, not a successful reset mechanism.

## The admissible fiber includes joint periodic constraints

A proposed distribution law asks for positive mass at every fiber
element subject only to x1=c modulo 3^a. This is false for arbitrary positive-density
regular source events even before a difficult digital correlation is involved.

Take the source event x0=0 mod 5 and a target automaton recording numeral
residue modulo 5. Its binary letter maps r -> 2r and r -> 2r+1 are
permutations; the transformation group has order 20. For one W block,

    x1=(2187 x0+5069)/2048 = 4x0+3 mod 5.

Two W blocks act as the identity modulo 5. Hence for sigma=W^(2k), every
member of the source event has x1=0 mod 5, including after ANY forced
window. The event has positive free-bit density: after a window is fixed,
the remaining high variable still ranges in an invertible progression
modulo 5. Unit sources remain available. The target's 3-adic congruence
does not exclude the other residues modulo 5. Fixed length phases and
fixed suffixes can impose further deterministic factors.
The same diagnostic works for any fixed admissible beta: its affine map
modulo 5 is a permutation, so choose k divisible by its finite order.
This restriction still leaves the required irrational-rotation subsequence.

This refutes a distribution lemma whose only hypotheses on the source
event are regularity and positive density, with only the stated 3-adic
fiber restriction. A rank taking its minimum on 0 mod 5 need not be weak;
therefore this example does NOT refute a theorem that additionally uses
full weak descent to constrain the source minimum. That extra implication
would need a proof.

The corrected obligation is to identify the actual joint support and its
periodic factors, then lower-bound the mass of the accepted target set
within that support under the upper-minimum event. Calling every element
with nonzero finite probability "admissible" would not prove a uniform
lower bound, and does not ensure intersection with the heavy acceptance set.

## A scoped Fourier estimate for target digit parity

The following estimate is proved directly; no outside Fourier theorem
is assumed. Let t(n)=(-1)^(s_2(n)) for n>=0 and
e(theta)=exp(2*pi*i*theta). For a dyadic block of length 2^L,

    sum_(0<=n<2^L) t(n)e(theta n)
        = product_(0<=j<L) (1-e(2^j theta)).

Pair consecutive factors. With z=|cos(pi theta)|,

    |1-e(theta)| |1-e(2theta)|
       =8(1-z^2)z <= 16/(3 sqrt(3)).

Put

    alpha = (1/2) log_2(16/(3 sqrt(3)))
          = 2-(3/4)log_2(3) < 1.

The product is at most C 2^(alpha L), uniformly in theta. An aligned
dyadic block starting at b2^L has the same bound because
t(b2^L+r)=t(b)t(r). Decompose an arbitrary nonnegative integer interval
of length X into at most two aligned blocks of each size. Summing the
geometric series proves

    |sum_(n in I) t(n)e(theta n)| <= C_alpha X^alpha.     (FT)

Expand a congruence indicator by its finite Fourier sum. For ANY modulus
d, residue b and interval I, this gives

    |sum_(n in I, n=b mod d) t(n)| <= C_alpha |I|^alpha. (AP)

The constant is independent of d and of the interval's location.

Now use the L1209 interior-window parametrization with F=Cm, j=2m,
q=O(log m), and let N_h=2^(F-j-q). Conditional on the window, u and h
are independent uniform variables and the bridge z is a function of u.
For fixed u, the bits of x1 below L=s+j+q are fixed, while

    floor(x1/2^L) = A h + b_u,    0<=h<N_h, A=3^a.

A fixed source congruence modulo d restricts h to a union of at most d
classes (or to none) modulo a divisor of d. For source units, just use
d=3 and the two permitted classes. Apply (AP) to the progression A h+b_u
with the combined modulus. After division by the permitted count, the
parity bias is bounded by

    O_d(A^alpha N_h^(-(1-alpha))).                      (PB)

The estimate is uniform in u, in the forced word, and in b_u; averaging
over u preserves it. For any fixed congruence event whose conditional
probability is bounded below, the same bound with a changed constant
applies after conditioning. No Fourier expansion of an arbitrary
automatic source event has been used.

Since a<=m, the exponent tends to zero whenever

    C > 2 + alpha log_2(3)/(1-alpha).

The right side is below 9, so C=10 suffices. Increasing F from 4m to
10m preserves L1209's bridge/regular transfer and L1210's source-tail
proofs: the random pieces are still O(m) long, the carry estimate uses
the same j, and the final uniform suffix is unchanged. Bounded length
phase adjustments do not change (PB).

The parity of the NUMBER OF ZERO BITS, used by X6, is
(-1)^(bitlength(x1))t(x1). On the common-prefix subsequence the length is
fixed. More generally this narrow fixed-top interval crosses at most one
power-of-two boundary, so partitioning into two intervals gives the same
bound. Thus the accepting parity of X6 has conditional probability
1/2+o(1), also after imposing the source unit condition.

Force 1 0^R 1 with R>=(p+1)log_2 m and use L1210's polynomial source
bound, whose failure probability tends to zero. On the accepting half,
Y_X6(x1)>=2^R; the intersection with the controlled-source event is
nonempty. This excludes weak Y_X6 with constant U on every sufficiently
large guarded domain. The same proof, using L1209's endpoint minimum,
works when bounded U is determined by a fixed modulus and a fixed
bit-length phase: its source-minimum event on this family is a union of
fixed congruence classes, and (PB) applies to that event.

**Exact remaining gap.** For a general bounded automatic U, the source
minimum language need not be a fixed congruence event. The needed sum has
an additional automatic weight in h, schematically

    sum_h 1_{source minimum}(x0(h)) t(Ah+b_u).

(AP) does not bound this product. Nor does a marginal statement that
t(Ah+b_u) is balanced imply balance on the source event. General finite
groups need corresponding matrix-valued joint estimates and an accepted
fiber intersection, after the deterministic factors of the congruence example above are
accounted for. These are unproved here, not supplied by the calculation.

## Finite chains replace the joint law for zero-count masks

If Y strictly increases across every segment of a guarded chain and
(U,Y) is weak at every underlying step, U strictly decreases at every
segment. A range of size B cannot accommodate B such decreases.
This avoids an automatic source-minimum law entirely.

More generally, at most b upper drops in L>=2b+2 segments leave two
consecutive upper-equal segments. On each, U is equal at all underlying
steps. If Y at their common point is zero, no strict lower decrease
can occur on the following segment in a nonnegative domain. If Y there
exceeds its preceding value, the preceding segment violates weakness.
Claims about strict rewrite uses require actual rewrite steps and full
weak orientation; T-endpoint weakness alone says nothing about arbitrary
mixed intermediate string values.

The retained exact W^4 witness has two 44-step segments with values
1136 < 1049831 < 274877908543 and odd zero-bit parity throughout its
three endpoints. Its forced windows are 1 0^20 1 at bit 143 of the
first target and 1 0^38 1 at bit 231 of the second. Exact integers and
construction parameters are in `evidence/assets/two_segment_chain.json`.
The checker replays every parity, unit condition and E4 guard and the
six-state matrix values; it does not infer arbitrary lengths from this
one witness.

[[theory/models_computation/guarded_mod8/L1212_zero_count_mask_chain_obstruction/_index|L1212 constructs arbitrarily long chains above every cutoff]]
for all stated zero-count masks, including X6. It supplies the uniform
extension by exact carry loops and independent residue steering, not by
the unresolved joint Fourier estimate. It uses no L1205 premise.

The analogous eventual acceptance problem for general noncommuting
support is open. The
[[research/models_computation/guarded_mod8_termination/chain_pumping|periodic-preimage route]]
controls earlier values simultaneously and isolates that problem as a
finite carry/support reachability question for each fixed choice of
words and chain length. The unbounded-upper and unbounded-survivor
cases retain separate gaps. No finite ideal calculation or distribution
claim supplies a termination certificate for Conjecture 4.13.

All positive orbit comparisons use finite integers. The Fourier estimate
counts free finite choices and their intersections, not one purported
typical infinite orbit. The 3x-1 and 5x+1 cycles remain uncertified.
All retained results have author standing only.
