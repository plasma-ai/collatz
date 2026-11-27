---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/record_transport
desc: Canonical record transport, the unavoidable repeated-prefix price, and a common phase clock for births not visible in the original bank.
tags: []
sources: []
created: 2026-10-26T22:35:29Z
updated: 2026-10-26T22:35:29Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/record_transport

***

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/_index|whole-L527
sketch]] has a finite rank-weighted energy and a paid reset. Its remaining
cofinal loss estimate is open. The record construction below tries to
account for that loss using the same original bank. Its direct injection
fails, and its cumulative price cannot support the proposed depth-mass
lower bound. All deductions here have author standing.

## The canonical offset and a finite mass

Fix a positive odd bank X and kappa>0. For a>=0 and K>=1 define

```text
c_(a,K) = (2^K-3^a X) modulo 2^(K+1),
q_(a,K) = K-log2(c_(a,K))-kappa*a.
```

Take the representative strictly between zero and 2^(K+1). It is odd
and is the least positive odd offset with valuation exactly K.
The representative of -3^a X modulo 2^K need not have that exact
valuation. For example, at X=63, a=5 and K=8 the at-least offset is
51 and gives valuation 10; the exact offset is 307. These are actual
orbit data: starting from 27, take the even state at time two as the
original exit, and the anchor seven steps later. The deep pd control
below also contains this mismatch.

[[theory/g1_tower/L3580_priced_resonance_resource/_index|L3580 proves
that only finitely many exact records have q>1]], so the sum

```text
U_1(X)=sum_(a,K)(q_(a,K)-1)_+
```

is finite. There is a useful distinction between finite support and
finite mass: the unthresholded sum U_0(X)=sum_(a,K)(q_(a,K))_+ is
finite too, although its support can be infinite.

Indeed L3580 at price kappa/2 gives
q_(a,K)<=Pi_(kappa/2)(X)-(kappa/2)a. A positive summand therefore
has a in a fixed finite set. At a fixed exponent write n=3^a X.
For all sufficiently large K, the exact offset is 2^K-n, and

```text
(q_(a,K))_+ <= -log2(1-n/2^K).
```

Once n/2^K<=1/2, the right side is at most
2n*2^(-K)/ln(2), a summable geometric tail. All other K form a
finite set. At a=0 these tails are positive for infinitely many K;
infinite support consequently does not imply divergent total mass.
No effective cutoff for the positive exponent range is supplied.

## What the orbit records actually bound

Use one fixed positive-integer orbit, with y=x+1, original exit e_0
and X=y_(e_0). For a later pd anchor c_i put
t_i=c_i-e_0, d_i=v2(y_(c_i)), K_i=t_i+d_i, and let a_i count all
odd letters in [e_0,c_i). Exact positive-toll composition gives

```text
3^a_i X+D_i=2^t_i y_(c_i)=2^K_i m_i,   D_i>0, m_i odd.
```

Thus c_i^*=c_(a_i,K_i)<=D_i. The pairs (a_i,K_i) are distinct;
in particular K_i=e_i-e_0 strictly increases. Put
ell_i=log2(c_i^*)-t_i. Then the valid record lower bound is

```text
U_1(X) >= sum_(i<=j)(d_i-ell_i-kappa*a_i-1)_+
       >= F_j-sum_(i<=j)(ell_i)_+-kappa*sum_(i<=j)a_i-j.
```

Using U_0 removes the final j, but leaves the same exponent sum.
The price is a sum of original-prefix counts, not the odd count of
their union. It cannot be replaced by kappa*N_j.

In fact [[theory/g1_tower/L3603_cumulative_anchor_price_divergence/_index|L3603
proves sum a_i/N_j tends to infinity on any hypothetical H1 integer
orbit]]. The proof compares L1453's mass F_j>2N_j/5 with L1452's
bound on the last fixed k depths, then charges each earlier depth at
least k times. Therefore the displayed lower bound divided by N_j
tends to negative infinity, even if all positive visibility losses
are removed. No positive linear coefficient follows from this bound.

A formal control already exposes the issue. Take d_i=16+i and one
even gap after each run. Its anchors have decreasing pd scores, and
its least pd depth in run i is ceil((3d_(i+1)-2)/5), tending to
infinity. It is a positional H1 word, not a fixed positive-integer
orbit. For its first j intervals,

