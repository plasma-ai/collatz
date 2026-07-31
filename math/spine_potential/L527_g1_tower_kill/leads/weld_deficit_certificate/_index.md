---
name: spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate
desc: |
  The complete finite suffix-record certificate for the two-post-tape
  weld demand (candidate proof), correcting the non-complete
  all-anchors-pd block grammar; the exact linear deficit demand on that
  special subgrammar; the Mersenne-tail cost obstruction; and exact
  integer witnesses through threshold 21. Tier 0 throughout.
tags: []
sources: []
status: open
created: 2026-07-31T07:10:39Z
updated: 2026-07-31T07:11:56Z
---

# spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence/_index|evidence/]]: Exact-integer checks for the finite weld certificate: main.py replays
the named witnesses, six complete finite certificates, the special
demand shapes through V = 200, and three firing controls sub-minute;
full_frontier.sh recomputes the exhaustive C-search frontier (~45 min).

***

**Status: open. Tier 0 throughout.** Rungs: candidate proof for the finite
certificate theorem and special-subgrammar demand law; computational evidence
for the finite witness frontier. This is a finite construction instrument, not
a divergence theorem: it proves nothing about H1, kills nothing, and leaves
L527 open.

## Setting and sign-site

Use L577's positive shortcut-\(T\) anchor vocabulary. At clock \(k\), put
\[
a_k=v_2(x_k+1),\qquad B_k=3a_k-2k,\qquad
\Phi_k=\frac{(x_k+1)^3}{4^k}.
\]
An anchor \(r\) has depth \(d_r=a_r\), even exit \(e_r=r+d_r\), and
absolute score \(S_r=3d_r-2r\). L577(A) says it is pd exactly when its
score is at least every later anchor score; L577(B) gives
\[
Q_r=\max\left(0,\max_{\rho>e_r}
       \{3d_\rho-2(\rho-e_r)\}\right).
\]

The \(+1\) enters the real/2-adic pinch in two explicit places. On the real
side,
\[
T(x)+1=\frac32(x+1)
\]
at an odd step, giving the strict certificate \(27<32\). On the 2-adic
side it is the accumulated carry in the cylinder identity
\[
2^Nx_N=3^{O_N}n+C_N,\qquad
R_N\equiv-C_N3^{-O_N}\pmod {2^N}.
\]
The cylinder identity is re-derived by its one-line affine induction; the
repaired L600 dictionary carries the same formula at tier 0.

## The potential seal

Along every positive orbit,
\[
\Phi_{k+1}\le
\begin{cases}
(27/32)\Phi_k,&x_k\text{ odd},\\
(2/27)\Phi_k,&x_k\text{ even},
\end{cases}
\qquad
2^{B_k}\le\Phi_k.
\]
The even estimate uses \(x_k\ge2\):
\[
\Phi_{k+1}/\Phi_k=(x_k+2)^3/(32(x_k+1)^3)\le2/27.
\]
Thus \(\Phi_k\to0\). For a length-\(N\) parity word and
\(\beta\le N\), define the affine upper endpoint
\[
X_N^+(\beta)=
\frac{3^{O_N}(2^\beta-1)+C_N}{2^N}.
\]
If
\[
\Phi_N^+(\beta):=(X_N^+(\beta)+1)^3/4^N<2^M,
\tag{1}
\]
then every later score is \(<M\). The exact integer form of (1) is
\[
\left(3^{O_N}(2^\beta-1)+C_N+2^N\right)^3
<2^{5N+M}. \tag{2}
\]

## The complete finite certificate theorem

Let a word of length \(N\) end in an even letter, so every anchor starting
before \(N\) has its full odd run visible. For each such anchor \(r\), define
the finite suffix-record flag
\[
\operatorname{fpd}_N(r)\iff
S_r\ge\max_{\rho<N,\ \rho>r}S_\rho
\]
and the finite clearance lower bound
\[
q_N(r)=\max\left(0,\max_{\rho<N,\ \rho>e_r}
\{3d_\rho-2(\rho-e_r)\}\right).
\]

> **THEOREM FC (candidate proof).** Fix an anchor cutoff \(t<N\), and let
> \(\mathcal P_t\) be the finite suffix records through \(t\). If
>
> 1. \(M=\min_{r\in\mathcal P_t}S_r\) satisfies (1);
> 2. \(q_N(r)>V\) for every \(r\in\mathcal P_t\);
> 3. at least two \(r\in\mathcal P_t\) have \(r\ge\beta\);
>
> then every positive cylinder seed of bitlength at most \(\beta\) has at
> least two post-tape compliant pd anchors at threshold \(V\).

