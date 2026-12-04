---
name: theory/models_computation/L9658_signed_cut_transfer/_proof
desc: "Exact cut recurrences, positive weights, jump bounds, winding costs and their failure to force a norm."
tags: []
sources: []
created: 2026-10-28T17:15:00Z
updated: 2026-10-28T17:15:00Z
---

# theory/models_computation/L9658_signed_cut_transfer/_proof

***

## Actual paths and the cut recurrence

Let 2^e_i x_(i+1)=3x_i+1 be one complete positive rational source,
K its word length, A its weight, and D=2^A-3^K>0. Indices are cyclic.
For each anchor a, use the unique forward path of length d<K to rotation
i. It gives x_i=alpha_(a,i)x_a+beta_(a,i), where
alpha_(a,i)=3^d/2^E and beta_(a,i)>=0 are dyadic rationals. Thus
F=sum u_i x_i+c_0 has an exact expression F=h_a x_a+c_a. Here c_0 is
the original affine constant, before transferring the rotations.

This also treats any literal quotient combination: replace
q_s=(x_s+1)/2^k_s by its dyadic rotation and constant terms. A power of
two L clears the resulting expression to LF=H x_a+C with integers H,C.
At any edge h, the literal unit u=-3 E_h+2^e_h E_(h+1) has image one.
Writing m=min e_i and choosing an edge with e_h=m, replacing C by C u
gives mass at most |H|+(3+2^m)|C|, height at most
|H|+max(3,2^m)|C| and support at most three. At an exponent-one edge
these become |H|+5|C| and |H|+3|C|.
This substitution can increase the crude positive coordinate sum: the
affine estimate uses |C|, not the crude size of C u.

Put lambda=3^K/2^A and epsilon=1-lambda. Moving the cut once gives

    h_(a+1)=(2^e_a/3)(h_a-epsilon u_a).

The coefficient of x_a is the only term whose path crosses the entire
word; its multiplier changes by lambda. All other paths lose their first
edge, giving the formula. With z_a=h_a x_a and
r_a=3x_a/(3x_a+1), actual source recurrence gives

    r_a z_(a+1)=z_a-epsilon u_a x_a.

Every r_a lies in (0,1), and product r_a=lambda by telescoping. Define
w_a=1-r_(a-1)>0 and W=sum w_a. Summing the jump identity proves

    sum w_a z_a=epsilon(F-c_0),
    sum w_a c_a=(W-epsilon)F+epsilon c_0.

The elementary inequality 1-product r_a<=sum(1-r_a) gives epsilon<=W.
In particular, for c_0=0 the weighted mean of the z_a is
(epsilon/W)F and lies between zero and F. This conclusion does not
automatically extend to an arbitrary affine constant.

## Signed jump bound

Assume c_0=0, and write S_a=|z_a|+|F-z_a| and
T=max(0,max_a sign(F)u_a x_a). Replacing all coefficients by their
negatives reduces to F>0. If some z_a lies in [0,F], its cost is F.
Otherwise each z_a is either below zero or above F. The positive
weighted mean lies in [0,F], so both kinds occur. There is a cyclic
edge from z_a>F to z_(a+1)<0. At that edge the jump identity implies

    z_a<epsilon u_a x_a<=epsilon T,
    S_a=2z_a-F<2 epsilon T-F.

Therefore

    min S_a<=max(|F|,2 epsilon T-|F|).

If no coherent cut exists, the inequality on the second branch is
strict. Hence epsilon T<=|F| forces a coherent cut. More generally,
if M>0, |F|<M and 2 epsilon T-|F|<=M, some cut has S_a<M.
For a literal source form take M=2^v_2(F)3^v_3(F); the last conclusion
is a crude norm certificate after dyadic clearing. Its hypotheses still
include the small norm |F|/M<1.

## Counterexample to the mean-to-cut inference

The primitive word (1,1,2,2,2) has D=13, original rotation numerators

    (283,431,653,493,373).

Its rotations exceed five and 4A<7K. The odd-sum form
F=-166x_0+109x_1=1/13 has cut values z_a, in order,

    -1415/26, 109043/832, -88155/1664, -22185/416, -5595/104.