```text
F_j=16j+j(j+1)/2,   N_j=F_j+j,
sum_(i<=j)a_i=8j(j-1)+(j^3-j)/6.
```

At j=1000 and kappa=1/100, the depth mass minus its cumulative
price is -1230085. A new selection or pricing rule would need its
own finite resource and a paid transport theorem.

## Testing all records, not only the designated anchors

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/evidence/_index|exact
finite checker]] reconstructs the depth-512 control retained by L3601.
Its first twenty anchors are globally pd. Relative to the first exit,
the first two designated records have positive q-1; all seventeen
later records have rigorously negative upper bounds. For the second
record, q-1 lies between 5197/25 and 5222/25; for the third it lies
between -231/25 and -206/25. Eight anchors require the exact offset
to differ from the at-least offset.

Now retain every maximal one-run of 3^a B_i-1 with
ell-12-a/100>0, in the matched finite range 0<=a<=A_i, where A_i
is the actual odd count remaining to the last selected exit.
Let t=e_i-e_0 and b count the odd letters from e_0 to e_i, so
2^t B_i=3^b B_0+D. A target record (a,K,c) transports exactly to

```text
h=a+b,   L=K+t,   c_old=3^a D+2^t c,
v2(3^h B_0+c_old)=L.
```

Replacing c_old by the least exact offset can only improve its
source score. Even after that improvement, every tested record from
the third selected exit onward has nonpositive source score at
threshold 12 and price 1/100. The entire source finite mass is
9123582/100 on 576 runs; the target records over all twenty exits
use 8912 distinct original pairs, with 2312 repeated occurrences.
Thus mapping all record capacity to original coordinates neither
preserves profitability nor automatically prevents reuse. Distinctness
of the designated anchor pairs was a much narrower fact.

This refutes the stated direct profitable-record injection. It does
not refute noncanonical reassignment of capacity, a paid creation law,
or the cofinal H1 estimate. All tested exponent ranges are explicitly
finite, and the original integer of this control is terminating.

Nor does the single-imprint estimate prove that a fixed bank can
store only its next deep run. Its hypothesis is D<2^K and it bounds
one prescribed complement block. After canonical reduction, the
lower bounds on the unreduced D no longer apply. In the L3601 family
the first two designated original-bank records both remain positive:
their q-1 values have lower bounds 127 and 1318/25. The second one
has cumulative exponent 128 and elapsed anchor time 130. The
finite modular calculation is valid for all sufficiently large
family parameters; actual pd membership comes from L3601's proof.
There is no proved obstruction here to every block functional.

## The shared-price repair has an infinite resource

Charging each exponent increment only once avoids the repeated
prefix sum, but collecting every multiplication epoch then gives

```text
sup_(A>=1) [sum_(a<A) E_(w,s)(3^a X-1)-kappa*A].
```

[[theory/g1_tower/L3602_shared_exponent_price_obstruction/_index|L3602
proves this is infinite for each fixed positive odd X]], even when
only the longest run is retained at each epoch. Higher bits are
uniform over a complete multiplication period modulo 2^L. Taking
arbitrarily many fixed disjoint windows makes the mean longest-run
energy arbitrarily large. This is a proof at one integer, not a
varying-seed control or a finite scan.

The obstruction does not cover a packing that selects only certain
epochs or prohibits reuse in bit position. Such a repair would need
both a new finiteness theorem and an orbit-to-packing map; neither
comes from simply replacing sum a_i by the final exponent.

## A common phase clock retains the missing births

There is an exact alternative to insisting that a profitable record
already be profitable at the original bank. At exit i put

```text
t_i=e_i-e_0,   b_i=odd count in [e_0,e_i),
Omega_i=2^t_i B_i/(3^b_i B_0).
```

Then Omega_0=1, and Omega_i increases: odd y-steps preserve this
normalization and even y-steps add a positive amount. No theorem
bounding Omega is needed for the identities below.

Fix original coordinates h,L. At exits where h>=b_i and L>t_i set
a=h-b_i, K=L-t_i and r=3^h B_0/2^L. Define the phase in (0,2) by

```text
u_i = (1-r*Omega_i) modulo 2 = c_(a,K)(B_i)/2^K.
```

