---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/gap_and_cluster_tests/quadratics
desc: "Actual-state upper bounds, the full convex progression minimum, a balanced determinant and precise finite-source controls for positive prefix quadratics."
tags: []
sources: []
created: 2026-10-28T08:00:00Z
updated: 2026-10-28T08:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/gap_and_cluster_tests/quadratics

***

## Actual-state bound

Retain L3895's hypotheses: b,C odd, 3 not dividing bC when sigma>0, N>=1,
D>0, D=2 modulo four and three, gcd(D,C)=1. Suppose U(M)=2^N n with M,n
positive odd integers. Put

    Q=(kn+C)^2+D n^2, p=k mod2,
    L=min(sigma,v3(Q)), c=gcd(|C|,k^2+D),
    T=2^(1-p) 3^L c, G=P/T.

Then v2(Q)=p. Since G(M)=2^(2N)Q/T and
0<G(M)<=||G||_1 M^2, exactly

    E <= M^2 2^p 3^L c/Q <= 2 M^2 3^L c/(D n^2).       (Q)

Equality in the first bound is equivalent to G(M)=||G||_1 M^2. This uses
the actual endpoint Q; T is still COEFFICIENT content. At sigma=0, L=0 and
no inverse of b modulo three is needed.

At a depth-d climb, C=3^d-2^d and n>=2^d-1. A hypothetical E>M^2 requires

    3^L > D(2^d-1)^2/(2C) >= (2^d-1)^2/C.              (Q1)

For fixed small D this gives L>=d log_3(4/3)-O(1). It does NOT rule out
large ternary coincidences or refute the climb mechanism. An optimizer truncated at L<=40, restricted to full selected prime powers
and at most four distinct carry primes, supplies achieved ratios only.
Rechecking a selected candidate gives a lower bound on the complete optimum;
a negative achieved gain cannot certify a negative optimum. L3895's exact
all-class optimizer includes all levels and partial prime powers.

The linear adaptive determinant has a stronger price than Q1's loose version
shows. For D=tC-1, t=3 or9, one has D>=2C and c<=C. Therefore

    E <= M^2 3^L/n^2.                                   (Q2)

A hypothetical strict climb gain then needs 3^L>n^2, hence
L>=2d log_3(2)-O(1), about1.262d rather than0.262d. Opening the entire carry
does not leave C free after paying this determinant. This is a necessary
condition, not an exclusion of the adaptive family: sigma may greatly exceed d.

The evidence covers Q and Q2 in 3012 exact actual-prefix instances. Its
algebraic proof is above; the finite tests supply no cofinal conclusion.

## Full convex norm

The exact unprimitive coefficient norm is

    H_D(k)=max(((a+b)k+q)^2+D(a+b)^2,
               ((b-a)k+q)^2+D(b-a)^2), a=3^sigma.

The vertex -q/(a+b) minimizes only the FIRST quadratic. Actual seed27 at
time3, state31, depth5 gives

    a=9, b=5, N=3, C=211, q=1688, D=2.

Here H_D(0)=2849736 and both neighbors H_D(-1),H_D(1) are larger. Discrete
convexity proves the global integer minimum is k=0. The proposed nominal
centre is -844/7, more than120 units away. Thus the proposed proximity test
around that nominal vertex is not a valid description of the full minimizer.
Q1 is unaffected.

The repaired progression optimizer uses the monotone differences of
H_D(r+mj), exponential bracketing, then binary search. It has no arbitrary
finite search bracket. Its first audit compared300 small progression minima
with exhaustive enumeration. Complete comparisons below use every L<=sigma,
every divisor of |C|, all its roots and both parities, and recheck all three
polynomial coefficients and their gcd.

## Balanced determinant

For positive odd C prime to three take t=3 if C=1 modulo four, t=9 otherwise.
For any positive s with s^2<tC and gcd(s,6C)=1 set D=tC-s^2. Then

    D>0, D=2 mod4, D=2 mod3, gcd(D,C)=1,
    k=plus or minus s modulo C implies C divides k^2+D.

