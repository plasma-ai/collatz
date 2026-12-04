---
name: theory/models_computation/L10946_guarded_event_compression/_proof
desc: "A regular next-flip flag and exact complete return formula retain one ordinary source."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:31:54Z
---

# theory/models_computation/L10946_guarded_event_compression/_proof

***

Use the ordinary relation supplied by
[[theory/models_computation/L9500_guarded_signed_radix_product/_index|L9500's exact block coordinates]]:
E_0={nu>=98:nu=98 mod 115}, D={nu in E_0:nu=+1 or -1 mod 128},
s in {+1,-1} chosen by that low residue, and
G(nu)=(243nu-115s)/128. The original shortcut source is
n=(18nu-269)/115. A D-to-D edge is one literal block of GE_bin.
Here E denotes a flag; E_0 denotes the source lattice.

Put nu=128m+s, with m>0, a=v2(m)=7j+r, 0<=r<7, and u=oddpart(m).
One same-sign edge sends m to 243m/128. There are exactly j such edges
before the next possible sign flip or exit, and their endpoint has
m*=2^r C, where C=243^j u. If r is not 1, the next step exits D.
If r=1, a sign flip is possible exactly when 243C+s=0 mod 64.
Indeed the paired prefixes require m=10 mod 128 for the positive-to-negative
flip and m=118 mod 128 for the reverse flip. These are precisely the two
displayed conditions with m=2C. Therefore

    E(nu)=1 iff r=1 and 243^(j+1)u+s=0 mod 64.

The test depends only on a mod 112 and u mod 64, since 243^16=1 mod 64.
A canonical LSB reader counts initial zeros mod 112, then retains the low
six odd-part bits. Converting nu to m uses a finite carry or borrow, so E
is a finite binary predicate on the original nu too. The integer j has a
finite nonnegative register representation. On a same-sign edge, j drops
by one and u becomes 243u, preserving C, r and E. Every flip starts with
E=1. Thus E is nonincreasing on all D-to-D edges. When both flags are zero,
the edge is same-sign and j+1 decreases by one.

## Complete boundary returns

Let Q consist of the actual flip boundaries nu=256mu+s in D, with mu odd
and 243mu+s divisible by 64. Suppose a first flip is followed by j same-sign
steps and then another genuine flip boundary. Necessarily and sufficiently,

    h=v2(243mu+s)=7(j+1),
    mu_next=243^j (243mu+s)/2^h,
    sign_next=-s,
    243mu_next-s=0 mod 64.

The return consists of j+1 literal G edges and both endpoints retain
256mu+s=98 mod 115. These conditions cannot be replaced by independently
realizable endpoint residues. For any fixed j>=0 and s, one whole-source
progression is obtained from

    mu = s(2^h-243^(j+1))*(243^(j+2))^(-1) mod 2^(h+6),
    mu = (98-s)*256^(-1) mod 115.

The first congruence gives exact valuation h and the next-flip guard. The
coprime moduli give arbitrarily large positive ordinary members. Each member
realizes the entire return, and mu_next>mu: its multiplier is
(243/128)^(j+1)>1, and the additive correction cannot reverse growth for
positive odd mu. In particular the j=0 case has mu_next=(243mu+s)/128>mu.

If a natural-valued function g(s,mu) strictly decreases on every complete
Q return, then GE_bin has the lexicographic rank

    (0,0,j+1) if E=0;
    (1,g(s,C),j) if E=1.

Same-sign edges lower the delay, complete returns lower g, and an eventual
exit lowers the leading flag. This is a conditional arithmetic rank, not a
claim that the composition g(s,243^j u) has a finite binary representation.
It also pays only this block relation, not all Collatz odd edges.

## Exact finite reduction

On the original 331 retained rows the flag decreases on 69 rows. Among the
others the exit delay (1-E)(j+1) decreases on 67 rows. The remaining 195 have
E=1 at both ends. For a bank containing these two features, a nonnegative
dual must give the first 69 rows zero weight and then the next 67 zero
weight. A residual dual extends by zero to the full core. Conversely a
finite payer F on the 195 rows extends as
F+B(1-E)(j+1)+AE: choose B, then A, large enough on the finite missing
sets. This gives no all-source bound for A or B.

The evidence checks all original rows, 99 induced complete returns, 18
whole-source families, and the guarded regular slice used in L10947.
The event separator replay in L10949 additionally checks 686 complete
literal event runs. These finite tests supplement the formulas above.
