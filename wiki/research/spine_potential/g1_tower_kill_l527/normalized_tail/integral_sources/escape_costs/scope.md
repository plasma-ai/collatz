---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/scope
desc: |
  Conditional tail and real-place criteria, their rational-bank counterexample, and multiplier controls.
tags: []
sources: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/scope

***

## Character, tail and real-place interfaces

Put z0=2/3 and

    Gamma(D,L) = {(A,B) in Z[z]^2: deg A,deg B <= D,
                  B Phi-A = O(z^L)},
    a=3^D A(z0), b=3^D B(z0), L=floor(tD)+1, 1<t<2.

A unit A_D modulo 3 makes a-b beta nonzero for beta in 3 Z_(3).
For an integer bank beta=-3^d M, d>=1, this is the ordinary integer
 a+3^d bM. Contact gives its 2-adic order at least L. Every occurrence
of M in this argument is this same prospective original bank. A finite
image exclusion is never an infinite integer realization.

### TAIL: proved, with the stated hypotheses

For $\Phi\in\mathbb Z\llbracket z\rrbracket$ with absolutely convergent real coefficient sum at z0,
let T_k be its dyadic tail, so

    T_(k+1)=3(T_k-phi_k)/2.

If T_0=u/w is rational in Z_2, w odd, let a0=max(0,-v3(T_0)). For
k>a0, T_k lies in 3 Z_(3); its denominator divides the 3-free part w'
of w. The recurrence raises a negative 3-order by one, then puts every
later tail in 3 Z_(3). It introduces no new odd denominator; dyadic
integrality removes any apparent denominator 2.

A finite tail deletion preserves nonrationality over F_3. For any unit
character row at such a tail, w'(a-bT_k) is a nonzero integer divisible
by 2^L, while

    |w'(a-bT_k)|
      <= w'(C_k+|T_k|) 3^D sum_j |B_j|(2/3)^j,
    C_k=sum_j |phi_(k+j)|(2/3)^j.

Consequently SC on one fixed late tail, along cofinally many D, excludes
rational T_0. Uniformity in k is unnecessary once that tail is fixed.
Here SC means the bound log2||B||_1<=(t-log2(3)-epsilon)D,
with fixed log2(3)<t<2 and epsilon>0, on escaping rows at the stated
cuts. The constant multiplying the coefficient cost is fixed at that tail.

The valid family corollary explicitly assumes that the class contains
the required tails, that every member has the two source hypotheses,
and that SC is proved on every required member. It does not manufacture
any of these assumptions from the phrase "formal-source proof".

### PCHAR: proved conditionally, not automatic for H1

For each fixed prime p>=5 at which Phi mod p is nonrational, L3297's
field argument gives cofinal rank-two cuts. Evaluation at z0 in F_p is
legal and has rank two. A p-unit pivot minor lifts the finite-field
kernel, so there is an integral pair with b congruent to zero modulo p
and a nonzero modulo p.
It escapes every p-integral bank. The cut set and selected row may depend
on p. There is no common cofinal cut set or automatic transfer of a size
bound from the mod-3 row to this different residue class.

Unit-gap ramps have nonrational reduction at every odd prime because
there are arbitrarily long zero gaps and infinitely many nonzero
coefficients. "Every unit-gap reset tape" would be too broad: constant
depth tapes are periodic. General reset gaps need not satisfy even the
mod-3 hypothesis; the [transfer controls](transfer.md) treat this sharply.

### ARCH, RE and the integer near-root signature: proved at their scope

Let S be the real sum of Phi. Absolute convergence gives

    a-Sb = -3^D sum_(k>=L) [B Phi]_k (2/3)^k,
    |a-Sb| <= 2^L 3^(D-L) t*_L ||B||_1,
    t*_L=max_(L-D<=m<=L) sum_(i>=0)|phi_(m+i)|(2/3)^i.

For beta=-3^d M,

    |a+3^d bM| <= |b| |S+3^d M| + |a-Sb|.

An independent nonvanishing argument plus a bound below 2^L closes.
For fixed M, the two bounds |b|<=2^(L-epsilon D)/(S+3^d M)
and ||B||_1<=3^(L-D)/(2t*_L), when S+3^d M is positive, are sufficient
eventually. Absolute values give the corresponding signed version. Alternatively, if |a-Sb|<|b||S+3^d M|, nonvanishing follows
from the real place itself. For nonnegative ramp coefficients and M>0,
S+3^d M>0; no assertion S not in 3^d Z is needed.

