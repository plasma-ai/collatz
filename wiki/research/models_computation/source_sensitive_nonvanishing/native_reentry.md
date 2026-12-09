---
name: research/models_computation/source_sensitive_nonvanishing/native_reentry
title: "Native re-entry with the unchanged original power"
desc: "Exact charge and coupled carry identities keep the original source after failed compact exits; uniform re-entry or subcritical bank height remains open."
tags: []
sources: []
created: 2026-10-28T22:54:28Z
updated: 2026-12-09T06:46:49Z
---

# Native re-entry with the unchanged original power

***

For one fixed integer j>=0 in the following family, retain the original canonical
rank R and the exact original power 3^A:

```text
A=121033243190+125524238436j, N=3(A-2)/2,
n=(2^(N+36)+17*2^30)/3^23-5, R=n+1,
T^(N+36)n=3^A-10.
```

The open target is originally affordable re-entry or a literal donor
merger after failed compact exits. For the relation z=3x+2, an exit
O^mEO pays the same donor, while O^mEE is a failed departure. A
sufficient alternative is a paid aggregate charge forcing rho<R, or
recurrent min H<=K3^(gamma t), gamma<1/8, for the complete originally
affordable donor bank, H=max(u,v,|c|,1) and uz=vx+c. The constant
cannot be obtained by changing the original at successive clocks.
Define rho(x)=(oddpart(x)+1)(2/3)^v3(oddpart(x)+1).

The induction hypothesis H(R) means every positive source of smaller
canonical rank terminates. A donor of smaller original rank pays only
under this hypothesis, when its literal orbit meets the source.
[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies this canonical family as an author-scoped construction]].
The fixed input and identities used here are re-derived in the retained evidence.

## A further guarded consumer

There is an additional author-recorded long-donor construction input,
whose local certificate is not re-derived or used as a premise here.
Its precise proposed interface is retained so that the missing selector
does not discard long donor entrances. At an actual odd cut
x=T^s(R-1), suppose

    x+5=2^(N+2)*u, u positive odd, N>=6, 3 divides N,
    3^(2N/3+2)*u = 2022413263164742297 modulo 2^61.

Put M=(x-251)/64, r=v3(M) and Q=M*2^r/3^r. The supplied local
assertion is that M is positive and even, Q is canonical, and

    T^(N+63)(x)=T^(N+57+r)(Q-1).

For the fixed exponential family above, its asserted whole guard is
j=0 modulo 2^57, with Q=(2^(N-2)-16)/9 and head clocks N+97 and N+59.
These local assertions are additional conditional consumers, not results
of the recurrence-height theorem. Their supplied scope includes arbitrary
positive odd u, with its entire ternary divisor retained in r.

Even accepting the local certificate leaves the same required input:
an actual cut of the unchanged original satisfying the guard and Q<R,
or a complementary originally paid supplier. Choosing u or j constructs
examples and cannot force occurrence on that original. The inequality
Q<x+1 alone does not imply Q<R. No larger finite bank search or
universal guard-occurrence conclusion follows from this interface.

## The exact boundary charge

