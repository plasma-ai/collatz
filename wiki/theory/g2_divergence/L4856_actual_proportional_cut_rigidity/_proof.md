---
name: theory/g2_divergence/L4856_actual_proportional_cut_rigidity/_proof
title: Carry conservation, forced cuts and bounded odd mantissas
desc: Exact segment identities prove the cut theorem, while ordinary integrality turns finitely many dyadic mantissas into a finite state bank.
tags: []
sources: []
created: 2026-10-27T11:20:00Z
updated: 2026-10-27T11:20:00Z
---

# Carry conservation, forced cuts and bounded odd mantissas

***

This is the author proof of
[[theory/g2_divergence/L4856_actual_proportional_cut_rigidity/_index|L4856]].
Use its fixed actual pair and its definitions of a_t,b_t. Write
T_w(x)=(3^s(w)x+C(w))/2^l for a word of length l. If w has a one,
its last-one contribution to C(w) is a power of two and every earlier
one contribution has a factor three. Thus C(w)>0 and v3(C(w))=0.

For actual equal-length words u,v on a segment [c,d], exact substitution
gives

    a_d=3^(s(v)-s(u))*a_c,
    2^(d-c)b_d=3^s(v)b_c+C(v)-a_d C(u).       (1)

The original prefixes are retained in a_t; this identity does not choose
fresh output completions at later cuts.

## Weight conservation and distinct gaps

At proportional endpoints with s(u)>=1, (1) gives
C(v)=a_d C(u)>0. Consequently s(v)>=1 and v3(a_d)=0. If both starting
values are ternary units, v3(a_c)=0, so s(v)=s(u) and a_d=a_c.
If only x_c is a unit, v3(a_c)>=0 gives s(v)<=s(u). Hence s(u)=1
still forces equal weights and equal slopes. Weight-one carries are powers
of two, so their ratio a_c is 2^k. At an ordinary positive proportional
cut, z=2^k x means one value reaches the other by actual halvings.

For two segments with two input ones and unit starting values, all four
cut slopes equal a common alpha: they lie in one power-of-three class
and have ternary valuation zero. Write alpha=2^v P/Q with P,Q positive
odd and coprime. A weight-two carry with inner zero gap g is
2^i(3+2^(g+1)). The corresponding output also has two ones. Removing
powers of two from the two carry equations yields

    P(3+2^(g_i+1))=Q(3+2^(a_i)),   a_i>=1, i=1,2.

If g_1<g_2, subtracting shows a_1<a_2. Taking binary valuations of the
difference gives a_1=g_1+1. Substitution into the first equation gives
P=Q, so alpha is a power of two and the ordinary orbits meet. This also
covers g_1=0. No adjacency assumption on the two gaps is used.

The output-unit hypothesis cannot simply be dropped. The actual positive
pair (535,321) has the successive segments

    input:   11       100001
    output:  10       101000
    cuts:    (535,321), (1205,241), (170,34)
    slopes:  3/5,       1/5,        1/5.

The input gaps are zero and four, but the first output has weight one.
This refutes weight conservation and the equal-slope inference without
the unit hypothesis. It is not a noncoalescing positive Collatz pair.

## Forcing a proportional cut

On an input-zero interval every output one multiplies a by three, and
every output zero leaves a unchanged. The slope ratio bounds the number
of output ones by K. A subinterval of length L0=(K+1)N+K therefore has
at least (K+1)N common-zero transitions in at most K+1 blocks. One block
has at least N transitions. Among its N+1 states a state repeats, while
the common-zero rule is (a,b) -> (a,b/2). Repetition forces b=0.

If G>=h+L0, apply this to the first G-h transitions. Once b=0 and at
least h+1 input zeros remain, v2(x)>=h+1 and v2(a)>=-h show that
z=ax is even. The next edge is therefore common-zero and preserves b=0.
Propagation reaches the cut exactly h steps before the interval's end.
Applying such cuts on two flanking runs supplies the previous segment
lemmas, subject to their separate word and ternary-unit hypotheses.