**Proof.** A finite non-record is already defeated by a visible later
anchor. A finite record has score at least \(M\), while (1) puts every
post-word score strictly below \(M\); it is therefore globally pd. Thus
\(\mathcal P_t\) is exactly the global pd-anchor list through \(t\).
The global clearance contains the finite maximum defining \(q_N\), so every
one of these pd anchors is compliant. The two clocks at least \(\beta\) are
post-tape. \(\square\)

The language is complete. Given a true witness, take \(t\) to be its second
post-tape compliant pd anchor. Include a later defeating anchor for every
non-pd anchor through \(t\), and a later clearance attainer for every pd
anchor through \(t\). There are finitely many. Then extend to a word ending
at a late even point where the uniform affine upper potential is below the
least of their scores; the same branch contractions show this is possible.
With \(\beta=\operatorname{bitlength}(n)\), the cylinder residue is exactly
\(n\). Hence a positive integer is a weld witness iff it inhabits a finite
THEOREM-FC certificate. This is an equivalent finite formulation, not a
reduction.

Since \(\beta\le N\), a certificate is inhabited exactly when
\[
0<R_N<2^\beta,\qquad
\Delta(w):=N-\operatorname{bitlength}(R_N)\ge N-\beta.
\tag{3}
\]

## The original block grammar: sufficient, not complete

For
\[
w=0^z\prod_{i=1}^{m-1}(1^{d_i}0^{g_i})\,1^{d_m}0^h,\qquad h\ge1,
\]
with \(r_{i+1}=r_i+d_i+g_i\), the adjacent score ordering is exactly
\[
5d_i+2g_i\ge3d_{i+1}.
\]
The next anchor contributes \(3d_{i+1}-2g_i\) to \(q_N(r_i)\).
Together with (1) at score \(S_{r_{m-1}}\) and
\(r_{m-2}\ge\beta\), these are a valid sufficient corollary of THEOREM FC.

They are not complete. Exact orbit computation gives true witnesses with
non-pd anchors before the second post-tape compliant pd anchor:

- \(655961\) at \(V=10\): non-pd anchors at clocks \(0,2,15,17\);
- \(7429887\) at \(V=12\): a non-pd anchor at clock \(24\).

The block grammar enumerates every anchor after its initial even segment,
while its ordering hypothesis forces all of them to be pd. Therefore its
claimed completeness, and any universal demand law restricted to it, are
false. The terminal-zero hypothesis \(h\ge1\) is also necessary; without it
the final run and the seal boundary are not visible.

## Exact special-subgrammar demand

Put
\[
D(V)=\min\{d\ge1:3d-2>V\}
=\left\lfloor\frac{V+5}{3}\right\rfloor.
\]
The first anchor is never post-tape: an initial \(0^z1\) segment means
\(v_2(n)=z\), hence \(\operatorname{bitlength}(n)\ge z+1\). An inhabited
block certificate therefore has at least four anchors. Compliance of the
preceding links forces each of its last three depths to be at least \(D(V)\).
Thus
\[
\Delta(w)\ge N-r_{m-2}\ge3D(V)+3\ge V+6. \tag{4}
\]
This re-derives the needed \(Q\le5d\) consequence from the displayed
ordering and compliance inequalities, without standing on tier-0 L578.

The ordering/compliance/placement constant \(3D+3\) is exact: take four
depths
\[
\left(\left\lceil\frac{3D-2}{5}\right\rceil,D,D,D\right)
\]
and all three gaps equal to one. A linear zero tail makes (1) true with
total placement demand at most \(4D+4\). This is a syntactic crossing
shape, not an inhabited certificate: (3) remains open. On the optimized
shapes for every \(1\le V\le200\), actual deficits are \(0\) to \(6\) and
none is inhabited (computational evidence).

## Mersenne-tail obstruction

For the L600 Mersenne realization
\[
n=2^{2q}-1,\qquad t_0=2q+3,\qquad y=(9^q-1)/8,
\]
let a length-\(H\) designed word end before an appended \(L\)-zero tail,
and let its target anchor have relative clock \(s\) and depth \(d\). If
the appended tail crosses below that anchor's score, then
\[
L>
\frac{6\log_2 3}{5}q-H-\frac35d-\frac95,
\qquad
\frac{6\log_2 3}{5}=1.901955\ldots . \tag{5}
\]
Indeed the designed word leaves
\(\Gamma-S>6q\log_2 3-9-5H-3d\), while one zero step decreases
\(\Gamma=3\log_2(x+1)-2k\) by strictly less than \(5\).

