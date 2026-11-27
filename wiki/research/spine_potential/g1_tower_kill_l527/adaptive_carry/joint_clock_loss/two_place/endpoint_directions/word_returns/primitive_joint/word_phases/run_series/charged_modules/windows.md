---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/windows
desc: "Exact restart costs yield a local fixed-window condition; subexponential burst words refute a stronger geometric inference."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/windows

***

All new arguments here have author standing. Finite controls do not supply a cofinal estimate or settle L527.

The fixed-window result is [[theory/g1_tower/L12063_toll_one_fixed_window_clock/_index|L12063]]. The external premise is [[../library/evertse_1984_sums_of_s_units/_index|Evertse (1984), Theorem 2, display (14)]].

A toll-one (TO) chain has positive run lengths r_j and ordinary positive banks satisfying 2^(r_(j+1)+1)m_(j+1)=3^r_j m_j+1. Here r_j tends to infinity and M=m_0 is fixed.

Let a=log2 3, sigma_l=sum_(h<=l)r_h, sigma_(-1)=0,
Y=2^r_0 M, c_l=2^(l+sigma_l)/3^sigma_l, and
C_J=log2(Y+sum_(l<J)c_l). For tending runs the real series converges,
so C_J is bounded. Exact elimination gives

    log2 m_J = a sigma_(J-1)-sigma_J-J+C_J.                 (1)

Its constant uses one fixed Y.

For t=J+r put L=sigma_t-sigma_J+r. The eliminated right side has
r+1 positive input terms summing to 2^L m_t. Evertse (1984) Theorem 2,
display (14), with Q and places {infinity,2,3}, selected place {2}, gives

    L <= log2 m_J + epsilon log2(2^L m_t) + c_r(epsilon).   (2)

The maximum binary norm is one, the product of input S-norms is
out(m_J)<=m_J, and the largest input coordinate is at most the sum.
Positive subsums cannot vanish. The published fixed-dimensional theorem is the external premise.
The theorem has fixed dimension r+1; its exceptional-subspace induction
does not provide the desired rate for c_r as r grows.

Substitution of (1), with no unspecified O(epsilon), gives

    sigma_t+t <= a sigma_(J-1)+C_J
                 +epsilon[a sigma_(t-1)-sigma_J-J+C_t]
                 +c_r(epsilon).                          (3)

For fixed r, drop negative terms, use sigma_(t-1)<=sigma_t, then let
epsilon decrease through fixed positive values after taking J to infinity.
This proves

    limsup_(J->infinity) sigma_(J+r)/sigma_(J-1) <= a.      (4)

Constants are fixed before the orbit index tends to infinity.

An explicit sufficient uniform bound is available at epsilon=1/4.
Define R_epsilon=L-log2 m_J-epsilon log2(2^L m_t). Either

    R_(1/4)<=Cr+C,

or the pointwise word estimate

    R_(1/4)<=C sum_(l=J..t-1)log2(3+r_l+r_(l+1))+C          (5)

excludes every positive integer with tending runs. Take J=0 in (3).
Since a<8/5, 1-a/4>3/5, while Cr=o(sigma_t). For (5), use

    log2(3+u+v)<=log2 3+log2(1+u)+log2(1+v).

The sum is o(sigma_t) when all runs tend to infinity; no adjacent-run
ratio assumption is needed. A word-dependent pointwise bound is distinct from a scalar supremum over all words. The sufficient
implication is proved; the uniform pointwise bound is unknown.

### A subexponential burst family has useful fixed windows

At stage k append 2^(k^2) copies of the run k+3. Let A be the
cumulative depth after that plateau. From r=k+3 append successive
floor(3r/2) until the first R>=A, then drop to the next plateau.

All runs tend to infinity and 3r_next<5r+2, including drops, so the
word is formally TO-H1. The logarithm of its clock at stage k is
O(k^2+log k), whereas preceding stages have at least 2^((k-1)^2)
entries: its clock is subexponential in the number of runs.

At the end t of a ramp, R/A is in [1,3/2). Backward geometric
summation, with total rounding error O(log A), gives

    sigma_t=A+3R+O(log A),
    sigma_(t-7)=A+3(2/3)^7 R+O(log A).

Thus sigma_t/sigma_(t-7)>2 eventually. The fixed r=6 estimate (4),
whose upper bound is a<8/5, excludes a positive integer realizer.
The compressed exact test runs through k=16; its ratios are about
3.45 to 4.27. The proof establishes the infinite conclusion.

This is NOT an integer counterexample. It refutes the inference from
subexponential word geometry to the inability of a fixed window to
close a contradiction. Likewise, mere comparability sigma_J=Theta(J^p)
does not justify an exact length coefficient. Under the stronger
regular-variation assumption sigma_J~cJ^p, this particular consumer
needs a window of relative length at least a^(1/p)-1 in the small-epsilon
limit, even before paying c_r. That is not a claim about all certificates.

## Endpoint ties and the extra joint clock

For a positive row

    3^D M+sum_(j=0..r-1)2^f_j 3^g_j=2^L m,

suppose f_0=0<f_1<...<f_(r-1)<L and
D>g_0>...>g_(r-1)=0. Subtract the omitted terms from the endpoint.
Every partial sum has binary valuation exactly the first omitted f_j:
that term is uniquely smallest at two. Its ternary valuation is the
last included g, uniquely smallest at three. Division therefore gives
positive intermediate banks prime to six, and

    2^(f_(j+1)-f_j)b_(j+1)
        =3^(g_(j-1)-g_j)b_j+1,
    g_(-1)=D, f_r=L.

These intermediate ties are endpoint consequences, not independent
extra filters. The additional TO restriction at internal adjacent transitions is the joint clock

    K_j=D_(j+1)+1,
    f_(j+1)+g_(j+1)=f_j+g_j+1.                            (6)

The exact row 45+3+16=64 has banks (5,1,1), because

    2^4*1=3^1*5+1,  2^2*1=3^1*1+1.

It has all the partial valuation ties but K_0=4 is not D_1+1=2.
Thus these conditions alone do not make it the asserted TO word.
The exact tests also realize four positive-run finite words with their
whole original source and verify every intermediate bank and (6).

L1457 refutes unrestricted smooth-sum linear loss, not the restriction
(6). L1459-L1460 do not refute it either. U-TO must exploit this
restriction or further actual-word structure quantitatively; no such
estimate has been obtained here.

A proposed pigeonhole lower-bound argument is unproved. A count of exponent tuples
need not be a count of distinct sums; a collision can give zero.
Nonzero collisions must also retain the relevant height, primitiveness
and nondegeneracy. Those steps were not supplied. No actual-chain lower
bound for c_r is inferred from that paragraph.
