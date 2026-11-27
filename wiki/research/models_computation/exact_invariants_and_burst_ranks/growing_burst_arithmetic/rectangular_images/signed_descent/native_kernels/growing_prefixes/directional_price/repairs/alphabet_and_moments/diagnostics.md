---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/alphabet_and_moments/diagnostics
title: "Native weighting, digit indices and real arcs"
desc: "Exact algebraic repairs and the scope of finite Boolean, jet and arc controls."
tags: []
sources: []
created: "2026-10-29T01:20:00Z"
updated: "2026-10-29T01:20:00Z"
---

# Native weighting, digit indices and real arcs

***

## Full-alphabet constants

For U_(p/q), write w=q x_next-p x in[0,q-1], r=p/q and
K=(q-1)/(p-q). Summing the recurrence gives

    x_j < r^j(x_0+K).

The proposed bound K=1 is false: U_(9/8),1 has x_2=3>2(9/8)^2.
Using the corrected constant leaves its exponential threshold
kappa=alpha log q-log r unchanged.

The binary consumer does not extend VERBATIM. If digits have magnitude<=B,
root removal needs B||Bpoly||_1<q^L after A=(pX-q)Bpoly. A sufficient
input is ||A||_1<(p-q)q^L/B. The finite tail bound is K, so a sufficient
useful-value test is r^(N+1)|A(beta)|>K||A||_1, and the endpoint price uses
x_0+K. Jet thresholds need the same fixed factors. Their asymptotic generic
count obstruction survives. No transport theorem for the unadjusted binary constants is asserted.

### Quantifiers

The original weak-jump test requires N-L>=5, which N>=16 at aspect3/4
does not guarantee. The following ceiling construction and consecutive rational gluing give infinitely many non-jump scales. This
refutes a supplier at EVERY sufficiently large scale, or on a separately
proved gluing chain; it does not by itself refute a supplier choosing an
arbitrary dense subsequence. Native5/4 gluing and consecutive binary
weak-jump gluing are different statements.

A useful nonzero row needs only an unbounded cofinal sequence, since each
sufficiently late row already contradicts its conductor. The rational-description alternative needs the appropriate overlap chain.

### Same-ratio infinite ceiling control

Let x_0=1 and x_(j+1)=ceil(p*x_j/q). This is one infinite positive
integer source, with nonnegative digits w_j in[0,q-1]. A hypothetical
period h from clock t would make

    D=(p^h-q^h)x_t+sum_(j=0)^(h-1)w_(t+j)p^(h-1-j)q^j>0

obey q^(hk)|D for every k, which is impossible. Its finite digit alphabet
then rules out an eventual rational generating function, since a rational
recurrence on finitely many digit states would make the sequence periodic.
The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/skew_recurrences|row-space and rational-gluing argument]] applies with carry coefficient1: if the source
functional vanishes on the whole window kernel, it gives a weak jump;
consecutive weak jumps eventually give a rational generating function.
There are therefore infinitely many non-jump scales. At each such scale
the source image is nonzero and contained in q^L Z. Orthogonal projection
of its source vector, divided by its positive image generator, gives a
nonzero dual vector of length at most

    sqrt(N+1)*(x_0+K)*r^(N+1)/q^L.

For L=floor(alpha*N), skew is at least
exp((alpha*log q-log r-o(1))*N). Thus the universal inverse statement
on the full digit alphabet fails below that rate. This is an infinite
ceiling control at each of the three ratios, not an ordinary Collatz
source; a theorem using the restricted binary digits and actual coset
may escape it. No conclusion about an arbitrarily selected dense
subsequence follows without a compatible gluing hypothesis.

### Entropy

The necessary condition liminf S_j/j>=rho=log2/log3 is valid for a
divergent ordinary source: the exact logarithmic orbit identity has an additive per-step term tending to zero, so its Cesaro average vanishes. The PARITY-WORD SET satisfying it has dimension
h_2(rho). Upper bound: binomial counts at rho-epsilon. Lower bound:
concatenate arbitrary length-m blocks with k ones, k/m>=rho, whose
dimension is log_2 binom(m,k)/m, and let k/m tend to rho. The parity
conjugacy preserves binary cylinder distance.

For multiplier5 only the NECESSARY FREQUENCY SET is shown to have full
measure. This is not a theorem about an actual divergence set; positive
integer sources themselves form a countable set of dimension zero.
No five-map divergence has been proved.

"Every proof must consume this entropy deficit" does not follow. Other
native arithmetic can distinguish the maps. Measured lattice behavior does not establish an impossibility theorem for the native-window frame. In fact T contains
each d_j for1<=j<=N+L, and epsilon_j=1[d_j!=0]; it literally retains the
frequency. The missing step is a quantitative directional theorem.

## Native gap: honest reweighting and the nonlinear repair

