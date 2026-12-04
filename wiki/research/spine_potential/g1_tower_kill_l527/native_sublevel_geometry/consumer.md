---
name: research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/consumer
desc: "A self-contained character-consumer derivation through integer Hankel determinants and ordinary-source escape."
tags: []
sources: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T14:02:30Z
---

# research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/consumer

***

Use the shortcut map T(x)=x/2 on even inputs and (3x+1)/2 on
odd inputs, starting from one positive ordinary integer n. Write v_t=x_t+1.
A head is time zero or the time immediately after an even input. At head
tau_b write v_(tau_b)=2^d_b m_b with m_b odd, and L_b=d_b+1. Put

    chi(q)=product_p z_p^v_p(q), w=s chi(3/2),
    Q_b=v_(tau_b)(2/3)^tau_b, c_b=w^tau_b chi(Q_b),
    R_(h_J)=sum_(b<J)c_b(1-w^L_b),
    M(P)=integral log(1+|P|^2), m(P)=integral log|P|,
    d(P)=integral log^-|P|.

All circles have normalized Haar measure. Every head, time power and
endpoint belongs to that unchanged source. The complete derivation and
integer-polynomial Jensen argument are in [[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/ledger|the analytic ledger]].

This is an author-recorded derivation of the full-character and fixed-even-selection
consumer interfaces associated with L3752 and L3758. Those identifiers
are context; no unproved consumer theorem is imported below. The
integer-Hardy argument is also the mechanism behind [[theory/g1_tower/L3710_depth_multiplier_criterion/_index|the depth-series consumer]],
but the present proof retains the entire prime character.

### Integer-Hardy quotient lemma

Let f_t be integer Laurent polynomials in finitely many of a countable
set of prime variables. Suppose time-Hardy h,g in the product-parameter
L2 space satisfy g=h f coefficientwise, and
L=integral log|h_0| is finite. For m by m matrices put

    H_b=(b_(i+j)), T_b=(b_(i-j) 1_(i>=j)),
    b_col=(b_0,...,b_(m-1))^T,
    D_m=T_h H_f T_h^T.

These are algebraic transposes. Finite convolution gives the exact identity

    D_m=H_g T_h^T-H_h T_g^T+h_col g_col^T.                    (23)

To see it, put alpha_ij=sum_(k<=i)h_k g_(i+j-k). In the full double
convolution h h f, the two excluded tails k>i and ell>j cannot occur
together. Thus D_ij=alpha_ij+alpha_ji-(hg)_(i+j). Splitting the last
sum at its h index i gives the (i,j) entry of (23). This is a finite
identity, requiring no bounded multiplication operator for h.

Let A_m(b)=integral ||H_b||_F^2. Its coefficient expansion has weights
m_m(r)<=m, with m_m(r)/m ->0 at each fixed r. Square summability and
dominated convergence imply A_m(b)/m ->0. Also
integral ||T_b||_F^2<=m||b||^2. The inequality
||AB||_*<=||A||_F||B||_F follows from singular-value duality and
Cauchy-Schwarz; the same bound holds for algebraic transposes, since
their singular values are unchanged. Applying it to (23) and then
Cauchy-Schwarz in the parameters gives

    delta_m=(1/m)integral ||D_m||_*
      <=||h|| sqrt(A_m(g)/m)+||g|| sqrt(A_m(h)/m)
                           +||h||||g||/m ->0.               (24)

On the other hand, triangular determinants give

    det D_m=h_0^(2m)P_m, P_m=det H_f.

If P_m is a nonzero integer Laurent polynomial, [[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/ledger|the analytic ledger]] proves
integral log|P_m|>=0. Each P_m has only finitely many variables even
when f uses countably many. Arithmetic-geometric mean for the singular
values, followed by concavity of log, yields

    2L+(1/m)integral log|P_m| <= log delta_m.                 (25)

The left side is at least 2L; (24) makes the right side tend to minus
infinity. Thus all sufficiently large leading Hankel determinants vanish
identically. The exact script checks (23) and its determinant identity
at sizes 1 through 5; the all-size argument is the finite convolution
proof above, not those checks.

Here is the algebraic recurrence step explicitly. Let r be the largest
positive size with nonzero leading determinant, over the fraction field
of the integer Laurent ring. Solve
f_(i+r)=sum_(j<r)q_j f_(i+j), 0<=i<r. If a first nonzero recurrence
residual occurs at index ell>=r, consider the leading Hankel matrix of
size ell+1. Simultaneously replace each original column C_j, j>=r, by
C_j-sum_(k<r)q_k C_(j-r+k). This is a unit triangular column operation.
The upper-right block is zero; the upper-left determinant is the nonzero
size-r determinant. The lower-right block is zero before its antidiagonal
and has the same nonzero residual on that antidiagonal. Its determinant
is nonzero, contradicting maximality of r. Therefore the recurrence holds
at every index and f is rational in time. If every positive leading
determinant vanished, a first nonzero coefficient f_ell would itself
produce a nonzero antidiagonal determinant of size ell+1. This covers
initial zero coefficients and the zero series as well.

### Bounded cofinal logarithmic mass gives the quotient

Let F_N=sum_(t<N)f_t s^t and suppose M(F_N)<=C on cofinal cuts.
For each parameter choose the time outer factor

    b_N(s,z)=exp[-(1/2)integral_(|u|=1)
                   (u+s)/(u-s) log(1+|F_N(u,z)|^2) du].