Conversely, if a hypothetical integer bank makes the above upper bound
less than 2^L, its closing integer is zero. Then exactly

    b(S+3^d M)=Sb-a,

which is the claimed real near-root signature. These facts need real
convergence and a correct nonzero test. They exclude no exact cyclic root
when the nonzero test fails. The L3298 control below demonstrates this.

### WR and the dual: sufficient, not an equivalence with SC

A sufficiently short full source basis supplies a short character row.
One escaping row does not supply a short full basis. Therefore WR is a
stronger sufficient replacement, not an equivalent formulation of SC or
the relaxed real-value criterion. No transference theorem is needed here.
The weighted and unweighted norms must also not be interchanged in a
dual statement without conjugating the lattice.

The elementary dual fact can be retained. At an ordinary integer bank,
put tau_k=T_k/3 for k>=1 and let Lambda be the B-coordinate lattice.
For B in Lambda,

    a-bT_0 = -2^(D+1) sum_j B_j tau_(D+1-j).

Thus the projection of (tau_(D+1-j))_j / 2^(L-D-1) to span_R Lambda
belongs to its Euclidean dual. Real absolute convergence bounds its
norm ABOVE by a constant times 2^((log2(3)-t)D). At rational evaluation
rank two it is nonzero: otherwise every source pair would vanish at
the bank. Neither a matching lower bound nor the assertion that every
short dual vector arises this way has been established.

The automatic rational-exclusion inference is false without the required
tail hypothesis. [[theory/g1_tower/L3302_short_source_rational_bank/_index|L3302]]
constructs a bounded nonrational reduction with a rational bank and cofinally
cheap unit-character pairs at its original tail. It does not contradict the
conditional tail argument above.

## Multiplier five and the scope of the relaxed bounds

For the FLAT SC bound, t<2<log2(5) makes the required exponent negative,
so no nonzero integral B satisfies that eventual bound. This reasoning
does not apply to SC_inf: B(2/5) can be exponentially smaller than its
coefficient norm. The relaxed inequalities themselves remain meaningful.

An exact formal-source control makes the distinction concrete. At z=2/5
let Phi=(1+z^2)/(1-2z^2), whose rational value is 29/17. For each K one
can construct an integral C_K of degree K with bounded coefficients
by balanced base-five backwards division, such that

    5^K C_K(2/5)=1.

Put D=K+2, A=(1+z^2)C_K, B=(1-2z^2)C_K. Then a=29,b=17 and A_D is
a unit modulo 5. Contact is infinite, while ||B||_1=O(D). For
D=16,24,32 the exact checks satisfy both relaxed two-place bounds
with L=floor(1.9D)+1 and nonzero value a+5b=114.

This is a rational formal source, not an actual reset source or a
rank-two nonrational family. It shows exactly why log2(5)>2 cannot
by itself prohibit real-value cancellation in the relaxed inequalities.
It supplies no 5x+1 divergence theorem. An actual multiplier-five control
must keep the source, cut hypotheses, compatible bank and nonzero test.
The preserved L3298 root checks and the existing positive-orbit prefix
fixtures are not replaced by this auxiliary example.

The actual cyclic controls are checked separately, without assuming real
convergence of their sources. For multiplier p and sign c, use
Y=(p-2)x+c, d=v2(Y), M=Y/2^d. Odd steps multiply Y by p/2;
even steps replace it by (Y+c)/2. The source beginning at the first
even exit therefore evaluates at -p^d M/c. Every returned source row
was evaluated as the ordinary integer c*a+p^d M*b at that same M.
At D=8,20,32 the seed-seven 3x+1 bank has d=3,M=1 and all 6,18,30
returned rows retain the exact root. The 3x-1 cycle starting at 5 and
the 5x+1 cycle starting at 1 have d=2,M=1 and all 7,19,31 returned
rows retain their roots. Their numerator characters vanish as required.
The seed-27 prefix and all 432 guarded shear controls are also checked.
These sources are not replaced by unrelated rational examples when
checking an admissible cyclic bank.
