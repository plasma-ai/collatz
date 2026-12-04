---
name: theory/g0_cycles/L8606_conditional_pair_terminal_rarity/_proof
desc: "Finite local roots pay long transports by prescribed words and short shifts by unconditioned local tails."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L8606_conditional_pair_terminal_rarity/_proof

***

Standing: author-recorded conditional implication, not independently reviewed. Use [[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|the source and normalization conventions]] and [[research/g0_cycles/dyadic_hole_lifting/actual_transport/local_tail_interface|the explicit uniform TAIL hypothesis]].

## Actual units and an odd integral shift

Write the crossing pair as x_c-x_a, with actual signed normalizer u.
Write the terminal form in coordinates x_c as lambda*(x_c-kappa).
Cancellation of its Q*x0 coefficient says u=u'*lambda. Thus lambda is
a nonzero 2,3-unit. The normalized residual is exactly

    Z=-u*(x_a-kappa).

Every terminal affine constant lies in Z[1/6], so kappa is in Z[1/6].
Actual normalized numerators over D are odd; hence DZ is even. If
u=sign*2^-s*3^-t, this gives

    v2(x_a-kappa)>=s+1,    v3(x_a-kappa)>=t.

Since x_a is a 2-adic unit and is integral at three, kappa is an ODD
INTEGER. Also N(Z)=N(x_a-kappa). For a distinct |Z|<2, DZ even gives
N(Z)<1. All these facts concern the actual amplitudes; arbitrary pure
unit slopes alone do not guarantee a match.

## Integral backward words

This lemma uses the integrality of the VIRTUAL SHIFT, not integrality of
the source. The five inverse full-block maps are

    (16y-65)/81,
    (64y-179)/81, (64y-125)/81,
    (64y-89)/81,  (64y-65)/81.                    (P-INV)

Aligning a backward endpoint with a block boundary costs at most three
letters and leaves magnitude at most E(y)=(512/27)|y|+11. Each complete
inverse block has contraction at most 64/81 and additive magnitude at
most 179/81. Choose q with (64/81)^q E(y)<1. After q blocks every
integer odd predecessor has magnitude below 1+179/17<12 and is negative:
if predecessors had stayed positive their value would be less than one,
and once negative they stay negative. Thus it belongs to

    {-11,-9,-7,-5,-3,-1}.

The complete exact finite remainder of P-INV on this set has only

    -1 <- -1 via 1111,     -1 <- -3 via 3111.

One more integer block therefore forces its current endpoint to be -1.
A forward literal odd path from -1 consists only of ones. Consequently
an odd integer y!=-1 has no literal backward BOD path longer than

    B(y)=3+4(q+1)=O(log(|y|+2)).                 (P-BACK)

The odd integral predecessors of -1 over arbitrarily long allowed words
are exactly -1 and -3; the -3 possibility occurs at the earliest endpoint
and must be retained. There is no earlier integer predecessor of -3.

If v3(x_c-kappa)>=t, its virtual predecessors along any t nonclosing
source letters are odd integers, since their denominators divide powers
of three and their differences from the actual source predecessors are
3-integral. Thus, whenever c has B(kappa) nonclosing predecessors,
kappa!=-1 implies t<B(kappa). This is a useful actual-content constraint,
but by itself it does not prove the general PT payer.

`wiki/research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/util/pt_integer_decoder.py` checks the finite trapping graph and the forward
behavior of all 29 candidate integer shifts in the finite shift fixture. Apart
from -1, these either encounter a forbidden exponent or reach -1 (-3
does the latter). A forced prefix reaching -1 projects to the next
original pair; otherwise the binary content is bounded. Combined with
P-BACK this already pays that FIXED finite candidate set eventually.
It does not establish that these 29 exhaust growing terminal words.

## Finite local roots and distant transport

Choose the first active vertex b of the terminal form as its local
coordinate. [[theory/g0_cycles/L8605_unit_slope_canonical_support/_index|L8605 bounds]] its whole support by the absolute B. There are
therefore finitely many possible local words, relative integer height
vectors, canonical ordering choices and primitive coefficient vectors.
Writing the form as lambda_b*(x_b-rho) gives a FIXED FINITE set R of
possible rho in Z[1/6], independent of K. Its size and coefficient
heights need not be computed. No assertion that R is the 29-shift
sample is made. All-equal fallbacks and reduced pairs belong to R.

The shift in the actual-unit reduction is the affine transport of rho from b to c. Consider
its two orientations; neither crosses the closing step.

