---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/backward_cones/first_minimum
desc: "Exact shortest-direction changes characterize irrationality for multiplier three, with a multiplier-five counterexample."
tags: []
sources: []
created: 2026-10-29T12:19:17Z
updated: 2026-10-29T12:19:17Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/backward_cones/first_minimum

***

Standing: author-recorded elementary proof, with exact finite checks. No
independent verification, H1 irrationality, or proof of L527 is asserted.
All polynomials and lattice directions retain the complete original prefix.

## 1. Definitions and a uniform bound

For a Boolean shortcut 3x+1 word, write

    D_t=3^(s_t), B_t=2^t,
    B_t x_t=D_t X+c_t,
    Gamma_t={(a,b) in Z^2: a c_t+B_t b=0 mod D_t}.

Let ell_t be its Euclidean first minimum, choose any shortest nonzero
w_t=(a_t,b_t), and put

    K_t=(D_t+c_t+B_t)/B_t,       Theta_t=ell_t/K_t,
    v_t=(a_t c_t+B_t b_t)/D_t.

The original direction is the primitive integer pair obtained from
(a_t,v_t), with its first nonzero entry positive. It is this direction,
not the moving endpoint slope, whose changes are counted below. Gamma_t
has determinant D_t. The two-dimensional reduced-basis argument gives
ell_t^2<=2D_t: extend a shortest vector to a basis, reduce the parallel
component of the second to at most ell_t/2, and use that the second
cannot be shorter than the first. In fact this gives 2D_t/sqrt(3).

The complete carry updates imply

    K_(t+1)=3K_t/2                 at an odd letter,
    K_(t+1)=(K_t+1)/2             at an even letter.

Since K_0=2 and K_t>=1,

    K_t<=2(3/2)^(s_t),
    K_t^2/D_t<=4(3/4)^(s_t).                         (1)

No pd or density assumption is used. In particular this bound includes
arbitrary shallow bursts and long even gaps.

## 2. A change of original direction has a definite price