This is exact because 3^a B_i/2^K=r*Omega_i and the canonical
valuation condition requires their sum to be an odd integer.
Each fixed (h,L) is therefore driven by the same increasing clock
Omega, at its own frequency r. Its score is
-log2(u_i)-kappa*(h-b_i). A phase can become profitable without
being profitable at Omega_0; this is precisely what direct injection
omits.

The phase records reconstruct the energy, not just a bound for it.
For a fixed integer n=3^a B_i, set
ell_K=(K-bit_length(c_(a,K)(B_i)))_+. Its nonzero values enumerate
the maximal one-runs of n-1 once each. Indeed if l=bit_length(c)<K,
the exact valuation writes n=2^(K+1)q+2^K-c with q>=0. The low
block of n-1 is 2^K-1-c: its bits l,...,K-1 are ones, while bits
l-1 and K are zero. This gives a maximal run of length K-l.
Conversely every maximal run ends just below one such zero bit K
and has this unique complement. For each integer v>=1,

```text
ell_K>=v  iff  u_i<2^(-v).
```

Thus if n_v counts these phase inequalities over L>t_i, and
S_w(n)=sum_(r=1..n)w_r, then
E_(w,s)(3^a B_i-1)=sum_(v>s)S_w(n_v). The common exponent h also
keeps the price coherent: Psi_kappa(B_i) is kappa*b_i plus the
supremum over h>=b_i of this phase energy minus kappa*h.

The relevant labels lie in a linear cone. The two-coordinate estimate
in L3580 bounds every run, uniformly in M, by
(1+epsilon)log2 M+epsilon*alpha*a+C_epsilon. Splitting the first
fixed R ranks from the small weight tail gives, for every eta>0,

```text
E_(w,s)(3^a M-1) <= eta*a+C_eta*log2 M+D_eta.
```

Choose R so that alpha*w_(R+1)<eta/2 and then epsilon so that
alpha*epsilon*sum_(r<=R)w_r<eta/2. This uses the same fixed
two-coordinate source estimate; its constants are ineffective.
Taking eta=kappa/2 shows that every maximizing exponent, and likewise
every separately profitable run exponent, is O(log M+1). Its upper
bit position is O(log M+1) as well. Since each positive y-step grows
by at most 3/2, log B_i<=log B_0+(alpha-1)t_i. Consequently all
relevant original labels h,L up to time N are O(N+log B_0+1).
This theoretical localization supplies no numerical cutoff and no
bound on sampled creation.

Between crossings of an odd integer by r*Omega, the phase decreases
and the exponent price decreases. Its profitable state is therefore
monotone until the next wrap. This turns creation into a concrete
problem about which rotations are sampled by the actual integer
orbit, with all maximizing exponents and rank counts retained.

The first test also shows why ordinary total variation is too crude.
In the depth-512 control take h=1024,L=1539. The lower score bounds
at its first three exits, multiplied by 100, are -2024,19688,50000
at threshold 12. Between the first two exits the lifted rotation
crosses 9682143395877005334702409 odd integers, even though

```text
Omega_1-Omega_0=1/B_0<2^(-11099).
```

The next interval has no rotation wrap and retains the profitable
phase. The checker verifies these identities and the run-to-phase
dictionary. A bound on ordinary carry alone cannot pay all such
high-frequency variation. Counting every unobserved rotation would
also vastly overcharge this single sampled birth.

**Remaining input.** A useful estimate must charge the sampled
profitable episodes across these common phases, retaining their
frequencies and exact integer sampling times, sufficiently sharply
to bound the signed cofinal reset remainder. The phase dictionary
allows a crossing tree indexed by dyadic level and multiplication
exponent; a paid bound for its sampled births is open. It is not
implied by monotonicity, bounded ordinary carry, or any finite test.
It has not been shown easier than L527. The direct record injection
and the unrestricted shared-price repairs cannot supply it.

Positive tolls drive the increasing clock and the comparison c_i^*<=D_i;
the 3x-1 sign does not supply them. The whole sketch's multiplier-five
mass coefficient has the wrong sign, with its state congruence retained.
The seed-seven root is untouched. The target remains one fixed
positive integer H1 orbit, never a family of finite windows.
