---
name: theory/g0_cycles/L2588_coupled_endpoint_closure/_proof
desc: Record-phase height, endpoint uniqueness, a short return congruence and full-prefix equality give exact integer closure.
tags: []
sources: []
created: 2026-10-27T12:12:02Z
updated: 2026-10-27T12:12:02Z
---

# theory/g0_cycles/L2588_coupled_endpoint_closure/_proof

***

Let S_i=sum_(j<i)e_j, u_i=m^i/2^S_i, and let beta_i be the
literal affine constant from the first i rows. The unique rational
fixed point and its rotated vertices are positive because c>0 and
rho<1. Denote them by y_i. At a homogeneous record phase, unrolling
the incoming K rows gives

    (1-rho)y_0=(c/m) sum_(k=1..K) m^k/2^B_k < cK/m.

Thus 0<y_0<H. Such a phase exists: choose a minimum of the K
positive prefix gains. Incoming segment gains are either ratios of
prefixes or rho times such ratios, and are strictly below one there.
Equality on a proper segment would equate a power of an odd integer
at least three with a power of two.

For a hypothetical positive integer cycle, 1<=x_0<H, whence
x_i lies in I_i=[u_i+beta_i,u_i H+beta_i). For the last phase,

    u_last=rho*2^e_last/m,
    M_last=2^(e_last+1)m^h>u_last(H-1).

At phase zero its modulus is at least 4m^h>H-1. Thus each endpoint
interval contains at most one integer of the required CRT class.
If H<=1, the phase-zero interval is empty and there is no positive
integer cycle; hence suppose both intersections are nonempty.

For clarity, the CRT class at phase i is the unique solution of

    mx+c=2^e_i mod 2^(e_i+1),
    x=c sum_(j=1..h)m^(j-1)2^-B_(i,j) mod m^h.

The moduli are coprime. The first residue enforces an odd integer
successor with exact exponent e_i; the second is obtained by
unrolling h incoming rows. Both equations apply to the same actual x.

Let p_0,p_last be the candidates and set
v=(m p_last+c)/2^e_last. The outgoing residue makes v an odd
integer. Positivity is immediate. Since p_last lies below its
transported upper endpoint,

    v<F_w(H)=rho H+(1-rho)y_0<H.

The incoming residue at the last phase, followed by its outgoing
row, gives v the same incoming residue modulo m^h as p_0. Both
are in (0,H), with H<=m^h, so v=p_0.

Suppose now (p_last-beta_last)/u_last=p_0. The full literal
prefix sends p_0 to p_last, and the last edge sends it back to
p_0. Thus the whole affine word fixes p_0. It remains to justify
all intermediate integer vertices, not merely these two.

Let D=2^E-m^K, an odd integer coprime to m, and let C_i be the
integer literal carry for the full word starting at phase i,
including the offset c. Then y_i=C_i/D, and each C_i is odd:
its first term is c*m^(K-1), and every subsequent term is even.
The rotation identity is

    2^e_i C_(i+1)=m C_i+cD.

Since y_0=p_0 is an integer, D divides C_0. The identity and
gcd(D,2)=1 imply successively that D divides every C_i. Each
y_i is therefore an odd integer. The positive rational cycle
already supplies positivity, and 2^e_i y_(i+1)=m y_i+c with
odd y_(i+1) makes every stated valuation exact.

Conversely an actual positive odd integer cycle supplies candidates
in both intersections, and its literal prefix makes their
pullbacks equal. Uniqueness forces those candidates to be the
specified p_0,p_last. This proves both directions.

When both candidates exist, their last edge already closes, even
without equality of pullbacks. Writing Delta for their discrepancy
therefore gives the further exact identity

    Delta=(1-rho)(p_0-y_0)/rho.

Indeed F_w(p_0)-p_0=(1-rho)(y_0-p_0), while comparing the
prefix image of p_0 with p_last gives the same difference as
-rho*Delta. The comparison retains the exact fixed-point residual;
it supplies no independent estimate separating p_0 from y_0.

The proof retains the complete prefix in u_last and beta_last.
It does not derive global consistency from independent finite
residue summaries. Literal c>1 and m=5 controls are correctly
accepted by their corresponding formulas; c<0 is excluded from
the hypotheses rather than incorrectly ruled out by the conclusion.
