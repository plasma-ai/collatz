---
name: theory/models_computation/annular_gluing/L5721_prefix_tail_completion/_proof
title: "The exact free-tail optimum and a common rational completion"
desc: "Proof of the sharp observed-prefix envelope, its simultaneous attainment, and literal rational realizability from below."
tags: []
sources: []
created: 2026-10-27T09:49:39Z
updated: 2026-10-27T09:49:39Z
---

# The exact free-tail optimum and a common rational completion

**Verification record.** Author-recorded proof of L5721. Use the notation
and exact-word realization of
[[theory/models_computation/annular_gluing/L5720_exact_source_cells/_index|L5720]].

## Sharp record bound

Fix \(1\le t\le\ell\), a positive valuation prefix, and integers
\(K_0\ge0,K_t\ge A_t\). Define

\[
\begin{aligned}
M_0&=\max\{w_s:0\le s\le\ell,\ A_s\le K_0\},\\
M_t&=\max\{w_s:t\le s\le\ell,\ A_s\le K_t\},\\
F_t&=\begin{cases}
\max(M_t,w_\ell+9(K_t-A_\ell)),&A_\ell\le K_t,\\
M_t,&A_\ell>K_t,
\end{cases}\\
E_{\ell,t}&=\min\bigl(9\max(0,K_t-K_0),F_t-M_0\bigr).
\end{aligned}                                                       \tag{1}
\]

Each new letter gains \(19-10a\le9a\). Thus a continuation has
\(\mu_t\le F_t\) and \(\mu_0\ge M_0\). For completeness, the other
bound in (1) follows directly from nesting. If \(K_t\le K_0\), the later
window is contained in the original one. Otherwise a later endpoint
\(s>j_0\) satisfies, writing \(r=s-j_0\) and \(D=A_s-A_{j_0}\),

\[
D\ge r+(K_0-A_{j_0}),\qquad
w_s-w_{j_0}=19r-10D\le9(A_s-K_0).
\]

The first inequality uses the initial jump past integer address \(K_0\).
Endpoints before that jump are already bounded by \(\mu_0\). Hence
\(\mu_t-\mu_0\le9(K_t-K_0)\), proving the upper bound (1).

It is attained over unrestricted finite valuation tails. If both horizons
are open and \(K_t>K_0\), append ones through \(K_t\); with
\(B_0=w_\ell+9(K_0-A_\ell)\), the difference is

\[
\max(M_t,B_0+9(K_t-K_0))-\max(M_0,B_0)=E_{\ell,t},      \tag{2}
\]

because \(M_t\le M_0\). If \(K_t\le K_0\) and the later horizon is
open, append ones through \(K_t\) and then one jump beyond \(K_0\).
This realizes \(F_t-\max(M_0,F_t)=\min(0,F_t-M_0)\).
If only the later horizon is open, ones maximize it while the original
maximum is fixed. If only the original horizon is open, jump beyond it;
both recorded maxima remain fixed. If both are closed, their difference
is already exact. Finish with a jump past any remaining endpoint. These
cases prove sharpness, including horizons that end between known addresses.

For an actual source prefix, the strict test

\[
b_t(m)^{10}2^{E_{\ell,t}}<m^{10}2^{19t}                \tag{3}
\]

therefore certifies rank descent for every continuation at these fixed
prefix values. To use it for P16 one must also retain \(A_t\le K_1\),
so \(t\) is an allowed candidate. This is a sufficient test, not a
uniform supply theorem.

## Simultaneous completion while the original horizon is open

Now let the prefix be actual at a positive odd integer \(m>1\), with
\(n_s\ge3\) for \(0\le s\le\ell\), \(A_\ell\le K_0=H_{16}(m)\),
and no observed test (3) strict. For every observed \(t>0\),

\[
\frac{b_t(m)}m=\prod_{s<t}\left(3+\frac1{n_s}\right)
\le(10/3)^t<2^{19t/10}.
\]

If \(K_t\le K_0\), (1) would have \(E_{\ell,t}\le0\) and (3) would
hold. Thus every observed \(K_t>K_0\), including \(K_1\). In particular
all observed times will be allowed. Append ones. Formula (2) now holds
for **all** observed \(t\) at once: one common tail attains their upper
bounds. All observed comparisons at the formal real source \(m\) fail.

After \(\ell\), the all-ones affine states satisfy
\(n_{s+1}>3n_s/2\). Their \(H_{16}\) increases by at least 9 per step,
and their \(K\) increases by at least 10. Every later window lies wholly
in the increasing-\(w\) tail, so
\(\lambda(n_s)=9H_{16}(n_s)\). Its rank strictly increases. The allowed
endpoint is \(T=\ell+K_1-A_\ell\). Extend the tail until
\(A_L>\max_{0\le t\le T}K_t\), closing all supporting horizons.

## One literal rational orbit

For this finite word take its least odd residue \(r\) modulo
\(M=2^{A_L+1}\). Let \(D=M2^B+1\), choose \(0<\delta\le M\) with
\(\delta\equiv m-r\pmod M\), and put

\[
q=m-\frac{\delta}{D}.                                 \tag{4}
\]

For sufficiently large \(B\), the numerator is positive and odd, as is
the denominator. Since \(D\equiv1\pmod M\), (4) has precisely the
chosen valuation word. Reduction of the fraction only removes an odd
common factor, so exact valuations are unchanged. Also \(q\to m\) from
below. All observed \(n_s\) are odd integers at least 3, so none has
\(n_s^{16}\) equal to a power of 2. The observed horizons, \(K_0,K_1\)
included, are locally constant on both sides of \(m\).

Consequently (2) still describes every observed comparison for all large
\(B\). For \(t>0\), the positive literal carry \(C_t\) makes
\(P_t+C_t/q\) strictly greater than \(P_t+C_t/m\). Every observed weak
failure becomes strict, including equality cases. Along the later
all-ones tail, rank still strictly increases by the preceding argument.
One does not need all later horizon floors to remain identical at \(m\)
and \(q\): their actual growth along this single rational orbit is enough.
The finite closure remains complete since the formal states decrease
slightly when \(q<m\). Thus all allowed P16 comparisons strictly fail.

## Integrality and controls

The rational continuation is not the actual continuation of \(m\).
Indeed \(h\) consecutive valuation ones at a positive integer \(n\)
force \(2^{h+1}\mid n+1\), hence \(n+1\ge2^{h+1}\). The long rational
tails in the finite examples violate this height condition. For native
\(dn+b\), the analogous form is \((d-2)n+b\), with a separate zero case.

The envelope alone holds for both control maps and does not exclude their
minimum-rank cycles. The simultaneous-completion proof uses both
\(C_t>0\), absent for \(3n-1\), and the drift
\(10\log_2(10/3)<19\), which does not extend to \(5n+1\). It asserts no
integer exclusion in any map.
