---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/ancestry_levels/tails
desc: "Disjoint native pumps force infinite first moment, translated pumps have sharp weak tails, and an entropy estimate bounds a restricted mixed-history class."
tags: []
sources: []
created: 2026-10-29T01:35:00Z
updated: 2026-10-29T04:17:37Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/ancestry_levels/tails

***

Use B_t, h_k, W_k and Phi from
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/ancestry_levels/certificates|the original-cylinder calculus]],
and put r=9/8 and B_infty=sup_t B_t. All probability assertions concern
formal input codes. They do not assume that the tape of one ordinary
integer is random or typical.

## An exact first-moment obstruction

The cylinders [h_k], k>=1, are disjoint: their first 1 occurs after
3k+3 zeros. Under fair Bernoulli measure they have mass 2^-16 8^-k,
and B_infty>=8^k on each. Thus for every q>=1,

    E(B_infty^q)>=2^-16 sum_(k>=1)8^((q-1)k)=infinity.

For M>=8, summing those with 8^k>M also gives

    Prob(B_infty>M)>=1/(7*2^16*M).                       (1)

Hence uniformly bounded first moments, summable expected increases of
B_t, and exponential tails in M are false for the full class. These
failures do not settle almost-sure boundedness: finite random variables
can have infinite expectation. No independence is used in this lower bound.

## Translated pumps have a sharp tail

For a pump h_k starting at position u write

    g_u=r^u(g_0+a_u),
    a_u=sum_(i<u) epsilon_i 8^i/9^(i+1),     0<=a_u<1.

The same output W_k is integral on the full original cylinder ending
there and uses at most its original odd budget. The pump floor pulls
back to the unchanged source as

    b(u,k)=r^(-u)8^k-a_u.                                (2)

Let P be the supremum of its positive bills over all occurrences.
The disjoint u=0 cylinders give the lower bound in

    1/(7*2^16*M)<=Prob(P>M)<=72/(7*2^16*M),   M>=8.       (3)

For the upper bound use the union bound, retaining the necessary condition
8^k>Mr^u. For fixed u the sum of masses 2^-16 8^-k over these k is at
most 2^-16*8/(7Mr^u), and sum_u r^-u=9. This proves (3) without
independence between overlapping occurrences. P is finite almost surely,
has finite q-th moment for 0<q<1, and infinite q-th moment for q>=1.

More generally suppose every length-m cylinder at every position has
mass at most C theta^m, with 0<theta<1. The direct sum of q-th powers
of the bills converges whenever 0<q<-log2(theta): its factors are
r^(-qu) and (8^q theta^3)^k. The inequality that the q-th power of a
supremum is at most the sum of q-th powers proves the stated moment bound
for any such q. This applies to translated pumps only. On a no-triples
language none of these k>=1 factors occurs.

## Suffix arithmetic and restricted mixed histories

For an E_9 endpoint at time t, its residue modulo 3^j, 1<=j<=2t,
determines the last ceil(j/2) input bits. Indeed
8Y'=9Y+5+2epsilon determines epsilon modulo 3. Subtracting its known
constant and dividing by 9 removes two ternary digits; iterate, with
one last bit determined when the remaining precision is odd.
Therefore a prescribed native history with j odds is compatible with
an endpoint with probability at most

    C theta^ceil(j/2).                                  (4)

This is not uniform mass 3^-j. Candidate histories need not be independent.
The exact evidence checks every input through length eleven and every
available odd budget.

The pure-run histories have almost-sure bounded floors. With a backward
even run of length a followed by j odd inverses, their threshold is
U_j/2^a, U_j=2(3/2)^j-1. Gain above baseline requires

    U_j/2^a>A_s(1)>=r^t,
    j>t log(r)/log(3/2)-O(1),
    0<=a<1+j log2(3/2),       j<=2t.

There are O(t^2) such pairs, and (4) gives a summable time bound.
Borel--Cantelli and the finite per-time ceiling then prove the assertion.

A trimming argument extends it. For Phi(V)>r^t, evaluate V formally
from 1 and cut its prefix through the last value <=1. Restart the remaining
suffix V' at 1. Monotonicity increases its final value and makes every
nonempty prefix value >1. It remains a full-cylinder inverse suffix.
At a value >=1 an odd affine step multiplies by at most 2, while an even
step divides by 2. Hence e<j and |V'|<2j<=4t. The same lower bound on j
holds. A fixed bound on runs gives polynomially many V'; any prescribed
exp(o(t)) collection gives the same summability. The collection cannot be
chosen from the observed code without counting all possible outputs of
that choice. Histories with o(t/log(t+2)) runs are one example. The
evidence checks the trimming inequalities on 21664 words through length 14.