The full L3895 formulas apply. CRT combines these roots with either ternary
root and parity. The old construction is s=1. Choosing the largest admissible
s below sqrt(tC) can reduce D; no uniform bound on the distance to such an s
is claimed. Mixed CRT carry roots can outperform plus or minus s and are
included in the optimizer.

At actual seed27,time4,state47,depth4, retain

    U=27X+23, N=4, C=65, q=1040.

For D=194 the COMPLETE optimum is128/715, attained at k=1,L=2,carry65.
For s=11,D=195-121=74 the COMPLETE optimum is8/23, at k=-24,L=3,carry65.
The full content is3510 and the primitive polynomial is

    G(X)=135X^2-154X+79,
    G(27)=94336=2^7*737, ||G||_1=368.

The selected binary precision drops from9 to7; the improvement pays it. The
gain is about1.94-fold. The D=2 optimum here is32/2601. At seed27,time3
the balanced choice loses to D=2; at two tested seed97 prefixes it does not
improve the best result. The twelve complete comparisons are reconstructed by the direct evidence
suite, with exact expected witnesses retained in its assets. This is a finite repair, not a monotonicity
theorem, contact/reciprocal comparison, or cofinal supplier.

## Reset-conditioned ternary classes

The formal-pair distance test does not support the proposed uniform-distance
heuristic. Its repeated classes have an exact explanation. A climb of length
d sends an arbitrary state to

    3^d(x+1)/2^d-1 = -1 modulo3^L, whenever d>=L.

Following it by E O E^e sends that residue to -1/2^(e+2). At the next climb
start, when its depth d is also at least L,

    b/2^N=-2^(-e-2), C=-2^d, q/b=2^(d+e+2) modulo3^L.

Therefore the D=2 classes are exactly

    k=plus or minus sqrt(-2)-2^(d+e+2) modulo3^L.         (R)

This identity applies also to any actual prefix meeting those suffix
hypotheses. It does not realize a formal word at an integer bank. With an
arbitrary reset affine map R_reset, the post-climb ternary residue is
R_reset(-1). The actual-H1 problem still needs control of this residue
jointly with the full norm. Tending depth alone supplies no comparison of a
preceding depth with a level proportional to the next depth, nor a bound
making the selected reset length o(d) rather than merely o(N).

The first test takes179 deep anchors in EACH paired and alternating fixed
formal word, chooses the least L with 3^L C>(2^d-1)^2, and minimizes the full
H_2 over both classes. Both congruences in (R) are checked exactly. In the
paired word the8 depth11 samples all have distance5 from the ordinary integer
minimizer, the16 depth12 samples all have distance15, and the32 depth13
samples all have distance8. The paid norm penalties are about3.76,6.83 and
5.04 binary bits. These are repeated phase observations, not independent
uniform samples. Alternation yields its two expected reset phases. No
cofinal coincidence law or integer realization follows.

## Deep varying-source control

For d>=2 put h=3^d-2^(d+1)>0. In the normalized odd-reset chart of the
literal word (O^d E)^i, with ordinary seed x_0=2^d M-1 and reset bank
m_0=M, the complete prefix has

    a=3^(di), N=(d+1)i, q=2^N,
    b=(a-q)/h, C=1, q/b=-h modulo a.

For any admissible positive D the ternary factor satisfies
3^L<=(k-h)^2+D, whereas H_D(k)>=a^2(k^2+D). For integer D>=2,
(k-h)^2+D<=(h^2+2)(k^2+D). Hence uniformly in k AND D,

    E <= 2(h^2+2)(2^(d+1)/3^d)^(2i).                    (F)

Taking i=d^2 makes the optimized gain tend to zero, while depth tends to
infinity and reset length/depth tends to zero. The balanced determinant is
included. This refutes finite estimates based only on those local parameters.
The sources vary with d. It produces no single actual H1 bank and refutes
no actual-H1 cofinal estimate. That distinction is essential.
