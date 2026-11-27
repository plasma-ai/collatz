---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/formal_limits
desc: "Corrected switch lifts and precise failures of polynomial, size, modulus, norm and count transfers."
tags: []
sources: []
created: 2026-10-27T09:25:43Z
updated: 2026-10-27T12:05:14Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/formal_limits

***

These tests concern proposed steps toward
[[theory/g0_cycles/L7902_ordinary_unit_rectification_supplier/_index|the ordinary unit supplier]].
An obstruction is stated only for the hypothesis or operation
it actually tests. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|retained exact inputs and checks]]
recompute the numerical witnesses.

## Formal polynomial restriction

Fix the source and target words with the same total a, all
forcing sequences, and a polynomial rule in freely varying
source coordinates. Impose the formal seam
P_t(S,-U)=P_0(S,U), rather than periodicity merely at the
one numerical source. Center at the particular
periodic/antiperiodic solution, writing X=S-S*, Z=U-U*.
Half-period evolution followed by the seam is
(X,Z) mapped to (lambda X,-lambda Z), where
lambda=3^t/2^a is strictly between zero and one.

After subtracting the particular target value, covariance of
a polynomial Q requires
$$Q(\lambda X,-\lambda Z)=\lambda Q(X,Z).$$
A monomial X^r Z^s therefore requires
lambda^(r+s)(-1)^s=lambda. Only r=1,s=0 is possible.
The rule is affine in S and does not use U.

The formal seam and polynomial hypothesis are essential.
The rational expression Z^2/X satisfies the displayed identity
and uses U. It is singular at the actual centered source, so it
is not a target construction, but it disproves the extension
of this argument to every formal identity. Bit operations,
valuation-dependent choices and rules restricted to actual
ordinary source rows are outside the polynomial class.

## Boundary switching has a nonzero integer lift

Let s=sign h (choose either sign at zero), and let sigma be
a periodic sign sequence whose boundary choice
q_i=H_i[sigma_i<0] is legal. Put epsilon=sigma*s and decompose
J={i:epsilon_i=-1} on [0,t) into maximal intervals [k,k').
Set
$$\widehat U_k=2^{A_k}3^{-k}U_k,\qquad
\Phi=U_0+\sum_{[k,k')\subset J}
          (\widehat U_{k'}-\widehat U_k).$$
For the unit rational source, unrolling U gives
$$\sum_{j<k}c_j u_j=3^t(\widehat U_k-U_0),\qquad
u_j=-s_j(2^{H_j}-1).$$
The target W forcing is sigma_i(2^H_i-1)=-epsilon_i*u_i,
and 2N=F-DW_0. In particular,
$$2N=F-MU_0-2\cdot3^t
       \sum_{[k,k')\subset J}(\widehat U_{k'}-\widehat U_k).$$
Since U_t=-U_0 and 2^a=3^t modulo D,
ordinary S implies
$$N(q)\equiv-2^a\Phi\pmod D.$$
The exact identity before reduction is N(q)=D Q_0-3^t Phi.
When the source is ordinary, I=3^t Phi is an integer and
D|N(q) iff D|I. Moreover
[[theory/g0_cycles/L7903_nonzero_boundary_switch_charge/_index|L7903 proves Phi is nonzero]]:
zero would force the target through the original odd value x_t
and contradict primitive period 2t. A nonzero multiple of D is
required, not an exactly vanishing lift.
For J=[0,k), Phi=Uhat_k, giving the test D|U_k for that
legal seam choice. This is a test, not an existence result.
For an internal interval, the three terms
U_0+Uhat_k'-Uhat_k remain. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_sources|ordinary forcing-2617 control]]
has an integral target even though its selected endpoint U_8 is
nonzero modulo D; rotating away that distinction is invalid.

The putative lift 3^t 2^(-a) Phi is not always integral
under ordinary U. The word
(3,1,1,2,1,2,1,3,2,3,1,3,1,1,1,1,2,1)
has t=9,a=15, U=(3,1,1,1,-1,-3,-3,-5,-2),
but nonordinary S. Its maximum boundary choice is
q=(0,0,0,0,2,2,1,1,0), with
Phi=-2717/6561 and I=-8151, whereas the proposed lift
is -8151/32768. This disproves the deduction from
ordinary U alone. It is not a counterexample to an assertion
whose premise includes a complete ordinary unit source.

The proposed bound max|U|<t*2^Hmax/6 also fails for rational
unit profiles. Take the concatenation of
(1,2, eighteen 1s,13) and (2,1,eighteen 1s,13).
Then t=21,a=34,Hmax=1, but
$$\max_i|U_i|=\frac{6347497291776}{27640222387}>7.$$
The exact cyclic formula instead gives the safe estimate
$$\max_i|U_i|
\le \frac{(2^{H_{\max}}-1)2^{a-t}(3^t-2^t)}{M}.$$
Indeed each rotated prefix A_j is at most a-t+j; sum the
resulting geometric expression. This estimate supplies no
required comparison of the switch-point lift with D.
A sharper estimate using full ordinary source information
remains unproved.

## A conductor twist loses the old residue condition

A coefficient transport with unchanged total a cannot acquire
a nonzero sign reversal modulo an odd prime. If the total is
changed to a' with 2^(a'-a)=-1 modulo p dividing D, then
$$2^{a'}-3^t\equiv-(2^a+3^t)=-M\pmod p,$$
which is nonzero because gcd(D,M)=1. For example p=5,t=3,
a=5,a'=7 gives the new conductor 101, nonzero modulo 5.
This excludes that proposed transfer at the old prime,
not every operation that changes the conductor.

## Norm representations live in different rings

For odd a,t write X=2^((a+1)/2),Y=3^((t-1)/2).
Then X^2-6Y^2=2D and X^2+6Y^2=2M.
For even a and odd t the analogous identities are
X^2-3Y^2=D and X^2+3Y^2=M.
At (t,a)=(3,5) these are 8^2 plus or minus 6*3^2.
The even-a word (1,1,1,1,1,1,2,2,2,4) gives (t,a)=(5,8),
D=13,M=499 and 16^2 plus or minus 3*9^2.
Its numerator rho is 65065, residue 195 modulo M.

The real and imaginary forms are norms in different
quadratic rings; their displayed representations give no
common multiplicative norm element. In the common algebra
Z[theta]/(theta^t-2^a), the ideals theta-3 and theta+3
have quotients of orders D and M. Their sum contains 6,
so they are comaximal after inverting 6. On the D quotient,
theta+3 is the unit 6. Hence ordinary information in one
conductor does not transfer through this ideal argument.
An additional relation involving the actual source numerator
would be needed; it is not supplied here.

## The unweighted half-swap gives parity only

On a full ordinary forcing-d word cell of length 2t and
total 2a, exchanging the two halves is an involution.
Its fixed words are exactly repetitions of half words
of length t and total a. This gives a parity identity.

A proposed character of the S numerator modulo D is
identically trivial, because that numerator is DS_0 on
every ordinary source. The involution alone supplies no
modulo-three or modulo-four fixed-point congruence.
For t=5,a=8,d=499, exhaustive positive compositions give
410 full ordinary words and zero half words. In particular
410 is 2 modulo both 3 and 4. This is a changed-forcing
control within odd t, not a unit source. Any stronger
unit count argument needs an additional unit-specific
input that is absent from the half-swap pairing.
