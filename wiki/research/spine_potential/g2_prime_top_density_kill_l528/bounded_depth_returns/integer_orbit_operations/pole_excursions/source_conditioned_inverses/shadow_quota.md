---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/shadow_quota
title: "An unrestricted shadow optimum and ordinary finite-quota barriers"
desc: "Complete inverse optimization for the zero shadow of 110 repetition, its ordinary finite realizations, and two tested departures."
tags: []
sources: []
created: 2026-10-28T00:20:00Z
updated: 2026-10-28T00:20:00Z
---

# An unrestricted shadow optimum and ordinary finite-quota barriers

***

The arguments here are author-recorded. They prove
[[theory/g2_divergence/pole_excursions/L8397_periodic_zero_shadow_optimum/_index|L8397's unrestricted formal optimum]],
[[theory/g2_divergence/pole_excursions/L8398_ordinary_inverse_quota_barrier/_index|L8398's ordinary finite-quota barrier]], and
[[theory/g2_divergence/pole_excursions/L8399_guarded_short_shadow_escape/_index|L8399's paid short escape]].
No ordinary divergent orbit is constructed or excluded by the barrier alone.

## Definitions

For a binary word W of length L and weight A, let
F_W(x)=(3^A x+C_W)/2^L, where an odd bit at position i changes
C to 3C+2^i and an even bit leaves C unchanged. Its multiplier is
P_W=3^A/2^L. The forward odd and even maps are (3x+1)/2 and x/2.
An admissible inverse at a dyadic rational uses E(x)=2x or
O(x)=(2x-1)/3, requiring each intermediate value to remain dyadic.
Thus an odd division must cancel its factor of three. Give E weight
1/2 and O weight 3/2; the product is the corresponding forward
multiplier. Formal values may have either sign.

Let W_t be the length-t prefix of 110110..., let A_t be its weight,
P_t=3^A_t/2^t, and w_t=F_W_t(0). Then

    max {P_V : V is any finite admissible inverse at w_t} = P_t. (1)

Reversing W_t attains the maximum at zero. Equation (1) has no length,
even-step or odd-step restriction. Zero is a formal starting value;
its ordinary shortcut orbit does not follow W_t.

## A native signed-basin bound

Set S(u)=(3u-1)/2 for odd positive u and u/2 for even u. Suppose a
native positive integer S segment of length l goes from u to 5, with
multiplier Q=3^a/2^l. Put lambda=(9/8)^(1/3). Then

    Q*u <= 5*lambda^l.                                    (2)

Indeed, u>=5: the ordinary orbits of 1,2,3,4 go to the fixed point 1,
not to the cycle 5,7,10. Before the first visit to this cycle, every
odd input v is at least 9. Its multiplicative correction
3v/(3v-1) is at most 27/26<lambda; the last comparison follows from
(27/26)^3<9/8. Even steps have correction one. A complete cycle has
correction 9/8=lambda^3. An incomplete terminal cycle beginning at 7
has two steps and correction 21/20<lambda^2, since
(21/20)^3<(9/8)^2; beginning at 10 it has one even step. Multiplying
these factors proves (2). This uses ordinary integers in this
specified basin, including the exclusion of small odd inputs.

## Inverses before and after binary clearing

The native negative 3x+1 cycle from -5 follows 110. Let c_t be its
phase, one of -5,-7,-10. Affine composition gives

    w_t=c_t+5*P_t,    v3(w_t-c_t)=A_t.

Every admissible inverse prefix with at most A_t odd divisions has
the same ternary guards at w_t and c_t. Before its i-th odd division,
their difference still has ternary valuation at least A_t-i+1>=1.
Starting at c_t, each such inverse is a native negative integer
inverse; denote its endpoint by -u and its length and multiplier by
l,Q. Append the remaining h=0,2,1 native cycle steps from c_t to -5.
If their multiplier is R, then P_t R=lambda^(t+h). Applying (2) to
the combined native segment and dividing by R gives

    u*Q <= 5*P_t*lambda^(l-t),    u>=5.                    (3)

For l<=t, (3) implies Q<=P_t. If the prefix has exactly A_t odd
divisions, substitute Q=3^A_t/2^l in (3): a putative l<t would give
(u/5)*2^(t-l)<=lambda^(l-t)<1, impossible. Therefore no admissible
inverse can use its (A_t+1)-st odd division before its t-th step.

After exactly t inverse steps, the binary denominator has disappeared:
both inverse branches remove a factor of two from the denominator
when it is present, and their ternary divisions are integral in the
dyadic ring. If a<=A_t odd divisions were used, the endpoint is

    b=-u+5*3^(A_t-a)>=0.                                  (4)

Nonnegativity follows from (3) at l=t. If b>0, then a<=A_t-1,
since u>=5. Consequently the multiplier of this first t-step inverse
part is at most P_t/3. If b=0, only subsequent even inverses are
admissible; they reduce the multiplier.

For b>0, every further integral inverse remains a positive integer.
Let its final ancestor be z>=1 and let Q_total be the whole
multiplier from z to w_t. All forward affine injections are
nonnegative, so

    Q_total*z <= w_t=5*P_t+c_t < 5*P_t.                    (5)

If z>=5, this proves Q_total<P_t. If z is 1,2,3 or 4, its native
positive forward multiplier up to any point is at most 9/4. The
literal paths are 1,2; 2,1; 3,5,8,4,2,1; and 4,2,1. Each further
1,2 lap has multiplier 3/4. The final t-step part has multiplier at
most P_t/3, giving Q_total<=(3/4)P_t. Together with the l<t case,
these exhaust all finite inverse words and prove (1). At t=0, zero
has only even inverses and maximum one.

## Ordinary sources that exhaust any fixed extra quota

For every r,M>=1 there is one positive ordinary n divisible by 3^M
whose actual word is (110)^r followed by even steps until reaching 1.
Write L=3r, A=2r, C=5(9^r-8^r). Choose k with

    2^k=C mod 3^(A+M),    k>L,    2^k>C,
    n=(2^k-C)/3^A.                                       (6)

Such k exists. The identity v3(4^(3^j)-1)=j+1 follows by induction
from the factorization of z^3-1 with z=1 modulo 3. Hence 2 has
order 2*3^(N-1) modulo 3^N, equal to the number of units. It
generates all units, and C is a unit. Adding multiples of that order
to k satisfies both size inequalities.

Equation (6) makes n positive and divisible by 3^M. Modulo 2^L it
satisfies n=-C*3^(-A). The parity-word map is a bijection from
residues modulo 2^L to binary words of length L: induction fixes
the first parity and then divides by two using an odd invertible
coefficient. Equivalently, the final integrality condition for a word
determines that unique cylinder. Thus W_L is the actual word of n,
with endpoint 2^(k-L). This proves the entire future consists of the
stated prefix, a halving tail and the 1,2 cycle.

Let d(x)=v2(x+1) and
D_n(s)=max_{v>=0}(3d(T^(s+v)n)-2v). The length of the native
initial odd run is exactly d(x). All odd runs of the constructed
orbit have length at most two, including its infinite future. Hence
D_n(s)<=6 for every s>=0. Every prefix of (110)^r has multiplier
at least one, and P_n(3r)=(9/8)^r.

At any t<=L, write x_t=T^t(n). Its difference from the formal
shadow satisfies

    x_t-w_t=P_t*n,    v3(x_t-w_t)>=A_t+M.

Every inverse word with at most A_t+M odd divisions therefore has
identical ternary guards at x_t and w_t, however many even inverses
it uses. Its multiplier is at most P_t by (1). Reversing the actual
original prefix attains P_t. Thus the exact ordinary maximum is

    max {P_V : V ordinary inverse at x_t, O(V)<=A_t+M}=P_t. (7)

All inverses from the positive x_t are positive when integral.
This is one ordinary source throughout its complete prefix. Changing
r or M changes that source; it does not extend a fixed n indefinitely.

The sources in (6) all converge. Their later halving tails lose the
forward multiplier floor. Thus (7) refutes a fixed extra odd-division
quota supplier from the stated shallow full-depth and finite-prefix
conditions. It does not refute unbounded adaptive inverses, the
all-future minimum-completion condition, or L528. The infinite formal
binary word 110110... represents -5, not a positive integer. No
compactness argument supplies an infinite ordinary witness here.

## Exact departure tests

For W=(110)^r0, an exact all-length inverse decision gives maximum
3/2 for r=2,...,9 and maximum P_W for r=10,11,12. In particular
r=10 refutes the assertion that every departure from the native
110 history supplies a strict formal gain. No all-r extension is
claimed. The r=10 layer after |W| inverse steps has 14566 integer
states, all nonnegative.

Here is the finite reduction behind that all-length certificate. At
current denominator 2^d and numerator z, inverse E gives numerator z
at denominator 2^(d-1); inverse O gives (z-2^(d-1))/3 when integral.
Keep the largest odd count at each numerator: all later guards are
the same and the larger count has the larger multiplier. Record also
the maximum over shorter prefixes. After |W| steps, enumerate every
integer endpoint. Negative multiples of three can only take losing
even inverses. If all other endpoints are nonnegative, any positive
ancestor improving P_W obeys z<F_W(0)/P_W=C_W/3^A. In these
examples that strict bound is less than five. The entire ordinary
orbits of 1,2,3,4, with their losing terminal cycles, close every
remaining branch. This is not an inverse-length truncation.

A different word supplies a paid escape:

    W=111100,    V=011101,
    F_W(0)=65/64=F_V(-1),    |W|=|V|=6, O(W)=O(V)=4.

If an ordinary positive n follows W and 3^M divides n, M>=1,
reverse V from T^6(n) and then M native -1 odd inverses. The
result is

    m=(2^M/3^M)*n-1,
    T^(M+6)(m)=T^6(n),    0<m<n.                          (8)

Indeed the two finite inverse stages end first at n-1 and then at
the displayed m. Their guards are paid by the actual factor 3^M in
n. Every intermediate integral inverse from the positive endpoint
is positive. Their complete multiplier ratio is (2/3)^M, which is
also kappa(m)/kappa(n) if n diverges. A literal example is n=15,
m=9, with words 111100 and 1011101 ending at 20. This refutes
the proposed extension of (1) to every word whose forward prefix
multipliers are all at least one. Occurrence of W with its ternary
guard on an arbitrary minimum source is not proved.

## Controls and evidence

For the unchanged pair n=15,m=9 and those two words, the endpoint
residual at common denominator 2^7 is 0 for 3x+1, 486 for 3x-1,
and -10438 for 5x+1. Thus this particular contraction identity does
not transport unchanged. The signed-basin calculation (2) is itself
deliberately a signed control, not a source-descent theorem for that
map. The final positive-injection inequality (5) and native integer
cycle at -5 are specific premises. For 5x+1 the fixed point of 110
is -7/17, so that integer-cycle argument does not apply. Guard
transport alone still has cousins.

The owned `evidence/main.py` recomputes the native bound on 1247
paths through length 18, all-length inverse decisions on the first
30 periodic prefixes and the twelve stated departures, and every
cut of sixteen ordinary sources with r,M=1,...,4. The largest
ordinary source has 122738 bits and is rebuilt from (6). These
checks support the formulas and finite certificates; the written
proofs supply the all-parameter statements.
