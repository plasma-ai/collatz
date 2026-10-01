---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/evidence/orbit_probe/derivation
title: 'Conductor-discrepancy orbit: candidate derivation and exact finite test'
desc: |
  The orbit route's derivation record: the exact factorization
  identity with its two-line lattice proof, the normalized quotient
  form, the r >= 1 state-interval law with the balanced-word
  derivation and the recorded r = 0 kill, the (7, 5) compression and
  CRT divisor profile, and the honest bridge obligation.
tags: []
sources: []
created: 2026-07-30T23:06:40Z
updated: 2026-07-30T23:06:40Z
---

# Conductor-discrepancy orbit: candidate derivation and exact finite test

***

Tier-0 evidence note, not a claim of record.  It isolates
an exact finite-place invariant behind the \(j=7,r=5\) zero and states its
remaining bridge honestly.

## 1. Exact orbit factorization

Let \(p,q\) be coprime positive integers,
\[
M=\lvert2^p-3^q\rvert>1,
\]
and let \(E_s\) be the height at boundary \(s\) of any positive word of
length \(Q\).  Put
\[
z_s=qE_s-ps,\qquad
U_s=3^{Q-1-s}2^{E_s}.
\]
Choose integers \(a,b\) with \(qa-pb=1\), and set
\[
G=2^a3^{-b}\pmod M,\qquad C=3^{Q-1}\pmod M.
\]
All inverses exist because \(\gcd(M,6)=1\).

**Identity.**
\[
U_s\equiv C\,G^{z_s}\pmod M. \tag{1}
\]

Indeed, \(q(E_s-az_s)=p(s-bz_s)\).  Coprimality of \(p,q\) gives an
integer \(\ell\) such that
\[
(E_s,s)=z_s(a,b)+\ell(p,q).
\]
Consequently
\[
2^{E_s}3^{-s}
=(2^a3^{-b})^{z_s}(2^p3^{-q})^\ell
\equiv G^{z_s}\pmod M,
\]
which proves (1).

For a unit defect, write
\(\lambda_{+1}=1\) and \(\lambda_{-1}=-2^{-1}\pmod M\).  The entire
fixed-cut \(k\)-defect pin therefore factors as
\[
x\equiv D_j^{-1}
\left(\rho(s_j)+C\sum_{i=1}^k\lambda_{c_i}G^{z_{s_i}}\right)
\pmod M. \tag{2}
\]
Thus its finite-place value depends on the sites only through their signed
discrepancy multiset \(\{(z_{s_i},c_i)\}\).  Formula (2) is exact for every
word; it is twin-neutral until consumed with the positive Archimedean window.

