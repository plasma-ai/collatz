---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/changing_heads/all_cuts
desc: Every matched odd count must be retained to enumerate all smaller-source candidates.
tags: []
sources: []
created: 2026-10-27T23:03:38Z
updated: 2026-10-27T23:03:38Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/changing_heads/all_cuts

***

Let w be a literal original word of length t, with s odd letters,
and let Y_p=T^p(n)+1 at a cut p. Reverse the suffix w[p:] and
match each original odd by one inverse odd, retaining every padding
choice and dyadic offset under
[[theory/g1_tower/L3904_equal_odd_bank_prefix_transport/_index|L3904's transport]].
If the matched inverse head has source B=2^j Y_p+b, and the
prefix w[:p] has s_p odds, its price relative to the original n is

```text
lambda=2^(j-p)*3^s_p.
```

Stopping at every matching cut includes every head with S<=s that
starts with an odd letter. A head starting with evens has a smaller
positive odd-starting suffix source, so deleting those initial evens
preserves any counterexample to a no-smaller-source claim. The all-even
case is the endpoint or one of its larger doublings and is checked
separately. Heads with S>s are covered by a full equal-odd bank followed
by arbitrary mixed inverse excess. Cutting only after s odds omits the
S<s heads; it is not a complete parameterization of all sources.

For price at most C>0 and at most K excess odds, every relevant full
bank satisfies 2^j<=C*(3/2)^K. One may thus take
J=floor(log_2(C*(3/2)^K)) and retain an intermediate state whenever
j minus the number of unprocessed original evens is at most J.
The cap is complete for early cuts too: their price at most C gives
j<=log_2(C)+p-s_p*log_2(3)<=log_2(C)+e_p, where e_p counts
those unprocessed evens. An arbitrary smaller bank cap can omit heads.

For a counterexample to the omitted-head reduction, put

```text
w=1^D 0^9 1^E 00,
v=1^(D-2) 000111010000 1^(E-3) 01,   D>=2, E>=3,
W=1110 w.
```

The quarter-donor identity F_v(Y/4)=F_w(Y) gives
F_v((27Y+8)/64)=F_W(Y). Hence every literal W source has
u=(27n-29)/64, price 27/64, and three fewer odd steps.
The complete binary cylinder supplies integrality; no ternary guard
is needed. At D=E=12, n=100426592103 and u=42367468543 meet
at 1393005310445 with clocks 39 and 33. Guarded negative-bank
heads on this same cylinder are valid, but are unnecessary for descent.

Two such guarded alternatives are useful checks of the full offset.
For the same w,v,W above, the equal-odd bank words
a=1101000 v and a'=100101000 v give respectively
F_a(2Y-4)=F_W(Y) and F_a'(8Y-18)=F_W(Y). Prepending 11 to a
gives u=(8n-17)/9 under n=1 mod9. Prepending 1^7 0 to a'
gives u=(2048n-4875)/2187 under 16n=21 mod2187. The latter
guard forces 3|n and retains the nonzero mixed carry. At D=E=12,
their full ordinary progressions are

```text
n=2849205661543+4947802324992*R,
u=2532627254703+4398046511104*R,       T^42(u)=T^39(n);
n=357991461433191+1202315964973056*R,
u=335238460455039+1125899906842624*R, T^50(u)=T^39(n), R>=0.
```

The affine identities and binary cylinder prove these progressions;
their existence does not imply that any particular fixed source is in
either guard. The fewer-odd head already contracts the whole W cylinder.

Likewise a run-exit half donor after prefix 1110 gives
u=(27n+3)/32, price 27/32, with three fewer odds. Literal examples
(n,u)=(2018761844960103,1703330306685087) and
(383019574083910503,323172765633299487) merge at clocks 12 and 7.
These invalidate an unrestricted no-paid-head reading of a search
limited to equal-odd banks and nonnegative excess.

The [[theory/g1_tower/L3911_mixed_head_strict_odd_excess_cylinder/_index|strict-excess cylinder]]
uses the full matching-cut partition. There the simpler fewer-odd
repair is unavailable, and a mixed excess-eleven head pays.
All these are finite ordinary cylinders; none supplies cofinal heads
for one hypothetical H1 source.