**Forward, c>=b.** If the final transported value kappa is an odd
integer, every intermediate value is a 2-adic unit. A negative binary
valuation persists and decreases under (3x+1)/2^e; an even 2-integral
value would create one at the next step. The denominator at three
clears in at most q=max(0,-v3(rho)) forward steps. Thus, after a
uniform constant Q depending only on R, any sufficiently long transport
passes through an odd INTEGER in a fixed finite seed set S. Its
remaining word is a uniquely prescribed literal integer trajectory:
at each integer the exponent that gives an odd successor is unique.
It may stop when that exponent is not 1 or 3. No conjecture about
termination of these integer trajectories is required.

Let l(K)=ceil(64 log2(log2(K+4))). A transport longer than Q+l(K)
forces at least l(K) consecutive prescribed letters from one seed in S.
Under the unconditioned BOD law, each complete specified block has
probability at most 1/2 (1111 has 1/2; each 1113 permutation has 1/8).
An interval of l letters contains at least floor((l-6)/4) complete
blocks. Union over the finite seeds and O((log K)^2) possible terminal
start/end positions gives probability

    O((log K)^2 * 2^(-l(K)/4)) = o(1).           (P-LONG)

There is NO conditioning on the terminal form, its heights, actual units,
or its word in this estimate. Their realization only shrinks the event.
In particular a seed trajectory that continues forever is still paid
by the probability of prescribing its finite word.

**Backward, c<b.** A negative ternary valuation of rho cannot be repaired
by (2^e*y-1)/3, so no integral kappa is possible in that case. Otherwise
the binary denominator clears in a bounded number of inverse steps.
One additional inverse step makes the value odd; this extra step matters
if the clearing step produces an even integer. Every intermediate value
is 3-integral if kappa is integral, since a negative ternary valuation
can never be repaired backwards. Hence after a uniform bounded number
of steps there is an odd integer in a fixed finite set S'. P-BACK now
bounds every remaining backward path unless that seed is -1. In the
latter case kappa is -1 or -3. Consequently all backward integral
shifts lie in a fixed bounded set. No long-word conditioning is needed.

Outside the o(1) event P-LONG, all integral shifts therefore satisfy

    |kappa| <= C1*(log2(K+4))^64,                (P-SMALL)

for a fixed, possibly very large C1. This follows from
|T_e(y)|+1 <= (3/2)(|y|+1) in the short forward case; backward shifts
are bounded already. The constants are uniform but no practical onset
is supplied by this deliberately coarse support bound.

Now union over ALL integers in P-SMALL, before exposing ANY source
blocks. For a fixed kappa and initial index a, T=x_a-kappa has support
length zero and coefficient bit bound b=O(log log K). Its binary
virtual value is alpha_a-kappa, where the reduced denominator of
alpha_a is EXACTLY 3^(K-a); therefore it is nonzero for every integer
kappa. The beta!=0 qualification in TAIL is satisfied, not dropped.
The denominator assertion follows backwards from alpha_(K-1)=-1/3:
if its numerator is prime to three, multiplication by 2^e_i followed
by subtraction of a positive power of three keeps it prime to three.
More precisely the recursion is
N_i=2^e_i*N_(i+1)-3^(K-i-1).

Let H0=floor(log2(1/(16(1-rho_cycle)))). The source conventions supply x_min>=2^H0
and H0=O(K). The defining upper-convergent inequality
0<E/K-log2(3)<1/K^2 gives 1-rho_cycle<1/K and thus
H0>=log2 K-O(1). Choose r=floor(eta*H0), with an absolute eta>0
small enough that r<=k0 and 2^r*3^r<2^(H0-1). Eventually
r>=1024(b+16), while |x_a-kappa|>=2^(H0-1). Hence N(T)<1 forces
v2(DT)>=r or v3(DT)>=r. The stated TAIL hypothesis gives
an upper bound C*exp(-c H0), with positive absolute c. Its two primes
are added, never multiplied.

The number of integer kappa in P-SMALL and initial positions a is only
a fixed power of log K. Therefore

    Pr(any such N(x_a-kappa)<1)
       <= (log K)^C2 * exp(-c H0) = o(1).        (P-SHORT)

Crucially, P-SHORT unions over fixed numerical shifts, rather than
conditioning on their terminal encoding. The ternary decoder is intact.
Together P-LONG and P-SHORT prove the stated conditional PT theorem.