There is also a bounded-delay reduction. A finite affine representation
of z_(tau(t)) against x_t with |tau(t)-t|<=L can be converted to finitely
many synchronous affine formulas by the finitely many intervening forward
or inverse branches. On a divergent input, each edge used infinitely
often is an affine identity, since its difference vanishes at infinitely
many distinct x_t. Discard finitely used edges. The remaining positive
slopes obey (1). This treats a fixed finite bank and bounded delay only;
arbitrary cut-clock differences are not covered.

## A fixed finite mantissa set gives finite states

Normalize the finite nonzero rational mantissas beta so v2(beta)=0.
Ordinary integrality of x_t,z_t and finiteness of the rational slope set
bound k=v2(b_t) below whenever b_t is nonzero. The one-step recurrence is

    b'=(3^f/2)b+c,       c=(f-a'e)/2,

where e,f are the actual input and output bits. All c belong to a finite
set. At a nonzero-c transition, if k<=1+max_(c!=0) v2(c), b belongs to
a finite set and so does b'. Otherwise the valuation of (3^f/2)b is
strictly larger than v2(c); hence v2(b')=v2(c). The finite mantissa
hypothesis now makes b' finite-valued, and b=2(b'-c)/3^f is finite-valued
too. The case b=0 also has bounded endpoints. Thus both endpoints of
every nonzero-c transition have a uniform bound.

At c=0, either e=f=0 and b'=b/2, or e=f=1, a'=a=1 and b'=3b/2.
Mixed bits cannot have c=0 because a'>0. In a consecutive zero-c block,
each common one multiplies the normalized nonzero odd mantissa by three;
common zeros leave it unchanged. A fixed finite set allows only a bounded
number of those multiplications. Thus |b| stays uniformly bounded from
the block's initial endpoint. That endpoint is either the one fixed b_0
or a bounded nonzero-c endpoint. If no nonzero-c transitions occur, use
b_0 throughout. Zeros remain zero. All b_t are consequently bounded.
Together with the lower bound on k, this makes the attained intercepts,
and therefore affine states, a finite set.

This bound is source-dependent. No uniform bound over varying originals
or conclusion about arbitrary unbounded odd mantissas is asserted.

## Exact local limits and controls

A long isolated-one window with unbounded initial intercept does not
force a dyadic slope. For R>=1 choose k=1 for even R and k=2 for odd R,
and set

    X=(2^(R+6)k-1)/3, Z=(17X-5)/32,
    x=2^R X, z=2^R Z, a=17/32.

These are positive ordinary integers; both words start 0^R10^R.
The intercept starts at -5*2^(R-5), halves to -5/32, and the common
one sends it to zero. The slope remains 17/32. The originals vary with R,
so this is consistent with the fixed-source finite-mantissa theorem.

For finitely many slopes with common denominator D and ratio at most
3^K, a zero run of length R without any proportional cut requires an
intercept of magnitude at least 2^ceil((R-K)/(K+1))/D when R>K.
There are at most K output ones, so some common-zero block has that
many transitions; its final nonzero intercept belongs to (1/D)Z.
This is a necessary height cost, not a contradiction. On a least source
n, a run of R zeros already starts at a value at least 2^R n.

Pole-side cuts are different. Put delta=b+1-a. Common ones multiply
delta by 3/2, so a long common-one block in a finite bank forces delta=0.
But an isolated-zero window need not preserve its pole slope. For R>=1,
S>=3 choose a positive k with 2^(S+1)k=1 modulo 3^R and set

    X=2^(S+1)k-2, x=2^R(X+1)/3^R-1, z=7(x+1)-1.

Adding a multiple of 3^R to k ensures x>0 if needed. The actual words
are 1^R01^S and 1^R0001^(S-2), and the pole slope changes from 7 to
7/9. For R=2,S=4 one obtains (x,z)=(27,195). This refutes the analogous
local slope inference, not eventual coalescence of these ordinary pairs.

The cut algebra extends to the positive portions of 3x-1 and 5x+1 with
the corresponding prime-unit carries. This is a control on its scope:
it gives conditional coalescence and no universal occurrence theorem.
In particular the 3x-1 inverse chain 1+6(2/3)^t is positive; replacing
it by a negative-limit argument would be false. The checker enumerates
actual small pairs under all three maps and verifies the explicit local
counterexamples. It is author evidence, not independent verification.
