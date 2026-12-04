---
name: theory/models_computation/pair_trace/L6051_structured_dense_exclusion/_proof
desc: "Elementary substitution tilings force increasing repetition margins for two dense coded subshifts."
tags: []
sources: []
created: 2026-10-27T23:58:00Z
updated: 2026-10-27T23:58:00Z
---

# theory/models_computation/pair_trace/L6051_structured_dense_exclusion/_proof

Use the shortcut map and margin from
[[theory/models_computation/pair_trace/L6050_orbit_point_repetition/_index|L6050's actual-integer repetition bound]].
The orbit closure is the set of one-sided infinite words all of whose
finite factors occur in the specified substitution fixed point. The
coded subshift also includes arbitrary parity-symbol shifts of its
binary coding. Write lambda=log2(3).

## Fibonacci: the whole subshift

Let phi(A)=AB, phi(B)=A and f_k=phi^k(A), with T-coding A=110,
B=1110. Put ell_k=|f_k|_T. For k >= 2,

    f_k=f_(k-1) f_(k-2),  ell_(k-1) >= ell_k/2.

The following elementary tilings give the required repeated factors.

1. Every element of the Fibonacci orbit closure has a level-k tiling by
   f_k and f_(k-1), possibly starting inside one tile. To see this, take
   longer and longer prefixes as factors of the fixed point. The fixed
   point has the explicit phi^k tiling. Pass to a subsequence with the same
   finite offset and then diagonalize the tile labels. The label word has
   the fixed point's language. Only existence is used; uniqueness and
   recognizability are unnecessary.
2. AA starts at gaps three or five, and is always followed by B. In the
   phi^2 tiling, images are ABA and AB. AA occurs exactly where an ABA
   tile meets the next tile. There is no BB in the preimage, so the next
   such start is three or five letters away. Both next tiles begin AB.
   This language statement passes to the orbit closure.

Consequently, after a possible initial partial tile, an AAB begins within
five level-k letters. It gives the power-prefix

    f_k f_k f_(k-1),

starting at T-time t <= 6 ell_k, of length m >= (5/2) ell_k and period
ell_k. The coded period has o <= 3 ell_k/4. Every coded prefix has
O_t <= 3t/4+1, since four consecutive symbols cannot all be odd. Hence,
putting g=3 lambda/4-1 > 0,

    MARGIN >= [17/2 - 21 lambda/4] ell_k - lambda.

The coefficient is positive by the exact integer inequality
3^21 < 2^34. Since ell_k tends to infinity, the repetition bound excludes every positive
integer whose tail is a coded member of the Fibonacci subshift, including
all shifts and all choices of a finite preceding head.

This proves the Fibonacci exclusion. It supplies no claim that an
arbitrary dense integer word has Fibonacci factors or linear return times.

## Thue--Morse coding

Let theta(0)=01, theta(1)=10, and let X_TM be the orbit closure of its
fixed point. Define h(0)=011, h(1)=1. The T-word obtained from the
zero-gap coding is exactly h(TM) with its initial zero removed:
between consecutive original zeros, h produces `11 1^d 0`, where d is the
number of intervening ones. Thus the dense blocks are 110,1110,11110.

For k >= 1 both h(theta^k(0)) and h(theta^k(1)) have

    ell = 2^(k+1),  o = 3 ell/4.

Existence of their tiling for every shifted element of the coded subshift
follows by the same finite-offset compactness argument as above. There is
no 000 or 111 in X_TM. There is also no alternating factor of length five:
such a factor, in either theta alignment, would give three equal letters
in the preimage. Therefore the first five letters of any preimage contain
00 or 11, beginning in one of positions 0,1,2,3.

After at most one partial tile this supplies an exact square of period
ell beginning at t <= 4 ell. Also h(theta(0))=0111 and
h(theta(1))=1011. These length-four, three-odd tiles give
O_t <= 3t/4+3 for any phase. Thus

    MARGIN >= [6 - 15 lambda/4] ell - 3 lambda.

The coefficient is positive by 3^15 < 2^24. The repetition bound excludes every
positive integer eventually realizing the coded Thue--Morse subshift.
The square-free nature of the zero-gap alphabet is irrelevant: the T-word
has the squares just exhibited. No external substitution theorem is a
premise of this proof.

## Scope and verification

Both conclusions cover eventual shifts and arbitrary finite earlier
heads: their landing value is still a positive integer. Neither says
that a general dense positive word belongs to either subshift. The
external recognizability and balance theorems are not premises.
The same repetition consumer with the appropriate signed carry leaves
cycle words with zero numerator untouched. No conclusion for all
three-minus or five-plus words is inferred.

The exact local evidence checks the finite tilings, the two exponential
coefficient inequalities, and the zero-gap coding. The infinite
conclusions use the displayed compactness and recurrence proofs.
