---
name: theory/models_computation/annular_gluing/L9291_stopped_core_payment/_proof
title: "Stopped certificates with complete core liabilities"
desc: "Endpoint maxima and exact carried finite tails give stopped solvency certificates; renewed availability is not assumed."
tags: []
sources: []
created: 2026-10-28T05:27:32Z
updated: 2026-10-28T05:27:32Z
---

# Stopped certificates with complete core liabilities

***

At an actual time t on one positive odd original m, write q=n_t,
x=2^A_t/3^t, S=xq and j(n)=floor(log2 n). Let H be the current
integer reserve. Its further value at local time s is
H-s-8(j(n_(t+s))-j(q)). Choose odd 3<=r<=q and integer L>=1.
Stop after L steps or at the first value below r, whichever occurs first.

Define

\[
\begin{aligned}
K_L&=S(1+1/(3r))^L,\\
u_L&=\left\lfloor\frac{3^L(q+1)-2^L}{2^L}\right\rfloor,\\
Z_r&=\{1\}\cup\{2^h+1:h\ge1,\ 2^h+1<r\},\\
C_L&=L+8(j(u_L)-j(q))+K_L(1+1/r),\\
X_L&=L-8j(q)+\max_{z\in Z_r}\{8j(z)+K_L(1+1/z)\}.
\end{aligned}
\]

## Stopped-minimum certificate

Every state preceding the stopping time is at least r. The mass update
S_next=S(1+1/(3n)) consequently gives S_(t+s)<=K_L, including the
crossing endpoint. Iterating n_next<=(3n+1)/2 gives n_(t+s)<=u_L.
If the endpoint is still at least r, x_(t+s)<=K_L/r; the total local
cost is therefore at most C_L. If it is z<r, that cost is at most

\[
L+8(j(z)-j(q))+K_L(1+1/z).
\]

Within an annulus j is constant and 1+1/z decreases. The smallest odd
integer of each annulus is exactly a member of Z_r. Hence X_L bounds
every possible smaller endpoint, including 1. It follows that
H>=max(C_L,X_L) pays every stopped prefix. The integral realization
is then provided by
[[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|L9283's center and liability construction]].

This comparison is exact over integers. With
N=2^A_t*q*(3r+1)^L and D=3^t*(3r)^L, it becomes

\[
[H-L-8(j(u_L)-j(q))]Dr\ge N(r+1),
\]

and, for every z in Z_r,

\[
[H-L-8(j(z)-j(q))]Dz\ge N(z+1).
\]

The maximum reserves alternatives; it does not charge all hypothetical
endpoints on the actual path.

## Carried finite-core tails

For each odd 1<=z<=63, exact native iteration gives a finite tail to 1.
For its local ratios zeta_s define

\[
E_z(\lambda)=\max_s\{s+8j(n'_s)+\lambda\zeta_s(n'_s+1)\}.
\]

The retained check reconstructs all 32 tails and 403 rows. Each row
has constant coefficient at most 256 and lambda coefficient at most
3z, so for every lambda>=0,

\[
E_z(\lambda)\le256+3\lambda z. \tag{1}
\]

At an original state q in this core, the exact full-tail requirement is
H+8j(q)>=E_q(x), because all later ratios equal x times the local
ratio. The scale is never reset to 1.

For q>63 choose r=q and keep C_L, K_L and Z_q. Define

\[
\begin{aligned}
X_L^{\mathrm{out}}&=L-8j(q)+
 \max_{z\in Z_q,\ z>63}\{8j(z)+K_L(1+1/z)\},\\
X_L^{\mathrm{core}}&=L-8j(q)+256+3K_L.
\end{aligned}
\]

Ignore an empty noncore maximum. If
H>=max(C_L,X_L^out,X_L^core), a crossing outside the core is paid
as above. At a crossing into the core, the inherited mass is at most
K_L; (1) pays its entire remaining tail. The extra integer comparison is

\[
[H-L+8j(q)-256]D\ge3N.
\]

## Initial window and a sufficient local margin

For every odd m>63 set H=10m and L=floor(7m/5). The elementary
exponential estimate in
[[theory/models_computation/annular_gluing/L9284_paid_prefix_families/_index|L9284's linear-window proof]]
gives K_L<8m/5 and the censored bound C_L<=(243/25)m+8<=10m.
The same height estimate applies to u_L, which is obtained by always
taking the largest one-step value. A noncore crossing costs at most
7m/5+16m/5=23m/5. A core crossing with its full tail costs at most

\[
(31/5)m+256-8j(m)\le(31/5)m+208\le10m
\]

for m>=65. This proves the stated initial tail-inclusive certificate;
it does not force descent within that window.

For later q>63, the local inequality H>=3S+257+x suffices for L=1.
Indeed K_1=S+x/3. Its core term is 257-8j(q)+3S+x. Since q>=65,
the censored term is at most 9+S*(196/195)*(66/65), and the noncore
term is at most 1+S*(196/195)*(66/65). Both are below the proposed
margin. Supplying that margin on all actual later states is open.

## Failure points of renewal

On 3 to 5 to 1 with original H_0=14, the first L=1 certificate costs
121/9<14. At 5 the carried H is 5 and the next censored cost is
199/15>5. Yet the actual whole path needs only H_0=13. One exact native
step from 5 to 1 repairs the envelope's false negative. Similarly the
tail-inclusive certificate at 65 fails for H_0=120, although this is
enough for its full actual orbit; transporting the exact next value 49
repairs it. Thus successful funding does not imply automatic certificate
renewal. The unknown supplier remains stated in the
[[research/models_computation/annular_gluing/coupled_payment/stopped_payment|continuation analysis]].