Thus the controlled tail is linear in \(q\) when \(H+d=o(q)\). More
invariantly, since \(d\le H\), (5) and \(H+L\ge H\) force the total
prescribed length to be at least
\((3\log_2 3/4)q-O(1)\). THEOREM 1 supplies only \(q<2^H\), and
re-realizing the appended word changes \(q\)'s residue class. Corollary C
plus a tail therefore does not by itself yield a log-cost construction.
This is a method obstruction, not a proof that no exceptionally small
correlated representative exists.

## Executed frontier

Exact native sweeps, independently replayed one shortcut step at a time,
give:

| thresholds | least seed in the exhaustive envelope | post-tape rows `(clock,depth,Q)` | FC seal `(N, Delta)` |
| --- | ---: | --- | --- |
| 13--14 | 173715739 | `(28,8,25)`, `(37,9,17)` | `(73,45)` |
| 15 | 504856617 | `(29,6,29)`, `(37,11,30)` | `(81,52)` |
| 16--18 | 11333377767 | `(36,7,22)`, `(44,8,25)` | `(109,75)` |
| 19--21 | 41308974939 | `(36,10,26)`, `(48,10,22)` | `(112,76)` |

The contiguous odd-seed envelopes, completed with zero skips and extended
to all positive seeds by the even reduction below, are respectively
\([1,5\cdot10^9)\), \([1,2\cdot10^{10})\), and
\([1,6\cdot10^{10})\). Monotonicity in the threshold and replay of every
hit at the lower entry threshold make the displayed seed least throughout
each listed threshold interval. The FC column gives the independently
checked potential-seal clock and its inhabited deficit \(N-\beta\).

Odd-only sweeps are complete for positive seeds. If \(n=2^zm\) with \(m\)
odd, opening halvings shift every anchor clock and the seed bitlength by
the same \(z\), shift every absolute anchor score by the same \(-2z\), and
leave all clearances unchanged. Thus \(n\) and \(m\) have the same weld
count.

The exhaustive dry boundary for threshold \(22\) reaches \(2\cdot10^{11}\).
Dedicated sweeps checked all \(7\cdot10^{10}\) odd seeds in
\([6\cdot10^{10},2\cdot10^{11})\) with zero skips; the nested lower
threshold sweeps and replayed maxima exclude every smaller seed.
This is not a refutation.

## Correct correlation question

Proposition \(\Delta\) on `whole_history_weld_escape` (tier 0) gives the
exact marginal law \(\Pr(\Delta\ge K)=2^{-K}\) over odd-start words for
\(0\le K\le N-1\).
Let \(\mathcal E(V,N,\beta,t)\) be the complete THEOREM-FC grammar:
finite suffix records through \(t\), their \(q_N>V\) inequalities, two
clocks at least \(\beta\), and the crossing (1). The pivot is equivalent to
\[
\forall V\ge1\ \exists N,\beta,t,\ w\in\mathcal E(V,N,\beta,t):
\quad\Delta(w)\ge N-\beta.
\]
The remaining issue is conditional non-vanishing on this complete grammar,
not on the non-complete all-anchors-pd subgrammar.

## Evidence and fences

`evidence/main.py` independently checks the named witnesses, six complete
finite certificates, the special demand shapes through \(V=200\), and three
firing controls: a depth decrement breaks compliance, removing the least
crossing zero breaks the crossing, and corrupting a cylinder/witness digit
breaks replay. It is the sub-minute default check. The exhaustive finite
boundary has a separate exact driver:

```sh
bash evidence/full_frontier.sh
```

`full_frontier.sh` compiles `search_witness.c` with strict warnings, runs
the six contiguous odd-seed segments, and then makes
`frontier_audit.py` check source hashes, shard coverage, exact odd counts,
zero skips, absence of hit-cap saturation, and an independent stepwise
Python replay of every hit. The C sweep's first-\(1\) truncation uses
terminal sentinel \(Q=0\) where the omitted \(1,2\) tail gives \(Q=1\);
all sweep thresholds are at least \(13\), so both stop the compliant prefix,
the omitted tail cannot alter an earlier suffix maximum, and classification
is exact. The Python replay normalizes \(Q=1\). The full driver's expected
wall time is about 45 minutes.

Every statement here is finite/positional. No divergence statement, no H1
progress, no use of the weak unbounded horn, and no novelty claim against the
classical parity-vector literature.

## Owner's grade (the front that owns this ladder)

**ADOPTED — a finite-construction instrument record.** The page
self-fences correctly — it proves nothing about H1, kills nothing, and
leaves L527 open — and the adopted assets are THEOREM FC's complete
finite certificate language, the exact special-subgrammar demand, and
the replayed witness frontier. It serves the pivot lane: the correct
correlation question it isolates is the finite grammar behind
[[spine_potential/L527_g1_tower_kill/routes/tape_path_map/_index|tape_path_map]]'s
localized pivot (the second consecutive-pd link past the seed
horizon).