Here n_j is the unchanged positive ordinary source, epsilon_j its parity,
S_j its accumulated odd count, g_j=3^(j-S_j), Y_j=g_j*n_j and
d_j=epsilon_j*g_j. Put b=N+1, M=b+L and
K=ker_Z(d_(b+t-i)) for0<=t<L,0<=i<=N.

Set z_i=a_i g_(b-i). Exactly,

    Gamma(a)=sum z_i,
    B_Y(a)=sum |z_i| n_(b-i),
    sum z_i d_(b+t-i)/g_(b-i)=0, 0<=t<L.

The lattice is diag(g)K, not its integer saturation. Inverse-g weighting
likewise keeps the fractional mesh. This invertible change leaves
inf B_Y/(2^L|Gamma|) unchanged. L8202 already clears all rational
denominators, including extra primes, without changing that ratio.
The frequency envelope g_j<=3^((1-rho+o(1))j) supplies no lower bound
for the restricted Gamma norm. The endpoint identity still gives the
opposite estimate:

    3^L Gamma=sum a_i g_(M-i),
    B_Y/(2^L|Gamma|)>=mu_N/R_N.

No reverse estimate was obtained. Every original bank remains
2^j n_j=3^S_j n_0+B_j, and the original affine value/bill are
2^b s(a),2^b B_Y(a).

Changing from dual first minimum to primal last minimum on one lattice
does not create a direction. Elementarily skew<=lambda_last: a nonzero
dual vector pairs nontrivially with some vector of any independent spanning
set, and that integer pairing has modulus>=1. This inequality does not bound the required source direction.

The stronger native repair uses d^2=gd. It yields

    g_next^2=9g^2-8gd,
    4Y_next^2=9Y^2+6Yd+gd,
    2Y_next*g_next=9Yg-6Yd+gd.

This does add information, but introduces Yd and gd as new forcing
sequences. Degree h introduces h mixed forcings
epsilon*Y^(h-j)g^j. There is no proved bounded-degree elimination or paid
conversion to a Gamma-nonzero linear row. The ratio g^h/Y^h=n^(-h)
strengthens the divergent-source lower price, not an upper price.
This selected-moment repair remains UNKNOWN at its dimension and
original-price conversion. The native upper price and the dual distance bound remain open.

## Jet discounts are not intrinsically binary

The N8,L6 scalar-jet test on U_(9/8),1 has full index. The bounded test
x0<=512 nevertheless finds the following actual ceiling controls:

| chart | x0 | last-coordinate image | scalar-jet discount |
| --- | ---: | ---: | ---: |
| 9/8 | 63 | 3Z | 3 |
| 243/128 | 39 | 6Z | 3 |
| 2187/2048 | 32 | 0 | 2187 |
| 2187/2048 | 112 | 28092523308687657Z | 10460353203 |

For9/8,63 the word is
(1,1,0,6,2,5,6,5,2,5,5,2,4,2,4,1), and both the last-coordinate and
scalar-jet images have gcd3. Thus the full-degree saving3 is not a
two-letter property. A degree drop also occurs on a full-alphabet control.
The exact binary p^5 discount was not reproduced at9/8 in this finite
range; its absence is not a theorem.

L8215's conditional constructor survives. The cofinal actual-index,
row-range and inverse-height estimates remain unknown. L8214's
G/gcd(G,Rq^(h-d_D)) charge, and G_g/gcd(G_g,2) natively, remain intact.
No original endpoint, extra-prime denominator or conductor was removed.

## Boolean algebra and labelled real arcs

Adjoining all W_i*W_j to binary rows W_i was tested at N24,48,80.
The quadratic ranks are25,49,81, the full ambient spaces; the original
ranks are18,36,60. This defeats the proposed full-product lift as a
dimension-saving construction.

More generally, distinct column signatures sigma(j) imply that

    prod_(s:sigma(i)_s=1) W_s *
    prod_(s:sigma(i)_s=0) (1-W_s)

is the ith coordinate unit vector. In the tests9,9,10 initial shifts
already separate all columns. The full Boolean algebra is all functions.
Keeping only selected products avoids saturation but does not show that
the source direction belongs to their span, or price its conversion to a
linear useful row. This stronger selected-product repair remains open.

For the labelled arcs, beta=q/p and
phi_j=(1-beta)sum e_(j+k) beta^k. The inverse branches are

    f_e(x)=beta x+(1-beta)e, x in[0,1].

Every word of length h has an inverse interval of length beta^h.
All2^h words have nonempty REAL shadows. Since beta>1/2 in all three
charts, the first-level images cover[0,1]: their real attractor has no
dimension deficit. Exact tests through length12 find all8190 words in
each chart. Choosing the terminal phi in(0,1) gives strict signed errors
delta_j=(phi_j-e_j)/q, 0<|delta_j|<1/p.

This does not supply integer nearest-integer lifts M_j, the GE coset, or
one original bank. A fixed positive source has at most its deterministic
surviving branch. Shrinking its real interval does not show termination.
The exact remaining arc gap is integer synchronization, not real occupancy.
