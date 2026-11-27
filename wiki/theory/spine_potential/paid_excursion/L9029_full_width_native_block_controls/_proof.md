---
name: theory/spine_potential/paid_excursion/L9029_full_width_native_block_controls/_proof
desc: "Author proof of L9029 with its precise domain and controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/paid_excursion/L9029_full_width_native_block_controls/_proof

***

For a prescribed length-L carry word, its complete affine identity is

    q^L v_L=p^L v_0+B,       B=sum_(i=0)^(L-1) e_i p^(L-1-i)q^i.

The unique source class v_0=-B(p^L)^(-1) modulo q^L admits every
intermediate step. This follows by reducing the complete identity
modulo successive powers of q and peeling the first recurrence.
Choose its least positive representative. Every intermediate is a
positive integer and v_(n+1)>v_n, since p>q and e_n>=0. Because
0<=e_n<q, the recurrence is the positive ceiling map at every
displayed step. The source changes when the prescribed finite word
changes; no ordinary infinite realizer follows.

For an infinite integer orbit with restricted carries, 0<=S_n<=1/d and
pS_n=e_n+qS_(n+1). Iteration gives v_n=xi rho^n-S_n.
Moreover pv_n is congruent to -e_n modulo q. Therefore

    eta rho^n = d(v_n+S_n)/q
               = (dS_n-e_n)/q modulo1
               = (dS_(n+1)-e_n)/p modulo1.

This proves the interval [-1/p,1/p]. It concerns the real tail of
the specified carry sequence; an arbitrary restricted continuation
of a finite word need not be native at its displayed ordinary source.

For the word0 1^k 1 0^k, the k ones after its first digit give
S_1>=(1-rho^(-k))/d. The k zeros after digit k+1 give
S_(k+2)<=rho^(-k)/d. Hence

    y_0>=(1-rho^(-k))/p,
    y_(k+1)<=-(1-rho^(-k))/p.

Their difference is at least the claimed value, uniformly over every
future restricted tail. When p>=4, their separation is at most2/p
and the complementary torus distance is at least1-2/p>=1/p.
If rho^k>2, the actual separation is also greater than1/p, so
no torus arc of that length contains both points.

## Native Collatz dictionaries

The two length-three blocks have affine maps
(9x+5)/8 and(9x+7)/8, with source residues3 and1 modulo8.
The normalization x=2v-5 gives8v'=9v+e. Conversely, any positive
restricted recurrence gives the corresponding literal block once
x>0. For a finite word, increasing v_0 by a sufficiently large
multiple of8^L makes every native state positive while preserving
every displayed carry. Its original normalization is v_0=(m+5)/2.

The length-eleven blocks have affine maps
(2187x+2363)/2048 and(2187x+2491)/2048, with source residues2031
and1647 modulo2048. Their normalization x=128v-17 gives
2048v'=2187v+e. Positivity can again be secured by a positive
source lift, and every intermediate parity is native. The original
normalization is v_0=(m+17)/128. Both dictionaries require admission
to the next block where they are iterated: isolated controls1->2
and2031->2170 do not supply that extra admission.

For the GE language,
[[theory/spine_potential/paid_excursion/L9020_ge_carry_and_complexity_dictionary/_index|L9020 supplies x=36v-5 and128v'=243v-r]],
where r=8+e with e in{0,1}. On putting w=v-8/115,
128w'=243w-e. Thus w_n=xi rho^n+S_n. Integer admission gives
115v_n=8+e_n modulo128, so

    (115/128)xi rho^n=(e_n-115S_n)/128 modulo1=-y_n modulo1.

The identical full-width separation follows with the signs
reversed. The finite source congruence with complete negative carries
admits all its intermediate integer states; a positive lift makes
x positive throughout. The actual first-block normalization from an
arbitrary original is retained in L9020, not omitted here.

The exact tests use k=6,12,20. At k=20 all three languages have
separation greater than1/p at one unchanged positive source for
each finite word, with every bit and endpoint checked. The mathematical
construction proves arbitrary k, without requiring enumeration of all
words of length20. All510 binary patterns through length8 are also
checked for each of the two positive-carry dictionaries.

## A universal two-over-p exclusion is false

Take v_0=1 and v_(n+1)=ceil(3v_n/2) for every n. Its carries
e_n=2v_(n+1)-3v_n always belong to{0,1}. The convergent normalized
limit xi=v_0+S_0 is positive. The preceding calculation with p=3,
q=2 gives eta=xi/2>0 and eta(3/2)^n in[-1/3,1/3] modulo1
for all n. This is a positive ceiling orbit, not a divergent
positive Collatz orbit or a construction of a classical Z-number.

The native negative fixed points -5 and -17 in the two dictionaries
remain controls. Infinite unchanged positive admission in any of the
three restricted Collatz languages is still open. A source-dependent
infinite width restriction could use information absent from these
moving finite realizations; this proposition does not refute it.