There is also a scale-free normalized form.  If the total word coordinates are
\((K,P)\), put
\(\delta=qP-pK\) and
\(H(G)=\sum_{s=0}^{K-1}G^{z_s}\).  Since
\[
\rho=3^{K-1}H(G),\qquad
2^P-3^K\equiv3^K(G^\delta-1)\pmod M,
\]
the pin is
\[
x\equiv
3^{-1}\,
\frac{H(G)+\sum_i\lambda_{c_i}G^{z_{s_i}}}
     {G^\delta-1}
\pmod M, \tag{2'}
\]
whenever the denominator is invertible (equivalently, the registered
conductor gcd is \(1\)).  This removes all huge raw powers from the
finite-place problem: the base word contributes its discrepancy-orbit
polynomial, and each defect changes one coefficient.

## 2. State interval two levels above a conductor

The following derivation imports only the balanced-necklace property of the
standard word carried by L372 (tier read live as 1).  Let
\(s_n=s_{n-1}^{a_n}s_{n-2}\), with totals \((q_n,p_n)\), and fix
\(r\ge1\).  For a prefix of a word \(w\), write
\[
Z_r(s)=q_rE_s-p_rs.
\]

First consider
\[
P_r=\{Z_r(s):0\le s<q_r,\ s\text{ a prefix position of }s_r\}.
\]
Its \(q_r\) values are distinct: equality at positions \(s,t\) forces
\(q_r\mid s-t\).  Balancedness says that the height difference of any
two prefixes differs from \(p_r(s-t)/q_r\) by less than \(1\); hence any
two \(Z_r\)-values differ by less than \(q_r\).  Therefore \(P_r\) is an
interval of exactly \(q_r\) consecutive integers.

Relative to \((q_r,p_r)\), a whole \(s_r\) block has increment \(0\), while
a whole \(s_{r+1}\) block has increment
\[
\varepsilon=q_rp_{r+1}-p_rq_{r+1}\in\{-1,+1\}.
\]
The prefix-state set of \(s_{r+1}=s_r^{a_{r+1}}s_{r-1}\) is still
\(P_r\): the \(s_r\) copies repeat it, and the final \(s_{r-1}\) prefix is
already a prefix of \(s_r\) (the \(r=1\) base is immediate).

Now
\[
s_{r+2}=s_{r+1}^{a_{r+2}}s_r.
\]
Its prefix states are consequently
\[
\bigcup_{h=0}^{a_{r+2}}(P_r+h\varepsilon),
\]
an interval of exactly \(q_r+a_{r+2}\) integers.  Removing the initial
empty prefix loses no value when \(r\ge1\), because state \(0\) recurs after
the first complete \(s_r\) subblock.  Hence
\[
\#\{q_rE_s-p_rs:1\le s<q_{r+2}\}=q_r+a_{r+2},
\qquad r\ge1. \tag{3}
\]

The preregistered version incorrectly included \(r=0\) (\(j=2\)).
`state_ladder.tsv` falsifies it there: the lone interior state has count
\(1\), not \(q_0+a_2=2\).  The corrected \(r\ge1\) formula survives every
available exact row \(3\le j\le12\); (3) supplies the argument rather than
extrapolating that finite check.

As a separate refutation attempt,
`state_identity_adversarial.py` exhausts all 1,024 directive tails
\((a_2,\ldots,a_6)\in\{1,2,3,4\}^5\) and all four available
\(r\ge1\) two-level rows per tail.  Its 4,096 exact checks find no
counterexample.  This supports the audit of the proof but is not used as its
logical basis.

## 3. The \(j=7,r=5\) compression

Here \(M=D_5=420491770248316829\), and
\[
z_s=41E_s-65s.
\]
Taking \(a=46,b=29\) gives \(41a-65b=1\) and
\[
G\equiv218582928794300119\pmod M.
\]
The 305 interior boundaries collapse to the consecutive 46-state interval
\[
\{-22,-21,\ldots,23\},
\]
exactly \(q_5+a_7=41+5\) states.  Letter validity leaves 57 signed
\((z,c)\) states.  Of the \(\binom{57+2}{3}=32{,}509\) possible signed-state
multisets, 32,444 are realized by nonadjacent sites; they produce 31,939
distinct pin residues.  A left-to-right nonadjacency dynamic program,
independent of the direct triple loops, gives the same multiplicities totaling
7,295,302 configurations.

The compressed table `z_state_triples.tsv` has one row per realized signed
state multiset.  Every row misses the window, and its least positive pin is
\[
64{,}070{,}629{,}209{,}548
=203{,}490+64{,}070{,}629{,}006{,}058.
\]
`orbit_compression.py`, `orbit_compression.json`, and `z_states.tsv` carry
the exact checks and tables.  The script also verifies (2') independently on
all 32,444 realized signed-state triples, with endpoint discrepancy
\(\delta=-5\) and zero mismatches.

Reducing those same pins through every divisor of
\[
D_5=19\cdot29\cdot17021\cdot44835377399
\]
above the window shows that the single prime
\(44835377399\) already has total miss; its least positive pin is
\(2147978>203490\).  The smaller divisors \(323399\), \(493609\), and
\(9378571\) retain respectively 20,441, 13,285, and 692 signed-state
triples.  This full CRT profile is in `divisor_profile.tsv`.

## 4. Honest status and bridge obligation

This is an **equivalent finite-place reformulation** of the fixed-defect pin,
not a reduction of L526.  It turns site enumeration into a short signed
geometric-orbit sumset modulo \(D_r\), but the \(j=7\) state multisets are
almost saturated: site legality eliminates only 65 of 32,509 possible
multisets.  The remaining uniform obligation is therefore arithmetic:
control the intersection of
\[
\rho_j+C\bigl(\lambda_{\pm}G^I+
\lambda_{\pm}G^I+\lambda_{\pm}G^I\bigr)
\pmod{D_r}
\]
with the \(D_j\)-dilate of \(1\le x\le q_jq_{j+1}\), for the moving
conductor and interval \(I\).  Generic equidistribution is not a proof, and
the orbit identity alone spends no \(+1\).  Its sign site remains the joint
\(\rho>0,\ D_j>0\) Archimedean window.  In expanded integer form the same
problem meets P2's moving-quotient obstruction, so fixed-coefficient
\(S\)-unit theory does not close it without a new uniform quotient or
sumset-avoidance theorem.  The proper-prime certificate makes the missing
large-prime bridge concrete at one cell, but neither forces such a divisor of
later \(D_r\) nor forces its signed orbit sumset to avoid the window.

Fences: no pure-Archimedean exclusion, no independence assertion, no
predecessor cut, and no well-founded-\(W\) claim.  `L575(iii): N/A`;
`fixed bar: N/A`.
