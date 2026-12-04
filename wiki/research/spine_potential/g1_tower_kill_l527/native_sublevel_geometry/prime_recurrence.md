---
name: research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/prime_recurrence
desc: "Exact toll divisibility, private-prime losses, and the distinction between finite words and one infinite source."
tags: []
sources: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:30:00Z
---

# research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/prime_recurrence

***

Use the shortcut map T(x)=x/2 on even inputs and (3x+1)/2 on
odd inputs, starting from one positive ordinary integer n. Write v_t=x_t+1.
A head is time zero or the time immediately after an even input. At head
tau_b write v_(tau_b)=2^d_b m_b with m_b odd, and L_b=d_b+1. Put

    chi(q)=product_p z_p^v_p(q), w=s chi(3/2),
    Q_b=v_(tau_b)(2/3)^tau_b, c_b=w^tau_b chi(Q_b),
    R_(h_J)=sum_(b<J)c_b(1-w^L_b),
    M(P)=integral log(1+|P|^2), m(P)=integral log|P|,
    d(P)=integral log^-|P|.

All circles have normalized Haar measure. Every head, time power and
endpoint belongs to that unchanged source. The complete derivation and
integer-polynomial Jensen argument are in [[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/ledger|the analytic ledger]].

The complete head equations are

    2^(d_(b+1)+1)m_(b+1)=3^d_b m_b+1.

Composition gives 2^E m_j=3^F m_i+Q_ij, with Q updated by
Q <- 3^d Q+2^E and E <- E+d_next+1 at each head. Thus, for p>=5
dividing m_i,

    p divides m_j  iff  p divides Q_ij.                         (6)

This is exact, but it does not force the right-hand side. For example,
at lag two Q=3^d+2^(d+1). Modulo 5 this is
2^d[(-1)^d+2], never zero, whatever the depth. At lag three,

    Q=3^(d1+d2)+3^d2*2^(d1+1)+2^(d1+d2+2)

is zero modulo 5 exactly when d1 is odd and d2 is even. Large depths
alone do not impose either parity condition. These identities retain all
tolls; they refute a depth-only short-return assertion, not the cofinal
sharing required on cofinal H1 cuts. The finite checks cover 201 lag-two depths and
1681 lag-three pairs, in addition to the symbolic modular proofs.
An explicit ordinary counterfamily to a depth-only return-within-two-heads
claim is n=5*2^D-1, for arbitrary D>=1: its first odd part is 5, and
neither of the next two head odd parts is divisible by 5. No global pd or
H1 property is asserted for that family.

[[theory/g1_tower/L12487_private_prime_peeling/_index|L12487 proves the order-independent peeling criterion]]. Write P_J for its number of deleted blocks, C_J for its residual core,
and U_J for the number of initially private blocks. Then

    M(R_(h_J)) <= M(C_J)+P_J log5.

Neither P_J nor U_J is monotone in the cut. On the unchanged ordinary
source 27, cuts 26 and 30 have (J,U,P)=(8,7,7) and (9,6,6); the inserted
odd mark is 21. Cuts 47 and 48 have (14,10,11) and (15,9,9), inserting
1155. These are exact finite examples, not evidence for an infinite H1
reduction. Changing cuts can help and has not been ruled out.

Trying to prove U_J -> infinity on every divergent native orbit has an
exact failure point: escape from finite integer or prime sets does not
give a prime unshared **inside the whole current cut**. The sequence of
chunks p,q,p^2,q^2 with fresh prime pairs has distinct labels, consecutive
coprimality, escapes every fixed prime set, and has no private or peeled
blocks at completed chunks. It is nonnative. To repair this inference one
must use (6) and full source compatibility to control repeated occurrences;
no such theorem is proved here. In particular, the native assertion
U_J -> infinity is **unknown**, not false by this countermodel.

### The finite-tape theorem and its invalid stronger inference

For a fixed length-N parity word, write all positive realizers as
n'=r+2^N k. At its J complete heads,
m_b(k)=alpha_b k+beta_b with positive integer alpha_b. For two heads the
determinant alpha_i beta_j-alpha_j beta_i is nonzero: otherwise their
ratio would be constant in k, whereas the nonzero additive toll in the
composed head equation prevents that. A prime shared by two m_b(k)
divides that fixed determinant. Let S consist of 2,3 and all such prime
divisors. Any head whose odd part is not S-smooth has a private prime.
There are at most O((log X)^|S|) S-smooth positive integers below a fixed
linear function of X, by counting their prime exponents. Thus all but
O_word((log X)^|S|) of the k<=X have every head private. No S-unit
finiteness theorem is imported in this elementary count.

This proves that no uniformly bounded finite-word-only estimate can hold
on **all** realizers of all long words. It does not exclude a C(n) bound
on cofinal cuts of one fixed n satisfying an infinite condition. H1 is
not constant on a finite realizer class. An infinite tape itself identifies
its 2-adic seed, so the phrase "a tape-level statement cannot use the
original" is also too broad.

Exact quantifier control: source 1 has the periodic word 10 10 ... and
P_J=0 at every complete cut. For the same finite words at N=8,12,20,24,
the positive sources 1+2^N have respectively 4,6,10,12 private heads,
every block in those cuts. The source changes with N. The generic theorem
gives such realizers for every fixed N, whereas the one fixed source 1
has bounded mass with multiplier 1-s^2. Hence finite-cylinder genericity
cannot be upgraded to an obstruction for every all-level source condition.
Source 1 is not H1 and is not offered as an H1 counterexample.


The implication from H1 for one unchanged integer to cofinal bounded
P_J is open. Neither finite-realizer genericity nor prime escape decides it.
