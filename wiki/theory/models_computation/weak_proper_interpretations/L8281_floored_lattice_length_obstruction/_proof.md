---
name: theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_proof
desc: "Exact integer endpoints with any common odd suffix and simultaneous fair bulk words."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_proof

## Exact integer endpoints with a free common suffix

Fix any odd j-bit suffix gamma. Choose t>=1 and s=j+t. Lift gamma to the
unique r modulo 2^s whose shortcut parities at times j,...,s-1 are all odd.
Each next parity is a bijective function of the next bit, once the preceding
bits are fixed, because the relevant affine numerator has odd multiplier. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

Write T^s(z)=(q z+C)/2^s on this residue class, where q=3^o and o>=t.
For K large let e=2^(s+1)+C and choose a simultaneously satisfying

    a 2^(K+s+1) = e mod q,
    a = (r+1)3^(-K) mod 2^s.

CRT gives one class modulo q 2^s. It is even. Put

    n=a 2^K-1,
    x=(2^(s+1)n-C)/q,
    y=a 3^K-1.

The divisibility congruence makes x integral. Modulo 2^s, q x+C=0, and
the original residue r is the unique solution, so x=r mod 2^s. Consequently
T^s(x)=2n, T(2n)=n, and K consecutive odd steps send n to y. The second
congruence gives y=r mod 2^s. All integers are positive for a sufficiently
large. Both endpoints therefore have the same entire s-bit suffix.

The last of the first s steps is odd, so T^s(r)=2 mod 3. Since o>=1,

    e = 2^s(T^s(r)+2) = 2^s mod 3.

Thus rho=a mod q is a unit. With a=qQ+rho and h=K+s+1,

    x=Q 2^h+d,  d=(rho 2^h-e)/q.

For K large, 0<=d<2^h. The digits of d differ in only a bounded terminal
part from the first h digits of rho/q. Indeed d=floor(rho 2^h/q)-floor(e/q)
when the indicated residues are matched. Subtracting a fixed integer changes
only a bounded suffix: the rational expansion has a fixed period containing
both digits, and therefore has a bounded zero-run length for any borrow.

Multiplication by 2 runs through every unit modulo 3^o, with period
2*3^(o-1). One elementary proof uses 4=1+3 and
v_3(4^(3^k)-1)=k+1, proved successively by the binomial expansion. A fixed
J-bit binary block corresponds to a dyadic interval for
the fractional part u/q. Counting units in that interval gives relative
frequency error O(2^J/q). Any long subinterval of the repeated period has
the same frequencies up to a boundary error O(period/length).

Choose a uniformly from its admissible class in [2^M,2^(M+1)), where
M=floor(K log_2 3)+C0 and C0 is a sufficiently large constant after q,s
are fixed. The Q block has bounded density relative to uniform canonical
words of its length. The last M bits of y have bounded density because
multiplication by odd 3^K is invertible modulo 2^M and the admissible a
are distinct there. For a block with either of two possible lengths, the
unconditional mass at each length is bounded by a fixed multiple of the
uniform word law of that length; this does not condition on a rare length
class. The high block floor(y/2^M) lies in an interval of size
comparable to 3^K. Each high value has at most

    2^M/(q 2^s 3^K)+1

preimages; this is a bounded multiple of the mean after C0 is chosen. Thus
the high block also has bounded density. This establishes separate marginal
bounds only. No independence of the blocks or the two endpoints is asserted.

Fix J,rho_tolerance,eta needed by the deterministic theorem. First choose t
so that the periodic frequency error is sufficiently small. Then let K grow.
For each random block, the probability of an incorrect J-block frequency on
any interval of length at least a fixed positive fraction of K tends to zero;
this follows by the elementary exponential word-count bound and a polynomial
union bound. The same property for the periodic block is deterministic.
To handle an interval crossing block boundaries, split it into its bounded
number of pieces, discard pieces shorter than a sufficiently small fixed
fraction of eta*rho_tolerance*K, and apply the stronger frequency tolerance
to the remaining pieces. Fixed leading and suffix corrections are negligible.
The marginal failure probabilities sum to o(1), so there exists an admissible
a for which both complete endpoint bulks satisfy all required fair-interval
tests. For each fixed tolerance, the order is J,t,s fixed first, then K
sufficiently large. For simultaneous little-o estimates, take tolerances
decreasing to zero and choose each K after those fixed parameters, so that
all fixed length offsets and suffix lengths are o(K). No fixed rational
period is asserted to have exactly the Bernoulli rate.

Finally

    L(x)=(1+log_2 3)K+O(1),
    L(y)=2 log_2 3 K+O(1),
    L(y)/L(x) -> q0=2 log_2 3/(1+log_2 3)>1.

Together with [[theory/models_computation/weak_proper_interpretations/L8280_finite_phase_fair_word_transfer/_index|the deterministic phase theorem]],
choose gamma containing a synchronizing suffix. The two endpoint readouts
satisfy p_0(x)=r L(x)+o(L(x)), p_0(y)=r L(y)+o(L(y)), with the same r>=0.
Hence W=L+p_0 increases from x to y. At least one actual edge on their
displayed finite orbit segment increases W. This is an author proof of the
format obstruction, not of any divergent orbit.


The 3x-1 analogue replaces n=a*2^K-1 by n=a*2^K+1 and uses that
map's affine constant. The evidence checks both signs. Excluding this
particular format is compatible with bounded 3x-1 cycles: boundedness
does not imply existence of this format. No divergent orbit is inferred
from any of these finite expanding segments.