Its boundary modulus squared is (1+|F_N|^2)^(-1), and
(b_N)_0=exp[-(1/2)integral_s log(1+|F_N|^2)] lies in (0,1].
Consequently ||b_N||^2+||b_N F_N||^2=1. Weak compactness in the two
Hardy Hilbert spaces gives h,g with g=hF coefficientwise: at each fixed
index only finitely many fixed bounded parameter polynomials occur, so
the product equation passes to the weak limit.

The time-zero limits lie in [0,1]. The functional integral -log v on
this interval is weakly lower semicontinuous: use
-log v=sup_(alpha>0)(1+log alpha-alpha v), first with bounded positive
simple alpha and then increase the class. It follows that
integral -log h_0<=C/2. Thus h_0>0 almost everywhere and has finite
logarithmic mean. The proved quotient lemma applies and makes F rational.
No parameter analyticity or bidisk-origin normalization is asserted.

### Complete graph: the native graph cannot be rational on an escaping orbit

Use the general positive integer chart v=(a-2)x+c with a odd, c=+1 or
-1. A length-j native word with o odd steps has the exact composition

    2^j v_t=a^o v_(t-j)+c C_word,                            (26)

where C_word is a nonnegative integer and is positive if and only if
the word contains an even input. This follows by induction: odd steps
multiply the old numerator by a; even steps insert one nonzero toll
with a positive power-of-two/power-of-a coefficient. The sign is kept
in c, so there is no cancellation inside C_word.

If Z is rational, clear its recurrence denominators and cancel any
initial time power to obtain, eventually,

    sum_(j=0)^q P_j chi(v_(t-j))=0, P_0 nonzero,

with fixed finite Laurent polynomials P_j. Choose a nonzero monomial
of P_0. It must cancel a term from a past row; distinct monomials of
P_0 cannot cancel one another after multiplying by the same chi(v_t).
Thus for some 1<=j<=q the ratio v_t/v_(t-j) belongs to a fixed finite
set of positive rationals rho. An order-zero recurrence is impossible.

Take t immediately after an even step. Every lag word ending there
has C_word>0, so (26) and a candidate rho give

    (2^j rho-a^o)v_(t-j)=c C_word !=0.                       (27)

Each of the finitely many words and ratios either makes this impossible
or fixes one prior state. An unbounded deterministic positive integer
orbit repeats no state, hence escapes every finite set. Eventually none
of those fixed states occurs, contradicting the recurrence. There are
infinitely many even steps: an all-odd tail would make a^k v_t/2^k
integral for all k and hence force the fixed positive integer v_t to
be divisible by every power of two, impossible.

Thus bounded cofinal M(Z_N), and by (3) bounded cofinal M(R_N), forces
a bounded orbit. Conversely, a bounded deterministic integer orbit has
preperiod K and state period p. The multiplier 1-s^p leaves only the
initial and terminal coefficient bands, with complete energy at most
2+2K+2p. Since its logarithmic mean is zero, Jensen bounds M(Z_N) by
the logarithm of that energy on every cut. This proves the whole bounded
mass equivalence, with all terminal terms included.

### Even selection: fixed even selection and its boundary constraints

In the integer v chart every prime exponent of chi(v_t) is nonnegative.
For one such polynomial P in a prime disk,

    Laplacian log(1+|P|^2)=4|P'|^2/(1+|P|^2)^2>=0.

Its circular mean increases with radius. Shrinking z_2 to zero therefore
gives M(Z_N)>=M(G_N), where G retains exactly the rows with v_t odd,
equivalently x_t even. This is a disk projection in the integer chart,
not in a rational Laurent chart. Additional fixed prime selectors can
be projected in the same way. A growing selector is not justified.

More generally let I be any **fixed infinite subset** of even times and
put f_t=chi(v_t) on I, zero otherwise. The quotient lemma still applies,
including initial zeros. At late t in I, a recurrence term must cancel
a past nonzero row t-j, also even. This time the lag word in (26)
**starts** with an even input, so C_word>0 again, and (27) contradicts
escape. Thus bounded cofinal mass of this fixed selected graph also
forces boundedness. For all even times, divergence supplies infinitude.

This does not license applying the consumer to the changing prime core
C_J. Its mask depends on the cut and its rows need not be even times.
The legitimate route from core estimates to the consumer is (7).

Finally, if H_N=sum_(t<N,x_t even)s^t chi(v_t+c), direct subtraction
of the two branch equations gives the complete coupled identity

    R_N=chi(v_0)-s^N chi(v_N)+s chi(1/2)H_N-s chi(a/2)G_N.    (28)

The last H row cancels the actual terminal term when t=N-1 is even,
leaving the correct virtual endpoint. It may not simply be omitted.
For consecutive even times i<j, d=j-i-1 satisfies
2^(d+1)v_j=a^d(v_i+c), recovering the intervening head depth. For any
time-Hardy k, squared Cauchy-Schwarz in (28) gives

    ||(1-w)k||^2+||kR_N||^2
       <=12||k||^2+4||kG_N||^2+4||kH_N||^2.                 (29)

This retains all boundary norms but supplies no upper estimate for the
right side. For the selector of all even times, the boundedness equivalence
concerns the infinite source; it is not a matching-cut upper comparison
of Z and G. For an arbitrary fixed infinite subset of even times, only
the implication from bounded cofinal selected mass to a bounded orbit
is asserted. A bounded orbit need not make an arbitrary selected graph
rational or give that selected graph bounded cofinal mass.