A next-time vector (a',b') pulls back to Gamma_t as

    (a',2b')                       at an even letter,
    (a',(a'+2b')/3)                at an odd letter.

For the odd case, membership in Gamma_(t+1) forces a'+2b' divisible by
three. These maps preserve the original pair (a',v'), and their Euclidean
operator norm is at most two. If the two original directions differ,
w_t and the pulled-back w_(t+1) are independent vectors in Gamma_t.
Their nonzero determinant has absolute value at least D_t. Thus

    2 ell_t ell_(t+1)>=D_t.

Using K_(t+1)<=3K_t/2 and (1) gives

    Theta_t Theta_(t+1)>=D_t/(3K_t^2)
                           >=(4/3)^(s_t)/12,
    max(Theta_t,Theta_(t+1)) >= (2/sqrt(3))^(s_t)/sqrt(12).   (2)

The positive-cone argument then provides, at one of these two
prefixes, a primitive original affine polynomial with positive
coefficients and binary precision minus log height at least

    (s_t/2) log2(4/3)-log2(12 sqrt(3)).                    (3)

The binary part of its full coefficient gcd is charged exactly, as in
the cone proof. This is a lower bound conditional on a change of
direction; it does not say that an H1 word must make that change.

## 3. Stabilization means a rational source

Let xi be the unique two-adic source of the infinite word. Suppose its
original shortest direction is eventually a fixed primitive pair (A,V).
For s_t>=1 a shortest vector cannot have a_t=0: such a vector has length
at least D_t, whereas ell_t^2<=2D_t<D_t^2. Choose A>0. Then

    (a_t,v_t)=m_t(A,V),
    |m_t|<=sqrt(2)3^(t/2)/A.

The complete prefix identity says

    a_t xi+v_t in 2^t Z_2.

Consequently

    v2(A xi+V)>=t-v2(m_t)
       >=(1-(log2 3)/2)t-O(1) -> infinity.

Thus A xi+V=0. This step explicitly pays the possible powers of two
in the original coefficient gcd; parallel original pairs alone would
not suffice without it. The source is rational. Since xi is in Z_2
and (A,V) is primitive, A is odd.

Conversely take a reduced rational xi=p/q in Z_2, with q>0 odd, and
C=max(|p|,q). At every prefix there is the lattice vector

    z_t=(q,-(D_t p+q c_t)/B_t).

Its original pair is (q,-p), so it is primitive *in Gamma_t* even if
its endpoint coordinates have a common divisor. Its length obeys

    ||z_t||<=q+|D_t p+q c_t|/B_t<=C K_t,
    ||z_t||^2/D_t<=4 C^2(3/4)^(s_t).                     (4)

If the word has infinitely many odd letters, the last ratio tends to
zero. Once 4 C^2(3/4)^(s_t)<1, any independent lattice vector has length
at least D_t/||z_t||>||z_t||, by the determinant. Parallel lattice
vectors are integer multiples of z_t because (q,-p) is primitive.
Thus z_t is the unique shortest direction, up to sign, from then on.
This gives an explicit sufficient rational-lock threshold.

For words with infinitely many odd letters, the following are therefore
equivalent:

    xi is irrational;
    the original shortest direction changes infinitely often;
    Theta_t is unbounded.

For the last equivalence, use (2) at the infinitely many changes and
s_t->infinity. A rational source has Theta_t<=C at *every* time by
(4), without a threshold. A word with only finitely many odd letters
has rational source -c/D and bounded Theta_t, so the equivalence between
irrationality and unbounded Theta extends to that case as well. The
direction-stabilization equivalence was stated only for infinite odd
count, and is not extended past that hypothesis.

The unbounded sequence is over all complete prefixes. No assertion
places its witnesses at pd positions. Certificates at any complete
prefix already evaluate at the same original M and can serve the integer
ceiling, so this is not a loss in that consumer.

## 4. Consequence for the H1 attack, and the failed local repair

The cone supplies a constructive positive guard, but its unbounded
first-minimum criterion has exactly the force of source irrationality
on the formal-word domain. It is not an independently proved H1 input.
The whole-pillar gap is still to exclude positive integer H1 sources.
Proving irrationality of every formal H1 source would also exclude every
rational source of that kind; that stronger statement is not identified
with L527, and no strictly weaker keystone is claimed.

In particular a fixed positive integer M does not produce more and more
original shortest directions: after the explicit threshold it produces
exactly (1,-M), for any of its orbits. The moving endpoint vector is
(1,-x_t). No contradiction follows from calling it exceptionally short.
An H1 argument forcing new directions would have to use an additional
arithmetic fact to contradict this conclusion. Neither pd's discounted
depth inequality nor the determinant estimate provides that fact here.

During d consecutive odd steps, any persistent endpoint vector obeys

    b_(t+d)=a+(3/2)^d(b_t-a).                            (5)

In the positive-root case a=q>0 and b_t=-q x_t<0. For a long large-value
run, its squared size divided by D is multiplied approximately by
(3/4)^d. Thus a deep odd run moves this rational direction farther into
the range where it is the unique short direction; it does not by itself
force a change. Formula (4) is the exact uniform bound, so this observation
does not rely on the approximation. Positional H1 still might rule out
an infinite such itinerary, but that is the unproved arithmetic step,
not a proved rotation law. Finite H1 prefixes cannot refute or prove it.

This is an exact failure point for the proposed local pd-to-rotation
repair, not a universal obstruction to growing phases, all original
polynomials, or L527. The direction-change mechanism and rational-lock
mechanism have both been tested below; no universal obstruction to other suppliers is asserted.

## 5. Transported controls and the multiplier threshold

For 3x-1 replace c by -c and use y=x-1. The reverse odd pullback is
(a',(-a'+2b')/3). Bounds with |c| give the same rational-lock statement.
The positive-original-coefficient guard must be checked separately:
the carry is negative. The cycle through five locks to the original
pair (1,-5), which has a positive integer root and fails that guard.
Its transported depths are bounded. The seed-seven phase control
Delta(s)=9(s-7)/4096 retains its exact zero at seven; no lattice change
removes it.

For a general odd positive multiplier a, the analogous rough estimate is

    K_t<=2(a/2)^(s_t),       K_t^2/a^(s_t)<=4(a/4)^(s_t),

where K_t=(a^(s_t)+c_t+2^t)/2^t and c_t is positive carry. At odd steps
K_(t+1)=(a/2)K_t-(a-3)/2, so this upper bound holds for a>=3. The
decay used in (1) is specific here to a=3; it reverses for a=5. The
5x+1 cycle through one still passes its direct lattice and ceiling
checks, with bounded depths in y=3x+1.

There is an exact counterexample to extending the irrationality criterion
to multiplier five, even on a formal positional H1 family. Consider

    word = product over i>=0 of 1^(4+i+epsilon_i) 0,
    epsilon_i in {0,1}.

Successive depths differ by zero, one, or two. Their start scores
3d_i-2t_i strictly decrease. The pd offsets in the i-th run satisfy
5j<=5d_i-3d_(i+1)+2, so their remaining depths are at least
ceil((3d_(i+1)-2)/5), tending to infinity. Even positions are beaten by
the next start. These are recurrent formal H1 words, with transported
depth equal to the remaining odd run. They are not asserted to have a
positive integer realizer.

At every late prefix the zero count is O(sqrt(s_t)). The index bound gives

    Theta_t<=sqrt(2) 2^t / 5^(s_t/2)
       =sqrt(2) 2^(t-s_t)(2/sqrt(5))^(s_t) -> 0.         (6)

An explicit irrational member is obtained by enumerating the rationals
p/q in Z_2 (q odd, q>0, gcd(p,q)=1), by increasing max(|p|,q) and then
q and p. At stage i, take epsilon_i=1 if the i-th rational's parity
word has the prefix already chosen followed by 1^(4+i)0, and take
epsilon_i=0 otherwise. In either case the chosen block excludes that
rational. The unique source of the infinite word is therefore irrational.
Every stage is a finite parity test; the construction is explicit.
It satisfies the preceding H1 and Theta->0 formulas. This checks the
failing multiplier hypothesis by a constructed counterexample rather
than assuming the five-map shares the three-map estimate.

## 6. Exact first tests and evidence

`evidence/util/lattice_dynamics.py` checks all 4094 edges of the binary prefix tree
through length 11, all lattice maps, determinant divisibility, K bounds,
and the squared integer switch inequality. It checks 240 steps each of
ten reduced rational sources, including denominators 3, 5, 7 and 9,
and verifies every qualifying rational-lock threshold and full original
pair. On the retained formal words, the observed numbers of changes are
354 through t=1066 for TM; 123 through t=385 for diffuse depths; 419
through t=1236 for shallow bursts; and 308 through t=975 for the
two-thirds ramp. These finite counts do not prove infinitely many changes.

`evidence/util/bezout_and_controls.py` checks the actual 3x+1 seed seven, 3x-1 seed
five and 5x+1 seed one for 180 steps, retaining signs and the complete
original coefficients. Its first 40 diagonal five-map blocks exclude
the first 40 enumerated rationals literally; infinitude and irrationality
follow from the argument, not from that finite test. The same script
regenerates all modular full-head determinants for the content witnesses.

All computations use exact integers. Displayed logarithms are summaries;
the transition, lock, gcd and Bezout conclusions use integer equalities
and inequalities. Neither finite sample is promoted to a universal H1
claim or an independently verified theorem.