None lies in [0,1/13], and the minimum S_a is 88219/832>1.
Thus the interior weighted mean forces neither coherence nor a cheap
single cut, even after a small norm has been supplied.

The exact zero relation 431x_0-283x_1=0 preserves F in the family

    F=(-166+431t)x_0+(109-283t)x_1,  t integer.

Every coefficient sum stays odd. The slopes of the five cut values in t
are respectively

    283/2, -43531/128, 17631/128, 4437/32, 1119/8.

All are nonzero, so all five costs tend to infinity as |t| tends to
infinity. Multiplication by any fixed power of lambda preserves these
nonzero slopes. Consequently every fixed finite collection of cut and
winding choices can have arbitrarily large costs on the same source
and same image F. This obstructs a bound independent of the input
representation; it does not obstruct a source-dependent choice after
reducing by zero relations.

Such a reduction helps but does not ensure a cheap first cut. Here
q_0=37/13 and

    F=x_3+2q_0-2x_0=1/13.

This odd vector has mass five and height two. Its best cut cost is
3623/3328>1. After one complete winding the best cost is
877061/851968>1; after two it is 212273855/218103808<1. The exact affine
identities at anchor one are

    512 F=9x_1-259,
    2^25 F=531441x_1-15038203.

Replacing the constant in the latter by the unit gives
45114609x_0-29544965x_1=2^25/13, with mass 74659574, height 45114609
and support two. This is a norm certificate, not yet a small real
residual. A direct even literal residual on this source is
-x_0+2x_1-x_3-2q_0=12/13, of mass six, height two and support four.

## Full-cycle winding, with explicit cost

Suppose LF=H x_a+C, with L a positive power of two, H,C integers and
F a nonzero literal source form. Write P=3^K, Q=2^A, R=rho_a=D x_a,
and G_n=(Q^n-P^n)/(Q-P), including G_0=0. The complete return is
Qx_a=Px_a+R, so

    L Q^n F=H_n x_a+C_n,
    H_n=H P^n,
    C_n=C Q^n+H R G_n.

All coefficients are integers. With M=2^v_2(F)3^v_3(F), the normalized
affine crude ratio is

    (|H|lambda^n x_a+|LF-H lambda^n x_a|)/(L M).

The function |z|+|f-z| decreases as z moves toward zero along a fixed
ray. Thus these ratios decrease to |F|/M. They become strictly smaller
than one whenever sigma(F)=|F|/M<1. An explicit sufficient condition is

    2|H|x_a lambda^n<L(M-|F|).

For an integer-only choice put b=ceil(Q/(Q-P)), choose j>=1 with
2^j>2|H|x_a/[L(M-|F|)], and take n=bj. Bernoulli's inequality gives
(Q/P)^b>=1+b(Q-P)/P>2, so lambda^b<1/2 and this n suffices.

Using the unit at an edge of minimum exponent m, the integer representation has

    mass <= |H|P^n+(3+2^m)(|C|Q^n+|H|R G_n),
    height <= |H|P^n+max(3,2^m)(|C|Q^n+|H|R G_n),
    support <=3.

In particular, if m=1 these are

    mass <= |H|P^n+5(|C|Q^n+|H|R G_n),
    height <= |H|P^n+3(|C|Q^n+|H|R G_n),
    support <=3.

These costs apply to the literal representation of LQ^nF. Its norm is
the norm of F, since LQ^n is a power of two. The affine crude bound
need not survive the unit substitution as a literal crude bound;
the exact norm and the explicit coefficient costs do survive.

## Controls and the remaining link

All four native integral controls have every nonzero native norm at
least one, as do terminal repetitions. Positive 5x+1 controls also
have the positive-weight and contracting identities with 3 replaced by
5, but their limiting norms are at least one. Positive 3x-1 cycles have
3^K>2^A, so the contraction hypothesis is absent. The exact algebraic
return identities remain valid with the signed additive term.

Winding consumes M-|F|>0. On an ordinary integral source that quantity
is never positive for a nonzero literal form. The construction therefore
transports a supplied certificate; it supplies no new ordinary-source
noncollision theorem.