At an odd boundary, write x+1=2^k*v, r=v3(v). The next k odd steps give
3^k*v-1; let q be its actual 2-adic valuation and y the subsequent odd
source. Then

    2^q(y+1)=3^k*v+(2^q-1),
    rho(y)/rho(x)=(3/2)^(k+r-r')*2^(-q)
                 *(1+(2^q-1)/(3^k*v)).

These are direct integer identities. The correction is strictly between
1 and 2, because y>=1. Along successive actual boundaries,

    log2(rho(x_m)/rho(x_0))
      =sum_i[k_i log2(3/2)-q_i]
       +(r_0-r_m)log2(3/2)
       +sum_i log2(1+(2^q_i-1)/(3^k_i*v_i)).

Thus the ternary valuations telescope and the correction sum is positive.
An aggregate negative drift does not follow from counting each favorable
r_(i+1) again at its next boundary. The exact missing input is a paid
bound on the actual odd/even sum or endpoint cancellation across all
failed exits, or a native donor occurrence theorem. The identity alone
provides none.

## One fixed-source test

`evidence/util/reentry.py` freezes

    j=326211293769454532,
    A=40947424219633052009462035142,
    N=61421136329449578014193052710,
    n=(2^(N+36)+17*2^30)/3^23-5,  R=n+1.

It does not materialize 3^A or 2^N. These remain exact symbolic powers;
modular powers are used only for finite native bits and valuations.
The congruence 2^(N+6)+17=2*3^23 modulo3^24 verifies integrality and
the canonical source guard. Exact affine replay of the first 36 native
steps, with the displayed original n, gives 9*2^N-10. Their word is
110 repeated ten times followed by 011111. One EOO then gives
81*2^(N-3)-10. The formula

    (EOO)^i: 3^(4+2i)*2^(N-3-3i)-10

has the stated native parities until i=(N-3)/3 and reaches 3^A-10.
This re-derives the compressed source entry at clock N+36 without
traversing an astronomically long prefix. The same integer inequalities
2^36<3^23<2^37 give 2^(N-1)<R<2^N, with the finite additive term
retained. Every donor exponent A+d considered below lies in [1,N-2],
so its original head 2^(A+d)-1 has price 2^(A+d)<R.

From x0=3^A-10, the replay retains the exact affine endpoint
2^t*x_t=3^(A+o_t)+C_t at every t. The original A never changes after
unblocking or after the failed departure. The first unblocking is 63.
At t=63,...,70, the d=13 states are

    (1,2),(1,2),(1,1),(2,2),(2,1),(1,-1),(2,-1),(1,-2).

The failed EE departure is the actual one following clock64. This same
d=13 donor returns to (1,2) at clock119 and meets at121. The complete
formal bank through121 is [-52,69]. Its first formal merger is at121,
with offsets 5,6,13,14; in particular it includes d=5,13.
Compact times107--109 belong to d=11,12, not to d=13. They cannot be
treated as simultaneous donors or as a single unchanged compact pair.
The full source native word, each d=13 state and the finite bank data
are recomputed exactly by the retained evidence.

For every t<=121, q_t=v2(x_t) is recovered from a nonzero finite residue.
Let J_t=C_t+2^(t+q_t). Its finite valuation r_t=v3(J_t) is below A+o_t,
so it is exactly the ternary valuation of oddpart(x_t)+1. The exact
integer inequality

    19*floor((A-1-r_t)/12)-(t+q_t)>=N

and 3^12>2^19 imply rho(x_t)>2^N>R throughout. Hence this test pays
by merger, not by rank descent. Each complete odd/even run additionally
checks its affine numerator identity

    K_(t+k+q)=3^k K_t+(2^q-1)*2^(t+k), K_t=C_t+2^t,

which verifies the run-charge algebra while keeping the same power.
The source's 121 native bits have minimal rational recurrence order61;
they do not satisfy MH's low-rank hypothesis.

### Attempted transfer and exact remaining supplier

The native donor/source carry itself has a full growing-term identity.
For one fixed offset d, put

    C_t=-10*3^o_t + sum_(s<t, source s odd) 2^s*3^(o_t-o_(s+1)),
    D_t=-3^od_t + sum_(s<t, donor s odd) 2^s*3^(od_t-od_(s+1)).

With e=d+od_t-o_t, u=3^max(-e,0), v=3^max(e,0), exact coefficient
matching gives

    2^t*c=u*D_t-v*C_t,
    2^t*x_t=3^(A+o_t)+C_t,
    2^t*z_t=3^(A+d+od_t)+D_t.

The leading original power cancels in the first equation. It must still
be retained in the two endpoint equations and all native guards; a
bound on the carry viewed as a free S-unit relation loses the source
constraint. The endpoint/carry price H is not a free unit.

MH does not presently transfer to this system. Its common constant-multiplier shift relation and saturated Toeplitz convolution lattice
are absent when the actual source and donor multipliers vary between
1/2 and 3/2. Having a recurrence for the binary parity word alone does
not make the filtered native endpoints propagate homogeneously. The
fixed-source test also has high rational complexity. These are exact
missing hypotheses, not a refutation of all possible native payments.

For completeness, the relative state has an explicit closed update.
If a,b are the actual source/donor parity bits, then

    g=3^min(a+max(-e,0), b+max(e,0)),
    u'=3^a*u/g, v'=3^b*v/g,
    c'=(3^(a+b)*c+3^a*u*b-3^b*v*a)/(2g).

It follows directly by substituting both shortcut steps; all quotients
are the native integral ones. On common odd steps,
c-(v-u) is multiplied by 3/2, explaining the fixed compact relation
but giving no general subcritical bank-height bound. Controlling this
coupled variable-multiplier height is now an explicit application of
the source-sensitive height problem. It is not a consequence of the
constant-multiplier recurrence theorem.

The compact plus-three rule fails on the quinary control: at odd x,z
with z=3x+2, T5(z)-(3T5(x)+2)=2. The reflected minus-three rule permits
the all-odd positive fixed point1, so the plus-three finite odd-run
argument is unavailable there. The complete control cycles in the
applications remain in scope; no global payment inference is
made from map-independent transport algebra.

The pointwise re-entry/aggregate bound and the gamma<1/8 late-bank
supplier are OPEN. Under the stated induction premise H(R), a literal
meeting with an originally cheaper donor pays this original; conversely
termination eventually gives rank2<R. This conditional family-member
equivalence supplies no independently confirmed K or unrestricted Collatz
conclusion. No additional recognized published open-problem implication
of MH alone is known for this interface. No unexamined published-tool survey is a premise here.
