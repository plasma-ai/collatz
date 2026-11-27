---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/filtered_repetitions
desc: "Exact filtered recurrence bills, corrected centered digits and formal-code coverage limits retain the actual integer-source gap."
tags: []
sources: []
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T10:15:00Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/filtered_repetitions

***

All statements below are author-recorded, with the source qualification
explicit where a published ingredient is mentioned. They concern the
native 9/8 grammar; none proves E_9.

## Formal errors and actual nearest integers

Write r=9/8, alpha=log2 r, and kappa=3/alpha. For a binary code e, define

    z_n = sum_(j>=0) e_(n+j) 8^j/9^(j+1),
    delta_n = (z_(n+1)-e_n)/9 = z_(n+1)-z_n.

If e is not eventually constant, 0<z_n<1 and

    |delta_n|<1/9,
    8 delta_(n+1)=9 delta_n-(e_(n+1)-e_n),
    e_n=[delta_n<0].

Conversely suppose a real sequence obeys the strict band and
8delta_(n+1)=9delta_n-D_n with integer D_n. The band gives
D_n in {-1,0,1}. D=1 forces delta_n>0 and delta_(n+1)<0;
D=-1 forces the opposite; D=0 preserves sign. A zero error propagates
both ways and gives the all-zero error sequence. Otherwise
D_n=e_(n+1)-e_n for e_n=[delta_n<0]. Iterating the expanding recursion
backward and using boundedness gives its unique tail expansion, hence
the displayed z representation. An eventually constant nonconstant code
would force a boundary error of magnitude 1/9 at its last transition,
so it is absent from the strict band. Constant codes both give zero errors.

The evidence checks all 510 periodic words of lengths 1..8, including
both constants, with rational arithmetic.

**Scope.** Arbitrary formal errors satisfying these local
relations do not give an actual geometric progression with integer nearest
parts. For a positive integer native path, theta=g+z_0 gives

    g_n+z_n=theta r^n,
    K_n=(g_n+e_n)/8 in Z,
    delta_n=(theta/8)r^n-K_n.

L11856's actual-band equivalence therefore remains a live exact interface.
This formal band step imposes no extra symbolic restriction; it does not
prohibit global approximation methods using the actual integer nearest parts.

## Repetitions and their endpoints

Equal native length-m factors at u<v imply g_v=g_u mod8^m. Positive
native sources strictly increase, so g_v-g_u>=8^m and

    8^m < g_v < (g+1)r^v.

Thus the length-m windows at starts

    0<=v<=kappa*m-log_r(g+1)

are distinct. For a finite path they must also satisfy v+m<=its length.
For an infinite positive path this yields

    p_e(m)>=floor(kappa*m-log_r(g+1))+1.

If p_e(m)<=K*m for arbitrarily large m with K<kappa, pigeonhole gives
a repeated factor with v<=K*m, contradicting the inequality above.
These inequalities keep both the finite endpoint and the original source.

For an integer filter c=(c_0,...,c_d) with c(r)!=0, put

    A_n=sum_j c_j g_(n+j),
    s_n=sum_j c_j e_(n+j),
    C_n=sum_j c_j z_(n+j),
    u_i=(1/9) sum_(j<=min(i,d)) c_j (8/9)^(i-j),
    U_c=sum_i |u_i| = sum_(i<d)|u_i|+9|u_d|.

Then A_n=theta*c(r)*r^n-C_n, |C_n|<=U_c, and
8A_(n+1)-9A_n=s_n. Equal s-factors of length m give exactly

    8^m(A_(v+m)-A_(u+m))=9^m(A_v-A_u),
    8^m divides A_v-A_u.

The finite calculation needs all states through v+m+d. There is no
permission to use an unavailable endpoint.

For a fixed filter on an infinite positive path, A_n is eventually
strictly monotone: its exponentially growing main term eventually
dominates the bounded difference C_(n+1)-C_n. Even when u is early,
large m puts both terminal positions u+m,v+m in that monotone range;
the identity then forces A_v-A_u!=0. Consequently a fixed filter with
unbounded exponents 3m-alpha*v excludes the positive source, including
repetitions whose initial starts precede the monotone range.


The finite and changing-filter root exception is explicit in [[theory/models_computation/L11858_paid_native_filter_certificate/_index|L11858]].

## Centered digits

Suppose C_n mod1 eventually lies in a closed torus arc [a,a+1/9].
Let b_n=floor(C_n-a), and put

    X_n=A_n+b_n=floor(theta*c(r)*r^n-a).

The centered digit word in the
[[../library/dubickas_2009_powers_small_interval/_index|published small-interval argument]]
is

    t_n=8X_(n+1)-9X_n
       =s_n+8b_(n+1)-9b_n.

It need not be s_n. Any use of that argument (Theorem 3, used in the
proof of Theorem 1) must apply to this centered word. The present page
retains the exact change of digits and consumes no stronger source
standing than the library card records.

**Countertest to the raw-digit assertion.** For the formal alternating
code 01 and c=(10,-8), the two z values are 8/17 and 9/17. Therefore

    C=(8/17,26/17), C mod1=(8/17,9/17),
    s=(-8,10), b=(0,1), t=(0,1).

The arc has width 1/17<1/9 but the raw letters are not consecutive.
One actual positive source, 132458812569720, realizes the 16-symbol
alternating prefix and its raw filtered digits. This refutes the
purported local deduction about s. It is not an infinite actual
small-interval progression and gives no counterexample to the published theorem.


The uniform filtered-tail obstruction is [[theory/models_computation/L11864_uniform_filtered_arc_obstruction/_index|L11864]].

## Fixed-filter limitations

Fix a nonzero integer polynomial c.
Trim trailing zero coefficients so c_d!=0. Conditional on all input
symbols before v+d, each equation

    s_(u+j)=s_(v+j), j=0,...,m-1,

determines at most one next bit e_(v+j+d); all other symbols in it
have already been exposed. If that value is not an allowed bit, the
event has probability zero.

For fair independent bits the probability is at most 2^(-m). For the
Parry measure of no-000, use the three states recording a final zero-run
of length 0,1,2. If lambda is the positive root of
lambda^3=lambda^2+lambda+1, a positive right eigenvector h gives
transition probabilities h_next/(lambda*h_current). The probability of
any prescribed allowed continuation of length m is at most
(max h/min h)*lambda^(-m), by telescoping. This holds even for overlapping
filtered windows because the next input bit is still determined in order.

Summing over v<=kappa*m and the O(m^2) pairs proves bounded filtered repetition bills
almost surely. The collection of finite integer filters is countable,
so this is simultaneous for every fixed filter. It is a statement about
formal-code measures, not the countable family of ordinary integer tapes.

The corrected centered-band certificates also fail on a full-measure
no-000 class: almost every Parry tape visits every allowed finite word;
its tails are dense in the subshift. The continuous filtered tail image
then has the full four-point obstruction of L11864. Countably many
filters may again be handled simultaneously.

Two limitations matter. First, this covers the stated run, repetition,
fixed-filter and uniform-band certificates; it is not a theorem about
every possible window certificate. Second, finite bills for each fixed
c do not bound a sequence of changing filters after its scale, tail norm,
and possible zero difference are paid. That is the repair in L11858.
The strict extension beyond ordinary repetition is proved in [[theory/models_computation/L11866_filtered_repetition_strict_extension/_index|L11866]].