There is also an exponentially large mixed class. Take all native histories
with j odds and e<=beta*j evens, for 0<beta<=1, and set

    A_beta=(1+beta)^(1+beta)/beta^beta,
    q0=A_beta sqrt(theta).

If q0<1, the supremum of this class's original normalized floors satisfies

    Prob(sup floor>M)<=C'(1+log M)^2 M^(-p),
    p=-log(q0)/log(3/2)>0,       M>=5.                   (5)

For fixed j the number of words is at most (j+1)A_beta^j. To see this,
binom(j+e,e) beta^e<=(1+beta)^(j+e), and e<=beta*j.
Combine this with (4). A floor above M requires
Phi(V)>A_s(2M-5)>=Mr^t, but Phi(V)<=2(3/2)^j-1. Thus
j>(log M+t log r-log 2)/log(3/2). For fixed j only O(j+1) nonnegative
t satisfy this necessary condition. Summing (j+1)^2 q0^j above the
resulting multiple of log M proves (5). The q-th moment is finite for
every 0<q<p.

For fair codes beta=1/10 works exactly, because

    11^11=285311670611 < 320000000000=32*10^10.

The number of words then has exponential rate below sqrt(2)^j. There
may be linearly many alternations: no bounded-run assumption is present.
The remaining mixed histories have no such paid entropy bound. Appending
an arbitrary input tail usually leaves this class, so (5) does not
contradict the persistent inherited-floor event.

## Zero capital pays translated pumps but not full ancestry

On fair codes reserve an account r^-u for every starting position u>=0.
From that position it bets its entire current wealth on zero each step
and remains zero after the first loss. Before u the account is held in
reserve. Each account and their integrable sum form nonnegative
martingales, with total initial capital 9. If the terminal zero run at
time n has length l, summing the surviving accounts and the reserve gives

    C_n=(9/5)r^-n(4+(9/4)^l).                            (6)

At an h_k occurrence starting at u, just before its first 1 the u-account
has wealth r^-u 2^(3k+3)=8r^-u 8^k. Every bill (2) is at most one eighth
of this earlier total capital. The maximal martingale inequality therefore
gives another 1/M upper bound for translated pumps. Its constant is weaker
than (3), and its maximal capital need not have finite expectation.

The extension to all native histories

    B_t <= ceil(3+max_(0<=n<=t) C_n/8)                  (CE)

is false. On input 000001001111111110011 a whole-cylinder native
predecessor has normalized floor 16, whereas the maximum capital is
404128/6561 and the proposed ceiling is 11. The weaker ceiling
ceil(3+max C_n) is also false: an explicit 4374-macro resonant witness
has a floor more than 1.1479 times its maximum capital, and exceeds that
ceiling. The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/ancestry_levels/resonant_pumps|resonant construction]] gives both
literal witnesses with their unchanged source cylinders.

The failure is qualitative. That construction places successively larger
ternary-resonant blocks so that every zero-run excess
length-start*log2(9/8) is at most zero. Formula (6) gives max C_n=9,
yet the original-root ancestry floors are unbounded. Thus no finite
function of max C_n alone bounds the full ancestry supremum.

For the smaller class of fixed-pole bridges F(Y)=a(Y+5)-1, the same
account proves a valid bound: if the input starts with b zeros then
1/a<=2^b. Every translated fixed-pole bill is consequently paid by
the zero capital. Full ancestry is not dominated even by all translated
members of that class. A retained native witness has floor 680/3,
while every such translated bill on its input is at most 130936/729.

Finite fixtures that happen to satisfy CE do not support the general
claim. Thirteen completed tests and six explicitly capped tests are
retained with their original finite scope. The maximal martingale
inequality remains valid for the stated accounts, but cannot transfer
their bound to the full ancestry class.

The fair-code tail H(M)->0 remains open: one exceptional formal code with
unbounded floors does not decide an almost-sure statement. Neither that
tail nor its failure alone excludes an ordinary positive integer or
completes the boundedness consumer. The live arithmetic obligation is
occurrence or coverage of the stronger native certificates at the same
original integer, including tapes avoiding their long zero factors.
