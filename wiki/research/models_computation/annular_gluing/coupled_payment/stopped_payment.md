---
name: research/models_computation/annular_gluing/coupled_payment/stopped_payment
title: "Stopped payment, carried tails and the renewal gap"
desc: "Exact minimality within the net-reserve class, endpoint-safe certificates, finite-core liabilities and the unpaid repeated-renewal margin."
tags: []
sources: []
created: 2026-10-28T05:27:32Z
updated: 2026-10-28T05:27:32Z
---

# Stopped payment, carried tails and the renewal gap

***

Keep one positive odd original m, x_t=2^A_t/3^t, S_t=x_t*n_t,
j(n)=floor(log2 n), and G_t=t+8(j(n_t)-j(m)). The
[[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|integral net-reserve consumer]]
requires integer H_t>=S_t+x_t with H_t-H_(t+1)>=1+8*Delta j.
The representation does not itself supply H.

## Minimality has a precise domain

For a fixed finite horizon h, the least integer initial V_0=8j(m)+H_0
within that reserve class is

\[
\left\lceil\max_{s\le h}\{s+8j(n_s)+S_s+x_s\}\right\rceil.
\]

Necessity follows from V_s<=V_0-s and solvency; sufficiency follows
by setting H_s=V_0-s-8j(n_s) and applying L9283. For m=9 the real
maximum is 137/3 and its integer ceiling is 46; for m=19 they are
169/3 and 57. The formula is not the minimum for every signed-debit
consumer. On 3 to 5 to 1, the finite-chart beta values are 7,6,0 and
the signed debits are 0,-5, so zero additional reserve pays them. Their
initial beta is 7, whereas this stronger net-reserve class requires V_0=21.
Completed chart payment does not impose its extra mass and height bounds.

For q's own local orbit define the terminal-inclusive extended envelope

\[
E_q(\lambda)=\sup_{0\le s\le T(q)}
 \{s+8j(n'_s)+\lambda x'_s(n'_s+1)\}.
\]

Here T(q) is the first hit of 1 or infinity, and E_1(lambda)=2lambda.
For q>1, a=v2(3q+1), z=(3q+1)/2^a, the exact recursion is

\[
E_q(\lambda)=\max\{8j(q)+\lambda(q+1),
                       1+E_z(\lambda2^a/3)\}.
\]

Omitting the terminal singleton is false: for m=25 the nonterminal
maximum is 580/9, but the full maximum is 146381/2187 at time 7.
On a fixed original finite E_m(1) is equivalent to termination, because
the summands dominate s. This equivalence does not rule out an arithmetic
construction of a bound. It does not make every possible reserve inert.

## From censored certificates to complete endpoint liabilities

At an actual prefix (t,q,A), choose odd 3<=r<=q and horizon L. The
censored estimate is

\[
H\ge L+8(j(u_L)-j(q))+S(1+1/r)(1+1/(3r))^L,
\quad
u_L=\left\lfloor\frac{3^L(q+1)-2^L}{2^L}\right\rfloor.
\]

This only covers endpoints still at least r. At m=85,L=1 it costs
24311/255<96, but the actual step 85 to 1 costs 371/3>96. A first
smaller endpoint needs its own term.
[[theory/models_computation/annular_gluing/L9291_stopped_core_payment/_index|L9291]]
adds the exact annular maximum over smaller odd endpoints (MC) and then
prepays every possible complete core tail below 64 (MCT). It retains the
actual source scale instead of repurchasing a nominal bank.

The core consists of 32 odd sources and 403 exact prefix rows. Its
envelopes satisfy E_q(lambda)<=256+3lambda*q for all lambda>=0. Their
terminal lines have strictly greatest slope and dominate at lambda>=5;
this last fact is a finite coefficient observation, not needed by MCT.
At the problematic original first descent 63 to 61, t=34,
x=18014398509481984/16677181699666569 and H=596. The exact remaining
H requirement is

\[
448456380003041482367/4052555153018976267<596,
\]

attained at the five-step terminal endpoint. Thus the carried tail is
paid although the nominal reset comparison 670>=684 is false.

The initial stopped window also includes a first smaller value if it
appears by floor(7m/5). For m>=41 the preceding states give S<=8m/5;
at a smaller endpoint x<=S and j(n)<=j(m), so its cost is at most
23m/5. The finitely many odd 3<=m<41 can be checked directly.
For every odd m>63 the stronger MCT window pays the whole core tail
when the first crossing enters it. None of these bounds forces a
crossing within the window.

## Exact renewal failure and the remaining supplier

MC is sufficient, not necessary. On 3 to 5 to 1, original H_0=14 pays
the first L=1 certificate of 121/9. At 5 the original residual is 5,
below the next censored bound 199/15, although H_0=13 pays the entire
actual path. Inspecting the one exact branch 5 to 1 repairs this false
negative. MCT likewise fails at original 65 with H_0=120, its exact
whole-orbit minimum; the next actual state 49 and its exact core tail
repair it. Repeating exact next-step tests without proving their funding
does not supply an infinite continuation theorem.

For q>63 a sufficient one-step MCT margin is
H>=3S+257+x. Under H=10m-G this is the unproved inequality

\[
G_t+3S_t+x_t+257\le10m. \tag{M}
\]

Its exact integer form is
[10m-t-8(j(q)-j(m))-257]3^t >= (3q+1)2^A_t.
It passes 31629 pre-core prefixes of all 2016 odd originals 65<=m<4096.
For W=H-3S-x-257, however,

\[
W_{t+1}-W_t=-(1+8\Delta j)-x_{t+1}.
\]

Over a return to the same annulus it loses duration plus a positive
weighted mass sum. Nonnegative drift supplies no induction. The exact
open input is a lower bound on the carried slack, or another payment for
every interval where this sufficient margin fails.

The finite policy chooses the largest affordable
L<=min(512,floor(7q/5)) before inspecting future values, then stops at
the first smaller endpoint. On 34 fixture entries (33 distinct originals)
MC uses 1379 certificates, and MCT uses 1276 before the complete core
tail. All intermediate actual solvency inequalities pass. The entries
include 27,41,63, the large original witnesses, 24 renewed bursts and
four retained 112 residues. These tests do not prove availability on
other originals. Native control cycles exhaust finite banks; nonzero
affine defect is not unit income.

## Repeated words and novelty

For an+b with odd a,b, a valuation word of total A specifies one odd
source residue modulo 2^(A+1). If p follows w^k, k>=2, and p' after
one copy differs from p, then

\[
2^{(k-1)A+1}\mid p'-p.
\]

If both lie in the same annulus j=J, this gives (k-1)A<=J-2 and
k*length(w)<=2J-4. This bounds one episode's duration. It does not
pay its beta difference, bound the number of episodes, or bound the
visited annuli. Exact cycles p=p' are explicitly excluded, so this
argument is consistent with the native controls.

The [[research/models_computation/annular_gluing/coupled_payment/return_interactions|quadratic and cubic interactions]]
provide a different tested repair: the former pays a restricted class
of successive episodes, while the latter names an open original-dependent
supplier with a complete finite-excursion consumer.
