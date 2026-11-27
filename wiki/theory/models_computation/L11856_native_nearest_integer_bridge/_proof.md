---
name: theory/models_computation/L11856_native_nearest_integer_bridge/_proof
desc: "Exact signed-error recurrence, invariant residue and positive-source reconstruction for the nearest-integer bridge."
tags: []
sources: []
created: 2026-10-29T05:35:00Z
updated: 2026-10-29T05:35:35Z
---

# theory/models_computation/L11856_native_nearest_integer_bridge/_proof

Put r=p/q and d=p-q. All series used below converge in the ordinary
real numbers. No assertion about an arbitrary formal tape's realization
is needed.

## From one integer source to one real progression

Suppose qg_(n+1)=pg_n+c+epsilon_n with every g_n a positive integer.
Set H_n=dg_n+c. Then

    qH_(n+1)=pH_n+d epsilon_n.

Neither digit can be eventually constant. If epsilon_(N+j)=e for all
j>=0, then

    q^t(H_(N+t)+e)=p^t(H_N+e).

Coprimality makes H_N+e divisible by q^t for every t, contradicting
H_N+e>0. Therefore each suffix contains both digits. Define

    z_n=(d/p) sum_(j>=0) epsilon_(n+j)(q/p)^j.

The sum of all its weights is one, so 0<z_n<1. It satisfies
pz_n=d epsilon_n+qz_(n+1). Consequently H_n+z_n=r^n(H_0+z_0).
Take eta=(H_0+z_0)/q>0. The native guard gives
H_n+epsilon_n=dg_n+c+epsilon_n=0 modulo q, so

    K_n=(H_n+epsilon_n)/q is an integer,
    eta r^n-K_n=(z_n-epsilon_n)/q
                 =(z_(n+1)-epsilon_n)/p.

This error lies strictly between -1/p and 1/p, is nonzero, and is
negative exactly when epsilon_n=1. Thus K_n is the nearest integer,
qK_n-epsilon_n=H_n is c modulo d, and the reconstruction returns the
same g_n at every time. No independently chosen lift or real parameter
replaces the given source.

## From an actual real progression to integer sources

Initially allow the closed bound ||eta r^n||<=1/p at every n, eta>0.
Write eta r^n=K_n+delta_n with K_n its unique nearest integer, and put

    D_n=qK_(n+1)-pK_n=p delta_n-q delta_(n+1).

This is an integer of absolute value at most 1+q/p<2, so D_n belongs
to {-1,0,1}. There can be no zero error. If delta_N=0, then
|D_N|=|q delta_(N+1)|<=q/p<1 forces D_N=0 and delta_(N+1)=0.
Induction gives K_(N+t)=r^t K_N in the integers for all t; hence q^t
divides K_N for all t, K_N=0, and eta=0, a contradiction.

The boundary errors are also impossible. At delta_N=1/p the relation
D_N=1-q delta_(N+1) puts the integer D_N in [1-q/p,1+q/p], whose only
integer is 1. Thus delta_(N+1)=0, already excluded. The negative
boundary is symmetric. This proves that the positive closed and open
bands coincide.

Define epsilon_n=1 when delta_n<0 and epsilon_n=0 when delta_n>0.
If D_n=0 then delta_(n+1)=r delta_n, so the sign does not change.
If D_n=1, the error bounds imply delta_n>0 and delta_(n+1)<0.
If D_n=-1, they imply delta_n<0 and delta_(n+1)>0. In every case

    D_n=epsilon_(n+1)-epsilon_n.

Set H_n=qK_n-epsilon_n. Direct substitution yields

    qH_(n+1)=pH_n+d epsilon_n.

Reducing modulo d and using gcd(q,d)=1 shows that H_n modulo d is
constant. If this residue is c, then g_n=(H_n-c)/d is an integer and

    qg_(n+1)=pg_n+c+epsilon_n.

Moreover H_n=q eta r^n-q delta_n-epsilon_n tends to positive infinity,
so g_n>=1 for all sufficiently large n. Starting at such a time gives
the required positive integer sequence. Multiplying eta by r^N effects
exactly this shift and keeps its residue selector.

## Local errors are not a substitute for the progression

The periodic formal errors delta_(2n)=1/17 and delta_(2n+1)=-1/17
obey the error bounds for p/q=9/8 and give D_n=1,-1,1,-1,... . They
do not come from a positive real progression with integer K_n for all n.
The two-step recurrence would require

    64K_(2n+2)=81K_(2n)+1,
    64^t(17K_(2t)+1)=81^t(17K_0+1).

Thus 64^t divides 17K_0+1 for every t, forcing K_0=-1/17, which is
not an integer. Existence of such formal error strings does not rule
out a proof using actual nearest integers.

For q>=4, 1/p+1/q<1/2 also gives the useful deterministic recurrence

    K_(n+1)=nearest_integer((p/q)K_n).

Indeed its distance from (p/q)K_n is at most 1/p+1/q. At 9/8 the
allowed residues of K_n modulo eight are 0,1,7; residues 1 and 7
give D_n=-1 and +1 respectively, and these nonzero values alternate.
This is a necessary exact recurrence, not a proof that every positive
initial K eventually fails it.

## Controls and remaining scope

For the 9/8 application, put Y=2g-5. At g=0 modulo eight the native
word 110 sends Y to (9Y+5)/8=2(9g/8)-5; at g=7 modulo eight the
word 101 sends Y to (9Y+7)/8=2((9g+1)/8)-5. All intermediate parities
follow from these guards. Conversely an infinite concatenation has odd
macro endpoints. Its two possible three-step words force respectively
Y=11 or 9 modulo sixteen, and hence precisely these normalized guards.
Every positive admissible g is at least seven, so Y>0. This proves the
whole E_9 dictionary used on the card.

In E_9 coordinates the nonpositive fixed sources g=0 and g=-1 have
constant tapes 0 and 1. Their corresponding H_0+z_0 is zero, so they
produce eta=0, outside the claim. In the 3x-1 analogue
8g'=9g-epsilon, the fixed sources 0 and 1 likewise give eta=0 when
the signed real tail is retained. Thus their native control cycle is
not excluded. The other 3x-1 and 5x+1 control cycles are not positive
sequences in the recurrence asserted here.

The proof is an equivalence of existence statements. It supplies no
emptiness theorem for its real band and no arbitrary-path coverage or
matching FAST estimate for Collatz boundedness.
